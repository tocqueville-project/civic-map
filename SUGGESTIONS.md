# Suggest a better way to find and map these

Filling one place file at a time works, but it is slow. A better method can fill thousands at once. If you have
one, the project wants to hear it. This page says what is already known, what is still open, and how to send an
idea.

## A few hosts hold most of the codes

Most governments do not publish their own code. They pay a code publisher, and the publisher keeps it on its own
website. So the question "where is this town's code?" usually has one of a handful of answers.

Later on 3 December 2026, after the publisher list described below was added, the map held a code address for
8,737 of the 38,728 governments, up from 6,893 that morning. They sit on these hosts:

| Host | Governments | May a program download from it? |
|---|---|---|
| eCode360 (General Code, now ICC Code Solutions) | 3,877 | Yes |
| American Legal Publishing | 2,497 | No. It refuses programs |
| Municode Library (CivicPlus) | 1,766 | No. It refuses programs, so a person saves each code by hand |
| The government's own website | 482 | Depends on the site |
| Another host, not yet named | 217 | Not known |
| Municipal Code Online (CivicPlus) | 48 | Yes |
| Code Publishing Company | 43 | No. It refuses programs |
| enCodePlus | 20 | It asks programs to stay away |

The first three hosts hold 93 percent of the codes found so far. A few governments have codes on two hosts, so the
rows add up to more than 8,737. The steps for each host are in [places/VENDORS.md](places/VENDORS.md).
[HOSTS.md](HOSTS.md) takes each of the six hosts in turn: how to find every government it serves, how a code is
laid out on it, what route to the text is allowed, what the library would need to build, and which to do first. Its
numbered open questions are a good place to start.

## What the publishers' own lists have given so far

General Code, the company behind eCode360, posts one public page that lists every government whose code it
publishes, by state and with each government's county: https://www.generalcode.com/source-library/?state=NY (the
page shows every state, whatever the address says). Its rules let programs read it. In October the project read
that page and Municode's client list and added about 3,850 town and 420 county code addresses, each marked as
taken from a publisher's list so that it shows pale on the map until a person confirms it.

On 3 December 2026 the project read General Code's page again. It had grown to 6,600 entries. Besides eCode360,
it now links each government's code on American Legal Publishing's library (2,463 entries), Code Publishing
Company's site (27), sites ending in `.codes`, such as `bethel.municipal.codes` (145), and the International
Code Council's site (23). Because the list sits on General Code's own site, these addresses came without sending a
single request to American Legal or Code Publishing, both of which refuse programs.

Each entry was matched to a government by state, name, kind of government and county, using the same matching
rules as in October, and any doubtful match was left out. The results:

| Host named in the list | Entries | Map already had it | Added | Could not match to one government | Left out for another reason |
|---|---|---|---|---|---|
| eCode360 | 3,937 | 3,813 | 41 | 27 | 56 |
| American Legal Publishing | 2,463 | 695 | 1,698 | 39 | 31 |
| Code Publishing Company | 27 | 4 | 17 | 4 | 2 |
| `.codes` sites and the Code Council | 173 | 2 | 108 | 30 | 33 |

"Left out for another reason" covers special districts and tribes (the map holds only counties, cities, towns,
villages, boroughs and townships), entries whose address differs from one the map already holds, which wait for a
person to compare, and a few links to a government's own site. Every added address carries the list as its source,
the date, and a note asking a helper to confirm it from the government's own website. Addresses on `.codes` sites
are filed under "another host", as earlier helpers filed them; whether those sites belong to Code Publishing
Company is one of the questions below.

Municipal Code Online did not answer on 3 December 2026: its main site timed out twice, so its customer list, if
it has one, could not be read.

This matters in two ways. First, a host that lists its own customers can fill the map for all of them at once,
with no need to visit each town. Second, a program that can read one host's layout can read every code on that
host, so the library needs a reader for each of five or so hosts, and very few readers beyond that.

## What is still open

- **The other 29,991 governments.** Many small towns and townships have no code at all, and the map needs to say
  so with a source. How can the project tell "has no code" from "not found yet" without opening every town's
  website? A state's municipal league, a state law that says which kinds of government may adopt ordinances, or a
  publisher's customer list might each answer part of it.
- **The 217 codes on other hosts.** Some of these are hosts the project has not named yet, such as ClerkBase and
  codes kept as files on Google Drive. Which of them serve enough governments to deserve a download guide?
- **Customer lists.** General Code's list is now read in full (above). Which other publishers post a full list of
  the governments they serve, and how is each list laid out?
- **Hosts that refuse programs.** Municode and American Legal hold 4,263 codes between them and turn programs away.
  The project will not work around a refusal, and it sent no request to any of the four hosts below. For each, the
  open question is whether an official route exists:
  - *Municode.* Municode shows a client list for each state at `library.municode.com/<state>`. In October the
    project used the list from Municode's data service, which has since refused programs. Could a person save each
    state's client page by hand in a browser, about 50 pages, so a program can match the saved copies offline? Does
    CivicPlus, which owns Municode, offer a customer list or a data agreement to a nonprofit library? Do state
    municipal leagues keep lists of which members publish with Municode?
  - *American Legal Publishing.* General Code's list now names 2,463 of its customers, so most of this host is
    mapped. The map holds about 100 American Legal addresses that General Code's list does not name. Does American
    Legal post a fuller list of its own that a person could save by hand?
  - *Code Publishing Company.* General Code's list links 27 codes on codepublishing.com and 145 on sites
    ending in `.codes`. Are the `.codes` sites Code Publishing's newer home, and if so should they be filed under
    Code Publishing rather than "another host"? Does Code Publishing post its own client list that a person could
    save by hand?
  - *enCodePlus.* Its robots rules close the codes to programs. Does its public website name its clients, for
    example in a client map or a list of case studies a person could save? Do state planning associations know
    which counties and towns use it?
- **Municipal Code Online.** Its main site did not answer on 3 December 2026. Does CivicPlus post a list of the
  governments on this platform, and does a state library keep one?
- **Agendas and video.** The same pattern probably holds: a few meeting platforms (CivicPlus, Legistar, Granicus,
  CivicClerk, BoardDocs) and YouTube carry most of them. A count like the one above for agendas and video would
  help, and so would any platform's public list of customers.
- **Checking by program.** Many town websites let a person or an AI assistant in but turn the project's review
  program away with a bot check. Those facts then wait for a person. Ideas for confirming them honestly, without
  passing any check, are welcome.

## How to send an idea

Open this repository's Issues and choose "Suggest a better way to find or map these". Say what the method is, what
official source it reads, and how many governments it would cover. If you tried it, say on which places and what
happened. An idea does not need code. If you do have a program, describe it in the issue before you send it, so a
person can agree on the shape first.

The same rules apply to every method: official sources only, no signing in, nothing that passes or works around a
bot check or a refusal, and no personal details of private people.
