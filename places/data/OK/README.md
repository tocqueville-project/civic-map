# Oklahoma: what is mapped, and what is missing

This folder holds Tocqueville's record of Oklahoma: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Oklahoma listed in tocqueville/places/data/OK/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Oklahoma Statutes | [official site](https://www.oklegislature.gov/osstatuestitle.html) | PDF | Already saved by the project's own builder | Yes, 35,116 sections (Legislature's complete-title PDFs as saved 15 Oct 2026) |
| Oklahoma Administrative Code | [official site](https://www.sos.ok.gov/oar/) | could not verify | Already saved by the project's own builder | Yes, 60,590 sections (Oklahoma Administrative Code as the rules service served it on 23 Oct 2026) |
| Constitution of Oklahoma | [official site](https://oksenate.gov/sites/default/files/2019-12/AllOKConstitutionArticles.pdf) | not known | Already saved by the project's own builder | Yes, 413 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Oklahoma Register (rules.ok.gov) and agency rule pages | [official site](https://oklahoma.gov/deq/rules-and-regulations/proposed-rules-regulations.html) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://sg001-harmony.sliq.net/00283/Harmony/en/View/UpcomingEvents/) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Joint and interim committees | [recordings](https://sg001-harmony.sliq.net/00283/Harmony/en/View/UpcomingEvents/) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Senate | [recordings](https://oksenate.gov/live-proceedings) | legislature website video player | No way written yet |
| Oklahoma Corporation Commission (OCC), Public Utility Division | [recordings](https://oklahoma.gov/occ/public-meetings/2026-commission-meetings.html) | Zoom or Teams recording | [Zoom cloud recordings guide](../../VENDORS.md#zoom): the vendor asks scripts to stay away |

The file lists 58 committees: 55 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-40-oklahoma.yaml](state-40-oklahoma.yaml).

## Local governments

Oklahoma has 668 local governments: 426 towns, 165 cities, 77 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 625 | 34 | 9 | 0 |
| Meeting agendas | 524 | 78 | 11 | 55 |
| Meeting video | 625 | 4 | 19 | 20 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 36 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 31 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 18 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 10 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 10 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 6 | a script can download it |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 3 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Oklahoma City | city | 719,849 | zoning answer, code, boards, agenda page | [place-4055000-oklahoma-city.yaml](place-4055000-oklahoma-city.yaml) |
| Tulsa County | county | 698,782 | boards | [county-40143-tulsa-county.yaml](county-40143-tulsa-county.yaml) |
| Tulsa | city | 416,209 | zoning answer, boards, meeting video | [place-4075000-tulsa.yaml](place-4075000-tulsa.yaml) |
| Cleveland County | county | 303,973 | code | [county-40027-cleveland-county.yaml](county-40027-cleveland-county.yaml) |
| Canadian County | county | 187,189 | code, meeting video | [county-40017-canadian-county.yaml](county-40017-canadian-county.yaml) |
| Norman | city | 130,943 | zoning answer | [place-4052500-norman.yaml](place-4052500-norman.yaml) |
| Broken Arrow | city | 124,991 | zoning answer, code, boards, agenda page, meeting video | [place-4009050-broken-arrow.yaml](place-4009050-broken-arrow.yaml) |
| Comanche County | county | 122,158 | code, meeting video | [county-40031-comanche-county.yaml](county-40031-comanche-county.yaml) |
| Edmond | city | 100,479 | zoning answer, code, agenda page | [place-4023200-edmond.yaml](place-4023200-edmond.yaml) |
| Wagoner County | county | 93,263 | code | [county-40145-wagoner-county.yaml](county-40145-wagoner-county.yaml) |
| Lawton | city | 90,503 | zoning answer, code, meeting video | [place-4041850-lawton.yaml](place-4041850-lawton.yaml) |
| Payne County | county | 83,889 | code | [county-40119-payne-county.yaml](county-40119-payne-county.yaml) |
| Pottawatomie County | county | 75,102 | code, meeting video | [county-40125-pottawatomie-county.yaml](county-40125-pottawatomie-county.yaml) |
| Muskogee County | county | 66,708 | code, meeting video | [county-40101-muskogee-county.yaml](county-40101-muskogee-county.yaml) |
| Moore | city | 63,609 | zoning answer, code, boards, agenda page | [place-4049200-moore.yaml](place-4049200-moore.yaml) |
| Garfield County | county | 61,779 | code, boards, meeting video | [county-40047-garfield-county.yaml](county-40047-garfield-county.yaml) |
| Grady County | county | 59,128 | code, meeting video | [county-40051-grady-county.yaml](county-40051-grady-county.yaml) |
| Midwest City | city | 58,799 | zoning answer, boards | [place-4048350-midwest-city.yaml](place-4048350-midwest-city.yaml) |
| Logan County | county | 55,473 | code, meeting video | [county-40083-logan-county.yaml](county-40083-logan-county.yaml) |
| Washington County | county | 54,037 | boards, meeting video | [county-40147-washington-county.yaml](county-40147-washington-county.yaml) |
| Bryan County | county | 51,367 | zoning answer, code | [county-40013-bryan-county.yaml](county-40013-bryan-county.yaml) |
| Enid | city | 50,297 | zoning answer | [place-4023950-enid.yaml](place-4023950-enid.yaml) |
| Le Flore County | county | 50,196 | code, boards, agenda page, meeting video | [county-40079-le-flore-county.yaml](county-40079-le-flore-county.yaml) |
| Stillwater | city | 50,046 | zoning answer, code, boards | [place-4070300-stillwater.yaml](place-4070300-stillwater.yaml) |
| McClain County | county | 49,647 | code, meeting video | [county-40087-mcclain-county.yaml](county-40087-mcclain-county.yaml) |

### Mapped, but no way to download yet

99 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Oklahoma County | 822,125 | code of ordinances | own site | [county-40109-oklahoma-county.yaml](county-40109-oklahoma-county.yaml) |
| Tulsa County | 698,782 | code of ordinances | own site | [county-40143-tulsa-county.yaml](county-40143-tulsa-county.yaml) |
| Tulsa | 416,209 | code of ordinances, meeting agendas | municode, own site | [place-4075000-tulsa.yaml](place-4075000-tulsa.yaml) |
| Canadian County | 187,189 | meeting agendas | own site | [county-40017-canadian-county.yaml](county-40017-canadian-county.yaml) |
| Rogers County | 102,197 | code of ordinances | own site | [county-40131-rogers-county.yaml](county-40131-rogers-county.yaml) |
| Wagoner County | 93,263 | meeting video | SoniClear | [county-40145-wagoner-county.yaml](county-40145-wagoner-county.yaml) |
| Payne County | 83,889 | meeting agendas, meeting video | own site, SharePoint or Teams | [county-40119-payne-county.yaml](county-40119-payne-county.yaml) |
| Creek County | 74,967 | code of ordinances, meeting agendas, meeting video | own site, own site, Facebook | [county-40037-creek-county.yaml](county-40037-creek-county.yaml) |
| Muskogee County | 66,708 | meeting agendas | OKCounties | [county-40101-muskogee-county.yaml](county-40101-muskogee-county.yaml) |
| Garfield County | 61,779 | meeting agendas | own site | [county-40047-garfield-county.yaml](county-40047-garfield-county.yaml) |
| Midwest City | 58,799 | code of ordinances | municode | [place-4048350-midwest-city.yaml](place-4048350-midwest-city.yaml) |
| Washington County | 54,037 | code of ordinances, meeting agendas | other, own site | [county-40147-washington-county.yaml](county-40147-washington-county.yaml) |
| Bryan County | 51,367 | meeting agendas | own site | [county-40013-bryan-county.yaml](county-40013-bryan-county.yaml) |
| Enid | 50,297 | code of ordinances | american legal | [place-4023950-enid.yaml](place-4023950-enid.yaml) |
| McClain County | 49,647 | meeting agendas | own site | [county-40087-mcclain-county.yaml](county-40087-mcclain-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
