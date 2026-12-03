# Tennessee: what is mapped, and what is missing

This folder holds Tocqueville's record of Tennessee: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Tennessee listed in tocqueville/places/data/TN/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| statutes | [official site](https://www.lexisnexis.com/hottopics/tncode/) | not known | No way written yet. In the way: lexisnexis.com blocked by policy in this environment; per the TN Administrative Office of the Courts' 'Tennessee Code - Lexis Law Link' page, the free Lexis version requires accepting Lexis terms and conditions before viewing content | Not published as a whole code |
| Rules and Regulations of the State of Tennessee | [official site](https://publications.tnsosfiles.com/rules/) | PDF | Already saved by the project's own builder | Yes, 15,834 sections (Secretary of State's current rule chapter files as read 19 Oct 2026) |
| Constitution of Tennessee | [official site](https://publications.tnsosfiles.com/pub/2023%20TN%20Constitution.pdf) | not known | Already saved by the project's own builder | Yes, 141 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Tennessee Administrative Register (Secretary of State) | [official site](https://sos.tn.gov/publications/services/tennessee-administrative-register) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://wapp.capitol.tn.gov/apps/videowrapper/?CommID=801000) | Granicus | The site offers downloads |
| Joint and interim committees | [recordings](https://wapp.capitol.tn.gov/apps/videowrapper/?CommID=401000) | Granicus | The site offers downloads |
| Senate | [recordings](https://wapp.capitol.tn.gov/apps/videowrapper/?CommID=601000) | Granicus | The site offers downloads |
| Tennessee Public Utility Commission (TPUC) | not mapped | audio only |  |

The file lists 32 committees: 29 have a recordings page or an example recording mapped, and 29 of those have a known way to download them.

The state's own file is [state-47-tennessee.yaml](state-47-tennessee.yaml).

## Local governments

Tennessee has 437 local governments: 182 cities, 160 towns, 92 counties, 3 consolidated governments.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 404 | 32 | 1 | 0 |
| Meeting agendas | 241 | 140 | 7 | 49 |
| Meeting video | 344 | 2 | 68 | 23 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 86 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 18 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 11 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 5 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 3 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 3 | the vendor refuses scripts |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 2 | not worked out yet |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 1 | a script can download it |
| [PrimeGov](../../VENDORS.md#primegov) | 1 | the vendor asks scripts to stay away |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Shelby County | county | 910,226 | zoning answer | [county-47157-shelby-county.yaml](county-47157-shelby-county.yaml) |
| Memphis | city | 609,647 | zoning answer, code, boards, meeting video | [place-4748000-memphis.yaml](place-4748000-memphis.yaml) |
| Hamilton County | county | 390,833 | code | [county-47065-hamilton-county.yaml](county-47065-hamilton-county.yaml) |
| Rutherford County | county | 386,352 | code | [county-47149-rutherford-county.yaml](county-47149-rutherford-county.yaml) |
| Montgomery County | county | 249,935 | code | [county-47125-montgomery-county.yaml](county-47125-montgomery-county.yaml) |
| Knoxville | city | 202,021 | zoning answer, code, boards, meeting video | [place-4740000-knoxville.yaml](place-4740000-knoxville.yaml) |
| Chattanooga | city | 194,144 | zoning answer, code, boards | [place-4714000-chattanooga.yaml](place-4714000-chattanooga.yaml) |
| Clarksville | city | 188,829 | zoning answer | [place-4715160-clarksville.yaml](place-4715160-clarksville.yaml) |
| Murfreesboro | city | 171,178 | zoning answer, code, meeting video | [place-4751560-murfreesboro.yaml](place-4751560-murfreesboro.yaml) |
| Sullivan County | county | 163,759 | boards | [county-47163-sullivan-county.yaml](county-47163-sullivan-county.yaml) |
| Maury County | county | 118,131 | code, meeting video | [county-47119-maury-county.yaml](county-47119-maury-county.yaml) |
| Madison County | county | 100,790 | code, boards, meeting video | [county-47113-madison-county.yaml](county-47113-madison-county.yaml) |
| Franklin | city | 90,226 | zoning answer, code, boards | [place-4727740-franklin.yaml](place-4727740-franklin.yaml) |
| Putnam County | county | 86,612 | code | [county-47141-putnam-county.yaml](county-47141-putnam-county.yaml) |
| Anderson County | county | 82,066 | boards | [county-47001-anderson-county.yaml](county-47001-anderson-county.yaml) |
| Johnson City | city | 74,943 | zoning answer | [place-4738320-johnson-city.yaml](place-4738320-johnson-city.yaml) |
| Greene County | county | 73,831 | zoning answer, code, meeting video | [county-47059-greene-county.yaml](county-47059-greene-county.yaml) |
| Jackson | city | 69,339 | zoning answer, code, boards, meeting video | [place-4737640-jackson.yaml](place-4737640-jackson.yaml) |
| Hamblen County | county | 68,843 | code | [county-47063-hamblen-county.yaml](county-47063-hamblen-county.yaml) |
| Cumberland County | county | 66,300 | code, meeting video | [county-47035-cumberland-county.yaml](county-47035-cumberland-county.yaml) |
| Hendersonville | city | 64,266 | zoning answer | [place-4733280-hendersonville.yaml](place-4733280-hendersonville.yaml) |
| Loudon County | county | 63,764 | code | [county-47105-loudon-county.yaml](county-47105-loudon-county.yaml) |
| Smyrna | town | 63,321 | zoning answer, meeting video | [place-4769420-smyrna.yaml](place-4769420-smyrna.yaml) |
| Coffee County | county | 62,419 | code | [county-47031-coffee-county.yaml](county-47031-coffee-county.yaml) |
| Tipton County | county | 62,287 | code, meeting video | [county-47167-tipton-county.yaml](county-47167-tipton-county.yaml) |

### Mapped, but no way to download yet

154 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Shelby County | 910,226 | code of ordinances | municode | [county-47157-shelby-county.yaml](county-47157-shelby-county.yaml) |
| Nashville-Davidson | 721,074 | code of ordinances | municode | [place-4752006-nashville-davidson.yaml](place-4752006-nashville-davidson.yaml) |
| Memphis | 609,647 | meeting agendas | own site | [place-4748000-memphis.yaml](place-4748000-memphis.yaml) |
| Knox County | 511,453 | code of ordinances, meeting agendas | municode, own site | [county-47093-knox-county.yaml](county-47093-knox-county.yaml) |
| Hamilton County | 390,833 | meeting agendas | own site | [county-47065-hamilton-county.yaml](county-47065-hamilton-county.yaml) |
| Williamson County | 272,061 | code of ordinances | own site | [county-47187-williamson-county.yaml](county-47187-williamson-county.yaml) |
| Montgomery County | 249,935 | meeting agendas | own site | [county-47125-montgomery-county.yaml](county-47125-montgomery-county.yaml) |
| Sumner County | 215,538 | code of ordinances, meeting agendas | own site, own site | [county-47165-sumner-county.yaml](county-47165-sumner-county.yaml) |
| Knoxville | 202,021 | meeting agendas | own site | [place-4740000-knoxville.yaml](place-4740000-knoxville.yaml) |
| Chattanooga | 194,144 | meeting agendas | own site | [place-4714000-chattanooga.yaml](place-4714000-chattanooga.yaml) |
| Clarksville | 188,829 | code of ordinances | municode | [place-4715160-clarksville.yaml](place-4715160-clarksville.yaml) |
| Wilson County | 175,033 | code of ordinances | own site | [county-47189-wilson-county.yaml](county-47189-wilson-county.yaml) |
| Sullivan County | 163,759 | code of ordinances, meeting agendas | own site, own site | [county-47163-sullivan-county.yaml](county-47163-sullivan-county.yaml) |
| Blount County | 143,820 | code of ordinances | own site | [county-47009-blount-county.yaml](county-47009-blount-county.yaml) |
| Washington County | 141,199 | code of ordinances | own site | [county-47179-washington-county.yaml](county-47179-washington-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
