# Add or fix a project

1. Edit [`projects.toml`](projects.toml). Don't edit `README.md`: it is generated, and your change would be overwritten.
2. Open a pull request. A check reads the file and tells you what to fix.
3. After the merge, the README and the star counts update by themselves.

Not used to pull requests? Open an issue with the link instead.

## An entry

```toml
[[project]]
purpose = "Tyre pressures"
repo = "owner/name"
section = "data"
tested = "car"
description = "What it does, in one or two plain sentences."
note = "What people must know: supported cars, risks, what it needs."
licence = "MIT"
source = false
```

`note`, `licence` and `source` are optional. Give `licence` only if GitHub doesn't detect it, and `source = false` only if there is no source code.

| Field | Values |
| --- | --- |
| `section` | `start`, `data`, `phone`, `vehicle`, `look`, `dev` |
| `tested` | `car`, `partial`, `no`, `unknown`, or `na` for developer tools and guides |

## One project per purpose

Each `purpose` has one project, so people don't have to choose between ten CarPlay builds. The check refuses a second one.

To replace a project, change its entry and say in the pull request why the new one is better. In this order, we look at:

1. Has it run in cars, and in how many different ones?
2. Is it kept up to date, and are problems answered?
3. Can it be removed again, and does it explain its risks?
4. How many people use it? Stars are a hint.

Move the old one to [`ignored.toml`](ignored.toml) with "Same purpose as owner/name". A project that does a new job gets its own purpose.

## What belongs here

- Native CIC software only: it runs on the CIC itself, or helps you set up, understand or develop for it. Nothing for external CarPlay boxes or replacement screens.
- It is for the BMW CIC, and free to download and use. Noncommercial licences are fine, paid licences and trials are not.
- There is something to use now: a download, source that builds, or a guide.
- `tested` follows what the project itself says. If it doesn't say, use `unknown`.
- Anything that writes coding, clears faults or changes how the car drives says so in `note`.
- Plain copies and repackaged bundles stay out.
- No BMW firmware, map codes, activation codes or private certificates.
- Your own project is welcome. Say in the pull request that it's yours.

## How it updates

A daily job fetches stars, releases and licences, and writes the README. It also searches GitHub for new CIC projects and
lists them in one issue. Nothing is added without a person reading it. Projects that don't fit go into
[`ignored.toml`](ignored.toml) with a reason, so they aren't reported again.

To try it yourself (Python 3.11 or newer):

```bash
python3 scripts/update.py check
```
