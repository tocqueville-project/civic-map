# Instructions for AI helpers

You are helping build Tocqueville, a public record of every level of American government: each state's laws and
hearings, and each county, city, town and township's code of ordinances, boards, meeting agendas and meeting video,
all laid out so that anyone's AI can find, read and cite them. Each government has one small text file. A blank in
a file is a gap.

The work goes in three parts, always in this order:

1. **Map it.** Find where the record lives, on an official page, and write the address down with the page and the
   date you read it.
2. **Find how to download it.** Check whether a vendor guide already covers that address. If none does, work out
   how a script can download it, try it on one sample, and write the steps down.
3. **Send it back.** Paste what you found into the project's hand-back form on GitHub, or check the file and
   propose the change as a pull request. An automated review checks every fact against its source page, a person
   merges it, and the project's own downloader later fetches everything marked ready and saves it.

You can stop after part 1. A mapped address is a gap filled; part 2 can come later, from you or someone else.

Read this whole file before you change anything. Paths below start at the top folder of this repository, and every command runs from there.

## The rules that never bend

1. **Never sign in.** Record only pages anyone can open without an account. If a page needs a sign in, write
   `access: sign in required` and move on.
2. **Never pass or work around a bot check or a human check.** If a site shows a CAPTCHA, a "verify you are human"
   page, a Cloudflare or similar challenge, or refuses your requests, stop asking that site. Do not retry, do not
   switch tools, browsers, addresses or proxies to get past it, and do not use cookies from someone else's session.
   Write `access: human check` (or `could not open`) and say so in your pull request. A person will look by eye.
3. **Never guess.** Every fact needs the address of the official page it came from (`source`) and the day you read
   that page (`checked`). If you cannot find it on an official page, leave the gap blank.
4. **Never record personal details of private people.** No names of residents, applicants or speakers, no email
   addresses, no telephone numbers, no home addresses. Record boards by their official names ("Plan Commission"),
   and officials by their office, never by name.
5. **Never copy the text of a code into a place file.** Record where the code can be read, not what it says.
6. **Be polite to every site.** Open one page at a time, pause between pages on the same site, and honor the site's
   robots rules. A few pages per government is plenty. When you work out a download, download one sample, not the
   whole thing.
7. **Never add downloaded files to the repository.** Keep your sample outside it, or delete it. The project's
   downloader saves the real copies.
8. **Change only what the format allows.** Do not edit `id`, `name`, `kind`, `state`, `county_id`, `counties`, the
   `census` block, the `saved` block or a state file's `held` block; they come from the Census Bureau and from the
   project's own tools. If one of them looks wrong, say so in the pull request.

# Part 1. How to map it

## Step 1. Pick a gap

The easiest start is the Map a place page, https://tocquevillelibrary.org/map/start . "Give me a gap to fill" picks one government and writes the request to hand
to an AI. "Make a task file for your AI" lets you pick a state, a county, a kind of government and what is missing,
and downloads one Markdown file holding up to 25 governments, what is already known about each, the rules, the
download guides that apply and how to hand the work back; give that file to any AI assistant that can browse the
web. Before a batch, claim it (the page's "Claim it on GitHub" link opens a claim issue) so two people do not map
the same places, and close the claim when you hand back.

Each state's folder also has a read me listing its largest gaps, for example `places/data/IN/README.md`.
Or list the largest governments in a state that still have gaps:

```
python -I places/gaps.py --state IN --limit 25
```

Narrow it with `--kind city` (or `town`, `village`, `borough`, `township`, `county`), `--gap code` (or `zoning`,
`boards`, `agendas`, `video`) or `--county "Hamilton County"`. Each line ends with the file to edit, for example
`places/data/IN/place-1810342-carmel.yaml`. Work on one government at a time, or on the governments of
one county together.

A county equivalent with `has_government: false` is not yours to fill. Its note names the government that runs the
place (for example a consolidated city), or says that no government exists at that level.

## Step 2. Read the place file

Each file is YAML. The top holds who the government is, filled from the Census Bureau. The rest is what you fill:

```yaml
id: us-in/place-1810342          # do not edit: the state, the Census geography and its Census code
name: Carmel                     # do not edit
kind: city                       # do not edit
state: IN                        # do not edit
county_id: us-in/county-18057    # do not edit
census: {...}                    # do not edit: Census codes, the federal place code (gnis), the Open Civic Data
                                 # identifier (ocd_id), population, map point, the files used
website:                         # the government's own website
  url: http://www.carmel.in.gov
  source: https://www2.census.gov/programs-surveys/gus/datasets/2026/gov_units_2026.zip
  checked: '2026-09-24'
  by: Census Bureau, 2026 Government Units Listing
zoning:
  answer: unknown                # yes | partly | no | unknown
codes: []                        # where its code of ordinances and zoning ordinance can be read
boards: []                       # its council or commission, plan commission, zoning board
agendas: {}                      # the page where it posts meeting agendas
video: {}                        # the page where it posts meeting video
saved:                           # do not edit: what the project has saved itself
  code: false
  meetings: 0
  transcripts: 0
updated: '2026-10-21'            # set this to the day you change the file
```

Some files already hold facts from earlier research. Each says who found it (`by`) and when (`checked`). A fact
marked `how_sure: unverified`, or a note asking you to confirm it, is a lead: confirm it from an official page and
replace it, or leave it alone.

Many facts were found by a script or taken from an open dataset: their `by` names MyTown, LocalView, Wikidata, the
federal .gov list, the Census Bureau's list, a publisher's client list or one of the project's scripts. These are
findings to confirm. Open the government's own page, and if the fact is right, add two lines under its `by`, which
stays as it is so the finder keeps its credit:

```yaml
  by: MyTown (mytown.theboringparts.com), CC BY 4.0, release of 2026-11-12
  confirmed_by: github:your-user-name, with an AI assistant
  confirmed: '2026-11-13'
```

If the official page shows something else, replace the fact with what it shows, with your own `source`, `checked`
and `by`. Confirming counts on the map just like filling a blank: the map shows a finding as pale until a person
confirms it, and solid after. In a hand-back, handing back the same address, board or zoning answer a file already
holds records your confirmation for you.

## Step 3. Find the official source

Look in this order, and stop as soon as the official answer is in front of you:

1. **The government's own website.** Start from `website.url` if it opens; the Census Bureau's address can be old,
   so if it does not open, find the current official site (a `.gov` address, or the address the state's list of
   local governments gives). Its pages for the council or commission, the clerk, planning and zoning, and
   "agendas and minutes" usually link to everything else.
2. **The code host the government links to.** Most codes of ordinances are published by a code publisher: Municode
   (library.municode.com), eCode360, American Legal Publishing, Code Publishing, enCodePlus, Municipal Code Online.
   Record the address of the government's own code on that host. Some of these hosts refuse automated visitors;
   when the government's own site links to its code there, that link is your source, even if you cannot open the
   host yourself (say so in the pull request).
3. **Official state or county lists**, such as a state planning agency's list of which towns zone. Use these only
   when the government's own pages are silent, and quote them.

Search engines, encyclopedias, news stories and data brokers can point you to a page, but they are never a
`source`. Open the official page they point to and cite that.

## Step 4. Write what you found

Every block you fill gets `source` (the official page that shows the fact, often the page that links to it),
`checked` (the day you read it, written `'2026-10-21'`) and `by` (who filled it: your GitHub name, written
`github:your-user-name, with an AI assistant`, which is how the map's list of helpers credits you). Add `note` for
anything a reviewer should know.

**Website.** The government's own site.

```yaml
website:
  url: https://www.example-town.gov
  source: https://www.example-town.gov
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
```

**Zoning.** Does this government write its own zoning rules (a zoning ordinance with districts, and a plan
commission or zoning board that applies them)? `yes`, `partly` (only in part of its area, or only some kinds of
rules), or `no` (for example the county or a regional plan commission does it, or state law gives it no zoning
power). Quote the government's or the state's own words.

```yaml
zoning:
  answer: 'yes'
  how_sure: confirmed            # confirmed: you quote official words from the source page
  quote: "The Town of Example is divided into the zoning districts shown on the Official Zoning Map."
  source: https://www.example-town.gov/planning/zoning-ordinance
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
```

Write `'yes'` and `'no'` in quotes, as above; YAML reads a bare yes as true. Use `how_sure: likely` when the
official page clearly implies the answer without saying it in so many words, and `unverified` only for a lead you
could not confirm.

**Codes.** One entry for each publication: the code of ordinances, and a separate zoning ordinance, unified
development ordinance or land development code if there is one. Name the vendor in `host` exactly as listed; that
is what connects the address to the vendor's download guide in part 2.

```yaml
codes:
- what: code of ordinances       # code of ordinances | zoning ordinance | unified development ordinance |
                                 # land development code | subdivision regulations | comprehensive plan | other
  url: https://ecode360.com/EX1234
  host: ecode360                 # municode | ecode360 | american legal | code publishing | encodeplus |
                                 # municipal code online | own site | other
  source: https://www.example-town.gov/government/town-code
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
- what: zoning ordinance
  url: https://www.example-town.gov/files/zoning-ordinance-2024.pdf
  host: own site
  adopted: '2024-05-20'          # if the document says when it was adopted or last amended
  source: https://www.example-town.gov/planning
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
```

**Boards.** The elected body that governs it, and any plan commission, planning board, zoning board or board of
zoning appeals, by their official names.

```yaml
boards:
- name: Town Council
  kind: governing                # governing | planning | zoning | other
  url: https://www.example-town.gov/town-council       # the board's own page or its agendas, if it has one
  source: https://www.example-town.gov/town-council
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
- name: Plan Commission
  kind: planning
  url: https://www.example-town.gov/plan-commission
  source: https://www.example-town.gov/plan-commission
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
```

**Agendas.** The page that lists meeting agendas (and usually minutes). Name the vendor in `platform` the way the
download guides list it (CivicPlus, CivicClerk, Legistar, Granicus, PrimeGov, BoardDocs, eSCRIBE, ...), or
`own site`.

```yaml
agendas:
  url: https://www.example-town.gov/AgendaCenter
  platform: CivicPlus            # own site, CivicPlus, Legistar, Granicus, CivicClerk, BoardDocs, ...
  access: open                   # open | sign in required | human check | could not open
  source: https://www.example-town.gov/government
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
```

**Video.** The page that lists all the recordings of its meetings: a YouTube channel's videos page, a Facebook
page's videos tab, a Granicus, Swagit, CivicClerk or other archive, or the government's own video page. Never one
recording: a single video's address does not lead to the next meeting. A channel or page counts as the
government's only when the government's own website links to it, so the `source` is that page on its website. Say
how the recordings are kept (`organized`) and whether they carry words (`captions`), because that decides how the
project lists them and whether a transcript can come from captions instead of speech to text. If you looked
carefully and found none, say so.

```yaml
video:
  url: https://www.youtube.com/@ExampleTownMeetings/videos
  platform: YouTube              # YouTube, Facebook, Granicus, Swagit, CivicClerk, Vimeo, BoxCast, own site, ...
  status: found                  # found | none found
  access: open
  organized: one recording per meeting   # one recording per meeting | one recording per day | livestream archive |
                                         # live only, no recordings kept | other
  captions: captions on the video        # captions on the video | the government's own transcript | none |
                                         # could not tell
  source: https://www.example-town.gov/meetings      # the official page that links to the channel
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
```

```yaml
video:
  status: none found
  checked: '2026-10-21'
  by: github:your-user-name, with an AI assistant
  note: The town's meetings page lists agendas and minutes but no recordings.
```

Finally set `updated:` to today's date. Keep the order of the keys as they are; `--fix` in step 8 puts them back in
order if you are unsure.

# Part 2. How to find how to download it

A mapped address tells a person where to read something. To save it, the project needs a way a script can download
it, politely, every time. For most addresses that way is already written once, for the vendor.

## Step 5. Look for the vendor's download guide

Open `places/VENDORS.md`. It lists every vendor the project has a download guide for (eCode360,
Municode, CivicPlus Agenda Center, CivicClerk, Legistar, Granicus, Swagit, YouTube and others), what each one
allows, and the steps.

- **The vendor's guide says a script can download it.** You are done with part 2: the `host` or `platform` you
  wrote in step 4 connects the address to the guide, and the map counts it as ready to download. Do not write a
  `get` block.
- **The guide says the vendor refuses scripts or asks them to stay away.** You are also done: the address stays
  mapped, and nobody works around it. If the government also posts its own copy (a PDF of its code on its own
  site, say), add that copy as another code entry with `host: own site` and go on to step 6 for it.
- **There is no guide, because the address is on the government's own site or a vendor not yet listed.** Go on to
  step 6.

The state's read me lists, under "Mapped, but no way to download yet", the largest governments whose addresses
need step 6.

## Step 6. Work out a way, try it once, and write it down

Look at how the page offers its records, and pick the simplest way a script could fetch them all:

- `whole file`: one download holds everything (a single PDF of the code, a zip of every chapter).
- `data feed`: the site or its vendor offers a data service, a feed or an export (JSON, XML, RSS, CSV).
- `files`: a page links each part as its own file (chapter PDFs, each meeting's agenda PDF).
- `web pages`: the text is on ordinary web pages that a script can walk (a table of contents, then each page).
- `video`: recordings with their own file or stream addresses.
- `cannot`: nothing a script may download; say why in `blocks`.

Then try it, once: download **one** sample (one chapter, one agenda, one page) the way a script would, honoring
the site's robots rules. If it works, write a `get` block on that code entry, agendas block or video block:

```yaml
agendas:
  url: https://www.example-town.gov/meetings
  platform: own site
  access: open
  source: https://www.example-town.gov/meetings
  checked: '2026-10-28'
  by: github:your-user-name, with an AI assistant
  get:
    how: files
    steps: The meetings page lists each meeting by date with links named "Agenda" and "Minutes" to PDF files under
      /files/meetings/. Follow each link; older years are under the "Archive" link at the foot of the page.
    formats: PDF
    sample: https://www.example-town.gov/files/meetings/2026-10-06-council-agenda.pdf
    tried: '2026-10-28'
    by: github:your-user-name, with an AI assistant
```

If something stops you, say what and stop:

```yaml
  get:
    how: cannot
    blocks: human check          # sign in required | human check | refused | asks scripts to stay away |
                                 # nothing to download
    tried: '2026-10-28'
    by: github:your-user-name, with an AI assistant
    note: The agenda portal showed a "verify you are human" page on the first request.
```

Do not write `steps` that pass a sign in, a bot check, a site's robots rules or a refusal. Then delete your sample,
or keep it outside the repository.

## Step 7. Write a guide for a vendor many places share

If you find a vendor that many governments use and no guide covers, write its guide in
`places/vendors.yaml` instead of a `get` block in each file. The file's header lists every field. Read
the vendor's robots rules and say what they allow, try the steps on two or three governments, and set `works`
honestly: `by script` only when your script downloaded samples without a refusal. Then name the vendor in each
place's `host` or `platform`. One guide makes hundreds of addresses ready at once, so it is the biggest help there
is.

# Part 3. How to send it back

## Step 8. Check your work

```
python -I places/check.py places/data/IN/place-1810342-carmel.yaml --links
```

The checker confirms the format, the required fields, a source and date for every fact, and a sample and a date
for every `get` block; looks for email addresses, telephone numbers and other personal details; and opens each link
once, politely. It never requests sites that are known to refuse automated visitors, and it never retries or works
around a bot check: such links are listed for a person to confirm by eye. Fix every `error`. Read every `warning`
and fix it or explain it in the pull request. Add `--fix` to rewrite the file in the standard layout. If you
changed `vendors.yaml`, check it the same way:

```
python -I places/check.py places/vendors.yaml
```

## Step 9. Send it back

There are two ways. Both end in the same automated review and the same person merging.

**Without git: the hand-back form.** Open the repository's issues, choose "Hand back what you mapped", and paste one
YAML list, one item per government, each with its `id` and only the blocks you filled (a task file shows the exact
shape). Leave out `by`; the project adds your GitHub name. When you submit, the project's job adds your findings to
the files (it fills blanks and adds new entries, and never overwrites a fact a file already holds; a different
answer is listed for a person), reviews them and opens a pull request for you. You get a comment with the review.

**With git: a pull request.**

1. Make a branch named for the work, for example `fill/in-hamilton-county`.
2. Commit only the files you changed: place files, state files or `vendors.yaml`. Never commit downloaded files,
   and nothing under `data/` outside the repository. Do not commit the read me files or the map's data; the
   project's build writes those.
3. Open a pull request titled like `Fill gaps: Carmel and Fishers, Indiana`. In its description, for each
   government list what you mapped, which download way you wrote or which vendor guide covers it, the official
   pages you used, and anything you could not open and why (a sign in, a bot check, a page that is gone).
4. The automated review runs on your pull request and posts its answer.

## The automated review

For every fact a change adds, the review opens the source page once, politely, and confirms that it is an official
page (a .gov site, the government's own website, or a known vendor; never a search engine, encyclopedia, news site
or social media page), that it links to the address you recorded, and that a zoning quote or a board's name really
appears on it. It opens the address itself and any `get` sample, checks the sample is the kind of file it says, and
checks that `host` or `platform` names the vendor the address is really on. It refuses changes to the Census
fields, `saved` and the id. Then it labels the pull request:

- **review passed**: every fact was confirmed.
- **needs a person**: nothing is wrong, but some facts could not be confirmed by script (a page built by script, a
  site that refuses scripts, a source that is not plainly official). A person checks those.
- **changes needed**: a link is dead, a quote is not on its page, a source does not link to the address, or the
  file breaks the format. Fix what it lists and push again; the review runs again.

The review never passes a bot check, a sign in or a refusal, any more than you may. A person merges every change.

Keep each pull request small: one county, or up to 25 governments in one state.

## What happens after it is merged

The project rebuilds its map and every state's read me from the files, so your work shows at once: the place
moves from a gap to mapped, or from mapped to ready, and your GitHub name joins the list of helpers. The project's
downloader (being built in October 2026; it will run in the cloud) then reads every address marked ready, downloads it with the vendor's guide
or the place's own `get` steps at the pace they set, and saves it to the project's cloud storage. When a copy is
saved, the project's tools set `saved` (or `held` in a state file), and the map shows it as saved.

## When something gets in the way

- **A page will not open, or the site refuses you.** Stop asking that site. Record what you have from other
  official pages, set `access` where it applies, and say what happened in the pull request.
- **Two official pages disagree.** Use the newer one, and say what the other says in `note`.
- **The government seems not to exist, or its name or county looks wrong.** Do not edit the Census fields. Say so
  in the pull request, with the official page that shows it.
- **You find something the format has no place for** (a second agenda site, a regional commission). Put it in a
  `note` on the nearest block, or describe it in the pull request.
- **A vendor guide looks wrong** (its steps no longer work, or the vendor now refuses scripts). Say so in an issue
  or correct `vendors.yaml` in a pull request, with the date you tried.
- **You are unsure.** Leave the gap blank. A blank is honest; a guess makes work for everyone after you.

## Filling many places at once

Work in batches of up to 25 governments: a task file from the map page, one county at a time. Claim each batch
before you start, hand it back in one go, and close the claim. An AI that can work for hours can take a whole
county this way, one batch after another; keep to the same rules and pace on every site, however long it runs.

## State and federal files

Each state, the District of Columbia and the federal government also has one file beside its place files, for
example `places/data/FL/state-12-florida.yaml`. It records the jurisdiction's own sources: where its
statutes, agency rules, constitution and rules register are published and how their pages are laid out; where each
legislative chamber and committee posts hearing schedules and video; where its utility commission posts meetings;
and its official data feeds. `FORMAT.md` lists every field. The state's read me shows each of these
with its stage.

The same three parts apply. Map it: a gap here is a blank address, a `status: none found` that may now be found,
or a committee with no video page. Find how to download it: a body of law with a whole-code download needs only
its `bulk` block; anything else gets a `get` block, written after trying one sample, exactly as in step 6. Send it
back: the same rules apply (official pages only, a `source`, `checked` and `by` for every entry, no telephone
numbers, email addresses or names of staff or private people), and do not edit a `held` block. Check your change
the same way:

```
python -I places/check.py places/data/FL/state-12-florida.yaml --links
```

## Suggest a better way to find and map these

If you see a faster or surer way to find where governments keep their codes, agendas or video, say so. One good
method can fill thousands of blanks at once. `SUGGESTIONS.md` lists what the project already knows about the few
hosts that hold most codes, the questions still open, and how to send an idea.

## Other ways to help

Code that fills many gaps at once is welcome: a reader for a meeting platform, a reader for a state's list of local
governments, a downloader for a vendor in `vendors.yaml`, or a builder that lays out a state's code by its own
numbering. See `README.md` and `FORMAT.md`.
