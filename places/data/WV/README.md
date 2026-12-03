# West Virginia: what is mapped, and what is missing

This folder holds Tocqueville's record of West Virginia: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for West Virginia listed in tocqueville/places/data/WV/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| West Virginia Code | [official site](https://code.wvlegislature.gov/) | HTML + PDF | Already saved by the project's own builder | Yes, 31,293 sections (Legislature's code pages as saved 14 Oct 2026) |
| West Virginia Code of State Rules | [official site](https://apps.sos.wv.gov/adlaw/csr/) | PDF | Already saved by the project's own builder | Yes, 12,670 sections (Final filed Word file of each active rule as saved 23 Oct 2026, with the listings of 16 and 19 Oct 2026) |
| Constitution of West Virginia | [official site](https://code.wvlegislature.gov/west-virginia-constitution) | not known | Already saved by the project's own builder | Yes, 203 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| West Virginia State Register through the Secretary of State's rule filing database | [official site](https://apps.sos.wv.gov/adlaw/Register/Rules/Rules/Pending) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Delegates | [recordings](https://home.wvlegislature.gov/?p=3508) | audio only | The site offers downloads |
| Joint and interim committees | [recordings](https://www.youtube.com/channel/UCxTZ7B1NGsmgS43rcz3y19w) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://sg001-harmony.sliq.net/00289/Harmony/en/View/UpcomingEvents) | Sliq or Harmony | The site offers downloads |
| Public Service Commission of West Virginia (PSC) | not mapped |  |  |

The file lists 55 committees: 46 have a recordings page or an example recording mapped, and 46 of those have a known way to download them.

The state's own file is [state-54-west-virginia.yaml](state-54-west-virginia.yaml).

## Local governments

West Virginia has 284 local governments: 144 towns, 78 cities, 55 counties, 6 villages, 1 municipality.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 258 | 26 | 0 | 0 |
| Meeting agendas | 200 | 69 | 0 | 15 |
| Meeting video | 254 | 3 | 24 | 3 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 27 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 17 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 4 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 3 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 3 | the vendor refuses scripts |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 2 | not worked out yet |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Kanawha County | county | 172,381 | code, agenda page | [county-54039-kanawha-county.yaml](county-54039-kanawha-county.yaml) |
| Monongalia County | county | 107,991 | zoning answer | [county-54061-monongalia-county.yaml](county-54061-monongalia-county.yaml) |
| Cabell County | county | 91,183 | code | [county-54011-cabell-county.yaml](county-54011-cabell-county.yaml) |
| Wood County | county | 82,385 | code, agenda page, meeting video | [county-54107-wood-county.yaml](county-54107-wood-county.yaml) |
| Raleigh County | county | 71,775 | boards, meeting video | [county-54081-raleigh-county.yaml](county-54081-raleigh-county.yaml) |
| Harrison County | county | 64,221 | code, agenda page | [county-54033-harrison-county.yaml](county-54033-harrison-county.yaml) |
| Jefferson County | county | 63,102 | code | [county-54037-jefferson-county.yaml](county-54037-jefferson-county.yaml) |
| Mercer County | county | 57,503 | code, meeting video | [county-54055-mercer-county.yaml](county-54055-mercer-county.yaml) |
| Marion County | county | 55,584 | code, meeting video | [county-54049-marion-county.yaml](county-54049-marion-county.yaml) |
| Charleston | city | 46,117 | zoning answer, code, meeting video | [place-5414600-charleston.yaml](place-5414600-charleston.yaml) |
| Huntington | city | 44,815 | zoning answer, boards, agenda page | [place-5439460-huntington.yaml](place-5439460-huntington.yaml) |
| Ohio County | county | 40,496 | code | [county-54069-ohio-county.yaml](county-54069-ohio-county.yaml) |
| Fayette County | county | 38,165 | boards, meeting video | [county-54019-fayette-county.yaml](county-54019-fayette-county.yaml) |
| Wayne County | county | 37,309 | code, meeting video | [county-54099-wayne-county.yaml](county-54099-wayne-county.yaml) |
| Preston County | county | 34,004 | code | [county-54077-preston-county.yaml](county-54077-preston-county.yaml) |
| Greenbrier County | county | 31,578 | code, boards, agenda page | [county-54025-greenbrier-county.yaml](county-54025-greenbrier-county.yaml) |
| Logan County | county | 30,375 | code, agenda page, meeting video | [county-54045-logan-county.yaml](county-54045-logan-county.yaml) |
| Morgantown | city | 30,293 | zoning answer, code | [place-5455756-morgantown.yaml](place-5455756-morgantown.yaml) |
| Marshall County | county | 29,159 | code | [county-54051-marshall-county.yaml](county-54051-marshall-county.yaml) |
| Parkersburg | city | 28,593 | zoning answer, code, boards, meeting video | [place-5462140-parkersburg.yaml](place-5462140-parkersburg.yaml) |
| Hancock County | county | 27,729 | code | [county-54029-hancock-county.yaml](county-54029-hancock-county.yaml) |
| Jackson County | county | 27,450 | code, agenda page, meeting video | [county-54035-jackson-county.yaml](county-54035-jackson-county.yaml) |
| Randolph County | county | 26,882 | code, agenda page | [county-54083-randolph-county.yaml](county-54083-randolph-county.yaml) |
| Mineral County | county | 26,792 | code | [county-54057-mineral-county.yaml](county-54057-mineral-county.yaml) |
| Wheeling | city | 25,680 | zoning answer, code, agenda page, meeting video | [place-5486452-wheeling.yaml](place-5486452-wheeling.yaml) |

### Mapped, but no way to download yet

81 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Kanawha County | 172,381 | meeting video | Facebook | [county-54039-kanawha-county.yaml](county-54039-kanawha-county.yaml) |
| Berkeley County | 139,522 | code of ordinances | other | [county-54003-berkeley-county.yaml](county-54003-berkeley-county.yaml) |
| Monongalia County | 107,991 | code of ordinances, meeting agendas | other, own site | [county-54061-monongalia-county.yaml](county-54061-monongalia-county.yaml) |
| Cabell County | 91,183 | meeting agendas, meeting video | Revize, Facebook | [county-54011-cabell-county.yaml](county-54011-cabell-county.yaml) |
| Raleigh County | 71,775 | code of ordinances, meeting agendas | own site, own site | [county-54081-raleigh-county.yaml](county-54081-raleigh-county.yaml) |
| Jefferson County | 63,102 | meeting agendas | IQM2 (Granicus) | [county-54037-jefferson-county.yaml](county-54037-jefferson-county.yaml) |
| Mercer County | 57,503 | meeting agendas | WordPress | [county-54055-mercer-county.yaml](county-54055-mercer-county.yaml) |
| Putnam County | 56,885 | code of ordinances, meeting agendas | own site, WordPress | [county-54079-putnam-county.yaml](county-54079-putnam-county.yaml) |
| Marion County | 55,584 | meeting agendas | own site | [county-54049-marion-county.yaml](county-54049-marion-county.yaml) |
| Huntington | 44,815 | code of ordinances | municode | [place-5439460-huntington.yaml](place-5439460-huntington.yaml) |
| Ohio County | 40,496 | meeting agendas | SmartSite.biz | [county-54069-ohio-county.yaml](county-54069-ohio-county.yaml) |
| Fayette County | 38,165 | code of ordinances, meeting agendas | own site, own site | [county-54019-fayette-county.yaml](county-54019-fayette-county.yaml) |
| Wayne County | 37,309 | meeting agendas | own site | [county-54099-wayne-county.yaml](county-54099-wayne-county.yaml) |
| Preston County | 34,004 | meeting video | Facebook | [county-54077-preston-county.yaml](county-54077-preston-county.yaml) |
| Marshall County | 29,159 | meeting agendas | own site | [county-54051-marshall-county.yaml](county-54051-marshall-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
