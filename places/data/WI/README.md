# Wisconsin: what is mapped, and what is missing

This folder holds Tocqueville's record of Wisconsin: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Wisconsin listed in tocqueville/places/data/WI/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Wisconsin Statutes | [official site](https://docs.legis.wisconsin.gov/statutes/statutes) | JSON (site also serves HTML and PDF per section) | Whole-code download: [JSON API feed (per-page .json), internal_timestamp 2026-09-30; statutes current through 2025 Wisconsin Act 247, published 2026-10-01](https://docs.legis.wisconsin.gov/statutes/statutes.json) | Yes, 18,153 sections (Updated through 2025 Wisconsin Act 247; published October 1, 2026) |
| Wisconsin Administrative Code | [official site](https://docs.legis.wisconsin.gov/code/admin_code) | JSON (site also serves HTML and PDF per section) | Whole-code download: [JSON API feed (per-page .json); code current through Register, September 2026, No. 849 — no exact date shown](https://docs.legis.wisconsin.gov/code/admin_code.json) | Yes, 23,586 sections (Legislative Reference Bureau Administrative Code data service as saved 23 Oct 2026) |
| Constitution of Wisconsin | [official site](https://docs.legis.wisconsin.gov/constitution/wi_unannotated) | not known | Already saved by the project's own builder | Yes, 161 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Wisconsin Administrative Register JSON | [official site](https://docs.legis.wisconsin.gov/code/register) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| Assembly | [recordings](https://legis.wisconsin.gov/today) |  | No way written yet |
| Joint and interim committees | [recordings](https://legis.wisconsin.gov/today) |  | No way written yet |
| Senate | [recordings](https://legis.wisconsin.gov/today) |  | No way written yet |
| Public Service Commission of Wisconsin (PSC) | [recordings](https://www.youtube.com/@PSCWI-Hearings) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 80 committees: 58 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-55-wisconsin.yaml](state-55-wisconsin.yaml).

## Local governments

Wisconsin has 1,921 local governments: 1,241 towns, 418 villages, 190 cities, 72 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,602 | 107 | 212 | 0 |
| Meeting agendas | 1,416 | 375 | 46 | 84 |
| Meeting video | 1,792 | 2 | 101 | 26 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 208 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 111 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 87 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 59 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 21 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 10 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 5 | a script can download it, within limits |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 5 | not worked out yet |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 4 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 4 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 2 | a script can download it, within limits |
| [SuiteOne Media](../../VENDORS.md#suiteone) | 1 | a script can download it |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Cablecast](../../VENDORS.md#cablecast) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Dane County | county | 590,375 | code | [county-55025-dane-county.yaml](county-55025-dane-county.yaml) |
| Milwaukee | city | 562,407 | zoning answer, code | [place-5553000-milwaukee.yaml](place-5553000-milwaukee.yaml) |
| Madison | city | 286,233 | zoning answer, meeting video | [place-5548000-madison.yaml](place-5548000-madison.yaml) |
| Brown County | county | 275,803 | code, meeting video | [county-55009-brown-county.yaml](county-55009-brown-county.yaml) |
| Outagamie County | county | 195,894 | meeting video | [county-55087-outagamie-county.yaml](county-55087-outagamie-county.yaml) |
| Winnebago County | county | 174,218 | code | [county-55139-winnebago-county.yaml](county-55139-winnebago-county.yaml) |
| Kenosha County | county | 168,448 | zoning answer, code | [county-55059-kenosha-county.yaml](county-55059-kenosha-county.yaml) |
| Rock County | county | 166,472 | code | [county-55105-rock-county.yaml](county-55105-rock-county.yaml) |
| Marathon County | county | 139,432 | zoning answer | [county-55073-marathon-county.yaml](county-55073-marathon-county.yaml) |
| La Crosse County | county | 121,339 | zoning answer, code | [county-55063-la-crosse-county.yaml](county-55063-la-crosse-county.yaml) |
| Eau Claire County | county | 109,033 | boards | [county-55035-eau-claire-county.yaml](county-55035-eau-claire-county.yaml) |
| Green Bay | city | 106,675 | zoning answer, code, boards, meeting video | [place-5531000-green-bay.yaml](place-5531000-green-bay.yaml) |
| Fond du Lac County | county | 104,669 | meeting video | [county-55039-fond-du-lac-county.yaml](county-55039-fond-du-lac-county.yaml) |
| Kenosha | city | 99,239 | zoning answer, boards | [place-5539225-kenosha.yaml](place-5539225-kenosha.yaml) |
| Ozaukee County | county | 94,346 | code, meeting video | [county-55089-ozaukee-county.yaml](county-55089-ozaukee-county.yaml) |
| Manitowoc County | county | 81,710 | zoning answer, code | [county-55071-manitowoc-county.yaml](county-55071-manitowoc-county.yaml) |
| Racine | city | 77,908 | zoning answer | [place-5566000-racine.yaml](place-5566000-racine.yaml) |
| Appleton | city | 75,452 | zoning answer, code | [place-5502375-appleton.yaml](place-5502375-appleton.yaml) |
| Wood County | county | 74,060 | code | [county-55141-wood-county.yaml](county-55141-wood-county.yaml) |
| Eau Claire | city | 72,465 | zoning answer, code, boards, agenda page, meeting video | [place-5522300-eau-claire.yaml](place-5522300-eau-claire.yaml) |
| Waukesha | city | 70,872 | zoning answer, code, boards, agenda page, meeting video | [place-5584250-waukesha.yaml](place-5584250-waukesha.yaml) |
| Oshkosh | city | 67,460 | zoning answer, code, boards | [place-5560500-oshkosh.yaml](place-5560500-oshkosh.yaml) |
| Janesville | city | 66,929 | zoning answer, code, boards, meeting video | [place-5537825-janesville.yaml](place-5537825-janesville.yaml) |
| Sauk County | county | 66,652 | zoning answer | [county-55111-sauk-county.yaml](county-55111-sauk-county.yaml) |
| West Allis | city | 60,119 | zoning answer, code | [place-5585300-west-allis.yaml](place-5585300-west-allis.yaml) |

### Mapped, but no way to download yet

432 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Milwaukee County | 924,216 | code of ordinances | municode | [county-55079-milwaukee-county.yaml](county-55079-milwaukee-county.yaml) |
| Waukesha County | 417,210 | code of ordinances, meeting agendas | own site, own site | [county-55133-waukesha-county.yaml](county-55133-waukesha-county.yaml) |
| Madison | 286,233 | code of ordinances | municode | [place-5548000-madison.yaml](place-5548000-madison.yaml) |
| Brown County | 275,803 | meeting agendas | own site | [county-55009-brown-county.yaml](county-55009-brown-county.yaml) |
| Racine County | 198,919 | code of ordinances | municode | [county-55101-racine-county.yaml](county-55101-racine-county.yaml) |
| Outagamie County | 195,894 | code of ordinances, meeting agendas | municode, own site | [county-55087-outagamie-county.yaml](county-55087-outagamie-county.yaml) |
| Marathon County | 139,432 | code of ordinances | municode | [county-55073-marathon-county.yaml](county-55073-marathon-county.yaml) |
| Washington County | 139,238 | meeting agendas | own site | [county-55131-washington-county.yaml](county-55131-washington-county.yaml) |
| La Crosse County | 121,339 | meeting agendas | own site | [county-55063-la-crosse-county.yaml](county-55063-la-crosse-county.yaml) |
| Sheboygan County | 118,047 | code of ordinances, meeting agendas | own site, own site | [county-55117-sheboygan-county.yaml](county-55117-sheboygan-county.yaml) |
| Eau Claire County | 109,033 | code of ordinances | own site | [county-55035-eau-claire-county.yaml](county-55035-eau-claire-county.yaml) |
| Green Bay | 106,675 | meeting agendas | own site | [place-5531000-green-bay.yaml](place-5531000-green-bay.yaml) |
| Walworth County | 106,127 | code of ordinances | municode | [county-55127-walworth-county.yaml](county-55127-walworth-county.yaml) |
| Fond du Lac County | 104,669 | code of ordinances | municode | [county-55039-fond-du-lac-county.yaml](county-55039-fond-du-lac-county.yaml) |
| Kenosha | 99,239 | code of ordinances | municode | [place-5539225-kenosha.yaml](place-5539225-kenosha.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
