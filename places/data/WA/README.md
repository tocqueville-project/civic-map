# Washington: what is mapped, and what is missing

This folder holds Tocqueville's record of Washington: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Washington listed in tocqueville/places/data/WA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Revised Code of Washington | [official site](https://app.leg.wa.gov/rcw/) | PDF | Whole-code download: [Complete set of PDFs (one combined-title PDF per RCW title, plus RCWIndex.pdf and Dispositions.pdf), 2025 archive; files dated 2025-09-25/26](https://lawfilesext.leg.wa.gov/law/RCWArchive/2025/pdf/) | Yes, 44,347 sections (RCW archive for 2025, as saved 14 and 15 Oct 2026) |
| Washington Administrative Code | [official site](https://app.leg.wa.gov/wac/) | PDF | Whole-code download: [Complete set of PDFs (one combined PDF per WAC title and chapter, plus 2025WACIndex.pdf), 2025 archive; files dated 2026-01-22 / index 2026-04-16](https://lawfilesext.leg.wa.gov/law/WACArchive/2025/pdf/) | Yes, 77,919 sections (WAC archive for 2025, as saved 15 Oct 2026) |
| Constitution of Washington | [official site](https://leg.wa.gov/CodeReviser/Pages/WAConstitution.aspx) | not known | Already saved by the project's own builder | Yes, 377 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Washington State Register files (Code Reviser file server) | [official site](https://lawfilesext.leg.wa.gov/law/wsr/WsrByIssue.htm) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.tvw.org/video/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Joint and interim committees | [recordings](https://www.tvw.org/video/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Senate | [recordings](https://www.tvw.org/video/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Washington Utilities and Transportation Commission (UTC) | [recordings](https://www.utc.wa.gov/documents-and-proceedings/events/video-archive) | state public affairs TV channel | The site offers downloads |

The file lists 51 committees: 49 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-53-washington.yaml](state-53-washington.yaml).

## Local governments

Washington has 320 local governments: 212 cities, 69 towns, 39 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 137 | 41 | 142 | 0 |
| Meeting agendas | 153 | 48 | 13 | 106 |
| Meeting video | 232 | 12 | 55 | 21 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 142 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 63 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 46 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 29 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 27 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 8 | a script can download it |
| [Code Publishing Company](../../VENDORS.md#code-publishing) | 7 | the vendor refuses scripts |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 4 | not worked out yet |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [PrimeGov](../../VENDORS.md#primegov) | 2 | the vendor asks scripts to stay away |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [Invintus (public affairs video platform)](../../VENDORS.md#invintus) | 1 | the vendor asks scripts to stay away |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Snohomish County | county | 870,656 | code | [county-53061-snohomish-county.yaml](county-53061-snohomish-county.yaml) |
| Seattle | city | 784,777 | zoning answer, code, meeting video | [place-5363000-seattle.yaml](place-5363000-seattle.yaml) |
| Yakima County | county | 259,185 | zoning answer | [county-53077-yakima-county.yaml](county-53077-yakima-county.yaml) |
| Spokane | city | 230,783 | zoning answer, code, boards | [place-5367000-spokane.yaml](place-5367000-spokane.yaml) |
| Tacoma | city | 229,816 | zoning answer, meeting video | [place-5370000-tacoma.yaml](place-5370000-tacoma.yaml) |
| Benton County | county | 221,722 | code | [county-53005-benton-county.yaml](county-53005-benton-county.yaml) |
| Vancouver | city | 199,698 | zoning answer, code | [place-5374060-vancouver.yaml](place-5374060-vancouver.yaml) |
| Bellevue | city | 154,193 | zoning answer, code, meeting video | [place-5305210-bellevue.yaml](place-5305210-bellevue.yaml) |
| Kent | city | 134,871 | zoning answer, code, meeting video | [place-5335415-kent.yaml](place-5335415-kent.yaml) |
| Everett | city | 113,567 | zoning answer, code, meeting video | [place-5322640-everett.yaml](place-5322640-everett.yaml) |
| Spokane Valley | city | 108,405 | zoning answer, boards, agenda page | [place-5367167-spokane-valley.yaml](place-5367167-spokane-valley.yaml) |
| Grant County | county | 105,727 | zoning answer | [county-53025-grant-county.yaml](county-53025-grant-county.yaml) |
| Renton | city | 104,975 | zoning answer, code, boards | [place-5357745-renton.yaml](place-5357745-renton.yaml) |
| Federal Way | city | 99,729 | zoning answer, boards, agenda page | [place-5323515-federal-way.yaml](place-5323515-federal-way.yaml) |
| Yakima | city | 97,458 | zoning answer, boards | [place-5380010-yakima.yaml](place-5380010-yakima.yaml) |
| Kirkland | city | 97,410 | zoning answer, code, boards, agenda page | [place-5335940-kirkland.yaml](place-5335940-kirkland.yaml) |
| Bellingham | city | 96,395 | zoning answer, code, boards, agenda page | [place-5305280-bellingham.yaml](place-5305280-bellingham.yaml) |
| Kennewick | city | 88,366 | zoning answer, boards | [place-5335275-kennewick.yaml](place-5335275-kennewick.yaml) |
| Auburn | city | 86,301 | zoning answer, code | [place-5303180-auburn.yaml](place-5303180-auburn.yaml) |
| Pasco | city | 82,848 | zoning answer, code | [place-5353545-pasco.yaml](place-5353545-pasco.yaml) |
| Redmond | city | 82,506 | zoning answer, code, meeting video | [place-5357535-redmond.yaml](place-5357535-redmond.yaml) |
| Marysville | city | 77,686 | zoning answer, boards, agenda page | [place-5343955-marysville.yaml](place-5343955-marysville.yaml) |
| Shoreline | city | 66,542 | zoning answer, boards, agenda page, meeting video | [place-5363960-shoreline.yaml](place-5363960-shoreline.yaml) |
| Sammamish | city | 66,110 | zoning answer, code, boards | [place-5361115-sammamish.yaml](place-5361115-sammamish.yaml) |
| Richland | city | 65,258 | zoning answer, boards, agenda page, meeting video | [place-5358235-richland.yaml](place-5358235-richland.yaml) |

### Mapped, but no way to download yet

80 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| King County | 2,344,939 | code of ordinances | own site | [county-53033-king-county.yaml](county-53033-king-county.yaml) |
| Pierce County | 946,288 | code of ordinances | municode | [county-53053-pierce-county.yaml](county-53053-pierce-county.yaml) |
| Spokane County | 558,344 | code of ordinances | municode | [county-53063-spokane-county.yaml](county-53063-spokane-county.yaml) |
| Clark County | 532,119 | meeting agendas | own site | [county-53011-clark-county.yaml](county-53011-clark-county.yaml) |
| Thurston County | 304,261 | code of ordinances, meeting agendas | municode, own site | [county-53067-thurston-county.yaml](county-53067-thurston-county.yaml) |
| Kitsap County | 283,374 | meeting agendas, meeting video | AgendaSuite (Provox Agenda.net), Castus | [county-53035-kitsap-county.yaml](county-53035-kitsap-county.yaml) |
| Yakima County | 259,185 | meeting video | county website (videos.yakimawa.gov) | [county-53077-yakima-county.yaml](county-53077-yakima-county.yaml) |
| Skagit County | 132,975 | code of ordinances, meeting agendas | own site, own site | [county-53057-skagit-county.yaml](county-53057-skagit-county.yaml) |
| Cowlitz County | 114,885 | meeting video | county website (kltv.org) | [county-53015-cowlitz-county.yaml](county-53015-cowlitz-county.yaml) |
| Grant County | 105,727 | code of ordinances | municode | [county-53025-grant-county.yaml](county-53025-grant-county.yaml) |
| Franklin County | 102,612 | code of ordinances | municode | [county-53021-franklin-county.yaml](county-53021-franklin-county.yaml) |
| Federal Way | 99,729 | code of ordinances | code publishing | [place-5323515-federal-way.yaml](place-5323515-federal-way.yaml) |
| Kennewick | 88,366 | code of ordinances | municode | [place-5335275-kennewick.yaml](place-5335275-kennewick.yaml) |
| Lewis County | 88,062 | meeting agendas | own site | [county-53041-lewis-county.yaml](county-53041-lewis-county.yaml) |
| Island County | 85,657 | code of ordinances, meeting video | municode, county website (media.avcaptureall.cloud) | [county-53029-island-county.yaml](county-53029-island-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
