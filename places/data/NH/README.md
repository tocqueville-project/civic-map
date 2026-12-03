# New Hampshire: what is mapped, and what is missing

This folder holds Tocqueville's record of New Hampshire: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for New Hampshire listed in tocqueville/places/data/NH/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| New Hampshire Revised Statutes Annotated | [official site](https://www.gencourt.state.nh.us/rsa/html/indexes/default.html) | HTML | Already saved by the project's own builder | Yes, 26,774 sections (General Court merged chapter pages as saved 14 and 15 Oct 2026) |
| New Hampshire Code of Administrative Rules | [official site](https://www.gencourt.state.nh.us/rules) | HTML | Already saved by the project's own builder | Yes, 40,400 sections (General Court's chapter files as saved 14 and 17 Oct 2026) |
| Constitution of New Hampshire | [official site](https://mm.nh.gov/files/uploads/sos/docs/nh-constitution.pdf) | not known | Already saved by the project's own builder | Yes, 156 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| New Hampshire Rulemaking Register (Office of Legislative Services) | [official site](https://gc.nh.gov/rules/register/default.aspx) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.youtube.com/@NHHouseofRepresentatives/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.youtube.com/@NHHouseofRepresentatives/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/@NewHampshireSenate/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| New Hampshire Public Utilities Commission (PUC) | not mapped |  | The site offers downloads |

The file lists 40 committees: 39 have a recordings page or an example recording mapped, and 39 of those have a known way to download them.

The state's own file is [state-33-new-hampshire.yaml](state-33-new-hampshire.yaml).

## Local governments

New Hampshire has 244 local governments: 221 towns, 13 cities, 10 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 227 | 2 | 15 | 0 |
| Meeting agendas | 142 | 34 | 29 | 39 |
| Meeting video | 202 | 4 | 34 | 4 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 60 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 35 | a script can download it, within limits |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 15 | a script can download it |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 4 | not worked out yet |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 3 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [Cablecast](../../VENDORS.md#cablecast) | 1 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 1 | the vendor refuses scripts |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 1 | the vendor refuses scripts |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Hillsborough County | county | 433,415 | code, meeting video | [county-33011-hillsborough-county.yaml](county-33011-hillsborough-county.yaml) |
| Rockingham County | county | 324,077 | code | [county-33015-rockingham-county.yaml](county-33015-rockingham-county.yaml) |
| Merrimack County | county | 158,078 | code, meeting video | [county-33013-merrimack-county.yaml](county-33013-merrimack-county.yaml) |
| Strafford County | county | 135,043 | code, agenda page | [county-33017-strafford-county.yaml](county-33017-strafford-county.yaml) |
| Manchester | city | 116,818 | zoning answer, meeting video | [place-3345140-manchester.yaml](place-3345140-manchester.yaml) |
| Grafton County | county | 93,225 | code | [county-33009-grafton-county.yaml](county-33009-grafton-county.yaml) |
| Nashua | city | 92,435 | zoning answer, boards, meeting video | [place-3350260-nashua.yaml](place-3350260-nashua.yaml) |
| Cheshire County | county | 78,269 | code | [county-33005-cheshire-county.yaml](county-33005-cheshire-county.yaml) |
| Belknap County | county | 65,147 | code | [county-33001-belknap-county.yaml](county-33001-belknap-county.yaml) |
| Carroll County | county | 52,784 | code, meeting video | [county-33003-carroll-county.yaml](county-33003-carroll-county.yaml) |
| Concord | city | 44,597 | zoning answer, code, meeting video | [place-3314200-concord.yaml](place-3314200-concord.yaml) |
| Sullivan County | county | 43,961 | code | [county-33019-sullivan-county.yaml](county-33019-sullivan-county.yaml) |
| Dover | city | 34,623 | zoning answer, boards | [place-3318820-dover.yaml](place-3318820-dover.yaml) |
| Town of Derry | town | 33,990 | zoning answer, boards, agenda page, meeting video | [cousub-3301517940-town-of-derry.yaml](cousub-3301517940-town-of-derry.yaml) |
| Rochester | city | 33,716 | zoning answer, boards | [place-3365140-rochester.yaml](place-3365140-rochester.yaml) |
| Town of Salem | town | 31,868 | zoning answer, code, meeting video | [cousub-3301566660-town-of-salem.yaml](cousub-3301566660-town-of-salem.yaml) |
| Coos County | county | 31,343 | code, meeting video | [county-33007-coos-county.yaml](county-33007-coos-county.yaml) |
| Town of Merrimack | town | 29,699 | zoning answer, meeting video | [cousub-3301147540-town-of-merrimack.yaml](cousub-3301147540-town-of-merrimack.yaml) |
| Town of Londonderry | town | 27,844 | zoning answer, code, boards | [cousub-3301543220-town-of-londonderry.yaml](cousub-3301543220-town-of-londonderry.yaml) |
| Town of Hudson | town | 26,001 | zoning answer, boards, meeting video | [cousub-3301137940-town-of-hudson.yaml](cousub-3301137940-town-of-hudson.yaml) |
| Town of Bedford | town | 23,973 | zoning answer, meeting video | [cousub-3301104500-town-of-bedford.yaml](cousub-3301104500-town-of-bedford.yaml) |
| Keene | city | 23,072 | zoning answer, code | [place-3339300-keene.yaml](place-3339300-keene.yaml) |
| Portsmouth | city | 23,028 | zoning answer, code, boards, agenda page | [place-3362900-portsmouth.yaml](place-3362900-portsmouth.yaml) |
| Town of Goffstown | town | 18,607 | zoning answer, code, boards | [cousub-3301129860-town-of-goffstown.yaml](cousub-3301129860-town-of-goffstown.yaml) |
| Laconia | city | 17,246 | zoning answer, meeting video | [place-3340180-laconia.yaml](place-3340180-laconia.yaml) |

### Mapped, but no way to download yet

38 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Hillsborough County | 433,415 | meeting agendas | own site | [county-33011-hillsborough-county.yaml](county-33011-hillsborough-county.yaml) |
| Rockingham County | 324,077 | meeting agendas | own site | [county-33015-rockingham-county.yaml](county-33015-rockingham-county.yaml) |
| Merrimack County | 158,078 | meeting agendas | own site | [county-33013-merrimack-county.yaml](county-33013-merrimack-county.yaml) |
| Manchester | 116,818 | code of ordinances | american legal | [place-3345140-manchester.yaml](place-3345140-manchester.yaml) |
| Grafton County | 93,225 | meeting agendas | own site | [county-33009-grafton-county.yaml](county-33009-grafton-county.yaml) |
| Cheshire County | 78,269 | meeting agendas | own site | [county-33005-cheshire-county.yaml](county-33005-cheshire-county.yaml) |
| Sullivan County | 43,961 | meeting agendas | own site | [county-33019-sullivan-county.yaml](county-33019-sullivan-county.yaml) |
| Dover | 34,623 | meeting agendas, meeting video | own site, TelVue | [place-3318820-dover.yaml](place-3318820-dover.yaml) |
| Rochester | 33,716 | meeting agendas, meeting video | own site, TelVue | [place-3365140-rochester.yaml](place-3365140-rochester.yaml) |
| Coos County | 31,343 | meeting agendas | own site | [county-33007-coos-county.yaml](county-33007-coos-county.yaml) |
| Town of Milford | 16,686 | meeting agendas | own site | [cousub-3301148020-town-of-milford.yaml](cousub-3301148020-town-of-milford.yaml) |
| Claremont | 13,032 | code of ordinances | municode | [place-3312900-claremont.yaml](place-3312900-claremont.yaml) |
| Somersworth | 12,171 | meeting video | TelVue | [place-3369940-somersworth.yaml](place-3369940-somersworth.yaml) |
| Town of Hanover | 12,054 | meeting agendas | own site | [cousub-3300933860-town-of-hanover.yaml](cousub-3300933860-town-of-hanover.yaml) |
| Town of Barrington | 9,642 | meeting agendas | own site | [cousub-3301703460-town-of-barrington.yaml](cousub-3301703460-town-of-barrington.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
