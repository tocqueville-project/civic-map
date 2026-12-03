# North Carolina: what is mapped, and what is missing

This folder holds Tocqueville's record of North Carolina: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for North Carolina listed in tocqueville/places/data/NC/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| General Statutes of North Carolina | [official site](https://www.ncleg.gov/Laws/GeneralStatutesTOC) | HTML, PDF | Already saved by the project's own builder | Yes, 28,064 sections (General Assembly chapter pages as saved 14 Oct 2026) |
| North Carolina Administrative Code | [official site](http://reports.oah.state.nc.us/ncac.asp) | PDF | Already saved by the project's own builder | Yes, 29,422 sections (Office of Administrative Hearings' chapter PDFs as saved 17 Oct 2026) |
| Constitution of North Carolina | [official site](https://www.ncleg.gov/EnactedLegislation/Constitution/NCConstitution.html) | not known | Already saved by the project's own builder | Yes, 154 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| North Carolina Register (Office of Administrative Hearings, 1st and 15th) | [official site](https://www.oah.nc.gov/rules-division/north-carolina-register) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.youtube.com/channel/UC-MHnEY6_Ha-PrivtOcofaw) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.youtube.com/channel/UC-MHnEY6_Ha-PrivtOcofaw) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/channel/UC-MHnEY6_Ha-PrivtOcofaw) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| North Carolina Utilities Commission (NCUC) | [recordings](https://www.youtube.com/@NCUtilitiesCommission) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 91 committees: 4 have a recordings page or an example recording mapped, and 4 of those have a known way to download them.

The state's own file is [state-37-north-carolina.yaml](state-37-north-carolina.yaml).

## Local governments

North Carolina has 649 local governments: 451 towns, 100 counties, 77 cities, 21 villages.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 506 | 142 | 1 | 0 |
| Meeting agendas | 309 | 107 | 17 | 216 |
| Meeting video | 415 | 6 | 94 | 134 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 210 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 79 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 63 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 42 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 35 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 15 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 7 | a script can download it, within limits |
| [Vimeo](../../VENDORS.md#vimeo) | 6 | a script can download it, within limits |
| [enCodePlus](../../VENDORS.md#encodeplus) | 6 | the vendor asks scripts to stay away |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 3 | not worked out yet |
| [eSCRIBE](../../VENDORS.md#escribe) | 2 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 2 | the vendor refuses scripts |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 2 | not worked out yet |
| [BoxCast](../../VENDORS.md#boxcast) | 1 | not worked out yet |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [Zoom cloud recordings](../../VENDORS.md#zoom) | 1 | the vendor asks scripts to stay away |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Charlotte | city | 964,784 | zoning answer, code | [place-3712000-charlotte.yaml](place-3712000-charlotte.yaml) |
| Raleigh | city | 506,306 | zoning answer, code, boards, agenda page | [place-3755000-raleigh.yaml](place-3755000-raleigh.yaml) |
| Cumberland County | county | 338,473 | zoning answer | [county-37051-cumberland-county.yaml](county-37051-cumberland-county.yaml) |
| Greensboro | city | 308,667 | zoning answer, code | [place-3728000-greensboro.yaml](place-3728000-greensboro.yaml) |
| Durham | city | 305,561 | zoning answer, code | [place-3719000-durham.yaml](place-3719000-durham.yaml) |
| Buncombe County | county | 277,417 | boards | [county-37021-buncombe-county.yaml](county-37021-buncombe-county.yaml) |
| Union County | county | 267,674 | zoning answer | [county-37179-union-county.yaml](county-37179-union-county.yaml) |
| Winston-Salem | city | 257,271 | zoning answer | [place-3775000-winston-salem.yaml](place-3775000-winston-salem.yaml) |
| Johnston County | county | 256,448 | zoning answer, code | [county-37101-johnston-county.yaml](county-37101-johnston-county.yaml) |
| New Hanover County | county | 245,959 | boards | [county-37129-new-hanover-county.yaml](county-37129-new-hanover-county.yaml) |
| Onslow County | county | 217,175 | zoning answer | [county-37133-onslow-county.yaml](county-37133-onslow-county.yaml) |
| Iredell County | county | 211,798 | zoning answer | [county-37097-iredell-county.yaml](county-37097-iredell-county.yaml) |
| Fayetteville | city | 209,120 | zoning answer | [place-3722920-fayetteville.yaml](place-3722920-fayetteville.yaml) |
| Cary | town | 183,582 | zoning answer, code | [place-3710740-cary.yaml](place-3710740-cary.yaml) |
| Pitt County | county | 182,936 | zoning answer, code | [county-37147-pitt-county.yaml](county-37147-pitt-county.yaml) |
| Davidson County | county | 180,182 | zoning answer, code | [county-37057-davidson-county.yaml](county-37057-davidson-county.yaml) |
| Rowan County | county | 155,096 | zoning answer | [county-37159-rowan-county.yaml](county-37159-rowan-county.yaml) |
| Wilmington | city | 126,809 | zoning answer, code | [place-3774440-wilmington.yaml](place-3774440-wilmington.yaml) |
| Henderson County | county | 122,375 | zoning answer, code | [county-37089-henderson-county.yaml](county-37089-henderson-county.yaml) |
| Wayne County | county | 122,278 | zoning answer | [county-37191-wayne-county.yaml](county-37191-wayne-county.yaml) |
| High Point | city | 120,571 | zoning answer, boards | [place-3731400-high-point.yaml](place-3731400-high-point.yaml) |
| Robeson County | county | 119,941 | boards, agenda page | [county-37155-robeson-county.yaml](county-37155-robeson-county.yaml) |
| Concord | city | 114,598 | zoning answer, boards, agenda page | [place-3714100-concord.yaml](place-3714100-concord.yaml) |
| Moore County | county | 110,619 | zoning answer, meeting video | [county-37125-moore-county.yaml](county-37125-moore-county.yaml) |
| Craven County | county | 105,025 | boards | [county-37049-craven-county.yaml](county-37049-craven-county.yaml) |

### Mapped, but no way to download yet

213 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Wake County | 1,257,235 | code of ordinances | municode | [county-37183-wake-county.yaml](county-37183-wake-county.yaml) |
| Mecklenburg County | 1,233,383 | code of ordinances | own site | [county-37119-mecklenburg-county.yaml](county-37119-mecklenburg-county.yaml) |
| Guilford County | 562,234 | code of ordinances | encodeplus | [county-37081-guilford-county.yaml](county-37081-guilford-county.yaml) |
| Forsyth County | 401,718 | code of ordinances, meeting agendas | municode, CivicWeb | [county-37067-forsyth-county.yaml](county-37067-forsyth-county.yaml) |
| Durham County | 347,240 | code of ordinances | municode | [county-37063-durham-county.yaml](county-37063-durham-county.yaml) |
| Cumberland County | 338,473 | code of ordinances | municode | [county-37051-cumberland-county.yaml](county-37051-cumberland-county.yaml) |
| Buncombe County | 277,417 | code of ordinances | municode | [county-37021-buncombe-county.yaml](county-37021-buncombe-county.yaml) |
| Union County | 267,674 | code of ordinances | municode | [county-37179-union-county.yaml](county-37179-union-county.yaml) |
| Winston-Salem | 257,271 | code of ordinances | municode | [place-3775000-winston-salem.yaml](place-3775000-winston-salem.yaml) |
| Johnston County | 256,448 | meeting agendas | own site | [county-37101-johnston-county.yaml](county-37101-johnston-county.yaml) |
| Cabarrus County | 249,725 | code of ordinances | own site | [county-37025-cabarrus-county.yaml](county-37025-cabarrus-county.yaml) |
| Gaston County | 246,558 | code of ordinances | municode | [county-37071-gaston-county.yaml](county-37071-gaston-county.yaml) |
| New Hanover County | 245,959 | code of ordinances | municode | [county-37129-new-hanover-county.yaml](county-37129-new-hanover-county.yaml) |
| Onslow County | 217,175 | code of ordinances | municode | [county-37133-onslow-county.yaml](county-37133-onslow-county.yaml) |
| Iredell County | 211,798 | code of ordinances | municode | [county-37097-iredell-county.yaml](county-37097-iredell-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
