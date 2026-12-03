# District of Columbia: what is mapped, and what is missing

This folder holds Tocqueville's record of District of Columbia: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for District of Columbia listed in tocqueville/places/data/DC/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Code of the District of Columbia | [official site](https://code.dccouncil.gov/us/dc/council/code) | not known | Already saved by the project's own builder | Yes, 24,712 sections (D.C. Code as the Council published it on 25 Oct 2026, current through D.C. Law 26-190 (2026-10-22)) |
| District of Columbia Municipal Regulations | [official site](https://www.dcregs.dc.gov/) | not known | Already saved by the project's own builder | Yes, 27,216 sections (Latest version of each section as DCRegs listed it on 24 Oct 2026) |
| constitution | not mapped | not known | No way written yet | None exists |

The state's own file is [state-11-district-of-columbia.yaml](state-11-district-of-columbia.yaml).

## Local governments

District of Columbia has 1 local governments: 1 city.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 1 | 0 | 0 | 0 |
| Meeting agendas | 1 | 0 | 0 | 0 |
| Meeting video | 1 | 0 | 0 | 0 |

### Largest gaps

The 1 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Washington | city | 693,645 | zoning answer, code, boards, agenda page, meeting video | [place-1150000-washington.yaml](place-1150000-washington.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
