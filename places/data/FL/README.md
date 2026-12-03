# Florida: what is mapped, and what is missing

This folder holds Tocqueville's record of Florida: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Florida listed in tocqueville/places/data/FL/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Florida Statutes | [official site](http://www.leg.state.fl.us/Statutes/) | HTML | Already saved by the project's own builder | Yes, 24,993 sections (The 2026 Florida Statutes) |
| Florida Administrative Code | [official site](https://www.flrules.org/) | HTML (rule metadata pages; full text via Word .doc) | Already saved by the project's own builder | Yes, 31,212 sections (Florida Administrative Code chapters as saved from flrules.org on 17 Oct 2026) |
| Constitution of Florida | [official site](https://www.flsenate.gov/Laws/Constitution) | not known | Already saved by the project's own builder | Yes, 206 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Florida Administrative Register (flrules.org) and JAPC FALCON | [official site](https://www.japc.state.fl.us/Pages/results.aspx?ruleNumber=62-&showAll=False&isTextSearch=False) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://thefloridachannel.org/videos/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Joint and interim committees | [recordings](https://thefloridachannel.org/videos/) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Senate | [recordings](https://thefloridachannel.org/videos/) | state public affairs TV channel | The site offers downloads |
| Florida Public Service Commission (FPSC) | [recordings](https://www.floridapsc.com/schedule-of-events) | Granicus | [Granicus video (ViewPublisher) guide](../../VENDORS.md#granicus): a script can download it, within limits |

The file lists 38 committees: 37 have a recordings page or an example recording mapped, and 20 of those have a known way to download them.

The state's own file is [state-12-florida.yaml](state-12-florida.yaml).

## Local governments

Florida has 477 local governments: 267 cities, 123 towns, 66 counties, 21 villages.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 300 | 175 | 2 | 0 |
| Meeting agendas | 153 | 125 | 46 | 153 |
| Meeting video | 295 | 4 | 137 | 41 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 168 | the vendor refuses scripts |
| [YouTube](../../VENDORS.md#youtube) | 142 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 58 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 48 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 39 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 14 | a script can download it, within limits |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 9 | not worked out yet |
| [eSCRIBE](../../VENDORS.md#escribe) | 6 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 3 | the vendor refuses scripts |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 3 | not worked out yet |
| [Vimeo](../../VENDORS.md#vimeo) | 3 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 3 | the vendor refuses scripts |
| [PrimeGov](../../VENDORS.md#primegov) | 2 | the vendor asks scripts to stay away |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 2 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 2 | a script can download it |
| [Cablecast](../../VENDORS.md#cablecast) | 1 | a script can download it |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 1 | the vendor refuses scripts |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Miami-Dade County | county | 2,802,029 | zoning answer | [county-12086-miami-dade-county.yaml](county-12086-miami-dade-county.yaml) |
| Pinellas County | county | 948,563 | boards | [county-12103-pinellas-county.yaml](county-12103-pinellas-county.yaml) |
| Polk County | county | 874,790 | zoning answer | [county-12105-polk-county.yaml](county-12105-polk-county.yaml) |
| Miami | city | 489,812 | zoning answer, code, boards | [place-1245000-miami.yaml](place-1245000-miami.yaml) |
| Manatee County | county | 468,200 | zoning answer | [county-12081-manatee-county.yaml](county-12081-manatee-county.yaml) |
| Tampa | city | 413,554 | zoning answer, code, boards | [place-1271000-tampa.yaml](place-1271000-tampa.yaml) |
| Orlando | city | 333,888 | zoning answer | [place-1253000-orlando.yaml](place-1253000-orlando.yaml) |
| Port St. Lucie | city | 268,062 | zoning answer, code | [place-1258715-port-st-lucie.yaml](place-1258715-port-st-lucie.yaml) |
| St. Petersburg | city | 264,033 | zoning answer, boards, agenda page | [place-1263000-st-petersburg.yaml](place-1263000-st-petersburg.yaml) |
| Cape Coral | city | 236,264 | zoning answer | [place-1210275-cape-coral.yaml](place-1210275-cape-coral.yaml) |
| Hialeah | city | 230,968 | zoning answer, code, meeting video | [place-1230000-hialeah.yaml](place-1230000-hialeah.yaml) |
| Okaloosa County | county | 221,810 | zoning answer | [county-12091-okaloosa-county.yaml](county-12091-okaloosa-county.yaml) |
| Tallahassee | city | 204,902 | zoning answer, code | [place-1270600-tallahassee.yaml](place-1270600-tallahassee.yaml) |
| Bay County | county | 204,479 | boards | [county-12005-bay-county.yaml](county-12005-bay-county.yaml) |
| Fort Lauderdale | city | 188,677 | zoning answer, code, meeting video | [place-1224000-fort-lauderdale.yaml](place-1224000-fort-lauderdale.yaml) |
| Pembroke Pines | city | 176,714 | zoning answer, code, meeting video | [place-1255775-pembroke-pines.yaml](place-1255775-pembroke-pines.yaml) |
| Martin County | county | 166,272 | zoning answer | [county-12085-martin-county.yaml](county-12085-martin-county.yaml) |
| Hollywood | city | 157,019 | zoning answer, code | [place-1232000-hollywood.yaml](place-1232000-hollywood.yaml) |
| Gainesville | city | 148,671 | zoning answer, code, meeting video | [place-1225175-gainesville.yaml](place-1225175-gainesville.yaml) |
| Palm Bay | city | 148,092 | zoning answer, code, boards, meeting video | [place-1254000-palm-bay.yaml](place-1254000-palm-bay.yaml) |
| Miramar | city | 142,570 | zoning answer, code, meeting video | [place-1245975-miramar.yaml](place-1245975-miramar.yaml) |
| Coral Springs | city | 138,783 | zoning answer, code, boards, agenda page, meeting video | [place-1214400-coral-springs.yaml](place-1214400-coral-springs.yaml) |
| West Palm Beach | city | 127,189 | zoning answer, code, boards, agenda page, meeting video | [place-1276600-west-palm-beach.yaml](place-1276600-west-palm-beach.yaml) |
| Lakeland | city | 125,520 | zoning answer, boards | [place-1238250-lakeland.yaml](place-1238250-lakeland.yaml) |
| Pompano Beach | city | 117,211 | zoning answer, code, meeting video | [place-1258050-pompano-beach.yaml](place-1258050-pompano-beach.yaml) |

### Mapped, but no way to download yet

220 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Miami-Dade County | 2,802,029 | code of ordinances | municode | [county-12086-miami-dade-county.yaml](county-12086-miami-dade-county.yaml) |
| Broward County | 2,013,317 | code of ordinances | municode | [county-12011-broward-county.yaml](county-12011-broward-county.yaml) |
| Palm Beach County | 1,575,726 | code of ordinances, meeting agendas | municode, own site | [county-12099-palm-beach-county.yaml](county-12099-palm-beach-county.yaml) |
| Hillsborough County | 1,574,115 | code of ordinances, meeting agendas | municode, own site | [county-12057-hillsborough-county.yaml](county-12057-hillsborough-county.yaml) |
| Orange County | 1,528,002 | code of ordinances, meeting agendas | municode, own site | [county-12095-orange-county.yaml](county-12095-orange-county.yaml) |
| Jacksonville | 1,017,689 | code of ordinances | municode | [place-1235000-jacksonville.yaml](place-1235000-jacksonville.yaml) |
| Pinellas County | 948,563 | code of ordinances | municode | [county-12103-pinellas-county.yaml](county-12103-pinellas-county.yaml) |
| Lee County | 875,607 | code of ordinances | municode | [county-12071-lee-county.yaml](county-12071-lee-county.yaml) |
| Polk County | 874,790 | code of ordinances | municode | [county-12105-polk-county.yaml](county-12105-polk-county.yaml) |
| Pasco County | 674,516 | code of ordinances | municode | [county-12101-pasco-county.yaml](county-12101-pasco-county.yaml) |
| Brevard County | 663,982 | code of ordinances | municode | [county-12009-brevard-county.yaml](county-12009-brevard-county.yaml) |
| Volusia County | 606,573 | code of ordinances, meeting agendas | municode, own site | [county-12127-volusia-county.yaml](county-12127-volusia-county.yaml) |
| Seminole County | 491,884 | code of ordinances | municode | [county-12117-seminole-county.yaml](county-12117-seminole-county.yaml) |
| Osceola County | 481,718 | code of ordinances, meeting agendas | municode, own site | [county-12097-osceola-county.yaml](county-12097-osceola-county.yaml) |
| Sarasota County | 479,958 | code of ordinances, meeting agendas | municode, own site | [county-12115-sarasota-county.yaml](county-12115-sarasota-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
