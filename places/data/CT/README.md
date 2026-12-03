# Connecticut: what is mapped, and what is missing

This folder holds Tocqueville's record of Connecticut: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Connecticut listed in tocqueville/places/data/CT/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| General Statutes of Connecticut | [official site](https://www.cga.ct.gov/current/pub/titles.htm) | HTML | Already saved by the project's own builder | Yes, 30,318 sections (General Statutes of Connecticut, revised to January 1, 2026) |
| Regulations of Connecticut State Agencies | [official site](https://eregulations.ct.gov/) | HTML (JS-rendered app) | Already saved by the project's own builder | Yes, 19,491 sections (Regulations of Connecticut State Agencies as the eRegulations System served them on 23 Oct 2026) |
| Constitution of Connecticut | [official site](https://portal.ct.gov/sots/register-manual/section-i/constitution-of-the-state-of-connecticut) | not known | Already saved by the project's own builder | Yes, 140 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| CT eRegulations System (Secretary of the State) JSON lists | [official site](https://eregulations.ct.gov/eRegsPortal/Browse/ProposedRegulations) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.youtube.com/@cga-appropriationscommitte4722) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.youtube.com/@cga-appropriationscommitte4722) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/@cga-appropriationscommitte4722) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Public Utilities Regulatory Authority (PURA), within DEEP | [recordings](https://www.youtube.com/@ConnecticutPURA/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 27 committees: 25 have a recordings page or an example recording mapped, and 25 of those have a known way to download them.

The state's own file is [state-09-connecticut.yaml](state-09-connecticut.yaml).

## Local governments

Connecticut has 179 local governments: 149 towns, 20 cities, 10 boroughs.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 83 | 7 | 89 | 0 |
| Meeting agendas | 73 | 36 | 18 | 52 |
| Meeting video | 139 | 0 | 36 | 4 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 89 | a script can download it |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 58 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 40 | a script can download it, within limits |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 8 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 7 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Bridgeport | city | 152,273 | zoning answer, code | [place-0908000-bridgeport.yaml](place-0908000-bridgeport.yaml) |
| Stamford | city | 139,535 | zoning answer, code, boards, meeting video | [place-0973000-stamford.yaml](place-0973000-stamford.yaml) |
| New Haven | city | 138,774 | zoning answer, code, boards, agenda page, meeting video | [place-0952000-new-haven.yaml](place-0952000-new-haven.yaml) |
| Hartford | city | 121,981 | zoning answer, code, boards, meeting video | [place-0937000-hartford.yaml](place-0937000-hartford.yaml) |
| Waterbury | city | 115,771 | zoning answer, code, boards, meeting video | [place-0980000-waterbury.yaml](place-0980000-waterbury.yaml) |
| Norwalk | city | 94,508 | zoning answer, boards | [place-0955990-norwalk.yaml](place-0955990-norwalk.yaml) |
| Danbury | city | 89,033 | zoning answer, code | [place-0918430-danbury.yaml](place-0918430-danbury.yaml) |
| New Britain | city | 76,286 | zoning answer, boards, meeting video | [place-0950370-new-britain.yaml](place-0950370-new-britain.yaml) |
| Town of Fairfield | town | 66,262 | zoning answer, boards, agenda page | [cousub-0912026620-town-of-fairfield.yaml](cousub-0912026620-town-of-fairfield.yaml) |
| Town of Greenwich | town | 64,801 | zoning answer, code, boards, meeting video | [cousub-0919033620-town-of-greenwich.yaml](cousub-0919033620-town-of-greenwich.yaml) |
| Town of West Hartford | town | 64,242 | zoning answer, meeting video | [cousub-0911082590-town-of-west-hartford.yaml](cousub-0911082590-town-of-west-hartford.yaml) |
| Bristol | city | 62,341 | zoning answer, code, meeting video | [place-0908420-bristol.yaml](place-0908420-bristol.yaml) |
| Town of Hamden | town | 61,824 | zoning answer, code, boards, meeting video | [cousub-0917035650-town-of-hamden.yaml](cousub-0917035650-town-of-hamden.yaml) |
| Meriden | city | 60,810 | zoning answer, boards, meeting video | [place-0946450-meriden.yaml](place-0946450-meriden.yaml) |
| Town of Manchester | town | 59,773 | zoning answer, boards, meeting video | [cousub-0911044700-town-of-manchester.yaml](cousub-0911044700-town-of-manchester.yaml) |
| West Haven | city | 55,351 | zoning answer | [place-0982800-west-haven.yaml](place-0982800-west-haven.yaml) |
| Town of Stratford | town | 53,908 | zoning answer, boards | [cousub-0912074190-town-of-stratford.yaml](cousub-0912074190-town-of-stratford.yaml) |
| Milford | city | 51,215 | zoning answer, meeting video | [place-0947515-milford.yaml](place-0947515-milford.yaml) |
| Town of East Hartford | town | 50,968 | zoning answer, code, boards, meeting video | [cousub-0911022630-town-of-east-hartford.yaml](cousub-0911022630-town-of-east-hartford.yaml) |
| Middletown | city | 48,439 | zoning answer, meeting video | [place-0947290-middletown.yaml](place-0947290-middletown.yaml) |
| Town of Wallingford | town | 44,406 | zoning answer, boards, meeting video | [cousub-0917078740-town-of-wallingford.yaml](cousub-0917078740-town-of-wallingford.yaml) |
| Town of Southington | town | 44,242 | zoning answer, boards, agenda page | [cousub-0911070550-town-of-southington.yaml](cousub-0911070550-town-of-southington.yaml) |
| Shelton | city | 42,880 | zoning answer, code, boards, agenda page, meeting video | [place-0968100-shelton.yaml](place-0968100-shelton.yaml) |
| Town of Enfield | town | 41,142 | zoning answer, code, meeting video | [cousub-0911025990-town-of-enfield.yaml](cousub-0911025990-town-of-enfield.yaml) |
| Norwich | city | 40,001 | zoning answer | [place-0956200-norwich.yaml](place-0956200-norwich.yaml) |

### Mapped, but no way to download yet

41 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Stamford | 139,535 | meeting agendas | own site | [place-0973000-stamford.yaml](place-0973000-stamford.yaml) |
| Hartford | 121,981 | meeting agendas | own site | [place-0937000-hartford.yaml](place-0937000-hartford.yaml) |
| Waterbury | 115,771 | meeting agendas | own site | [place-0980000-waterbury.yaml](place-0980000-waterbury.yaml) |
| New Britain | 76,286 | code of ordinances, meeting agendas | municode, own site | [place-0950370-new-britain.yaml](place-0950370-new-britain.yaml) |
| Meriden | 60,810 | meeting agendas | own site | [place-0946450-meriden.yaml](place-0946450-meriden.yaml) |
| Town of Manchester | 59,773 | meeting agendas | own site | [cousub-0911044700-town-of-manchester.yaml](cousub-0911044700-town-of-manchester.yaml) |
| Town of Stratford | 53,908 | meeting agendas | own site | [cousub-0912074190-town-of-stratford.yaml](cousub-0912074190-town-of-stratford.yaml) |
| Town of East Hartford | 50,968 | meeting agendas | own site | [cousub-0911022630-town-of-east-hartford.yaml](cousub-0911022630-town-of-east-hartford.yaml) |
| Town of Wallingford | 44,406 | meeting agendas | own site | [cousub-0917078740-town-of-wallingford.yaml](cousub-0917078740-town-of-wallingford.yaml) |
| Norwich | 40,001 | code of ordinances | municode | [place-0956200-norwich.yaml](place-0956200-norwich.yaml) |
| Naugatuck | 32,230 | meeting agendas | own site | [place-0949880-naugatuck.yaml](place-0949880-naugatuck.yaml) |
| Town of Newtown | 28,183 | meeting agendas | own site | [cousub-0919052980-town-of-newtown.yaml](cousub-0919052980-town-of-newtown.yaml) |
| New London | 28,003 | meeting agendas | own site | [place-0952280-new-london.yaml](place-0952280-new-london.yaml) |
| Town of Ridgefield | 25,373 | meeting agendas | own site | [cousub-0919063970-town-of-ridgefield.yaml](cousub-0919063970-town-of-ridgefield.yaml) |
| Town of Darien | 22,583 | code of ordinances | municode | [cousub-0919018850-town-of-darien.yaml](cousub-0919018850-town-of-darien.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
