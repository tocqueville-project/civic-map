# Mississippi: what is mapped, and what is missing

This folder holds Tocqueville's record of Mississippi: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Mississippi listed in tocqueville/places/data/MS/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| statutes | [official site](https://www.sos.ms.gov/communications-publications/mississippi-law) | HTML (on LexisNexis) | No way written yet. In the way: LexisNexis is blocked by tooling policy — could not verify any code text pages | Not published as a whole code |
| Mississippi Administrative Code | [official site](https://www.sos.ms.gov/communications-publications/administrative-code) | PDF | Already saved by the project's own builder | Yes, 20,243 sections (Secretary of State's Administrative Code part files as saved 17 Oct 2026) |
| Constitution of Mississippi | [official site](https://www.sos.ms.gov/content/documents/ed_pubs/pubs/Mississippi_Constitution.pdf) | not known | Already saved by the project's own builder | Yes, 308 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Mississippi Administrative Bulletin (AdminSearchService) | [official site](https://www.sos.ms.gov/adminsearch/default.aspx?current_page=Bulletin) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.legislature.ms.gov/webcastmenu) |  | No way written yet |
| Joint and interim committees | [recordings](https://www.legislature.ms.gov/webcastmenu) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.legislature.ms.gov/webcastmenu) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Mississippi Public Service Commission (PSC) | [recordings](https://www.youtube.com/@MississippiPSC) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 93 committees: 59 have a recordings page or an example recording mapped, and 59 of those have a known way to download them.

The state's own file is [state-28-mississippi.yaml](state-28-mississippi.yaml).

## Local governments

Mississippi has 381 local governments: 166 towns, 113 cities, 82 counties, 20 villages.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 361 | 19 | 1 | 0 |
| Meeting agendas | 303 | 44 | 3 | 31 |
| Meeting video | 349 | 7 | 19 | 6 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 23 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 11 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 11 | a script can download it |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 11 | the vendor refuses scripts |
| [Facebook](../../VENDORS.md#facebook) | 6 | the vendor refuses scripts |
| [BoardDocs (Diligent)](../../VENDORS.md#boarddocs) | 1 | the vendor refuses scripts |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 1 | a script can download it |
| [Municipal Code Online (CivicPlus code library)](../../VENDORS.md#municipal-code-online) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Harrison County | county | 217,136 | zoning answer, code, boards | [county-28047-harrison-county.yaml](county-28047-harrison-county.yaml) |
| Hinds County | county | 211,888 | zoning answer, boards | [county-28049-hinds-county.yaml](county-28049-hinds-county.yaml) |
| DeSoto County | county | 197,918 | code | [county-28033-desoto-county.yaml](county-28033-desoto-county.yaml) |
| Rankin County | county | 162,181 | zoning answer, code | [county-28121-rankin-county.yaml](county-28121-rankin-county.yaml) |
| Jackson County | county | 147,666 | boards, meeting video | [county-28059-jackson-county.yaml](county-28059-jackson-county.yaml) |
| Jackson | city | 141,196 | zoning answer, code, meeting video | [place-2836000-jackson.yaml](place-2836000-jackson.yaml) |
| Madison County | county | 116,298 | code, boards | [county-28089-madison-county.yaml](county-28089-madison-county.yaml) |
| Lee County | county | 83,731 | code | [county-28081-lee-county.yaml](county-28081-lee-county.yaml) |
| Forrest County | county | 79,034 | code, meeting video | [county-28035-forrest-county.yaml](county-28035-forrest-county.yaml) |
| Gulfport | city | 76,506 | zoning answer, code, meeting video | [place-2829700-gulfport.yaml](place-2829700-gulfport.yaml) |
| Lauderdale County | county | 70,317 | code, agenda page, meeting video | [county-28075-lauderdale-county.yaml](county-28075-lauderdale-county.yaml) |
| Lamar County | county | 67,403 | agenda page | [county-28073-lamar-county.yaml](county-28073-lamar-county.yaml) |
| Jones County | county | 66,496 | code, agenda page, meeting video | [county-28067-jones-county.yaml](county-28067-jones-county.yaml) |
| Lafayette County | county | 59,597 | meeting video | [county-28071-lafayette-county.yaml](county-28071-lafayette-county.yaml) |
| Pearl River County | county | 59,363 | code, meeting video | [county-28109-pearl-river-county.yaml](county-28109-pearl-river-county.yaml) |
| Southaven | city | 57,819 | zoning answer, code, boards, meeting video | [place-2869280-southaven.yaml](place-2869280-southaven.yaml) |
| Lowndes County | county | 57,346 | zoning answer, code, boards | [county-28087-lowndes-county.yaml](county-28087-lowndes-county.yaml) |
| Oktibbeha County | county | 51,896 | code | [county-28105-oktibbeha-county.yaml](county-28105-oktibbeha-county.yaml) |
| Hattiesburg | city | 48,802 | zoning answer | [place-2831020-hattiesburg.yaml](place-2831020-hattiesburg.yaml) |
| Biloxi | city | 48,516 | zoning answer, boards | [place-2806220-biloxi.yaml](place-2806220-biloxi.yaml) |
| Olive Branch | city | 47,563 | zoning answer, code, meeting video | [place-2854040-olive-branch.yaml](place-2854040-olive-branch.yaml) |
| Hancock County | county | 46,873 | code, meeting video | [county-28045-hancock-county.yaml](county-28045-hancock-county.yaml) |
| Warren County | county | 41,759 | code, agenda page, meeting video | [county-28149-warren-county.yaml](county-28149-warren-county.yaml) |
| Washington County | county | 40,446 | code, boards | [county-28151-washington-county.yaml](county-28151-washington-county.yaml) |
| Pike County | county | 38,712 | zoning answer, code, agenda page, meeting video | [county-28113-pike-county.yaml](county-28113-pike-county.yaml) |

### Mapped, but no way to download yet

58 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Harrison County | 217,136 | meeting agendas | own site | [county-28047-harrison-county.yaml](county-28047-harrison-county.yaml) |
| Hinds County | 211,888 | code of ordinances, meeting agendas, meeting video | own site, own site, Lifesize | [county-28049-hinds-county.yaml](county-28049-hinds-county.yaml) |
| DeSoto County | 197,918 | meeting video | Facebook | [county-28033-desoto-county.yaml](county-28033-desoto-county.yaml) |
| Jackson County | 147,666 | code of ordinances | own site | [county-28059-jackson-county.yaml](county-28059-jackson-county.yaml) |
| Madison County | 116,298 | meeting agendas | own site | [county-28089-madison-county.yaml](county-28089-madison-county.yaml) |
| Lee County | 83,731 | meeting agendas, meeting video | own site, Facebook | [county-28081-lee-county.yaml](county-28081-lee-county.yaml) |
| Forrest County | 79,034 | meeting agendas | own site | [county-28035-forrest-county.yaml](county-28035-forrest-county.yaml) |
| Lamar County | 67,403 | code of ordinances, meeting video | own site, Facebook | [county-28073-lamar-county.yaml](county-28073-lamar-county.yaml) |
| Lafayette County | 59,597 | code of ordinances, meeting agendas | own site, own site | [county-28071-lafayette-county.yaml](county-28071-lafayette-county.yaml) |
| Lowndes County | 57,346 | meeting video | Facebook | [county-28087-lowndes-county.yaml](county-28087-lowndes-county.yaml) |
| Hattiesburg | 48,802 | code of ordinances | municode | [place-2831020-hattiesburg.yaml](place-2831020-hattiesburg.yaml) |
| Biloxi | 48,516 | code of ordinances | municode | [place-2806220-biloxi.yaml](place-2806220-biloxi.yaml) |
| Washington County | 40,446 | meeting agendas, meeting video | own site, Facebook | [county-28151-washington-county.yaml](county-28151-washington-county.yaml) |
| Tupelo | 38,087 | code of ordinances, meeting agendas | municode, own site | [place-2874840-tupelo.yaml](place-2874840-tupelo.yaml) |
| Meridian | 33,370 | code of ordinances, meeting agendas | municode, own site | [place-2846640-meridian.yaml](place-2846640-meridian.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
