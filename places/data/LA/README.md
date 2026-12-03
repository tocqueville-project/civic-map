# Louisiana: what is mapped, and what is missing

This folder holds Tocqueville's record of Louisiana: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Louisiana listed in tocqueville/places/data/LA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| statutes | [official site](https://www.legis.la.gov/legis/Laws_Toc.aspx?folder=67&level=Parent) | HTML | No way written yet. In the way: none found (a single 429 error occurred but was from the fetch service, not the site) | No |
| Louisiana Administrative Code | [official site](https://www.doa.la.gov/doa/osr/) | Word (.docx) | Already saved by the project's own builder | Yes, 26,693 sections (Division of Administration's title files as saved 14 Oct 2026) |
| Constitution of Louisiana | [official site](https://senate.la.gov/Documents/LAConstitution.pdf) | not known | Already saved by the project's own builder | Yes, 325 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Louisiana Register (Division of Administration monthly Word file) | [official site](https://www.doa.la.gov/doa/osr/louisiana-register/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://house.louisiana.gov/H_Video/Hse_Video_OnDemand) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://house.louisiana.gov/H_Video/Hse_Video_OnDemand) | legislature website video player | No way written yet |
| Senate | [recordings](https://senate.la.gov/Video_Archive) | legislature website video player | The site offers downloads |
| Louisiana Public Service Commission (LPSC) | [recordings](https://www.youtube.com/@louisianapsc/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 57 committees: 46 have a recordings page or an example recording mapped, and 19 of those have a known way to download them.

The state's own file is [state-22-louisiana.yaml](state-22-louisiana.yaml).

## Local governments

Louisiana has 365 local governments: 127 towns, 107 villages, 68 cities, 60 counties, 3 consolidated governments.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 286 | 78 | 0 | 1 |
| Meeting agendas | 251 | 85 | 10 | 19 |
| Meeting video | 310 | 9 | 43 | 3 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 74 | the vendor refuses scripts |
| [YouTube](../../VENDORS.md#youtube) | 42 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 17 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 6 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 5 | the vendor refuses scripts |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 5 | not worked out yet |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 2 | a script can download it, within limits |
| [Vimeo](../../VENDORS.md#vimeo) | 2 | a script can download it, within limits |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Calcasieu Parish | county | 208,466 | boards | [county-22019-calcasieu-parish.yaml](county-22019-calcasieu-parish.yaml) |
| Shreveport | city | 175,902 | zoning answer | [place-2270000-shreveport.yaml](place-2270000-shreveport.yaml) |
| Tangipahoa Parish | county | 141,346 | code | [county-22105-tangipahoa-parish.yaml](county-22105-tangipahoa-parish.yaml) |
| Ascension Parish | county | 135,105 | zoning answer | [county-22005-ascension-parish.yaml](county-22005-ascension-parish.yaml) |
| Bossier Parish | county | 131,867 | zoning answer, boards | [county-22015-bossier-parish.yaml](county-22015-bossier-parish.yaml) |
| Rapides Parish | county | 125,877 | zoning answer | [county-22079-rapides-parish.yaml](county-22079-rapides-parish.yaml) |
| Lake Charles | city | 82,676 | zoning answer, boards, meeting video | [place-2241155-lake-charles.yaml](place-2241155-lake-charles.yaml) |
| St. Landry Parish | county | 80,765 | meeting video | [county-22097-st-landry-parish.yaml](county-22097-st-landry-parish.yaml) |
| St. George | city | 78,536 | zoning answer, code, boards, agenda page | [place-2267303-st-george.yaml](place-2267303-st-george.yaml) |
| Iberia Parish | county | 66,846 | zoning answer, code | [county-22045-iberia-parish.yaml](county-22045-iberia-parish.yaml) |
| Kenner | city | 65,136 | zoning answer, code | [place-2239475-kenner.yaml](place-2239475-kenner.yaml) |
| Bossier City | city | 63,259 | zoning answer, code, meeting video | [place-2208920-bossier-city.yaml](place-2208920-bossier-city.yaml) |
| Vermilion Parish | county | 57,671 | meeting video | [county-22113-vermilion-parish.yaml](county-22113-vermilion-parish.yaml) |
| Acadia Parish | county | 57,032 | meeting video | [county-22001-acadia-parish.yaml](county-22001-acadia-parish.yaml) |
| St. Charles Parish | county | 50,586 | boards | [county-22089-st-charles-parish.yaml](county-22089-st-charles-parish.yaml) |
| Monroe | city | 46,860 | zoning answer, boards, agenda page, meeting video | [place-2251410-monroe.yaml](place-2251410-monroe.yaml) |
| St. Mary Parish | county | 46,552 | code, boards, meeting video | [county-22101-st-mary-parish.yaml](county-22101-st-mary-parish.yaml) |
| St. Bernard Parish | county | 45,642 | meeting video | [county-22087-st-bernard-parish.yaml](county-22087-st-bernard-parish.yaml) |
| Vernon Parish | county | 45,091 | boards, meeting video | [county-22115-vernon-parish.yaml](county-22115-vernon-parish.yaml) |
| Washington Parish | county | 44,937 | zoning answer, meeting video | [county-22117-washington-parish.yaml](county-22117-washington-parish.yaml) |
| Alexandria | city | 42,938 | zoning answer, boards, meeting video | [place-2200975-alexandria.yaml](place-2200975-alexandria.yaml) |
| Avoyelles Parish | county | 37,941 | meeting video | [county-22009-avoyelles-parish.yaml](county-22009-avoyelles-parish.yaml) |
| Beauregard Parish | county | 36,673 | zoning answer, code | [county-22011-beauregard-parish.yaml](county-22011-beauregard-parish.yaml) |
| Natchitoches Parish | county | 36,089 | zoning answer, boards | [county-22069-natchitoches-parish.yaml](county-22069-natchitoches-parish.yaml) |
| Webster Parish | county | 34,948 | code, agenda page | [county-22119-webster-parish.yaml](county-22119-webster-parish.yaml) |

### Mapped, but no way to download yet

118 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Jefferson Parish | 431,398 | code of ordinances, meeting agendas | municode, own site | [county-22051-jefferson-parish.yaml](county-22051-jefferson-parish.yaml) |
| St. Tammany Parish | 279,108 | code of ordinances, meeting agendas | municode, own site | [county-22103-st-tammany-parish.yaml](county-22103-st-tammany-parish.yaml) |
| Caddo Parish | 224,226 | code of ordinances, meeting agendas | municode, own site | [county-22017-caddo-parish.yaml](county-22017-caddo-parish.yaml) |
| Baton Rouge | 222,795 | code of ordinances | municode | [place-2205000-baton-rouge.yaml](place-2205000-baton-rouge.yaml) |
| Calcasieu Parish | 208,466 | code of ordinances | own site | [county-22019-calcasieu-parish.yaml](county-22019-calcasieu-parish.yaml) |
| Shreveport | 175,902 | code of ordinances | municode | [place-2270000-shreveport.yaml](place-2270000-shreveport.yaml) |
| Ouachita Parish | 158,542 | code of ordinances, meeting agendas, meeting video | municode, own site, county website (oppj.org) | [county-22073-ouachita-parish.yaml](county-22073-ouachita-parish.yaml) |
| Livingston Parish | 155,036 | code of ordinances, meeting agendas | municode, own site | [county-22063-livingston-parish.yaml](county-22063-livingston-parish.yaml) |
| Tangipahoa Parish | 141,346 | meeting agendas | Municode Meetings | [county-22105-tangipahoa-parish.yaml](county-22105-tangipahoa-parish.yaml) |
| Ascension Parish | 135,105 | code of ordinances | municode | [county-22005-ascension-parish.yaml](county-22005-ascension-parish.yaml) |
| Bossier Parish | 131,867 | code of ordinances, meeting agendas | municode, own site | [county-22015-bossier-parish.yaml](county-22015-bossier-parish.yaml) |
| Rapides Parish | 125,877 | code of ordinances, meeting agendas | municode, own site | [county-22079-rapides-parish.yaml](county-22079-rapides-parish.yaml) |
| Lafayette | 123,311 | code of ordinances, meeting agendas, meeting video | municode, own site, county website (www.aocinc.org) | [place-2240735-lafayette.yaml](place-2240735-lafayette.yaml) |
| Lafourche Parish | 95,505 | code of ordinances, meeting agendas | municode, Municode Meetings | [county-22057-lafourche-parish.yaml](county-22057-lafourche-parish.yaml) |
| Lake Charles | 82,676 | code of ordinances | municode | [place-2241155-lake-charles.yaml](place-2241155-lake-charles.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
