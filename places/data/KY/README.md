# Kentucky: what is mapped, and what is missing

This folder holds Tocqueville's record of Kentucky: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Kentucky listed in tocqueville/places/data/KY/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Kentucky Revised Statutes | [official site](https://apps.legislature.ky.gov/law/statutes/) | HTML | Already saved by the project's own builder | Yes, 38,848 sections (KRS database as last updated 14 Oct 2026) |
| Kentucky Administrative Regulations | [official site](https://apps.legislature.ky.gov/law/kar/) | not known | Already saved by the project's own builder | Yes, 25,603 sections (Legislative Research Commission's KAR pages as saved 23 and 24 Oct 2026, and as saved 14 Oct 2026 for the regulations the later pass did not reach) |
| Constitution of Kentucky | [official site](https://apps.legislature.ky.gov/Law/Constitution/Constitution/ViewConstitution?rsn=10) | not known | Already saved by the project's own builder | Yes, 276 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Kentucky Administrative Regulations lists (Legislative Research Commission) | [official site](https://apps.legislature.ky.gov/law/kar/proposed-regulations/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.youtube.com/@KYLRCCommitteeMeetings/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.youtube.com/@KYLRCCommitteeMeetings/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/@KYLRCCommitteeMeetings/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Kentucky Public Service Commission (PSC) | [recordings](https://psc.ky.gov/Video) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 73 committees: 66 have a recordings page or an example recording mapped, and 66 of those have a known way to download them.

The state's own file is [state-21-kentucky.yaml](state-21-kentucky.yaml).

## Local governments

Kentucky has 531 local governments: 411 cities, 118 counties, 2 consolidated governments.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 468 | 62 | 1 | 0 |
| Meeting agendas | 428 | 73 | 5 | 25 |
| Meeting video | 457 | 20 | 51 | 3 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 52 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 43 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 18 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 15 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 4 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 4 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [Google Drive files](../../VENDORS.md#google-drive) | 1 | not worked out yet |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 1 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Louisville/Jefferson County | consolidated government | 641,962 | zoning answer, boards | [place-2148006-louisville-jefferson-county.yaml](place-2148006-louisville-jefferson-county.yaml) |
| Warren County | county | 149,375 | agenda page | [county-21227-warren-county.yaml](county-21227-warren-county.yaml) |
| Boone County | county | 145,316 | zoning answer | [county-21015-boone-county.yaml](county-21015-boone-county.yaml) |
| Hardin County | county | 113,482 | code | [county-21093-hardin-county.yaml](county-21093-hardin-county.yaml) |
| Daviess County | county | 104,898 | zoning answer | [county-21059-daviess-county.yaml](county-21059-daviess-county.yaml) |
| Madison County | county | 101,696 | zoning answer | [county-21151-madison-county.yaml](county-21151-madison-county.yaml) |
| Bullitt County | county | 86,454 | code, boards, agenda page | [county-21029-bullitt-county.yaml](county-21029-bullitt-county.yaml) |
| Bowling Green | city | 78,505 | zoning answer, code, boards, agenda page, meeting video | [place-2108902-bowling-green.yaml](place-2108902-bowling-green.yaml) |
| Oldham County | county | 70,986 | code, boards | [county-21185-oldham-county.yaml](county-21185-oldham-county.yaml) |
| Christian County | county | 70,115 | zoning answer, code | [county-21047-christian-county.yaml](county-21047-christian-county.yaml) |
| McCracken County | county | 67,553 | zoning answer, code | [county-21145-mccracken-county.yaml](county-21145-mccracken-county.yaml) |
| Pulaski County | county | 67,384 | code | [county-21199-pulaski-county.yaml](county-21199-pulaski-county.yaml) |
| Laurel County | county | 63,746 | code, agenda page, meeting video | [county-21125-laurel-county.yaml](county-21125-laurel-county.yaml) |
| Scott County | county | 62,262 | zoning answer, code | [county-21209-scott-county.yaml](county-21209-scott-county.yaml) |
| Owensboro | city | 60,892 | zoning answer, boards | [place-2158620-owensboro.yaml](place-2158620-owensboro.yaml) |
| Jessamine County | county | 57,147 | zoning answer, code, boards, agenda page, meeting video | [county-21113-jessamine-county.yaml](county-21113-jessamine-county.yaml) |
| Pike County | county | 54,721 | code, agenda page | [county-21195-pike-county.yaml](county-21195-pike-county.yaml) |
| Shelby County | county | 51,243 | code, boards, meeting video | [county-21211-shelby-county.yaml](county-21211-shelby-county.yaml) |
| Nelson County | county | 49,036 | boards, meeting video | [county-21179-nelson-county.yaml](county-21179-nelson-county.yaml) |
| Boyd County | county | 47,751 | code, meeting video | [county-21019-boyd-county.yaml](county-21019-boyd-county.yaml) |
| Barren County | county | 45,641 | agenda page | [county-21009-barren-county.yaml](county-21009-barren-county.yaml) |
| Hopkins County | county | 45,127 | meeting video | [county-21107-hopkins-county.yaml](county-21107-hopkins-county.yaml) |
| Covington | city | 41,847 | zoning answer, code, boards, meeting video | [place-2117848-covington.yaml](place-2117848-covington.yaml) |
| Georgetown | city | 40,883 | zoning answer, code | [place-2130700-georgetown.yaml](place-2130700-georgetown.yaml) |
| Richmond | city | 40,663 | zoning answer, code, boards | [place-2165226-richmond.yaml](place-2165226-richmond.yaml) |

### Mapped, but no way to download yet

120 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Louisville/Jefferson County | 641,962 | code of ordinances | own site | [place-2148006-louisville-jefferson-county.yaml](place-2148006-louisville-jefferson-county.yaml) |
| Lexington-Fayette | 329,751 | code of ordinances | american legal | [place-2146027-lexington-fayette.yaml](place-2146027-lexington-fayette.yaml) |
| Kenton County | 175,779 | code of ordinances | other | [county-21117-kenton-county.yaml](county-21117-kenton-county.yaml) |
| Warren County | 149,375 | code of ordinances | other | [county-21227-warren-county.yaml](county-21227-warren-county.yaml) |
| Boone County | 145,316 | code of ordinances, meeting video | american legal, county website (www.boonecountyky.gov) | [county-21015-boone-county.yaml](county-21015-boone-county.yaml) |
| Daviess County | 104,898 | code of ordinances, meeting agendas | other, own site | [county-21059-daviess-county.yaml](county-21059-daviess-county.yaml) |
| Madison County | 101,696 | code of ordinances, meeting agendas | own site, own site | [county-21151-madison-county.yaml](county-21151-madison-county.yaml) |
| Campbell County | 95,441 | code of ordinances, meeting agendas, meeting video | own site, own site, county website (campbellmedia.org) | [county-21037-campbell-county.yaml](county-21037-campbell-county.yaml) |
| Oldham County | 70,986 | meeting agendas | own site | [county-21185-oldham-county.yaml](county-21185-oldham-county.yaml) |
| Christian County | 70,115 | meeting agendas, meeting video | own site, Facebook | [county-21047-christian-county.yaml](county-21047-christian-county.yaml) |
| McCracken County | 67,553 | meeting agendas | own site | [county-21145-mccracken-county.yaml](county-21145-mccracken-county.yaml) |
| Pulaski County | 67,384 | meeting agendas | own site | [county-21199-pulaski-county.yaml](county-21199-pulaski-county.yaml) |
| Scott County | 62,262 | meeting agendas | own site | [county-21209-scott-county.yaml](county-21209-scott-county.yaml) |
| Owensboro | 60,892 | code of ordinances, meeting agendas | municode, own site | [place-2158620-owensboro.yaml](place-2158620-owensboro.yaml) |
| Franklin County | 52,649 | code of ordinances, meeting agendas | american legal, own site | [county-21073-franklin-county.yaml](county-21073-franklin-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
