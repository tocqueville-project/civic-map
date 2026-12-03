# The federal government: what is mapped, and what is missing

This folder holds Tocqueville's record of the federal government's own sources: one small file for the federal government's laws and hearings, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for The federal government listed in tocqueville/places/data/US/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The federal government's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| United States Code | [official site](https://uscode.house.gov/download/download.shtml) | not known | Already saved by the project's own builder | Yes, 51,574 sections (Public Law 119-120 (release point of 2026-10-07)) |
| Code of Federal Regulations | [official site](https://www.ecfr.gov/) | not known | Already saved by the project's own builder | Yes, 222,585 sections (eCFR as of 2026-10-08 (titles 1 to 39) and 2026-10-09 (titles 40 to 50)) |
| Constitution of the United States | [official site](https://www.govinfo.gov/content/pkg/CDOC-110hdoc50/pdf/CDOC-110hdoc50.pdf) | not known | Already saved by the project's own builder | Yes, 73 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Federal Register API v1: documents search, facets, agencies, issues | [official site](https://www.federalregister.gov/reader-aids/developer-resources/rest-api) | not known | No way written yet | No |

The state's own file is [federal-united-states.yaml](federal-united-states.yaml).

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
