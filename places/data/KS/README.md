# Kansas: what is mapped, and what is missing

This folder holds Tocqueville's record of Kansas: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Kansas listed in tocqueville/places/data/KS/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Kansas Statutes Annotated | [official site](https://www.ksrevisor.gov/ksa.html) | HTML | Already saved by the project's own builder | Yes, 47,088 sections (Revisor of Statutes' pages as saved 14 Oct 2026) |
| Kansas Administrative Regulations | [official site](https://sos.ks.gov/publications/kansas-administrative-regulations.html) | HTML | Whole-code download: [PDF set by volume (5 volumes + index); vintage 2021-12-31 (regulations filed through December 31, 2021)](https://sos.ks.gov/publications/kar-volumes.html) | Yes, 9,946 sections (Kansas Administrative Regulations in effect, as the Secretary of State's site exported them 23 Oct 2026) |
| Constitution of Kansas | [official site](https://kssos.org/Pubs/Publications/Kansas-Constitution.pdf) | not known | Already saved by the project's own builder | Yes, 122 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Kansas Register on rules.ks.gov (policy-library-public JSON API) | [official site](https://rules.ks.gov/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.youtube.com/@KSLegislatureLIVE) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.youtube.com/@KSLegislatureLIVE) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/@KSLegislatureLIVE) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Kansas Corporation Commission (KCC) | [recordings](https://www.youtube.com/channel/UC-uTcucl0oyHJr-_iOheuuw) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 81 committees: 65 have a recordings page or an example recording mapped, and 65 of those have a known way to download them.

The state's own file is [state-20-kansas.yaml](state-20-kansas.yaml).

## Local governments

Kansas has 1,938 local governments: 1,212 townships, 621 cities, 103 counties, 2 consolidated governments.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1,885 | 42 | 11 | 0 |
| Meeting agendas | 1,711 | 137 | 42 | 48 |
| Meeting video | 1,843 | 10 | 81 | 4 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 81 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 64 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 17 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 11 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 10 | a script can download it |
| [enCodePlus](../../VENDORS.md#encodeplus) | 4 | the vendor asks scripts to stay away |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 3 | the vendor refuses scripts |
| [Vimeo](../../VENDORS.md#vimeo) | 2 | a script can download it, within limits |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [Zoom cloud recordings](../../VENDORS.md#zoom) | 1 | the vendor asks scripts to stay away |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Johnson County | county | 636,906 | zoning answer | [county-20091-johnson-county.yaml](county-20091-johnson-county.yaml) |
| Wichita | city | 400,987 | zoning answer, code | [place-2079000-wichita.yaml](place-2079000-wichita.yaml) |
| Overland Park | city | 203,677 | zoning answer, code, boards, agenda page, meeting video | [place-2053775-overland-park.yaml](place-2053775-overland-park.yaml) |
| Olathe | city | 150,025 | zoning answer, code, meeting video | [place-2052575-olathe.yaml](place-2052575-olathe.yaml) |
| Topeka | city | 125,795 | zoning answer, code, boards | [place-2071000-topeka.yaml](place-2071000-topeka.yaml) |
| Douglas County | county | 120,920 | code | [county-20045-douglas-county.yaml](county-20045-douglas-county.yaml) |
| Lawrence | city | 96,367 | zoning answer, code, boards, meeting video | [place-2038900-lawrence.yaml](place-2038900-lawrence.yaml) |
| Leavenworth County | county | 84,590 | code | [county-20103-leavenworth-county.yaml](county-20103-leavenworth-county.yaml) |
| Shawnee | city | 69,848 | zoning answer, code, boards, agenda page | [place-2064500-shawnee.yaml](place-2064500-shawnee.yaml) |
| Butler County | county | 69,484 | code | [county-20015-butler-county.yaml](county-20015-butler-county.yaml) |
| Reno County | county | 61,539 | zoning answer, code | [county-20155-reno-county.yaml](county-20155-reno-county.yaml) |
| Lenexa | city | 60,506 | zoning answer, meeting video | [place-2039350-lenexa.yaml](place-2039350-lenexa.yaml) |
| Manhattan | city | 54,673 | zoning answer, boards | [place-2044250-manhattan.yaml](place-2044250-manhattan.yaml) |
| Saline County | county | 53,377 | zoning answer, code | [county-20169-saline-county.yaml](county-20169-saline-county.yaml) |
| Salina | city | 46,094 | zoning answer, code, boards, agenda page, meeting video | [place-2062700-salina.yaml](place-2062700-salina.yaml) |
| Hutchinson | city | 39,595 | zoning answer, code, boards | [place-2033625-hutchinson.yaml](place-2033625-hutchinson.yaml) |
| Crawford County | county | 39,008 | code, boards | [county-20037-crawford-county.yaml](county-20037-crawford-county.yaml) |
| Finney County | county | 37,505 | code, boards | [county-20055-finney-county.yaml](county-20055-finney-county.yaml) |
| Leavenworth | city | 37,012 | zoning answer, code, boards, meeting video | [place-2039000-leavenworth.yaml](place-2039000-leavenworth.yaml) |
| Miami County | county | 36,240 | meeting video | [county-20121-miami-county.yaml](county-20121-miami-county.yaml) |
| Cowley County | county | 34,382 | code | [county-20035-cowley-county.yaml](county-20035-cowley-county.yaml) |
| Leawood | city | 34,093 | zoning answer, code, boards | [place-2039075-leawood.yaml](place-2039075-leawood.yaml) |
| Ford County | county | 33,993 | code | [county-20057-ford-county.yaml](county-20057-ford-county.yaml) |
| Harvey County | county | 33,580 | zoning answer, code, meeting video | [county-20079-harvey-county.yaml](county-20079-harvey-county.yaml) |
| Lyon County | county | 32,266 | code, meeting video | [county-20111-lyon-county.yaml](county-20111-lyon-county.yaml) |

### Mapped, but no way to download yet

164 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Johnson County | 636,906 | code of ordinances, meeting agendas, meeting video | municode, own site, county website (boccmeetings.jocogov.org) | [county-20091-johnson-county.yaml](county-20091-johnson-county.yaml) |
| Sedgwick County | 538,433 | code of ordinances, meeting agendas | municode, own site | [county-20173-sedgwick-county.yaml](county-20173-sedgwick-county.yaml) |
| Shawnee County | 178,607 | code of ordinances | municode | [county-20177-shawnee-county.yaml](county-20177-shawnee-county.yaml) |
| Kansas City | 157,805 | code of ordinances | own site | [place-2036000-kansas-city.yaml](place-2036000-kansas-city.yaml) |
| Topeka | 125,795 | meeting agendas | own site | [place-2071000-topeka.yaml](place-2071000-topeka.yaml) |
| Lawrence | 96,367 | meeting agendas | own site | [place-2038900-lawrence.yaml](place-2038900-lawrence.yaml) |
| Leavenworth County | 84,590 | meeting agendas | own site | [county-20103-leavenworth-county.yaml](county-20103-leavenworth-county.yaml) |
| Riley County | 72,598 | code of ordinances | own site | [county-20161-riley-county.yaml](county-20161-riley-county.yaml) |
| Butler County | 69,484 | meeting video | county website (www.bucoks.gov) | [county-20015-butler-county.yaml](county-20015-butler-county.yaml) |
| Reno County | 61,539 | meeting agendas | own site | [county-20155-reno-county.yaml](county-20155-reno-county.yaml) |
| Lenexa | 60,506 | code of ordinances | encodeplus | [place-2039350-lenexa.yaml](place-2039350-lenexa.yaml) |
| Manhattan | 54,673 | code of ordinances | encodeplus | [place-2044250-manhattan.yaml](place-2044250-manhattan.yaml) |
| Saline County | 53,377 | meeting agendas | own site | [county-20169-saline-county.yaml](county-20169-saline-county.yaml) |
| Crawford County | 39,008 | meeting agendas | own site | [county-20037-crawford-county.yaml](county-20037-crawford-county.yaml) |
| Leavenworth | 37,012 | meeting agendas | own site | [place-2039000-leavenworth.yaml](place-2039000-leavenworth.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
