# Suggest a better way to find and map these

Filling one place file at a time works, but it is slow. A better method can fill thousands at once. If you have
one, the project wants to hear it. This page says what is already known, what is still open, and how to send an
idea.

## A few hosts hold most of the codes

Most governments do not publish their own code. They pay a code publisher, and the publisher keeps it on its own
website. So the question "where is this town's code?" usually has one of a handful of answers.

On 3 December 2026 the map held a code address for 6,890 of the 38,728 governments. They sit on these hosts:

| Host | Governments | May a program download from it? |
|---|---|---|
| eCode360 (General Code, now ICC Code Solutions) | 3,836 | Yes |
| Municode Library (CivicPlus) | 1,766 | No. It refuses programs, so a person saves each code by hand |
| American Legal Publishing | 799 | No. It refuses programs |
| The government's own website | 480 | Depends on the site |
| Another host, not yet named | 107 | Not known |
| Municipal Code Online (CivicPlus) | 48 | Yes |
| Code Publishing Company | 26 | No. It refuses programs |
| enCodePlus | 20 | It asks programs to stay away |

The first three hosts hold 93 percent of the codes found so far. A few governments have codes on two hosts, so the
rows add up to slightly more than 6,890. The steps for each host are in [places/VENDORS.md](places/VENDORS.md).

This matters in two ways. First, a host that lists its own customers can fill the map for all of them at once,
with no need to visit each town. Second, a program that can read one host's layout can read every code on that
host, so the library needs a reader for each of five or so hosts, and very few readers beyond that.

## What is still open

- **The other 31,838 governments.** Many small towns and townships have no code at all, and the map needs to say
  so with a source. How can the project tell "has no code" from "not found yet" without opening every town's
  website? A state's municipal league, a state law that says which kinds of government may adopt ordinances, or a
  publisher's customer list might each answer part of it.
- **The 107 codes on other hosts.** Some of these are hosts the project has not named yet, such as ClerkBase and
  codes kept as files on Google Drive. Which of them serve enough governments to deserve a download guide?
- **Customer lists.** Which publishers post a full list of the governments they serve, and how is each list laid
  out? eCode360, Municode and American Legal each have a library page by state. A dependable way to match those
  names to the Census Bureau's list would fill most remaining code addresses.
- **Hosts that refuse programs.** Municode and American Legal hold 2,565 codes between them and turn programs away.
  The project will not work around a refusal. Is there an official route, such as a bulk file, a data agreement, or
  a copy the government itself posts?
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
