# New Jersey: what is mapped, and what is missing

This folder holds Tocqueville's record of New Jersey: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for New Jersey listed in tocqueville/places/data/NJ/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| New Jersey Statutes | [official site](https://lis.njleg.state.nj.us/nxt/gateway.dll?f=templates&fn=default.htm&vid=Publish:10.1048/Enu) | HTML | Already saved by the project's own builder | Yes, 56,063 sections (Updated through P.L.2026, c.50, and J.R.1) |
| agency rules | [official site](https://www.lexisnexis.com/hottopics/njcode/) | could not verify | No way written yet. In the way: domain blocked by tool policy — could not check for CAPTCHA/fee | No free official copy exists |
| Constitution of New Jersey | [official site](https://www.njleg.state.nj.us/constitution) | not known | Already saved by the project's own builder | Yes, 214 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| New Jersey Register (public access copy on LexisNexis) | [official site](https://www.nj.gov/oal/rules/accessp/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| General Assembly | [recordings](https://www.njleg.state.nj.us/archived-media) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://www.njleg.state.nj.us/archived-media/2022/JCES-meeting-list) | audio only | No way written yet |
| Senate | [recordings](https://www.njleg.state.nj.us/archived-media) | legislature website video player | No way written yet |
| New Jersey Board of Public Utilities (BPU) | [recordings](https://www.youtube.com/@newjerseyboardofpublicutil7727) | YouTube | The site offers downloads |

The file lists 50 committees: 46 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-34-new-jersey.yaml](state-34-new-jersey.yaml).

## Local governments

New Jersey has 585 local governments: 252 boroughs, 240 townships, 52 cities, 21 counties, 15 towns, 4 villages, 1 municipality.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 49 | 14 | 522 | 0 |
| Meeting agendas | 308 | 102 | 30 | 145 |
| Meeting video | 437 | 4 | 96 | 48 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 522 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 131 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 99 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 18 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 13 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 4 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 3 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 2 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 2 | a script can download it, within limits |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 2 | not worked out yet |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 2 | a script can download it, within limits |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 2 | not worked out yet |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 1 | the vendor refuses scripts |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Bergen County | county | 977,026 | code | [county-34003-bergen-county.yaml](county-34003-bergen-county.yaml) |
| Middlesex County | county | 883,335 | code | [county-34023-middlesex-county.yaml](county-34023-middlesex-county.yaml) |
| Ocean County | county | 673,746 | code | [county-34029-ocean-county.yaml](county-34029-ocean-county.yaml) |
| Union County | county | 601,863 | code | [county-34039-union-county.yaml](county-34039-union-county.yaml) |
| Camden County | county | 535,799 | code | [county-34007-camden-county.yaml](county-34007-camden-county.yaml) |
| Passaic County | county | 531,624 | code | [county-34031-passaic-county.yaml](county-34031-passaic-county.yaml) |
| Morris County | county | 524,251 | code, meeting video | [county-34027-morris-county.yaml](county-34027-morris-county.yaml) |
| Burlington County | county | 481,439 | code, meeting video | [county-34005-burlington-county.yaml](county-34005-burlington-county.yaml) |
| Mercer County | county | 399,289 | meeting video | [county-34021-mercer-county.yaml](county-34021-mercer-county.yaml) |
| Somerset County | county | 356,486 | code | [county-34035-somerset-county.yaml](county-34035-somerset-county.yaml) |
| Newark | city | 323,808 | zoning answer, boards, meeting video | [place-3451000-newark.yaml](place-3451000-newark.yaml) |
| Gloucester County | county | 312,638 | code | [county-34015-gloucester-county.yaml](county-34015-gloucester-county.yaml) |
| Jersey City | city | 302,013 | zoning answer, code, boards | [place-3436000-jersey-city.yaml](place-3436000-jersey-city.yaml) |
| Paterson | city | 161,793 | zoning answer, boards | [place-3457000-paterson.yaml](place-3457000-paterson.yaml) |
| Cumberland County | county | 157,148 | code | [county-34011-cumberland-county.yaml](county-34011-cumberland-county.yaml) |
| Sussex County | county | 148,063 | code | [county-34037-sussex-county.yaml](county-34037-sussex-county.yaml) |
| Lakewood Township | township | 143,765 | zoning answer, boards, meeting video | [cousub-3402938550-lakewood-township.yaml](cousub-3402938550-lakewood-township.yaml) |
| Elizabeth | city | 141,675 | zoning answer | [place-3421000-elizabeth.yaml](place-3421000-elizabeth.yaml) |
| Hunterdon County | county | 131,781 | code | [county-34019-hunterdon-county.yaml](county-34019-hunterdon-county.yaml) |
| Warren County | county | 112,953 | code | [county-34041-warren-county.yaml](county-34041-warren-county.yaml) |
| Edison Township | township | 109,077 | zoning answer, boards, agenda page | [cousub-3402320230-edison-township.yaml](cousub-3402320230-edison-township.yaml) |
| Woodbridge Township | township | 104,802 | zoning answer | [cousub-3402382000-woodbridge-township.yaml](cousub-3402382000-woodbridge-township.yaml) |
| Toms River Township | township | 100,899 | zoning answer, boards, meeting video | [cousub-3402973125-toms-river-township.yaml](cousub-3402973125-toms-river-township.yaml) |
| Hamilton Township | township | 94,157 | zoning answer, boards, meeting video | [cousub-3402129310-hamilton-township.yaml](cousub-3402129310-hamilton-township.yaml) |
| Cape May County | county | 93,390 | code, meeting video | [county-34009-cape-may-county.yaml](county-34009-cape-may-county.yaml) |

### Mapped, but no way to download yet

116 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Essex County | 896,379 | meeting agendas | Swagit (Granicus) | [county-34013-essex-county.yaml](county-34013-essex-county.yaml) |
| Hudson County | 735,033 | meeting agendas | own site | [county-34017-hudson-county.yaml](county-34017-hudson-county.yaml) |
| Ocean County | 673,746 | meeting agendas | own site | [county-34029-ocean-county.yaml](county-34029-ocean-county.yaml) |
| Monmouth County | 651,035 | meeting agendas | own site | [county-34025-monmouth-county.yaml](county-34025-monmouth-county.yaml) |
| Union County | 601,863 | meeting agendas | own site | [county-34039-union-county.yaml](county-34039-union-county.yaml) |
| Morris County | 524,251 | meeting agendas | own site | [county-34027-morris-county.yaml](county-34027-morris-county.yaml) |
| Mercer County | 399,289 | meeting agendas | own site | [county-34021-mercer-county.yaml](county-34021-mercer-county.yaml) |
| Gloucester County | 312,638 | meeting video | Facebook | [county-34015-gloucester-county.yaml](county-34015-gloucester-county.yaml) |
| Atlantic County | 278,657 | meeting agendas | own site | [county-34001-atlantic-county.yaml](county-34001-atlantic-county.yaml) |
| Cumberland County | 157,148 | meeting agendas, meeting video | own site, Facebook | [county-34011-cumberland-county.yaml](county-34011-cumberland-county.yaml) |
| Elizabeth | 141,675 | code of ordinances | municode | [place-3421000-elizabeth.yaml](place-3421000-elizabeth.yaml) |
| Clifton | 91,127 | meeting video | TelVue | [place-3413690-clifton.yaml](place-3413690-clifton.yaml) |
| Old Bridge Township | 70,228 | meeting agendas | own site | [cousub-3402354705-old-bridge-township.yaml](cousub-3402354705-old-bridge-township.yaml) |
| Middletown Township | 67,135 | code of ordinances | municode | [cousub-3402545990-middletown-township.yaml](cousub-3402545990-middletown-township.yaml) |
| Washington Township | 49,840 | meeting agendas | own site | [cousub-3401577180-washington-township.yaml](cousub-3401577180-washington-township.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
