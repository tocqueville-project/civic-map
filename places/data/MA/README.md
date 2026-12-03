# Massachusetts: what is mapped, and what is missing

This folder holds Tocqueville's record of Massachusetts: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Massachusetts listed in tocqueville/places/data/MA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| General Laws of Massachusetts | [official site](https://malegislature.gov/Laws/GeneralLaws) | HTML | Already saved by the project's own builder | Yes, 26,201 sections (Legislature's General Laws pages as saved 14 to 17 Oct 2026) |
| Code of Massachusetts Regulations | [official site](https://www.mass.gov/regulations) | HTML (pages); PDF (full rule text) | Already saved by the project's own builder | Yes, 19,571 sections (Code of Massachusetts Regulations as the Trial Court Law Libraries posted it on 23 Oct 2026) |
| Constitution of Massachusetts | [official site](https://malegislature.gov/Laws/Constitution) | not known | Already saved by the project's own builder | Yes, 162 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Massachusetts Register via the State Library's DSpace repository | [official site](https://archives.lib.state.ma.us/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://malegislature.gov/Events/Search) | legislature website video player | The site offers downloads |
| Joint and interim committees | [recordings](https://malegislature.gov/Events/Search) | legislature website video player | The site offers downloads |
| Senate | [recordings](https://malegislature.gov/Events/Search) | legislature website video player | The site offers downloads |
| Department of Public Utilities (DPU) | not mapped |  |  |

The file lists 57 committees: 41 have a recordings page or an example recording mapped, and 41 of those have a known way to download them.

The state's own file is [state-25-massachusetts.yaml](state-25-massachusetts.yaml).

## Local governments

Massachusetts has 356 local governments: 293 towns, 58 cities, 5 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 189 | 4 | 163 | 0 |
| Meeting agendas | 93 | 28 | 12 | 223 |
| Meeting video | 263 | 3 | 72 | 18 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 181 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 163 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 76 | a script can download it, within limits |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 12 | a script can download it |
| [Cablecast](../../VENDORS.md#cablecast) | 10 | a script can download it |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 3 | not worked out yet |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 3 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 2 | a script can download it, within limits |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 2 | not worked out yet |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [enCodePlus](../../VENDORS.md#encodeplus) | 1 | the vendor asks scripts to stay away |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Norfolk County | county | 739,749 | code | [county-25021-norfolk-county.yaml](county-25021-norfolk-county.yaml) |
| Boston | city | 672,973 | zoning answer, code | [place-2507000-boston.yaml](place-2507000-boston.yaml) |
| Bristol County | county | 593,640 | code, meeting video | [county-25005-bristol-county.yaml](county-25005-bristol-county.yaml) |
| Plymouth County | county | 546,829 | code | [county-25023-plymouth-county.yaml](county-25023-plymouth-county.yaml) |
| Barnstable County | county | 233,539 | code | [county-25001-barnstable-county.yaml](county-25001-barnstable-county.yaml) |
| Worcester | city | 213,862 | zoning answer, code, boards | [place-2582000-worcester.yaml](place-2582000-worcester.yaml) |
| Springfield | city | 154,702 | zoning answer, meeting video | [place-2567000-springfield.yaml](place-2567000-springfield.yaml) |
| Cambridge | city | 122,588 | zoning answer, code, boards, meeting video | [place-2511000-cambridge.yaml](place-2511000-cambridge.yaml) |
| Lowell | city | 119,971 | zoning answer | [place-2537000-lowell.yaml](place-2537000-lowell.yaml) |
| Brockton | city | 106,134 | zoning answer, code, boards | [place-2509000-brockton.yaml](place-2509000-brockton.yaml) |
| Lynn | city | 104,236 | zoning answer, code, meeting video | [place-2537490-lynn.yaml](place-2537490-lynn.yaml) |
| Quincy | city | 103,173 | zoning answer | [place-2555745-quincy.yaml](place-2555745-quincy.yaml) |
| New Bedford | city | 101,834 | zoning answer, code, boards, meeting video | [place-2545000-new-bedford.yaml](place-2545000-new-bedford.yaml) |
| Fall River | city | 95,298 | zoning answer, meeting video | [place-2523000-fall-river.yaml](place-2523000-fall-river.yaml) |
| Newton | city | 90,741 | zoning answer, code, meeting video | [place-2545560-newton.yaml](place-2545560-newton.yaml) |
| Lawrence | city | 89,320 | zoning answer, code, meeting video | [place-2534550-lawrence.yaml](place-2534550-lawrence.yaml) |
| Somerville | city | 84,211 | zoning answer | [place-2562535-somerville.yaml](place-2562535-somerville.yaml) |
| Framingham | city | 73,021 | zoning answer, boards | [place-2524960-framingham.yaml](place-2524960-framingham.yaml) |
| Haverhill | city | 68,361 | zoning answer, agenda page, meeting video | [place-2529405-haverhill.yaml](place-2529405-haverhill.yaml) |
| Town of Plymouth | town | 67,846 | zoning answer, meeting video | [cousub-2502354310-town-of-plymouth.yaml](cousub-2502354310-town-of-plymouth.yaml) |
| Malden | city | 66,370 | zoning answer, code, meeting video | [place-2537875-malden.yaml](place-2537875-malden.yaml) |
| Waltham | city | 65,037 | zoning answer | [place-2572600-waltham.yaml](place-2572600-waltham.yaml) |
| Town of Brookline | town | 63,414 | zoning answer | [cousub-2502109175-town-of-brookline.yaml](cousub-2502109175-town-of-brookline.yaml) |
| Taunton | city | 62,522 | zoning answer, meeting video | [place-2569170-taunton.yaml](place-2569170-taunton.yaml) |
| Revere | city | 60,141 | zoning answer | [place-2556585-revere.yaml](place-2556585-revere.yaml) |

### Mapped, but no way to download yet

35 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Barnstable County | 233,539 | meeting agendas | own site | [county-25001-barnstable-county.yaml](county-25001-barnstable-county.yaml) |
| Worcester | 213,862 | meeting agendas | own site | [place-2582000-worcester.yaml](place-2582000-worcester.yaml) |
| Cambridge | 122,588 | meeting agendas | own site | [place-2511000-cambridge.yaml](place-2511000-cambridge.yaml) |
| New Bedford | 101,834 | meeting agendas | own site | [place-2545000-new-bedford.yaml](place-2545000-new-bedford.yaml) |
| Somerville | 84,211 | code of ordinances | encodeplus | [place-2562535-somerville.yaml](place-2562535-somerville.yaml) |
| Framingham | 73,021 | meeting agendas | IQM2 | [place-2524960-framingham.yaml](place-2524960-framingham.yaml) |
| Peabody | 55,953 | code of ordinances | municode | [place-2552490-peabody.yaml](place-2552490-peabody.yaml) |
| Barnstable Town | 50,101 | meeting agendas | own site | [place-2503690-barnstable-town.yaml](place-2503690-barnstable-town.yaml) |
| Woburn | 43,962 | meeting agendas | own site | [place-2581035-woburn.yaml](place-2581035-woburn.yaml) |
| Fitchburg | 42,136 | meeting video | TelVue | [place-2523875-fitchburg.yaml](place-2523875-fitchburg.yaml) |
| Holyoke | 38,023 | code of ordinances | municode | [place-2530840-holyoke.yaml](place-2530840-holyoke.yaml) |
| Town of Natick | 36,969 | meeting video | TelVue | [cousub-2501743895-town-of-natick.yaml](cousub-2501743895-town-of-natick.yaml) |
| Town of Wellesley | 31,239 | meeting video | TelVue | [cousub-2502174175-town-of-wellesley.yaml](cousub-2502174175-town-of-wellesley.yaml) |
| Melrose | 29,597 | meeting agendas | own site | [place-2540115-melrose.yaml](place-2540115-melrose.yaml) |
| Newburyport | 19,148 | code of ordinances | municode | [place-2545245-newburyport.yaml](place-2545245-newburyport.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
