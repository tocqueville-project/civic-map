# Hawaii: what is mapped, and what is missing

This folder holds Tocqueville's record of Hawaii: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Hawaii listed in tocqueville/places/data/HI/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Hawaii Revised Statutes | [official site](https://data.capitol.hawaii.gov/hrscurrent/) | HTML | Already saved by the project's own builder | Yes, 22,970 sections (Legislative Reference Bureau's current HRS files as saved 14 and 17 Oct 2026) |
| Hawaii Administrative Rules | [official site](https://ltgov.hawaii.gov/the-office/administrative-rules/) | PDF | Already saved by the project's own builder | Yes, 10,872 sections (Hawaii Administrative Rules as the departments posted them, saved 23 and 25 Oct 2026) |
| Constitution of the State of Hawaii | [official site](https://data.capitol.hawaii.gov/hrscurrent/) | not known | Already saved by the project's own builder | Yes, 171 sections (Legislative Reference Bureau's current HRS files as saved 14 and 17 Oct 2026) |
| Hawaii proposed rule changes (Lieutenant Governor's index) | [official site](https://ltgov.hawaii.gov/the-office/administrative-rules/proposed-changes/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://www.youtube.com/@HawaiiHouseOfRepresentatives) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Joint and interim committees | [recordings](https://www.youtube.com/@hawaiisenate) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Senate | [recordings](https://www.youtube.com/@hawaiisenate) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |
| Hawaii Public Utilities Commission (PUC) | [recordings](https://www.youtube.com/@hpuc/videos) | YouTube | [YouTube guide](../../VENDORS.md#youtube): a script can download it, within limits |

The file lists 33 committees: 33 have a recordings page or an example recording mapped, and 33 of those have a known way to download them.

The state's own file is [state-15-hawaii.yaml](state-15-hawaii.yaml).

## Local governments

Hawaii has 4 local governments: 4 counties.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 0 | 3 | 1 | 0 |
| Meeting agendas | 0 | 3 | 0 | 1 |
| Meeting video | 0 | 0 | 3 | 1 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [YouTube](../../VENDORS.md#youtube) | 3 | a script can download it, within limits |
| [American Legal Publishing (Code Library)](../../VENDORS.md#american-legal) | 1 | the vendor refuses scripts |
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 1 | a script can download it |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 1 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 1 | a script can download it |

### Mapped, but no way to download yet

4 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Honolulu County | 988,703 | code of ordinances, meeting agendas | american legal, own site | [county-15003-honolulu-county.yaml](county-15003-honolulu-county.yaml) |
| Hawaii County | 210,043 | code of ordinances, meeting agendas | own site, own site | [county-15001-hawaii-county.yaml](county-15001-hawaii-county.yaml) |
| Maui County | 160,592 | code of ordinances | municode | [county-15009-maui-county.yaml](county-15009-maui-county.yaml) |
| Kauai County | 73,400 | meeting agendas | own site | [county-15007-kauai-county.yaml](county-15007-kauai-county.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
