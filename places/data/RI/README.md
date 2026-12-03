# Rhode Island: what is mapped, and what is missing

This folder holds Tocqueville's record of Rhode Island: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Rhode Island listed in tocqueville/places/data/RI/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| General Laws of Rhode Island | [official site](https://webserver.rilegislature.gov/Statutes/) | HTML | Already saved by the project's own builder | Yes, 33,967 sections (Legislature's statute pages as saved 14 Oct 2026) |
| Rhode Island Code of Regulations | [official site](https://rules.sos.ri.gov/) | HTML (part pages); PDF (official final regulation linked per page) | Already saved by the project's own builder | Yes, 11,755 sections (Secretary of State's Code of Regulations part pages as saved 17 Oct 2026) |
| Constitution of Rhode Island | [official site](https://www.rilegislature.gov/RIConstitution/Pages/default.aspx) | not known | Already saved by the project's own builder | Yes, 119 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Rhode Island Code of Regulations proposed rules index (Secretary of State) | [official site](https://rules.sos.ri.gov/regulations/Index/Proposed) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://capitoltvri.cablecast.tv/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Joint and interim committees | [recordings](https://capitoltvri.cablecast.tv/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Senate | [recordings](https://capitoltvri.cablecast.tv/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Rhode Island Public Utilities Commission (PUC), with the Division of Public Utilities and Carriers | [recordings](https://video.ibm.com/channel/WqQyXw296dg) | other | No way written yet |

The file lists 29 committees: 27 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-44-rhode-island.yaml](state-44-rhode-island.yaml).

## Local governments

Rhode Island has 39 local governments: 31 towns, 8 cities.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 16 | 5 | 18 | 0 |
| Meeting agendas | 7 | 2 | 0 | 30 |
| Meeting video | 28 | 0 | 8 | 3 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 18 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 11 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 6 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 5 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 2 | a script can download it |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Providence | city | 195,310 | zoning answer, code, meeting video | [place-4459000-providence.yaml](place-4459000-providence.yaml) |
| Cranston | city | 84,647 | zoning answer, meeting video | [place-4419180-cranston.yaml](place-4419180-cranston.yaml) |
| Warwick | city | 84,187 | zoning answer, code, meeting video | [place-4474300-warwick.yaml](place-4474300-warwick.yaml) |
| Pawtucket | city | 77,065 | zoning answer, meeting video | [place-4454640-pawtucket.yaml](place-4454640-pawtucket.yaml) |
| East Providence | city | 48,249 | zoning answer, code, meeting video | [place-4422960-east-providence.yaml](place-4422960-east-providence.yaml) |
| Woonsocket | city | 44,580 | zoning answer, code, boards | [place-4480780-woonsocket.yaml](place-4480780-woonsocket.yaml) |
| Town of Cumberland | town | 37,615 | zoning answer, meeting video | [cousub-4400720080-town-of-cumberland.yaml](cousub-4400720080-town-of-cumberland.yaml) |
| Town of Coventry | town | 36,281 | zoning answer, meeting video | [cousub-4400318640-town-of-coventry.yaml](cousub-4400318640-town-of-coventry.yaml) |
| Town of North Providence | town | 34,833 | zoning answer, code, boards, agenda page | [cousub-4400751760-town-of-north-providence.yaml](cousub-4400751760-town-of-north-providence.yaml) |
| Town of South Kingstown | town | 32,009 | zoning answer | [cousub-4400967460-town-of-south-kingstown.yaml](cousub-4400967460-town-of-south-kingstown.yaml) |
| Town of West Warwick | town | 31,487 | zoning answer | [cousub-4400378440-town-of-west-warwick.yaml](cousub-4400378440-town-of-west-warwick.yaml) |
| Town of Johnston | town | 30,494 | zoning answer, meeting video | [cousub-4400737720-town-of-johnston.yaml](cousub-4400737720-town-of-johnston.yaml) |
| Town of North Kingstown | town | 27,885 | zoning answer, boards, agenda page | [cousub-4400951580-town-of-north-kingstown.yaml](cousub-4400951580-town-of-north-kingstown.yaml) |
| Newport | city | 24,251 | zoning answer, meeting video | [place-4449960-newport.yaml](place-4449960-newport.yaml) |
| Town of Lincoln | town | 23,713 | zoning answer, meeting video | [cousub-4400741500-town-of-lincoln.yaml](cousub-4400741500-town-of-lincoln.yaml) |
| Town of Westerly | town | 23,139 | zoning answer, meeting video | [cousub-4400977000-town-of-westerly.yaml](cousub-4400977000-town-of-westerly.yaml) |
| Central Falls | city | 23,124 | zoning answer, code | [place-4414140-central-falls.yaml](place-4414140-central-falls.yaml) |
| Town of Smithfield | town | 22,625 | zoning answer, meeting video | [cousub-4400766200-town-of-smithfield.yaml](cousub-4400766200-town-of-smithfield.yaml) |
| Town of Bristol | town | 21,970 | zoning answer, code, boards, meeting video | [cousub-4400109280-town-of-bristol.yaml](cousub-4400109280-town-of-bristol.yaml) |
| Town of Portsmouth | town | 17,474 | zoning answer | [cousub-4400557880-town-of-portsmouth.yaml](cousub-4400557880-town-of-portsmouth.yaml) |
| Town of Barrington | town | 16,961 | zoning answer, meeting video | [cousub-4400105140-town-of-barrington.yaml](cousub-4400105140-town-of-barrington.yaml) |
| Town of Burrillville | town | 16,927 | zoning answer, code, boards, agenda page, meeting video | [cousub-4400711800-town-of-burrillville.yaml](cousub-4400711800-town-of-burrillville.yaml) |
| Town of Middletown | town | 16,502 | zoning answer, code, meeting video | [cousub-4400545460-town-of-middletown.yaml](cousub-4400545460-town-of-middletown.yaml) |
| Town of Tiverton | town | 15,809 | zoning answer, code, meeting video | [cousub-4400570880-town-of-tiverton.yaml](cousub-4400570880-town-of-tiverton.yaml) |
| Town of East Greenwich | town | 14,790 | zoning answer, boards, meeting video | [cousub-4400322240-town-of-east-greenwich.yaml](cousub-4400322240-town-of-east-greenwich.yaml) |

### Mapped, but no way to download yet

7 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Town of South Kingstown | 32,009 | code of ordinances | municode | [cousub-4400967460-town-of-south-kingstown.yaml](cousub-4400967460-town-of-south-kingstown.yaml) |
| Town of West Warwick | 31,487 | code of ordinances | municode | [cousub-4400378440-town-of-west-warwick.yaml](cousub-4400378440-town-of-west-warwick.yaml) |
| Town of North Kingstown | 27,885 | code of ordinances | municode | [cousub-4400951580-town-of-north-kingstown.yaml](cousub-4400951580-town-of-north-kingstown.yaml) |
| Newport | 24,251 | code of ordinances | municode | [place-4449960-newport.yaml](place-4449960-newport.yaml) |
| Town of Bristol | 21,970 | meeting agendas | own site | [cousub-4400109280-town-of-bristol.yaml](cousub-4400109280-town-of-bristol.yaml) |
| Town of Warren | 11,070 | code of ordinances | municode | [cousub-4400173760-town-of-warren.yaml](cousub-4400173760-town-of-warren.yaml) |
| Town of Charlestown | 8,002 | meeting agendas | IQM2 | [cousub-4400914500-town-of-charlestown.yaml](cousub-4400914500-town-of-charlestown.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
