# New York: what is mapped, and what is missing

This folder holds Tocqueville's record of New York: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for New York listed in tocqueville/places/data/NY/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| 136 codes | [official site](https://www.nysenate.gov/legislation/laws/ENV) | HTML | Whole-code download: [JSON API plus data feeds in XML, CSV, JSON; near-real-time updates; no single vintage date shown](https://legislation.nysenate.gov/) | Yes, 40,302 sections (['Open Legislation law version active 2014-09-22', 'Open Legislation law version active 2015-02-20', 'Open Legislation law version active 2016-12-09', 'Open Legislation law version active 2017-05-05', 'Open Legislation law version active 2017-07-07', 'Open Legislation law version active 2018-07-06', 'Open Legislation law version active 2019-12-20', 'Open Legislation law version active 2021-07-09', 'Open Legislation law version active 2022-12-16', 'Open Legislation law version active 2022-12-23', 'Open Legislation law version active 2023-04-28', 'Open Legislation law version active 2023-11-26', 'Open Legislation law version active 2024-02-16', 'Open Legislation law version active 2024-05-03', 'Open Legislation law version active 2024-09-20', 'Open Legislation law version active 2024-10-04', 'Open Legislation law version active 2024-10-18', 'Open Legislation law version active 2024-12-20', 'Open Legislation law version active 2025-01-17', 'Open Legislation law version active 2025-05-16', 'Open Legislation law version active 2025-05-23', 'Open Legislation law version active 2025-07-04', 'Open Legislation law version active 2025-08-15', 'Open Legislation law version active 2025-11-14', 'Open Legislation law version active 2025-11-28', 'Open Legislation law version active 2025-12-12', 'Open Legislation law version active 2025-12-19', 'Open Legislation law version active 2025-12-26', 'Open Legislation law version active 2026-01-09', 'Open Legislation law version active 2026-01-16', 'Open Legislation law version active 2026-02-06', 'Open Legislation law version active 2026-02-13', 'Open Legislation law version active 2026-02-20', 'Open Legislation law version active 2026-02-27', 'Open Legislation law version active 2026-03-20', 'Open Legislation law version active 2026-03-27', 'Open Legislation law version active 2026-04-03', 'Open Legislation law version active 2026-04-10', 'Open Legislation law version active 2026-04-17', 'Open Legislation law version active 2026-05-01', 'Open Legislation law version active 2026-05-08', 'Open Legislation law version active 2026-05-15', 'Open Legislation law version active 2026-05-29', 'Open Legislation law version active 2026-06-12', 'Open Legislation law version active 2026-06-19', 'Open Legislation law version active 2026-06-26', 'Open Legislation law version active 2026-07-03', 'Open Legislation law version active 2026-07-24', 'Open Legislation law version active 2026-07-31', 'Open Legislation law version active 2026-08-07', 'Open Legislation law version active 2026-08-21', 'Open Legislation law version active 2026-08-28', 'Open Legislation law version active 2026-09-04', 'Open Legislation law version active 2026-09-11', 'Open Legislation law version active 2026-09-18', 'Open Legislation law version active 2026-09-25', 'Open Legislation law version active 2026-10-02', 'Open Legislation law version active 2026-10-09', 'Open Legislation law version active 2026-10-16']) |
| agency rules | [official site](https://govt.westlaw.com/nycrr) | could not verify | No way written yet. In the way: 403 access-denied/bot protection on text fetch; rule pages likely require JavaScript and/or a session | No free official copy exists |
| New York State Constitution | [official site](https://legislation.nysenate.gov/api/3/laws/CNS?full=true) | not known | Already saved by the project's own builder | Yes, 202 sections (Open Legislation law version active 2026-06-05) |
| New York State Register (Department of State weekly PDF) | [official site](https://dos.ny.gov/state-register) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| Assembly | [recordings](https://www2.nyassembly.gov/av/search/) | legislature website video player | The site offers downloads |
| Joint and interim committees | [recordings](https://www.youtube.com/@NYSenate/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/@NYSenate/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Public Service Commission, staffed by the Department of Public Service (DPS) | [recordings](https://dps.ny.gov/calendar-hearings-0) |  | No way written yet |

The file lists 108 committees: 95 have a recordings page or an example recording mapped, and 95 of those have a known way to download them.

The state's own file is [state-36-new-york.yaml](state-36-new-york.yaml).

## Local governments

New York has 1,580 local governments: 929 towns, 532 villages, 62 cities, 57 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 858 | 5 | 717 | 0 |
| Meeting agendas | 1,235 | 197 | 45 | 103 |
| Meeting video | 1,390 | 7 | 160 | 23 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 717 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 171 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 94 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 18 | a script can download it |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 8 | not worked out yet |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 5 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 5 | a script can download it |
| [Vimeo](../../VENDORS.md#vimeo) | 4 | a script can download it, within limits |
| [Cablecast](../../VENDORS.md#cablecast) | 3 | a script can download it |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 2 | not worked out yet |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 2 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| New York | city | 8,584,629 | code | [place-3651000-new-york.yaml](place-3651000-new-york.yaml) |
| Nassau County | county | 1,398,939 | code | [county-36059-nassau-county.yaml](county-36059-nassau-county.yaml) |
| Erie County | county | 946,741 | code | [county-36029-erie-county.yaml](county-36029-erie-county.yaml) |
| Town of Hempstead | town | 795,734 | zoning answer, boards, agenda page, meeting video | [cousub-3605934000-town-of-hempstead.yaml](cousub-3605934000-town-of-hempstead.yaml) |
| Town of Brookhaven | town | 496,410 | zoning answer, boards | [cousub-3610310000-town-of-brookhaven.yaml](cousub-3610310000-town-of-brookhaven.yaml) |
| Onondaga County | county | 466,584 | code | [county-36067-onondaga-county.yaml](county-36067-onondaga-county.yaml) |
| Town of Islip | town | 340,867 | zoning answer, boards, agenda page, meeting video | [cousub-3610338000-town-of-islip.yaml](cousub-3610338000-town-of-islip.yaml) |
| Town of Oyster Bay | town | 301,115 | zoning answer, boards, agenda page, meeting video | [cousub-3605956000-town-of-oyster-bay.yaml](cousub-3605956000-town-of-oyster-bay.yaml) |
| Buffalo | city | 274,613 | zoning answer, meeting video | [place-3611000-buffalo.yaml](place-3611000-buffalo.yaml) |
| Town of North Hempstead | town | 238,982 | zoning answer | [cousub-3605953000-town-of-north-hempstead.yaml](cousub-3605953000-town-of-north-hempstead.yaml) |
| Oneida County | county | 226,392 | code | [county-36065-oneida-county.yaml](county-36065-oneida-county.yaml) |
| Town of Babylon | town | 219,766 | zoning answer, boards | [cousub-3610304000-town-of-babylon.yaml](cousub-3610304000-town-of-babylon.yaml) |
| Yonkers | city | 212,603 | zoning answer, meeting video | [place-3684000-yonkers.yaml](place-3684000-yonkers.yaml) |
| Niagara County | county | 208,912 | code | [county-36063-niagara-county.yaml](county-36063-niagara-county.yaml) |
| Rochester | city | 206,108 | zoning answer, boards | [place-3663000-rochester.yaml](place-3663000-rochester.yaml) |
| Town of Huntington | town | 205,891 | zoning answer, boards | [cousub-3610337000-town-of-huntington.yaml](cousub-3610337000-town-of-huntington.yaml) |
| Broome County | county | 195,736 | zoning answer, code, boards, meeting video | [county-36007-broome-county.yaml](county-36007-broome-county.yaml) |
| Schenectady County | county | 162,581 | code | [county-36093-schenectady-county.yaml](county-36093-schenectady-county.yaml) |
| Town of Ramapo | town | 161,564 | zoning answer, meeting video | [cousub-3608760510-town-of-ramapo.yaml](cousub-3608760510-town-of-ramapo.yaml) |
| Rensselaer County | county | 160,510 | code | [county-36083-rensselaer-county.yaml](county-36083-rensselaer-county.yaml) |
| Syracuse | city | 144,896 | zoning answer, code, boards, agenda page, meeting video | [place-3673000-syracuse.yaml](place-3673000-syracuse.yaml) |
| Town of Amherst | town | 130,442 | zoning answer, meeting video | [cousub-3602902000-town-of-amherst.yaml](cousub-3602902000-town-of-amherst.yaml) |
| Chautauqua County | county | 124,126 | code | [county-36013-chautauqua-county.yaml](county-36013-chautauqua-county.yaml) |
| Oswego County | county | 118,569 | code | [county-36075-oswego-county.yaml](county-36075-oswego-county.yaml) |
| Town of Smithtown | town | 116,847 | zoning answer, boards | [cousub-3610368000-town-of-smithtown.yaml](cousub-3610368000-town-of-smithtown.yaml) |

### Mapped, but no way to download yet

205 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Westchester County | 1,015,743 | code of ordinances | municode | [county-36119-westchester-county.yaml](county-36119-westchester-county.yaml) |
| Erie County | 946,741 | meeting agendas | own site | [county-36029-erie-county.yaml](county-36029-erie-county.yaml) |
| Monroe County | 750,506 | meeting agendas | own site | [county-36055-monroe-county.yaml](county-36055-monroe-county.yaml) |
| Onondaga County | 466,584 | meeting agendas | own site | [county-36067-onondaga-county.yaml](county-36067-onondaga-county.yaml) |
| Orange County | 417,669 | code of ordinances | municode | [county-36071-orange-county.yaml](county-36071-orange-county.yaml) |
| Rockland County | 357,397 | meeting agendas | own site | [county-36087-rockland-county.yaml](county-36087-rockland-county.yaml) |
| Albany County | 321,225 | meeting agendas | own site | [county-36001-albany-county.yaml](county-36001-albany-county.yaml) |
| Dutchess County | 300,708 | meeting agendas | own site | [county-36027-dutchess-county.yaml](county-36027-dutchess-county.yaml) |
| Saratoga County | 241,343 | meeting agendas | own site | [county-36091-saratoga-county.yaml](county-36091-saratoga-county.yaml) |
| Oneida County | 226,392 | meeting agendas, meeting video | own site, county website (ocgov.net) | [county-36065-oneida-county.yaml](county-36065-oneida-county.yaml) |
| Niagara County | 208,912 | meeting agendas | own site | [county-36063-niagara-county.yaml](county-36063-niagara-county.yaml) |
| Town of Huntington | 205,891 | meeting agendas | own site | [cousub-3610337000-town-of-huntington.yaml](cousub-3610337000-town-of-huntington.yaml) |
| Broome County | 195,736 | meeting agendas | own site | [county-36007-broome-county.yaml](county-36007-broome-county.yaml) |
| Ulster County | 183,330 | meeting agendas | own site | [county-36111-ulster-county.yaml](county-36111-ulster-county.yaml) |
| Schenectady County | 162,581 | meeting agendas | own site | [county-36093-schenectady-county.yaml](county-36093-schenectady-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
