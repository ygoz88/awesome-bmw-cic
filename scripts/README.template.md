<!-- Made by scripts/update.py. Edit projects.toml or scripts/README.template.md instead. -->
# Awesome BMW CIC [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> The best free project for each job on the BMW CIC head unit (iDrive, about 2008 to 2013).

Native CIC software only, nothing for external boxes. {{COUNT}} projects, one per purpose. Numbers and releases last updated on {{DATE}}.

**Like a project? Open it and give it a star.** **Know a better one, or something new?**
[Open a pull request](CONTRIBUTING.md) or an issue. Alternatives we know about are in [`ignored.toml`](ignored.toml), with the reason.

## Contents

- [Before you install anything](#before-you-install-anything)
{{TOC}}
- [What the columns mean](#what-the-columns-mean)
- [Related lists](#related-lists)

## Before you install anything

None of this comes from BMW, Apple or Google. A bad install can leave the head unit unusable, so you take that risk yourself.

1. **Check which head unit you have.** Almost everything here needs **CIC HIGH** (Navigation Professional, the wide 8.8" screen). CCC, CIC MID and NBT are different units.
2. **Note your software version (HmiMain build)** and look for it in the project's README. Many plugins support only certain builds.
3. **Check the coding.** Most plugins need `REMOTE_HMI` turned on.
4. **Find the way back first:** the uninstall steps, and a backup if the project offers one.
5. **Add one thing at a time.** Plugins that work alone may not work together.
6. **Install while parked, with steady power,** and don't pull the stick early.
7. **Don't pay for these.** Many of them forbid selling, and all are free from the links below.

{{LIST}}

## What the columns mean

- **For:** the job it does. Each job has one project, chosen as described in [CONTRIBUTING.md](CONTRIBUTING.md).
- **Stars:** GitHub stars, with the change over the last week in brackets.
- **Car-tested:** what the project itself says. Nobody here has checked it.
  - ✅ Yes: a version ran in at least one car. That may not be your car or your software version.
  - 🟡 Partly: a short test, or only some functions.
  - 🧪 No: only on a computer or in an emulator.
  - ❔ Not stated: we found no clear statement.
- **Licence:** "Noncommercial" means free to use but not to sell. "Not stated" means the author has not given a licence.
- **Latest:** the newest release, or the last change if there are no releases.

Being listed is not a recommendation or a safety check.

## Related lists

- [awesome-bmw-mgu](https://github.com/FidelisClayton/awesome-bmw-mgu): the same idea for iDrive 7 and 8. This list borrows from its approach.
- [awesome-bmw-coding](https://github.com/byakku/awesome-bmw-coding): coding and ECU programming.

## Licence

The list is [CC0](LICENSE). Each project has its own licence.
