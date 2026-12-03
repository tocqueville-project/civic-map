# Minnesota: what is mapped, and what is missing

This folder holds Tocqueville's record of Minnesota: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Minnesota listed in tocqueville/places/data/MN/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Minnesota Statutes | [official site](https://www.revisor.mn.gov/statutes/) | HTML (PDF per section available) | Already saved by the project's own builder | Yes, 53,954 sections (Minnesota Statutes 2025) |
| Minnesota Rules | [official site](https://www.revisor.mn.gov/rules/) | HTML (PDF available) | Already saved by the project's own builder | Yes, 35,887 sections (Revisor of Statutes' full chapter pages as saved 14 and 16 Oct 2026) |
| Constitution of Minnesota | [official site](https://www.revisor.mn.gov/constitution/) | not known | Already saved by the project's own builder | Yes, 137 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Minnesota State Register (Revisor of Statutes) | [official site](https://www.revisor.mn.gov/state_register/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://house.leg.state.mn.us/Committees/archives/Page/1/LSYear/0) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://house.leg.state.mn.us/Committees/archives/Page/1/LSYear/0) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://mnsenate.granicus.com/ViewPublisher.php?view_id=1) | Granicus | [Granicus video (ViewPublisher) guide](../../VENDORS.md#granicus): a script can download it, within limits |
| Minnesota Public Utilities Commission (PUC) | [recordings](https://mn.gov/puc/about-us/calendar/) | the body's own website video player | The site offers downloads |

The file lists 45 committees: 44 have a recordings page or an example recording mapped, and 17 of those have a known way to download them.

The state's own file is [state-27-minnesota.yaml](state-27-minnesota.yaml).

## Local governments

Minnesota has 2,718 local governments: 1,769 townships, 856 cities, 87 counties, 6 towns.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 2,611 | 102 | 5 | 0 |
| Meeting agendas | 2,328 | 180 | 23 | 187 |
| Meeting video | 2,558 | 9 | 97 | 54 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 135 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 72 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 45 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 30 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 28 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 7 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 5 | a script can download it, within limits |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 5 | a script can download it |
| [Vimeo](../../VENDORS.md#vimeo) | 4 | a script can download it, within limits |
| [PrimeGov](../../VENDORS.md#primegov) | 2 | the vendor asks scripts to stay away |
| [Cablecast](../../VENDORS.md#cablecast) | 2 | a script can download it |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 2 | not worked out yet |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Hennepin County | county | 1,284,784 | code | [county-27053-hennepin-county.yaml](county-27053-hennepin-county.yaml) |
| Ramsey County | county | 541,623 | boards | [county-27123-ramsey-county.yaml](county-27123-ramsey-county.yaml) |
| Dakota County | county | 457,710 | code, boards | [county-27037-dakota-county.yaml](county-27037-dakota-county.yaml) |
| Minneapolis | city | 430,324 | zoning answer | [place-2743000-minneapolis.yaml](place-2743000-minneapolis.yaml) |
| St. Paul | city | 306,684 | zoning answer | [place-2758000-st-paul.yaml](place-2758000-st-paul.yaml) |
| St. Louis County | county | 200,518 | zoning answer, code | [county-27137-st-louis-county.yaml](county-27137-st-louis-county.yaml) |
| Olmsted County | county | 166,731 | zoning answer | [county-27109-olmsted-county.yaml](county-27109-olmsted-county.yaml) |
| Wright County | county | 157,559 | zoning answer, code | [county-27171-wright-county.yaml](county-27171-wright-county.yaml) |
| Rochester | city | 124,292 | zoning answer, code, boards, meeting video | [place-2754880-rochester.yaml](place-2754880-rochester.yaml) |
| Carver County | county | 114,379 | zoning answer, code | [county-27019-carver-county.yaml](county-27019-carver-county.yaml) |
| Sherburne County | county | 104,194 | code | [county-27141-sherburne-county.yaml](county-27141-sherburne-county.yaml) |
| Bloomington | city | 89,034 | zoning answer, code, boards, agenda page | [place-2706616-bloomington.yaml](place-2706616-bloomington.yaml) |
| Duluth | city | 88,330 | zoning answer, boards | [place-2717000-duluth.yaml](place-2717000-duluth.yaml) |
| Brooklyn Park | city | 83,543 | zoning answer, code, boards, agenda page | [place-2707966-brooklyn-park.yaml](place-2707966-brooklyn-park.yaml) |
| Woodbury | city | 81,558 | zoning answer, code, meeting video | [place-2771428-woodbury.yaml](place-2771428-woodbury.yaml) |
| Lakeville | city | 79,270 | zoning answer | [place-2735180-lakeville.yaml](place-2735180-lakeville.yaml) |
| Plymouth | city | 78,942 | zoning answer, code, meeting video | [place-2751730-plymouth.yaml](place-2751730-plymouth.yaml) |
| Blaine | city | 76,603 | zoning answer, code, meeting video | [place-2706382-blaine.yaml](place-2706382-blaine.yaml) |
| Maple Grove | city | 73,893 | zoning answer, code, boards, agenda page, meeting video | [place-2740166-maple-grove.yaml](place-2740166-maple-grove.yaml) |
| St. Cloud | city | 72,647 | zoning answer, code, boards, agenda page | [place-2756896-st-cloud.yaml](place-2756896-st-cloud.yaml) |
| Blue Earth County | county | 70,634 | zoning answer | [county-27013-blue-earth-county.yaml](county-27013-blue-earth-county.yaml) |
| Crow Wing County | county | 69,132 | zoning answer, code | [county-27035-crow-wing-county.yaml](county-27035-crow-wing-county.yaml) |
| Eagan | city | 67,109 | zoning answer, boards | [place-2717288-eagan.yaml](place-2717288-eagan.yaml) |
| Burnsville | city | 65,244 | zoning answer, code, boards, agenda page | [place-2708794-burnsville.yaml](place-2708794-burnsville.yaml) |
| Coon Rapids | city | 64,193 | zoning answer, code, agenda page, meeting video | [place-2713114-coon-rapids.yaml](place-2713114-coon-rapids.yaml) |

### Mapped, but no way to download yet

262 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Ramsey County | 541,623 | code of ordinances | municode | [county-27123-ramsey-county.yaml](county-27123-ramsey-county.yaml) |
| Minneapolis | 430,324 | code of ordinances | municode | [place-2743000-minneapolis.yaml](place-2743000-minneapolis.yaml) |
| Anoka County | 381,605 | code of ordinances | own site | [county-27003-anoka-county.yaml](county-27003-anoka-county.yaml) |
| St. Paul | 306,684 | code of ordinances | municode | [place-2758000-st-paul.yaml](place-2758000-st-paul.yaml) |
| Washington County | 286,895 | code of ordinances | own site | [county-27163-washington-county.yaml](county-27163-washington-county.yaml) |
| Olmsted County | 166,731 | code of ordinances | municode | [county-27109-olmsted-county.yaml](county-27109-olmsted-county.yaml) |
| Stearns County | 164,110 | code of ordinances, meeting agendas | own site, iCompass | [county-27145-stearns-county.yaml](county-27145-stearns-county.yaml) |
| Scott County | 159,017 | code of ordinances | own site | [county-27139-scott-county.yaml](county-27139-scott-county.yaml) |
| Rochester | 124,292 | meeting agendas | own site | [place-2754880-rochester.yaml](place-2754880-rochester.yaml) |
| Duluth | 88,330 | code of ordinances | municode | [place-2717000-duluth.yaml](place-2717000-duluth.yaml) |
| Lakeville | 79,270 | code of ordinances | american legal | [place-2735180-lakeville.yaml](place-2735180-lakeville.yaml) |
| Blue Earth County | 70,634 | code of ordinances | municode | [county-27013-blue-earth-county.yaml](county-27013-blue-earth-county.yaml) |
| Rice County | 69,939 | code of ordinances | municode | [county-27131-rice-county.yaml](county-27131-rice-county.yaml) |
| Crow Wing County | 69,132 | meeting video | county website (crowwing.gov) | [county-27035-crow-wing-county.yaml](county-27035-crow-wing-county.yaml) |
| Clay County | 67,734 | code of ordinances | municode | [county-27027-clay-county.yaml](county-27027-clay-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
