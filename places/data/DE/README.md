# Delaware: what is mapped, and what is missing

This folder holds Tocqueville's record of Delaware: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Delaware listed in tocqueville/places/data/DE/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Delaware Code | [official site](https://delcode.delaware.gov/) | PDF | Whole-code download: [Authenticated PDF set, one PDF per title (URL pattern /titleN/titleN.pdf); code current through acts enacted 2026-09-10 (85 Del. Laws, c. 518)](https://delcode.delaware.gov/title17/title17.pdf) | Yes, 23,135 sections (All acts enacted as of 10 Sep 2026, up to and including 85 Del. Laws, c. 518) |
| Delaware Administrative Code | [official site](https://regulations.delaware.gov/AdminCode/) | PDF / HTML | Already saved by the project's own builder | Yes, 9,293 sections (Registrar of Regulations' Administrative Code app as saved 17 Oct 2026) |
| Constitution of Delaware | [official site](https://delcode.delaware.gov/constitution/constitution-01.html) | not known | Already saved by the project's own builder | Yes, 190 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Delaware Public Meeting Calendar API (carries regulation hearings) and Register of Regulations site | [official site](https://publicmeetings.delaware.gov/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://legis.delaware.gov/WatchAndListen) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://legis.delaware.gov/WatchAndListen) | legislature website video player | No way written yet |
| Senate | [recordings](https://legis.delaware.gov/WatchAndListen) | legislature website video player | No way written yet |
| Delaware Public Service Commission (PSC) | [recordings](https://www.youtube.com/@stateofdelaware-publicserv8477) | YouTube | The site offers downloads |

The file lists 44 committees: 40 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-10-delaware.yaml](state-10-delaware.yaml).

## Local governments

Delaware has 60 local governments: 44 towns, 10 cities, 3 counties, 3 villages.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 35 | 3 | 22 | 0 |
| Meeting agendas | 36 | 10 | 1 | 13 |
| Meeting video | 52 | 2 | 6 | 0 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 22 | a script can download it |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 6 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 5 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 3 | the vendor refuses scripts |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Kent County | county | 194,786 | zoning answer, agenda page | [county-10001-kent-county.yaml](county-10001-kent-county.yaml) |
| Wilmington | city | 73,512 | zoning answer, code, boards, meeting video | [place-1077580-wilmington.yaml](place-1077580-wilmington.yaml) |
| Dover | city | 40,592 | zoning answer, code | [place-1021200-dover.yaml](place-1021200-dover.yaml) |
| Newark | city | 30,359 | zoning answer, boards, meeting video | [place-1050670-newark.yaml](place-1050670-newark.yaml) |
| Middletown | town | 25,798 | zoning answer, boards, meeting video | [place-1047030-middletown.yaml](place-1047030-middletown.yaml) |
| Milford | city | 14,723 | zoning answer, code, boards, meeting video | [place-1047420-milford.yaml](place-1047420-milford.yaml) |
| Smyrna | town | 13,340 | zoning answer, boards, meeting video | [place-1067310-smyrna.yaml](place-1067310-smyrna.yaml) |
| Seaford | city | 9,165 | zoning answer, code, boards | [place-1064320-seaford.yaml](place-1064320-seaford.yaml) |
| Georgetown | town | 8,291 | zoning answer, meeting video | [place-1029090-georgetown.yaml](place-1029090-georgetown.yaml) |
| Millsboro | town | 7,890 | zoning answer | [place-1047940-millsboro.yaml](place-1047940-millsboro.yaml) |
| Elsmere | town | 6,196 | zoning answer, boards, agenda page, meeting video | [place-1024540-elsmere.yaml](place-1024540-elsmere.yaml) |
| New Castle | city | 5,726 | zoning answer, meeting video | [place-1050800-new-castle.yaml](place-1050800-new-castle.yaml) |
| Laurel | town | 4,557 | zoning answer, code, boards, agenda page, meeting video | [place-1041310-laurel.yaml](place-1041310-laurel.yaml) |
| Clayton | town | 4,527 | zoning answer, code, meeting video | [place-1015440-clayton.yaml](place-1015440-clayton.yaml) |
| Camden | town | 4,176 | zoning answer, code, boards, agenda page, meeting video | [place-1010760-camden.yaml](place-1010760-camden.yaml) |
| Harrington | city | 3,974 | zoning answer, boards, meeting video | [place-1033120-harrington.yaml](place-1033120-harrington.yaml) |
| Milton | town | 3,860 | zoning answer, boards, agenda page, meeting video | [place-1048330-milton.yaml](place-1048330-milton.yaml) |
| Lewes | city | 3,826 | zoning answer | [place-1041830-lewes.yaml](place-1041830-lewes.yaml) |
| Selbyville | town | 3,381 | zoning answer, boards, agenda page, meeting video | [place-1064840-selbyville.yaml](place-1064840-selbyville.yaml) |
| Ocean View | town | 3,107 | zoning answer, boards, agenda page, meeting video | [place-1053920-ocean-view.yaml](place-1053920-ocean-view.yaml) |
| Bridgeville | town | 2,997 | zoning answer, boards, agenda page, meeting video | [place-1008680-bridgeville.yaml](place-1008680-bridgeville.yaml) |
| Townsend | town | 2,985 | zoning answer, code, boards, agenda page, meeting video | [place-1072510-townsend.yaml](place-1072510-townsend.yaml) |
| Cheswold | town | 2,653 | zoning answer, code, boards, agenda page, meeting video | [place-1014660-cheswold.yaml](place-1014660-cheswold.yaml) |
| Delmar | town | 2,366 | zoning answer, code, boards, agenda page, meeting video | [place-1020380-delmar.yaml](place-1020380-delmar.yaml) |
| Millville | town | 2,145 | zoning answer, boards, agenda page, meeting video | [place-1048200-millville.yaml](place-1048200-millville.yaml) |

### Mapped, but no way to download yet

13 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| New Castle County | 588,026 | code of ordinances | municode | [county-10003-new-castle-county.yaml](county-10003-new-castle-county.yaml) |
| Sussex County | 277,140 | meeting agendas, meeting video | own site, county website (sussexcountyde.gov) | [county-10005-sussex-county.yaml](county-10005-sussex-county.yaml) |
| Wilmington | 73,512 | meeting agendas | own site | [place-1077580-wilmington.yaml](place-1077580-wilmington.yaml) |
| Dover | 40,592 | meeting video | TelVue | [place-1021200-dover.yaml](place-1021200-dover.yaml) |
| Newark | 30,359 | code of ordinances, meeting agendas | municode, own site | [place-1050670-newark.yaml](place-1050670-newark.yaml) |
| Milford | 14,723 | meeting agendas | own site | [place-1047420-milford.yaml](place-1047420-milford.yaml) |
| Smyrna | 13,340 | code of ordinances | municode | [place-1067310-smyrna.yaml](place-1067310-smyrna.yaml) |
| Seaford | 9,165 | meeting agendas | own site | [place-1064320-seaford.yaml](place-1064320-seaford.yaml) |
| Harrington | 3,974 | meeting agendas | CivicWeb | [place-1033120-harrington.yaml](place-1033120-harrington.yaml) |
| Blades | 1,372 | meeting agendas | own site | [place-1006730-blades.yaml](place-1006730-blades.yaml) |
| Newport | 906 | meeting agendas | own site | [place-1051190-newport.yaml](place-1051190-newport.yaml) |
| Ellendale | 591 | meeting agendas | own site | [place-1024020-ellendale.yaml](place-1024020-ellendale.yaml) |
| Fenwick Island | 398 | meeting agendas | own site | [place-1026880-fenwick-island.yaml](place-1026880-fenwick-island.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
