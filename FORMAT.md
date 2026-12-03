# Tocqueville formats (the contract every builder follows)

Written 21 Oct 2026 so that sessions building in parallel produce pieces that fit. Change it only by agreement;
note any change at the bottom with the date.

## Folder layout

- `tocqueville\` is the future public GitHub project: code, formats, place files, instructions for AI helpers.
  - `laws\<builder>\` one folder per tree builder (`laws\indiana\`, `laws\federal\`, ...).
  - `connector\` the AI connector (MCP server).
  - `site\` the website, which also serves the connector over the web at `/mcp`.
  - `places\` the gap map: skeleton builder, place files, checker, map page.
  - `hearings\` the hearings map (where each legislature keeps its hearing recordings and how to get them), the
    transcriber, and later the hearing set builder.
- `data\` built outputs, never committed: `data\laws\<jurisdiction>.sqlite`, `data\places\places.sqlite`,
  `data\hearings\hearings.sqlite`, one folder per transcribed hearing under `data\hearings\<jurisdiction>\`, plus raw
  downloads under `data\raw\<source>\` (each source in its own folder).
- The E drive is READ ONLY. Open SQLite there with `file:...?mode=ro&immutable=1`. Never write, move or delete there.

## Addresses

Lowercase. Jurisdiction: `us` (federal) or `us-<state postal code>` (`us-in`, `us-tx`). Places add a kind and a
Census id: `us-in/county-18017`, `us-in/place-1836003` (7 digit place GEOID), `us-in/cousub-1801700000`
(10 digit county subdivision GEOID).

Law nodes: `<jurisdiction>/<code>/<level>-<number>/<level>-<number>/...`, where `<code>` is the short official name:
`us-in/ic` (Indiana Code), `us-in/iac` (Indiana Administrative Code), `us-in/const`, `us/usc`, `us/cfr`.
Each segment is the level name and the number AT THAT LEVEL as the code prints it, lowercased, with any character
outside `a-z 0-9 .` turned into `-`. Examples:
- `us-in/ic/title-36/article-7/chapter-4/section-201` (cite `IC 36-7-4-201`)
- `us/usc/title-42/chapter-85/subchapter-i/part-a/section-7401` (cite `42 U.S.C. 7401`)
- `us/cfr/title-40/chapter-i/subchapter-c/part-60/subpart-a/section-60.1` (cite `40 CFR 60.1`)

Local codes: a local government's own law hangs under its place id, `<place id>/<code>/...`, with `<code>` the
short name of each of its codes: `code` (its code of ordinances), `charter`, and others it keeps (Baltimore's
`pll`, Code of Public Local Laws, and `cobra`, Code of Baltimore Regulations Annotated). Example:
`us-md/place-2404000/code/article-1/subtitle-1/section-1-1`. The code's `jurisdiction` is the place id. Each
government's codes are built into a file of their own, `data\laws\local\<state id>\<place>.sqlite`
(`data\laws\local\us-la\place-2255000.sqlite`), in the law tree layout below, and a builder touches only the files of
the governments it builds. `laws\local\gather_local.py` then copies a state's government files, unchanged, into
`data\laws\us-<state>-local.sqlite`, the one file per state the website loads. Each file's meta carries `place_names`
(`{"us-la/place-2255000": "New Orleans"}`), which the website uses to name the place. A section number the
government repeats in each article is cited with its article (`City of Baltimore, Md., Code, Article 1, § 1-1`), as
the government cites it.

Hearings: `<jurisdiction>/hearing-<yyyymmdd>-<body>`, where `<body>` is the committee or chamber's name as the
legislature gives it, lowercased with every run of other characters turned into `-`; a second or third recording
of the same body that day ends `-2`, `-3`. Example: `us-oh/hearing-20260304-senate-finance-committee`.

## Law tree file: `data\laws\<jurisdiction>.sqlite`

```sql
CREATE TABLE codes (
  code_id TEXT PRIMARY KEY,      -- 'us-in/ic'
  jurisdiction TEXT NOT NULL,    -- 'us-in'
  name TEXT NOT NULL,            -- 'Indiana Code'
  kind TEXT NOT NULL,            -- 'statutes' | 'rules' | 'constitution'
  source TEXT,                   -- who published the copy we read
  source_url TEXT,
  current_to TEXT,               -- date or session the text is current to, as the source states it
  built_at TEXT,
  builder TEXT,                  -- script that built it
  notes TEXT
);
CREATE TABLE nodes (
  id TEXT PRIMARY KEY,           -- address as above
  code_id TEXT NOT NULL,
  parent_id TEXT,                -- the parent node's id; top level nodes point to the code_id
  level TEXT NOT NULL,           -- 'title', 'article', 'chapter', 'section', 'part', 'subpart', ...
  number TEXT,                   -- number at this level as printed: '36', '7', '4', '201'
  cite TEXT,                     -- official cite of this node: 'IC 36-7-4-201'; containers too: 'IC 36-7-4'
  heading TEXT,
  text TEXT,                     -- the node's own words (sections); NULL for pure containers
  ord INTEGER NOT NULL,          -- order among siblings, from 0
  depth INTEGER NOT NULL,        -- 1 for top level
  status TEXT,                   -- 'in force' | 'repealed' | 'expired' | 'reserved' | 'transferred' | 'voided' |
                                 -- 'vacated' | 'abolished' | NULL if unknown
  source_url TEXT,               -- address of this node on the official site, when one exists
  current_to TEXT
);
CREATE INDEX nodes_parent ON nodes(parent_id, ord);
CREATE INDEX nodes_cite ON nodes(cite);
CREATE INDEX nodes_code ON nodes(code_id, depth);
CREATE VIRTUAL TABLE nodes_fts USING fts5(cite, heading, text, content='nodes', content_rowid='rowid',
  tokenize='porter unicode61 remove_diacritics 2');
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
```

Rules: keep the official wording exactly (no summaries in `text`); keep repealed and reserved units as nodes with
their status so numbering has no holes; a builder reruns from scratch and writes a new file, then swaps it in.

## Places file: `data\places\places.sqlite` (built from the place files in `tocqueville\places\`)

```sql
CREATE TABLE places (
  id TEXT PRIMARY KEY,           -- 'us-in/county-18017'
  name TEXT NOT NULL,            -- 'Cass County'
  kind TEXT NOT NULL,            -- 'state' | 'county' | 'city' | 'town' | 'village' | 'borough' | 'township' | ...
  state TEXT NOT NULL,           -- 'IN'
  county_id TEXT,                -- for cities, towns and townships: the county they sit in (first one if several)
  geoid TEXT, cog_id TEXT,       -- Census GEOID and Census of Governments id
  population INTEGER, lat REAL, lon REAL,
  zoning TEXT,                   -- 'yes' | 'partly' | 'no' | 'unknown'
  code_host TEXT, code_url TEXT, -- where its code of ordinances lives
  agendas_url TEXT, video_url TEXT,
  boards TEXT,                   -- JSON list of {name, kind, url}
  saved TEXT,                    -- JSON {code: bool, meetings: n, transcripts: n}
  gaps TEXT,                     -- JSON list, e.g. ["code", "boards", "agendas", "video"]
  sources TEXT,                  -- JSON list of {url, checked, by}
  updated TEXT
);
```

## How to download it: vendor guides, the `get` block and the three stages

Each government's code, agenda page and meeting video moves through three stages, and so does each body of law and
each hearing body in a state file:

1. **mapped**: its address is in the file, with a source and date;
2. **ready to download**: a script can download it, shown to work;
3. **saved**: the project holds a copy (`saved` in a place file, `held` in a state file; only the project's tools
   write these).

An address is ready in one of two ways. A **vendor guide** in `tocqueville\places\vendors.yaml` covers every address
on that vendor at once: a code entry whose `host`, or an agendas or video block whose `platform`, names a vendor
the guide lists (or whose address matches the guide's `url_match`) is ready when the guide's `works` is
`by script` or `by script, limited`. Its other values are `asks scripts to stay away`, `refuses scripts` and
`not tested yet`, and those addresses stay mapped only. `places\VENDORS.md` is written from the file.

An address no guide covers (most often the government's own site) is ready when it carries a `get` block, written
by a helper who downloaded one sample with the steps it gives:

```yaml
codes:
- what: zoning ordinance
  url: https://www.example-town.gov/files/zoning-ordinance-2024.pdf
  host: own site
  source: https://www.example-town.gov/planning
  checked: '2026-10-28'
  by: github:your-user-name, with an AI assistant
  get:
    how: files                   # whole file | data feed | web pages | files | video | cannot
    steps: The planning page links each chapter as its own PDF; download every link under "Zoning Ordinance".
    formats: PDF
    sample: https://www.example-town.gov/files/zoning-ordinance-2024-chapter-1.pdf   # one thing downloaded
    tried: '2026-10-28'          # the day the steps were tried
    blocks:                      # with how: cannot, what stops it: sign in required | human check | refused |
                                 # asks scripts to stay away | nothing to download
    source:                      # optional: a page that explains the download (an API's documentation)
    by: github:your-user-name, with an AI assistant
    note:
```

`get` may sit on a code entry, the agendas block and the video block of a place file, and on a body of law, a
chamber, a committee or an agency in a state file. A state file's body of law is also ready when `bulk.status` is
`found`; a chamber's, committee's or agency's hearings are ready when `download` is `'yes'` or a vendor guide
covers the video host. `placelib.stages()` and `placelib.state_stages()` compute the stages; `build.py` writes them
into the map's data and `readmes.py` into each state's `README.md`.

## The AI connector's tools (names fixed so every builder can target them)

- `search(query, jurisdiction?, code?, limit?)` words search over law nodes (later hearings too)
- `browse(address)` the children of a node or code, in order, with cite and heading
- `read(address, whole?)` one node's text, or with `whole` the node and everything under it assembled in order
- `packet(address)` what an answer resting on one section depends on (the definitions, applicability and exemption
  pieces beside it, the federal rules and sections it cites), ending with what the answer must address
- `check(draft, read?, jurisdictions?, packet_for?)` a draft answer checked before it is given: quotes word for word,
  cites read, figures quoted, the copy's date given, the packet's list addressed
- `place(name_or_id)` what Tocqueville holds for a place, and its gaps
- `gaps(state?, kind?, limit?)` places with gaps, biggest first
- `hearings(place?, query?, since?)` and `transcript(id)` once the hearing set exists

## State and federal files: `tocqueville\places\data\<ST>\state-<FIPS>-<name>.yaml`

One file per state and the District of Columbia (`data\FL\state-12-florida.yaml`), and one for the federal
government (`data\US\federal-united-states.yaml`), beside the state's place files. They record the jurisdiction's
own sources, the top of the map that the place files continue below. The local governments' scripts skip them
(`placelib.iter_files`); `placelib.iter_state_files` reads them; `check.py` checks them; `build.py` loads them into
the `sources` table of `data\places\places.sqlite`; `make_state_files.py` made them from the October 2026 research
spreadsheets and the built law files. Every filled entry carries `source`, `checked` and `by`, as in a place file.

```yaml
id: us-fl                        # 'us' for the federal file
name: Florida
kind: state                      # state | federal
state: FL                        # 'US' for the federal file
census: {geoid: '12'}
law:                             # each body of law: statutes | agency rules | constitution | rules register | ...
- what: statutes
  name: Florida Statutes
  publisher: Florida Legislature
  url: http://www.leg.state.fl.us/Statutes/          # the official address
  contents, unit, link_pattern, example, pages, format, current_through   # how the official pages are laid out
  bulk: {url, status: found | none found, format, note}                   # an official whole-code download
  terms: {text, url}                                                     # terms of use as the site states them
  crawl_delay, blocks, note
  source, checked, by
  held:                          # what the project holds
    status: built                # built | downloaded, not laid out | not gathered | no free official copy |
                                 # not published as a whole code | none exists
    codes: [us-fl/fs]            # the law tree codes in data\laws
    sections: 24993              # sections with text
    current_to: The 2026 Florida Statutes
    built: '2026-10-22'
legislature:                     # one entry per chamber (and joint or interim committees)
- body: House of Representatives
  website, schedule, bills_listed, next_session
  hearings_video: {platform, url, example, status}
  floor_video: {platform, url, example, status}
  organized, find_one, youtube, feed, captions, download, archive_from, live, access, note
  source, checked, by
  committees:
  - {name, still_meets, url, schedule, video: {platform, url, example, captions, access}, note, source, checked, by}
agencies:                        # utility commission (and other agencies whose meetings matter)
- {name, kind: utility commission | other, url, holds_meetings, calendar, dockets_listed, meetings_video,
   hearings_video, organized, youtube, feed, captions, download, archive_from, live, access, note,
   source, checked, by}
feeds:                           # official data services and bulk files
- {for, name, kind, carries, key, terms, url, example, kept_up, note, source, checked, by}
updated: '2026-10-26'
```

## Hearings map and hearing folders

`tocqueville\hearings\legislatures.yaml` is the hearings map: one entry per state legislature and one for Congress
(`id`, `state`, `name`, `where`, `note`, `easier`, `pages`, `pages_checked`, `routes`, `checked`, `by`), where
`easier` says what the legislature or its video host could do to make its recordings easier to get. Each route is one way
a recording can be had: `chamber`, `host`, `finds`, `address`, `gives`, `transcript`, `works`, `robots`, `tried`,
`note`. `works` takes the vendor guides' values plus `sign in required`, `human check`, `nothing to download` and
`not settled`; every route gives its steps and address pattern however hard it is, and Tocqueville's own tools
download only from `by script` and `by script, limited`. The file's header defines each field,
`hearings\make_map.py` checks it and writes `hearings\LEGISLATURES.md` from it, and `hearings\README.md` says how to
add to it. The state files' `legislature` blocks remain the gap map's record of each chamber and committee; a route
shown to work there also gets a `get` block on that chamber, as above.

`hearings\capture.py` turns one recording into a folder `data\hearings\<jurisdiction>\hearing-<yyyymmdd>-<body>\`:

- `transcript.txt`: a heading, then paragraphs, each starting with its time `[hh:mm:ss]`;
- `segments.json`: `[{start, end, text}]`, times in seconds from the start of the recording;
- `metadata.json`: `id`, `jurisdiction`, `body`, `date`, `title`, `recording_url`, `page_url`, `platform`
  (YouTube | stream | file), `text_from` (automatic captions | captions written by a person | speech to text),
  `asr_model`, `asr_device`, `seconds`, `words`, `quote_safe` (true only for captions a person wrote), `captured`,
  `tool`;
- `source.*`: the captions or speech to text output, unedited.

The hearing set builder will load these folders into `data\hearings\hearings.sqlite` for the connector's
`hearings` and `transcript` tools.

`data\hearings\hearings.sqlite` (schema in `meetings\localview\build_hearings.py`): `meetings` (one row per
recording: `id`, `place_id`, `place_name`, `state`, `place_match`, `body`, `date`, `date_basis`, `title`,
`agenda_url`, `video_url`, `bills`, `transcript_status`, `transcript_note`, `words`, `duration_seconds`, `source`,
`source_id`), `transcripts`, `transcript_pieces` (in order; `start_seconds` is empty when the captions carry no
times), `hearing_markers`, `hearing_bills`, `sources` (each collection loaded, its license and version) and word
indexes `meetings_fts` and `transcript_fts`. A local meeting's id is `<place id>/hearing-<yyyymmdd>-<body>`. Its
first source is LocalView (public domain): 306,136 local meeting videos from about 1,000 governments, 2008 to May
2026, with their YouTube automatic captions, loaded from LocalView's own files (Tocqueville never reads YouTube).

## Meeting video fields, hand-backs and the automated review

A place file's `video` block may also say how the recordings are kept, `organized`: one recording per meeting | one
recording per day | livestream archive | live only, no recordings kept | other, and whether they carry words,
`captions`: captions on the video | the government's own transcript | none | could not tell. Its `url` is the page
that lists every recording, never one recording.

A hand-back is a YAML list, one item per government: its `id` and only the blocks filled (`website`, `zoning`,
`codes`, `boards`, `agendas`, `video`), with no `by`. `places\apply_submission.py` adds it to the files (filling
blanks, adding entries, adding `get`, `organized` and `captions` to an entry already held for the same address, never
overwriting a different fact), credits the GitHub account that submitted it, and runs `places\review.py`. The
review gives each added fact one of confirmed | needs a person | problem, and the change one of passed | needs a
person | changes needed.

## Changes

- 17 Nov 2026: local codes are built one file per government (`data\laws\local\<state id>\<place>.sqlite`) and
  gathered into the state's `us-<state>-local.sqlite` by `laws\local\gather_local.py`, so rebuilding one city touches
  no other and two builders can add governments in one state; the gathered files came out identical to the earlier
  ones. Local law files carry `place_names` in their meta. Agreed by the project owner.

- 13 Nov 2026: `confirmed_by` and `confirmed` on any fact block of a place or state file. A person who checks a
  finding from a script or an open dataset on its official page writes them under its `by`, which stays, so both keep
  their credit (`placelib.is_checked`, `check.py`, `apply_submission.py`, `review.py`). The map game counts six pieces
  per government (`placelib.pieces`: website, agendas, video, boards, code, zoning), each blank, found or checked, and
  `placelib.helpers` counts a confirmation as a move. Asked for by the project owner for the public website.

- 12 Nov 2026 (later): a place file's `census` block also carries `gnis`, the federal Geographic Names code from
  the Census Gazetteer, and `ocd_id`, the Open Civic Data identifier (opencivicdata/ocd-division-ids, CC0), so
  other civic projects' records join by key (`places\add_place_keys.py`). `places\record_saved.py` sets `saved`
  from the meetings and local codes Tocqueville holds. Facts taken from MyTown carry its credit in `by`, as its
  license (CC BY 4.0) requires. The project owner agreed to all of these on 12 Nov 2026.

- 12 Nov 2026: local codes under their place id (Addresses, above), built first for Baltimore, San Mateo and American
  Canyon from the codes they publish through Open Law Library (`laws\local\build_open_law_library.py`); and the
  hearings file's schema, first filled from LocalView (`meetings\localview\`). The project owner asked to start building the
  database from the open sources in the similar projects report.

- 12 Nov 2026: the hearings map, the hearing address and the hearing folder (section above), and the vendor guide
  for Invintus; the Sliq Harmony guide now says its hosts ask scripts to stay away. Asked for by the project owner. Later the same
  day, at his direction, every route gives its full steps and address pattern, account routes say how they work for
  an account holder, and each entry gains `easier`.

- 30 Oct 2026: the connector's `packet` and `check` tools added (section above), which do by script the research
  and checking the instructions used to ask for. Agreed by the project owner and put online 31 Oct 2026.

- 28 Oct 2026: video `organized` and `captions`; hand-backs through a GitHub issue form; the automated review
  (`places\review.py`, `.github\workflows\review-pull-request.yml` and `hand-back.yml`); task files from the map page.
  Agreed by the project owner.

- 28 Oct 2026: the three stages (mapped, ready to download, saved), the vendor guides (`places\vendors.yaml`) and
  the `get` block added (section above), with a read me for each state's folder and the stages on the map page.
  Agreed by the project owner.

- 26 Oct 2026: state and federal files added to the gap map (section above), and the `sources` table to
  `places.sqlite`, so the whole map, from federal law down to each township, lives in one place. Agreed by the project owner.

- 25 Oct 2026: `status` may also be 'transferred', 'voided', 'vacated' or 'abolished', the words the Indiana
  Administrative Code prints for units moved to another title, voided or vacated by a court or by law, or belonging
  to an abolished agency. Agreed by the project owner.
- 25 Oct 2026: `site\` added to the folder layout (the website and the web connector), as the project owner asked.
