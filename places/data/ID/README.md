# Idaho: what is mapped, and what is missing

This folder holds Tocqueville's record of Idaho: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Idaho listed in tocqueville/places/data/ID/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Idaho Statutes | [official site](https://legislature.idaho.gov/statutesrules/idstat/) | HTML (chapter PDFs also available) | Already saved by the project's own builder | Yes, 22,662 sections (Idaho Legislature's chapter PDFs as saved 17 Oct 2026) |
| Idaho Administrative Code | [official site](https://adminrules.idaho.gov/) | PDF | Already saved by the project's own builder | Yes, 9,234 sections (Idaho Administrative Code, current rules as of 1 Jul 2026 (files saved 16 Oct 2026)) |
| Constitution of Idaho | [official site](https://legislature.idaho.gov/statutesrules/idconst/) | not known | Already saved by the project's own builder | Yes, 234 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Idaho Administrative Bulletin (DFM), monthly PDF | [official site](https://adminrules.idaho.gov/latest-bulletins/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://lso.legislature.idaho.gov/MediaArchive/MainMenu.do) | legislature website video player | The site offers downloads |
| Joint and interim committees | [recordings](https://lso.legislature.idaho.gov/MediaArchive/MainMenu.do) | legislature website video player | The site offers downloads |
| Senate | [recordings](https://lso.legislature.idaho.gov/MediaArchive/MainMenu.do) | legislature website video player | The site offers downloads |
| Idaho Public Utilities Commission | not mapped |  |  |

The file lists 39 committees: 31 have a recordings page or an example recording mapped, and 31 of those have a known way to download them.

The state's own file is [state-16-idaho.yaml](state-16-idaho.yaml).

## Local governments

Idaho has 242 local governments: 198 cities, 44 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 174 | 63 | 5 | 0 |
| Meeting agendas | 135 | 69 | 8 | 30 |
| Meeting video | 206 | 3 | 27 | 6 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 41 | the vendor refuses scripts |
| [YouTube](../../VENDORS.md#youtube) | 30 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 22 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 14 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 3 | a script can download it |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 3 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 2 | a script can download it |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Ada County | county | 546,141 | zoning answer, code | [county-16001-ada-county.yaml](county-16001-ada-county.yaml) |
| Boise City | city | 238,429 | zoning answer, code, meeting video | [place-1608830-boise-city.yaml](place-1608830-boise-city.yaml) |
| Meridian | city | 142,988 | zoning answer, code, boards | [place-1652120-meridian.yaml](place-1652120-meridian.yaml) |
| Bonneville County | county | 135,771 | boards | [county-16019-bonneville-county.yaml](county-16019-bonneville-county.yaml) |
| Nampa | city | 120,384 | zoning answer | [place-1656260-nampa.yaml](place-1656260-nampa.yaml) |
| Twin Falls County | county | 97,539 | zoning answer, meeting video | [county-16083-twin-falls-county.yaml](county-16083-twin-falls-county.yaml) |
| Bannock County | county | 91,591 | zoning answer | [county-16005-bannock-county.yaml](county-16005-bannock-county.yaml) |
| Caldwell | city | 76,629 | zoning answer, code, meeting video | [place-1612250-caldwell.yaml](place-1612250-caldwell.yaml) |
| Idaho Falls | city | 71,785 | zoning answer, code | [place-1639700-idaho-falls.yaml](place-1639700-idaho-falls.yaml) |
| Pocatello | city | 58,771 | zoning answer, code | [place-1664090-pocatello.yaml](place-1664090-pocatello.yaml) |
| Coeur d'Alene | city | 58,179 | zoning answer, boards | [place-1616750-coeur-d-alene.yaml](place-1616750-coeur-d-alene.yaml) |
| Twin Falls | city | 56,216 | zoning answer | [place-1682810-twin-falls.yaml](place-1682810-twin-falls.yaml) |
| Madison County | county | 55,172 | boards, meeting video | [county-16065-madison-county.yaml](county-16065-madison-county.yaml) |
| Bingham County | county | 51,153 | code, meeting video | [county-16011-bingham-county.yaml](county-16011-bingham-county.yaml) |
| Post Falls | city | 46,715 | zoning answer, code | [place-1664810-post-falls.yaml](place-1664810-post-falls.yaml) |
| Nez Perce County | county | 42,905 | meeting video | [county-16069-nez-perce-county.yaml](county-16069-nez-perce-county.yaml) |
| Latah County | county | 41,842 | meeting video | [county-16057-latah-county.yaml](county-16057-latah-county.yaml) |
| Rexburg | city | 40,334 | zoning answer, boards | [place-1667420-rexburg.yaml](place-1667420-rexburg.yaml) |
| Jefferson County | county | 35,297 | zoning answer | [county-16051-jefferson-county.yaml](county-16051-jefferson-county.yaml) |
| Lewiston | city | 34,717 | zoning answer, boards | [place-1646540-lewiston.yaml](place-1646540-lewiston.yaml) |
| Eagle | city | 34,658 | zoning answer, boards | [place-1623410-eagle.yaml](place-1623410-eagle.yaml) |
| Kuna | city | 31,525 | zoning answer, code, boards, agenda page, meeting video | [place-1644290-kuna.yaml](place-1644290-kuna.yaml) |
| Elmore County | county | 29,465 | zoning answer, code | [county-16039-elmore-county.yaml](county-16039-elmore-county.yaml) |
| Payette County | county | 27,824 | meeting video | [county-16075-payette-county.yaml](county-16075-payette-county.yaml) |
| Moscow | city | 26,721 | zoning answer, code, meeting video | [place-1654550-moscow.yaml](place-1654550-moscow.yaml) |

### Mapped, but no way to download yet

99 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Ada County | 546,141 | meeting agendas | own site | [county-16001-ada-county.yaml](county-16001-ada-county.yaml) |
| Canyon County | 275,123 | code of ordinances, meeting agendas | american legal, own site | [county-16027-canyon-county.yaml](county-16027-canyon-county.yaml) |
| Kootenai County | 191,864 | code of ordinances | american legal | [county-16055-kootenai-county.yaml](county-16055-kootenai-county.yaml) |
| Bonneville County | 135,771 | code of ordinances, meeting agendas | own site, own site | [county-16019-bonneville-county.yaml](county-16019-bonneville-county.yaml) |
| Nampa | 120,384 | code of ordinances | municode | [place-1656260-nampa.yaml](place-1656260-nampa.yaml) |
| Twin Falls County | 97,539 | code of ordinances, meeting agendas | american legal, own site | [county-16083-twin-falls-county.yaml](county-16083-twin-falls-county.yaml) |
| Bannock County | 91,591 | code of ordinances, meeting agendas | municode, own site | [county-16005-bannock-county.yaml](county-16005-bannock-county.yaml) |
| Coeur d'Alene | 58,179 | code of ordinances, meeting agendas | american legal, own site | [place-1616750-coeur-d-alene.yaml](place-1616750-coeur-d-alene.yaml) |
| Twin Falls | 56,216 | code of ordinances | american legal | [place-1682810-twin-falls.yaml](place-1682810-twin-falls.yaml) |
| Madison County | 55,172 | code of ordinances, meeting agendas | municode, own site | [county-16065-madison-county.yaml](county-16065-madison-county.yaml) |
| Bonner County | 54,420 | code of ordinances | american legal | [county-16017-bonner-county.yaml](county-16017-bonner-county.yaml) |
| Bingham County | 51,153 | meeting agendas | own site | [county-16011-bingham-county.yaml](county-16011-bingham-county.yaml) |
| Nez Perce County | 42,905 | code of ordinances, meeting agendas | municode, own site | [county-16069-nez-perce-county.yaml](county-16069-nez-perce-county.yaml) |
| Latah County | 41,842 | code of ordinances, meeting agendas | american legal, own site | [county-16057-latah-county.yaml](county-16057-latah-county.yaml) |
| Rexburg | 40,334 | meeting agendas | own site | [place-1667420-rexburg.yaml](place-1667420-rexburg.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
