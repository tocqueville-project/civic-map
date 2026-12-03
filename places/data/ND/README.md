# North Dakota: what is mapped, and what is missing

This folder holds Tocqueville's record of North Dakota: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for North Dakota listed in tocqueville/places/data/ND/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| North Dakota Century Code | [official site](https://ndlegis.gov/general-information/north-dakota-century-code) | HTML, PDF | Already saved by the project's own builder | Yes, 29,113 sections (Legislative Council data file last updated 2026-09-15) |
| North Dakota Administrative Code | [official site](https://ndlegis.gov/prod/agency-rules/north-dakota-administrative-code/) | PDF | Already saved by the project's own builder | Yes, 13,740 sections (Legislative Council's Administrative Code files as saved 14 Oct 2026) |
| Constitution of North Dakota | [official site](https://ndlegis.gov/constit/a01.pdf) | not known | Already saved by the project's own builder | Yes, 191 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| North Dakota DEQ public notice RSS (North Dakota has no register) | [official site](https://deq.nd.gov/publicnotice.aspx) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://ndlegis.gov/assembly/69-2025/regular/member-video/index.html) | Sliq or Harmony | The site offers downloads |
| Joint and interim committees | [recordings](https://ndlegis.gov/assembly/69-2025/special-2/member-video/index.html) | Sliq or Harmony | The site offers downloads |
| Senate | [recordings](https://ndlegis.gov/assembly/69-2025/regular/member-video/index.html) | Sliq or Harmony | The site offers downloads |
| North Dakota Public Service Commission | [recordings](https://apps.psc.nd.gov/events/schedules) | audio only | The site offers downloads |

The file lists 75 committees: 61 have a recordings page or an example recording mapped, and 61 of those have a known way to download them.

The state's own file is [state-38-north-dakota.yaml](state-38-north-dakota.yaml).

## Local governments

North Dakota has 1,711 local governments: 1,303 townships, 355 cities, 53 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,683 | 27 | 1 | 0 |
| Meeting agendas | 1,620 | 76 | 2 | 13 |
| Meeting video | 1,678 | 10 | 22 | 1 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 21 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 6 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 6 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 6 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 2 | a script can download it, within limits |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 1 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 1 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Cass County | county | 201,794 | code | [county-38017-cass-county.yaml](county-38017-cass-county.yaml) |
| Fargo | city | 136,275 | zoning answer | [place-3825700-fargo.yaml](place-3825700-fargo.yaml) |
| Bismarck | city | 77,963 | zoning answer, code, boards, meeting video | [place-3807200-bismarck.yaml](place-3807200-bismarck.yaml) |
| Grand Forks County | county | 74,501 | zoning answer, boards, agenda page, meeting video | [county-38035-grand-forks-county.yaml](county-38035-grand-forks-county.yaml) |
| Grand Forks | city | 60,365 | zoning answer, code, boards, meeting video | [place-3832060-grand-forks.yaml](place-3832060-grand-forks.yaml) |
| Minot | city | 47,308 | zoning answer, boards, meeting video | [place-3853380-minot.yaml](place-3853380-minot.yaml) |
| West Fargo | city | 41,175 | zoning answer, code, boards, meeting video | [place-3884780-west-fargo.yaml](place-3884780-west-fargo.yaml) |
| Morton County | county | 34,601 | boards | [county-38059-morton-county.yaml](county-38059-morton-county.yaml) |
| Stark County | county | 34,013 | boards | [county-38089-stark-county.yaml](county-38089-stark-county.yaml) |
| Williston | city | 29,522 | zoning answer, boards, meeting video | [place-3886220-williston.yaml](place-3886220-williston.yaml) |
| Dickinson | city | 25,870 | zoning answer, code, meeting video | [place-3819620-dickinson.yaml](place-3819620-dickinson.yaml) |
| Mandan | city | 25,061 | zoning answer, code, boards | [place-3849900-mandan.yaml](place-3849900-mandan.yaml) |
| Stutsman County | county | 21,414 | code, boards | [county-38093-stutsman-county.yaml](county-38093-stutsman-county.yaml) |
| Richland County | county | 16,731 | zoning answer, code, boards, agenda page, meeting video | [county-38077-richland-county.yaml](county-38077-richland-county.yaml) |
| Jamestown | city | 15,688 | zoning answer, code, meeting video | [place-3840580-jamestown.yaml](place-3840580-jamestown.yaml) |
| McKenzie County | county | 15,192 | zoning answer, code | [county-38053-mckenzie-county.yaml](county-38053-mckenzie-county.yaml) |
| Rolette County | county | 11,688 | code, boards | [county-38079-rolette-county.yaml](county-38079-rolette-county.yaml) |
| Ramsey County | county | 11,530 | code | [county-38071-ramsey-county.yaml](county-38071-ramsey-county.yaml) |
| Barnes County | county | 10,573 | zoning answer, code, boards, agenda page, meeting video | [county-38003-barnes-county.yaml](county-38003-barnes-county.yaml) |
| Walsh County | county | 10,179 | code, boards | [county-38099-walsh-county.yaml](county-38099-walsh-county.yaml) |
| McLean County | county | 9,740 | zoning answer, code, meeting video | [county-38055-mclean-county.yaml](county-38055-mclean-county.yaml) |
| Mountrail County | county | 9,395 | zoning answer, code, meeting video | [county-38061-mountrail-county.yaml](county-38061-mountrail-county.yaml) |
| Mercer County | county | 8,441 | zoning answer, code | [county-38057-mercer-county.yaml](county-38057-mercer-county.yaml) |
| Wahpeton | city | 8,141 | zoning answer | [place-3882660-wahpeton.yaml](place-3882660-wahpeton.yaml) |
| Traill County | county | 7,920 | code, meeting video | [county-38097-traill-county.yaml](county-38097-traill-county.yaml) |

### Mapped, but no way to download yet

91 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Cass County | 201,794 | meeting agendas | HighBond | [county-38017-cass-county.yaml](county-38017-cass-county.yaml) |
| Fargo | 136,275 | code of ordinances | municode | [place-3825700-fargo.yaml](place-3825700-fargo.yaml) |
| Burleigh County | 103,251 | code of ordinances, meeting agendas, meeting video | own site, own site, county website (dakotamediaaccess.org) | [county-38015-burleigh-county.yaml](county-38015-burleigh-county.yaml) |
| Grand Forks County | 74,501 | code of ordinances | own site | [county-38035-grand-forks-county.yaml](county-38035-grand-forks-county.yaml) |
| Ward County | 68,233 | code of ordinances | own site | [county-38101-ward-county.yaml](county-38101-ward-county.yaml) |
| Grand Forks | 60,365 | meeting agendas | own site | [place-3832060-grand-forks.yaml](place-3832060-grand-forks.yaml) |
| Minot | 47,308 | code of ordinances, meeting agendas | municode, own site | [place-3853380-minot.yaml](place-3853380-minot.yaml) |
| Williams County | 41,767 | code of ordinances, meeting agendas | own site, CivicWeb | [county-38105-williams-county.yaml](county-38105-williams-county.yaml) |
| Morton County | 34,601 | code of ordinances, meeting agendas, meeting video | own site, own site, county website (dakotamediaaccess.org) | [county-38059-morton-county.yaml](county-38059-morton-county.yaml) |
| Stark County | 34,013 | code of ordinances, meeting agendas | own site, own site | [county-38089-stark-county.yaml](county-38089-stark-county.yaml) |
| Williston | 29,522 | meeting agendas | own site | [place-3886220-williston.yaml](place-3886220-williston.yaml) |
| Mandan | 25,061 | meeting agendas | own site | [place-3849900-mandan.yaml](place-3849900-mandan.yaml) |
| Stutsman County | 21,414 | meeting agendas, meeting video | own site, Facebook | [county-38093-stutsman-county.yaml](county-38093-stutsman-county.yaml) |
| Rolette County | 11,688 | meeting agendas, meeting video | own site, Facebook | [county-38079-rolette-county.yaml](county-38079-rolette-county.yaml) |
| Walsh County | 10,179 | meeting agendas | own site | [county-38099-walsh-county.yaml](county-38099-walsh-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
