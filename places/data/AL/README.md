# Alabama: what is mapped, and what is missing

This folder holds Tocqueville's record of Alabama: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Alabama listed in tocqueville/places/data/AL/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Code of Alabama 1975 | [official site](https://alison.legislature.state.al.us/code-of-alabama) | HTML | Already saved by the project's own builder | Yes, 48,504 sections (Legislature's code data service as read 16 Oct 2026) |
| Alabama Administrative Code | [official site](https://www.alabamaadministrativecode.state.al.us/) | HTML and JSON | Already saved by the project's own builder | Yes, 18,618 sections (Alabama Administrative Code, every chapter as it stood on 24 Oct 2026) |
| Constitution of Alabama | [official site](https://alison.legislature.state.al.us/graphql#ConstitutionPrintContent) | not known | Already saved by the project's own builder | Yes, 1,124 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Alabama Administrative Monthly (Legislative Services Agency), monthly PDF | [official site](https://admincode.legislature.state.al.us/administrative-monthly) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | not mapped | legislature website video player |  |
| Joint and interim committees | not mapped | legislature website video player |  |
| Senate | not mapped | legislature website video player |  |
| Alabama Public Service Commission (APSC) | [recordings](https://psc.alabama.gov/) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 77 committees: 51 have a recordings page or an example recording mapped, and 51 of those have a known way to download them.

The state's own file is [state-01-alabama.yaml](state-01-alabama.yaml).

## Local governments

Alabama has 532 local governments: 278 towns, 187 cities, 67 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 498 | 32 | 2 | 0 |
| Meeting agendas | 399 | 52 | 9 | 72 |
| Meeting video | 440 | 10 | 45 | 37 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 72 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 33 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 28 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 10 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 8 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 3 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 2 | a script can download it |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Jefferson County | county | 665,742 | boards | [county-01073-jefferson-county.yaml](county-01073-jefferson-county.yaml) |
| Madison County | county | 433,516 | code, meeting video | [county-01089-madison-county.yaml](county-01089-madison-county.yaml) |
| Mobile County | county | 411,658 | code | [county-01097-mobile-county.yaml](county-01097-mobile-county.yaml) |
| Tuscaloosa County | county | 241,368 | code | [county-01125-tuscaloosa-county.yaml](county-01125-tuscaloosa-county.yaml) |
| Huntsville | city | 233,627 | zoning answer | [place-0137000-huntsville.yaml](place-0137000-huntsville.yaml) |
| Montgomery County | county | 225,891 | code | [county-01101-montgomery-county.yaml](county-01101-montgomery-county.yaml) |
| Mobile | city | 200,824 | zoning answer, code | [place-0150000-mobile.yaml](place-0150000-mobile.yaml) |
| Birmingham | city | 195,893 | zoning answer, code, boards, agenda page | [place-0107000-birmingham.yaml](place-0107000-birmingham.yaml) |
| Montgomery | city | 195,300 | zoning answer, code, boards | [place-0151000-montgomery.yaml](place-0151000-montgomery.yaml) |
| Morgan County | county | 126,483 | code | [county-01103-morgan-county.yaml](county-01103-morgan-county.yaml) |
| Limestone County | county | 122,928 | code, meeting video | [county-01083-limestone-county.yaml](county-01083-limestone-county.yaml) |
| Calhoun County | county | 115,834 | code, meeting video | [county-01015-calhoun-county.yaml](county-01015-calhoun-county.yaml) |
| Tuscaloosa | city | 114,316 | zoning answer, code | [place-0177256-tuscaloosa.yaml](place-0177256-tuscaloosa.yaml) |
| Houston County | county | 110,318 | code | [county-01069-houston-county.yaml](county-01069-houston-county.yaml) |
| Etowah County | county | 103,886 | code, meeting video | [county-01055-etowah-county.yaml](county-01055-etowah-county.yaml) |
| Marshall County | county | 103,537 | code | [county-01095-marshall-county.yaml](county-01095-marshall-county.yaml) |
| St. Clair County | county | 98,206 | code, boards | [county-01115-st-clair-county.yaml](county-01115-st-clair-county.yaml) |
| Lauderdale County | county | 97,135 | code, agenda page, meeting video | [county-01077-lauderdale-county.yaml](county-01077-lauderdale-county.yaml) |
| Cullman County | county | 94,009 | code | [county-01043-cullman-county.yaml](county-01043-cullman-county.yaml) |
| Hoover | city | 93,550 | zoning answer, code, boards | [place-0135896-hoover.yaml](place-0135896-hoover.yaml) |
| Elmore County | county | 91,577 | code | [county-01051-elmore-county.yaml](county-01051-elmore-county.yaml) |
| Auburn | city | 85,113 | zoning answer, code, boards, agenda page | [place-0103076-auburn.yaml](place-0103076-auburn.yaml) |
| Talladega County | county | 81,603 | code, agenda page, meeting video | [county-01121-talladega-county.yaml](county-01121-talladega-county.yaml) |
| DeKalb County | county | 74,085 | code, meeting video | [county-01049-dekalb-county.yaml](county-01049-dekalb-county.yaml) |
| Dothan | city | 72,060 | zoning answer | [place-0121184-dothan.yaml](place-0121184-dothan.yaml) |

### Mapped, but no way to download yet

82 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Jefferson County | 665,742 | code of ordinances, meeting agendas | other, Granicus | [county-01073-jefferson-county.yaml](county-01073-jefferson-county.yaml) |
| Madison County | 433,516 | meeting agendas | own site | [county-01089-madison-county.yaml](county-01089-madison-county.yaml) |
| Mobile County | 411,658 | meeting agendas | own site | [county-01097-mobile-county.yaml](county-01097-mobile-county.yaml) |
| Baldwin County | 267,761 | code of ordinances | own site | [county-01003-baldwin-county.yaml](county-01003-baldwin-county.yaml) |
| Tuscaloosa County | 241,368 | meeting agendas, meeting video | own site, Facebook | [county-01125-tuscaloosa-county.yaml](county-01125-tuscaloosa-county.yaml) |
| Shelby County | 238,552 | code of ordinances, meeting video | other, Facebook | [county-01117-shelby-county.yaml](county-01117-shelby-county.yaml) |
| Huntsville | 233,627 | code of ordinances | municode | [place-0137000-huntsville.yaml](place-0137000-huntsville.yaml) |
| Montgomery County | 225,891 | meeting agendas | CivicWeb | [county-01101-montgomery-county.yaml](county-01101-montgomery-county.yaml) |
| Lee County | 189,881 | code of ordinances, meeting video | other, Facebook | [county-01081-lee-county.yaml](county-01081-lee-county.yaml) |
| Morgan County | 126,483 | meeting agendas, meeting video | own site, Facebook | [county-01103-morgan-county.yaml](county-01103-morgan-county.yaml) |
| Limestone County | 122,928 | meeting agendas | own site | [county-01083-limestone-county.yaml](county-01083-limestone-county.yaml) |
| Calhoun County | 115,834 | meeting agendas | own site | [county-01015-calhoun-county.yaml](county-01015-calhoun-county.yaml) |
| Houston County | 110,318 | meeting agendas | own site | [county-01069-houston-county.yaml](county-01069-houston-county.yaml) |
| Etowah County | 103,886 | meeting agendas | own site | [county-01055-etowah-county.yaml](county-01055-etowah-county.yaml) |
| Marshall County | 103,537 | meeting agendas | own site | [county-01095-marshall-county.yaml](county-01095-marshall-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
