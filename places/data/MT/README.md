# Montana: what is mapped, and what is missing

This folder holds Tocqueville's record of Montana: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Montana listed in tocqueville/places/data/MT/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Montana Code Annotated | [official site](https://mca.legmt.gov/bills/mca/index.html) | HTML | Already saved by the project's own builder | Yes, 41,778 sections (Montana Code Annotated 2025, pages as saved 14 and 17 Oct 2026) |
| Administrative Rules of Montana | [official site](https://rules.mt.gov/) | HTML | Already saved by the project's own builder | Yes, 13,901 sections (Administrative Rules of Montana in effect, as the Secretary of State's site exported them 23 Oct 2026) |
| Constitution of the State of Montana | [official site](https://mca.legmt.gov/bills/mca/title_0000/chapters_index.html) | not known | Already saved by the project's own builder | Yes, 169 sections (Montana Code Annotated 2025, pages as saved 14 and 17 Oct 2026) |
| Montana Administrative Register on rules.mt.gov (policy-library-public JSON API) | [official site](https://rules.mt.gov) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://media.legmt.gov) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Joint and interim committees | [recordings](https://media.legmt.gov) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Senate | [recordings](https://media.legmt.gov) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Montana Public Service Commission | [recordings](https://www.youtube.com/@montanapublicservicecommis2127) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 66 committees: 62 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-30-montana.yaml](state-30-montana.yaml).

## Local governments

Montana has 181 local governments: 73 towns, 54 counties, 52 cities, 2 consolidated governments.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 131 | 46 | 4 | 0 |
| Meeting agendas | 106 | 46 | 6 | 23 |
| Meeting video | 138 | 13 | 22 | 8 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 24 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 14 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 14 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 6 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 4 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 4 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 2 | a script can download it, within limits |
| [Zoom cloud recordings](../../VENDORS.md#zoom) | 1 | the vendor asks scripts to stay away |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Yellowstone County | county | 172,692 | code | [county-30111-yellowstone-county.yaml](county-30111-yellowstone-county.yaml) |
| Gallatin County | county | 128,740 | code, boards | [county-30031-gallatin-county.yaml](county-30031-gallatin-county.yaml) |
| Billings | city | 121,239 | zoning answer, code, meeting video | [place-3006550-billings.yaml](place-3006550-billings.yaml) |
| Flathead County | county | 115,429 | boards | [county-30029-flathead-county.yaml](county-30029-flathead-county.yaml) |
| Missoula | city | 78,903 | zoning answer, code, meeting video | [place-3050200-missoula.yaml](place-3050200-missoula.yaml) |
| Lewis and Clark County | county | 75,331 | code | [county-30049-lewis-and-clark-county.yaml](county-30049-lewis-and-clark-county.yaml) |
| Great Falls | city | 60,208 | zoning answer, code, meeting video | [place-3032800-great-falls.yaml](place-3032800-great-falls.yaml) |
| Bozeman | city | 58,814 | zoning answer, code, boards, meeting video | [place-3008950-bozeman.yaml](place-3008950-bozeman.yaml) |
| Helena | city | 35,138 | zoning answer, code, boards, meeting video | [place-3035600-helena.yaml](place-3035600-helena.yaml) |
| Lake County | county | 33,392 | boards | [county-30047-lake-county.yaml](county-30047-lake-county.yaml) |
| Kalispell | city | 31,851 | zoning answer | [place-3040075-kalispell.yaml](place-3040075-kalispell.yaml) |
| Lincoln County | county | 22,328 | meeting video | [county-30053-lincoln-county.yaml](county-30053-lincoln-county.yaml) |
| Hill County | county | 16,167 | boards | [county-30041-hill-county.yaml](county-30041-hill-county.yaml) |
| Glacier County | county | 13,463 | code, meeting video | [county-30035-glacier-county.yaml](county-30035-glacier-county.yaml) |
| Belgrade | city | 13,107 | zoning answer, meeting video | [place-3004975-belgrade.yaml](place-3004975-belgrade.yaml) |
| Big Horn County | county | 12,752 | code | [county-30003-big-horn-county.yaml](county-30003-big-horn-county.yaml) |
| Custer County | county | 12,034 | boards | [county-30017-custer-county.yaml](county-30017-custer-county.yaml) |
| Fergus County | county | 11,825 | code, agenda page | [county-30027-fergus-county.yaml](county-30027-fergus-county.yaml) |
| Carbon County | county | 11,466 | code | [county-30009-carbon-county.yaml](county-30009-carbon-county.yaml) |
| Richland County | county | 11,377 | boards, agenda page, meeting video | [county-30083-richland-county.yaml](county-30083-richland-county.yaml) |
| Roosevelt County | county | 10,242 | code | [county-30085-roosevelt-county.yaml](county-30085-roosevelt-county.yaml) |
| Beaverhead County | county | 10,043 | code, meeting video | [county-30001-beaverhead-county.yaml](county-30001-beaverhead-county.yaml) |
| Madison County | county | 10,026 | code | [county-30057-madison-county.yaml](county-30057-madison-county.yaml) |
| Anaconda-Deer Lodge County | consolidated government | 9,709 | boards, meeting video | [place-3001675-anaconda-deer-lodge-county.yaml](place-3001675-anaconda-deer-lodge-county.yaml) |
| Stillwater County | county | 9,445 | meeting video | [county-30095-stillwater-county.yaml](county-30095-stillwater-county.yaml) |

### Mapped, but no way to download yet

79 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Yellowstone County | 172,692 | meeting agendas, meeting video | own site, Video file | [county-30111-yellowstone-county.yaml](county-30111-yellowstone-county.yaml) |
| Missoula County | 123,513 | code of ordinances | own site | [county-30063-missoula-county.yaml](county-30063-missoula-county.yaml) |
| Flathead County | 115,429 | code of ordinances, meeting agendas, meeting video | own site, own site, county website (flatheadcounty.gov) | [county-30029-flathead-county.yaml](county-30029-flathead-county.yaml) |
| Cascade County | 85,029 | code of ordinances, meeting video | own site, Zoom recording | [county-30013-cascade-county.yaml](county-30013-cascade-county.yaml) |
| Lewis and Clark County | 75,331 | meeting agendas | own site | [county-30049-lewis-and-clark-county.yaml](county-30049-lewis-and-clark-county.yaml) |
| Bozeman | 58,814 | meeting agendas | own site | [place-3008950-bozeman.yaml](place-3008950-bozeman.yaml) |
| Ravalli County | 48,582 | code of ordinances | own site | [county-30081-ravalli-county.yaml](county-30081-ravalli-county.yaml) |
| Butte-Silver Bow | 35,469 | code of ordinances | other | [place-3011397-butte-silver-bow.yaml](place-3011397-butte-silver-bow.yaml) |
| Helena | 35,138 | meeting agendas | own site | [place-3035600-helena.yaml](place-3035600-helena.yaml) |
| Lake County | 33,392 | code of ordinances, meeting video | own site, SharePoint or Teams | [county-30047-lake-county.yaml](county-30047-lake-county.yaml) |
| Lincoln County | 22,328 | code of ordinances, meeting agendas | own site, own site | [county-30053-lincoln-county.yaml](county-30053-lincoln-county.yaml) |
| Park County | 18,214 | code of ordinances | own site | [county-30067-park-county.yaml](county-30067-park-county.yaml) |
| Hill County | 16,167 | code of ordinances, meeting agendas | own site, own site | [county-30041-hill-county.yaml](county-30041-hill-county.yaml) |
| Sanders County | 14,062 | code of ordinances, meeting video | own site, SharePoint or Teams | [county-30089-sanders-county.yaml](county-30089-sanders-county.yaml) |
| Glacier County | 13,463 | meeting agendas | own site | [county-30035-glacier-county.yaml](county-30035-glacier-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
