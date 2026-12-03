# South Carolina: what is mapped, and what is missing

This folder holds Tocqueville's record of South Carolina: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for South Carolina listed in tocqueville/places/data/SC/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| South Carolina Code of Laws | [official site](https://www.scstatehouse.gov/code/statmast.php) | HTML (+Word) | Already saved by the project's own builder | Yes, 31,531 sections (Legislative Services Agency chapter pages as saved 14 Oct 2026) |
| South Carolina Code of Regulations | [official site](https://www.scstatehouse.gov/coderegs/statmast.php) | PDF/Word | Already saved by the project's own builder | Yes, 6,939 sections (Legislative Services Agency's Code of Regulations chapter files as saved 14 Oct 2026) |
| Constitution of South Carolina | [official site](https://www.scstatehouse.gov/scconstitution/SCConstitution.pdf) | not known | Already saved by the project's own builder | Yes, 213 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| South Carolina State Register (Legislative Council monthly PDF) | [official site](https://www.scstatehouse.gov/state_register.php) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.scstatehouse.gov/CommitteeInfo/HouseRegulationsAndAdministrativeProceduresCommittee) | state public affairs TV channel | The site offers downloads |
| Joint and interim committees | [recordings](https://www.scstatehouse.gov/meetings.php?chamber=B) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Senate | [recordings](https://www.scstatehouse.gov/meetings.php?chamber=S) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |
| Public Service Commission of South Carolina (PSC) | [recordings](https://www.scetv.org/live/public-service-commission) | state public affairs TV channel | [State public affairs TV channels guide](../../VENDORS.md#state-public-affairs-tv): not worked out yet |

The file lists 28 committees: 23 have a recordings page or an example recording mapped, and 10 of those have a known way to download them.

The state's own file is [state-45-south-carolina.yaml](state-45-south-carolina.yaml).

## Local governments

South Carolina has 317 local governments: 202 towns, 69 cities, 46 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 239 | 75 | 3 | 0 |
| Meeting agendas | 163 | 86 | 7 | 61 |
| Meeting video | 229 | 6 | 62 | 20 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 77 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 66 | the vendor refuses scripts |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 24 | a script can download it |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 10 | a script can download it |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 8 | the vendor refuses scripts |
| [Facebook](../../VENDORS.md#facebook) | 5 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 3 | a script can download it |
| [Swagit (Granicus)](../../VENDORS.md#swagit) | 2 | a script can download it |
| [enCodePlus](../../VENDORS.md#encodeplus) | 1 | the vendor asks scripts to stay away |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](../../VENDORS.md#iqm2) | 1 | not worked out yet |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 1 | not worked out yet |
| [Vimeo](../../VENDORS.md#vimeo) | 1 | a script can download it, within limits |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Richland County | county | 434,956 | zoning answer | [county-45079-richland-county.yaml](county-45079-richland-county.yaml) |
| Spartanburg County | county | 380,857 | boards | [county-45083-spartanburg-county.yaml](county-45083-spartanburg-county.yaml) |
| Lexington County | county | 317,588 | zoning answer | [county-45063-lexington-county.yaml](county-45063-lexington-county.yaml) |
| York County | county | 306,887 | zoning answer, code | [county-45091-york-county.yaml](county-45091-york-county.yaml) |
| Aiken County | county | 181,515 | meeting video | [county-45003-aiken-county.yaml](county-45003-aiken-county.yaml) |
| Charleston | city | 159,423 | zoning answer, code | [place-4513330-charleston.yaml](place-4513330-charleston.yaml) |
| Columbia | city | 147,035 | zoning answer, code | [place-4516000-columbia.yaml](place-4516000-columbia.yaml) |
| Pickens County | county | 139,198 | zoning answer | [county-45077-pickens-county.yaml](county-45077-pickens-county.yaml) |
| Florence County | county | 138,504 | boards | [county-45041-florence-county.yaml](county-45041-florence-county.yaml) |
| North Charleston | city | 129,245 | zoning answer, boards, agenda page | [place-4550875-north-charleston.yaml](place-4550875-north-charleston.yaml) |
| Mount Pleasant | town | 95,469 | zoning answer, code | [place-4548535-mount-pleasant.yaml](place-4548535-mount-pleasant.yaml) |
| Oconee County | county | 83,775 | zoning answer, boards | [county-45073-oconee-county.yaml](county-45073-oconee-county.yaml) |
| Rock Hill | city | 75,911 | zoning answer, code, boards, meeting video | [place-4561405-rock-hill.yaml](place-4561405-rock-hill.yaml) |
| Greenville | city | 75,310 | zoning answer, code, boards, meeting video | [place-4530850-greenville.yaml](place-4530850-greenville.yaml) |
| Greenwood County | county | 70,379 | agenda page | [county-45047-greenwood-county.yaml](county-45047-greenwood-county.yaml) |
| Georgetown County | county | 65,912 | zoning answer | [county-45043-georgetown-county.yaml](county-45043-georgetown-county.yaml) |
| Darlington County | county | 62,888 | zoning answer | [county-45031-darlington-county.yaml](county-45031-darlington-county.yaml) |
| Summerville | town | 53,177 | zoning answer, code, meeting video | [place-4570270-summerville.yaml](place-4570270-summerville.yaml) |
| Goose Creek | city | 52,010 | zoning answer, code, boards, meeting video | [place-4529815-goose-creek.yaml](place-4529815-goose-creek.yaml) |
| Greer | city | 50,007 | zoning answer, code | [place-4530985-greer.yaml](place-4530985-greer.yaml) |
| Chesterfield County | county | 44,740 | code, boards | [county-45025-chesterfield-county.yaml](county-45025-chesterfield-county.yaml) |
| Sumter | city | 43,094 | zoning answer, boards | [place-4570405-sumter.yaml](place-4570405-sumter.yaml) |
| Florence | city | 41,231 | zoning answer | [place-4525810-florence.yaml](place-4525810-florence.yaml) |
| Myrtle Beach | city | 40,937 | zoning answer, boards | [place-4549075-myrtle-beach.yaml](place-4549075-myrtle-beach.yaml) |
| Spartanburg | city | 39,978 | zoning answer, boards | [place-4568290-spartanburg.yaml](place-4568290-spartanburg.yaml) |

### Mapped, but no way to download yet

126 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Greenville County | 583,125 | code of ordinances, meeting agendas | american legal, own site | [county-45045-greenville-county.yaml](county-45045-greenville-county.yaml) |
| Charleston County | 436,200 | code of ordinances | encodeplus | [county-45019-charleston-county.yaml](county-45019-charleston-county.yaml) |
| Richland County | 434,956 | code of ordinances | american legal | [county-45079-richland-county.yaml](county-45079-richland-county.yaml) |
| Horry County | 427,551 | code of ordinances, meeting agendas | municode, own site | [county-45051-horry-county.yaml](county-45051-horry-county.yaml) |
| Spartanburg County | 380,857 | code of ordinances | municode | [county-45083-spartanburg-county.yaml](county-45083-spartanburg-county.yaml) |
| Lexington County | 317,588 | code of ordinances | municode | [county-45063-lexington-county.yaml](county-45063-lexington-county.yaml) |
| Berkeley County | 274,666 | code of ordinances | municode | [county-45015-berkeley-county.yaml](county-45015-berkeley-county.yaml) |
| Anderson County | 219,930 | code of ordinances | municode | [county-45007-anderson-county.yaml](county-45007-anderson-county.yaml) |
| Beaufort County | 204,433 | code of ordinances | municode | [county-45013-beaufort-county.yaml](county-45013-beaufort-county.yaml) |
| Aiken County | 181,515 | code of ordinances | municode | [county-45003-aiken-county.yaml](county-45003-aiken-county.yaml) |
| Dorchester County | 178,397 | code of ordinances | municode | [county-45035-dorchester-county.yaml](county-45035-dorchester-county.yaml) |
| Pickens County | 139,198 | code of ordinances | municode | [county-45077-pickens-county.yaml](county-45077-pickens-county.yaml) |
| Florence County | 138,504 | code of ordinances, meeting agendas, meeting video | municode, own site, county website (www.florenceco.org) | [county-45041-florence-county.yaml](county-45041-florence-county.yaml) |
| North Charleston | 129,245 | code of ordinances | municode | [place-4550875-north-charleston.yaml](place-4550875-north-charleston.yaml) |
| Lancaster County | 114,296 | code of ordinances | municode | [county-45057-lancaster-county.yaml](county-45057-lancaster-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
