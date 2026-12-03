# Texas: what is mapped, and what is missing

This folder holds Tocqueville's record of Texas: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Texas listed in tocqueville/places/data/TX/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| 30 codes | [official site](https://statutes.capitol.texas.gov/) | not known | Whole-code download: [Per-code downloads: Full Code PDF (single file, all chapters) or Zipped chapter files (also HTML/Word); no date shown](https://statutes.capitol.texas.gov/Download.aspx) | Yes, 122,957 sections (['Texas Legislative Council statute files dated through 2026-04-09', 'Texas Legislative Council statute files dated through 2026-05-14', 'Texas Legislative Council statute files dated through 2026-05-25', 'Texas Legislative Council statute files dated through 2026-06-01', 'Texas Legislative Council statute files dated through 2026-06-13', 'Texas Legislative Council statute files dated through 2026-06-24', 'Texas Legislative Council statute files dated through 2026-07-25', 'Texas Legislative Council statute files dated through 2026-07-28', 'Texas Legislative Council statute files dated through 2026-08-08', 'Texas Legislative Council statute files dated through 2026-08-12', 'Texas Legislative Council statute files dated through 2026-09-01', 'Texas Legislative Council statute files dated through 2026-10-01', 'Texas Legislative Council statute files dated through 2026-10-03', 'Texas Legislative Council statute files dated through 2026-10-08']) |
| Texas Administrative Code | [official site](https://www.sos.state.tx.us/tac/) | HTML (JavaScript app) | Already saved by the project's own builder | Yes, 43,480 sections (Texas Administrative Code as in effect on 23 Oct 2026 (Secretary of State's rules portal)) |
| Texas Constitution | [official site](https://statutes.capitol.texas.gov/) | not known | Already saved by the project's own builder | Yes, 447 sections (Texas Legislative Council statute files dated through 2026-07-31) |
| Texas Register current issue RSS (Secretary of State) | [official site](https://www.sos.texas.gov/rss/index.shtml) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://house.texas.gov/video-audio/) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://www.senate.texas.gov/av-archive.php) | legislature website video player | No way written yet |
| Senate | [recordings](https://www.senate.texas.gov/av-archive.php) | legislature website video player | No way written yet |
| Public Utility Commission of Texas (PUCT) | [recordings](http://puc.texas.gov/agency/calendar/openmeetings/) | other | No way written yet |

The file lists 60 committees: 54 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-48-texas.yaml](state-48-texas.yaml).

## Local governments

Texas has 1,481 local governments: 978 cities, 254 counties, 227 towns, 22 villages.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,048 | 118 | 315 | 0 |
| Meeting agendas | 709 | 396 | 55 | 321 |
| Meeting video | 1,181 | 12 | 202 | 86 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 314 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 229 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 151 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 104 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 78 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 30 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 29 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 16 | a script can download it, within limits |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 15 | not worked out yet |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 12 | the vendor refuses scripts |
| [Facebook](../../VENDORS.md#facebook) | 4 | the vendor refuses scripts |
| [enCodePlus](../../VENDORS.md#encodeplus) | 2 | the vendor asks scripts to stay away |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Zoom cloud recordings](../../VENDORS.md#zoom) | 1 | the vendor asks scripts to stay away |
| [BoxCast](../../VENDORS.md#boxcast) | 1 | not worked out yet |
| [Google Drive files](../../VENDORS.md#google-drive) | 1 | not worked out yet |
| [Cablecast](../../VENDORS.md#cablecast) | 1 | a script can download it |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 1 | the vendor refuses scripts |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Harris County | county | 5,045,026 | code | [county-48201-harris-county.yaml](county-48201-harris-county.yaml) |
| Dallas County | county | 2,661,397 | code | [county-48113-dallas-county.yaml](county-48113-dallas-county.yaml) |
| Houston | city | 2,397,315 | zoning answer, code, boards, agenda page | [place-4835000-houston.yaml](place-4835000-houston.yaml) |
| Tarrant County | county | 2,248,466 | code | [county-48439-tarrant-county.yaml](county-48439-tarrant-county.yaml) |
| Bexar County | county | 2,160,088 | code | [county-48029-bexar-county.yaml](county-48029-bexar-county.yaml) |
| San Antonio | city | 1,548,422 | zoning answer, code, meeting video | [place-4865000-san-antonio.yaml](place-4865000-san-antonio.yaml) |
| Travis County | county | 1,389,670 | code | [county-48453-travis-county.yaml](county-48453-travis-county.yaml) |
| Dallas | city | 1,329,491 | zoning answer | [place-4819000-dallas.yaml](place-4819000-dallas.yaml) |
| Collin County | county | 1,297,179 | code | [county-48085-collin-county.yaml](county-48085-collin-county.yaml) |
| Denton County | county | 1,069,346 | code | [county-48121-denton-county.yaml](county-48121-denton-county.yaml) |
| Fort Worth | city | 1,028,117 | zoning answer | [place-4827000-fort-worth.yaml](place-4827000-fort-worth.yaml) |
| Austin | city | 1,002,632 | zoning answer, code | [place-4805000-austin.yaml](place-4805000-austin.yaml) |
| Fort Bend County | county | 975,191 | code | [county-48157-fort-bend-county.yaml](county-48157-fort-bend-county.yaml) |
| Hidalgo County | county | 921,549 | code | [county-48215-hidalgo-county.yaml](county-48215-hidalgo-county.yaml) |
| El Paso County | county | 877,858 | code | [county-48141-el-paso-county.yaml](county-48141-el-paso-county.yaml) |
| Montgomery County | county | 781,194 | code | [county-48339-montgomery-county.yaml](county-48339-montgomery-county.yaml) |
| Williamson County | county | 752,827 | code | [county-48491-williamson-county.yaml](county-48491-williamson-county.yaml) |
| El Paso | city | 683,012 | zoning answer, code | [place-4824000-el-paso.yaml](place-4824000-el-paso.yaml) |
| Cameron County | county | 433,946 | code | [county-48061-cameron-county.yaml](county-48061-cameron-county.yaml) |
| Brazoria County | county | 419,080 | code | [county-48039-brazoria-county.yaml](county-48039-brazoria-county.yaml) |
| Bell County | county | 402,248 | code | [county-48027-bell-county.yaml](county-48027-bell-county.yaml) |
| Arlington | city | 402,134 | zoning answer, code, boards, meeting video | [place-4804000-arlington.yaml](place-4804000-arlington.yaml) |
| Galveston County | county | 372,207 | code | [county-48167-galveston-county.yaml](county-48167-galveston-county.yaml) |
| Nueces County | county | 352,992 | code, meeting video | [county-48355-nueces-county.yaml](county-48355-nueces-county.yaml) |
| Lubbock County | county | 328,906 | code | [county-48303-lubbock-county.yaml](county-48303-lubbock-county.yaml) |

### Mapped, but no way to download yet

487 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Tarrant County | 2,248,466 | meeting agendas | own site | [county-48439-tarrant-county.yaml](county-48439-tarrant-county.yaml) |
| Dallas | 1,329,491 | code of ordinances | american legal | [place-4819000-dallas.yaml](place-4819000-dallas.yaml) |
| Collin County | 1,297,179 | meeting agendas | own site | [county-48085-collin-county.yaml](county-48085-collin-county.yaml) |
| Fort Worth | 1,028,117 | code of ordinances | american legal | [place-4827000-fort-worth.yaml](place-4827000-fort-worth.yaml) |
| Williamson County | 752,827 | meeting agendas | DestinyHosted | [county-48491-williamson-county.yaml](county-48491-williamson-county.yaml) |
| Bell County | 402,248 | meeting agendas | own site | [county-48027-bell-county.yaml](county-48027-bell-county.yaml) |
| Nueces County | 352,992 | meeting agendas | AgendaQuick (packets on public.destinyhosted.com) | [county-48355-nueces-county.yaml](county-48355-nueces-county.yaml) |
| Corpus Christi | 317,247 | code of ordinances | municode | [place-4817000-corpus-christi.yaml](place-4817000-corpus-christi.yaml) |
| Webb County | 281,224 | meeting agendas | own site | [county-48479-webb-county.yaml](county-48479-webb-county.yaml) |
| Jefferson County | 254,321 | meeting agendas, meeting video | own site, BoxCast | [county-48245-jefferson-county.yaml](county-48245-jefferson-county.yaml) |
| Smith County | 252,549 | meeting video | county website (media.avcaptureall.cloud) | [county-48423-smith-county.yaml](county-48423-smith-county.yaml) |
| Brazos County | 249,088 | meeting agendas | NovusAgenda | [county-48041-brazos-county.yaml](county-48041-brazos-county.yaml) |
| Frisco | 236,955 | meeting agendas | own site | [place-4827684-frisco.yaml](place-4827684-frisco.yaml) |
| Johnson County | 218,048 | meeting agendas | own site | [county-48251-johnson-county.yaml](county-48251-johnson-county.yaml) |
| Amarillo | 205,130 | code of ordinances | municode | [place-4803000-amarillo.yaml](place-4803000-amarillo.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
