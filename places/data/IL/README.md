# Illinois: what is mapped, and what is missing

This folder holds Tocqueville's record of Illinois: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Illinois listed in tocqueville/places/data/IL/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Illinois Compiled Statutes | [official site](https://www.ilga.gov/Legislation/ILCS/Chapters) | HTML | Already saved by the project's own builder | Yes, 73,481 sections (General Assembly's ILCS database as saved 16 Oct 2026) |
| Illinois Administrative Code | [official site](https://ilga.gov/commission/jcar/admincode/) | HTML | Already saved by the project's own builder | Yes, 55,016 sections (Illinois Administrative Code as the Joint Committee on Administrative Rules served it on 23 Oct 2026) |
| Constitution of Illinois | [official site](https://lrb.ilga.gov/Commission/lrb/conent.htm) | not known | Already saved by the project's own builder | Yes, 145 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.ilga.gov/House/AudioVideo) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://www.ilga.gov/House/AudioVideo) | legislature website video player | No way written yet |
| Senate | [recordings](https://www.ilga.gov/Senate/AudioVideo) | legislature website video player | No way written yet |
| Illinois Commerce Commission (ICC) | not mapped | other |  |

The file lists 82 committees: 0 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-17-illinois.yaml](state-17-illinois.yaml).

## Local governments

Illinois has 2,821 local governments: 1,425 townships, 980 villages, 300 cities, 102 counties, 14 towns.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 2,546 | 232 | 43 | 0 |
| Meeting agendas | 2,386 | 258 | 47 | 130 |
| Meeting video | 2,626 | 3 | 147 | 45 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 184 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 121 | the vendor refuses scripts |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 107 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 89 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 39 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 27 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 10 | a script can download it |
| [Vimeo](../../VENDORS.md#vimeo) | 5 | a script can download it, within limits |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 5 | a script can download it, within limits |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 4 | a script can download it |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 3 | the vendor refuses scripts |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 3 | not worked out yet |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 2 | not worked out yet |
| [eSCRIBE](../../VENDORS.md#escribe) | 1 | a script can download it |
| [PrimeGov](../../VENDORS.md#primegov) | 1 | the vendor asks scripts to stay away |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Chicago | city | 2,731,585 | zoning answer | [place-1714000-chicago.yaml](place-1714000-chicago.yaml) |
| Lake County | county | 719,339 | zoning answer, code | [county-17097-lake-county.yaml](county-17097-lake-county.yaml) |
| Will County | county | 712,253 | zoning answer | [county-17197-will-county.yaml](county-17197-will-county.yaml) |
| Kane County | county | 525,757 | zoning answer | [county-17089-kane-county.yaml](county-17089-kane-county.yaml) |
| McHenry County | county | 317,751 | zoning answer, code | [county-17111-mchenry-county.yaml](county-17111-mchenry-county.yaml) |
| Winnebago County | county | 283,674 | boards, agenda page | [county-17201-winnebago-county.yaml](county-17201-winnebago-county.yaml) |
| Madison County | county | 263,110 | zoning answer, meeting video | [county-17119-madison-county.yaml](county-17119-madison-county.yaml) |
| St. Clair County | county | 250,708 | zoning answer, code, boards, agenda page, meeting video | [county-17163-st-clair-county.yaml](county-17163-st-clair-county.yaml) |
| Champaign County | county | 209,972 | zoning answer, code, boards | [county-17019-champaign-county.yaml](county-17019-champaign-county.yaml) |
| Aurora | city | 181,505 | zoning answer, boards | [place-1703012-aurora.yaml](place-1703012-aurora.yaml) |
| Peoria County | county | 178,553 | zoning answer | [county-17143-peoria-county.yaml](county-17143-peoria-county.yaml) |
| Rockford Township | township | 168,961 | zoning answer, code, boards, agenda page, meeting video | [cousub-1720165013-rockford-township.yaml](cousub-1720165013-rockford-township.yaml) |
| Wheeling Township | township | 154,050 | zoning answer, code, boards, agenda page, meeting video | [cousub-1703181100-wheeling-township.yaml](cousub-1703181100-wheeling-township.yaml) |
| Naperville | city | 153,114 | zoning answer, code, boards, agenda page | [place-1751622-naperville.yaml](place-1751622-naperville.yaml) |
| Thornton Township | township | 152,667 | zoning answer, code, boards, agenda page, meeting video | [cousub-1703175198-thornton-township.yaml](cousub-1703175198-thornton-township.yaml) |
| Joliet | city | 152,241 | zoning answer, code, boards, agenda page | [place-1738570-joliet.yaml](place-1738570-joliet.yaml) |
| Downers Grove Township | township | 149,599 | zoning answer, code, boards, agenda page | [cousub-1704320604-downers-grove-township.yaml](cousub-1704320604-downers-grove-township.yaml) |
| Worth Township | township | 148,514 | zoning answer, code, boards, meeting video | [cousub-1703183531-worth-township.yaml](cousub-1703183531-worth-township.yaml) |
| Rockford | city | 147,384 | zoning answer, code, boards, agenda page, meeting video | [place-1765000-rockford.yaml](place-1765000-rockford.yaml) |
| Proviso Township | township | 147,144 | zoning answer, code, boards, agenda page, meeting video | [cousub-1703162133-proviso-township.yaml](cousub-1703162133-proviso-township.yaml) |
| Kendall County | county | 145,470 | zoning answer | [county-17093-kendall-county.yaml](county-17093-kendall-county.yaml) |
| Rock Island County | county | 141,869 | zoning answer, code, meeting video | [county-17161-rock-island-county.yaml](county-17161-rock-island-county.yaml) |
| Maine Township | township | 136,611 | zoning answer, code, boards, agenda page | [cousub-1703146162-maine-township.yaml](cousub-1703146162-maine-township.yaml) |
| Schaumburg Township | township | 131,411 | zoning answer, code, boards, meeting video | [cousub-1703168016-schaumburg-township.yaml](cousub-1703168016-schaumburg-township.yaml) |
| Tazewell County | county | 130,049 | zoning answer, code, boards | [county-17179-tazewell-county.yaml](county-17179-tazewell-county.yaml) |

### Mapped, but no way to download yet

401 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Cook County | 5,194,625 | code of ordinances | municode | [county-17031-cook-county.yaml](county-17031-cook-county.yaml) |
| Chicago | 2,731,585 | code of ordinances | american legal | [place-1714000-chicago.yaml](place-1714000-chicago.yaml) |
| DuPage County | 934,298 | code of ordinances | municode | [county-17043-dupage-county.yaml](county-17043-dupage-county.yaml) |
| Will County | 712,253 | code of ordinances | american legal | [county-17197-will-county.yaml](county-17197-will-county.yaml) |
| Kane County | 525,757 | code of ordinances | american legal | [county-17089-kane-county.yaml](county-17089-kane-county.yaml) |
| Winnebago County | 283,674 | code of ordinances | municode | [county-17201-winnebago-county.yaml](county-17201-winnebago-county.yaml) |
| Madison County | 263,110 | code of ordinances | american legal | [county-17119-madison-county.yaml](county-17119-madison-county.yaml) |
| Champaign County | 209,972 | meeting agendas | own site | [county-17019-champaign-county.yaml](county-17019-champaign-county.yaml) |
| Sangamon County | 194,170 | code of ordinances, meeting agendas | municode, own site | [county-17167-sangamon-county.yaml](county-17167-sangamon-county.yaml) |
| Aurora | 181,505 | code of ordinances | municode | [place-1703012-aurora.yaml](place-1703012-aurora.yaml) |
| Peoria County | 178,553 | code of ordinances | municode | [county-17143-peoria-county.yaml](county-17143-peoria-county.yaml) |
| Worth Township | 148,514 | meeting agendas | own site | [cousub-1703183531-worth-township.yaml](cousub-1703183531-worth-township.yaml) |
| Kendall County | 145,470 | code of ordinances, meeting agendas | municode, own site | [county-17093-kendall-county.yaml](county-17093-kendall-county.yaml) |
| Schaumburg Township | 131,411 | meeting agendas | own site | [cousub-1703168016-schaumburg-township.yaml](cousub-1703168016-schaumburg-township.yaml) |
| Tazewell County | 130,049 | meeting agendas | own site | [county-17179-tazewell-county.yaml](county-17179-tazewell-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
