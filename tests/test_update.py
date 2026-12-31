import datetime as dt
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import update

DAY = dt.date(2026, 12, 29)
P = {"purpose": "Job", "repo": "a/b", "section": "data", "tested": "car", "description": "Does it."}
NEW = {"full_name": "a/b", "stars": 12, "pushed": "2026-12-28", "archived": False, "licence": "MIT",
       "release": "v1|<b>", "released": "2026-12-01", "prerelease": True}


class Tests(unittest.TestCase):
    def test_data_files_are_valid(self):
        self.assertEqual(update.check(*update.load()), [])

    def test_check_finds_mistakes(self):
        bad = [P, P, {"repo": "nope", "section": "x", "tested": "y", "colour": 1}]
        text = "\n".join(update.check(bad, {"A/B": "why"}))
        for part in ("listed twice", "ignored.toml", "owner/name", "section must", "tested must",
                     "unknown field colour", "'Job' is already covered by a/b", "'description' is missing"):
            self.assertIn(part, text)

    def test_weekly_growth_and_old_history_dropped(self):
        old = {"a/b": NEW | {"history": {"2026-12-01": 1, "2026-12-22": 5}}}
        s = update.merge(old, {"a/b": NEW}, DAY)["a/b"]
        self.assertEqual(s["history"], {"2026-12-22": 5, "2026-12-29": 12})
        self.assertEqual(update.growth(s, DAY), 7)
        page = update.render([P], {"a/b": s}, DAY.isoformat())
        self.assertIn("12 (+7)", page)
        self.assertIn("Rising this week", page)

    def test_no_growth_without_a_week_of_history(self):
        self.assertIsNone(update.growth(update.merge({}, {"a/b": NEW}, DAY)["a/b"], DAY))

    def test_missing_repo_keeps_numbers_and_is_marked(self):
        s = update.merge({"a/b": NEW}, {"a/b": None}, DAY)["a/b"]
        self.assertEqual(s["stars"], 12)
        self.assertIn("not found at the last check", update.render([P], {"a/b": s}, DAY.isoformat()))

    def test_new_entry_renders_before_the_first_fetch(self):
        self.assertIn("a/b", update.render([P], {}, DAY.isoformat()))

    def test_text_from_github_cannot_break_the_table(self):
        page = update.render([P], {"a/b": NEW}, DAY.isoformat())
        self.assertIn("v1b, 2026-12-01 (pre-release)", page)

    def test_discover_skips_known_and_unrelated(self):
        def item(name, desc):
            return {"full_name": name, "description": desc, "stargazers_count": 1, "topics": []}
        items = [item("a/b", "BMW CIC"), item("c/d", "BMW CIC app"), item("e/f", "NBT"),
                 item("g/h", "cicd for bmw"), item("I/j", "cic")]
        with mock.patch.object(update, "api", return_value={"items": items}):
            self.assertEqual(update.discover([P], {"i/J": "why"}), [("c/d", 1)])


if __name__ == "__main__":
    unittest.main()
