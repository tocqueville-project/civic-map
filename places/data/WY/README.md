# Wyoming: what is mapped, and what is missing

This folder holds Tocqueville's record of Wyoming: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Wyoming listed in tocqueville/places/data/WY/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Wyoming Statutes | [official site](https://wyoleg.gov/StateStatutes/StatutesConstitution) | HTML (gateway); PDF (committee prints) | Already saved by the project's own builder | Yes, 15,518 sections (Legislative Service Office title PDFs, July 2026 (saved 17 Oct 2026)) |
| Wyoming Administrative Rules | [official site](https://rules.wyo.gov/) | HTML (web app; rules viewable/downloadable per help docs) | Already saved by the project's own builder | Yes, 15,009 sections (Secretary of State's current rules as saved 17 Oct 2026) |
| Constitution of Wyoming | [official site](https://sos.wyo.gov/Forms/Publications/WYConstitution.pdf) | not known | Already saved by the project's own builder | Yes, 310 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Wyoming rules system (Secretary of State, rules.wyo.gov) | [official site](https://rules.wyo.gov/Search.aspx?mode=5) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.youtube.com/@WyomingLegislature) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.youtube.com/@WyomingLegislature) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/@WyomingLegislature) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Wyoming Public Service Commission | [recordings](https://www.youtube.com/channel/UCmZFdE39JChIwBLODjQEgAA) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 29 committees: 27 have a recordings page or an example recording mapped, and 27 of those have a known way to download them.

The state's own file is [state-56-wyoming.yaml](state-56-wyoming.yaml).

## Local governments

Wyoming has 122 local governments: 80 towns, 23 counties, 19 cities.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 99 | 17 | 6 | 0 |
| Meeting agendas | 61 | 38 | 2 | 21 |
| Meeting video | 99 | 3 | 16 | 4 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 18 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 12 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 10 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 6 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 5 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 3 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 1 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Laramie County | county | 102,938 | code | [county-56021-laramie-county.yaml](county-56021-laramie-county.yaml) |
| Natrona County | county | 80,526 | zoning answer, code | [county-56025-natrona-county.yaml](county-56025-natrona-county.yaml) |
| Cheyenne | city | 66,507 | zoning answer, boards | [place-5613900-cheyenne.yaml](place-5613900-cheyenne.yaml) |
| Casper | city | 58,771 | zoning answer | [place-5613150-casper.yaml](place-5613150-casper.yaml) |
| Sweetwater County | county | 41,267 | code, agenda page | [county-56037-sweetwater-county.yaml](county-56037-sweetwater-county.yaml) |
| Fremont County | county | 39,464 | zoning answer, code | [county-56013-fremont-county.yaml](county-56013-fremont-county.yaml) |
| Albany County | county | 38,558 | zoning answer, code | [county-56001-albany-county.yaml](county-56001-albany-county.yaml) |
| Gillette | city | 34,024 | zoning answer, code, boards, meeting video | [place-5631855-gillette.yaml](place-5631855-gillette.yaml) |
| Sheridan County | county | 33,241 | zoning answer, code | [county-56033-sheridan-county.yaml](county-56033-sheridan-county.yaml) |
| Laramie | city | 32,284 | zoning answer, code | [place-5645050-laramie.yaml](place-5645050-laramie.yaml) |
| Park County | county | 31,171 | zoning answer, code | [county-56029-park-county.yaml](county-56029-park-county.yaml) |
| Rock Springs | city | 22,936 | zoning answer | [place-5667235-rock-springs.yaml](place-5667235-rock-springs.yaml) |
| Lincoln County | county | 21,180 | zoning answer, code, boards, meeting video | [county-56023-lincoln-county.yaml](county-56023-lincoln-county.yaml) |
| Uinta County | county | 20,728 | code, meeting video | [county-56041-uinta-county.yaml](county-56041-uinta-county.yaml) |
| Sheridan | city | 20,015 | zoning answer, code, boards, meeting video | [place-5669845-sheridan.yaml](place-5669845-sheridan.yaml) |
| Carbon County | county | 14,013 | code, boards, agenda page | [county-56007-carbon-county.yaml](county-56007-carbon-county.yaml) |
| Converse County | county | 13,824 | zoning answer, code, meeting video | [county-56009-converse-county.yaml](county-56009-converse-county.yaml) |
| Goshen County | county | 12,640 | code, meeting video | [county-56015-goshen-county.yaml](county-56015-goshen-county.yaml) |
| Big Horn County | county | 12,024 | code, meeting video | [county-56003-big-horn-county.yaml](county-56003-big-horn-county.yaml) |
| Evanston | city | 11,705 | zoning answer, meeting video | [place-5625620-evanston.yaml](place-5625620-evanston.yaml) |
| Green River | city | 11,450 | zoning answer | [place-5633740-green-river.yaml](place-5633740-green-river.yaml) |
| Riverton | city | 10,910 | zoning answer, boards | [place-5666220-riverton.yaml](place-5666220-riverton.yaml) |
| Jackson | town | 10,720 | zoning answer, boards, meeting video | [place-5640120-jackson.yaml](place-5640120-jackson.yaml) |
| Cody | city | 10,377 | zoning answer, code, boards, meeting video | [place-5615760-cody.yaml](place-5615760-cody.yaml) |
| Sublette County | county | 8,929 | zoning answer, code | [county-56035-sublette-county.yaml](county-56035-sublette-county.yaml) |

### Mapped, but no way to download yet

50 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Cheyenne | 66,507 | code of ordinances, meeting agendas | municode, own site | [place-5613900-cheyenne.yaml](place-5613900-cheyenne.yaml) |
| Casper | 58,771 | code of ordinances | municode | [place-5613150-casper.yaml](place-5613150-casper.yaml) |
| Campbell County | 48,145 | code of ordinances, meeting video | own site, county website (www.campbellcountywy.gov) | [county-56005-campbell-county.yaml](county-56005-campbell-county.yaml) |
| Fremont County | 39,464 | meeting agendas | own site | [county-56013-fremont-county.yaml](county-56013-fremont-county.yaml) |
| Gillette | 34,024 | meeting agendas | own site | [place-5631855-gillette.yaml](place-5631855-gillette.yaml) |
| Park County | 31,171 | meeting agendas | own site | [county-56029-park-county.yaml](county-56029-park-county.yaml) |
| Teton County | 23,333 | code of ordinances | other | [county-56039-teton-county.yaml](county-56039-teton-county.yaml) |
| Rock Springs | 22,936 | code of ordinances | american legal | [place-5667235-rock-springs.yaml](place-5667235-rock-springs.yaml) |
| Sheridan | 20,015 | meeting agendas | own site | [place-5669845-sheridan.yaml](place-5669845-sheridan.yaml) |
| Carbon County | 14,013 | meeting video | county website (www.carboncountywy.gov) | [county-56007-carbon-county.yaml](county-56007-carbon-county.yaml) |
| Big Horn County | 12,024 | meeting agendas | own site | [county-56003-big-horn-county.yaml](county-56003-big-horn-county.yaml) |
| Green River | 11,450 | code of ordinances | municode | [place-5633740-green-river.yaml](place-5633740-green-river.yaml) |
| Jackson | 10,720 | code of ordinances, meeting agendas | municode, own site | [place-5640120-jackson.yaml](place-5640120-jackson.yaml) |
| Cody | 10,377 | meeting agendas | own site | [place-5615760-cody.yaml](place-5615760-cody.yaml) |
| Platte County | 8,634 | meeting agendas | EvoGov | [county-56031-platte-county.yaml](county-56031-platte-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
