# Missouri: what is mapped, and what is missing

This folder holds Tocqueville's record of Missouri: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Missouri listed in tocqueville/places/data/MO/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Revised Statutes of Missouri | [official site](https://revisor.mo.gov/main/Home.aspx) | HTML | Already saved by the project's own builder | Yes, 18,648 sections (Revisor of Statutes pages as saved 14 and 15 Oct 2026) |
| Missouri Code of State Regulations | [official site](https://www.sos.mo.gov/adrules/csr/csr) | PDF | Already saved by the project's own builder | Yes, 9,645 sections (Code of State Regulations chapter files as saved 14 and 17 Oct 2026) |
| Constitution of Missouri | [official site](https://revisor.mo.gov/main/Home.aspx?constit=y) | not known | Already saved by the project's own builder | Yes, 398 sections (Revisor of Statutes' Constitution pages as saved 14 Oct 2026) |
| Missouri Register (Secretary of State, 1st and 15th) | [official site](https://www.sos.mo.gov/adrules/moreg/moreg) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://house.mo.gov/) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://house.mo.gov/) | legislature website video player | No way written yet |
| Senate | [recordings](https://www.senate.mo.gov/) | audio only | No way written yet |
| Missouri Public Service Commission (PSC) | [recordings](https://psc.mo.gov/Archive.aspx?CaseNo=ER-2018-0366) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 79 committees: 44 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-29-missouri.yaml](state-29-missouri.yaml).

## Local governments

Missouri has 1,332 local governments: 644 cities, 283 townships, 189 villages, 114 counties, 102 towns.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,009 | 42 | 281 | 0 |
| Meeting agendas | 1,119 | 108 | 13 | 92 |
| Meeting video | 1,236 | 2 | 53 | 41 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 280 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 88 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 52 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 31 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 14 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 5 | a script can download it |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 3 | not worked out yet |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 1 | the vendor refuses scripts |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Kansas City | city | 521,220 | zoning answer, code, meeting video | [place-2938000-kansas-city.yaml](place-2938000-kansas-city.yaml) |
| Jefferson County | county | 233,132 | meeting video | [county-29099-jefferson-county.yaml](county-29099-jefferson-county.yaml) |
| Boone County | county | 191,746 | zoning answer, code, meeting video | [county-29019-boone-county.yaml](county-29019-boone-county.yaml) |
| Springfield | city | 169,847 | zoning answer, code, boards, meeting video | [place-2970000-springfield.yaml](place-2970000-springfield.yaml) |
| Columbia | city | 130,851 | zoning answer, code, meeting video | [place-2915670-columbia.yaml](place-2915670-columbia.yaml) |
| Jasper County | county | 127,428 | code, meeting video | [county-29097-jasper-county.yaml](county-29097-jasper-county.yaml) |
| Independence | city | 121,675 | zoning answer, code, boards, agenda page | [place-2935000-independence.yaml](place-2935000-independence.yaml) |
| Lee's Summit | city | 107,514 | zoning answer, code | [place-2941348-lee-s-summit.yaml](place-2941348-lee-s-summit.yaml) |
| O'Fallon | city | 96,101 | zoning answer, boards, agenda page, meeting video | [place-2954074-o-fallon.yaml](place-2954074-o-fallon.yaml) |
| Cape Girardeau County | county | 83,999 | code, meeting video | [county-29031-cape-girardeau-county.yaml](county-29031-cape-girardeau-county.yaml) |
| Buchanan County | county | 83,540 | zoning answer, code, boards, meeting video | [county-29021-buchanan-county.yaml](county-29021-buchanan-county.yaml) |
| Cole County | county | 77,908 | code | [county-29051-cole-county.yaml](county-29051-cole-county.yaml) |
| St. Charles | city | 72,561 | zoning answer, meeting video | [place-2964082-st-charles.yaml](place-2964082-st-charles.yaml) |
| St. Joseph | city | 71,001 | zoning answer, meeting video | [place-2964550-st-joseph.yaml](place-2964550-st-joseph.yaml) |
| St. Francois County | county | 67,809 | code | [county-29187-st-francois-county.yaml](county-29187-st-francois-county.yaml) |
| Lincoln County | county | 66,676 | code, boards, agenda page, meeting video | [county-29113-lincoln-county.yaml](county-29113-lincoln-county.yaml) |
| Newton County | county | 62,263 | code, meeting video | [county-29145-newton-county.yaml](county-29145-newton-county.yaml) |
| Blue Springs | city | 61,632 | zoning answer | [place-2906652-blue-springs.yaml](place-2906652-blue-springs.yaml) |
| St. Peters | city | 61,479 | zoning answer, meeting video | [place-2965126-st-peters.yaml](place-2965126-st-peters.yaml) |
| Johnson County | county | 56,670 | code, boards, meeting video | [county-29101-johnson-county.yaml](county-29101-johnson-county.yaml) |
| Pulaski County | county | 54,442 | code, agenda page, meeting video | [county-29169-pulaski-county.yaml](county-29169-pulaski-county.yaml) |
| Joplin | city | 53,930 | zoning answer, code, meeting video | [place-2937592-joplin.yaml](place-2937592-joplin.yaml) |
| Florissant | city | 51,124 | zoning answer, boards, agenda page | [place-2924778-florissant.yaml](place-2924778-florissant.yaml) |
| Wentzville | city | 49,495 | zoning answer, code, boards, agenda page, meeting video | [place-2978442-wentzville.yaml](place-2978442-wentzville.yaml) |
| Chesterfield | city | 49,309 | zoning answer, boards, agenda page, meeting video | [place-2913600-chesterfield.yaml](place-2913600-chesterfield.yaml) |

### Mapped, but no way to download yet

138 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| St. Louis County | 990,911 | code of ordinances | municode | [county-29189-st-louis-county.yaml](county-29189-st-louis-county.yaml) |
| Jackson County | 732,994 | code of ordinances | own site | [county-29095-jackson-county.yaml](county-29095-jackson-county.yaml) |
| Greene County | 309,286 | code of ordinances, meeting agendas | own site, own site | [county-29077-greene-county.yaml](county-29077-greene-county.yaml) |
| St. Louis | 278,144 | code of ordinances | municode | [place-2965000-st-louis.yaml](place-2965000-st-louis.yaml) |
| Clay County | 265,032 | code of ordinances | municode | [county-29047-clay-county.yaml](county-29047-clay-county.yaml) |
| Boone County | 191,746 | meeting agendas | own site | [county-29019-boone-county.yaml](county-29019-boone-county.yaml) |
| Jasper County | 127,428 | meeting agendas | own site | [county-29097-jasper-county.yaml](county-29097-jasper-county.yaml) |
| Platte County | 114,400 | code of ordinances, meeting agendas | own site, own site | [county-29165-platte-county.yaml](county-29165-platte-county.yaml) |
| Franklin County | 108,090 | code of ordinances, meeting agendas | municode, own site | [county-29071-franklin-county.yaml](county-29071-franklin-county.yaml) |
| Christian County | 96,725 | code of ordinances, meeting agendas, meeting video | own site, own site, Video file | [county-29043-christian-county.yaml](county-29043-christian-county.yaml) |
| Cape Girardeau County | 83,999 | meeting agendas | own site | [county-29031-cape-girardeau-county.yaml](county-29031-cape-girardeau-county.yaml) |
| Buchanan County | 83,540 | meeting agendas | own site | [county-29021-buchanan-county.yaml](county-29021-buchanan-county.yaml) |
| St. Joseph | 71,001 | code of ordinances | municode | [place-2964550-st-joseph.yaml](place-2964550-st-joseph.yaml) |
| Newton County | 62,263 | meeting agendas | own site | [county-29145-newton-county.yaml](county-29145-newton-county.yaml) |
| Taney County | 57,001 | code of ordinances, meeting agendas, meeting video | other, own site, county website (media.taneycounty.org) | [county-29213-taney-county.yaml](county-29213-taney-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
