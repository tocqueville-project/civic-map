# Pennsylvania: what is mapped, and what is missing

This folder holds Tocqueville's record of Pennsylvania: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Pennsylvania listed in tocqueville/places/data/PA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Pennsylvania Consolidated Statutes | [official site](https://www.palegis.us/statutes/consolidated) | PDF (+HTML, Word) | Already saved by the project's own builder | Yes, 14,906 sections (General Assembly's whole-title PDFs as saved 14 Oct 2026) |
| Pennsylvania Code (agency rules) | [official site](https://www.pacodeandbulletin.gov/) | PDF | Already saved by the project's own builder | Yes, 49,687 sections (Legislative Reference Bureau's chapter PDFs as saved 15 Oct 2026 (each page dated in its foot)) |
| Constitution of Pennsylvania | [official site](https://www.palegis.us/statutes/consolidated) | not known | Already saved by the project's own builder | Yes, 243 sections (General Assembly's whole-title PDFs as saved 14 Oct 2026) |
| Pennsylvania Bulletin (pacodeandbulletin.gov) | [official site](https://www.pacodeandbulletin.gov/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.palegis.us/house/committees/committee-archives) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.rural.pa.gov/news-events) | Facebook | [Facebook guide](../../VENDORS.md#facebook): the vendor refuses scripts |
| Senate | [recordings](https://www.pasenategop.com/watch/) | Vimeo | [Vimeo guide](../../VENDORS.md#vimeo): a script can download it, within limits |
| Pennsylvania Public Utility Commission (PUC) | [recordings](https://www.youtube.com/user/PennsylvaniaPUC) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 59 committees: 54 have a recordings page or an example recording mapped, and 52 of those have a known way to download them.

The state's own file is [state-42-pennsylvania.yaml](state-42-pennsylvania.yaml).

## Local governments

Pennsylvania has 2,623 local governments: 1,543 townships, 952 boroughs, 66 counties, 55 cities, 6 municipalities, 1 town.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,830 | 31 | 762 | 0 |
| Meeting agendas | 2,186 | 279 | 59 | 99 |
| Meeting video | 2,435 | 8 | 135 | 45 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 761 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 168 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 110 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 20 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 7 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 5 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 4 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 2 | the vendor refuses scripts |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 2 | the vendor refuses scripts |
| [TelVue (community TV video player)](../../VENDORS.md#telvue) | 2 | not worked out yet |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Philadelphia | city | 1,574,281 | zoning answer | [place-4260000-philadelphia.yaml](place-4260000-philadelphia.yaml) |
| Montgomery County | county | 877,643 | code | [county-42091-montgomery-county.yaml](county-42091-montgomery-county.yaml) |
| Bucks County | county | 647,828 | code | [county-42017-bucks-county.yaml](county-42017-bucks-county.yaml) |
| Lancaster County | county | 563,159 | code | [county-42071-lancaster-county.yaml](county-42071-lancaster-county.yaml) |
| Chester County | county | 557,116 | code | [county-42029-chester-county.yaml](county-42029-chester-county.yaml) |
| Berks County | county | 440,072 | code | [county-42011-berks-county.yaml](county-42011-berks-county.yaml) |
| Lehigh County | county | 384,383 | code | [county-42077-lehigh-county.yaml](county-42077-lehigh-county.yaml) |
| Westmoreland County | county | 349,324 | code, boards | [county-42129-westmoreland-county.yaml](county-42129-westmoreland-county.yaml) |
| Luzerne County | county | 332,126 | code | [county-42079-luzerne-county.yaml](county-42079-luzerne-county.yaml) |
| Northampton County | county | 324,411 | code | [county-42095-northampton-county.yaml](county-42095-northampton-county.yaml) |
| Pittsburgh | city | 307,632 | zoning answer, meeting video | [place-4261000-pittsburgh.yaml](place-4261000-pittsburgh.yaml) |
| Dauphin County | county | 293,351 | code | [county-42043-dauphin-county.yaml](county-42043-dauphin-county.yaml) |
| Cumberland County | county | 277,270 | code | [county-42041-cumberland-county.yaml](county-42041-cumberland-county.yaml) |
| Erie County | county | 265,832 | code | [county-42049-erie-county.yaml](county-42049-erie-county.yaml) |
| Lackawanna County | county | 216,502 | code | [county-42069-lackawanna-county.yaml](county-42069-lackawanna-county.yaml) |
| Washington County | county | 210,802 | code, boards | [county-42125-washington-county.yaml](county-42125-washington-county.yaml) |
| Butler County | county | 200,169 | code | [county-42019-butler-county.yaml](county-42019-butler-county.yaml) |
| Monroe County | county | 167,179 | code | [county-42089-monroe-county.yaml](county-42089-monroe-county.yaml) |
| Beaver County | county | 166,032 | code | [county-42007-beaver-county.yaml](county-42007-beaver-county.yaml) |
| Franklin County | county | 160,652 | zoning answer, code, agenda page | [county-42055-franklin-county.yaml](county-42055-franklin-county.yaml) |
| Centre County | county | 157,393 | code | [county-42027-centre-county.yaml](county-42027-centre-county.yaml) |
| Lebanon County | county | 146,380 | code, agenda page | [county-42075-lebanon-county.yaml](county-42075-lebanon-county.yaml) |
| Schuylkill County | county | 145,085 | code, boards, agenda page | [county-42107-schuylkill-county.yaml](county-42107-schuylkill-county.yaml) |
| Cambria County | county | 128,968 | code, agenda page, meeting video | [county-42021-cambria-county.yaml](county-42021-cambria-county.yaml) |
| Allentown | city | 126,044 | zoning answer, meeting video | [place-4202000-allentown.yaml](place-4202000-allentown.yaml) |

### Mapped, but no way to download yet

304 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Philadelphia | 1,574,281 | code of ordinances | american legal | [place-4260000-philadelphia.yaml](place-4260000-philadelphia.yaml) |
| Chester County | 557,116 | meeting video | county website (www.chesco.org) | [county-42029-chester-county.yaml](county-42029-chester-county.yaml) |
| Lehigh County | 384,383 | meeting agendas, meeting video | Diligent Community (BoardDocs until July 2026), county website (www.lehighcounty.org) | [county-42077-lehigh-county.yaml](county-42077-lehigh-county.yaml) |
| Westmoreland County | 349,324 | meeting video | Facebook | [county-42129-westmoreland-county.yaml](county-42129-westmoreland-county.yaml) |
| Northampton County | 324,411 | meeting agendas | own site | [county-42095-northampton-county.yaml](county-42095-northampton-county.yaml) |
| Dauphin County | 293,351 | meeting agendas | own site | [county-42043-dauphin-county.yaml](county-42043-dauphin-county.yaml) |
| Washington County | 210,802 | meeting agendas | Laserfiche (WebLink portal) | [county-42125-washington-county.yaml](county-42125-washington-county.yaml) |
| Monroe County | 167,179 | meeting agendas | own site | [county-42089-monroe-county.yaml](county-42089-monroe-county.yaml) |
| Beaver County | 166,032 | meeting agendas | own site | [county-42007-beaver-county.yaml](county-42007-beaver-county.yaml) |
| Blair County | 119,541 | meeting agendas | own site | [county-42013-blair-county.yaml](county-42013-blair-county.yaml) |
| Lycoming County | 112,587 | meeting agendas | own site | [county-42081-lycoming-county.yaml](county-42081-lycoming-county.yaml) |
| Mercer County | 107,860 | meeting agendas, meeting video | own site, county website (app.vidcast.io) | [county-42085-mercer-county.yaml](county-42085-mercer-county.yaml) |
| Adams County | 107,594 | meeting agendas | own site | [county-42001-adams-county.yaml](county-42001-adams-county.yaml) |
| Reading | 95,832 | meeting agendas | own site | [place-4263624-reading.yaml](place-4263624-reading.yaml) |
| Erie | 91,838 | meeting agendas | own site | [place-4224000-erie.yaml](place-4224000-erie.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
