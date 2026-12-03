# Oregon: what is mapped, and what is missing

This folder holds Tocqueville's record of Oregon: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Oregon listed in tocqueville/places/data/OR/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Oregon Revised Statutes | [official site](https://www.oregonlegislature.gov/bills_laws/pages/ors.aspx) | HTML | Already saved by the project's own builder | Yes, 65,580 sections (Oregon Revised Statutes, 2025 edition (changes made by the 2026 session are not in it)) |
| Oregon Administrative Rules | [official site](https://secure.sos.state.or.us/oard/) | not known | Already saved by the project's own builder | Yes, 40,824 sections (Oregon Administrative Rules Database, current rules as of 25 Oct 2026) |
| Constitution of Oregon | [official site](https://www.oregonlegislature.gov/bills_laws/Pages/OrConst.aspx) | not known | Already saved by the project's own builder | Yes, 259 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Oregon Bulletin (Secretary of State OARD) | [official site](https://secure.sos.state.or.us/oard/displayBulletins.action) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.oregonlegislature.gov/citizen_engagement/Pages/Legislative-Video.aspx) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://www.oregonlegislature.gov/citizen_engagement/Pages/Legislative-Video.aspx) | legislature website video player | No way written yet |
| Senate | [recordings](https://www.oregonlegislature.gov/citizen_engagement/Pages/Legislative-Video.aspx) | legislature website video player | No way written yet |
| Public Utility Commission of Oregon | [recordings](https://www.oregon.gov/puc/news-events) | Granicus | [Granicus video (ViewPublisher) guide](../../VENDORS.md#granicus): a script can download it, within limits |

The file lists 53 committees: 38 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-41-oregon.yaml](state-41-oregon.yaml).

## Local governments

Oregon has 276 local governments: 231 cities, 36 counties, 9 towns.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 187 | 34 | 55 | 0 |
| Meeting agendas | 141 | 49 | 8 | 78 |
| Meeting video | 200 | 6 | 47 | 23 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 65 | a script can download it, within limits |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 55 | a script can download it |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 32 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 23 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 15 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 7 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [Code Publishing Company](../../VENDORS.md#code-publishing) | 1 | the vendor refuses scripts |
| [Google Drive files](../../VENDORS.md#google-drive) | 1 | not worked out yet |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Multnomah County | county | 795,391 | code | [county-41051-multnomah-county.yaml](county-41051-multnomah-county.yaml) |
| Portland | city | 635,109 | zoning answer, code | [place-4159000-portland.yaml](place-4159000-portland.yaml) |
| Clackamas County | county | 426,280 | code | [county-41005-clackamas-county.yaml](county-41005-clackamas-county.yaml) |
| Lane County | county | 381,584 | code | [county-41039-lane-county.yaml](county-41039-lane-county.yaml) |
| Marion County | county | 355,777 | boards | [county-41047-marion-county.yaml](county-41047-marion-county.yaml) |
| Jackson County | county | 221,795 | code | [county-41029-jackson-county.yaml](county-41029-jackson-county.yaml) |
| Salem | city | 181,779 | zoning answer, code, meeting video | [place-4164900-salem.yaml](place-4164900-salem.yaml) |
| Eugene | city | 178,618 | zoning answer, code, boards | [place-4123850-eugene.yaml](place-4123850-eugene.yaml) |
| Linn County | county | 132,843 | code, boards, agenda page, meeting video | [county-41043-linn-county.yaml](county-41043-linn-county.yaml) |
| Douglas County | county | 111,951 | code | [county-41019-douglas-county.yaml](county-41019-douglas-county.yaml) |
| Gresham | city | 111,513 | zoning answer, code, boards | [place-4131250-gresham.yaml](place-4131250-gresham.yaml) |
| Hillsboro | city | 111,126 | zoning answer, code, boards | [place-4134100-hillsboro.yaml](place-4134100-hillsboro.yaml) |
| Yamhill County | county | 110,024 | code | [county-41071-yamhill-county.yaml](county-41071-yamhill-county.yaml) |
| Bend | city | 107,342 | zoning answer, code, boards, meeting video | [place-4105800-bend.yaml](place-4105800-bend.yaml) |
| Beaverton | city | 97,842 | zoning answer, code, meeting video | [place-4105350-beaverton.yaml](place-4105350-beaverton.yaml) |
| Polk County | county | 90,037 | code, boards | [county-41053-polk-county.yaml](county-41053-polk-county.yaml) |
| Josephine County | county | 87,867 | boards | [county-41033-josephine-county.yaml](county-41033-josephine-county.yaml) |
| Medford | city | 86,494 | zoning answer, code, boards, meeting video | [place-4147000-medford.yaml](place-4147000-medford.yaml) |
| Umatilla County | county | 81,119 | code, boards, agenda page | [county-41059-umatilla-county.yaml](county-41059-umatilla-county.yaml) |
| Klamath County | county | 70,274 | code | [county-41035-klamath-county.yaml](county-41035-klamath-county.yaml) |
| Coos County | county | 63,992 | code, boards | [county-41011-coos-county.yaml](county-41011-coos-county.yaml) |
| Corvallis | city | 61,499 | zoning answer, code, boards, meeting video | [place-4115800-corvallis.yaml](place-4115800-corvallis.yaml) |
| Springfield | city | 61,431 | zoning answer, boards, agenda page, meeting video | [place-4169600-springfield.yaml](place-4169600-springfield.yaml) |
| Tigard | city | 57,929 | zoning answer, boards, agenda page, meeting video | [place-4173650-tigard.yaml](place-4173650-tigard.yaml) |
| Albany | city | 56,894 | zoning answer, boards, agenda page | [place-4101000-albany.yaml](place-4101000-albany.yaml) |

### Mapped, but no way to download yet

77 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Washington County | 611,708 | code of ordinances | municode | [county-41067-washington-county.yaml](county-41067-washington-county.yaml) |
| Clackamas County | 426,280 | meeting agendas | own site | [county-41005-clackamas-county.yaml](county-41005-clackamas-county.yaml) |
| Lane County | 381,584 | meeting agendas | CivicLive | [county-41039-lane-county.yaml](county-41039-lane-county.yaml) |
| Marion County | 355,777 | code of ordinances | code publishing | [county-41047-marion-county.yaml](county-41047-marion-county.yaml) |
| Jackson County | 221,795 | meeting video | county website (videoplayer.telvue.com) | [county-41029-jackson-county.yaml](county-41029-jackson-county.yaml) |
| Deschutes County | 213,072 | code of ordinances | municode | [county-41017-deschutes-county.yaml](county-41017-deschutes-county.yaml) |
| Gresham | 111,513 | meeting agendas | own site | [place-4131250-gresham.yaml](place-4131250-gresham.yaml) |
| Bend | 107,342 | meeting agendas | own site | [place-4105800-bend.yaml](place-4105800-bend.yaml) |
| Benton County | 97,728 | code of ordinances | municode | [county-41003-benton-county.yaml](county-41003-benton-county.yaml) |
| Klamath County | 70,274 | meeting video | county website (www.klamathcounty.org) | [county-41035-klamath-county.yaml](county-41035-klamath-county.yaml) |
| Coos County | 63,992 | meeting agendas | own site | [county-41011-coos-county.yaml](county-41011-coos-county.yaml) |
| Corvallis | 61,499 | meeting agendas | own site | [place-4115800-corvallis.yaml](place-4115800-corvallis.yaml) |
| Columbia County | 54,091 | meeting agendas, meeting video | EvoGov, county website (www.columbiacountyor.gov) | [county-41009-columbia-county.yaml](county-41009-columbia-county.yaml) |
| Lincoln County | 50,636 | code of ordinances | municode | [county-41041-lincoln-county.yaml](county-41041-lincoln-county.yaml) |
| Oregon City | 38,175 | code of ordinances | municode | [place-4155200-oregon-city.yaml](place-4155200-oregon-city.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
