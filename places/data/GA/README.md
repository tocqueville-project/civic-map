# Georgia: what is mapped, and what is missing

This folder holds Tocqueville's record of Georgia: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Georgia listed in tocqueville/places/data/GA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Official Code of Georgia | [official site](https://www.lexisnexis.com/hottopics/gacode/) | n/a (official publisher pages could not be opened) | Already saved by the project's own builder | Yes, 29,404 sections (Including Acts of the 2025 Regular Session of the General Assembly) |
| Rules and Regulations of the State of Georgia | [official site](https://rules.sos.ga.gov/) | HTML | Already saved by the project's own builder | Yes, 20,327 sections (Rules and Regulations of the State of Georgia, 2026 department PDFs, rules filed through 8 Oct 2026) |
| Constitution of Georgia | [official site](https://sos.ga.gov/sites/default/files/forms/Georgia%20Constitution.pdf) | not known | Already saved by the project's own builder | Yes, 295 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Georgia Rules and Regulations site (Secretary of State) and EPD proposed rules page | [official site](https://rules.sos.ga.gov/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://vimeo.com/georgiahouse/videos) | Vimeo | [Vimeo guide](../../VENDORS.md#vimeo): a script can download it, within limits |
| Joint and interim committees | [recordings](https://vimeo.com/georgiastatesenate/videos) | Vimeo | [Vimeo guide](../../VENDORS.md#vimeo): a script can download it, within limits |
| Senate | [recordings](https://vimeo.com/georgiastatesenate/videos) | Vimeo | [Vimeo guide](../../VENDORS.md#vimeo): a script can download it, within limits |
| Georgia Public Service Commission (PSC) | [recordings](https://www.youtube.com/c/georgiapublicservicecommission) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 76 committees: 70 have a recordings page or an example recording mapped, and 70 of those have a known way to download them.

The state's own file is [state-13-georgia.yaml](state-13-georgia.yaml).

## Local governments

Georgia has 689 local governments: 429 cities, 152 counties, 101 towns, 7 consolidated governments.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 461 | 227 | 1 | 0 |
| Meeting agendas | 336 | 222 | 26 | 105 |
| Meeting video | 561 | 15 | 97 | 16 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 219 | the vendor refuses scripts |
| [YouTube](../../VENDORS.md#youtube) | 97 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 60 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 27 | a script can download it |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 9 | not worked out yet |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 9 | not worked out yet |
| [Facebook](../../VENDORS.md#facebook) | 8 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 7 | a script can download it, within limits |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 5 | a script can download it, within limits |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [Zoom cloud recordings](../../VENDORS.md#zoom) | 1 | the vendor asks scripts to stay away |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 1 | a script can download it |
| [PrimeGov](../../VENDORS.md#primegov) | 1 | the vendor asks scripts to stay away |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [SuiteOne Media](../../VENDORS.md#suiteone) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Atlanta | city | 529,110 | zoning answer, code | [place-1304000-atlanta.yaml](place-1304000-atlanta.yaml) |
| Cherokee County | county | 299,273 | boards | [county-13057-cherokee-county.yaml](county-13057-cherokee-county.yaml) |
| Clayton County | county | 297,471 | boards | [county-13063-clayton-county.yaml](county-13063-clayton-county.yaml) |
| Houston County | county | 178,214 | zoning answer, boards | [county-13153-houston-county.yaml](county-13153-houston-county.yaml) |
| Douglas County | county | 154,293 | zoning answer | [county-13097-douglas-county.yaml](county-13097-douglas-county.yaml) |
| Savannah | city | 149,440 | zoning answer, code | [place-1369000-savannah.yaml](place-1369000-savannah.yaml) |
| Lowndes County | county | 122,867 | code | [county-13185-lowndes-county.yaml](county-13185-lowndes-county.yaml) |
| Bartow County | county | 120,800 | zoning answer, boards | [county-13015-bartow-county.yaml](county-13015-bartow-county.yaml) |
| South Fulton | city | 112,820 | zoning answer, code, boards, meeting video | [place-1372122-south-fulton.yaml](place-1372122-south-fulton.yaml) |
| Whitfield County | county | 106,212 | boards | [county-13313-whitfield-county.yaml](county-13313-whitfield-county.yaml) |
| Sandy Springs | city | 105,013 | zoning answer, code, meeting video | [place-1368516-sandy-springs.yaml](place-1368516-sandy-springs.yaml) |
| Floyd County | county | 101,378 | zoning answer | [county-13115-floyd-county.yaml](county-13115-floyd-county.yaml) |
| Jackson County | county | 99,265 | zoning answer, meeting video | [county-13157-jackson-county.yaml](county-13157-jackson-county.yaml) |
| Roswell | city | 91,505 | zoning answer, meeting video | [place-1367284-roswell.yaml](place-1367284-roswell.yaml) |
| Warner Robins | city | 87,761 | zoning answer, boards | [place-1380508-warner-robins.yaml](place-1380508-warner-robins.yaml) |
| Bulloch County | county | 86,949 | zoning answer | [county-13031-bulloch-county.yaml](county-13031-bulloch-county.yaml) |
| Johns Creek | city | 80,401 | zoning answer, code, boards, meeting video | [place-1342425-johns-creek.yaml](place-1342425-johns-creek.yaml) |
| Mableton | city | 78,820 | zoning answer, code | [place-1348288-mableton.yaml](place-1348288-mableton.yaml) |
| Troup County | county | 72,844 | zoning answer | [county-13285-troup-county.yaml](county-13285-troup-county.yaml) |
| Spalding County | county | 70,775 | zoning answer | [county-13255-spalding-county.yaml](county-13255-spalding-county.yaml) |
| Liberty County | county | 70,313 | zoning answer, boards | [county-13179-liberty-county.yaml](county-13179-liberty-county.yaml) |
| Walker County | county | 70,250 | zoning answer | [county-13295-walker-county.yaml](county-13295-walker-county.yaml) |
| Catoosa County | county | 69,628 | boards | [county-13047-catoosa-county.yaml](county-13047-catoosa-county.yaml) |
| Alpharetta | city | 66,921 | zoning answer, code, boards, agenda page, meeting video | [place-1301696-alpharetta.yaml](place-1301696-alpharetta.yaml) |
| Albany | city | 66,907 | zoning answer, boards, meeting video | [place-1301052-albany.yaml](place-1301052-albany.yaml) |

### Mapped, but no way to download yet

331 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Fulton County | 1,098,791 | code of ordinances | municode | [county-13121-fulton-county.yaml](county-13121-fulton-county.yaml) |
| Gwinnett County | 1,018,099 | code of ordinances, meeting agendas, meeting video | municode, own site, Champion (champds) | [county-13135-gwinnett-county.yaml](county-13135-gwinnett-county.yaml) |
| Cobb County | 793,345 | code of ordinances | municode | [county-13067-cobb-county.yaml](county-13067-cobb-county.yaml) |
| DeKalb County | 774,394 | code of ordinances | municode | [county-13089-dekalb-county.yaml](county-13089-dekalb-county.yaml) |
| Chatham County | 311,855 | code of ordinances, meeting agendas | other, Granicus | [county-13051-chatham-county.yaml](county-13051-chatham-county.yaml) |
| Cherokee County | 299,273 | code of ordinances | municode | [county-13057-cherokee-county.yaml](county-13057-cherokee-county.yaml) |
| Clayton County | 297,471 | code of ordinances | municode | [county-13063-clayton-county.yaml](county-13063-clayton-county.yaml) |
| Forsyth County | 282,805 | code of ordinances | municode | [county-13117-forsyth-county.yaml](county-13117-forsyth-county.yaml) |
| Henry County | 264,922 | code of ordinances | municode | [county-13151-henry-county.yaml](county-13151-henry-county.yaml) |
| Hall County | 226,568 | code of ordinances | municode | [county-13139-hall-county.yaml](county-13139-hall-county.yaml) |
| Columbus | 202,171 | code of ordinances, meeting agendas | municode, Municode Meetings | [place-1319000-columbus.yaml](place-1319000-columbus.yaml) |
| Augusta-Richmond County | 201,999 | code of ordinances | municode | [place-1304204-augusta-richmond-county.yaml](place-1304204-augusta-richmond-county.yaml) |
| Paulding County | 190,996 | code of ordinances | municode | [county-13223-paulding-county.yaml](county-13223-paulding-county.yaml) |
| Houston County | 178,214 | code of ordinances, meeting agendas | municode, own site | [county-13153-houston-county.yaml](county-13153-houston-county.yaml) |
| Columbia County | 169,189 | code of ordinances | municode | [county-13073-columbia-county.yaml](county-13073-columbia-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
