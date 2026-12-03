# New Mexico: what is mapped, and what is missing

This folder holds Tocqueville's record of New Mexico: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for New Mexico listed in tocqueville/places/data/NM/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| New Mexico Statutes Annotated 1978 (unannotated) | [official site](https://nmonesource.com/) | HTML | Already saved by the project's own builder | Yes, 29,925 sections (Compilation Commission's unannotated chapter PDFs as saved 16 Oct 2026) |
| New Mexico Administrative Code | [official site](https://www.srca.nm.gov/nmac-home/) | HTML | Already saved by the project's own builder | Yes, 45,194 sections (New Mexico Administrative Code part files as the State Records Center served them on 23 Oct 2026) |
| Constitution of New Mexico | [official site](https://www.sos.nm.gov/wp-content/uploads/2025/01/NM_Constitution_-2025-for-SOS.pdf) | not known | Already saved by the project's own builder | Yes, 261 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| New Mexico Register (State Records Center and Archives) | [official site](https://www.srca.nm.gov/nmac-home/new-mexico-register/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.nmlegis.gov/webcast/) | legislature website video player | No way written yet |
| Joint and interim committees | [recordings](https://www.nmlegis.gov/webcast/) | legislature website video player | No way written yet |
| Senate | [recordings](https://www.nmlegis.gov/webcast/) | legislature website video player | No way written yet |
| New Mexico Public Regulation Commission | [recordings](https://prc.nm.gov/public-hearings/) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 44 committees: 43 have a recordings page or an example recording mapped, and 0 of those have a known way to download them.

The state's own file is [state-35-new-mexico.yaml](state-35-new-mexico.yaml).

## Local governments

New Mexico has 138 local governments: 48 villages, 37 cities, 33 counties, 20 towns.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 103 | 23 | 12 | 0 |
| Meeting agendas | 68 | 34 | 5 | 31 |
| Meeting video | 99 | 5 | 28 | 6 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 28 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 15 | a script can download it |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 12 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 6 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 5 | a script can download it |
| [Facebook](../../VENDORS.md#facebook) | 4 | the vendor refuses scripts |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 4 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 3 | a script can download it, within limits |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 2 | not worked out yet |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 2 | a script can download it |
| [SuiteOne Media](../../VENDORS.md#suiteone) | 2 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 1 | a script can download it |
| [Code Publishing Company](../../VENDORS.md#code-publishing) | 1 | the vendor refuses scripts |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Albuquerque | city | 556,588 | zoning answer, code | [place-3502000-albuquerque.yaml](place-3502000-albuquerque.yaml) |
| San Juan County | county | 120,340 | boards | [county-35045-san-juan-county.yaml](county-35045-san-juan-county.yaml) |
| Las Cruces | city | 116,978 | zoning answer, code, boards | [place-3539380-las-cruces.yaml](place-3539380-las-cruces.yaml) |
| Rio Rancho | city | 114,419 | zoning answer, boards, agenda page, meeting video | [place-3563460-rio-rancho.yaml](place-3563460-rio-rancho.yaml) |
| Santa Fe | city | 89,837 | zoning answer | [place-3570500-santa-fe.yaml](place-3570500-santa-fe.yaml) |
| Lea County | county | 74,749 | code | [county-35025-lea-county.yaml](county-35025-lea-county.yaml) |
| McKinley County | county | 68,119 | code | [county-35031-mckinley-county.yaml](county-35031-mckinley-county.yaml) |
| Roswell | city | 46,878 | zoning answer, code | [place-3564930-roswell.yaml](place-3564930-roswell.yaml) |
| Curry County | county | 46,655 | code | [county-35009-curry-county.yaml](county-35009-curry-county.yaml) |
| Farmington | city | 46,055 | zoning answer, code, meeting video | [place-3525800-farmington.yaml](place-3525800-farmington.yaml) |
| Hobbs | city | 40,863 | zoning answer, meeting video | [place-3532520-hobbs.yaml](place-3532520-hobbs.yaml) |
| Rio Arriba County | county | 39,832 | boards | [county-35039-rio-arriba-county.yaml](county-35039-rio-arriba-county.yaml) |
| Clovis | city | 37,127 | zoning answer, code | [place-3516420-clovis.yaml](place-3516420-clovis.yaml) |
| Taos County | county | 34,564 | boards | [county-35055-taos-county.yaml](county-35055-taos-county.yaml) |
| Carlsbad | city | 32,524 | zoning answer, code, meeting video | [place-3512150-carlsbad.yaml](place-3512150-carlsbad.yaml) |
| Alamogordo | city | 31,906 | zoning answer, code, boards | [place-3501780-alamogordo.yaml](place-3501780-alamogordo.yaml) |
| Cibola County | county | 26,807 | code, meeting video | [county-35006-cibola-county.yaml](county-35006-cibola-county.yaml) |
| San Miguel County | county | 26,260 | zoning answer, code, boards | [county-35047-san-miguel-county.yaml](county-35047-san-miguel-county.yaml) |
| Luna County | county | 25,407 | code, boards | [county-35029-luna-county.yaml](county-35029-luna-county.yaml) |
| Los Lunas | village | 20,572 | zoning answer, boards, meeting video | [place-3543370-los-lunas.yaml](place-3543370-los-lunas.yaml) |
| Gallup | city | 19,969 | zoning answer, code, meeting video | [place-3528460-gallup.yaml](place-3528460-gallup.yaml) |
| Lincoln County | county | 19,844 | zoning answer, meeting video | [county-35027-lincoln-county.yaml](county-35027-lincoln-county.yaml) |
| Roosevelt County | county | 18,615 | code, boards | [county-35041-roosevelt-county.yaml](county-35041-roosevelt-county.yaml) |
| Sunland Park | city | 18,268 | zoning answer, code, boards | [place-3575640-sunland-park.yaml](place-3575640-sunland-park.yaml) |
| Deming | city | 14,944 | zoning answer, meeting video | [place-3520270-deming.yaml](place-3520270-deming.yaml) |

### Mapped, but no way to download yet

47 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Bernalillo County | 667,601 | code of ordinances, meeting agendas | municode, IQM2 (Granicus) | [county-35001-bernalillo-county.yaml](county-35001-bernalillo-county.yaml) |
| Sandoval County | 159,565 | code of ordinances, meeting agendas | municode, Granicus (Swagit) | [county-35043-sandoval-county.yaml](county-35043-sandoval-county.yaml) |
| Santa Fe County | 156,907 | meeting agendas | Diligent Community | [county-35049-santa-fe-county.yaml](county-35049-santa-fe-county.yaml) |
| San Juan County | 120,340 | code of ordinances, meeting agendas | own site, own site | [county-35045-san-juan-county.yaml](county-35045-san-juan-county.yaml) |
| Las Cruces | 116,978 | meeting agendas | own site | [place-3539380-las-cruces.yaml](place-3539380-las-cruces.yaml) |
| Santa Fe | 89,837 | code of ordinances | municode | [place-3570500-santa-fe.yaml](place-3570500-santa-fe.yaml) |
| Valencia County | 82,013 | code of ordinances | american legal | [county-35061-valencia-county.yaml](county-35061-valencia-county.yaml) |
| McKinley County | 68,119 | meeting video | Facebook | [county-35031-mckinley-county.yaml](county-35031-mckinley-county.yaml) |
| Chaves County | 63,364 | code of ordinances, meeting agendas | own site, own site | [county-35005-chaves-county.yaml](county-35005-chaves-county.yaml) |
| Eddy County | 62,509 | code of ordinances | own site | [county-35015-eddy-county.yaml](county-35015-eddy-county.yaml) |
| Curry County | 46,655 | meeting agendas, meeting video | own site, IQM2 | [county-35009-curry-county.yaml](county-35009-curry-county.yaml) |
| Hobbs | 40,863 | code of ordinances | municode | [place-3532520-hobbs.yaml](place-3532520-hobbs.yaml) |
| Rio Arriba County | 39,832 | code of ordinances, meeting agendas, meeting video | own site, own site, Facebook | [county-35039-rio-arriba-county.yaml](county-35039-rio-arriba-county.yaml) |
| Taos County | 34,564 | code of ordinances | own site | [county-35055-taos-county.yaml](county-35055-taos-county.yaml) |
| Alamogordo | 31,906 | meeting agendas | own site | [place-3501780-alamogordo.yaml](place-3501780-alamogordo.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
