# Alaska: what is mapped, and what is missing

This folder holds Tocqueville's record of Alaska: one small file for the state's own laws and hearings and one for each county, city, town and township government, saying where its records live
and what the project has saved. A blank in a file is a gap. This page is rebuilt from those files each
time the project builds, so it is always current.

## Point your AI here

Copy this into an AI assistant that can browse the web and edit files (for example Claude Code), in a
copy of this repository:

> Read tocqueville/AGENTS.md, then help fill the gaps for Alaska listed in tocqueville/places/data/AK/README.md.
> Start with the first government under "Largest gaps" (or the first source under "The state's own
> laws" that has no way to download it). Follow the three parts of AGENTS.md in order: map it, find
> how to download it, and send it back as a pull request. Never sign in or get past a bot check.

## The state's own laws

| Law | Where it is published | Format | How to download it | Saved by the project |
|---|---|---|---|---|
| Alaska Statutes | [official site](https://www.akleg.gov/basis/statutes.asp) | HTML | Already saved by the project's own builder | Yes, 18,160 sections (Legislature's print view of each title as saved 15 Oct 2026) |
| Alaska Administrative Code | [official site](https://www.akleg.gov/basis/aac.asp) | not verified (no openable rule-text page found) | Already saved by the project's own builder | Yes, 25,889 sections (Legislature's print view of each title of the Administrative Code as saved 15 Oct 2026) |
| Constitution of Alaska | [official site](https://ltgov.alaska.gov/information/alaskas-constitution/) | not known | Already saved by the project's own builder | Yes, 215 sections (Official copy as saved 26 Oct 2026 by the one-time cloud download job) |
| Alaska Online Public Notices (OPNS) RSS feeds | [official site](https://aws.state.ak.us/OnlinePublicNotices/) | not known | No way written yet | No |

## Hearings

Where each chamber and agency posts recordings of its hearings, and whether they can be downloaded.

| Body | Recordings | Host | How to download them |
|---|---|---|---|
| House of Representatives | [recordings](https://vimeo.com/akltv/videos) | state public affairs TV channel | [Vimeo guide](../../VENDORS.md#vimeo): a script can download it, within limits |
| Joint and interim committees | [recordings](https://vimeo.com/akltv/videos) | state public affairs TV channel | [Vimeo guide](../../VENDORS.md#vimeo): a script can download it, within limits |
| Senate | [recordings](https://vimeo.com/akltv/videos) | state public affairs TV channel | [Vimeo guide](../../VENDORS.md#vimeo): a script can download it, within limits |
| Regulatory Commission of Alaska (RCA) | [recordings](https://rca.alaska.gov/RCAWeb/RSS/NewsFeed.aspx?t=calendar&eventtype=ALL&startdt=10/21/2025&enddt=&matter=&entity=&utiltype=) | audio only | The site offers downloads |

The file lists 33 committees: 31 have a recordings page or an example recording mapped, and 21 of those have a known way to download them.

The state's own file is [state-02-alaska.yaml](state-02-alaska.yaml).

## Local governments

Alaska has 164 local governments: 145 cities, 15 counties, 3 consolidated governments, 1 municipality.

Each government's code, agenda page and meeting video moves through three stages: **mapped** (its address is known), **ready to download** (a script can download it, by a vendor's guide or the place's own steps) and **saved** (the project holds a copy).

| | Not mapped | Mapped only | Ready to download | Saved |
|---|---|---|---|---|
| Code of ordinances | 129 | 21 | 14 | 0 |
| Meeting agendas | 123 | 27 | 3 | 11 |
| Meeting video | 143 | 5 | 13 | 3 |

### Vendors used here

| Vendor | Governments | Can a script download it? |
|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](../../VENDORS.md#ecode360) | 14 | a script can download it |
| [YouTube](../../VENDORS.md#youtube) | 13 | a script can download it, within limits |
| [Municode Library (CivicPlus)](../../VENDORS.md#municode) | 11 | the vendor refuses scripts |
| [Code Publishing Company](../../VENDORS.md#code-publishing) | 4 | the vendor refuses scripts |
| [CivicClerk (CivicPlus)](../../VENDORS.md#civicclerk) | 4 | a script can download it |
| [Legistar (Granicus)](../../VENDORS.md#legistar) | 4 | a script can download it |
| [Municode Meetings (CivicPlus)](../../VENDORS.md#municode-meetings) | 3 | not worked out yet |
| [Facebook](../../VENDORS.md#facebook) | 1 | the vendor refuses scripts |
| [Granicus video (ViewPublisher)](../../VENDORS.md#granicus) | 1 | a script can download it, within limits |
| [CivicPlus Agenda Center](../../VENDORS.md#civicplus-agenda-center) | 1 | a script can download it |

### Largest gaps

The 25 largest governments with something still to map, biggest first.

| Government | Kind | Population | Still to map | File |
|---|---|---|---|---|
| Anchorage | municipality | 287,155 | boards | [place-0203000-anchorage.yaml](place-0203000-anchorage.yaml) |
| Fairbanks North Star Borough | county | 93,972 | boards | [county-02090-fairbanks-north-star-borough.yaml](county-02090-fairbanks-north-star-borough.yaml) |
| Fairbanks | city | 31,468 | zoning answer, boards, meeting video | [place-0224230-fairbanks.yaml](place-0224230-fairbanks.yaml) |
| North Slope Borough | county | 10,582 | boards, meeting video | [county-02185-north-slope-borough.yaml](county-02185-north-slope-borough.yaml) |
| Wasilla | city | 10,556 | zoning answer, code | [place-0283080-wasilla.yaml](place-0283080-wasilla.yaml) |
| Ketchikan | city | 7,939 | zoning answer, meeting video | [place-0238970-ketchikan.yaml](place-0238970-ketchikan.yaml) |
| Kenai | city | 7,924 | zoning answer, code, boards, agenda page, meeting video | [place-0238420-kenai.yaml](place-0238420-kenai.yaml) |
| Northwest Arctic Borough | county | 7,095 | boards, meeting video | [county-02188-northwest-arctic-borough.yaml](county-02188-northwest-arctic-borough.yaml) |
| Palmer | city | 6,710 | zoning answer, code, boards | [place-0258660-palmer.yaml](place-0258660-palmer.yaml) |
| Bethel | city | 6,626 | zoning answer, code, meeting video | [place-0206520-bethel.yaml](place-0206520-bethel.yaml) |
| Homer | city | 6,331 | zoning answer | [place-0233140-homer.yaml](place-0233140-homer.yaml) |
| Kodiak | city | 5,281 | zoning answer, boards, meeting video | [place-0240950-kodiak.yaml](place-0240950-kodiak.yaml) |
| Utqiaġvik | city | 4,640 | zoning answer, boards, meeting video | [place-0281920-utqiagvik.yaml](place-0281920-utqiagvik.yaml) |
| Soldotna | city | 4,615 | zoning answer, code, boards, meeting video | [place-0271640-soldotna.yaml](place-0271640-soldotna.yaml) |
| Unalaska | city | 4,306 | zoning answer, code, boards, agenda page, meeting video | [place-0280770-unalaska.yaml](place-0280770-unalaska.yaml) |
| Valdez | city | 3,681 | zoning answer, meeting video | [place-0282200-valdez.yaml](place-0282200-valdez.yaml) |
| Nome | city | 3,653 | zoning answer, boards | [place-0254920-nome.yaml](place-0254920-nome.yaml) |
| Aleutians East Borough | county | 3,479 | boards | [county-02013-aleutians-east-borough.yaml](county-02013-aleutians-east-borough.yaml) |
| Petersburg Borough | county | 3,394 | boards, agenda page, meeting video | [county-02195-petersburg-borough.yaml](county-02195-petersburg-borough.yaml) |
| Seward | city | 2,892 | zoning answer, code, boards, agenda page, meeting video | [place-0268560-seward.yaml](place-0268560-seward.yaml) |
| Kotzebue | city | 2,876 | zoning answer, code, boards, agenda page, meeting video | [place-0241830-kotzebue.yaml](place-0241830-kotzebue.yaml) |
| North Pole | city | 2,477 | zoning answer, boards | [place-0255910-north-pole.yaml](place-0255910-north-pole.yaml) |
| Cordova | city | 2,401 | zoning answer, boards, meeting video | [place-0217410-cordova.yaml](place-0217410-cordova.yaml) |
| Houston | city | 2,267 | zoning answer | [place-0233800-houston.yaml](place-0233800-houston.yaml) |
| Dillingham | city | 2,075 | zoning answer, boards, agenda page, meeting video | [place-0218950-dillingham.yaml](place-0218950-dillingham.yaml) |

### Mapped, but no way to download yet

33 governments here have an address mapped with no known way to download it. The largest:

| Government | Population | Item | Where | File |
|---|---|---|---|---|
| Anchorage | 287,155 | meeting agendas | own site | [place-0203000-anchorage.yaml](place-0203000-anchorage.yaml) |
| Matanuska-Susitna Borough | 118,666 | code of ordinances | code publishing | [county-02170-matanuska-susitna-borough.yaml](county-02170-matanuska-susitna-borough.yaml) |
| Fairbanks North Star Borough | 93,972 | code of ordinances | other | [county-02090-fairbanks-north-star-borough.yaml](county-02090-fairbanks-north-star-borough.yaml) |
| Kenai Peninsula Borough | 61,951 | code of ordinances | municode | [county-02122-kenai-peninsula-borough.yaml](county-02122-kenai-peninsula-borough.yaml) |
| Juneau | 31,609 | code of ordinances, meeting agendas, meeting video | municode, Municode Meetings, YouTube | [place-0236400-juneau.yaml](place-0236400-juneau.yaml) |
| Fairbanks | 31,468 | code of ordinances, meeting agendas | municode, own site | [place-0224230-fairbanks.yaml](place-0224230-fairbanks.yaml) |
| Ketchikan Gateway Borough | 13,549 | code of ordinances, meeting agendas | other, own site | [county-02130-ketchikan-gateway-borough.yaml](county-02130-ketchikan-gateway-borough.yaml) |
| Kodiak Island Borough | 12,387 | code of ordinances, meeting agendas | other, iCompass | [county-02150-kodiak-island-borough.yaml](county-02150-kodiak-island-borough.yaml) |
| North Slope Borough | 10,582 | code of ordinances, meeting agendas | municode, own site | [county-02185-north-slope-borough.yaml](county-02185-north-slope-borough.yaml) |
| Northwest Arctic Borough | 7,095 | code of ordinances, meeting agendas | code publishing, own site | [county-02188-northwest-arctic-borough.yaml](county-02188-northwest-arctic-borough.yaml) |
| Kodiak | 5,281 | meeting agendas | own site | [place-0240950-kodiak.yaml](place-0240950-kodiak.yaml) |
| Utqiaġvik | 4,640 | meeting agendas | own site | [place-0281920-utqiagvik.yaml](place-0281920-utqiagvik.yaml) |
| Soldotna | 4,615 | meeting agendas | own site | [place-0271640-soldotna.yaml](place-0271640-soldotna.yaml) |
| Nome | 3,653 | meeting agendas | own site | [place-0254920-nome.yaml](place-0254920-nome.yaml) |
| Aleutians East Borough | 3,479 | code of ordinances, meeting agendas, meeting video | own site, own site, Audio file | [county-02013-aleutians-east-borough.yaml](county-02013-aleutians-east-borough.yaml) |

## Sending your work back

Check each file you changed with `python -I tocqueville/places/check.py <file>`, then open a pull request with only those files. Part 3 of [AGENTS.md](../../../AGENTS.md) says what the pull request needs and what happens after it is merged. Do not add downloaded files to the repository; the project's own downloader fetches everything marked ready.
