# Maryland: what is mapped, and what is missing

This folder holds Tocqueville's record of Maryland: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Maryland listed in tocqueville/places/data/MD/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Annotated Code of Maryland (statute text) | [official site](https://mgaleg.maryland.gov/2026RS/Statute_Web/gsg/gsg.pdf) | PDF, HTML | Already saved by the project's own builder | Yes, 37,211 sections (Statute text through the 2026 regular session, as saved 14 Oct 2026) |
| Code of Maryland Regulations | [official site](http://www.dsd.state.md.us/COMAR/ComarHome.aspx) | HTML | Already saved by the project's own builder | Yes, 33,103 sections (Library of Maryland Regulations pages as saved 14 Oct 2026) |
| Constitution of Maryland | [official site](https://msa.maryland.gov/msa/mdmanual/43const/html/00dec.html) | not known | Already saved by the project's own builder | Yes, 261 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Maryland Register (Division of State Documents) | [official site](https://dsd.maryland.gov/Pages/MDRegister.aspx) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Delegates | [recordings](https://mgaleg.maryland.gov/mgawebsite/Committees/Details?cmte=jud) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://mgaleg.maryland.gov/mgawebsite/Committees/Index) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://mgaleg.maryland.gov/mgawebsite/Committees/Details?cmte=jpr) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Maryland Public Service Commission (PSC) | [recordings](https://psc.maryland.gov/news-events/watch-psc-proceedings/) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 45 committees: 36 have a recordings page or an example recording mapped, and 11 of those have a known way to download them.

The state's own file is [state-24-maryland.yaml](state-24-maryland.yaml).

## Local governments

Maryland has 180 local governments: 123 towns, 29 cities, 23 counties, 5 villages.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 108 | 11 | 60 | 1 |
| Meeting agendas | 81 | 34 | 11 | 54 |
| Meeting video | 116 | 4 | 48 | 12 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 60 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 44 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 31 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 9 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 7 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 4 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 3 | a script can download it |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 3 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 2 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 1 | the vendor refuses scripts |
| [enCodePlus](../../VENDORS.md#encodeplus) | 1 | the vendor asks scripts to stay away |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Montgomery County | county | 1,074,582 | zoning answer, code | [county-24031-montgomery-county.yaml](county-24031-montgomery-county.yaml) |
| Baltimore County | county | 847,650 | meeting video | [county-24005-baltimore-county.yaml](county-24005-baltimore-county.yaml) |
| Anne Arundel County | county | 603,380 | zoning answer | [county-24003-anne-arundel-county.yaml](county-24003-anne-arundel-county.yaml) |
| Baltimore | city | 569,997 | zoning answer, boards | [place-2404000-baltimore.yaml](place-2404000-baltimore.yaml) |
| Howard County | county | 339,183 | zoning answer, meeting video | [county-24027-howard-county.yaml](county-24027-howard-county.yaml) |
| Frederick County | county | 302,883 | zoning answer, code | [county-24021-frederick-county.yaml](county-24021-frederick-county.yaml) |
| Harford County | county | 266,446 | zoning answer | [county-24025-harford-county.yaml](county-24025-harford-county.yaml) |
| Carroll County | county | 176,677 | zoning answer, code | [county-24013-carroll-county.yaml](county-24013-carroll-county.yaml) |
| Charles County | county | 176,593 | zoning answer | [county-24017-charles-county.yaml](county-24017-charles-county.yaml) |
| Washington County | county | 157,731 | zoning answer, code | [county-24043-washington-county.yaml](county-24043-washington-county.yaml) |
| Cecil County | county | 107,131 | zoning answer | [county-24015-cecil-county.yaml](county-24015-cecil-county.yaml) |
| Wicomico County | county | 106,899 | zoning answer | [county-24045-wicomico-county.yaml](county-24045-wicomico-county.yaml) |
| Calvert County | county | 94,484 | zoning answer | [county-24009-calvert-county.yaml](county-24009-calvert-county.yaml) |
| Frederick | city | 92,059 | zoning answer, code, boards, meeting video | [place-2430325-frederick.yaml](place-2430325-frederick.yaml) |
| Gaithersburg | city | 71,113 | zoning answer, code, boards, meeting video | [place-2431175-gaithersburg.yaml](place-2431175-gaithersburg.yaml) |
| Rockville | city | 67,563 | zoning answer, code, meeting video | [place-2467675-rockville.yaml](place-2467675-rockville.yaml) |
| Allegany County | county | 66,848 | zoning answer | [county-24001-allegany-county.yaml](county-24001-allegany-county.yaml) |
| Bowie | city | 58,383 | zoning answer, boards | [place-2408775-bowie.yaml](place-2408775-bowie.yaml) |
| Worcester County | county | 54,459 | zoning answer | [county-24047-worcester-county.yaml](county-24047-worcester-county.yaml) |
| Queen Anne's County | county | 54,448 | zoning answer, code | [county-24035-queen-anne-s-county.yaml](county-24035-queen-anne-s-county.yaml) |
| Hagerstown | city | 44,228 | zoning answer, boards, meeting video | [place-2436075-hagerstown.yaml](place-2436075-hagerstown.yaml) |
| Annapolis | city | 40,634 | zoning answer, code | [place-2401600-annapolis.yaml](place-2401600-annapolis.yaml) |
| Talbot County | county | 38,238 | zoning answer | [county-24041-talbot-county.yaml](county-24041-talbot-county.yaml) |
| College Park | city | 35,418 | zoning answer | [place-2418750-college-park.yaml](place-2418750-college-park.yaml) |
| Caroline County | county | 34,116 | zoning answer | [county-24011-caroline-county.yaml](county-24011-caroline-county.yaml) |

### Mapped, but no way to download yet

43 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Prince George's County | 970,374 | code of ordinances | encodeplus | [county-24033-prince-george-s-county.yaml](county-24033-prince-george-s-county.yaml) |
| Baltimore County | 847,650 | code of ordinances, meeting agendas | municode, own site | [county-24005-baltimore-county.yaml](county-24005-baltimore-county.yaml) |
| Anne Arundel County | 603,380 | code of ordinances | american legal | [county-24003-anne-arundel-county.yaml](county-24003-anne-arundel-county.yaml) |
| Baltimore | 569,997 | meeting video | county website (www.charmtvbaltimore.com) | [place-2404000-baltimore.yaml](place-2404000-baltimore.yaml) |
| Howard County | 339,183 | code of ordinances, meeting agendas | municode, own site | [county-24027-howard-county.yaml](county-24027-howard-county.yaml) |
| Frederick County | 302,883 | meeting agendas | own site | [county-24021-frederick-county.yaml](county-24021-frederick-county.yaml) |
| Charles County | 176,593 | meeting agendas | own site | [county-24017-charles-county.yaml](county-24017-charles-county.yaml) |
| Washington County | 157,731 | meeting agendas | own site | [county-24043-washington-county.yaml](county-24043-washington-county.yaml) |
| St. Mary's County | 116,692 | code of ordinances | municode | [county-24037-st-mary-s-county.yaml](county-24037-st-mary-s-county.yaml) |
| Gaithersburg | 71,113 | meeting agendas | own site | [place-2431175-gaithersburg.yaml](place-2431175-gaithersburg.yaml) |
| Bowie | 58,383 | meeting agendas | own site | [place-2408775-bowie.yaml](place-2408775-bowie.yaml) |
| Worcester County | 54,459 | meeting agendas | own site | [county-24047-worcester-county.yaml](county-24047-worcester-county.yaml) |
| Talbot County | 38,238 | meeting agendas, meeting video | own site, county website (www.talbotcountymd.gov) | [county-24041-talbot-county.yaml](county-24041-talbot-county.yaml) |
| Salisbury | 33,845 | code of ordinances | municode | [place-2469925-salisbury.yaml](place-2469925-salisbury.yaml) |
| Dorchester County | 33,628 | meeting agendas, meeting video | own site, county website (townhallstreams.com) | [county-24019-dorchester-county.yaml](county-24019-dorchester-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
