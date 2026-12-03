# Utah: what is mapped, and what is missing

This folder holds Tocqueville's record of Utah: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Utah listed in tocqueville/places/data/UT/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Utah Code | [official site](https://le.utah.gov/xcode/code.html) | PDF (HTML exists but is JS-rendered) | Already saved by the project's own builder | Yes, 27,752 sections (Legislature's title files as saved 14 Oct 2026 (amendments through the 2026 General Session)) |
| Utah Administrative Code | [official site](https://adminrules.utah.gov/) | HTML, PDF | Already saved by the project's own builder | Yes, 22,157 sections (Office of Administrative Rules' current rules as saved 17 Oct 2026) |
| Constitution of Utah | [official site](https://le.utah.gov/xcode/UC_1800010118000101.pdf) | not known | Already saved by the project's own builder | Yes, 187 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Utah State Bulletin (Office of Administrative Rules) and the new eRules system | [official site](https://rules.utah.gov/publications/utah-state-bulletin/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://le.utah.gov/committee/committee.jsp?year=2026&com=HSTBUS) | legislature website video player | The site offers downloads |
| Joint and interim committees | [recordings](https://le.utah.gov/committee/committee.jsp?year=2026&com=INTBUS) | legislature website video player | The site offers downloads |
| Senate | [recordings](https://le.utah.gov/committee/committee.jsp?year=2026&com=SSTREV) | legislature website video player | The site offers downloads |
| Public Service Commission of Utah | [recordings](https://psc.utah.gov/) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 72 committees: 60 have a recordings page or an example recording mapped, and 60 of those have a known way to download them.

The state's own file is [state-49-utah.yaml](state-49-utah.yaml).

## Local governments

Utah has 284 local governments: 152 cities, 103 towns, 29 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 206 | 45 | 33 | 0 |
| Meeting agendas | 165 | 34 | 26 | 59 |
| Meeting video | 210 | 2 | 51 | 21 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 61 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 37 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 23 | the vendor refuses scripts |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 22 | a script can download it |
| [Utah Public Notice Website](../../VENDORS.md#utah-public-notice) | 17 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 13 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 11 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 10 | a script can download it |
| [Code Publishing Company](../../VENDORS.md#code-publishing) | 4 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [enCodePlus](../../VENDORS.md#encodeplus) | 1 | the vendor asks scripts to stay away |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 1 | the vendor refuses scripts |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Salt Lake City | city | 218,428 | zoning answer, boards, agenda page | [place-4967000-salt-lake-city.yaml](place-4967000-salt-lake-city.yaml) |
| West Valley City | city | 137,491 | zoning answer, code, boards, agenda page | [place-4983470-west-valley-city.yaml](place-4983470-west-valley-city.yaml) |
| West Jordan | city | 116,812 | zoning answer, code, boards, agenda page | [place-4982950-west-jordan.yaml](place-4982950-west-jordan.yaml) |
| Provo | city | 114,527 | zoning answer, code | [place-4962470-provo.yaml](place-4962470-provo.yaml) |
| St. George | city | 108,713 | zoning answer, boards, agenda page | [place-4965330-st-george.yaml](place-4965330-st-george.yaml) |
| Lehi | city | 95,313 | zoning answer, code, boards, agenda page, meeting video | [place-4944320-lehi.yaml](place-4944320-lehi.yaml) |
| Orem | city | 95,214 | zoning answer | [place-4957300-orem.yaml](place-4957300-orem.yaml) |
| Sandy | city | 92,386 | zoning answer, code, meeting video | [place-4967440-sandy.yaml](place-4967440-sandy.yaml) |
| Ogden | city | 89,510 | zoning answer | [place-4955980-ogden.yaml](place-4955980-ogden.yaml) |
| South Jordan | city | 87,614 | zoning answer, code, boards, agenda page, meeting video | [place-4970850-south-jordan.yaml](place-4970850-south-jordan.yaml) |
| Tooele County | county | 87,461 | zoning answer, code | [county-49045-tooele-county.yaml](county-49045-tooele-county.yaml) |
| Layton | city | 85,308 | zoning answer, code, boards, agenda page, meeting video | [place-4943660-layton.yaml](place-4943660-layton.yaml) |
| Iron County | county | 67,141 | zoning answer | [county-49021-iron-county.yaml](county-49021-iron-county.yaml) |
| Eagle Mountain | city | 66,557 | zoning answer, boards | [place-4920810-eagle-mountain.yaml](place-4920810-eagle-mountain.yaml) |
| Box Elder County | county | 65,320 | zoning answer | [county-49003-box-elder-county.yaml](county-49003-box-elder-county.yaml) |
| Millcreek | city | 63,926 | zoning answer, code, meeting video | [place-4950150-millcreek.yaml](place-4950150-millcreek.yaml) |
| Herriman | city | 63,282 | zoning answer, boards, agenda page | [place-4934970-herriman.yaml](place-4934970-herriman.yaml) |
| Saratoga Springs | city | 61,397 | zoning answer, code | [place-4967825-saratoga-springs.yaml](place-4967825-saratoga-springs.yaml) |
| Taylorsville | city | 57,484 | zoning answer, code, boards, agenda page, meeting video | [place-4975360-taylorsville.yaml](place-4975360-taylorsville.yaml) |
| Logan | city | 55,576 | zoning answer, boards | [place-4945860-logan.yaml](place-4945860-logan.yaml) |
| Murray | city | 53,297 | zoning answer, boards, agenda page, meeting video | [place-4953230-murray.yaml](place-4953230-murray.yaml) |
| Draper | city | 50,652 | zoning answer, boards | [place-4920120-draper.yaml](place-4920120-draper.yaml) |
| Spanish Fork | city | 48,837 | zoning answer, code, meeting video | [place-4971290-spanish-fork.yaml](place-4971290-spanish-fork.yaml) |
| Riverton | city | 47,395 | zoning answer, boards, agenda page, meeting video | [place-4964340-riverton.yaml](place-4964340-riverton.yaml) |
| Bountiful | city | 44,988 | zoning answer, code, boards | [place-4907690-bountiful.yaml](place-4907690-bountiful.yaml) |

### Mapped, but no way to download yet

73 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Salt Lake County | 1,220,916 | code of ordinances, meeting video | municode, Facebook | [county-49035-salt-lake-county.yaml](county-49035-salt-lake-county.yaml) |
| Davis County | 381,227 | code of ordinances | municode | [county-49011-davis-county.yaml](county-49011-davis-county.yaml) |
| Weber County | 278,174 | meeting agendas | own site | [county-49057-weber-county.yaml](county-49057-weber-county.yaml) |
| Salt Lake City | 218,428 | code of ordinances | american legal | [place-4967000-salt-lake-city.yaml](place-4967000-salt-lake-city.yaml) |
| Washington County | 213,670 | code of ordinances, meeting agendas | american legal, own site | [county-49053-washington-county.yaml](county-49053-washington-county.yaml) |
| Cache County | 145,000 | code of ordinances | municode | [county-49005-cache-county.yaml](county-49005-cache-county.yaml) |
| St. George | 108,713 | code of ordinances | code publishing | [place-4965330-st-george.yaml](place-4965330-st-george.yaml) |
| Orem | 95,214 | code of ordinances | encodeplus | [place-4957300-orem.yaml](place-4957300-orem.yaml) |
| Ogden | 89,510 | code of ordinances | american legal | [place-4955980-ogden.yaml](place-4955980-ogden.yaml) |
| Tooele County | 87,461 | meeting agendas | Revize | [county-49045-tooele-county.yaml](county-49045-tooele-county.yaml) |
| Iron County | 67,141 | code of ordinances | municode | [county-49021-iron-county.yaml](county-49021-iron-county.yaml) |
| Eagle Mountain | 66,557 | code of ordinances | code publishing | [place-4920810-eagle-mountain.yaml](place-4920810-eagle-mountain.yaml) |
| Box Elder County | 65,320 | code of ordinances | municode | [county-49003-box-elder-county.yaml](county-49003-box-elder-county.yaml) |
| Logan | 55,576 | code of ordinances, meeting agendas | american legal, own site | [place-4945860-logan.yaml](place-4945860-logan.yaml) |
| Murray | 53,297 | code of ordinances | american legal | [place-4953230-murray.yaml](place-4953230-murray.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
