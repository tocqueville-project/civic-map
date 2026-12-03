# Virginia: what is mapped, and what is missing

This folder holds Tocqueville's record of Virginia: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Virginia listed in tocqueville/places/data/VA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Code of Virginia | [official site](https://law.lis.virginia.gov/vacode/) | HTML | Whole-code download: [Per-title PDF and CSV (pipe-delimited); no date shown on download page](https://law.lis.virginia.gov/law-library) | Yes, 33,576 sections (Code of Virginia data files as saved 14 Oct 2026) |
| Virginia Administrative Code | [official site](https://law.lis.virginia.gov/admincode/) | HTML | Already saved by the project's own builder | Yes, 34,420 sections (Virginia Administrative Code chapter pages as saved 14 Oct 2026 (printed 10/16/2026)) |
| Constitution of Virginia | [official site](https://law.lis.virginia.gov/constitution.pdf) | not known | Already saved by the project's own builder | Yes, 131 sections (Constitution of Virginia as issued January 2025 (amended through 5 Nov 2024, effective 1 Jan 2025)) |
| Virginia Register of Regulations RSS and Regulatory Town Hall | [official site](https://register.dls.virginia.gov/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Delegates | [recordings](https://vga.virginia.gov/hv) | Sliq or Harmony | [Sliq Harmony (legislature video) guide](../../VENDORS.md#sliq): the vendor asks scripts to stay away |
| Joint and interim committees | [recordings](http://virginia-senate.granicus.com/ViewPublisher.php?view_id=3) | Granicus | The site offers downloads |
| Senate | [recordings](http://virginia-senate.granicus.com/ViewPublisher.php?view_id=3) | Granicus | The site offers downloads |
| State Corporation Commission (SCC), Division of Public Utility Regulation | [recordings](https://www.scc.virginia.gov/pages/Webcasting) | audio only | No way written yet |

The file lists 25 committees: 25 have a recordings page or an example recording mapped, and 11 of those have a known way to download them.

The state's own file is [state-51-virginia.yaml](state-51-virginia.yaml).

## Local governments

Virginia has 322 local governments: 189 towns, 95 counties, 38 cities.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 176 | 120 | 26 | 0 |
| Meeting agendas | 107 | 95 | 26 | 94 |
| Meeting video | 189 | 12 | 97 | 24 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 106 | the vendor refuses scripts |
| [YouTube](../../VENDORS.md#youtube) | 100 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 58 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 25 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 18 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 9 | a script can download it, within limits |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 6 | the vendor refuses scripts |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 5 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 5 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 4 | the vendor refuses scripts |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 2 | not worked out yet |
| [PrimeGov](../../VENDORS.md#primegov) | 1 | the vendor asks scripts to stay away |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [enCodePlus](../../VENDORS.md#encodeplus) | 1 | the vendor asks scripts to stay away |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |
| [Google Drive files](../../VENDORS.md#google-drive) | 1 | not worked out yet |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Loudoun County | county | 449,749 | zoning answer, code | [county-51107-loudoun-county.yaml](county-51107-loudoun-county.yaml) |
| Stafford County | county | 170,803 | zoning answer | [county-51179-stafford-county.yaml](county-51179-stafford-county.yaml) |
| Hanover County | county | 116,423 | zoning answer | [county-51085-hanover-county.yaml](county-51085-hanover-county.yaml) |
| Roanoke County | county | 97,150 | meeting video | [county-51161-roanoke-county.yaml](county-51161-roanoke-county.yaml) |
| Portsmouth | city | 96,777 | boards, agenda page | [place-5164000-portsmouth.yaml](place-5164000-portsmouth.yaml) |
| Rockingham County | county | 89,316 | zoning answer, meeting video | [county-51165-rockingham-county.yaml](county-51165-rockingham-county.yaml) |
| James City County | county | 83,326 | zoning answer, code | [county-51095-james-city-county.yaml](county-51095-james-city-county.yaml) |
| Augusta County | county | 78,940 | zoning answer | [county-51015-augusta-county.yaml](county-51015-augusta-county.yaml) |
| Fauquier County | county | 76,503 | zoning answer | [county-51061-fauquier-county.yaml](county-51061-fauquier-county.yaml) |
| Pittsylvania County | county | 59,490 | code | [county-51143-pittsylvania-county.yaml](county-51143-pittsylvania-county.yaml) |
| Campbell County | county | 55,629 | code | [county-51031-campbell-county.yaml](county-51031-campbell-county.yaml) |
| Franklin County | county | 55,526 | zoning answer | [county-51067-franklin-county.yaml](county-51067-franklin-county.yaml) |
| Washington County | county | 53,898 | zoning answer | [county-51191-washington-county.yaml](county-51191-washington-county.yaml) |
| Leesburg | town | 49,917 | zoning answer, code, boards, agenda page, meeting video | [place-5144984-leesburg.yaml](place-5144984-leesburg.yaml) |
| Henry County | county | 49,242 | zoning answer | [county-51089-henry-county.yaml](county-51089-henry-county.yaml) |
| Blacksburg | town | 45,104 | zoning answer, code, boards, meeting video | [place-5107784-blacksburg.yaml](place-5107784-blacksburg.yaml) |
| Louisa County | county | 42,924 | zoning answer | [county-51109-louisa-county.yaml](county-51109-louisa-county.yaml) |
| Tazewell County | county | 38,635 | zoning answer, agenda page | [county-51185-tazewell-county.yaml](county-51185-tazewell-county.yaml) |
| Caroline County | county | 34,413 | zoning answer | [county-51033-caroline-county.yaml](county-51033-caroline-county.yaml) |
| Accomack County | county | 33,859 | zoning answer | [county-51001-accomack-county.yaml](county-51001-accomack-county.yaml) |
| Petersburg | city | 33,734 | meeting video | [place-5161832-petersburg.yaml](place-5161832-petersburg.yaml) |
| Pulaski County | county | 33,586 | zoning answer, code, boards, meeting video | [county-51155-pulaski-county.yaml](county-51155-pulaski-county.yaml) |
| Amherst County | county | 31,962 | zoning answer | [county-51009-amherst-county.yaml](county-51009-amherst-county.yaml) |
| Mecklenburg County | county | 30,747 | zoning answer | [county-51117-mecklenburg-county.yaml](county-51117-mecklenburg-county.yaml) |
| Goochland County | county | 29,187 | zoning answer | [county-51075-goochland-county.yaml](county-51075-goochland-county.yaml) |

### Mapped, but no way to download yet

177 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Fairfax County | 1,167,873 | code of ordinances, meeting agendas | encodeplus, own site | [county-51059-fairfax-county.yaml](county-51059-fairfax-county.yaml) |
| Prince William County | 502,966 | code of ordinances | municode | [county-51153-prince-william-county.yaml](county-51153-prince-william-county.yaml) |
| Virginia Beach | 453,737 | code of ordinances, meeting agendas | municode, own site | [place-5182000-virginia-beach.yaml](place-5182000-virginia-beach.yaml) |
| Chesterfield County | 397,148 | code of ordinances | municode | [county-51041-chesterfield-county.yaml](county-51041-chesterfield-county.yaml) |
| Henrico County | 342,775 | code of ordinances | municode | [county-51087-henrico-county.yaml](county-51087-henrico-county.yaml) |
| Chesapeake | 255,332 | code of ordinances | municode | [place-5116000-chesapeake.yaml](place-5116000-chesapeake.yaml) |
| Arlington County | 243,931 | code of ordinances, meeting agendas | own site, own site | [county-51013-arlington-county.yaml](county-51013-arlington-county.yaml) |
| Richmond | 237,257 | code of ordinances | municode | [place-5167000-richmond.yaml](place-5167000-richmond.yaml) |
| Norfolk | 231,013 | code of ordinances | municode | [place-5157000-norfolk.yaml](place-5157000-norfolk.yaml) |
| Newport News | 183,230 | code of ordinances | municode | [place-5156000-newport-news.yaml](place-5156000-newport-news.yaml) |
| Stafford County | 170,803 | code of ordinances, meeting video | municode, county website (www.regionalwebtv.com) | [county-51179-stafford-county.yaml](county-51179-stafford-county.yaml) |
| Alexandria | 160,662 | code of ordinances | municode | [place-5101000-alexandria.yaml](place-5101000-alexandria.yaml) |
| Spotsylvania County | 155,388 | code of ordinances, meeting video | municode, county website (www.regionalwebtv.com) | [county-51177-spotsylvania-county.yaml](county-51177-spotsylvania-county.yaml) |
| Hampton | 137,315 | code of ordinances | municode | [place-5135000-hampton.yaml](place-5135000-hampton.yaml) |
| Albemarle County | 118,356 | code of ordinances | municode | [county-51003-albemarle-county.yaml](county-51003-albemarle-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
