# Colorado: what is mapped, and what is missing

This folder holds Tocqueville's record of Colorado: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Colorado listed in tocqueville/places/data/CO/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Colorado Revised Statutes | [official site](https://leg.colorado.gov/laws/colorado-revised-statutes) | n/a (official code pages could not be opened) | Already saved by the project's own builder | Yes, 35,089 sections (Colorado Revised Statutes 2026, files dated 2026-10-02) |
| Code of Colorado Regulations | [official site](https://www.sos.state.co.us/CCR/Welcome.do) | PDF (official version) + DOCX alternative | Already saved by the project's own builder | Yes, 1,156 sections (Current version of each rule as the Secretary of State listed it on 19 Oct 2026) |
| Colorado Constitution | [official site](https://olls.info/crs/crs2026-htm.zip) | not known | Already saved by the project's own builder | Yes, 392 sections (Colorado Revised Statutes 2026, files dated 2026-10-02) |
| Colorado Register (Secretary of State) | [official site](https://www.sos.state.co.us/CCR/RegisterHome.do) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://leg.colorado.gov/watch-listen) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Joint and interim committees | [recordings](https://leg.colorado.gov/watch-listen) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Senate | [recordings](https://leg.colorado.gov/watch-listen) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Colorado Public Utilities Commission (Department of Regulatory Agencies) | [recordings](https://www.youtube.com/@COPublicUtilitiesCommission/) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 48 committees: 42 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-08-colorado.yaml](state-08-colorado.yaml).

## Local governments

Colorado has 332 local governments: 195 towns, 73 cities, 62 counties, 2 consolidated governments.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 250 | 74 | 8 | 0 |
| Meeting agendas | 126 | 86 | 12 | 108 |
| Meeting video | 236 | 17 | 55 | 24 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 68 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 55 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 37 | a script can download it |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 32 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 8 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 7 | a script can download it |
| [Google Drive files](../../VENDORS.md#google-drive) | 3 | not worked out yet |
| [Zoom cloud recordings](../../VENDORS.md#zoom) | 3 | the vendor asks scripts to stay away |
| [eSCRIBE](../../VENDORS.md#escribe) | 3 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 2 | not worked out yet |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 2 | the vendor refuses scripts |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 1 | the vendor refuses scripts |
| [enCodePlus](../../VENDORS.md#encodeplus) | 1 | the vendor asks scripts to stay away |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Arapahoe County | county | 673,820 | code | [county-08005-arapahoe-county.yaml](county-08005-arapahoe-county.yaml) |
| Colorado Springs | city | 494,743 | zoning answer, code, meeting video | [place-0816000-colorado-springs.yaml](place-0816000-colorado-springs.yaml) |
| Aurora | city | 410,053 | zoning answer, code, boards, agenda page | [place-0804000-aurora.yaml](place-0804000-aurora.yaml) |
| Weld County | county | 378,426 | zoning answer | [county-08123-weld-county.yaml](county-08123-weld-county.yaml) |
| Larimer County | county | 377,292 | zoning answer, code | [county-08069-larimer-county.yaml](county-08069-larimer-county.yaml) |
| Fort Collins | city | 171,500 | zoning answer, code | [place-0827425-fort-collins.yaml](place-0827425-fort-collins.yaml) |
| Pueblo County | county | 169,277 | code | [county-08101-pueblo-county.yaml](county-08101-pueblo-county.yaml) |
| Mesa County | county | 162,845 | zoning answer, code | [county-08077-mesa-county.yaml](county-08077-mesa-county.yaml) |
| Lakewood | city | 156,927 | zoning answer, code | [place-0843000-lakewood.yaml](place-0843000-lakewood.yaml) |
| Thornton | city | 147,766 | zoning answer, code, boards, agenda page | [place-0877290-thornton.yaml](place-0877290-thornton.yaml) |
| Arvada | city | 122,901 | zoning answer, code, meeting video | [place-0803455-arvada.yaml](place-0803455-arvada.yaml) |
| Westminster | city | 116,182 | zoning answer, boards, agenda page, meeting video | [place-0883835-westminster.yaml](place-0883835-westminster.yaml) |
| Greeley | city | 115,073 | zoning answer | [place-0832155-greeley.yaml](place-0832155-greeley.yaml) |
| Pueblo | city | 110,404 | zoning answer, code, boards, meeting video | [place-0862000-pueblo.yaml](place-0862000-pueblo.yaml) |
| Centennial | city | 108,658 | zoning answer, code, boards, agenda page, meeting video | [place-0812815-centennial.yaml](place-0812815-centennial.yaml) |
| Boulder | city | 105,689 | zoning answer, code, boards | [place-0807850-boulder.yaml](place-0807850-boulder.yaml) |
| Longmont | city | 100,109 | zoning answer, code, boards, agenda page | [place-0845970-longmont.yaml](place-0845970-longmont.yaml) |
| Castle Rock | town | 83,815 | zoning answer, code, meeting video | [place-0812415-castle-rock.yaml](place-0812415-castle-rock.yaml) |
| Loveland | city | 81,387 | zoning answer, code, boards, meeting video | [place-0846465-loveland.yaml](place-0846465-loveland.yaml) |
| Commerce City | city | 72,345 | zoning answer, code | [place-0816495-commerce-city.yaml](place-0816495-commerce-city.yaml) |
| Grand Junction | city | 71,827 | zoning answer, meeting video | [place-0831660-grand-junction.yaml](place-0831660-grand-junction.yaml) |
| Parker | town | 65,985 | zoning answer, boards | [place-0857630-parker.yaml](place-0857630-parker.yaml) |
| Garfield County | county | 63,474 | code, meeting video | [county-08045-garfield-county.yaml](county-08045-garfield-county.yaml) |
| Eagle County | county | 54,291 | code | [county-08037-eagle-county.yaml](county-08037-eagle-county.yaml) |
| Fremont County | county | 50,039 | zoning answer, code | [county-08043-fremont-county.yaml](county-08043-fremont-county.yaml) |

### Mapped, but no way to download yet

137 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| El Paso County | 757,040 | code of ordinances, meeting agendas | municode, own site | [county-08041-el-paso-county.yaml](county-08041-el-paso-county.yaml) |
| Denver | 740,613 | code of ordinances | own site | [place-0820000-denver.yaml](place-0820000-denver.yaml) |
| Jefferson County | 580,451 | code of ordinances, meeting video | own site, county website (www.jeffco.us) | [county-08059-jefferson-county.yaml](county-08059-jefferson-county.yaml) |
| Adams County | 554,668 | meeting agendas | own site | [county-08001-adams-county.yaml](county-08001-adams-county.yaml) |
| Weld County | 378,426 | code of ordinances, meeting agendas | municode, own site | [county-08123-weld-county.yaml](county-08123-weld-county.yaml) |
| Boulder County | 328,560 | code of ordinances | own site | [county-08013-boulder-county.yaml](county-08013-boulder-county.yaml) |
| Mesa County | 162,845 | meeting agendas | own site | [county-08077-mesa-county.yaml](county-08077-mesa-county.yaml) |
| Westminster | 116,182 | code of ordinances | municode | [place-0883835-westminster.yaml](place-0883835-westminster.yaml) |
| Greeley | 115,073 | code of ordinances | municode | [place-0832155-greeley.yaml](place-0832155-greeley.yaml) |
| Pueblo | 110,404 | meeting agendas | own site | [place-0862000-pueblo.yaml](place-0862000-pueblo.yaml) |
| Loveland | 81,387 | meeting agendas | own site | [place-0846465-loveland.yaml](place-0846465-loveland.yaml) |
| Broomfield | 79,174 | code of ordinances, meeting video | municode, Google Drive | [place-0809280-broomfield.yaml](place-0809280-broomfield.yaml) |
| Parker | 65,985 | code of ordinances | municode | [place-0857630-parker.yaml](place-0857630-parker.yaml) |
| Garfield County | 63,474 | meeting agendas | own site | [county-08045-garfield-county.yaml](county-08045-garfield-county.yaml) |
| La Plata County | 56,898 | code of ordinances, meeting agendas | encodeplus, Granicus | [county-08067-la-plata-county.yaml](county-08067-la-plata-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
