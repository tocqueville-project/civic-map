# Arizona: what is mapped, and what is missing

This folder holds Tocqueville's record of Arizona: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Arizona listed in tocqueville/places/data/AZ/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Arizona Revised Statutes | [official site](https://www.azleg.gov/arstitle/) | HTML | Already saved by the project's own builder | Yes, 24,987 sections (Volunteer mirror of azleg.gov as read 14 Sep 2026) |
| Arizona Administrative Code | [official site](https://apps.azsos.gov/public_services/Title_00/Title_Index.htm) | PDF | Already saved by the project's own builder | Yes, 19,285 sections (Secretary of State's chapter PDFs as saved 15 Oct 2026) |
| Constitution of Arizona | [official site](https://www.azleg.gov/const/arizona_constitution.pdf) | not known | Already saved by the project's own builder | Yes, 296 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Arizona Administrative Register (Secretary of State weekly PDF) | [official site](https://apps.azsos.gov/public_services/register/2026/contents.htm) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.azleg.gov/archivedmeetings/) | state public affairs TV channel | The site offers downloads |
| Joint and interim committees | [recordings](https://www.azleg.gov/archivedmeetings/) | state public affairs TV channel | The site offers downloads |
| Senate | [recordings](https://www.azleg.gov/archivedmeetings/) | state public affairs TV channel | The site offers downloads |
| Arizona Corporation Commission (ACC) | [recordings](http://azcc.gov/live/) | the body's own website video player | No way written yet |

The file lists 41 committees: 36 have a recordings page or an example recording mapped, and 36 of those have a known way to download them.

The state's own file is [state-04-arizona.yaml](state-04-arizona.yaml).

## Local governments

Arizona has 107 local governments: 46 cities, 46 towns, 15 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 75 | 24 | 8 | 0 |
| Meeting agendas | 25 | 29 | 7 | 46 |
| Meeting video | 66 | 0 | 23 | 18 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 37 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 17 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 12 | the vendor refuses scripts |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 9 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 7 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 7 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 6 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 2 | a script can download it |
| [SuiteOne Media](../../VENDORS.md#suiteone) | 2 | a script can download it |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 1 | not worked out yet |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Maricopa County | county | 4,689,558 | code | [county-04013-maricopa-county.yaml](county-04013-maricopa-county.yaml) |
| Phoenix | city | 1,665,481 | zoning answer, code | [place-0455000-phoenix.yaml](place-0455000-phoenix.yaml) |
| Tucson | city | 548,371 | zoning answer, code, boards | [place-0477000-tucson.yaml](place-0477000-tucson.yaml) |
| Mesa | city | 513,656 | zoning answer, meeting video | [place-0446000-mesa.yaml](place-0446000-mesa.yaml) |
| Gilbert | town | 287,285 | zoning answer, code, boards, meeting video | [place-0427400-gilbert.yaml](place-0427400-gilbert.yaml) |
| Chandler | city | 278,748 | zoning answer, code | [place-0412000-chandler.yaml](place-0412000-chandler.yaml) |
| Glendale | city | 260,572 | zoning answer, code, boards | [place-0427820-glendale.yaml](place-0427820-glendale.yaml) |
| Yavapai County | county | 252,552 | zoning answer, code | [county-04025-yavapai-county.yaml](county-04025-yavapai-county.yaml) |
| Scottsdale | city | 243,006 | zoning answer, meeting video | [place-0465000-scottsdale.yaml](place-0465000-scottsdale.yaml) |
| Mohave County | county | 228,102 | zoning answer, code | [county-04015-mohave-county.yaml](county-04015-mohave-county.yaml) |
| Yuma County | county | 224,449 | meeting video | [county-04027-yuma-county.yaml](county-04027-yuma-county.yaml) |
| Peoria | city | 200,881 | zoning answer, code, boards, agenda page, meeting video | [place-0454050-peoria.yaml](place-0454050-peoria.yaml) |
| Tempe | city | 190,571 | zoning answer, code, boards, meeting video | [place-0473000-tempe.yaml](place-0473000-tempe.yaml) |
| Surprise | city | 175,304 | zoning answer, code, meeting video | [place-0471510-surprise.yaml](place-0471510-surprise.yaml) |
| Coconino County | county | 144,368 | code | [county-04005-coconino-county.yaml](county-04005-coconino-county.yaml) |
| Cochise County | county | 126,332 | zoning answer | [county-04003-cochise-county.yaml](county-04003-cochise-county.yaml) |
| Buckeye | city | 125,445 | zoning answer, code, boards, agenda page, meeting video | [place-0407940-buckeye.yaml](place-0407940-buckeye.yaml) |
| Goodyear | city | 125,359 | zoning answer, code, meeting video | [place-0428380-goodyear.yaml](place-0428380-goodyear.yaml) |
| Navajo County | county | 109,946 | code | [county-04017-navajo-county.yaml](county-04017-navajo-county.yaml) |
| Yuma | city | 105,227 | zoning answer, code, boards, meeting video | [place-0485540-yuma.yaml](place-0485540-yuma.yaml) |
| Avondale | city | 100,983 | zoning answer, code, meeting video | [place-0404720-avondale.yaml](place-0404720-avondale.yaml) |
| San Tan Valley | town | 99,894 | zoning answer, boards, agenda page, meeting video | [place-0464210-san-tan-valley.yaml](place-0464210-san-tan-valley.yaml) |
| Queen Creek | town | 89,770 | zoning answer, code, boards, agenda page, meeting video | [place-0458150-queen-creek.yaml](place-0458150-queen-creek.yaml) |
| Maricopa | city | 78,362 | zoning answer, code, meeting video | [place-0444410-maricopa.yaml](place-0444410-maricopa.yaml) |
| Flagstaff | city | 77,260 | zoning answer, code, meeting video | [place-0423620-flagstaff.yaml](place-0423620-flagstaff.yaml) |

### Mapped, but no way to download yet

47 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Maricopa County | 4,689,558 | meeting agendas | own site | [county-04013-maricopa-county.yaml](county-04013-maricopa-county.yaml) |
| Pima County | 1,074,685 | code of ordinances | american legal | [county-04019-pima-county.yaml](county-04019-pima-county.yaml) |
| Pinal County | 539,380 | code of ordinances | municode | [county-04021-pinal-county.yaml](county-04021-pinal-county.yaml) |
| Mesa | 513,656 | code of ordinances | municode | [place-0446000-mesa.yaml](place-0446000-mesa.yaml) |
| Gilbert | 287,285 | meeting agendas | own site | [place-0427400-gilbert.yaml](place-0427400-gilbert.yaml) |
| Yavapai County | 252,552 | meeting agendas | own site | [county-04025-yavapai-county.yaml](county-04025-yavapai-county.yaml) |
| Scottsdale | 243,006 | code of ordinances | municode | [place-0465000-scottsdale.yaml](place-0465000-scottsdale.yaml) |
| Mohave County | 228,102 | meeting agendas | own site | [county-04015-mohave-county.yaml](county-04015-mohave-county.yaml) |
| Yuma County | 224,449 | code of ordinances, meeting agendas | own site, own site | [county-04027-yuma-county.yaml](county-04027-yuma-county.yaml) |
| Tempe | 190,571 | meeting agendas | own site | [place-0473000-tempe.yaml](place-0473000-tempe.yaml) |
| Cochise County | 126,332 | code of ordinances, meeting agendas | municode, own site | [county-04003-cochise-county.yaml](county-04003-cochise-county.yaml) |
| Casa Grande | 69,753 | code of ordinances, meeting agendas | american legal, own site | [place-0410530-casa-grande.yaml](place-0410530-casa-grande.yaml) |
| Apache County | 64,445 | meeting agendas | own site | [county-04001-apache-county.yaml](county-04001-apache-county.yaml) |
| Gila County | 53,801 | code of ordinances, meeting agendas | own site, own site | [county-04007-gila-county.yaml](county-04007-gila-county.yaml) |
| Santa Cruz County | 50,020 | code of ordinances | own site | [county-04023-santa-cruz-county.yaml](county-04023-santa-cruz-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
