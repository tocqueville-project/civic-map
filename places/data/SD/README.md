# South Dakota: what is mapped, and what is missing

This folder holds Tocqueville's record of South Dakota: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for South Dakota listed in tocqueville/places/data/SD/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| South Dakota Codified Laws | [official site](https://sdlegislature.gov/Statutes) | HTML | Already saved by the project's own builder | Yes, 37,897 sections (Legislative Research Council title pages as saved 14 Oct 2026) |
| Administrative Rules of South Dakota | [official site](https://sdlegislature.gov/Rules/Administrative) | HTML | Already saved by the project's own builder | Yes, 28,739 sections (Legislative Research Council rule chapter pages as saved 14 Oct 2026) |
| Constitution of South Dakota | [official site](https://www.sdsos.gov/general-information/about-state-south-dakota/docs/2024%20South%20Dakota%20Constitution.pdf) | not known | Already saved by the project's own builder | Yes, 266 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| South Dakota proposed rules (rules.sd.gov) | [official site](https://rules.sd.gov/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://sdlegislature.gov/) | audio only | No way written yet |
| Joint and interim committees | [recordings](https://sdlegislature.gov/) | audio only | No way written yet |
| Senate | [recordings](https://sdlegislature.gov/) | audio only | No way written yet |
| South Dakota Public Utilities Commission | [recordings](https://www.youtube.com/embed/videoseries?si=JXF1hMhZuJ44-SR6&list=PLCvVBOK6lIHtcmMfkkpgsZGTIinRKex-J) | state public affairs TV channel | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 41 committees: 38 have a recordings page or an example recording mapped, and 10 of those have a known way to download them.

The state's own file is [state-46-south-dakota.yaml](state-46-south-dakota.yaml).

## Local governments

South Dakota has 1,271 local governments: 895 townships, 157 cities, 153 towns, 66 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,227 | 44 | 0 | 0 |
| Meeting agendas | 1,153 | 90 | 2 | 26 |
| Meeting video | 1,233 | 3 | 24 | 11 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 33 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 9 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 9 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 5 | the vendor refuses scripts |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 1 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 1 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Sioux Falls | city | 213,748 | zoning answer, code, boards, agenda page | [place-4659020-sioux-falls.yaml](place-4659020-sioux-falls.yaml) |
| Pennington County | county | 116,792 | zoning answer, code | [county-46103-pennington-county.yaml](county-46103-pennington-county.yaml) |
| Rapid City | city | 80,589 | zoning answer, code, boards, agenda page, meeting video | [place-4652980-rapid-city.yaml](place-4652980-rapid-city.yaml) |
| Brookings County | county | 37,635 | zoning answer, code | [county-46011-brookings-county.yaml](county-46011-brookings-county.yaml) |
| Brown County | county | 37,561 | code | [county-46013-brown-county.yaml](county-46013-brown-county.yaml) |
| Meade County | county | 30,711 | code | [county-46093-meade-county.yaml](county-46093-meade-county.yaml) |
| Aberdeen | city | 27,961 | zoning answer, code, boards, meeting video | [place-4600100-aberdeen.yaml](place-4600100-aberdeen.yaml) |
| Brookings | city | 25,355 | zoning answer, boards | [place-4607580-brookings.yaml](place-4607580-brookings.yaml) |
| Watertown | city | 23,736 | zoning answer, code, meeting video | [place-4669300-watertown.yaml](place-4669300-watertown.yaml) |
| Davison County | county | 20,069 | meeting video | [county-46035-davison-county.yaml](county-46035-davison-county.yaml) |
| Beadle County | county | 19,624 | code, meeting video | [county-46005-beadle-county.yaml](county-46005-beadle-county.yaml) |
| Hughes County | county | 17,570 | boards, meeting video | [county-46065-hughes-county.yaml](county-46065-hughes-county.yaml) |
| Union County | county | 17,402 | boards, agenda page, meeting video | [county-46127-union-county.yaml](county-46127-union-county.yaml) |
| Yankton | city | 15,816 | zoning answer, code, boards, agenda page, meeting video | [place-4673060-yankton.yaml](place-4673060-yankton.yaml) |
| Mitchell | city | 15,756 | zoning answer, boards | [place-4643100-mitchell.yaml](place-4643100-mitchell.yaml) |
| Huron | city | 14,607 | zoning answer, code, boards, meeting video | [place-4631060-huron.yaml](place-4631060-huron.yaml) |
| Spearfish | city | 14,154 | zoning answer, meeting video | [place-4660020-spearfish.yaml](place-4660020-spearfish.yaml) |
| Box Elder | city | 13,936 | zoning answer, boards, meeting video | [place-4606620-box-elder.yaml](place-4606620-box-elder.yaml) |
| Pierre | city | 13,848 | zoning answer, code, meeting video | [place-4649600-pierre.yaml](place-4649600-pierre.yaml) |
| Oglala Lakota County | county | 13,338 | boards, meeting video | [county-46102-oglala-lakota-county.yaml](county-46102-oglala-lakota-county.yaml) |
| Vermillion | city | 11,720 | zoning answer, code, boards, meeting video | [place-4666700-vermillion.yaml](place-4666700-vermillion.yaml) |
| Brandon | city | 11,306 | zoning answer, code, boards, agenda page | [place-4606840-brandon.yaml](place-4606840-brandon.yaml) |
| Lake County | county | 10,993 | boards, agenda page, meeting video | [county-46079-lake-county.yaml](county-46079-lake-county.yaml) |
| Butte County | county | 10,856 | code, agenda page, meeting video | [county-46019-butte-county.yaml](county-46019-butte-county.yaml) |
| Harrisburg | city | 10,405 | zoning answer, code, boards, meeting video | [place-4627260-harrisburg.yaml](place-4627260-harrisburg.yaml) |

### Mapped, but no way to download yet

104 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Minnehaha County | 212,691 | code of ordinances | own site | [county-46099-minnehaha-county.yaml](county-46099-minnehaha-county.yaml) |
| Lincoln County | 77,145 | code of ordinances | american legal | [county-46083-lincoln-county.yaml](county-46083-lincoln-county.yaml) |
| Brown County | 37,561 | meeting agendas | own site | [county-46013-brown-county.yaml](county-46013-brown-county.yaml) |
| Meade County | 30,711 | meeting agendas | BoardDocs | [county-46093-meade-county.yaml](county-46093-meade-county.yaml) |
| Codington County | 29,562 | code of ordinances, meeting agendas | own site, own site | [county-46029-codington-county.yaml](county-46029-codington-county.yaml) |
| Lawrence County | 29,459 | code of ordinances | own site | [county-46081-lawrence-county.yaml](county-46081-lawrence-county.yaml) |
| Aberdeen | 27,961 | meeting agendas | own site | [place-4600100-aberdeen.yaml](place-4600100-aberdeen.yaml) |
| Brookings | 25,355 | code of ordinances, meeting agendas | municode, own site | [place-4607580-brookings.yaml](place-4607580-brookings.yaml) |
| Yankton County | 23,635 | code of ordinances, meeting agendas | other, own site | [county-46135-yankton-county.yaml](county-46135-yankton-county.yaml) |
| Davison County | 20,069 | code of ordinances, meeting agendas | own site, own site | [county-46035-davison-county.yaml](county-46035-davison-county.yaml) |
| Hughes County | 17,570 | code of ordinances, meeting agendas | own site, own site | [county-46065-hughes-county.yaml](county-46065-hughes-county.yaml) |
| Union County | 17,402 | code of ordinances | own site | [county-46127-union-county.yaml](county-46127-union-county.yaml) |
| Mitchell | 15,756 | code of ordinances | american legal | [place-4643100-mitchell.yaml](place-4643100-mitchell.yaml) |
| Clay County | 15,031 | code of ordinances, meeting agendas | own site, own site | [county-46027-clay-county.yaml](county-46027-clay-county.yaml) |
| Huron | 14,607 | meeting agendas | own site | [place-4631060-huron.yaml](place-4631060-huron.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
