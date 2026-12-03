# Michigan: what is mapped, and what is missing

This folder holds Tocqueville's record of Michigan: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Michigan listed in tocqueville/places/data/MI/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Michigan Compiled Laws | [official site](https://www.legislature.mi.gov/Laws/MCL) | HTML | Whole-code download: [ZIP of XML, 2024-01-01 (latest snapshot in archive; 32,583,977 bytes)](https://legislature.mi.gov/documents/mcl/archive/xml/2024-01-01/mcl-xml-2024-01-01.zip) | Yes, 40,853 sections (Legislature's MCL chapter files as saved 15 Oct 2026) |
| Michigan Administrative Code | [official site](https://ars.apps.lara.state.mi.us/) | PDF/HTML (Word for drafts) | Already saved by the project's own builder | Yes, 22,929 sections (Administrative Rules System's current rule sets as read 19 Oct 2026) |
| Constitution of Michigan | [official site](https://www.legislature.mi.gov/Publications/MIConstitution.pdf) | not known | Already saved by the project's own builder | Yes, 273 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Michigan Register (LARA, a PDF twice a month) | [official site](https://www.michigan.gov/lara/bureau-list/moahr/admin-rules/publications/michigan-register) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://house.mi.gov/VideoArchive) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://tv.senate.michigan.gov/) | other | No way written yet |
| Senate | [recordings](https://tv.senate.michigan.gov/) | other | No way written yet |
| Michigan Public Service Commission (MPSC) | [recordings](https://www.youtube.com/MichiganPublicServiceCommission) | YouTube | The site offers downloads |

The file lists 49 committees: 43 have a recordings page or an example recording mapped, and 19 of those have a known way to download them.

The state's own file is [state-26-michigan.yaml](state-26-michigan.yaml).

## Local governments

Michigan has 1,856 local governments: 1,240 townships, 281 cities, 252 villages, 83 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,570 | 234 | 52 | 0 |
| Meeting agendas | 1,491 | 232 | 32 | 101 |
| Meeting video | 1,658 | 6 | 143 | 49 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 184 | the vendor refuses scripts |
| [YouTube](../../VENDORS.md#youtube) | 177 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 56 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 52 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 36 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 24 | a script can download it |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 6 | not worked out yet |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 4 | a script can download it, within limits |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 3 | a script can download it |
| [Vimeo](../../VENDORS.md#vimeo) | 3 | a script can download it, within limits |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 2 | not worked out yet |
| [enCodePlus](../../VENDORS.md#encodeplus) | 2 | the vendor asks scripts to stay away |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 2 | the vendor refuses scripts |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 1 | not worked out yet |
| [Cablecast](../../VENDORS.md#cablecast) | 1 | a script can download it |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [Code Publishing Company](../../VENDORS.md#code-publishing) | 1 | the vendor refuses scripts |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Oakland County | county | 1,288,337 | code | [county-26125-oakland-county.yaml](county-26125-oakland-county.yaml) |
| Kent County | county | 675,232 | code | [county-26081-kent-county.yaml](county-26081-kent-county.yaml) |
| Detroit | city | 649,095 | zoning answer, code, meeting video | [place-2622000-detroit.yaml](place-2622000-detroit.yaml) |
| Genesee County | county | 401,093 | code | [county-26049-genesee-county.yaml](county-26049-genesee-county.yaml) |
| Washtenaw County | county | 370,214 | code | [county-26161-washtenaw-county.yaml](county-26161-washtenaw-county.yaml) |
| Ottawa County | county | 308,459 | code | [county-26139-ottawa-county.yaml](county-26139-ottawa-county.yaml) |
| Ingham County | county | 289,709 | zoning answer, code | [county-26065-ingham-county.yaml](county-26065-ingham-county.yaml) |
| Kalamazoo County | county | 263,795 | code | [county-26077-kalamazoo-county.yaml](county-26077-kalamazoo-county.yaml) |
| Grand Rapids | city | 201,183 | zoning answer, boards | [place-2634000-grand-rapids.yaml](place-2634000-grand-rapids.yaml) |
| Livingston County | county | 197,315 | code | [county-26093-livingston-county.yaml](county-26093-livingston-county.yaml) |
| Saginaw County | county | 187,688 | code, meeting video | [county-26145-saginaw-county.yaml](county-26145-saginaw-county.yaml) |
| Muskegon County | county | 177,901 | code | [county-26121-muskegon-county.yaml](county-26121-muskegon-county.yaml) |
| St. Clair County | county | 160,486 | zoning answer, code | [county-26147-st-clair-county.yaml](county-26147-st-clair-county.yaml) |
| Monroe County | county | 156,004 | code | [county-26115-monroe-county.yaml](county-26115-monroe-county.yaml) |
| Berrien County | county | 152,444 | code | [county-26021-berrien-county.yaml](county-26021-berrien-county.yaml) |
| Warren | city | 137,138 | zoning answer, boards | [place-2684000-warren.yaml](place-2684000-warren.yaml) |
| Sterling Heights | city | 133,931 | zoning answer, code, meeting video | [place-2676460-sterling-heights.yaml](place-2676460-sterling-heights.yaml) |
| Calhoun County | county | 133,408 | code | [county-26025-calhoun-county.yaml](county-26025-calhoun-county.yaml) |
| Allegan County | county | 123,188 | code | [county-26005-allegan-county.yaml](county-26005-allegan-county.yaml) |
| Ann Arbor | city | 122,233 | zoning answer, code, boards | [place-2603000-ann-arbor.yaml](place-2603000-ann-arbor.yaml) |
| Lansing | city | 113,884 | zoning answer, code, boards, agenda page | [place-2646000-lansing.yaml](place-2646000-lansing.yaml) |
| Eaton County | county | 109,581 | code | [county-26045-eaton-county.yaml](county-26045-eaton-county.yaml) |
| Dearborn | city | 105,611 | zoning answer, code, boards | [place-2621000-dearborn.yaml](place-2621000-dearborn.yaml) |
| Clinton Charter Township | township | 101,374 | zoning answer, code, boards, agenda page, meeting video | [cousub-2609916520-clinton-charter-township.yaml](cousub-2609916520-clinton-charter-township.yaml) |
| Canton Charter Township | township | 99,714 | zoning answer, meeting video | [cousub-2616313120-canton-charter-township.yaml](cousub-2616313120-canton-charter-township.yaml) |

### Mapped, but no way to download yet

396 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Wayne County | 1,769,038 | code of ordinances, meeting agendas | municode, own site | [county-26163-wayne-county.yaml](county-26163-wayne-county.yaml) |
| Macomb County | 886,221 | code of ordinances | municode | [county-26099-macomb-county.yaml](county-26099-macomb-county.yaml) |
| Ottawa County | 308,459 | meeting agendas | own site | [county-26139-ottawa-county.yaml](county-26139-ottawa-county.yaml) |
| Ingham County | 289,709 | meeting agendas, meeting video | own site, Video file | [county-26065-ingham-county.yaml](county-26065-ingham-county.yaml) |
| Kalamazoo County | 263,795 | meeting video | county website (videoplayer.telvue.com) | [county-26077-kalamazoo-county.yaml](county-26077-kalamazoo-county.yaml) |
| Grand Rapids | 201,183 | code of ordinances, meeting agendas | municode, own site | [place-2634000-grand-rapids.yaml](place-2634000-grand-rapids.yaml) |
| Livingston County | 197,315 | meeting agendas | own site | [county-26093-livingston-county.yaml](county-26093-livingston-county.yaml) |
| Jackson County | 159,552 | code of ordinances | other | [county-26075-jackson-county.yaml](county-26075-jackson-county.yaml) |
| Warren | 137,138 | code of ordinances, meeting agendas | municode, own site | [place-2684000-warren.yaml](place-2684000-warren.yaml) |
| Allegan County | 123,188 | meeting agendas | own site | [county-26005-allegan-county.yaml](county-26005-allegan-county.yaml) |
| Bay County | 102,123 | code of ordinances | municode | [county-26017-bay-county.yaml](county-26017-bay-county.yaml) |
| Canton Charter Township | 99,714 | code of ordinances | municode | [cousub-2616313120-canton-charter-township.yaml](cousub-2616313120-canton-charter-township.yaml) |
| Grand Traverse County | 96,729 | meeting agendas, meeting video | iCompass, county website (gttv.gtcmi.tv) | [county-26055-grand-traverse-county.yaml](county-26055-grand-traverse-county.yaml) |
| Macomb Township | 95,099 | code of ordinances | municode | [cousub-2609950480-macomb-township.yaml](cousub-2609950480-macomb-township.yaml) |
| Lapeer County | 89,516 | code of ordinances, meeting agendas | own site, own site | [county-26087-lapeer-county.yaml](county-26087-lapeer-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
