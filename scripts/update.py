#!/usr/bin/env python3
"""Checks projects.toml, fetches GitHub numbers, renders README.md, finds new projects.

  update.py check      validate the data files (no network)
  update.py render     README.md from the saved numbers (no network)
  update.py update     fetch the numbers, then render
  update.py discover   print unlisted repositories as a Markdown checklist

Standard library only, Python 3.11+. Set GH_TOKEN for update and discover.
"""
import datetime as dt
import json
import os
import re
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS = ROOT / "data" / "stats.json"
SECTIONS = {
    "start": ("Start here", "What many of the others need."),
    "data": ("Tyre, live and sport data", "Your car's numbers on the CIC's screen."),
    "phone": ("Phone on the screen", ""),
    "vehicle": ("Diagnostics and car functions", "Some of these change the car. Read the notes."),
    "look": ("Media, sound and looks", ""),
    "dev": ("Developer tools", ""),
}
TESTED = {"car": "✅ Yes", "partial": "🟡 Partly", "no": "🧪 No", "unknown": "❔ Not stated", "na": ""}
FIELDS = {"purpose", "repo", "section", "tested", "description", "note", "licence", "source"}
REPO = re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9._-]+")
QUERIES = [
    "bmw cic in:name,description",
    "bmw cic in:name,description fork:only stars:>=3",
    '"cic high" bmw in:readme',
    '"cic-plugin-framework" in:readme',
    "topic:bmw-cic",
]


class NotFound(Exception):
    pass


def load():
    projects = tomllib.loads((ROOT / "projects.toml").read_text("utf-8"))["project"]
    ignored = tomllib.loads((ROOT / "ignored.toml").read_text("utf-8"))["ignored"]
    return projects, ignored


def check(projects, ignored):
    errors, seen, purposes = [], set(), {}
    ignored = {k.lower() for k in ignored}
    for i, p in enumerate(projects, 1):
        name = p.get("repo", f"entry {i}")
        for f in ("purpose", "repo", "section", "tested", "description"):
            if not p.get(f):
                errors.append(f"{name}: '{f}' is missing")
        if extra := set(p) - FIELDS:
            errors.append(f"{name}: unknown field {', '.join(sorted(extra))}")
        if not REPO.fullmatch(str(name)):
            errors.append(f"{name}: repo must look like owner/name")
        if p.get("section") not in SECTIONS:
            errors.append(f"{name}: section must be one of {', '.join(SECTIONS)}")
        if p.get("tested") not in TESTED:
            errors.append(f"{name}: tested must be one of {', '.join(TESTED)}")
        if len(p.get("description", "")) > 220:
            errors.append(f"{name}: description is over 220 characters")
        if str(name).lower() in seen:
            errors.append(f"{name}: listed twice")
        if str(name).lower() in ignored:
            errors.append(f"{name}: also in ignored.toml")
        seen.add(str(name).lower())
        purpose = str(p.get("purpose", "")).lower()
        if purpose and purpose in purposes:
            errors.append(f"{name}: '{p['purpose']}' is already covered by {purposes[purpose]}")
        purposes.setdefault(purpose, name)
    return errors


def api(path, **params):
    url = "https://api.github.com/" + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "awesome-bmw-cic"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + token
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code in (404, 451):
            raise NotFound(path) from e
        raise


def fetch(repo):
    try:
        r = api(f"repos/{repo}")
    except NotFound:
        return repo, None
    # Pre-releases count too: many of these projects publish nothing else.
    rel = next((x for x in api(f"repos/{repo}/releases", per_page=5) if not x["draft"]), None)
    return repo, {
        "full_name": r["full_name"],
        "stars": r["stargazers_count"],
        "pushed": r["pushed_at"][:10],
        "archived": r["archived"],
        "licence": (r["license"] or {}).get("spdx_id") or "",
        "release": rel["tag_name"] if rel else "",
        "released": (rel["published_at"] or "")[:10] if rel else "",
        "prerelease": bool(rel and rel["prerelease"]),
    }


def merge(old, fresh, today):
    """New numbers plus eight days of star history. A repo that is gone keeps its last numbers."""
    out = {}
    cutoff = (today - dt.timedelta(days=8)).isoformat()
    for repo, new in fresh.items():
        prev = old.get(repo, {})
        if new is None:
            if prev:
                out[repo] = prev | {"missing": True}
            else:
                out[repo] = {"missing": True}
            continue
        history = {d: n for d, n in prev.get("history", {}).items() if d >= cutoff}
        history[today.isoformat()] = new["stars"]
        out[repo] = new | {"history": history}
    return out


def growth(s, today):
    """Stars gained over about a week, or None while there is less than six days of history."""
    old = [d for d in s.get("history", {}) if d <= (today - dt.timedelta(days=6)).isoformat()]
    return s["stars"] - s["history"][min(old)] if old else None


def clean(text):
    """Text from GitHub goes into a table: drop anything Markdown or HTML would act on."""
    return re.sub(r"[^\w .,+()/-]", "", text)[:40]


def row(p, s, today):
    repo = p["repo"]
    stars = str(s.get("stars", "–"))
    if (g := growth(s, today) if "stars" in s else None):
        stars += f" ({g:+d})"
    what = p["description"] + (f" *{p['note']}*" if p.get("note") else "")
    if p.get("source") is False:
        what += " No source code."
    if s.get("missing"):
        what = "**Repository not found at the last check.** " + what
    elif s.get("archived") and "Archived" not in what:
        what += " *Archived.*"
    lic = s.get("licence", "")
    lic = p.get("licence") or (lic if lic not in ("", "NOASSERTION") else "Not stated")
    latest = f"{clean(s['release'])}, {s['released']}" if s.get("release") else ""
    if s.get("prerelease"):
        latest += " (pre-release)"
    cells = [f"**{p['purpose']}**", f"[{repo.split('/')[1]}](https://github.com/{repo})<br>{repo.split('/')[0]}", stars, what]
    if p["section"] != "dev":
        cells.append(TESTED[p["tested"]])
    return cells + [clean(lic), latest or f"Updated {s.get('pushed', '–')}"]


def render(projects, stats, date):
    today = dt.date.fromisoformat(date)
    get = lambda p: stats.get(p["repo"], {})
    out = []
    gains = [(g, p["repo"]) for p in projects if "stars" in get(p) and (g := growth(get(p), today)) and g > 0]
    if gains:
        top = sorted(gains, key=lambda x: (-x[0], x[1].lower()))[:5]
        out += ["## Rising this week", ""]
        out += [f"- [{r}](https://github.com/{r}): +{g} stars" for g, r in top] + [""]
    for key, (title, intro) in SECTIONS.items():
        rows = [p for p in projects if p["section"] == key]
        if not rows:
            continue
        rows.sort(key=lambda p: (-get(p).get("stars", -1), p["repo"].lower()))
        head = ["For", "Project", "Stars", "What it does"]
        if key != "dev":
            head.append("Car-tested")
        head += ["Licence", "Latest"]
        out += [f"## {title}", ""] + ([intro, ""] if intro else [])
        out += ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
        out += ["| " + " | ".join(row(p, get(p), today)) + " |" for p in rows] + [""]
    text = (ROOT / "scripts" / "README.template.md").read_text("utf-8")
    toc = "\n".join(
        f"- [{t}](#{re.sub(r'[^a-z0-9 -]', '', t.lower()).replace(' ', '-')})"
        for k, (t, _) in SECTIONS.items() if any(p["section"] == k for p in projects))
    return (text.replace("{{TOC}}", toc).replace("{{LIST}}", "\n".join(out).rstrip())
            .replace("{{COUNT}}", str(len(projects))).replace("{{DATE}}", date))


def discover(projects, ignored):
    known = {p["repo"].lower() for p in projects} | {k.lower() for k in ignored}
    known.add(os.environ.get("GITHUB_REPOSITORY", "").lower())
    found = {}
    for q in QUERIES:
        for r in api("search/repositories", q=q, sort="updated", per_page=100)["items"]:
            text = f"{r['full_name']} {r['description'] or ''} {' '.join(r.get('topics', []))}".lower()
            # README matches are loose, so the name, description or topics must mention the CIC.
            if re.search(r"(?<![a-z])cic(?![a-z])", text) and r["full_name"].lower() not in known:
                found[r["full_name"]] = r["stargazers_count"]
    return sorted(found.items(), key=lambda x: (-x[1], x[0].lower()))


def main(cmd):
    projects, ignored = load()
    if errors := check(projects, ignored):
        sys.exit("\n".join(errors))
    if cmd == "check":
        print(f"{len(projects)} projects, no errors")
    elif cmd == "discover":
        for repo, stars in discover(projects, ignored):
            print(f"- [ ] [{repo}](https://github.com/{repo}) ({stars} stars)")
    elif cmd in ("update", "render"):
        saved = json.loads(STATS.read_text("utf-8")) if STATS.exists() else {"date": "", "repos": {}}
        if cmd == "update":
            today = dt.datetime.now(dt.timezone.utc).date()
            # Any error other than "not found" stops here, before a file is written.
            with ThreadPoolExecutor(8) as pool:
                fresh = dict(pool.map(fetch, [p["repo"] for p in projects]))
            saved = {"date": today.isoformat(), "repos": merge(saved["repos"], fresh, today)}
            for repo, s in saved["repos"].items():
                if s.get("missing"):
                    print(f"::warning::{repo} was not found")
                elif s["full_name"].lower() != repo.lower():
                    print(f"::warning::{repo} is now {s['full_name']}")
            STATS.write_text(json.dumps(saved, indent=1, sort_keys=True) + "\n", "utf-8")
        elif not saved["date"]:
            sys.exit("No saved numbers yet: run update first")
        (ROOT / "README.md").write_text(render(projects, saved["repos"], saved["date"]), "utf-8")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) == 2 else "")
