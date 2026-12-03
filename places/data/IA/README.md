# Iowa: what is mapped, and what is missing

This folder holds Tocqueville's record of Iowa: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Iowa listed in tocqueville/places/data/IA/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Code of Iowa | [official site](https://www.legis.iowa.gov/law/iowaCode) | PDF | Already saved by the project's own builder | Yes, 26,841 sections (Code of Iowa 2026: acts effective January 1, 2026, or earlier, through the 2025 regular session) |
| Iowa Administrative Code | [official site](https://www.legis.iowa.gov/law/administrativeRules) | PDF (RTF per chapter also) | Already saved by the project's own builder | Yes, 20,175 sections (Legislature's agency PDFs as saved 14 Oct 2026 (each page dated in its head, 'IAC 7/8/26')) |
| Constitution of Iowa | [official site](https://www.legis.iowa.gov/docs/publications/ICP/1518288.pdf) | not known | Already saved by the project's own builder | Yes, 184 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Iowa Administrative Bulletin (Legislature) and rule-change email subscriptions | [official site](https://www.legis.iowa.gov/law/administrativeRules/bulletinSupplementListings) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.legis.iowa.gov/committees/meetings/meetingsListChamber?chamber=H&bDate=02%2F05%2F2025&eDate=02%2F05%2F2025) | YouTube | The site offers downloads |
| Joint and interim committees | [recordings](https://www.legis.iowa.gov/committees/meetings/meetingsListChamber?chamber=H&bDate=02%2F05%2F2025&eDate=02%2F05%2F2025) | Sliq or Harmony | The site offers downloads |
| Senate | [recordings](https://www.legis.iowa.gov/committees/meetings/meetingsListChamber?chamber=S&bDate=02/21/2024&eDate=02/21/2024&meetingID=38504) | YouTube | The site offers downloads |
| Iowa Utilities Commission (IUC), shown on rules.iowa.gov as the Utilities Division, agency 199 | [recordings](https://iub.iowa.gov/commission-activity/public-meeting-documents) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 55 committees: 19 have a recordings page or an example recording mapped, and 19 of those have a known way to download them.

The state's own file is [state-19-iowa.yaml](state-19-iowa.yaml).

## Local governments

Iowa has 1,038 local governments: 939 cities, 99 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 951 | 85 | 2 | 0 |
| Meeting agendas | 733 | 214 | 13 | 78 |
| Meeting video | 940 | 6 | 85 | 7 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 92 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 44 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 40 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 12 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 10 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 2 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Polk County | county | 516,546 | zoning answer, code | [county-19153-polk-county.yaml](county-19153-polk-county.yaml) |
| Des Moines | city | 212,086 | zoning answer | [place-1921000-des-moines.yaml](place-1921000-des-moines.yaml) |
| Scott County | county | 175,259 | zoning answer, code | [county-19163-scott-county.yaml](county-19163-scott-county.yaml) |
| Johnson County | county | 160,044 | code | [county-19103-johnson-county.yaml](county-19103-johnson-county.yaml) |
| Cedar Rapids | city | 137,935 | zoning answer, code, boards, meeting video | [place-1912000-cedar-rapids.yaml](place-1912000-cedar-rapids.yaml) |
| Woodbury County | county | 106,649 | code | [county-19193-woodbury-county.yaml](county-19193-woodbury-county.yaml) |
| Story County | county | 101,291 | zoning answer, code | [county-19169-story-county.yaml](county-19169-story-county.yaml) |
| Davenport | city | 100,358 | zoning answer, meeting video | [place-1919000-davenport.yaml](place-1919000-davenport.yaml) |
| Dubuque County | county | 99,381 | zoning answer, code | [county-19061-dubuque-county.yaml](county-19061-dubuque-county.yaml) |
| Pottawattamie County | county | 92,996 | zoning answer, code | [county-19155-pottawattamie-county.yaml](county-19155-pottawattamie-county.yaml) |
| Sioux City | city | 86,356 | zoning answer, code, meeting video | [place-1973335-sioux-city.yaml](place-1973335-sioux-city.yaml) |
| Ankeny | city | 77,833 | zoning answer, code, boards | [place-1902305-ankeny.yaml](place-1902305-ankeny.yaml) |
| Iowa City | city | 76,229 | zoning answer, code, boards, agenda page, meeting video | [place-1938595-iowa-city.yaml](place-1938595-iowa-city.yaml) |
| West Des Moines | city | 74,224 | zoning answer, code, boards, agenda page, meeting video | [place-1983910-west-des-moines.yaml](place-1983910-west-des-moines.yaml) |
| Ames | city | 68,220 | zoning answer, boards | [place-1901855-ames.yaml](place-1901855-ames.yaml) |
| Waterloo | city | 66,919 | zoning answer, code | [place-1982425-waterloo.yaml](place-1982425-waterloo.yaml) |
| Council Bluffs | city | 62,680 | zoning answer, code, boards, meeting video | [place-1916860-council-bluffs.yaml](place-1916860-council-bluffs.yaml) |
| Dubuque | city | 59,148 | zoning answer, boards | [place-1922395-dubuque.yaml](place-1922395-dubuque.yaml) |
| Urbandale | city | 48,570 | zoning answer, boards | [place-1979950-urbandale.yaml](place-1979950-urbandale.yaml) |
| Clinton County | county | 46,002 | code | [county-19045-clinton-county.yaml](county-19045-clinton-county.yaml) |
| Marion | city | 42,732 | zoning answer, boards, agenda page, meeting video | [place-1949485-marion.yaml](place-1949485-marion.yaml) |
| Cerro Gordo County | county | 42,372 | code | [county-19033-cerro-gordo-county.yaml](county-19033-cerro-gordo-county.yaml) |
| Muscatine County | county | 41,853 | zoning answer, code, boards | [county-19139-muscatine-county.yaml](county-19139-muscatine-county.yaml) |
| Cedar Falls | city | 41,240 | zoning answer, boards, meeting video | [place-1911755-cedar-falls.yaml](place-1911755-cedar-falls.yaml) |
| Bettendorf | city | 40,710 | zoning answer, boards | [place-1906355-bettendorf.yaml](place-1906355-bettendorf.yaml) |

### Mapped, but no way to download yet

250 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Linn County | 232,028 | code of ordinances | municode | [county-19113-linn-county.yaml](county-19113-linn-county.yaml) |
| Des Moines | 212,086 | code of ordinances | municode | [place-1921000-des-moines.yaml](place-1921000-des-moines.yaml) |
| Scott County | 175,259 | meeting agendas, meeting video | own site, county website (www.scottcountyiowa.gov) | [county-19163-scott-county.yaml](county-19163-scott-county.yaml) |
| Cedar Rapids | 137,935 | meeting agendas | own site | [place-1912000-cedar-rapids.yaml](place-1912000-cedar-rapids.yaml) |
| Black Hawk County | 131,532 | code of ordinances | own site | [county-19013-black-hawk-county.yaml](county-19013-black-hawk-county.yaml) |
| Dallas County | 118,457 | code of ordinances | own site | [county-19049-dallas-county.yaml](county-19049-dallas-county.yaml) |
| Woodbury County | 106,649 | meeting agendas | own site | [county-19193-woodbury-county.yaml](county-19193-woodbury-county.yaml) |
| Pottawattamie County | 92,996 | meeting agendas | own site | [county-19155-pottawattamie-county.yaml](county-19155-pottawattamie-county.yaml) |
| Ankeny | 77,833 | meeting agendas | own site | [place-1902305-ankeny.yaml](place-1902305-ankeny.yaml) |
| Ames | 68,220 | code of ordinances, meeting agendas | american legal, own site | [place-1901855-ames.yaml](place-1901855-ames.yaml) |
| Council Bluffs | 62,680 | meeting agendas | own site | [place-1916860-council-bluffs.yaml](place-1916860-council-bluffs.yaml) |
| Dubuque | 59,148 | code of ordinances | american legal | [place-1922395-dubuque.yaml](place-1922395-dubuque.yaml) |
| Warren County | 57,331 | code of ordinances, meeting agendas | own site, own site | [county-19181-warren-county.yaml](county-19181-warren-county.yaml) |
| Urbandale | 48,570 | code of ordinances | american legal | [place-1979950-urbandale.yaml](place-1979950-urbandale.yaml) |
| Clinton County | 46,002 | meeting agendas, meeting video | own site, SharePoint or Teams | [county-19045-clinton-county.yaml](county-19045-clinton-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
