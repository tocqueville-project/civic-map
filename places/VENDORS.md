# Download guides, one per vendor

Most local governments post their code, their agendas and their meeting video on one of a few vendors'
sites. Each guide below says, once for every government on that vendor, how a script downloads it
politely, so a place file only has to name the vendor and the address. Where a vendor refuses scripts or
asks them to stay away, the guide says so, and nobody works around it.

This page is written from `vendors.yaml` by `readmes.py`. To add or correct a guide, edit
`vendors.yaml` and follow part 2 of [AGENTS.md](../AGENTS.md).

| Vendor | Serves | Governments on it | Can a script download it? |
|---|---|---|---|
| [eCode360 (General Code, now ICC Code Solutions)](#ecode360) | codes | 3,836 | a script can download it |
| [Municode Library (CivicPlus)](#municode) | codes | 1,766 | the vendor refuses scripts |
| [American Legal Publishing (Code Library)](#american-legal) | codes | 799 | the vendor refuses scripts |
| [Code Publishing Company](#code-publishing) | codes | 26 | the vendor refuses scripts |
| [enCodePlus](#encodeplus) | codes | 20 | the vendor asks scripts to stay away |
| [Municipal Code Online (CivicPlus code library)](#municipal-code-online) | codes | 48 | a script can download it |
| [CivicPlus Agenda Center](#civicplus-agenda-center) | agendas | 2,154 | a script can download it |
| [CivicClerk (CivicPlus)](#civicclerk) | agendas, video | 715 | a script can download it |
| [Legistar (Granicus)](#legistar) | agendas, video | 282 | a script can download it |
| [Granicus video (ViewPublisher)](#granicus) | video, agendas | 159 | a script can download it, within limits |
| [Swagit (Granicus)](#swagit) | video | 63 | a script can download it |
| [PrimeGov](#primegov) | agendas, video | 27 | the vendor asks scripts to stay away |
| [BoardDocs (Diligent)](#boarddocs) | agendas | 22 | the vendor refuses scripts |
| [eSCRIBE](#escribe) | agendas, video | 42 | a script can download it |
| [SuiteOne Media](#suiteone) | video, agendas | 16 | a script can download it |
| [Cablecast](#cablecast) | video | 21 | a script can download it |
| [YouTube](#youtube) | video, agendas | 3,940 | a script can download it, within limits |
| [Facebook](#facebook) | video | 93 | the vendor refuses scripts |
| [Vimeo](#vimeo) | video | 67 | a script can download it, within limits |
| [Sliq Harmony (legislature video)](#sliq) | video | 0 | the vendor asks scripts to stay away |
| [Invintus (public affairs video platform)](#invintus) | video | 1 | the vendor asks scripts to stay away |
| [State public affairs TV channels](#state-public-affairs-tv) | video | 0 | not worked out yet |
| [Municode Meetings (CivicPlus)](#municode-meetings) | agendas, video | 87 | not worked out yet |
| [IQM2 (Granicus Meeting Portal, also called MinuteTraq)](#iqm2) | agendas, video | 54 | not worked out yet |
| [BoxCast](#boxcast) | video | 3 | not worked out yet |
| [TelVue (community TV video player)](#telvue) | video | 18 | not worked out yet |
| [Zoom cloud recordings](#zoom) | video | 9 | the vendor asks scripts to stay away |
| [Google Drive files](#google-drive) | video, agendas | 7 | not worked out yet |
| [Utah Public Notice Website](#utah-public-notice) | video, agendas | 21 | a script can download it |

<a id="ecode360"></a>

## eCode360 (General Code, now ICC Code Solutions)

**Serves:** codes. **Can a script download it?** A script can download it. **Formats:** HTML, PDF.

1. The code's address is https://ecode360.com/<code id>, for example https://ecode360.com/AB1234.
2. The code's table of contents is that page. Each chapter and section has its own number (the section id).
3. A section page draws its text with JavaScript, but its print view carries the text itself:
   https://ecode360.com/print/<code id>?guid=<section id>, or the section address with ?print=true.
   Printing a chapter's id gives the whole chapter.
4. Local laws adopted but not yet in the code are PDFs under /laws/ (some are scans with a poor text layer).

**Pace.** One request a second at most, one code at a time. Pages answer in about four seconds.

**Robots rules.** Allows ordinary scripts (User-agent: *, Allow: /) except /admin, /archives, /attachment, /dashboard, /documents and /output. Blocks AI crawlers by name (ClaudeBot, GPTBot, CCBot, Google-Extended and others) and states a content signal of search=yes, ai-train=no, use=reference. Read 28 Oct 2026.

**Before you download.** The vendor says it does not want its pages used to train AI. The project's downloader uses its own name, not an AI crawler's, and the rules allow it; whether to download eCode360 codes in bulk is the project owner's decision, so helpers record the address and the project downloads.

**Last shown to work.** The project's code tools opened eCode360 searches, section print views and law PDFs by script from 9 to 11 Oct 2026 (about 2,100 codes).

Source: [https://ecode360.com/robots.txt](https://ecode360.com/robots.txt), read 2026-10-28. Covers place files whose code `host` is `ecode360`.

<a id="municode"></a>

## Municode Library (CivicPlus)

**Serves:** codes. **Can a script download it?** The vendor refuses scripts. **Formats:** HTML, PDF.

On 28 Oct 2026 the data service below answered a script that named the Tocqueville Project with 403
Forbidden, so the project stopped asking it and did not retry under another name. On 17 Nov 2026 it
answered a plain script with a human check (403, a Cloudflare "Just a moment" page), so the project
stopped again. Until Municode allows it again (or grants permission), a script records each code's address
only. The steps below are how the data service worked on 9 Oct 2026, kept for when it does.

A person in a browser can still take a whole code as one file. On the code's library page, the download
icon in the strip down the left edge opens "Download Publication PDF", and one button saves the whole
publication (New Orleans, 17 Nov 2026: 2,968 pages, 49 MB, real text with an outline). The PDF is the
printed looseleaf and can be a supplement behind the online copy: New Orleans's PDF was Supplement 117
(through Ordinance 30726, adopted 6 Aug 2026) while the page showed Supplement 118 Update 2 (through
Ordinance 30789, adopted 1 Oct 2026). Take it by hand, one code at a time, and stop at any human check.

1. The library page (library.municode.com/<state>/<client>/codes/<code>) is drawn in the browser and has
   refused scripts before. Use the public data service behind it instead, at https://api.municode.com.
2. /Clients/stateAbbr?stateAbbr=XX lists a state's clients (governments) with their ids.
3. /ClientContent/<client id> lists the client's codes (each a product id).
4. /Jobs/latest/<product id> gives the current version (the job id).
5. /CodesContent?jobId=<job>&nodeId=<node>&productId=<product> gives a part of the code as HTML, with the
   parts after it. Start from the top node and follow the table of contents.
6. The address to cite is the library page with ?nodeId=<node>.

**Pace.** About four requests a second answered fine; keep to two a second or slower, one code at a time.

**Robots rules.** api.municode.com and library.municode.com both allow everything (User-agent: *, Allow: /). Read 28 Oct 2026.

**Before you download.** The library's own pages and its terms page refused or challenged scripts before, so the checker never opens library.municode.com; use the data service only.

**Last shown to work.** The project's code tools swept 701 Municode codes through the data service on 9 Oct 2026 (three workers, half a second apart, about 40 minutes). On 28 Oct 2026 one request for a state's client list (/Clients/stateAbbr?stateAbbr=IN) answered 403 Forbidden. On 17 Nov 2026 the same request for LA answered 403 with a human check, and the library page's own PDF button saved the New Orleans code in a browser.

Source: [https://api.municode.com/robots.txt](https://api.municode.com/robots.txt), read 2026-11-17. Covers place files whose code `host` is `municode`.

<a id="american-legal"></a>

## American Legal Publishing (Code Library)

**Serves:** codes. **Can a script download it?** The vendor refuses scripts. **Formats:** HTML.

The code library sits behind a Cloudflare challenge that stops scripts. Record the code's address; do not
try to get past the challenge. Many governments also post a PDF of their code or zoning ordinance on their
own site: if so, record that copy as a second code entry with host `own site` and a `get` block.

**Robots rules.** Not read; the site challenges scripts before any page.

**Last shown to work.** Refused the project's code tools on 9 Oct 2026.

Source: [https://codelibrary.amlegal.com/](https://codelibrary.amlegal.com/), read 2026-10-09. Covers place files whose code `host` is `american legal`.

<a id="code-publishing"></a>

## Code Publishing Company

**Serves:** codes. **Can a script download it?** The vendor refuses scripts. **Formats:** HTML.

The site answered a script with 403 Forbidden, even for its robots file. Record the code's address and look
for the government's own copy, as for American Legal.

**Robots rules.** The robots file itself answered 403 Forbidden on 28 Oct 2026.

**Last shown to work.** Not tested beyond the robots file.

Source: [https://www.codepublishing.com/robots.txt](https://www.codepublishing.com/robots.txt), read 2026-10-28. Covers place files whose code `host` is `code publishing`.

<a id="encodeplus"></a>

## enCodePlus

**Serves:** codes. **Can a script download it?** The vendor asks scripts to stay away. **Formats:** HTML.

The codes are under /regs/, which the robots rules close to every script. Record the code's address and look
for the government's own copy.

**Robots rules.** Disallow: /regs/ for every script. Read 28 Oct 2026.

Source: [https://online.encodeplus.com/robots.txt](https://online.encodeplus.com/robots.txt), read 2026-10-28. Covers place files whose code `host` is `encodeplus`.

<a id="municipal-code-online"></a>

## Municipal Code Online (CivicPlus code library)

**Serves:** codes. **Can a script download it?** A script can download it. **Formats:** HTML.

1. The code's address is https://<government>.municipalcodeonline.com/book?type=ordinances.
2. Section pages refused a script, but the print view opens:
   https://<government>.municipalcodeonline.com/book/print?type=ordinances&name=<section name>.
3. Walk the table of contents and print each part.

**Pace.** One request every two seconds.

**Robots rules.** The robots file did not answer on 28 Oct 2026 (timed out).

**Last shown to work.** The print view opened by script on 9 Oct 2026 (Montgomery County, Virginia and Sangamon County, Illinois).

Source: [https://www.municipalcodeonline.com/](https://www.municipalcodeonline.com/), read 2026-10-09. Covers place files whose code `host` is `municipal code online`.

<a id="civicplus-agenda-center"></a>

## CivicPlus Agenda Center

**Serves:** agendas. **Can a script download it?** A script can download it. **Formats:** PDF, HTML.

1. The government's Agenda Center (https://<site>/AgendaCenter) lists each board, and under it each meeting
   with links to its agenda and minutes.
2. Agenda and minutes files are at /AgendaCenter/ViewFile/Agenda/_<date>-<id> and
   /AgendaCenter/ViewFile/Minutes/_<date>-<id>, as PDF.
3. Adding ?html=true gives a web copy and ?packet=true the whole meeting packet. Read the agenda and minutes
   first; packets run to hundreds of pages.

**Pace.** One request every two seconds per site; honor each site's own robots rules, since every government's site is its own.

**Robots rules.** Each government's site has its own robots file; check it. civicplus.com itself allows everything (read 28 Oct 2026).

**Last shown to work.** The project's hearing tools read Agenda Centers by script for county boards from 13 to 19 Oct 2026.

Source: [https://www.civicplus.com/robots.txt](https://www.civicplus.com/robots.txt), read 2026-10-28. Covers place files whose `host` or `platform` is `CivicPlus`, `CivicEngage`.

<a id="civicclerk"></a>

## CivicClerk (CivicPlus)

**Serves:** agendas, video. **Can a script download it?** A script can download it. **Formats:** PDF, video.

1. The portal (https://<tenant>.portal.civicclerk.com) is drawn in the browser. Its public data feed is
   https://<tenant>.api.civicclerk.com/v1/Events, which lists each meeting with its published files and media.
2. A file is read from https://<tenant>.api.civicclerk.com/v1/Meetings/GetMeetingFileStream with the file's
   id.

**Pace.** One request every two seconds.

**Robots rules.** The portals' data feed has no robots file (www.civicclerk.com answered 404 for one on 28 Oct 2026).

**Last shown to work.** The project's hearing tools read about 90 counties' CivicClerk feeds on 18 Oct 2026.

Source: [https://www.civicclerk.com/](https://www.civicclerk.com/), read 2026-10-18. Covers place files whose `host` or `platform` is `CivicClerk`.

<a id="legistar"></a>

## Legistar (Granicus)

**Serves:** agendas, video. **Can a script download it?** A script can download it. **Formats:** JSON, PDF, video.

1. The calendar page (https://<client>.legistar.com/Calendar.aspx) is drawn in the browser. Granicus's public
   web service lists the same meetings: https://webapi.legistar.com/v1/<client>/events, which gives each
   meeting's agenda and minutes addresses (EventAgendaFile, EventMinutesFile) and its video link.
2. /v1/<client>/events/<id>/eventitems lists each agenda item, and /v1/<client>/matters the bills and items.
3. The client name is the first part of the portal's address.

**Pace.** One request a second.

**Robots rules.** The web service has no robots file (404 on 28 Oct 2026).

**Last shown to work.** The project's hearing tools read about 70 counties through the web service on 18 Oct 2026, and https://webapi.legistar.com/v1/seattle/events answered by script on 28 Oct 2026.

Source: [https://webapi.legistar.com/Home/Examples](https://webapi.legistar.com/Home/Examples), read 2026-10-28. Covers place files whose `host` or `platform` is `Legistar`.

<a id="granicus"></a>

## Granicus video (ViewPublisher)

**Serves:** video, agendas. **Can a script download it?** A script can download it, within limits. **Formats:** RSS, video.

1. Each view's archive page (https://<client>.granicus.com/ViewPublisher.php?view_id=<n>) has an RSS feed
   (ViewPublisherRSS.php?view_id=<n>) listing every clip with its title, date and player page.
2. The player page names the agenda and often the minutes.
3. The recordings' own media addresses answered scripts with 403 Forbidden in October 2026, so list the
   meetings and their files, but the audio cannot yet be had by script.

**Pace.** At least two seconds between requests (the robots rules ask for it).

**Robots rules.** Crawl-delay: 2; closes addresses with wtime, wmediaid and wchannelid in them. Read 28 Oct 2026.

**Before you download.** Each client's site sets its own robots rules. The Tennessee General Assembly's (tnga.granicus.com) and the Minnesota Senate's (mnsenate.granicus.com) say User-agent *, Disallow / and let in only a few search engines, read 12 Nov 2026, so their recordings stay mapped only. Read a client's robots file before listing its archive.

**Last shown to work.** The project's hearing tools read Granicus RSS feeds on 15 Oct 2026; media addresses answered 403. On 11 and 12 Nov 2026 the Minnesota Senate's files refused readers other than a web browser, and Tennessee's player pages refused a script one day and opened the next.

Source: [https://granicus.com/robots.txt](https://granicus.com/robots.txt), read 2026-11-12. Covers place files whose `host` or `platform` is `Granicus`.

<a id="swagit"></a>

## Swagit (Granicus)

**Serves:** video. **Can a script download it?** A script can download it. **Formats:** HTML, video, captions.

1. A portal's archive page (https://<client>.new.swagit.com/views/<n>, or a board's page) lists each recording
   with its board and date.
2. Each recording's page names its video stream, and some carry the government's own captions or transcript.

**Pace.** Ten seconds between requests (the robots rules ask for it).

**Robots rules.** Crawl-delay: 10; closes only /wp-admin/. Read 28 Oct 2026.

**Last shown to work.** The project's hearing tools read Swagit archives for counties in Arizona, Texas and South Carolina on 16 Oct 2026.

Source: [https://www.swagit.com/robots.txt](https://www.swagit.com/robots.txt), read 2026-10-28. Covers place files whose `host` or `platform` is `Swagit`, `Swagit (Granicus)`.

<a id="primegov"></a>

## PrimeGov

**Serves:** agendas, video. **Can a script download it?** The vendor asks scripts to stay away. **Formats:** PDF, video.

PrimeGov's portals close themselves to every script (robots rules: Disallow: /). Record the portal's address;
a person can read it in a browser.

**Robots rules.** Disallow: / on the portals, as read by the project's hearing tools in October 2026.

**Last shown to work.** Recorded as not read by the project's hearing tools on 18 Oct 2026.

Source: [https://www.primegov.com/](https://www.primegov.com/), read 2026-10-18. Covers place files whose `host` or `platform` is `PrimeGov`.

<a id="boarddocs"></a>

## BoardDocs (Diligent)

**Serves:** agendas. **Can a script download it?** The vendor refuses scripts. **Formats:** HTML, PDF.

BoardDocs answered a script with 403 Forbidden, even for its robots file. Record the address.

**Robots rules.** The robots file answered 403 Forbidden on 28 Oct 2026.

Source: [https://go.boarddocs.com/robots.txt](https://go.boarddocs.com/robots.txt), read 2026-10-28. Covers place files whose `host` or `platform` is `BoardDocs`.

<a id="escribe"></a>

## eSCRIBE

**Serves:** agendas, video. **Can a script download it?** A script can download it. **Formats:** JSON, PDF, video.

1. The portal (https://pub-<client>.escribemeetings.com) has a public calendar feed that lists each meeting,
   its agenda and minutes, and whether it has video.
2. Meeting files open from the meeting's page.

**Pace.** One request every two seconds.

**Last shown to work.** The project's hearing tools read Clark County, Indiana's eSCRIBE calendar feed on 16 Oct 2026.

Source: [https://www.escribemeetings.com/](https://www.escribemeetings.com/), read 2026-10-16. Covers place files whose `host` or `platform` is `eScribe`, `eSCRIBE`.

<a id="suiteone"></a>

## SuiteOne Media

**Serves:** video, agendas. **Can a script download it?** A script can download it. **Formats:** HTML, video.

The portal's front page (https://<client>.suiteonemedia.com) lists its meetings with dates, each linking to its
recording and files.

**Pace.** One request every two seconds.

**Last shown to work.** The project's hearing tools read three Indiana counties' SuiteOne portals on 15 Oct 2026.

Source: [https://www.suiteonemedia.com/](https://www.suiteonemedia.com/), read 2026-10-15. Covers place files whose `host` or `platform` is `SuiteOne Media`.

<a id="cablecast"></a>

## Cablecast

**Serves:** video. **Can a script download it?** A script can download it. **Formats:** JSON, video.

The site's public data feed (/cablecastapi/v1/shows) lists every recording by title, each with its date and
video file.

**Pace.** One request every two seconds.

**Before you download.** Each Cablecast site sets its own robots rules. Rhode Island's Capitol TV (capitoltvri.cablecast.tv) lets scripts read its pages but closes its media files (.m3u8, .ts, .m4s, .mp4, .vtt) to them, read 12 Nov 2026, so read a site's robots file before downloading a recording there. A Cablecast stream's pieces can all be slices of one large file; download that file once, never once per piece (tocqueville/hearings/README.md).

**Last shown to work.** The project's hearing tools read Yakima County, Washington's Cablecast feed on 17 Oct 2026.

Source: [https://videos.yakimawa.gov/](https://videos.yakimawa.gov/), read 2026-11-12. Covers place files whose `host` or `platform` is `Cablecast`.

<a id="youtube"></a>

## YouTube

**Serves:** video, agendas. **Can a script download it?** A script can download it, within limits. **Formats:** video, captions.

1. List a channel's videos with the YouTube Data API (https://www.googleapis.com/youtube/v3/), which needs a
   free key from Google. YouTube's robots rules close the channel feed (/feeds/videos.xml) and /api/ to
   scripts, so do not read those.
2. Captions and audio: YouTube refused the project's download machines after five quick downloads on 17 Oct
   2026, and refuses captions to GitHub's servers. The project fetches at most 15 a morning, a minute apart,
   and stops for the day after two refusals. Helpers do not download YouTube video; record the channel.

**Pace.** The project's cloud service only, at the pace above.

**Robots rules.** Closes /api/, /feeds/videos.xml, /get_video, /file_download, /results and others to every script. Read 28 Oct 2026.

**Before you download.** Never work around a YouTube refusal (no cookies, proxies or other machines).

**Last shown to work.** The project's hearing tools listed county channels and fetched captions and audio from 15 to 19 Oct 2026, within the limits above. On 11 and 12 Nov 2026 they read legislature hearings' captions; after a night of downloads YouTube asked the computer to sign in and prove it was not a robot, and answered again hours later, after a pause with no YouTube downloads. tocqueville/hearings/capture.py stops at that request.

Source: [https://www.youtube.com/robots.txt](https://www.youtube.com/robots.txt), read 2026-11-12. Covers place files whose `host` or `platform` is `YouTube`.

<a id="facebook"></a>

## Facebook

**Serves:** video. **Can a script download it?** The vendor refuses scripts. **Formats:** video.

Facebook asks visitors to sign in before most pages, and the project never signs in. Record the page's
address; a person can watch it.

**Last shown to work.** On the checker's list of hosts never opened by script since October 2026.

Source: [https://www.facebook.com/](https://www.facebook.com/), read 2026-10-21. Covers place files whose `host` or `platform` is `Facebook`.

<a id="vimeo"></a>

## Vimeo

**Serves:** video. **Can a script download it?** A script can download it, within limits. **Formats:** video, captions.

1. Each video's player data, https://player.vimeo.com/video/<video id>/config, is JSON that names an HLS stream
   on vimeocdn.com and, when Vimeo made them, a text track of automatic English captions. A video embedded with
   a share key (player.vimeo.com/video/<id>?h=<key>) needs the same key: /config?h=<key>.
2. Do not use Vimeo's download links (/download/), which its robots rules close.
3. Listing a channel's videos by script is not yet worked out; the government's own page or the channel's
   videos page gives each video's number. That is the limit on this guide.

**Pace.** One request every few seconds, one video at a time.

**Robots rules.** vimeo.com closes /download/, /*/download? and a few other paths to every script; player.vimeo.com closes only /external; the vimeocdn.com stream host has no rules. Read 12 Nov 2026.

**Last shown to work.** The hearing tools read the player data of Alaska Legislature, Georgia Senate and Pennsylvania Senate videos on 12 Nov 2026; each named a stream and automatic English captions.

Source: [https://vimeo.com/robots.txt](https://vimeo.com/robots.txt), read 2026-11-12. Covers place files whose `host` or `platform` is `Vimeo`.

<a id="sliq"></a>

## Sliq Harmony (legislature video)

**Serves:** video. **Can a script download it?** The vendor asks scripts to stay away. **Formats:** video, captions.

About ten legislatures stream and archive hearings on Sliq's Harmony player, each under its own state number:
https://sg001-harmony.sliq.net/<number>/Harmony/... (Maine 00281, the Oklahoma Senate 00282 and House 00283,
Arkansas 00284, Iowa 00285, Kansas 00287, West Virginia 00289, Nevada 00324, the Missouri House 00325,
Colorado 00327, Delaware 00329, and New Mexico's webcast page, 00293). Each recording has its own page, which
names a stream or a file on another sliq.net host.
Every Sliq host closes itself to scripts in its robots rules, so the project's own tools do not download from
it. tocqueville/hearings/legislatures.yaml gives each state's page and recording address patterns, so anyone can
see how the archive works, and says what would make it easier.

**Robots rules.** Every Sliq host read (sg001-harmony, sg002-harmony, sg001-harmony01, sg001-media, sg001-vod and sg002-live, all on sliq.net) says User-agent: *, Disallow: /. Read 12 Nov 2026.

**Before you download.** The hearing tools downloaded Harmony recordings for several states on 11 Nov 2026, before these rules were read. The project's tools now honor the rules and do not download from Sliq.

**Last shown to work.** Harmony pages and recordings opened to a script on 11 Nov 2026; the robots rules close them.

Source: [https://sg001-harmony.sliq.net/robots.txt](https://sg001-harmony.sliq.net/robots.txt), read 2026-11-12. Covers place files whose `host` or `platform` is `Sliq or Harmony`.

<a id="invintus"></a>

## Invintus (public affairs video platform)

**Serves:** video. **Can a script download it?** The vendor asks scripts to stay away. **Formats:** video.

TVW in Washington, WisconsinEye in Wisconsin, the Arizona Legislature and the Oregon Legislature keep their
hearing video on Invintus. Their own sites list each hearing's page, and the page's player asks
api.v3.invintus.com for the stream. That host closes itself to every script in its robots rules, so the
project's own tools do not download from it. The stream address is
https://api.v3.invintus.com/StreamURI/hls/<client number>/<event id>/media.m3u8 (TVW 9375922947, WisconsinEye
2789595964, Arizona 6361162879, Oregon 4879615486). WisconsinEye's archive also plays only for a signed in
account; tocqueville/hearings/legislatures.yaml says how it works for an account holder. The project's tools
never sign in.

Arizona shows a better way, open to everyone: its archived meetings page gives each
meeting a Download link to the whole file on m-download.invintus.com, which has no robots file. Where a
legislature on Invintus offers that link, a script can use it.

**Robots rules.** api.v3.invintus.com says User-agent: *, Disallow: /; m-download.invintus.com has no robots file. tvw.org allows scripts with ten seconds between requests, and wiseye.org allows them. Read 12 Nov 2026.

**Last shown to work.** TVW's streams opened to a script on 12 Nov 2026; the robots rules close them. An Arizona Download link opened to a script on 12 Nov 2026.

Source: [https://api.v3.invintus.com/robots.txt](https://api.v3.invintus.com/robots.txt), read 2026-11-12. Covers place files whose `host` or `platform` is `Invintus`.

<a id="state-public-affairs-tv"></a>

## State public affairs TV channels

**Serves:** video. **Can a script download it?** Not worked out yet. **Formats:** video.

Many legislatures' hearings are carried by a public affairs channel (TVW in Washington, The Florida Channel, KET
in Kentucky and others). Each channel runs its own archive, so there is no single guide: record the channel's
page for the chamber or committee, and write a `get` block for that channel once a way to list and fetch its
recordings is shown to work. A channel that many committees share is worth a guide of its own here.
tocqueville/hearings/legislatures.yaml says, for each legislature, what is known: The Ohio Channel's files and
South Dakota Public Broadcasting's sound files download by script; TVW's and WisconsinEye's streams sit on
Invintus, which closes itself to scripts (see that guide).

Source: [https://www.tvw.org/](https://www.tvw.org/), read 2026-11-12. Covers place files whose `host` or `platform` is `state public affairs TV channel`.

<a id="municode-meetings"></a>

## Municode Meetings (CivicPlus)

**Serves:** agendas, video. **Can a script download it?** Not worked out yet. **Formats:** PDF, video.

A government's portal (https://<government>.municodemeetings.com) lists its meetings with agendas, minutes and
often a recording. The site did not answer a request for its robots rules on 28 Oct 2026, so the project has
not worked out a download; record the portal's address.

**Robots rules.** The robots file request was closed without an answer on 28 Oct 2026.

Source: [https://juneau-ak.municodemeetings.com/](https://juneau-ak.municodemeetings.com/), read 2026-10-28. Covers place files whose `host` or `platform` is `Municode Meetings`.

<a id="iqm2"></a>

## IQM2 (Granicus Meeting Portal, also called MinuteTraq)

**Serves:** agendas, video. **Can a script download it?** Not worked out yet. **Formats:** PDF, video.

A government's portal (https://<government>.iqm2.com/Citizens/Calendar.aspx) lists each meeting with its agenda,
minutes and sometimes a recording. The site did not answer a request for its robots rules on 28 Oct 2026, so the
project has not worked out a download; record the portal's calendar address.

**Robots rules.** The robots file request timed out on 28 Oct 2026.

Source: [https://jeffersoncountyal.iqm2.com/](https://jeffersoncountyal.iqm2.com/), read 2026-10-28. Covers place files whose `host` or `platform` is `IQM2`, `IQM2 (Granicus)`, `Granicus (IQM2)`, `Granicus (iqm2)`, `iQM2 (MinutesTraq)`, `IQM2 (MinuteTraq)`.

<a id="boxcast"></a>

## BoxCast

**Serves:** video. **Can a script download it?** Not worked out yet. **Formats:** video.

A government's BoxCast page (https://<government>.boxcast.site/) lists its live and past broadcasts. Not yet
worked out; record the page.

**Robots rules.** The government's BoxCast page had no robots file (404) on 28 Oct 2026.

Source: [https://tiptoncountyindiana.boxcast.site/](https://tiptoncountyindiana.boxcast.site/), read 2026-10-28. Covers place files whose `host` or `platform` is `BoxCast`.

<a id="telvue"></a>

## TelVue (community TV video player)

**Serves:** video. **Can a script download it?** Not worked out yet. **Formats:** video.

Community TV stations that carry meetings often use TelVue's player
(https://videoplayer.telvue.com/player/<channel>/media/<id>). Not yet worked out; record the player page for the
meeting archive.

**Robots rules.** No rules for scripts (read 28 Oct 2026).

Source: [https://videoplayer.telvue.com/robots.txt](https://videoplayer.telvue.com/robots.txt), read 2026-10-28. Covers place files whose `host` or `platform` is `TelVue`.

<a id="zoom"></a>

## Zoom cloud recordings

**Serves:** video. **Can a script download it?** The vendor asks scripts to stay away. **Formats:** video.

Zoom's robots rules close recording links (/rec/) and share links (/share) to every script. Record the
government's page that lists its recordings; a person can watch them.

**Robots rules.** Disallow: /rec/* and /share* for every script. Read 28 Oct 2026.

Source: [https://zoom.us/robots.txt](https://zoom.us/robots.txt), read 2026-10-28. Covers place files whose `host` or `platform` is `Zoom recording`, `Zoom or Teams recording`.

<a id="google-drive"></a>

## Google Drive files

**Serves:** video, agendas. **Can a script download it?** Not worked out yet. **Formats:** video, audio, PDF.

Some governments post recordings or agendas as Google Drive files or folders. Drive's robots rules allow file
pages (/file) with a one second delay. How a script lists a shared folder and fetches each file is not yet
worked out; record the folder or the government's page that links to it.

**Robots rules.** Crawl-delay: 1; allows /file and /fileview. Read 28 Oct 2026.

Source: [https://drive.google.com/robots.txt](https://drive.google.com/robots.txt), read 2026-10-28. Covers place files whose `host` or `platform` is `Google Drive`.

<a id="utah-public-notice"></a>

## Utah Public Notice Website

**Serves:** video, agendas. **Can a script download it?** A script can download it. **Formats:** HTML, PDF, audio.

Every Utah public body posts its notices on the state's Public Notice Website
(https://www.utah.gov/pmn/sitemap/publicbody/<id>.html). Each notice's row names the meeting and its date and
links its agenda and, for many bodies, an audio file of the meeting.

**Pace.** One request every two seconds.

**Robots rules.** No rules for scripts (read 28 Oct 2026).

**Last shown to work.** The project's hearing tools read Utah's notice pages and their audio files by script on 16 Oct 2026.

Source: [https://www.utah.gov/pmn/](https://www.utah.gov/pmn/), read 2026-10-28. Covers place files whose `host` or `platform` is `Utah notice site`.
