# Arkansas: what is mapped, and what is missing

This folder holds Tocqueville's record of Arkansas: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Arkansas listed in tocqueville/places/data/AR/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| statutes | [official site](https://www.lexisnexis.com/hottopics/arcode/) | unverifiable | No way written yet. In the way: lexisnexis.com blocked by fetch policy | Not published as a whole code |
| Code of Arkansas Rules | [official site](https://www.sos.arkansas.gov/rules-and-regulations) | HTML | Whole-code download: [Index + image files (PDF) via Information Network of Arkansas (fee-based subscription); historical file 1977-01-01 through 2008-12-31, then monthly files posted each Monday following the last day of the month; no single current-through date shown](https://www.sos.arkansas.gov/rules-regulations/bulk-data-download) | Yes, 22,299 sections (Code of Arkansas Rules as saved 23 to 25 Oct 2026) |
| Constitution of Arkansas | [official site](https://www.arkleg.state.ar.us/Home/FTPDocument?path=%2FConstitution%2FArkansasConstitution1874.pdf) | not known | Already saved by the project's own builder | Yes, 582 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Arkansas Register (Secretary of State monthly PDF) and Legislative Council rules subcommittee agendas | [official site](https://www.sos.arkansas.gov/rules-regulations/arkansas-register) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.arkansashouse.org/watch-live/) | Sliq or Harmony | The site offers downloads |
| Joint and interim committees | [recordings](https://www.arkleg.state.ar.us/Calendars/Meetings) | Sliq or Harmony | The site offers downloads |
| Senate | [recordings](https://senate.arkansas.gov/) | Sliq or Harmony | The site offers downloads |
| Arkansas Public Service Commission (APSC) | not mapped |  |  |

The file lists 41 committees: 36 have a recordings page or an example recording mapped, and 36 of those have a known way to download them.

The state's own file is [state-05-arkansas.yaml](state-05-arkansas.yaml).

## Local governments

Arkansas has 576 local governments: 315 cities, 186 towns, 75 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 517 | 57 | 2 | 0 |
| Meeting agendas | 471 | 69 | 3 | 33 |
| Meeting video | 523 | 4 | 37 | 12 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 50 | the vendor refuses scripts |
| [YouTube](../../VENDORS.md#youtube) | 45 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 15 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 6 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 4 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 2 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 2 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 1 | a script can download it |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Little Rock | city | 206,427 | zoning answer, boards | [place-0541000-little-rock.yaml](place-0541000-little-rock.yaml) |
| Craighead County | county | 116,957 | meeting video | [county-05031-craighead-county.yaml](county-05031-craighead-county.yaml) |
| Fayetteville | city | 106,623 | zoning answer | [place-0523290-fayetteville.yaml](place-0523290-fayetteville.yaml) |
| Fort Smith | city | 90,855 | zoning answer, code, boards, meeting video | [place-0524550-fort-smith.yaml](place-0524550-fort-smith.yaml) |
| Springdale | city | 90,685 | zoning answer, code, boards | [place-0566080-springdale.yaml](place-0566080-springdale.yaml) |
| Jonesboro | city | 83,296 | zoning answer, meeting video | [place-0535710-jonesboro.yaml](place-0535710-jonesboro.yaml) |
| White County | county | 80,085 | agenda page, meeting video | [county-05145-white-county.yaml](county-05145-white-county.yaml) |
| Rogers | city | 76,956 | zoning answer, code, meeting video | [place-0560410-rogers.yaml](place-0560410-rogers.yaml) |
| Lonoke County | county | 76,664 | code, boards, agenda page, meeting video | [county-05085-lonoke-county.yaml](county-05085-lonoke-county.yaml) |
| Conway | city | 72,328 | zoning answer, code, boards | [place-0515190-conway.yaml](place-0515190-conway.yaml) |
| North Little Rock | city | 65,120 | zoning answer, code, boards, agenda page | [place-0550450-north-little-rock.yaml](place-0550450-north-little-rock.yaml) |
| Pope County | county | 64,976 | code | [county-05115-pope-county.yaml](county-05115-pope-county.yaml) |
| Bentonville | city | 63,057 | zoning answer, code | [place-0505320-bentonville.yaml](place-0505320-bentonville.yaml) |
| Jefferson County | county | 62,987 | code, agenda page | [county-05069-jefferson-county.yaml](county-05069-jefferson-county.yaml) |
| Crawford County | county | 62,657 | code, agenda page, meeting video | [county-05033-crawford-county.yaml](county-05033-crawford-county.yaml) |
| Greene County | county | 47,411 | agenda page, meeting video | [county-05055-greene-county.yaml](county-05055-greene-county.yaml) |
| Crittenden County | county | 46,210 | boards, meeting video | [county-05035-crittenden-county.yaml](county-05035-crittenden-county.yaml) |
| Baxter County | county | 42,982 | code | [county-05005-baxter-county.yaml](county-05005-baxter-county.yaml) |
| Miller County | county | 42,357 | agenda page | [county-05091-miller-county.yaml](county-05091-miller-county.yaml) |
| Benton | city | 38,898 | zoning answer, code, meeting video | [place-0505290-benton.yaml](place-0505290-benton.yaml) |
| Independence County | county | 38,785 | code, agenda page, meeting video | [county-05063-independence-county.yaml](county-05063-independence-county.yaml) |
| Boone County | county | 38,628 | code, agenda page, meeting video | [county-05009-boone-county.yaml](county-05009-boone-county.yaml) |
| Pine Bluff | city | 38,213 | zoning answer, code, boards, meeting video | [place-0555310-pine-bluff.yaml](place-0555310-pine-bluff.yaml) |
| Hot Springs | city | 37,979 | zoning answer, code, boards | [place-0533400-hot-springs.yaml](place-0533400-hot-springs.yaml) |
| Mississippi County | county | 37,828 | code | [county-05093-mississippi-county.yaml](county-05093-mississippi-county.yaml) |

### Mapped, but no way to download yet

112 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Pulaski County | 404,611 | code of ordinances, meeting agendas | municode, Swagit | [county-05119-pulaski-county.yaml](county-05119-pulaski-county.yaml) |
| Benton County | 332,554 | code of ordinances, meeting agendas, meeting video | municode, own site, Facebook | [county-05007-benton-county.yaml](county-05007-benton-county.yaml) |
| Washington County | 271,213 | code of ordinances, meeting agendas | municode, own site | [county-05143-washington-county.yaml](county-05143-washington-county.yaml) |
| Little Rock | 206,427 | code of ordinances, meeting agendas | municode, own site | [place-0541000-little-rock.yaml](place-0541000-little-rock.yaml) |
| Faulkner County | 133,979 | code of ordinances, meeting agendas | municode, own site | [county-05045-faulkner-county.yaml](county-05045-faulkner-county.yaml) |
| Saline County | 133,288 | code of ordinances, meeting agendas | municode, own site | [county-05125-saline-county.yaml](county-05125-saline-county.yaml) |
| Sebastian County | 130,641 | code of ordinances, meeting agendas, meeting video | american legal, own site, Audio file | [county-05131-sebastian-county.yaml](county-05131-sebastian-county.yaml) |
| Craighead County | 116,957 | code of ordinances, meeting agendas | municode, own site | [county-05031-craighead-county.yaml](county-05031-craighead-county.yaml) |
| Fayetteville | 106,623 | code of ordinances | municode | [place-0523290-fayetteville.yaml](place-0523290-fayetteville.yaml) |
| Garland County | 99,695 | code of ordinances | municode | [county-05051-garland-county.yaml](county-05051-garland-county.yaml) |
| Fort Smith | 90,855 | meeting agendas | own site | [place-0524550-fort-smith.yaml](place-0524550-fort-smith.yaml) |
| Jonesboro | 83,296 | code of ordinances | municode | [place-0535710-jonesboro.yaml](place-0535710-jonesboro.yaml) |
| White County | 80,085 | code of ordinances | municode | [county-05145-white-county.yaml](county-05145-white-county.yaml) |
| Pope County | 64,976 | meeting agendas | own site | [county-05115-pope-county.yaml](county-05115-pope-county.yaml) |
| Greene County | 47,411 | code of ordinances | municode | [county-05055-greene-county.yaml](county-05055-greene-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
