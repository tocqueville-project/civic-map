# Ohio: what is mapped, and what is missing

This folder holds Tocqueville's record of Ohio: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Ohio listed in tocqueville/places/data/OH/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Ohio Revised Code | [official site](https://codes.ohio.gov/ohio-revised-code) | HTML | Already saved by the project's own builder | Yes, 33,301 sections (Legislative Service Commission's chapter pages as saved 15 Oct 2026) |
| Ohio Administrative Code | [official site](https://codes.ohio.gov/ohio-administrative-code) | HTML | Already saved by the project's own builder | Yes, 11,901 sections (Legislative Service Commission's Administrative Code chapter pages as saved 15 Oct 2026) |
| Constitution of Ohio | [official site](https://codes.ohio.gov/ohio-constitution) | not known | Already saved by the project's own builder | Yes, 226 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Register of Ohio JSON services (rule search and hearings) | [official site](https://www.registerofohio.state.oh.us/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.ohiochannel.org/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Joint and interim committees | [recordings](https://www.ohiochannel.org/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Senate | [recordings](https://www.ohiochannel.org/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Public Utilities Commission of Ohio (PUCO) | [recordings](https://www.youtube.com/@PUCOhio) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 57 committees: 51 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-39-ohio.yaml](state-39-ohio.yaml).

## Local governments

Ohio has 2,319 local governments: 1,308 townships, 670 villages, 253 cities, 88 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 2,158 | 161 | 0 | 0 |
| Meeting agendas | 2,025 | 115 | 33 | 146 |
| Meeting video | 2,106 | 3 | 133 | 77 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 195 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 142 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 85 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 18 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 14 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 9 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 3 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 3 | a script can download it, within limits |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [PrimeGov](../../VENDORS.md#primegov) | 1 | the vendor asks scripts to stay away |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [SuiteOne Media](../../VENDORS.md#suiteone) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Franklin County | county | 1,361,536 | code | [county-39049-franklin-county.yaml](county-39049-franklin-county.yaml) |
| Cuyahoga County | county | 1,232,925 | zoning answer, code | [county-39035-cuyahoga-county.yaml](county-39035-cuyahoga-county.yaml) |
| Columbus | city | 938,396 | zoning answer | [place-3918000-columbus.yaml](place-3918000-columbus.yaml) |
| Hamilton County | county | 838,418 | boards | [county-39061-hamilton-county.yaml](county-39061-hamilton-county.yaml) |
| Montgomery County | county | 539,598 | code, boards | [county-39113-montgomery-county.yaml](county-39113-montgomery-county.yaml) |
| Lucas County | county | 423,347 | zoning answer, code | [county-39095-lucas-county.yaml](county-39095-lucas-county.yaml) |
| Butler County | county | 400,128 | zoning answer, code | [county-39017-butler-county.yaml](county-39017-butler-county.yaml) |
| Stark County | county | 373,771 | code, meeting video | [county-39151-stark-county.yaml](county-39151-stark-county.yaml) |
| Cleveland | city | 363,608 | zoning answer | [place-3916000-cleveland.yaml](place-3916000-cleveland.yaml) |
| Lorain County | county | 323,219 | code | [county-39093-lorain-county.yaml](county-39093-lorain-county.yaml) |
| Cincinnati | city | 314,367 | zoning answer, code, meeting video | [place-3915000-cincinnati.yaml](place-3915000-cincinnati.yaml) |
| Toledo | city | 263,423 | zoning answer, code, meeting video | [place-3977000-toledo.yaml](place-3977000-toledo.yaml) |
| Warren County | county | 257,181 | zoning answer, code, boards | [county-39165-warren-county.yaml](county-39165-warren-county.yaml) |
| Delaware County | county | 242,032 | zoning answer, code | [county-39041-delaware-county.yaml](county-39041-delaware-county.yaml) |
| Lake County | county | 232,217 | code | [county-39085-lake-county.yaml](county-39085-lake-county.yaml) |
| Mahoning County | county | 224,706 | code, meeting video | [county-39099-mahoning-county.yaml](county-39099-mahoning-county.yaml) |
| Clermont County | county | 216,977 | code, agenda page | [county-39025-clermont-county.yaml](county-39025-clermont-county.yaml) |
| Trumbull County | county | 198,972 | code, boards | [county-39155-trumbull-county.yaml](county-39155-trumbull-county.yaml) |
| Akron | city | 189,691 | zoning answer, code, boards, agenda page | [place-3901000-akron.yaml](place-3901000-akron.yaml) |
| Licking County | county | 185,564 | code, agenda page | [county-39089-licking-county.yaml](county-39089-licking-county.yaml) |
| Medina County | county | 185,025 | zoning answer, code, boards | [county-39103-medina-county.yaml](county-39103-medina-county.yaml) |
| Greene County | county | 174,322 | code | [county-39057-greene-county.yaml](county-39057-greene-county.yaml) |
| Fairfield County | county | 169,752 | code | [county-39045-fairfield-county.yaml](county-39045-fairfield-county.yaml) |
| Portage County | county | 163,404 | code | [county-39133-portage-county.yaml](county-39133-portage-county.yaml) |
| Dayton | city | 136,688 | zoning answer, code, meeting video | [place-3921000-dayton.yaml](place-3921000-dayton.yaml) |

### Mapped, but no way to download yet

237 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Franklin County | 1,361,536 | meeting agendas | own site | [county-39049-franklin-county.yaml](county-39049-franklin-county.yaml) |
| Cuyahoga County | 1,232,925 | meeting agendas | own site | [county-39035-cuyahoga-county.yaml](county-39035-cuyahoga-county.yaml) |
| Columbus | 938,396 | code of ordinances | municode | [place-3918000-columbus.yaml](place-3918000-columbus.yaml) |
| Hamilton County | 838,418 | code of ordinances, meeting agendas | own site, OnBase Agenda Online | [county-39061-hamilton-county.yaml](county-39061-hamilton-county.yaml) |
| Summit County | 538,376 | code of ordinances, meeting agendas | american legal, own site | [county-39153-summit-county.yaml](county-39153-summit-county.yaml) |
| Stark County | 373,771 | meeting agendas | own site | [county-39151-stark-county.yaml](county-39151-stark-county.yaml) |
| Cleveland | 363,608 | code of ordinances | american legal | [place-3916000-cleveland.yaml](place-3916000-cleveland.yaml) |
| Warren County | 257,181 | meeting agendas | own site | [county-39165-warren-county.yaml](county-39165-warren-county.yaml) |
| Delaware County | 242,032 | meeting agendas | own site | [county-39041-delaware-county.yaml](county-39041-delaware-county.yaml) |
| Lake County | 232,217 | meeting agendas | own site | [county-39085-lake-county.yaml](county-39085-lake-county.yaml) |
| Medina County | 185,025 | meeting agendas | own site | [county-39103-medina-county.yaml](county-39103-medina-county.yaml) |
| Fairfield County | 169,752 | meeting agendas | own site | [county-39045-fairfield-county.yaml](county-39045-fairfield-county.yaml) |
| Portage County | 163,404 | meeting agendas | own site | [county-39133-portage-county.yaml](county-39133-portage-county.yaml) |
| Wood County | 134,176 | meeting agendas | own site | [county-39173-wood-county.yaml](county-39173-wood-county.yaml) |
| Wayne County | 116,758 | meeting agendas, meeting video | own site, Facebook | [county-39169-wayne-county.yaml](county-39169-wayne-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
