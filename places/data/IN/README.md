# Indiana: what is mapped, and what is missing

This folder holds Tocqueville's record of Indiana: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Indiana listed in tocqueville/places/data/IN/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Indiana Code | [official site](https://iga.in.gov/) | HTML (JS app) | Already saved by the project's own builder | Yes, 84,473 sections (Indiana Code 2026) |
| Indiana Administrative Code | [official site](https://www.in.gov/legislative/iac/) | HTML search (PDF historically) | Already saved by the project's own builder | Yes, 37,514 sections (2027 edition, as posted 24 Oct 2026) |
| Constitution of the State of Indiana | [official site](https://iga.in.gov/laws/ic/downloads) | not known | Already saved by the project's own builder | Yes, 198 sections (Amendments through November 5, 2024) |
| Indiana Register (iar.iga.in.gov) and agency rulemaking pages | [official site](https://www.in.gov/idem/legal/rulemaking/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://iga.in.gov/session/2026/video/house) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://iga.in.gov/session/2025/video/committee_i_pension_management_oversight_interim_study_committee_on/) | legislature website video player | No way written yet |
| Senate | [recordings](https://iga.in.gov/session/2026/video/livestreams/senate) | legislature website video player | No way written yet |
| Indiana Utility Regulatory Commission (IURC) | [recordings](https://www.youtube.com/@iurcstateofindiana6982) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 71 committees: 9 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-18-indiana.yaml](state-18-indiana.yaml).

## Local governments

Indiana has 1,660 local governments: 1,003 townships, 446 towns, 120 cities, 91 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,572 | 80 | 8 | 0 |
| Meeting agendas | 1,470 | 127 | 28 | 35 |
| Meeting video | 1,472 | 5 | 178 | 5 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 169 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 64 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 39 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 16 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 10 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 6 | a script can download it |
| [SuiteOne Media](../../VENDORS.md#suiteone) | 5 | a script can download it |
| [Vimeo](../../VENDORS.md#vimeo) | 3 | a script can download it, within limits |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 2 | a script can download it |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [BoxCast](../../VENDORS.md#boxcast) | 1 | not worked out yet |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Indianapolis | city | 901,116 | code | [place-1836003-indianapolis.yaml](place-1836003-indianapolis.yaml) |
| Allen County | county | 402,329 | code | [county-18003-allen-county.yaml](county-18003-allen-county.yaml) |
| Fort Wayne | city | 275,203 | zoning answer, code, boards, meeting video | [place-1825000-fort-wayne.yaml](place-1825000-fort-wayne.yaml) |
| Elkhart County | county | 208,774 | code | [county-18039-elkhart-county.yaml](county-18039-elkhart-county.yaml) |
| Hendricks County | county | 193,510 | code | [county-18063-hendricks-county.yaml](county-18063-hendricks-county.yaml) |
| Tippecanoe County | county | 190,456 | code | [county-18157-tippecanoe-county.yaml](county-18157-tippecanoe-county.yaml) |
| Vanderburgh County | county | 181,995 | code | [county-18163-vanderburgh-county.yaml](county-18163-vanderburgh-county.yaml) |
| Johnson County | county | 174,262 | code, boards | [county-18081-johnson-county.yaml](county-18081-johnson-county.yaml) |
| Center Township | township | 155,258 | code, boards, agenda page | [cousub-1809711512-center-township.yaml](cousub-1809711512-center-township.yaml) |
| North Township | township | 152,714 | code, boards, agenda page | [cousub-1808954414-north-township.yaml](cousub-1808954414-north-township.yaml) |
| Wayne Township | township | 150,959 | code, boards, meeting video | [cousub-1809781800-wayne-township.yaml](cousub-1809781800-wayne-township.yaml) |
| Monroe County | county | 143,345 | code | [county-18105-monroe-county.yaml](county-18105-monroe-county.yaml) |
| Washington Township | township | 140,572 | code, boards, agenda page, meeting video | [cousub-1809780792-washington-township.yaml](cousub-1809780792-washington-township.yaml) |
| Madison County | county | 135,088 | code | [county-18095-madison-county.yaml](county-18095-madison-county.yaml) |
| Clark County | county | 130,451 | code | [county-18019-clark-county.yaml](county-18019-clark-county.yaml) |
| Lawrence Township | township | 124,509 | code, boards, agenda page, meeting video | [cousub-1809742444-lawrence-township.yaml](cousub-1809742444-lawrence-township.yaml) |
| Perry Township | township | 123,439 | code, boards, agenda page, meeting video | [cousub-1809759058-perry-township.yaml](cousub-1809759058-perry-township.yaml) |
| Evansville | city | 116,176 | zoning answer, boards, agenda page, meeting video | [place-1822000-evansville.yaml](place-1822000-evansville.yaml) |
| Delaware County | county | 113,106 | code | [county-18035-delaware-county.yaml](county-18035-delaware-county.yaml) |
| Wayne Township | township | 111,761 | code, boards, agenda page, meeting video | [cousub-1800381620-wayne-township.yaml](cousub-1800381620-wayne-township.yaml) |
| LaPorte County | county | 111,294 | code | [county-18091-laporte-county.yaml](county-18091-laporte-county.yaml) |
| Warren Township | township | 107,778 | code, boards, agenda page, meeting video | [cousub-1809780144-warren-township.yaml](cousub-1809780144-warren-township.yaml) |
| Carmel | city | 105,634 | zoning answer, code, boards | [place-1810342-carmel.yaml](place-1810342-carmel.yaml) |
| Clay Township | township | 104,932 | code, boards, agenda page, meeting video | [cousub-1805713060-clay-township.yaml](cousub-1805713060-clay-township.yaml) |
| Fishers | city | 104,812 | zoning answer | [place-1823278-fishers.yaml](place-1823278-fishers.yaml) |

### Mapped, but no way to download yet

173 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Indianapolis | 901,116 | meeting agendas | own site | [place-1836003-indianapolis.yaml](place-1836003-indianapolis.yaml) |
| Lake County | 504,612 | code of ordinances, meeting agendas | american legal, own site | [county-18089-lake-county.yaml](county-18089-lake-county.yaml) |
| Hamilton County | 387,036 | code of ordinances | municode | [county-18057-hamilton-county.yaml](county-18057-hamilton-county.yaml) |
| St. Joseph County | 272,861 | code of ordinances | municode | [county-18141-st-joseph-county.yaml](county-18141-st-joseph-county.yaml) |
| Elkhart County | 208,774 | meeting agendas | own site | [county-18039-elkhart-county.yaml](county-18039-elkhart-county.yaml) |
| Hendricks County | 193,510 | meeting agendas | own site | [county-18063-hendricks-county.yaml](county-18063-hendricks-county.yaml) |
| Porter County | 176,049 | code of ordinances | municode | [county-18127-porter-county.yaml](county-18127-porter-county.yaml) |
| Johnson County | 174,262 | meeting agendas | own site | [county-18081-johnson-county.yaml](county-18081-johnson-county.yaml) |
| Wayne Township | 150,959 | meeting agendas | own site | [cousub-1809781800-wayne-township.yaml](cousub-1809781800-wayne-township.yaml) |
| Monroe County | 143,345 | meeting agendas, meeting video | own site, county website (catstv.net) | [county-18105-monroe-county.yaml](county-18105-monroe-county.yaml) |
| Clark County | 130,451 | meeting agendas | own site | [county-18019-clark-county.yaml](county-18019-clark-county.yaml) |
| LaPorte County | 111,294 | meeting agendas | own site | [county-18091-laporte-county.yaml](county-18091-laporte-county.yaml) |
| Vigo County | 106,512 | meeting agendas | own site | [county-18167-vigo-county.yaml](county-18167-vigo-county.yaml) |
| Fishers | 104,812 | code of ordinances | american legal | [place-1823278-fishers.yaml](place-1823278-fishers.yaml) |
| South Bend | 103,201 | meeting agendas | own site | [place-1871000-south-bend.yaml](place-1871000-south-bend.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
