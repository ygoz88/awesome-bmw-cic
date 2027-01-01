<!-- Made by scripts/update.py. Edit projects.toml or scripts/README.template.md instead. -->
# Awesome BMW CIC [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> The best free project for each job on the BMW CIC head unit (iDrive, about 2008 to 2013).

Native CIC software only, nothing for external boxes. 35 projects, one per purpose. Numbers and releases last updated on 2027-01-01.

**Like a project? Open it and give it a star.** **Know a better one, or something new?**
[Open a pull request](CONTRIBUTING.md) or an issue. Alternatives we know about are in [`ignored.toml`](ignored.toml), with the reason.

## Contents

- [Before you install anything](#before-you-install-anything)
- [Start here](#start-here)
- [Tyre, live and sport data](#tyre-live-and-sport-data)
- [Phone on the screen](#phone-on-the-screen)
- [Diagnostics and car functions](#diagnostics-and-car-functions)
- [Media, sound and looks](#media-sound-and-looks)
- [Developer tools](#developer-tools)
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

## Start here

What many of the others need.

| For | Project | Stars | What it does | Car-tested | Licence | Latest |
| --- | --- | --- | --- | --- | --- | --- |
| **App platform (CFW)** | [cic-plugin-framework](https://github.com/josemalm32/cic-plugin-framework)<br>josemalm32 | 143 | Adds an app manager to the CIC's Settings menu and gives apps their own menu entries. *Install this first when an app says it needs CFW. The newest pre-releases have only been tested on a computer. 0.12.0 had one short test in a parked E90.* | 🟡 Partly | PolyForm Noncommercial | v0.12.7, 2026-12-31 (pre-release) |
| **Turn on the needed coding** | [EWESB-Coder-Cic](https://github.com/Wozzify/EWESB-Coder-Cic)<br>Wozzify | 83 | USB stick that turns on REMOTE_HMI, SVS and four other settings from the CIC's own screen. *Writes coding to the CIC.* | ❔ Not stated | Noncommercial | V2.0.2, 2026-12-27 |
| **Check your CIC's version** | [cic-info-win](https://github.com/snusbandit/cic-info-win)<br>snusbandit | 7 | Read-only Windows tool that shows the CIC's software version and whether it is ready for CarPlay. *Needs an OBDLink EX cable.* | ❔ Not stated | MIT | v0.2.0, 2026-12-20 |
| **Make the USB stick** | [bmw-cic-usb-suite](https://github.com/pyr097/bmw-cic-usb-suite)<br>pyr097 | 0 | Windows app that downloads and checks the plugins and writes the stick, including uninstall sticks. *Tested with an E92 330d. Erases the stick. Installs pyr097's own versions of CFW, CarPlay and Android Auto.* | ✅ Yes | See repository | v1.5.3, 2026-12-31 |

## Tyre, live and sport data

Your car's numbers on the CIC's screen.

| For | Project | Stars | What it does | Car-tested | Licence | Latest |
| --- | --- | --- | --- | --- | --- | --- |
| **Live engine data** | [cic-live-monitor](https://github.com/josemalm32/cic-live-monitor)<br>josemalm32 | 126 | Live engine data as lists, gauges and charts, with 85 built-in engine profiles. Read-only. *Needs CFW. The newest pre-releases have only been tested on a computer. 0.9.1 had one short test in a parked E90.* | 🟡 Partly | PolyForm Noncommercial | v0.9.7, 2026-12-30 (pre-release) |
| **Sport data in the split screen** | [bmw-cic-sport-data](https://github.com/wangshihao0726-lang/bmw-cic-sport-data)<br>wangshihao0726-lang | 114 | Coolant, oil, RPM, voltage and fuel, full page or in the split screen. The standard release is read-only. *The README lists tested cars and builds. The author has stepped back from regular maintenance.* | ✅ Yes | MITNC-NC-1.0 (noncommercial) | v1.1.11, 2026-12-28 |
| **Trips, filter and performance timer** | [BimmerDeck-CIC-HIGH](https://github.com/BimmerDeck/BimmerDeck-CIC-HIGH)<br>BimmerDeck | 63 | Gauges, trips, particulate filter, fault memory, and a timer for 0-100 km/h and the quarter mile. *1.9.1 was checked in a car, 1.13.0 is a trial. Uses CFW.* No source code. | ✅ Yes | Free, noncommercial | Updated 2027-01-01 |
| **Tyre pressures** | [bmw-cic-tpms](https://github.com/mr-perfekt/bmw-cic-tpms)<br>mr-perfekt | 37 | Real tyre pressures and temperatures on E-series cars that have pressure sensors (RDC). *Ran in an E63, E70, E84 and E89. Only for the two HmiMain builds it names.* | ✅ Yes | GPL-3.0 | v1.1, 2026-12-28 |
| **Full-screen gauge clusters** | [bmw-cic-better-sport-display](https://github.com/Metalheadache/bmw-cic-better-sport-display)<br>Metalheadache | 12 | Six full-screen instrument clusters with live data, each with a turbo view that shows boost. *Needs CFW, which is in the download.* | ❔ Not stated | PolyForm Noncommercial | v0.3.1, 2027-01-01 |
| **Design your own gauges** | [CFW-CIC-Studio](https://github.com/LE-R3D/CFW-CIC-Studio)<br>LE-R3D | 4 | Draw your own gauges, bars and charts on a computer, then see them in the car with live values. *Tested in one F11 535d. Uses CFW. Guides in French and English.* | ✅ Yes | Noncommercial | v0.9.22, 2026-12-31 |
| **Gauges and faults on Asian CICs** | [MDiag](https://github.com/LBayani/MDiag)<br>LBayani | 2 | Live gauges and fault codes for Asian (ASN) units, which use a different diagnostic connection. *Gauges and fault reading ran in an E84 20d with version 0.4.0. Newer versions are bench-tested. Made for the N47 diesel. Can clear faults.* | 🟡 Partly | Noncommercial | Updated 2026-12-30 |
| **Gearbox data** | [cic-gearbox-monitor](https://github.com/robfenlon/cic-gearbox-monitor)<br>robfenlon | 0 | Gear, oil temperature, converter slip and shaft speeds of the ZF 8HP automatic. *0.2.1 ran in a 2010 F10 diesel, 0.3.0 has only been tested on a computer. Made for diesels. Needs CFW.* | 🟡 Partly | See repository | 0.3.0, 2026-12-31 |

## Phone on the screen

| For | Project | Stars | What it does | Car-tested | Licence | Latest |
| --- | --- | --- | --- | --- | --- | --- |
| **Apple CarPlay** | [bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi)<br>wdijahah | 797 | Native wired CarPlay for CIC HIGH, installed from a USB stick. Wireless with a supported RTL8821CU dongle. *The README lists which HmiMain builds ran in a car.* | ✅ Yes | GPL-3.0 + PolyForm Noncommercial parts | 2026.12.19, 2026-12-30 |
| **Android Auto** | [bmw-cic-androidauto](https://github.com/josemalm32/bmw-cic-androidauto)<br>josemalm32 | 573 | Native wired Android Auto: 720p picture, car speakers, microphone and iDrive control. *The README lists confirmed builds and cars.* | ✅ Yes | PolyForm Noncommercial | 1.1.4-rc2, 2026-12-26 (pre-release) |
| **CarPlay setup guide** | [bmw-cic-carplay](https://github.com/dommett/bmw-cic-carplay)<br>dommett | 203 | The main English CarPlay guide: requirements, compatibility reports and known problems. |  | Not stated | Updated 2026-12-18 |
| **Turn arrows in the head-up display** | [bmw-cic-hud-carplay](https://github.com/Pedro98XX/bmw-cic-hud-carplay)<br>Pedro98XX | 74 | Turn arrows, street and distance from Apple Maps, Google Maps and Waze on the factory head-up display. *Tested versions differ by car, so check the README's table. README in German and English.* | ✅ Yes | GPL-3.0 | V1.6, 2027-01-01 (pre-release) |

## Diagnostics and car functions

Some of these change the car. Read the notes.

| For | Project | Stars | What it does | Car-tested | Licence | Latest |
| --- | --- | --- | --- | --- | --- | --- |
| **Fault codes** | [cic-bmw-diagnostics](https://github.com/josemalm32/cic-bmw-diagnostics)<br>josemalm32 | 69 | Reads the fault memory of every control unit, with BMW's own texts, and can clear it. *Clears fault codes. Needs CFW. Reading was tried in a parked E90 with 0.5.0, clearing was not. Doesn't work on Asian CICs yet.* | 🟡 Partly | PolyForm Noncommercial | v0.5.2, 2026-12-29 (pre-release) |
| **xDrive** | [cic-xdrive](https://github.com/josemalm32/cic-xdrive)<br>josemalm32 | 60 | Shows transfer case data and can switch xDrive off for the current ignition cycle. *⚠️ Changes how the car drives. Switching has not been confirmed on any car, and owners report that it doesn't work. Needs CFW.* | 🧪 No | PolyForm Noncommercial | v0.8.7, 2026-12-31 (pre-release) |
| **Parking menu and camera** | [bmw-e60-parkmenu](https://github.com/mr-perfekt/bmw-e60-parkmenu)<br>mr-perfekt | 8 | The parking menu of later BMWs on the E60 generation, with a window for a rear view camera. *Tested in one car. With BMW's own camera unit the picture goes black after about five seconds.* | ✅ Yes | GPL-3.0 | v0.3, 2026-12-29 |
| **Speed limits in the head-up display** | [bmw-e60-hud-sli](https://github.com/mr-perfekt/bmw-e60-hud-sli)<br>mr-perfekt | 3 | Speed limit sign on the factory head-up display of the E60 generation, from BMW's own map data. *In use in the author's E63. Only for HmiMain build B1107-501-1121A. No sign while BMW's navigation guides.* | ✅ Yes | GPL-3.0 | v1.1, 2026-12-27 |
| **Rear view camera on the E91** | [bmw-cic-rvc](https://github.com/alexs2695/bmw-cic-rvc)<br>alexs2695 | 2 | Adds a rear view camera next to the factory parking sensors, with guide lines that follow the steering wheel. *⚠️ Experimental: only run in an emulator, not in a car yet, and removing it from a real CIC is untested too. Only for an E91 with HmiMain build B1009-500-1019C and parking sensors front and rear.* | 🧪 No | GPL-3.0 | v0.6.0, 2026-12-31 |

## Media, sound and looks

| For | Project | Stars | What it does | Car-tested | Licence | Latest |
| --- | --- | --- | --- | --- | --- | --- |
| **Chimes and parking sounds** | [nbt-evo-chimes-cic](https://github.com/dxdragos1/nbt-evo-chimes-cic)<br>dxdragos1 | 21 | Pick G-series, BMW i, MINI, Rolls-Royce or original chimes in the CIC's settings, and G-series parking sounds. *Version 2.0 writes to the boot image for the parking sounds. The car tests listed are for version 1.* | ✅ Yes | MIT | v1.0.1, 2026-12-28 |
| **NBT look for the menus** | [cic-nbt-reskin](https://github.com/danislav0271/cic-nbt-reskin)<br>danislav0271 | 18 | Gives the CIC's menus, split screen and sport displays the look and movements of the newer NBT. *Tested in one F30 with HmiMain build B1107-501-1123S; three other 1123 builds only in an emulator. You can switch back to the original look in the settings.* | ✅ Yes | MIT (code only) | v0.11.23, 2027-01-01 |
| **Volume bar** | [cic-tools](https://github.com/AmirKhamesy/cic-tools)<br>AmirKhamesy | 17 | Volume bar on top of the BMW menus and CarPlay. *Tested on an F30.* | ✅ Yes | Not stated | v0.6.0, 2026-12-24 |
| **BMW Online replacement** | [CICPortal](https://github.com/superwofy/CICPortal)<br>superwofy | 10 | A home-made replacement for BMW Online: news, weather and search over Bluetooth tethering. *Archived. You run your own server.* | ❔ Not stated | GPL-3.0 | Updated 2023-09-12 |
| **Videos from USB** | [bmw-cic-videos](https://github.com/Kaminski-Lab/bmw-cic-videos)<br>Kaminski-Lab | 9 | Plays your own videos from a USB stick, with sound and iDrive control. *Tested on an X5 E70. Watch only while parked.* | ✅ Yes | PolyForm Noncommercial | v1.4.7, 2026-12-24 |
| **Boot picture** | [cic-bootscreen](https://github.com/klappstuhlpy/cic-bootscreen)<br>klappstuhlpy | 9 | Replaces the start picture with an NBT one or your own. *⚠️ Can brick the unit: it writes to the flash the CIC starts from. Tested on one F25, and going back to the original has not been tried in a car.* | 🟡 Partly | See repository | v0.1.0, 2026-12-30 |
| **Bluetooth music without a Combox** | [eseries-cic-plugins-project](https://github.com/Maseg535/eseries-cic-plugins-project)<br>Maseg535 | 4 | Bluetooth music with covers, calls, split screen widgets and map colours for E-series cars. *Beta, tested in one car. Needs a USB Bluetooth adapter. Partly in Russian.* No source code. | ✅ Yes | Free, noncommercial | v0.9.10-beta, 2026-12-31 (pre-release) |
| **Song titles in the head-up display** | [bmw-e60-hud-info](https://github.com/mr-perfekt/bmw-e60-hud-info)<br>mr-perfekt | 4 | Title and artist on the factory head-up display of the E60 generation. *In use in the author's E63. Only for HmiMain build B1107-501-1121A.* | ✅ Yes | GPL-3.0 | v1.0, 2026-12-27 |
| **Games** | [cic-games](https://github.com/robfenlon/cic-games)<br>robfenlon | 1 | Bricks, Snake, Blocks, Solitaire and the card game Caratro, played with the iDrive controller. *Version 0.1.1 ran in an F10; Caratro came later. Needs CFW. Only for passengers or while parked.* | ✅ Yes | See repository | 0.2.0, 2026-12-31 |

## Developer tools

| For | Project | Stars | What it does | Licence | Latest |
| --- | --- | --- | --- | --- | --- |
| **Emulator** | [IDEmu](https://github.com/herrbimmer/IDEmu)<br>herrbimmer | 309 | Runs the CIC and other iDrive generations on macOS and Windows. You bring your own firmware. | PolyForm Noncommercial | v0.3.0, 2027-01-01 |
| **Convert iDrive music backups** | [BMC](https://github.com/sivu22/BMC)<br>sivu22 | 22 | Converts music and video backups made by iDrive back to normal files. *Tested with CIC and NBT Evo ID4 files.* | MIT | Updated 2026-04-26 |
| **CAN bus reference** | [BMW-E-Series-CIC-CAN-Bus-Database](https://github.com/mihaigabriel620/BMW-E-Series-CIC-CAN-Bus-Database)<br>mihaigabriel620 | 11 | CAN messages, signals and timing of the E-series CIC, as documentation and a DBC file. | MIT | Updated 2026-11-28 |
| **Edit menu images and screens** | [CIC-ResDB-Studio](https://github.com/Seremo/CIC-ResDB-Studio)<br>Seremo | 8 | Opens, edits and repacks the CIC's resource databases: images and screens. *First release, tried on one dataset.* | Not stated | v0.0.1, 2026-12-15 |
| **E60 head-up display emulator** | [bmw-e60-hud-emulator](https://github.com/mr-perfekt/bmw-e60-hud-emulator)<br>mr-perfekt | 1 | Runs the original firmware of the E60 head-up display. You bring your own files. | GPL-2.0 | Updated 2026-12-29 |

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
