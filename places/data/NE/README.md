# Nebraska: what is mapped, and what is missing

This folder holds Tocqueville's record of Nebraska: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Nebraska listed in tocqueville/places/data/NE/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Nebraska Revised Statutes | [official site](https://nebraskalegislature.gov/laws/browse-statutes.php) | HTML | Already saved by the project's own builder | Yes, 36,104 sections (Legislature's chapter pages as saved 14 to 19 Oct 2026) |
| Nebraska Administrative Code | [official site](https://rules.nebraska.gov/) | not known | Already saved by the project's own builder | Yes, 11,653 sections (Nebraska Administrative Code as the rules service served it on 23 Oct 2026) |
| Constitution of Nebraska | [official site](https://nebraskalegislature.gov/FloorDocs/Current/PDF/Constitution/constitution.pdf) | not known | Already saved by the project's own builder | Yes, 236 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Nebraska Secretary of State rules docket (rules.nebraska.gov) | [official site](https://rules.nebraska.gov/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| Legislature (one house) | [recordings](https://video.legislature.ne.gov/) | legislature website video player | The site offers downloads |
| Nebraska Power Review Board (all electric utilities are public power; the Public Service Commission does not regulate electric rates) | not mapped |  |  |

The file lists 22 committees: 16 have a recordings page or an example recording mapped, and 16 of those have a known way to download them.

The state's own file is [state-31-nebraska.yaml](state-31-nebraska.yaml).

## Local governments

Nebraska has 942 local governments: 381 villages, 321 townships, 147 cities, 93 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 897 | 42 | 3 | 0 |
| Meeting agendas | 808 | 97 | 3 | 34 |
| Meeting video | 906 | 6 | 19 | 11 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 29 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 13 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 13 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 6 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 3 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 2 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 2 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Douglas County | county | 606,460 | code | [county-31055-douglas-county.yaml](county-31055-douglas-county.yaml) |
| Omaha | city | 488,797 | zoning answer, code, boards, meeting video | [place-3137000-omaha.yaml](place-3137000-omaha.yaml) |
| Lancaster County | county | 334,049 | zoning answer, code | [county-31109-lancaster-county.yaml](county-31109-lancaster-county.yaml) |
| Lincoln | city | 301,522 | zoning answer, code, boards, meeting video | [place-3128000-lincoln.yaml](place-3128000-lincoln.yaml) |
| Sarpy County | county | 208,303 | zoning answer, code | [county-31153-sarpy-county.yaml](county-31153-sarpy-county.yaml) |
| Bellevue | city | 64,863 | zoning answer | [place-3103950-bellevue.yaml](place-3103950-bellevue.yaml) |
| Hall County | county | 63,633 | boards | [county-31079-hall-county.yaml](county-31079-hall-county.yaml) |
| Grand Island | city | 53,943 | zoning answer, code, boards | [place-3119595-grand-island.yaml](place-3119595-grand-island.yaml) |
| Buffalo County | county | 51,172 | code, meeting video | [county-31019-buffalo-county.yaml](county-31019-buffalo-county.yaml) |
| Dodge County | county | 38,057 | zoning answer, code, boards, agenda page, meeting video | [county-31053-dodge-county.yaml](county-31053-dodge-county.yaml) |
| Madison County | county | 36,106 | zoning answer, code, meeting video | [county-31119-madison-county.yaml](county-31119-madison-county.yaml) |
| Platte County | county | 35,649 | code, meeting video | [county-31141-platte-county.yaml](county-31141-platte-county.yaml) |
| Scotts Bluff County | county | 35,586 | code | [county-31157-scotts-bluff-county.yaml](county-31157-scotts-bluff-county.yaml) |
| Kearney | city | 34,782 | zoning answer, code, boards | [place-3125055-kearney.yaml](place-3125055-kearney.yaml) |
| Lincoln County | county | 33,303 | zoning answer, code, boards, agenda page | [county-31111-lincoln-county.yaml](county-31111-lincoln-county.yaml) |
| Adams County | county | 31,071 | zoning answer, code | [county-31001-adams-county.yaml](county-31001-adams-county.yaml) |
| Fremont | city | 28,350 | zoning answer, code, meeting video | [place-3117670-fremont.yaml](place-3117670-fremont.yaml) |
| Cass County | county | 27,657 | code, meeting video | [county-31025-cass-county.yaml](county-31025-cass-county.yaml) |
| Norfolk | city | 26,677 | zoning answer, code, boards | [place-3134615-norfolk.yaml](place-3134615-norfolk.yaml) |
| Columbus | city | 25,248 | zoning answer, boards, meeting video | [place-3110110-columbus.yaml](place-3110110-columbus.yaml) |
| Papillion | city | 25,127 | zoning answer, meeting video | [place-3138295-papillion.yaml](place-3138295-papillion.yaml) |
| Hastings | city | 25,121 | zoning answer, code, meeting video | [place-3121415-hastings.yaml](place-3121415-hastings.yaml) |
| Dawson County | county | 24,452 | code, meeting video | [county-31047-dawson-county.yaml](county-31047-dawson-county.yaml) |
| Saunders County | county | 23,702 | zoning answer, code, meeting video | [county-31155-saunders-county.yaml](county-31155-saunders-county.yaml) |
| North Platte | city | 22,524 | zoning answer, code | [place-3135000-north-platte.yaml](place-3135000-north-platte.yaml) |

### Mapped, but no way to download yet

116 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Sarpy County | 208,303 | meeting agendas, meeting video | CivicWeb, county website (sarpy.civicweb.net) | [county-31153-sarpy-county.yaml](county-31153-sarpy-county.yaml) |
| Bellevue | 64,863 | code of ordinances | american legal | [place-3103950-bellevue.yaml](place-3103950-bellevue.yaml) |
| Hall County | 63,633 | code of ordinances, meeting agendas | other, own site | [county-31079-hall-county.yaml](county-31079-hall-county.yaml) |
| Grand Island | 53,943 | meeting agendas | own site | [place-3119595-grand-island.yaml](place-3119595-grand-island.yaml) |
| Buffalo County | 51,172 | meeting agendas | own site | [county-31019-buffalo-county.yaml](county-31019-buffalo-county.yaml) |
| Madison County | 36,106 | meeting agendas | own site | [county-31119-madison-county.yaml](county-31119-madison-county.yaml) |
| Platte County | 35,649 | meeting agendas | Sparq Data Meetings | [county-31141-platte-county.yaml](county-31141-platte-county.yaml) |
| Scotts Bluff County | 35,586 | meeting agendas | own site | [county-31157-scotts-bluff-county.yaml](county-31157-scotts-bluff-county.yaml) |
| Kearney | 34,782 | meeting agendas | own site | [place-3125055-kearney.yaml](place-3125055-kearney.yaml) |
| Adams County | 31,071 | meeting agendas | own site | [county-31001-adams-county.yaml](county-31001-adams-county.yaml) |
| Cass County | 27,657 | meeting agendas | own site | [county-31025-cass-county.yaml](county-31025-cass-county.yaml) |
| Columbus | 25,248 | code of ordinances, meeting agendas | american legal, own site | [place-3110110-columbus.yaml](place-3110110-columbus.yaml) |
| Dawson County | 24,452 | meeting agendas | own site | [county-31047-dawson-county.yaml](county-31047-dawson-county.yaml) |
| Saunders County | 23,702 | meeting agendas | own site | [county-31155-saunders-county.yaml](county-31155-saunders-county.yaml) |
| Gage County | 21,711 | meeting agendas, meeting video | own site, county website (gagecountyne.gov) | [county-31067-gage-county.yaml](county-31067-gage-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
