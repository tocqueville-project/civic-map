# Maine: what is mapped, and what is missing

This folder holds Tocqueville's record of Maine: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Maine listed in tocqueville/places/data/ME/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Maine Revised Statutes | [official site](https://legislature.maine.gov/statutes/) | PDF (HTML and Word also offered on TOC) | Already saved by the project's own builder | Yes, 46,484 sections (Revisor of Statutes' title PDFs as saved 14 Oct 2026) |
| Code of Maine Rules | [official site](https://www.maine.gov/sos/cec/rules/rules.html) | Word (docx), some PDF | Already saved by the project's own builder | Yes, 8,512 sections (Secretary of State's rule chapter files as saved 15 Oct 2026) |
| Constitution of Maine | [official site](https://legislature.maine.gov/doc/10674) | not known | Already saved by the project's own builder | Yes, 143 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Maine Secretary of State weekly rulemaking notices | [official site](https://www.maine.gov/sos/rulemaking/notices/rulemaking-notices-current) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://legislature.maine.gov/audio/) | Sliq or Harmony | The site offers downloads |
| Joint and interim committees | [recordings](https://legislature.maine.gov/audio/) | Sliq or Harmony | The site offers downloads |
| Senate | [recordings](https://legislature.maine.gov/audio/) | Sliq or Harmony | The site offers downloads |
| Maine Public Utilities Commission (MPUC) | [recordings](https://boxcast.tv/channel/iyzf05zfuugzp7qqixvr) | other | No way written yet |

The file lists 33 committees: 23 have a recordings page or an example recording mapped, and 23 of those have a known way to download them.

The state's own file is [state-23-maine.yaml](state-23-maine.yaml).

## Local governments

Maine has 498 local governments: 430 towns, 29 plantations, 23 cities, 16 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 455 | 4 | 39 | 0 |
| Meeting agendas | 394 | 49 | 19 | 36 |
| Meeting video | 434 | 3 | 57 | 4 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 56 | a script can download it, within limits |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 39 | a script can download it |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 35 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 6 | a script can download it |
| [Vimeo](../../VENDORS.md#vimeo) | 4 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 4 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [Cablecast](../../VENDORS.md#cablecast) | 1 | a script can download it |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Cumberland County | county | 317,222 | code | [county-23005-cumberland-county.yaml](county-23005-cumberland-county.yaml) |
| York County | county | 222,434 | code | [county-23031-york-county.yaml](county-23031-york-county.yaml) |
| Penobscot County | county | 157,967 | zoning answer, code, boards | [county-23019-penobscot-county.yaml](county-23019-penobscot-county.yaml) |
| Kennebec County | county | 129,067 | code | [county-23011-kennebec-county.yaml](county-23011-kennebec-county.yaml) |
| Androscoggin County | county | 116,487 | code | [county-23001-androscoggin-county.yaml](county-23001-androscoggin-county.yaml) |
| Portland | city | 69,911 | zoning answer, code, meeting video | [place-2360545-portland.yaml](place-2360545-portland.yaml) |
| Aroostook County | county | 66,609 | code, meeting video | [county-23003-aroostook-county.yaml](county-23003-aroostook-county.yaml) |
| Oxford County | county | 60,346 | code, agenda page | [county-23017-oxford-county.yaml](county-23017-oxford-county.yaml) |
| Hancock County | county | 57,171 | zoning answer, code, boards | [county-23009-hancock-county.yaml](county-23009-hancock-county.yaml) |
| Somerset County | county | 51,620 | code, agenda page | [county-23025-somerset-county.yaml](county-23025-somerset-county.yaml) |
| Knox County | county | 41,117 | code | [county-23013-knox-county.yaml](county-23013-knox-county.yaml) |
| Waldo County | county | 40,693 | code, meeting video | [county-23027-waldo-county.yaml](county-23027-waldo-county.yaml) |
| Lewiston | city | 38,866 | zoning answer, code, boards, agenda page | [place-2338740-lewiston.yaml](place-2338740-lewiston.yaml) |
| Sagadahoc County | county | 37,979 | code | [county-23023-sagadahoc-county.yaml](county-23023-sagadahoc-county.yaml) |
| Lincoln County | county | 36,595 | code | [county-23015-lincoln-county.yaml](county-23015-lincoln-county.yaml) |
| Bangor | city | 32,518 | zoning answer | [place-2302795-bangor.yaml](place-2302795-bangor.yaml) |
| Washington County | county | 31,334 | code, meeting video | [county-23029-washington-county.yaml](county-23029-washington-county.yaml) |
| Franklin County | county | 30,824 | code | [county-23007-franklin-county.yaml](county-23007-franklin-county.yaml) |
| South Portland | city | 27,007 | zoning answer, code, boards, agenda page, meeting video | [place-2371990-south-portland.yaml](place-2371990-south-portland.yaml) |
| Auburn | city | 25,441 | zoning answer, code | [place-2302060-auburn.yaml](place-2302060-auburn.yaml) |
| Town of Scarborough | town | 24,547 | zoning answer, code, boards, agenda page, meeting video | [cousub-2300566145-town-of-scarborough.yaml](cousub-2300566145-town-of-scarborough.yaml) |
| Town of Brunswick | town | 23,055 | zoning answer, code | [cousub-2300508430-town-of-brunswick.yaml](cousub-2300508430-town-of-brunswick.yaml) |
| Sanford | city | 22,663 | zoning answer, boards | [place-2365725-sanford.yaml](place-2365725-sanford.yaml) |
| Biddeford | city | 22,399 | zoning answer | [place-2304860-biddeford.yaml](place-2304860-biddeford.yaml) |
| Westbrook | city | 21,565 | zoning answer, meeting video | [place-2382105-westbrook.yaml](place-2382105-westbrook.yaml) |

### Mapped, but no way to download yet

55 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| York County | 222,434 | meeting agendas | own site | [county-23031-york-county.yaml](county-23031-york-county.yaml) |
| Kennebec County | 129,067 | meeting agendas, meeting video | own site, Audio file | [county-23011-kennebec-county.yaml](county-23011-kennebec-county.yaml) |
| Aroostook County | 66,609 | meeting agendas | own site | [county-23003-aroostook-county.yaml](county-23003-aroostook-county.yaml) |
| Hancock County | 57,171 | meeting agendas | own site | [county-23009-hancock-county.yaml](county-23009-hancock-county.yaml) |
| Sagadahoc County | 37,979 | meeting video | county website (townhallstreams.com) | [county-23023-sagadahoc-county.yaml](county-23023-sagadahoc-county.yaml) |
| Lincoln County | 36,595 | meeting agendas | own site | [county-23015-lincoln-county.yaml](county-23015-lincoln-county.yaml) |
| Washington County | 31,334 | meeting agendas | own site | [county-23029-washington-county.yaml](county-23029-washington-county.yaml) |
| Franklin County | 30,824 | meeting agendas | own site | [county-23007-franklin-county.yaml](county-23007-franklin-county.yaml) |
| Sanford | 22,663 | meeting agendas | own site | [place-2365725-sanford.yaml](place-2365725-sanford.yaml) |
| Piscataquis County | 17,409 | meeting agendas | own site | [county-23021-piscataquis-county.yaml](county-23021-piscataquis-county.yaml) |
| Town of Orono | 12,421 | code of ordinances | municode | [cousub-2301955565-town-of-orono.yaml](cousub-2301955565-town-of-orono.yaml) |
| Town of Topsham | 9,982 | meeting agendas | own site | [cousub-2302376960-town-of-topsham.yaml](cousub-2302376960-town-of-topsham.yaml) |
| Town of Lisbon | 9,919 | code of ordinances | municode | [cousub-2300140035-town-of-lisbon.yaml](cousub-2300140035-town-of-lisbon.yaml) |
| Town of Old Orchard Beach | 9,533 | code of ordinances | municode | [cousub-2303155085-town-of-old-orchard-beach.yaml](cousub-2303155085-town-of-old-orchard-beach.yaml) |
| Town of Yarmouth | 9,062 | meeting video | TelVue | [cousub-2300587845-town-of-yarmouth.yaml](cousub-2300587845-town-of-yarmouth.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
