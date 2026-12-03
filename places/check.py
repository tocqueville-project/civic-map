"""Check place files before they join the gap map.

    python -I places/check.py FILE [FILE ...]        check the named files (no web requests)
    python -I places/check.py FILE --links           also open each link once, politely
    python -I places/check.py --all                  check every place file (no web requests)
    python -I places/check.py FILE --fix             rewrite the file in the standard layout first

What it checks:
  - format: the file reads as YAML, its name and folder match its id, every key is one the format knows, and
    every fixed list of words (kinds, zoning answers, board kinds, hosts) holds one of its words;
  - required fields: id, name, kind, state, census, updated, and for a government the blocks a helper fills;
  - a source for every fact: each filled block names the web page it came from (`source`) and the day it was
    read (`checked`); a zoning answer marked confirmed carries a web address and should quote the words;
  - links: well formed web addresses, not a search page, a sign in page or a bot check page; with --links each
    is opened once with a pause between requests to the same site, robots rules are honored, and a site that
    answers with a bot check or a refusal is reported for a person to confirm, never retried or worked around;
  - people: no email addresses, telephone numbers or other personal details of private people.

Exit code 0 when no errors are found (warnings are allowed), 1 otherwise.
"""
import argparse
import datetime
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import placelib as pl  # noqa: E402

UA = "TocquevilleProject-checker/0.1 (civic data check; one request per link)"
PAUSE_SAME_HOST = 3.0

TOP_KEYS = set(pl.TOP_ORDER)
CENSUS_KEYS = set(pl.CENSUS_ORDER)
BLOCK_KEYS = {
    "website": {"url", "source", "checked", "by", "confirmed_by", "confirmed", "note"},
    "zoning": {"answer", "how_sure", "quote", "source", "checked", "by", "confirmed_by", "confirmed", "note"},
    "codes": {"what", "url", "host", "adopted", "source", "checked", "by", "confirmed_by", "confirmed", "note", "get"},
    "boards": {"name", "kind", "url", "source", "checked", "by", "confirmed_by", "confirmed", "note"},
    "agendas": {"url", "platform", "access", "source", "checked", "by", "confirmed_by", "confirmed", "note", "get"},
    "video": {"url", "platform", "status", "access", "organized", "captions", "source", "checked", "by", "confirmed_by", "confirmed", "note",
              "get"},
    "saved": {"code", "meetings", "transcripts"},
}
GOVERNMENT_BLOCKS = ("zoning", "codes", "boards", "agendas", "video", "saved")

# Hosts that refused or challenged automated requests before (Municode, American Legal, ICC), or that wall
# automated visitors behind a sign in or a consent page. The checker never requests them; a person checks by eye.
NO_REQUEST_HOSTS = ("library.municode.com", "municode.com", "codelibrary.amlegal.com", "amlegal.com",
                    "codes.iccsafe.org", "westlaw.com", "lexis.com", "lexisnexis.com", "youtube.com", "youtu.be",
                    "facebook.com", "fb.watch", "instagram.com", "x.com", "twitter.com")
BOT_URL_RE = re.compile(r"captcha|/cdn-cgi/challenge|challenge-platform|_incapsula_resource|perfdrive|"
                        r"/distil_|/sorry/index|px-captcha|validate\.perfdrive", re.I)
SEARCH_URL_RE = re.compile(r"^https?://(www\.)?(google|bing|duckduckgo|yahoo|baidu)\.[a-z.]+/(search|html|\?q=)", re.I)
SIGNIN_URL_RE = re.compile(r"/(login|log-in|signin|sign-in|sso|oauth|auth/)", re.I)
BOT_PAGE_MARKERS = ("captcha", "verify you are human", "verify that you are human", "are you a robot",
                    "unusual traffic", "cf-challenge", "challenge-platform", "just a moment...",
                    "attention required! | cloudflare", "pardon our interruption", "request unsuccessful. incapsula",
                    "please enable javascript and cookies to continue", "access denied</title>",
                    "checking your browser before accessing", "bot detection", "ddos protection by")

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<![\d/=.-])(\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4})(?![\d/])")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
PERSON_RE = re.compile(r"\b(Mr|Mrs|Ms|Miss|Dr)\.? [A-Z][a-z]+|\b(resident|homeowner|neighbor)s? [A-Z][a-z]+ [A-Z][a-z]+")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class Report:
    def __init__(self, path):
        self.path = path
        self.errors = []
        self.warnings = []
        self.notes = []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def http(u):
    return isinstance(u, str) and re.match(r"^https?://[^\s/$.?#].[^\s]*$", u, re.I) is not None


def check_date(rep, where, v, required=True):
    if v in (None, ""):
        if required:
            rep.err("%s: `checked` is missing (the day the page was read, as 2026-10-21)" % where)
        return
    v = pl.iso(v)
    if not isinstance(v, str) or not DATE_RE.match(v):
        rep.err("%s: `checked` must be a date written 2026-10-21, not %r" % (where, v))
        return
    try:
        d = datetime.date.fromisoformat(v)
    except ValueError:
        rep.err("%s: %r is not a real date" % (where, v))
        return
    if d > datetime.date.today() + datetime.timedelta(days=1):
        rep.err("%s: the date %s is in the future" % (where, v))
    if d.year < 1990:
        rep.err("%s: the date %s is too old to be a reading date" % (where, v))


def check_url(rep, where, u):
    if not http(u):
        rep.err("%s: %r is not a web address (it must start with http:// or https://)" % (where, u))
        return False
    if BOT_URL_RE.search(u):
        rep.err("%s: %s is a bot check page, not the page itself. Never record or pass a bot check; record the "
                "address a person would open." % (where, u))
    if SEARCH_URL_RE.search(u):
        rep.err("%s: %s is a search results page; record the page the search found instead" % (where, u))
    if SIGNIN_URL_RE.search(urllib.parse.urlparse(u).path or ""):
        rep.warn("%s: %s looks like a sign in page; record pages anyone can open without signing in" % (where, u))
    if re.search(r"[?&]utm_[a-z]+=", u):
        rep.warn("%s: %s carries tracking words (utm_); remove them" % (where, u))
    return True


def check_source(rep, where, block, allow_written=False):
    src = block.get("source")
    if src in (None, ""):
        rep.err("%s: `source` is missing (the web page this came from)" % where)
    elif not http(src):
        if not allow_written:
            rep.err("%s: `source` must be a web address, not %r" % (where, src))
    else:
        check_url(rep, where + " source", src)
    check_date(rep, where, block.get("checked"))
    check_confirmed(rep, where, block)


def check_confirmed(rep, where, block):
    """`confirmed_by` and `confirmed`: a person read a finding (from a script or an open dataset) on its official
    page and found it right. Both or neither; the original `by` stays, so both keep their credit."""
    who, when = block.get("confirmed_by"), block.get("confirmed")
    if who in (None, "") and when in (None, ""):
        return
    if who in (None, "") or when in (None, ""):
        rep.err("%s: `confirmed_by` and `confirmed` go together (who confirmed it, and the day)" % where)
        return
    if not str(who).startswith("github:"):
        rep.err("%s: `confirmed_by` names a GitHub account, written github:your-user-name, not %r" % (where, who))
    v = pl.iso(when)
    if not isinstance(v, str) or not DATE_RE.match(v):
        rep.err("%s: `confirmed` must be a date written 2026-10-21, not %r" % (where, when))
    elif v > (datetime.date.today() + datetime.timedelta(days=1)).isoformat():
        rep.err("%s: the confirmed date %s is in the future" % (where, v))
    if str(who).split(",")[0].strip().lower() == str(block.get("by") or "").split(",")[0].strip().lower():
        rep.warn("%s: confirmed by the same helper who added it; a confirmation is a second person's check" % where)


def scan_people(rep, where, value):
    if isinstance(value, dict):
        for k, v in value.items():
            scan_people(rep, "%s.%s" % (where, k), v)
        return
    if isinstance(value, list):
        for i, v in enumerate(value):
            scan_people(rep, "%s[%d]" % (where, i), v)
        return
    if not isinstance(value, str):
        return
    s = value
    if "mailto:" in s.lower() or EMAIL_RE.search(s):
        rep.err("%s: holds an email address. Place files never hold anyone's email address." % where)
    text = re.sub(r"https?://\S+", " ", s)
    if PHONE_RE.search(text):
        rep.err("%s: holds what looks like a telephone number. Place files never hold telephone numbers." % where)
    if SSN_RE.search(text):
        rep.err("%s: holds what looks like a Social Security number." % where)
    if PERSON_RE.search(text):
        rep.warn("%s: looks like it names a person (%r). Keep private people out; for an official, name the "
                 "office, not the person." % (where, PERSON_RE.search(text).group(0)))


def check_get(rep, where, g, vendor=None):
    """A `get` block: how one address is downloaded, shown by a sample its writer downloaded on the day named."""
    where += " get"
    if not isinstance(g, dict):
        rep.err("%s: must be a block of fields" % where)
        return
    for k in g:
        if k not in pl.GET_ORDER:
            rep.err("%s: unknown key `%s` (known: %s)" % (where, k, ", ".join(pl.GET_ORDER)))
    how = g.get("how")
    if how not in pl.GET_HOW:
        rep.err("%s: `how` must be one of: %s" % (where, ", ".join(pl.GET_HOW)))
    if how == "cannot":
        if g.get("blocks") not in pl.GET_BLOCKS:
            rep.err("%s: say what stops a download in `blocks`, one of: %s" % (where, ", ".join(pl.GET_BLOCKS)))
    elif how in pl.GET_HOW:
        if not g.get("steps"):
            rep.err("%s: `steps` is missing (how a script downloads it, in order)" % where)
        if not g.get("sample"):
            rep.err("%s: `sample` is missing (the address of one thing you downloaded with these steps)" % where)
        else:
            check_url(rep, where + " sample", g.get("sample"))
        if g.get("blocks") not in (None, "") and g.get("blocks") not in pl.GET_BLOCKS:
            rep.err("%s: `blocks` must be one of: %s" % (where, ", ".join(pl.GET_BLOCKS)))
    tried = g.get("tried")
    if tried in (None, ""):
        rep.err("%s: `tried` is missing (the day you tried the steps, as 2026-10-21)" % where)
    else:
        check_date(rep, where, tried)
    if not g.get("by"):
        rep.err("%s: `by` is missing (who tried it)" % where)
    if g.get("source") not in (None, ""):
        check_url(rep, where + " source", g.get("source"))
    if vendor and how not in (None, "cannot") and vendor.get("works") in pl.READY_WORKS:
        rep.warn("%s: the %s guide already covers this address; a `get` block is only needed when this one differs"
                 % (where, vendor.get("name")))


def check_vendors(rep, data):
    """vendors.yaml: one download guide per vendor."""
    if not isinstance(data, list):
        rep.err("the file must hold a list of guides")
        return
    known = {"id", "name", "serves", "values", "url_match", "works", "formats", "how", "pace", "robots", "caution",
             "tested", "source", "checked"}
    seen = set()
    for i, v in enumerate(data):
        where = "guide %d (%s)" % (i + 1, (v or {}).get("id"))
        if not isinstance(v, dict):
            rep.err("%s: must be a block of fields" % where)
            continue
        for k in v:
            if k not in known:
                rep.err("%s: unknown key `%s`" % (where, k))
        for k in ("id", "name", "serves", "works", "how", "source", "checked"):
            if not v.get(k):
                rep.err("%s: `%s` is missing" % (where, k))
        if v.get("id") in seen:
            rep.err("%s: the id is used twice" % where)
        seen.add(v.get("id"))
        if v.get("works") not in pl.VENDOR_WORKS:
            rep.err("%s: `works` must be one of: %s" % (where, ", ".join(pl.VENDOR_WORKS)))
        for x in v.get("serves") or []:
            if x not in pl.VENDOR_SERVES:
                rep.err("%s: `serves` holds %r; use: %s" % (where, x, ", ".join(pl.VENDOR_SERVES)))
        if v.get("url_match"):
            if not str(v["url_match"]).startswith("^https?://"):
                rep.err("%s: `url_match` must start with ^https?:// so it matches the address's start, never a look-alike "
                        "address that merely contains it" % where)
            try:
                re.compile(v["url_match"])
            except re.error as e:
                rep.err("%s: `url_match` is not a valid pattern (%s)" % (where, e))
        check_source(rep, where, v)


def check_record(rep, rec, path):
    if not isinstance(rec, dict):
        rep.err("the file does not hold a place record (a set of `key: value` lines)")
        return
    pid = rec.get("id")
    if not isinstance(pid, str) or not pl.ID_RE.match(pid):
        rep.err("`id` %r is not a place id like us-in/county-18017, us-in/place-1836003 or "
                "us-in/cousub-1801700000" % pid)
        return
    for k in rec:
        if k not in TOP_KEYS:
            rep.err("unknown key `%s` (known keys: %s)" % (k, ", ".join(pl.TOP_ORDER)))
    for k in ("id", "name", "kind", "state", "census", "updated"):
        if rec.get(k) in (None, ""):
            rep.err("`%s` is required" % k)
    st = pl.state_of(pid)
    if rec.get("state") != st:
        rep.err("`state` is %r but the id says %s" % (rec.get("state"), st))
    if rec.get("kind") not in pl.KINDS:
        rep.err("`kind` %r is not one of: %s" % (rec.get("kind"), ", ".join(pl.KINDS)))
    if path:
        folder = os.path.basename(os.path.dirname(path))
        if folder != st:
            rep.err("the file is in folder %s but belongs in folder %s" % (folder, st))
        if isinstance(rec.get("name"), str):
            want = pl.file_name(rec)
            if os.path.basename(path) != want:
                rep.err("the file is named %s but must be named %s (its id, then its name)" %
                        (os.path.basename(path), want))
    for k in ("county_id", "governed_by"):
        v = rec.get(k)
        if v not in (None, "") and (not isinstance(v, str) or not pl.ID_RE.match(v)):
            rep.err("`%s` %r is not a place id" % (k, v))
    if rec.get("county_id") and "/county-" not in str(rec.get("county_id")):
        rep.err("`county_id` must point to a county record (us-xx/county-NNNNN)")
    for c in rec.get("counties") or []:
        if not (isinstance(c, str) and pl.ID_RE.match(c) and "/county-" in c):
            rep.err("`counties` holds %r, which is not a county id" % (c,))
    if rec.get("has_government") not in (None, False):
        rep.err("`has_government` is only written as false, for a county equivalent with no government")
    c = rec.get("census")
    if isinstance(c, dict):
        for k in c:
            if k not in CENSUS_KEYS:
                rep.err("census: unknown key `%s`" % k)
        digits = pid.split("-")[-1]
        if str(c.get("geoid")) != digits:
            rep.err("census.geoid %r does not match the id (%s)" % (c.get("geoid"), digits))
        if not c.get("sources"):
            rep.err("census: `sources` is missing (the Census files the numbers came from)")
        for u in c.get("sources") or []:
            check_url(rep, "census source", u)
        for k in ("lat", "lon"):
            if c.get(k) is not None and not isinstance(c.get(k), (int, float)):
                rep.err("census.%s must be a number" % k)
        if c.get("population") is not None and not isinstance(c.get("population"), int):
            rep.err("census.population must be a whole number")
    elif c is not None:
        rep.err("`census` must be a block of keys")
    check_date(rep, "updated", rec.get("updated"))

    gov = rec.get("has_government") is not False
    if not gov:
        if not rec.get("notes"):
            rep.err("a county equivalent with no government needs a note saying who governs it")
        for k in ("codes", "boards", "agendas", "video"):
            if rec.get(k):
                rep.warn("`%s` is filled for a county equivalent with no government; it belongs in the record of "
                         "the government that runs the place" % k)
    else:
        for k in GOVERNMENT_BLOCKS:
            if k not in rec:
                rep.err("`%s` is required for a government (write `%s` empty if nothing is known)" %
                        (k, {"codes": "codes: []", "boards": "boards: []", "zoning": "zoning: {answer: unknown}"}
                         .get(k, k + ": {}")))

    # blocks
    for name in ("website", "zoning", "agendas", "video", "saved"):
        b = rec.get(name)
        if b in (None, {}):
            continue
        if not isinstance(b, dict):
            rep.err("`%s` must be a block of keys" % name)
            continue
        for k in b:
            if k not in BLOCK_KEYS[name]:
                rep.err("%s: unknown key `%s` (known: %s)" % (name, k, ", ".join(sorted(BLOCK_KEYS[name]))))
    w = rec.get("website") or {}
    if isinstance(w, dict) and w:
        if check_url(rep, "website", w.get("url")):
            check_source(rep, "website", w)
    z = rec.get("zoning") or {}
    if isinstance(z, dict) and z:
        ans = z.get("answer")
        if ans not in pl.ZONING_ANSWERS:
            rep.err("zoning: `answer` %r must be one of: %s" % (ans, ", ".join(pl.ZONING_ANSWERS)))
        if ans in ("yes", "partly", "no"):
            sure = z.get("how_sure")
            if sure not in pl.HOW_SURE:
                rep.err("zoning: `how_sure` must be one of: %s" % ", ".join(pl.HOW_SURE))
            check_source(rep, "zoning", z, allow_written=sure in ("likely", "unverified"))
            if sure == "confirmed" and not z.get("quote"):
                rep.warn("zoning: a confirmed answer should quote the government's or the state's own words from "
                         "the source page")
    for i, cde in enumerate(rec.get("codes") or []):
        where = "codes[%d]" % i
        if not isinstance(cde, dict):
            rep.err("%s must be a block of keys" % where)
            continue
        for k in cde:
            if k not in BLOCK_KEYS["codes"]:
                rep.err("%s: unknown key `%s`" % (where, k))
        if cde.get("what") not in pl.CODE_WHATS:
            rep.err("%s: `what` must be one of: %s" % (where, ", ".join(pl.CODE_WHATS)))
        if cde.get("host") not in pl.CODE_HOSTS:
            rep.err("%s: `host` must be one of: %s" % (where, ", ".join(pl.CODE_HOSTS)))
        if check_url(rep, where, cde.get("url")):
            check_source(rep, where, cde)
        if cde.get("get") is not None:
            check_get(rep, where, cde["get"], pl.vendor_for("codes", cde))
    urls = [c.get("url") for c in rec.get("codes") or [] if isinstance(c, dict)]
    if len(urls) != len(set(urls)):
        rep.warn("codes: the same address is listed twice")
    for i, b in enumerate(rec.get("boards") or []):
        where = "boards[%d]" % i
        if not isinstance(b, dict):
            rep.err("%s must be a block of keys" % where)
            continue
        for k in b:
            if k not in BLOCK_KEYS["boards"]:
                rep.err("%s: unknown key `%s`" % (where, k))
        if not b.get("name"):
            rep.err("%s: `name` is required (the board's own name, such as Plan Commission)" % where)
        if b.get("kind") not in pl.BOARD_KINDS:
            rep.err("%s: `kind` must be one of: %s" % (where, ", ".join(pl.BOARD_KINDS)))
        if b.get("url") not in (None, ""):
            check_url(rep, where, b.get("url"))
        check_source(rep, where, b)
    a = rec.get("agendas") or {}
    if isinstance(a, dict) and a:
        if check_url(rep, "agendas", a.get("url")):
            check_source(rep, "agendas", a)
        if a.get("access") not in (None, "") and a.get("access") not in pl.ACCESS:
            rep.err("agendas: `access` must be one of: %s" % ", ".join(pl.ACCESS))
        if a.get("get") is not None:
            check_get(rep, "agendas", a["get"], pl.vendor_for("agendas", a))
    v = rec.get("video") or {}
    if isinstance(v, dict) and v:
        status = v.get("status", "found")
        if status not in pl.VIDEO_STATUS:
            rep.err("video: `status` must be one of: %s" % ", ".join(pl.VIDEO_STATUS))
        if status == "found":
            if check_url(rep, "video", v.get("url")):
                check_source(rep, "video", v)
        else:
            check_date(rep, "video", v.get("checked"))
        if v.get("access") not in (None, "") and v.get("access") not in pl.ACCESS:
            rep.err("video: `access` must be one of: %s" % ", ".join(pl.ACCESS))
        if v.get("organized") not in (None, "") and v.get("organized") not in pl.VIDEO_ORGANIZED:
            rep.err("video: `organized` must be one of: %s" % ", ".join(pl.VIDEO_ORGANIZED))
        if v.get("captions") not in (None, "") and v.get("captions") not in pl.VIDEO_CAPTIONS:
            rep.err("video: `captions` must be one of: %s" % ", ".join(pl.VIDEO_CAPTIONS))
        if status == "found" and "youtube.com/watch" in str(v.get("url")):
            rep.warn("video: this is one recording; record the channel or archive page that lists them all")
        if v.get("get") is not None:
            check_get(rep, "video", v["get"], pl.vendor_for("video", v))
    s = rec.get("saved")
    if isinstance(s, dict) and s:
        if not isinstance(s.get("code", False), bool):
            rep.err("saved.code must be true or false")
        for k in ("meetings", "transcripts"):
            if not isinstance(s.get(k, 0), int) or s.get(k, 0) < 0:
                rep.err("saved.%s must be a whole number" % k)
    scan_people(rep, "file", {k: v for k, v in rec.items() if k != "census"})


# ---- links ------------------------------------------------------------------------------------------------

_robots = {}
_last = {}


def all_urls(rec):
    out = []

    def add(u):
        if http(u) and u not in out:
            out.append(u)
    for k in ("website", "agendas", "video"):
        b = rec.get(k) or {}
        if isinstance(b, dict):
            add(b.get("url"))
            add(b.get("source"))
    z = rec.get("zoning") or {}
    if isinstance(z, dict):
        add(z.get("source"))
    for k in ("codes", "boards"):
        for b in rec.get(k) or []:
            if isinstance(b, dict):
                add(b.get("url"))
                add(b.get("source"))
    return out


def host_of(u):
    return (urllib.parse.urlparse(u).hostname or "").lower()


def no_request(host):
    return any(host == h or host.endswith("." + h) for h in NO_REQUEST_HOSTS)


def polite_wait(host):
    last = _last.get(host)
    if last:
        wait = PAUSE_SAME_HOST - (time.time() - last)
        if wait > 0:
            time.sleep(wait)
    _last[host] = time.time()


def robots_allows(u):
    p = urllib.parse.urlparse(u)
    base = "%s://%s" % (p.scheme, p.netloc)
    if base not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            polite_wait(p.hostname or "")
            req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=15) as r:
                rp.parse(r.read(200000).decode("utf-8", "replace").splitlines())
        except urllib.error.HTTPError as e:
            rp.parse([] if e.code in (404, 410) else ["User-agent: *", "Disallow:"])
        except Exception:
            rp.parse([])
        _robots[base] = rp
    try:
        return _robots[base].can_fetch(UA, u)
    except Exception:
        return True


def open_link(u):
    """One GET, read at most 256 KB. Returns (outcome, words)."""
    host = host_of(u)
    if host == "www2.census.gov":
        return "skipped", "not opened: a Census Bureau file the project downloads and checks itself"
    if no_request(host):
        return "skipped", ("not opened: %s has refused or walled automated requests before; a person opens it by "
                           "eye before the change is accepted" % host)
    if not robots_allows(u):
        return "skipped", "not opened: the site's robots rules ask automated readers to stay away from this page"
    polite_wait(host)
    req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "text/html,application/pdf,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read(262144)
            ctype = r.headers.get("Content-Type", "")
            final = r.geturl()
    except urllib.error.HTTPError as e:
        try:
            body = e.read(65536)
        except Exception:
            body = b""
        low = body.decode("latin-1", "replace").lower()
        if any(m in low for m in BOT_PAGE_MARKERS) or e.code in (429,):
            return "bot", ("the site answered with a bot check or a rate limit (%d). It was not retried or worked "
                           "around; a person confirms the page by eye" % e.code)
        if e.code in (404, 410):
            return "dead", "the page is gone (%d)" % e.code
        if e.code in (401, 403):
            return "refused", "the site refused an automated request (%d); a person confirms the page by eye" % e.code
        return "error", "the site answered %d" % e.code
    except Exception as e:  # DNS failure, timeout, bad certificate
        return "error", "could not open it (%s)" % str(e)[:120]
    low = body[:65536].decode("latin-1", "replace").lower()
    if "html" in ctype.lower() and any(m in low for m in BOT_PAGE_MARKERS):
        return "bot", ("the page that came back is a bot check. It was not passed or worked around; a person "
                       "confirms the page by eye")
    if BOT_URL_RE.search(final or ""):
        return "bot", "the site sent the request to a bot check page; a person confirms the page by eye"
    return "ok", "opened" + ("" if final == u else " (it moved to %s)" % final)


def check_links(rep, rec):
    for u in all_urls(rec):
        outcome, words = open_link(u)
        line = "%s: %s" % (u, words)
        if outcome == "ok" or outcome == "skipped":
            rep.notes.append(line)
        elif outcome == "dead":
            rep.err(line)
        else:
            rep.warn(line)


# ---- state and federal files ---------------------------------------------------------------------------------
SOURCED = {"source", "checked", "by", "confirmed_by", "confirmed", "note"}
STATE_KEYS = {
    "law": {"what", "name", "publisher", "url", "contents", "unit", "link_pattern", "example", "pages", "format",
            "current_through", "bulk", "terms", "crawl_delay", "blocks", "held", "get"} | SOURCED,
    "bulk": {"url", "status", "format", "note"},
    "terms": {"text", "url"},
    "held": {"status", "codes", "sections", "current_to", "built", "note"},
    "legislature": {"body", "website", "schedule", "bills_listed", "next_session", "hearings_video", "floor_video",
                    "organized", "find_one", "youtube", "feed", "captions", "download", "archive_from", "live",
                    "access", "committees", "get"} | SOURCED,
    "committees": {"name", "still_meets", "url", "schedule", "video", "get"} | SOURCED,
    "agencies": {"name", "kind", "url", "holds_meetings", "calendar", "dockets_listed", "meetings_video",
                 "hearings_video", "organized", "youtube", "feed", "captions", "download", "archive_from", "live",
                 "access", "get"} | SOURCED,
    "feeds": {"for", "name", "kind", "carries", "key", "terms", "url", "example", "kept_up"} | SOURCED,
    "video": {"platform", "url", "example", "status", "captions", "access"},
}
URL_FIELDS = ("url", "contents", "example", "website", "schedule", "calendar", "youtube", "feed", "live")


def check_keys(rep, where, block, kind):
    if not isinstance(block, dict):
        rep.err("%s: must be a block of fields, not %r" % (where, block))
        return False
    for k in block:
        if k not in STATE_KEYS[kind]:
            rep.err("%s: `%s` is not a field the format knows (see FORMAT.md)" % (where, k))
    return True


def check_sourced(rep, where, block):
    """A filled block names the page it came from, the day it was read, and who found it."""
    for k in URL_FIELDS:
        if block.get(k) not in (None, ""):
            check_url(rep, "%s %s" % (where, k), block[k])
    check_source(rep, where, block)
    if block.get("by") in (None, ""):
        rep.err("%s: `by` is missing (who found it)" % where)


def check_videos(rep, where, block):
    if block.get("get") is not None:
        check_get(rep, where, block["get"])
    for k in ("hearings_video", "floor_video", "meetings_video", "video"):
        v = block.get(k)
        if v in (None, ""):
            continue
        if check_keys(rep, "%s %s" % (where, k), v, "video"):
            for f in ("url", "example"):
                if v.get(f):
                    check_url(rep, "%s %s %s" % (where, k, f), v[f])


def check_state_record(rep, rec, path):
    if not isinstance(rec, dict):
        rep.err("the file does not hold a block of fields")
        return
    for k in rec:
        if k not in pl.STATE_TOP_ORDER:
            rep.err("`%s` is not a field the format knows" % k)
    for k in ("id", "name", "kind", "state", "updated"):
        if rec.get(k) in (None, ""):
            rep.err("`%s` is missing" % k)
    if not pl.STATE_ID_RE.match(rec.get("id") or ""):
        rep.err("`id` %r must be us (federal) or us-<state>" % rec.get("id"))
        return
    want_kind = "federal" if rec["id"] == "us" else "state"
    if rec.get("kind") != want_kind:
        rep.err("`kind` must be %s" % want_kind)
    if rec["id"] != "us" and rec.get("state") != rec["id"][3:].upper():
        rep.err("`state` must be %s" % rec["id"][3:].upper())
    if rec["id"] != "us" and rec.get("state") in pl.FIPS_OF and os.path.basename(path) != pl.state_file_name(rec):
        rep.err("the file must be named %s" % pl.state_file_name(rec))
    check_date(rep, "updated", rec.get("updated"))
    for i, e in enumerate(rec.get("law") or []):
        where = "law %d (%s)" % (i + 1, (e or {}).get("what"))
        if not check_keys(rep, where, e, "law"):
            continue
        if e.get("what") not in pl.LAW_WHATS:
            rep.err("%s: `what` must be one of: %s" % (where, ", ".join(pl.LAW_WHATS)))
        held = e.get("held") or {}
        if check_keys(rep, where + " held", held, "held") and held.get("status") not in pl.HELD_STATUS:
            rep.err("%s held: `status` must be one of: %s" % (where, ", ".join(pl.HELD_STATUS)))
        if e.get("url") or held.get("status") != "none exists":
            check_sourced(rep, where, e)
        if e.get("get") is not None:
            check_get(rep, where, e["get"])
        for sub in ("bulk", "terms"):
            if e.get(sub) not in (None, ""):
                check_keys(rep, "%s %s" % (where, sub), e[sub], sub)
                if (e[sub] or {}).get("url"):
                    check_url(rep, "%s %s url" % (where, sub), e[sub]["url"])
    for i, b in enumerate(rec.get("legislature") or []):
        where = "legislature %d (%s)" % (i + 1, (b or {}).get("body"))
        if not check_keys(rep, where, b, "legislature"):
            continue
        check_sourced(rep, where, b)
        check_videos(rep, where, b)
        for j, c in enumerate(b.get("committees") or []):
            cw = "%s committee %d (%s)" % (where, j + 1, (c or {}).get("name"))
            if check_keys(rep, cw, c, "committees"):
                check_sourced(rep, cw, c)
                check_videos(rep, cw, c)
    for i, a in enumerate(rec.get("agencies") or []):
        where = "agency %d (%s)" % (i + 1, (a or {}).get("name"))
        if check_keys(rep, where, a, "agencies"):
            if a.get("kind") not in pl.AGENCY_KINDS:
                rep.err("%s: `kind` must be one of: %s" % (where, ", ".join(pl.AGENCY_KINDS)))
            check_sourced(rep, where, a)
            check_videos(rep, where, a)
    for i, f in enumerate(rec.get("feeds") or []):
        where = "feed %d (%s)" % (i + 1, (f or {}).get("name"))
        if check_keys(rep, where, f, "feeds"):
            check_sourced(rep, where, f)
    scan_people(rep, "file", rec)


def state_urls(rec):
    out = []

    def walk(v):
        if isinstance(v, dict):
            for k, x in v.items():
                if k in URL_FIELDS + ("source",) and http(x) and x not in out:
                    out.append(x)
                else:
                    walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    walk(rec)
    return out


def check_file(path, links=False, fix=False):
    rep = Report(path)
    if not os.path.isfile(path):
        rep.err("there is no file at this path")
        return rep
    try:
        rec = pl.load(path)
    except Exception as e:
        rep.err("the file is not valid YAML: %s" % str(e).replace("\n", " ")[:300])
        return rep
    if os.path.basename(path) == os.path.basename(pl.VENDORS_FILE):
        check_vendors(rep, rec)
        return rep
    state = pl.is_state_file(path)
    if fix and isinstance(rec, dict):
        (pl.write_state if state else pl.write)(rec, path)
    (check_state_record if state else check_record)(rep, rec, path)
    if links and not rep.errors:
        if state:
            for u in state_urls(rec):
                outcome, words = open_link(u)
                line = "%s: %s" % (u, words)
                (rep.notes.append if outcome in ("ok", "skipped") else rep.err if outcome == "dead" else rep.warn)(line)
        else:
            check_links(rep, rec)
    return rep


def main():
    ap = argparse.ArgumentParser(description="Check Tocqueville place files.")
    ap.add_argument("files", nargs="*")
    ap.add_argument("--all", action="store_true", help="check every place file (no web requests)")
    ap.add_argument("--states", help="with --all, only these states (comma separated)")
    ap.add_argument("--links", action="store_true", help="open each link once, politely")
    ap.add_argument("--fix", action="store_true", help="rewrite each file in the standard layout before checking")
    ap.add_argument("--quiet", action="store_true", help="print only files with errors or warnings")
    args = ap.parse_args()
    files = list(args.files)
    if args.all:
        states = set(args.states.upper().split(",")) if args.states else None
        files += [pl.VENDORS_FILE] + list(pl.iter_state_files(states=states)) + list(pl.iter_files(states=states))
    if not files:
        ap.print_help()
        return 2
    n_err = n_warn = 0
    bad_files = 0
    for f in files:
        rep = check_file(f, links=args.links, fix=args.fix)
        n_err += len(rep.errors)
        n_warn += len(rep.warnings)
        if rep.errors:
            bad_files += 1
        if args.quiet and not rep.errors and not rep.warnings:
            continue
        status = "FAIL" if rep.errors else ("OK, with warnings" if rep.warnings else "OK")
        print("%s  %s" % (status, f))
        for e in rep.errors:
            print("   error:   " + e)
        for w in rep.warnings:
            print("   warning: " + w)
        for n in rep.notes:
            print("   link:    " + n)
    print("checked %d file(s): %d with errors, %d error(s), %d warning(s)" % (len(files), bad_files, n_err, n_warn))
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
