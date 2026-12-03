# California: what is mapped, and what is missing

This folder holds Tocqueville's record of California: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for California listed in tocqueville/places/data/CA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| 29 codes | [official site](https://downloads.leginfo.legislature.ca.gov/pubinfo_2025.zip) | not known | Whole-code download: [ZIP of tab-delimited .dat files + SQL schema and load scripts; no date shown (current-session file; current session is 2025-2026)](https://downloads.leginfo.legislature.ca.gov/pubinfo_2025.zip) | Yes, 161,432 sections (Legislative Counsel's database as last updated 2026-10-03 (bulk file dated 2026-10-11)) |
| agency rules | [official site](https://oal.ca.gov/publications/ccr/) | HTML | No way written yet. In the way: 403 bot protection on govt.westlaw.com; interactive Westlaw navigation | No free official copy exists |
| California Constitution | [official site](https://downloads.leginfo.legislature.ca.gov/pubinfo_2025.zip) | not known | Already saved by the project's own builder | Yes, 373 sections (Legislative Counsel's database as last updated 2026-10-03 (bulk file dated 2026-10-11)) |
| California Regulatory Notice Register (Office of Administrative Law) | [official site](https://oal.ca.gov/publications/notice_register/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| Assembly | [recordings](https://www.assembly.ca.gov/media-archive) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://www.senate.ca.gov/media-archive) | legislature website video player | The site offers downloads |
| Senate | [recordings](https://www.senate.ca.gov/media-archive) | legislature website video player | The site offers downloads |
| California Public Utilities Commission (CPUC) | [recordings](http://www.adminmonitor.com/ca/cpuc/) | other | No way written yet |

The file lists 117 committees: 108 have a recordings page or an example recording mapped, and 43 of those have a known way to download them.

The state's own file is [state-06-california.yaml](state-06-california.yaml).

## Local governments

California has 540 local governments: 461 cities, 57 counties, 21 towns, 1 consolidated government.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 227 | 105 | 206 | 2 |
| Meeting agendas | 110 | 106 | 30 | 294 |
| Meeting video | 264 | 15 | 125 | 136 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 204 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 201 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 85 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 75 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 60 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 49 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 23 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 20 | a script can download it, within limits |
| [eSCRIBE](../../VENDORS.md#escribe) | 18 | a script can download it |
| [PrimeGov](../../VENDORS.md#primegov) | 12 | the vendor asks scripts to stay away |
| [Code Publishing Company](../../VENDORS.md#code-publishing) | 8 | the vendor refuses scripts |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 6 | not worked out yet |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 6 | not worked out yet |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 2 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Los Angeles | city | 3,869,089 | zoning answer, code, meeting video | [place-0644000-los-angeles.yaml](place-0644000-los-angeles.yaml) |
| San Diego County | county | 3,282,248 | zoning answer | [county-06073-san-diego-county.yaml](county-06073-san-diego-county.yaml) |
| Santa Clara County | county | 1,914,391 | zoning answer | [county-06085-santa-clara-county.yaml](county-06085-santa-clara-county.yaml) |
| San Diego | city | 1,406,106 | zoning answer, code | [place-0666000-san-diego.yaml](place-0666000-san-diego.yaml) |
| Contra Costa County | county | 1,170,070 | zoning answer | [county-06013-contra-costa-county.yaml](county-06013-contra-costa-county.yaml) |
| San Jose | city | 989,814 | zoning answer, code, meeting video | [place-0668000-san-jose.yaml](place-0668000-san-jose.yaml) |
| San Francisco | consolidated government | 826,079 | zoning answer | [place-0667000-san-francisco.yaml](place-0667000-san-francisco.yaml) |
| Fresno | city | 555,549 | zoning answer, code, meeting video | [place-0627000-fresno.yaml](place-0627000-fresno.yaml) |
| Sacramento | city | 536,449 | zoning answer, code | [place-0664000-sacramento.yaml](place-0664000-sacramento.yaml) |
| Sonoma County | county | 486,444 | zoning answer | [county-06097-sonoma-county.yaml](county-06097-sonoma-county.yaml) |
| Tulare County | county | 485,146 | boards | [county-06107-tulare-county.yaml](county-06107-tulare-county.yaml) |
| Long Beach | city | 450,469 | zoning answer, code, boards | [place-0643000-long-beach.yaml](place-0643000-long-beach.yaml) |
| Oakland | city | 440,838 | zoning answer, code, meeting video | [place-0653000-oakland.yaml](place-0653000-oakland.yaml) |
| Bakersfield | city | 422,165 | zoning answer, code, meeting video | [place-0603526-bakersfield.yaml](place-0603526-bakersfield.yaml) |
| Anaheim | city | 341,008 | zoning answer, boards | [place-0602000-anaheim.yaml](place-0602000-anaheim.yaml) |
| Stockton | city | 324,597 | zoning answer, meeting video | [place-0675000-stockton.yaml](place-0675000-stockton.yaml) |
| Riverside | city | 323,057 | zoning answer, meeting video | [place-0662000-riverside.yaml](place-0662000-riverside.yaml) |
| Irvine | city | 318,764 | zoning answer, code, boards, meeting video | [place-0636770-irvine.yaml](place-0636770-irvine.yaml) |
| Santa Ana | city | 315,586 | zoning answer, code, boards | [place-0669000-santa-ana.yaml](place-0669000-santa-ana.yaml) |
| Chula Vista | city | 275,533 | zoning answer, code, meeting video | [place-0613392-chula-vista.yaml](place-0613392-chula-vista.yaml) |
| Santa Clarita | city | 228,430 | zoning answer | [place-0669088-santa-clarita.yaml](place-0669088-santa-clarita.yaml) |
| Fremont | city | 226,442 | zoning answer, code, boards, meeting video | [place-0626000-fremont.yaml](place-0626000-fremont.yaml) |
| Yolo County | county | 224,410 | zoning answer, code | [county-06113-yolo-county.yaml](county-06113-yolo-county.yaml) |
| San Bernardino | city | 222,044 | zoning answer, boards | [place-0665000-san-bernardino.yaml](place-0665000-san-bernardino.yaml) |
| Fontana | city | 221,223 | zoning answer, code | [place-0624680-fontana.yaml](place-0624680-fontana.yaml) |

### Mapped, but no way to download yet

181 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Los Angeles County | 9,694,934 | code of ordinances, meeting agendas | municode, own site | [county-06037-los-angeles-county.yaml](county-06037-los-angeles-county.yaml) |
| San Diego County | 3,282,248 | code of ordinances | american legal | [county-06073-san-diego-county.yaml](county-06073-san-diego-county.yaml) |
| Orange County | 3,149,507 | code of ordinances, meeting agendas, meeting video | municode, own site, Audio file | [county-06059-orange-county.yaml](county-06059-orange-county.yaml) |
| Riverside County | 2,544,916 | code of ordinances, meeting video | municode, Castus | [county-06065-riverside-county.yaml](county-06065-riverside-county.yaml) |
| San Bernardino County | 2,224,091 | code of ordinances | american legal | [county-06071-san-bernardino-county.yaml](county-06071-san-bernardino-county.yaml) |
| Santa Clara County | 1,914,391 | code of ordinances, meeting agendas, meeting video | municode, PrimeGov, YouTube | [county-06085-santa-clara-county.yaml](county-06085-santa-clara-county.yaml) |
| Alameda County | 1,636,630 | code of ordinances, meeting agendas | municode, own site | [county-06001-alameda-county.yaml](county-06001-alameda-county.yaml) |
| Sacramento County | 1,618,460 | meeting agendas | own site | [county-06067-sacramento-county.yaml](county-06067-sacramento-county.yaml) |
| Contra Costa County | 1,170,070 | code of ordinances | municode | [county-06013-contra-costa-county.yaml](county-06013-contra-costa-county.yaml) |
| Fresno County | 1,035,456 | code of ordinances | municode | [county-06019-fresno-county.yaml](county-06019-fresno-county.yaml) |
| Kern County | 927,068 | code of ordinances, meeting agendas | municode, own site | [county-06029-kern-county.yaml](county-06029-kern-county.yaml) |
| Ventura County | 830,851 | code of ordinances, meeting agendas, meeting video | municode, PrimeGov, YouTube | [county-06111-ventura-county.yaml](county-06111-ventura-county.yaml) |
| San Francisco | 826,079 | code of ordinances | american legal | [place-0667000-san-francisco.yaml](place-0667000-san-francisco.yaml) |
| San Joaquin County | 823,815 | code of ordinances | municode | [county-06077-san-joaquin-county.yaml](county-06077-san-joaquin-county.yaml) |
| San Mateo County | 743,568 | code of ordinances | municode | [county-06081-san-mateo-county.yaml](county-06081-san-mateo-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
