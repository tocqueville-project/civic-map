# Nevada: what is mapped, and what is missing

This folder holds Tocqueville's record of Nevada: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Nevada listed in tocqueville/places/data/NV/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Nevada Revised Statutes | [official site](https://www.leg.state.nv.us/nrs/) | HTML | Already saved by the project's own builder | Yes, 49,744 sections (Legislative Counsel Bureau chapter pages as saved 14 and 17 Oct 2026) |
| Nevada Administrative Code | [official site](https://www.leg.state.nv.us/nac/) | HTML | Already saved by the project's own builder | Yes, 28,746 sections (Legislative Counsel Bureau NAC chapter pages as saved 14 Oct 2026) |
| Constitution of Nevada | [official site](https://www.leg.state.nv.us/Const/NvConst.html) | not known | Already saved by the project's own builder | Yes, 224 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Nevada Register of Administrative Regulations (Legislative Counsel Bureau) | [official site](https://www.leg.state.nv.us/Register/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| Assembly | [recordings](https://www.leg.state.nv.us/Video/) | Sliq or Harmony | The site offers downloads |
| Joint and interim committees | [recordings](https://www.leg.state.nv.us/Video/) | Sliq or Harmony | The site offers downloads |
| Senate | [recordings](https://www.leg.state.nv.us/Video/) | Sliq or Harmony | The site offers downloads |
| Public Utilities Commission of Nevada | [recordings](https://pucnv.granicus.com/ViewPublisher.php?view_id=1) | Granicus | [Granicus video (ViewPublisher) guide](../../VENDORS.md#granicus): a script can download it, within limits |

The file lists 27 committees: 27 have a recordings page or an example recording mapped, and 27 of those have a known way to download them.

The state's own file is [state-32-nevada.yaml](state-32-nevada.yaml).

## Local governments

Nevada has 35 local governments: 19 cities, 16 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 14 | 21 | 0 | 0 |
| Meeting agendas | 8 | 11 | 8 | 8 |
| Meeting video | 16 | 0 | 15 | 4 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 14 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 12 | the vendor refuses scripts |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 9 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 6 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 6 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 1 | a script can download it |
| [PrimeGov](../../VENDORS.md#primegov) | 1 | the vendor asks scripts to stay away |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Las Vegas | city | 679,817 | zoning answer, code, boards, agenda page | [place-3240000-las-vegas.yaml](place-3240000-las-vegas.yaml) |
| Henderson | city | 353,289 | zoning answer, code, boards, agenda page, meeting video | [place-3231900-henderson.yaml](place-3231900-henderson.yaml) |
| North Las Vegas | city | 296,653 | zoning answer, code, boards | [place-3251800-north-las-vegas.yaml](place-3251800-north-las-vegas.yaml) |
| Reno | city | 283,621 | zoning answer, boards | [place-3260600-reno.yaml](place-3260600-reno.yaml) |
| Sparks | city | 111,902 | zoning answer, boards | [place-3268400-sparks.yaml](place-3268400-sparks.yaml) |
| Lyon County | county | 65,088 | zoning answer | [county-32019-lyon-county.yaml](county-32019-lyon-county.yaml) |
| Nye County | county | 57,336 | zoning answer | [county-32023-nye-county.yaml](county-32023-nye-county.yaml) |
| Elko County | county | 54,815 | zoning answer | [county-32007-elko-county.yaml](county-32007-elko-county.yaml) |
| Fernley | city | 26,214 | zoning answer, boards | [place-3224900-fernley.yaml](place-3224900-fernley.yaml) |
| Mesquite | city | 24,001 | zoning answer, boards, agenda page | [place-3246000-mesquite.yaml](place-3246000-mesquite.yaml) |
| Elko | city | 21,019 | zoning answer, code, boards, agenda page, meeting video | [place-3222500-elko.yaml](place-3222500-elko.yaml) |
| Humboldt County | county | 17,267 | zoning answer, code | [county-32013-humboldt-county.yaml](county-32013-humboldt-county.yaml) |
| Boulder City | city | 14,884 | zoning answer, boards | [place-3206500-boulder-city.yaml](place-3206500-boulder-city.yaml) |
| Fallon | city | 9,570 | zoning answer, code, meeting video | [place-3224100-fallon.yaml](place-3224100-fallon.yaml) |
| White Pine County | county | 8,661 | meeting video | [county-32033-white-pine-county.yaml](county-32033-white-pine-county.yaml) |
| Winnemucca | city | 8,307 | zoning answer, code, boards, agenda page, meeting video | [place-3284800-winnemucca.yaml](place-3284800-winnemucca.yaml) |
| Lander County | county | 5,872 | zoning answer | [county-32015-lander-county.yaml](county-32015-lander-county.yaml) |
| West Wendover | city | 4,576 | zoning answer, code, boards, agenda page, meeting video | [place-3283730-west-wendover.yaml](place-3283730-west-wendover.yaml) |
| Mineral County | county | 4,407 | zoning answer, boards, meeting video | [county-32021-mineral-county.yaml](county-32021-mineral-county.yaml) |
| Lincoln County | county | 4,320 | zoning answer, boards, meeting video | [county-32017-lincoln-county.yaml](county-32017-lincoln-county.yaml) |
| Storey County | county | 4,260 | zoning answer | [county-32029-storey-county.yaml](county-32029-storey-county.yaml) |
| Ely | city | 3,946 | zoning answer, code, boards, agenda page, meeting video | [place-3223500-ely.yaml](place-3223500-ely.yaml) |
| Yerington | city | 3,227 | zoning answer, code, meeting video | [place-3285400-yerington.yaml](place-3285400-yerington.yaml) |
| Carlin | city | 2,011 | zoning answer, boards, meeting video | [place-3208900-carlin.yaml](place-3208900-carlin.yaml) |
| Eureka County | county | 1,867 | code, meeting video | [county-32011-eureka-county.yaml](county-32011-eureka-county.yaml) |

### Mapped, but no way to download yet

24 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Clark County | 2,407,226 | code of ordinances | municode | [county-32003-clark-county.yaml](county-32003-clark-county.yaml) |
| Washoe County | 509,386 | code of ordinances | municode | [county-32031-washoe-county.yaml](county-32031-washoe-county.yaml) |
| Reno | 283,621 | code of ordinances | municode | [place-3260600-reno.yaml](place-3260600-reno.yaml) |
| Sparks | 111,902 | code of ordinances, meeting agendas | municode, own site | [place-3268400-sparks.yaml](place-3268400-sparks.yaml) |
| Lyon County | 65,088 | code of ordinances | american legal | [county-32019-lyon-county.yaml](county-32019-lyon-county.yaml) |
| Carson | 58,571 | code of ordinances | municode | [place-3209700-carson.yaml](place-3209700-carson.yaml) |
| Nye County | 57,336 | code of ordinances | municode | [county-32023-nye-county.yaml](county-32023-nye-county.yaml) |
| Elko County | 54,815 | code of ordinances | american legal | [county-32007-elko-county.yaml](county-32007-elko-county.yaml) |
| Douglas County | 50,111 | code of ordinances | municode | [county-32005-douglas-county.yaml](county-32005-douglas-county.yaml) |
| Fernley | 26,214 | code of ordinances, meeting agendas | municode, own site | [place-3224900-fernley.yaml](place-3224900-fernley.yaml) |
| Churchill County | 25,851 | code of ordinances | municode | [county-32001-churchill-county.yaml](county-32001-churchill-county.yaml) |
| Mesquite | 24,001 | code of ordinances | american legal | [place-3246000-mesquite.yaml](place-3246000-mesquite.yaml) |
| Boulder City | 14,884 | code of ordinances, meeting agendas | municode, PrimeGov | [place-3206500-boulder-city.yaml](place-3206500-boulder-city.yaml) |
| White Pine County | 8,661 | code of ordinances | american legal | [county-32033-white-pine-county.yaml](county-32033-white-pine-county.yaml) |
| Pershing County | 6,421 | code of ordinances, meeting agendas | american legal, own site | [county-32027-pershing-county.yaml](county-32027-pershing-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
