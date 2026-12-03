# How to map the six code hosts

Most American towns and counties do not publish their code of ordinances themselves. They pay a code publisher,
and the publisher keeps the code on its own website. Six such websites (the project calls them hosts) hold nearly
every code the map has found so far. This page sets out, for each host, how to find every government it serves,
how a code is laid out on it, what way of getting the text is allowed today, what the library would have to build
to read it, and how many governments that one piece of work would cover. It ends with a ranking and with the
questions still open, each marked **Open question** so that anyone who knows the answer can send it.

Everything here comes from the project's own records (the download guides in [places/VENDORS.md](places/VENDORS.md),
the counts in [SUGGESTIONS.md](SUGGESTIONS.md) and the place files) and, for the two hosts whose rules let programs
in, from one page read politely on 3 December 2026. The project sent no request to the four hosts that refuse
programs or ask them to stay away.

## The six hosts at a glance

The counts are the governments whose place file names a code on that host, as of 3 December 2026 (SUGGESTIONS.md).

| Host | Owner | Governments | May a program read the codes? | What the library has to build |
|---|---|---|---|---|
| eCode360 | General Code, now ICC Code Solutions | 3,877 | Yes, by the site's rules; see the caution below | A new web page reader |
| American Legal Publishing | Appears to be ICC Code Solutions as well (Q3) | 2,497 | No. It refuses programs | Nothing yet: no allowed route |
| Municode Library | CivicPlus | 1,766 | No. A person saves each code's PDF by hand | The existing PDF builder, made general |
| Municipal Code Online | CivicPlus | 48 | Yes | A small new web page reader |
| Code Publishing Company | Appears to be General Code (Q4) | 43, perhaps 157 (Q4) | No. It refuses programs | Nothing yet: no allowed route |
| enCodePlus | enCodePlus | 20 | It asks programs to stay away | Nothing yet: no allowed route |

Two companies stand behind five of the six hosts. CivicPlus owns Municode and Municipal Code Online. General Code
owns eCode360, and General Code's own public customer list also links codes on American Legal and Code Publishing,
which suggests those two now belong to the same group. If that is right, one agreement with ICC Code Solutions
could open about 6,400 codes and one with CivicPlus about 1,800.

## eCode360

**Finding every government it serves.** General Code posts one public page listing every government whose code it
publishes, by state and county: https://www.generalcode.com/source-library/ . Its rules let programs read it, and
the project read it in full on 3 December 2026 (6,600 entries, of which 3,937 are eCode360 codes). Nothing more is
needed to find eCode360's customers. The list should be read again every few months to catch new ones.

**How a code is laid out.** Each code has a short id, and its address is `https://ecode360.com/<code id>`, for
example `https://ecode360.com/AL3660` for Albany County, New York. That page is the table of contents. On 3
December 2026 it came back as an ordinary web page with every chapter already in it (79 chapter titles for Albany
County), each linking to `/<number>`, where the number is a section id unique across the whole site. A chapter or
section is addressed the same way, `https://ecode360.com/<section id>`. A section's own page draws its text with
JavaScript, but its print view carries the text: `https://ecode360.com/print/<code id>?guid=<section id>`, and
printing a chapter's id gives the whole chapter. Local laws adopted but not yet placed in the code are PDF files
under `/<code id>/laws`. eCode360 also offers a PDF of a whole code, but the page marks that download as needing a
signed in account, so it is closed to the project, which never signs in.

**What route is allowed today.** The robots rules let ordinary programs read everything except a few
administrative paths, and the project's tools read about 2,100 eCode360 codes this way in October 2026. The same
rules turn away AI crawlers by name and carry a "content signal" stating search=yes, ai-train=no, use=reference,
which the file presents as a condition of using the site. The library does not train AI models, and laying codes
out so that people's assistants can read and cite them looks like reference use, but the company has not said so.
Whether to download eCode360 codes in bulk is therefore the project owner's decision (Q1), and until it is made the
project takes no more than a single sample. Not allowed: signing in for the PDF download, using an AI crawler's
name, or going faster than one request a second.

**What the library would need to build.** A new reader: it reads a code's table of contents page, takes the print
view of each chapter one at a time, and turns the chapters and sections into the library's law tree, the layout
every local code in the library follows. No existing builder fits, because eCode360 serves web pages rather than a
PDF or the files Open Law Library gives. The format is the same for all 3,877 codes, so one reader covers them all.
Writing the reader and a checker like the Municode one is a few days of work. Downloading every code at one request
a second, one code at a time, with pages taking about four seconds to answer, would take two to three weeks of
steady running.

**Governments covered: 3,877.**

## Municode Library

**Finding every government it serves.** Municode shows a list of its clients for each state at
`https://library.municode.com/<state>`, but the page is drawn in the browser, and the data service behind it
(`api.municode.com`) refused the project's program on 28 October 2026 and put up a human check on 17 November. In
October, before the refusal, the project took Municode's client list through that service, so the map already holds
1,766 Municode codes. **Open question (Q5):** could a person save each state's client page by hand, about 50 pages,
so that a program can compare them offline with what the map holds?

**How a code is laid out.** A code's address is `https://library.municode.com/<state>/<client>/codes/<code>`, for
example `.../va/accomack_county/codes/code_of_ordinances`. A chapter or section is that address with
`?nodeId=<node>`. The library page offers a "Download Publication PDF" button that saves the whole code as one file
with real text and an outline (New Orleans, 2,968 pages). The PDF is the printed looseleaf edition and can trail the
online copy by a supplement or two. The data service, when it answered, gave each part of a code as HTML.

**What route is allowed today.** Only a person in a browser, saving one code's PDF at a time with the page's own
button, stopping at any human check. No program may read the library pages or the data service, and the project
does not retry under another name. A second route would be permission from CivicPlus (Q6).

**What the library would need to build.** The builder already exists: the library's own building tools read the
New Orleans PDF this way, and a checker compares the result with the PDF four ways. Today each
government needs an entry naming its PDF and the page ranges that hold the code and charter, set by hand. Making
the builder find those ranges itself, and testing it on a handful of codes from different states (Municode's
layout varies a little between clients), is one to two days of work. After that the cost is a person's time: a few
minutes per code to save the PDF and note where and when it came from. At that rate the 1,766 codes are roughly 90
hours of a person's work, so it makes sense to start with the largest governments.

**Governments covered: 1,766**, with about 145 million residents between them (this counts a county's residents and
its towns' residents separately, so it overstates the people served). Municode holds more of the largest counties
than any other host, including Los Angeles, Cook, Orange, Miami-Dade and Riverside.

## American Legal Publishing

**Finding every government it serves.** General Code's public list now links 2,463 American Legal codes, and the map
holds 2,497. The project did not need to send American Legal a single request for these. **Open question (Q7):**
does American Legal post a fuller customer list of its own that a person could save by hand?

**How a code is laid out.** A code's address is `https://codelibrary.amlegal.com/codes/<client>/latest/overview`,
for example `.../codes/oxfordia/latest/overview`. The project has not seen past that page, because the site sits
behind a Cloudflare challenge that stops programs, so how a chapter and a section are addressed, and whether a PDF
or print view exists, are not known from the project's own records. **Open question (Q8):** how are sections
addressed in American Legal's library, and does it offer a print view or a PDF export to readers?

**What route is allowed today.** No program route. The project never passes or works around the challenge. A person
can read a code in a browser. Many governments also post their own PDF of the code or of their zoning ordinance;
where they do, that copy is recorded as a separate code entry on the government's own site and can be read under
that site's own rules. The real route is permission from the owner (Q2, Q3).

**What the library would need to build.** Nothing until a route exists. If permission came as web pages, a new reader
of about the size of the eCode360 one; if it came as files, a reader for whatever format they send.

**Governments covered: 2,497**, including New York City, Los Angeles, Chicago and San Diego County.

## Municipal Code Online

**Finding every government it serves.** Each government has its own address,
`https://<government>.municipalcodeonline.com`. The main site, which might list customers, timed out twice on 3
December 2026, so no customer list has been read. The map holds 48. **Open question (Q9):** does CivicPlus post a
list of the governments on this platform?

**How a code is laid out.** One page read on 3 December 2026 (Wickenburg, Arizona) showed how it works. The code's
address is `https://<government>.municipalcodeonline.com/book?type=ordinances`. The table of contents is a tree
filled from `/book/expand?type=ordinances`, which returns the parts of the code one level at a time. A section is
named by its section name, and its print view, which carries the text, is
`/book/print?type=ordinances&name=<section name>`. The platform calls itself self publishing software: the
government publishes its own code through it. The site had no robots file (it answered "not found"), which leaves
programs free to read it.

**What route is allowed today.** By program, politely, one request every two seconds, as the download guide says.

**What the library would need to build.** A small new reader that walks the table of contents and prints each part:
about a day of work, and the download of all 48 codes is a few hours.

**Governments covered: 48**, including Utah County, Utah and Adams County, Colorado.

## Code Publishing Company

**Finding every government it serves.** General Code's list links 27 codes on `codepublishing.com` and 145 on sites
whose names end in `.codes`, such as `bethel.municipal.codes`, `humboldt.county.codes` and `clarkdale.town.codes`.
The map holds 43 on codepublishing.com and 114 on `.codes` sites, which earlier helpers filed under "another host".
Because General Code's list treats both as its own, the `.codes` sites look like Code Publishing's newer home.
**Open question (Q4):** are the `.codes` sites Code Publishing Company's, and is Code Publishing part of General
Code? If yes, the map should file those 114 under Code Publishing, which would give it 157 codes, among them
Phoenix and Snohomish County.

**How a code is laid out.** On the older site a code's address is `https://www.codepublishing.com/<ST>/<Place>/`, for
example `.../WA/Elma/`. On the newer sites it is `https://<place>.municipal.codes/` (or `.county.codes`,
`.town.codes`, `.borough.codes`). The project knows nothing more about either layout, because codepublishing.com
answered a program with 403 Forbidden even for its robots file, and the project has sent no request to the `.codes`
sites.

**What route is allowed today.** No program route on codepublishing.com. For the `.codes` sites the question is open
until someone reads their robots rules; the project will do that once, politely, only if Q4 shows they are a host
worth a guide. Otherwise the government's own copy, or permission (Q2).

**What the library would need to build.** Nothing yet.

**Governments covered: 43, or 157 with the `.codes` sites.**

## enCodePlus

**Finding every government it serves.** Unknown. **Open question (Q10):** does enCodePlus name its clients anywhere
public, such as a client map or case studies, that a person could save by hand?

**How a code is laid out.** A code's address is `https://online.encodeplus.com/regs/<client>/`, for example
`.../regs/guilfordcounty-nc/`. One address in the map shows an export link,
`/regs/<client>/export2doc.aspx?pdf=1&tocid=<part>`, which suggests a reader can save a part of the code as a PDF.

**What route is allowed today.** The robots rules close everything under `/regs/` to every program, so no program
reads it. A person can use the export link in a browser, one code at a time.

**What the library would need to build.** If a person saves the PDFs, a PDF reader along the lines of the Municode
builder, set up for enCodePlus's page layout: a day or two. Not worth it for 20 codes unless they are large.

**Governments covered: 20**, though they include Fairfax County, Virginia and Prince George's County, Maryland.

## The 482 codes on governments' own sites and the 217 on other hosts

These two groups do not hide a seventh host.

The 482 own site codes are nearly all counties (468), most of them county zoning ordinances recorded during the
project's county zoning research in October 2026. About a third are PDF files. The most common pattern is CivicPlus's
website software for governments, whose files sit at `/DocumentCenter/View/<number>` (74 entries), but each of
those is a file on the government's own website under that government's own robots rules, not a code host. Five
are on eLaws and two are single ordinances downloaded from Municode's ordinance store.

Of the 217 on other hosts, 114 are the `.codes` sites described under Code Publishing. The rest are scattered: 13
PDF files on Revize (another website builder for governments), 11 PDF files in cloud storage, a few planning agency
sites and one Google Drive file. The project found no ClerkBase codes at all.

So the only group large enough to deserve a guide is the `.codes` sites, and it probably belongs under Code
Publishing rather than standing alone. What the other entries share is that many are plain PDF files. A single
reader for "a code kept as one PDF" (the Municode builder, loosened) could take many of them, one at a time, each
under its own site's rules.

## Ranking

The table weighs the governments each piece of work would cover against the effort, and against whether the work
is allowed today.

| Rank | Host | Governments | Effort | Allowed today? |
|---|---|---|---|---|
| 1 | eCode360 | 3,877 | A few days to build, two to three weeks to download | Yes by the rules, once the project owner decides (Q1) |
| 2 | Municode | 1,766 | One to two days to build, then a person's time per code | By hand only |
| 3 | American Legal | 2,497 | A few days once a route exists | No; needs permission |
| 4 | Municipal Code Online | 48 | About a day, a few hours to download | Yes |
| 5 | Code Publishing | 43 to 157 | Unknown | No; needs permission |
| 6 | enCodePlus | 20 | A day or two, plus a person's time | By hand only |

Do eCode360 first. It is the largest host, its rules allow programs, one reader covers every code on it, and the
customer list is already read. It waits only on the project owner's decision about the company's stated wish that
its pages not be used to train AI.

Municode comes second, even though American Legal holds more governments, because Municode has an allowed route
today and the builder already exists, and its codes include the largest counties in the country. Start with the
largest governments and work down.

American Legal ranks third because nothing can be done without permission. The best single step for it is a letter
to ICC Code Solutions, which seems to own eCode360, American Legal and Code Publishing alike, asking for permission
or a bulk file for all three. Ask CivicPlus the same for Municode and Municipal Code Online.

Municipal Code Online is small, but it is allowed and quick, so it makes a good first test of the library's local
code reading from web pages while the larger decisions wait.

## Open questions

Answer any of these by opening an Issue in this repository and choosing "Suggest a better way to find or map
these", naming the question number and the official page that answers it.

- **Q1.** For the project owner: may the project download eCode360 codes in bulk, given the company's content signal
  (ai-train=no, use=reference)?
- **Q2.** Does ICC Code Solutions offer a nonprofit library permission, a data agreement or bulk files for its
  codes?
- **Q3.** Does American Legal Publishing now belong to ICC Code Solutions, as General Code's customer list suggests?
  Which official page says so?
- **Q4.** Are the `.codes` sites (`municipal.codes`, `county.codes`, `town.codes`, `borough.codes`) Code Publishing
  Company's, and is Code Publishing part of General Code?
- **Q5.** Could a person save Municode's state client pages by hand, so a program can compare them offline?
- **Q6.** Does CivicPlus offer permission or bulk files for Municode and Municipal Code Online to a nonprofit
  library?
- **Q7.** Does American Legal post a fuller customer list of its own?
- **Q8.** How are sections addressed in American Legal's library, and does it offer a print view or PDF export?
- **Q9.** Is there a public list of the governments on Municipal Code Online?
- **Q10.** Does enCodePlus name its clients anywhere public?
