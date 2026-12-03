# The Tocqueville map

The Tocqueville Civic Library gathers the rules and public meetings of every level of American government and lays
them out so that anyone's AI can find, read and cite them. The library is at https://tocquevillelibrary.org .

This repository is the map behind it. It holds one small text file for each of the 38,728 county, city, town,
village, borough and township governments the Census Bureau lists. Each file says where that government's code of
ordinances can be read, which boards it has, and where it posts meeting agendas and meeting video. Most of the
files still have blanks. Anyone can help fill them, with an AI or by hand.

The website's own code is kept somewhere else. Nothing here runs the website; the website reads these files.

## How to help

1. **Take a set of places.** Open https://tocquevillelibrary.org/map/start , pick a state, and download a task file.
   The file lists up to 25 governments, what is already known about each, the rules, and the shape of the answer.
2. **Give the task file to your AI.** Any assistant that can open web pages will do. In a trial on 3 December 2026,
   an assistant that kept reading for several minutes filled every town it was given. An assistant that answers in
   seconds filled fewer, so tell yours to keep going until each piece is filled or shown to be missing.
3. **Hand it back.** Open this repository's Issues, choose "Hand back what you mapped", and paste what your AI
   wrote. A free GitHub account is all it takes. A program adds your findings to the files under your name, checks
   each one against the page you cited, and opens a pull request. A person merges it.

The full instructions, written for AI helpers and just as useful for people, are in [AGENTS.md](AGENTS.md).

## Suggest a better way

The project would rather learn one good method than receive a thousand single edits. If you know a faster or surer
way to find where governments keep their codes, agendas or video, read [SUGGESTIONS.md](SUGGESTIONS.md) and tell
us. It also shows which few hosts hold most of the codes found so far.

## What is in this repository

- `places/data/<state>/`: the place files, one per government, and one file for the state itself.
- `places/vendors.yaml`, shown as [places/VENDORS.md](places/VENDORS.md): a download guide for each host that many
  governments share, saying whether a program may download from it and how.
- [AGENTS.md](AGENTS.md): how to map a place, find how to download its records, and send the work back.
- [HOSTS.md](HOSTS.md): how to map each of the six websites that hold most codes, how each lays out a code, what
  route to the text is allowed, and the open questions about each.
- [SUGGESTIONS.md](SUGGESTIONS.md): what the project knows about the main code hosts, and how to suggest a better
  method.
- [FORMAT.md](FORMAT.md): every field a place file may hold. It also describes parts of the wider library that are
  not in this repository.
- `places/check.py`, `places/review.py`, `places/apply_submission.py`, `places/gaps.py`: the programs that check a
  file, review a hand back, add it to the files, and list the largest gaps.

To check a file on your own computer you need Python 3.10 or newer and one library:

```
pip install pyyaml
python -I places/gaps.py --state IN --limit 25
python -I places/check.py places/data/IN/place-1810342-carmel.yaml --links
```

## Rules for everyone

- Never sign in, and never pass or work around a bot check, a human check or a refusal. Record what happened and
  let a person look.
- Never guess. Every fact needs the official page it came from and the day it was read.
- Never record personal details of private people. Boards go by their official names and officials by their office.
- Never copy the text of a code into these files. Record where it can be read.
- Read politely: one page at a time, a pause between pages on the same site, robots rules honored.
- Keep the map neutral. Place files record where a government's records live and hold no opinions about them.
