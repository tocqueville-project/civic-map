# Vermont: what is mapped, and what is missing

This folder holds Tocqueville's record of Vermont: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Vermont listed in tocqueville/places/data/VT/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Vermont Statutes | [official site](https://legislature.vermont.gov/statutes/) | HTML | Already saved by the project's own builder | Yes, 23,224 sections (Vermont Statutes Online: includes the actions of the 2025 session) |
| agency rules | [official site](https://secure.vermont.gov/SOS/rules/) | HTML | No way written yet. In the way: none found on the SOS site. Full-text Code of Vermont Rules lives on lexisnexis.com, which was blocked by the fetch policy and could not be opened. | No free official copy exists |
| Constitution of the State of Vermont | [official site](https://legislature.vermont.gov/statutes/constitution-of-the-state-of-vermont) | not known | Already saved by the project's own builder | Yes, 98 sections (Constitution of the State of Vermont, amended through 31 Mar 2021, as saved 14 Oct 2026) |
| Vermont Secretary of State Rules Service RSS | [official site](https://secure.vermont.gov/SOS/rules/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://legislature.vermont.gov/committee/streaming/house-government-operations-and-military-affairs) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://legislature.vermont.gov/committee/streaming) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://legislature.vermont.gov/committee/streaming/senate-economic-development-housing-and-general-affairs) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Vermont Public Utility Commission (PUC) | [recordings](https://epuc.vermont.gov/?q=node/129) | Zoom or Teams recording | [Zoom cloud recordings guide](../../VENDORS.md#zoom): the vendor asks scripts to stay away |

The file lists 50 committees: 39 have a recordings page or an example recording mapped, and 11 of those have a known way to download them.

The state's own file is [state-50-vermont.yaml](state-50-vermont.yaml).

## Local governments

Vermont has 290 local governments: 237 towns, 29 villages, 14 counties, 10 cities.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 289 | 0 | 1 | 0 |
| Meeting agendas | 196 | 75 | 6 | 13 |
| Meeting video | 257 | 3 | 24 | 6 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 25 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 10 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 2 | a script can download it |
| [Zoom cloud recordings](../../VENDORS.md#zoom) | 1 | the vendor asks scripts to stay away |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Chittenden County | county | 169,115 | code | [county-50007-chittenden-county.yaml](county-50007-chittenden-county.yaml) |
| Rutland County | county | 59,653 | code | [county-50021-rutland-county.yaml](county-50021-rutland-county.yaml) |
| Washington County | county | 59,652 | code | [county-50023-washington-county.yaml](county-50023-washington-county.yaml) |
| Windsor County | county | 57,312 | code | [county-50027-windsor-county.yaml](county-50027-windsor-county.yaml) |
| Franklin County | county | 51,177 | code | [county-50011-franklin-county.yaml](county-50011-franklin-county.yaml) |
| Windham County | county | 45,204 | code | [county-50025-windham-county.yaml](county-50025-windham-county.yaml) |
| Burlington | city | 44,019 | zoning answer, code, boards, meeting video | [place-5010675-burlington.yaml](place-5010675-burlington.yaml) |
| Addison County | county | 38,048 | code | [county-50001-addison-county.yaml](county-50001-addison-county.yaml) |
| Bennington County | county | 36,630 | code | [county-50003-bennington-county.yaml](county-50003-bennington-county.yaml) |
| Caledonia County | county | 30,414 | code, meeting video | [county-50005-caledonia-county.yaml](county-50005-caledonia-county.yaml) |
| Orange County | county | 30,002 | code | [county-50017-orange-county.yaml](county-50017-orange-county.yaml) |
| Orleans County | county | 27,600 | code | [county-50019-orleans-county.yaml](county-50019-orleans-county.yaml) |
| Lamoille County | county | 26,294 | code | [county-50015-lamoille-county.yaml](county-50015-lamoille-county.yaml) |
| South Burlington | city | 21,394 | zoning answer, code, meeting video | [place-5066175-south-burlington.yaml](place-5066175-south-burlington.yaml) |
| Town of Colchester | town | 17,565 | zoning answer, code, boards, agenda page, meeting video | [cousub-5000714875-town-of-colchester.yaml](cousub-5000714875-town-of-colchester.yaml) |
| Rutland | city | 15,363 | zoning answer, boards, meeting video | [place-5061225-rutland.yaml](place-5061225-rutland.yaml) |
| Town of Bennington | town | 14,953 | zoning answer, code, boards, meeting video | [cousub-5000304825-town-of-bennington.yaml](cousub-5000304825-town-of-bennington.yaml) |
| Town of Brattleboro | town | 11,872 | zoning answer, code, boards, meeting video | [cousub-5002507900-town-of-brattleboro.yaml](cousub-5002507900-town-of-brattleboro.yaml) |
| Town of Essex | town | 11,346 | zoning answer, code, boards, meeting video | [cousub-5000724175-town-of-essex.yaml](cousub-5000724175-town-of-essex.yaml) |
| Essex Junction | city | 10,921 | zoning answer, code, boards, agenda page, meeting video | [place-5024400-essex-junction.yaml](place-5024400-essex-junction.yaml) |
| Town of Hartford | town | 10,911 | zoning answer, code, meeting video | [cousub-5002732275-town-of-hartford.yaml](cousub-5002732275-town-of-hartford.yaml) |
| Town of Milton | town | 10,646 | zoning answer, code, boards, meeting video | [cousub-5000745250-town-of-milton.yaml](cousub-5000745250-town-of-milton.yaml) |
| Town of Williston | town | 9,975 | zoning answer, code, boards, agenda page | [cousub-5000784475-town-of-williston.yaml](cousub-5000784475-town-of-williston.yaml) |
| Town of Middlebury | town | 9,208 | zoning answer, code, boards, meeting video | [cousub-5000144350-town-of-middlebury.yaml](cousub-5000144350-town-of-middlebury.yaml) |
| Town of Springfield | town | 8,881 | zoning answer, code, boards, meeting video | [cousub-5002769550-town-of-springfield.yaml](cousub-5002769550-town-of-springfield.yaml) |

### Mapped, but no way to download yet

76 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Rutland County | 59,653 | meeting agendas | own site | [county-50021-rutland-county.yaml](county-50021-rutland-county.yaml) |
| Franklin County | 51,177 | meeting agendas | own site | [county-50011-franklin-county.yaml](county-50011-franklin-county.yaml) |
| Windham County | 45,204 | meeting agendas | own site | [county-50025-windham-county.yaml](county-50025-windham-county.yaml) |
| Addison County | 38,048 | meeting agendas | own site | [county-50001-addison-county.yaml](county-50001-addison-county.yaml) |
| Caledonia County | 30,414 | meeting agendas | own site | [county-50005-caledonia-county.yaml](county-50005-caledonia-county.yaml) |
| Orange County | 30,002 | meeting agendas | own site | [county-50017-orange-county.yaml](county-50017-orange-county.yaml) |
| Orleans County | 27,600 | meeting agendas, meeting video | own site, Video file | [county-50019-orleans-county.yaml](county-50019-orleans-county.yaml) |
| Rutland | 15,363 | meeting agendas | own site | [place-5061225-rutland.yaml](place-5061225-rutland.yaml) |
| Town of Bennington | 14,953 | meeting agendas | own site | [cousub-5000304825-town-of-bennington.yaml](cousub-5000304825-town-of-bennington.yaml) |
| Town of Brattleboro | 11,872 | meeting agendas | own site | [cousub-5002507900-town-of-brattleboro.yaml](cousub-5002507900-town-of-brattleboro.yaml) |
| Town of Middlebury | 9,208 | meeting agendas | own site | [cousub-5000144350-town-of-middlebury.yaml](cousub-5000144350-town-of-middlebury.yaml) |
| Town of Springfield | 8,881 | meeting agendas | own site | [cousub-5002769550-town-of-springfield.yaml](cousub-5002769550-town-of-springfield.yaml) |
| Barre | 8,214 | meeting agendas | own site | [place-5003175-barre.yaml](place-5003175-barre.yaml) |
| Town of Barre | 8,001 | meeting agendas | own site | [cousub-5002303250-town-of-barre.yaml](cousub-5002303250-town-of-barre.yaml) |
| Grand Isle County | 7,511 | meeting agendas, meeting video | own site, Video file | [county-50013-grand-isle-county.yaml](county-50013-grand-isle-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
