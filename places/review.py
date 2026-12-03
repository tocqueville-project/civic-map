"""The automated review: confirm every fact a change adds to a place file against its own source page.

A helper hands back facts in a fixed shape (AGENTS.md), so most of the review is mechanical. For each government
a change touches, this compares the file before and after, and for every fact added or changed it:

  - runs the format checker (check.py) on the new file;
  - refuses edits to the fields only the project's tools write (the Census block, `saved`, the id and name);
  - opens the source page once, politely (robots rules honored, one request at a time per site, never past a bot
    check, a sign in or a refusal), and confirms the page is an official one, that it links to the address
    recorded, and that a zoning quote or a board's name really appears on it;
  - opens the address itself, and a `get` block's sample, and checks the sample is the kind of file it says;
  - checks that a code's `host`, or an agenda or video page's `platform`, names the vendor its address is on.

Each fact ends as confirmed, needs a person (the review could not tell: a page built by script, a site that refuses
scripts, a source that is not plainly official) or a problem (a dead link, a quote not on the page, a source that
does not link to the address). The change as a whole passes only when every fact is confirmed; anything a person
must look at is listed for them. The review never edits a file and never runs anything from the change.

    python -I places/review.py --base origin/main [--head HEAD] [--out report.md] [--json r.json]
    python -I places/review.py --no-links ...      (format and field checks only, no web requests)
"""
import argparse
import html
import http.client
import ipaddress
import json
import os
import re
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402
import placelib as pl  # noqa: E402

CONFIRMED, PERSON, PROBLEM = "confirmed", "needs a person", "problem"
PROTECTED = ("id", "name", "kind", "state", "county_id", "counties", "has_government", "governed_by", "census",
             "saved")
# hosts that are never the official source of a government's own record, though they can point to one
NOT_OFFICIAL = ("wikipedia.org", "ballotpedia.org", "google.com", "bing.com", "duckduckgo.com", "yahoo.com",
                "facebook.com", "x.com", "twitter.com", "linkedin.com", "yelp.com", "mapquest.com", "patch.com",
                "citydata.com", "city-data.com", "niche.com", "usa.com", "civicinfo.org", "hamlet.com",
                "myhamlet.com", "opengov.com")
# video and social hosts: a channel there is the government's only when the government's own site links to it
SELF_VOUCHING = ("youtube.com", "youtu.be", "vimeo.com", "boxcast.site", "boxcast.tv")
# vendors that publish for governments on accounts only the vendor creates, so a page on their host is the
# government's own publication; self-service hosts (Zoom, Drive, YouTube, BoxCast) are not on this list
PUBLISHERS = ("ecode360", "municode", "american-legal", "code-publishing", "encodeplus", "municipal-code-online",
              "civicclerk", "legistar", "granicus", "swagit", "primegov", "boarddocs", "escribe", "suiteone",
              "municode-meetings", "iqm2", "utah-public-notice", "sliq")
# a local government's own .us name: ci.<place>.<st>.us, co.<county>.<st>.us, town.<place>.<st>.us and the like,
# delegated through the state, unlike a .us name anyone can register
LOCAL_US = re.compile(r"^([a-z0-9-]+\.)+[a-z0-9-]+\.[a-z]{2}\.us$")
FORMAT_TYPES = {"pdf": ("application/pdf",), "html": ("text/html", "application/xhtml"),
                "json": ("json",), "xml": ("xml",), "rss": ("xml", "rss"), "csv": ("csv", "text/plain"),
                "video": ("video/", "mpegurl", "octet-stream"), "audio": ("audio/", "octet-stream"),
                "word": ("msword", "officedocument"), "zip": ("zip",)}

_pages = {}


# ---- reading a page once --------------------------------------------------------------------------------------

def private_host(host):
    """Never let a change send the review to a machine on a private network. A name that does not resolve, or any
    error, counts as private: the review fails closed."""
    try:
        infos = socket.getaddrinfo(host, None)
        if not infos:
            return True
        for info in infos:
            ip = ipaddress.ip_address(info[4][0])
            if not ip.is_global:
                return True
    except Exception:
        return True
    return False


def checked_ip(host):
    """Resolve a host once and return an address to connect to, refusing if any address it has is not public."""
    infos = socket.getaddrinfo(host, None, proto=socket.IPPROTO_TCP)
    ips = [info[4][0] for info in infos]
    if not ips or any(not ipaddress.ip_address(ip).is_global for ip in ips):
        raise OSError("%s points inside a private network; not opened" % host)
    return ips[0]


# Connections go to the very address that was checked, so a name that changes its answer between the check and the
# connection (DNS rebinding) cannot lead the review inside a private network. HTTPS still verifies the site's own
# name (server_hostname), so the certificate check is unchanged.
class _PinnedHTTPConnection(http.client.HTTPConnection):
    def connect(self):
        self.sock = socket.create_connection((checked_ip(self.host), self.port), self.timeout)


class _PinnedHTTPSConnection(http.client.HTTPSConnection):
    def connect(self):
        sock = socket.create_connection((checked_ip(self.host), self.port), self.timeout)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.host)


class _PinnedHTTPHandler(urllib.request.HTTPHandler):
    def http_open(self, req):
        return self.do_open(_PinnedHTTPConnection, req)


class _PinnedHTTPSHandler(urllib.request.HTTPSHandler):
    def https_open(self, req):
        return self.do_open(_PinnedHTTPSConnection, req, context=self._context)


class _CheckedRedirects(urllib.request.HTTPRedirectHandler):
    """Every redirect is checked again before it is followed: a public address must not lead inside a private
    network, to a host the review never opens, or (except when reading robots rules) to a page the robots rules
    close."""
    robots = True

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        host = check.host_of(newurl)
        if not check.http(newurl) or private_host(host) or check.no_request(host) or                 (self.robots and not robots_allows(newurl)):
            raise urllib.error.HTTPError(newurl, 403, "redirect not followed", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class _RobotsRedirects(_CheckedRedirects):
    robots = False


_opener = urllib.request.build_opener(_PinnedHTTPHandler, _PinnedHTTPSHandler, _CheckedRedirects)
_robots_opener = urllib.request.build_opener(_PinnedHTTPHandler, _PinnedHTTPSHandler, _RobotsRedirects)
_robots = {}


def robots_allows(u):
    """The site's robots rules for this address, read once per site through the same guarded connection."""
    p = urllib.parse.urlparse(u)
    base = "%s://%s" % (p.scheme, p.netloc)
    if base not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            check.polite_wait(p.hostname or "")
            req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": check.UA})
            with _robots_opener.open(req, timeout=15) as r:
                rp.parse(r.read(200000).decode("utf-8", "replace").splitlines())
        except urllib.error.HTTPError as e:
            rp.parse([] if e.code in (404, 410) else ["User-agent: *", "Disallow:"])
        except Exception:
            rp.parse([])
        _robots[base] = rp
    try:
        return _robots[base].can_fetch(check.UA, u)
    except Exception:
        return True


def fetch(u, limit=600000):
    """(outcome, words, text, content type). outcome: ok | skipped | bot | refused | dead | error."""
    if u in _pages:
        return _pages[u]
    host = check.host_of(u)
    if not check.http(u) or not host:
        out = ("error", "not a web address", "", "")
    elif private_host(host):
        out = ("error", "the address points inside a private network; not opened", "", "")
    elif check.no_request(host):
        out = ("skipped", "%s has refused or walled automated requests before, so the review does not open it"
               % host, "", "")
    elif not robots_allows(u):
        out = ("skipped", "the site's robots rules ask scripts to stay away from this page", "", "")
    else:
        check.polite_wait(host)
        req = urllib.request.Request(u, headers={"User-Agent": check.UA,
                                                 "Accept": "text/html,application/pdf,*/*"})
        try:
            with _opener.open(req, timeout=30) as r:
                body = r.read(limit)
                ctype = r.headers.get("Content-Type", "")
                final = r.geturl()
            low = body[:65536].decode("latin-1", "replace").lower()
            if ("html" in ctype.lower() and any(m in low for m in check.BOT_PAGE_MARKERS)) or \
                    check.BOT_URL_RE.search(final or ""):
                out = ("bot", "the site answered with a bot check; not passed or worked around", "", ctype)
            else:
                out = ("ok", "opened", body.decode("utf-8", "replace"), ctype)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                out = ("bot", "the site answered 429 Too Many Requests; not retried", "", "")
            elif e.code in (404, 410):
                out = ("dead", "the page is gone (%d)" % e.code, "", "")
            elif e.code in (401, 403):
                out = ("refused", "the site refused a script (%d)" % e.code, "", "")
            else:
                out = ("error", "the site answered %d" % e.code, "", "")
        except Exception as e:  # DNS failure, timeout, bad certificate
            out = ("error", "could not open it (%s)" % str(e)[:100], "", "")
    _pages[u] = out
    return out


def norm_url(u):
    p = urllib.parse.urlparse(html.unescape(u or "").strip())
    host = (p.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = urllib.parse.unquote(p.path or "").rstrip("/").lower()
    return host + path + (("?" + p.query.lower()) if p.query else "")


def links_on(page_text, base):
    out = set()
    for m in re.finditer(r"""(?:href|src|data-src)\s*=\s*["']([^"'#]+)""", page_text, re.I):
        try:
            out.add(norm_url(urllib.parse.urljoin(base, html.unescape(m.group(1)))))
        except ValueError:
            continue
    return out


def words_of(page_text):
    t = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", page_text)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return plain(t)


def plain(t):
    t = (t or "").lower().replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"[^a-z0-9']+", " ", t).strip()


def site_of(host):
    """The registered part of a host name: example-town.gov, co.adams.in.us, carmel.in.gov."""
    parts = (host or "").lower().split(".")
    if parts and parts[0] == "www":
        parts = parts[1:]
    if len(parts) >= 4 and parts[-1] == "us":            # ci.example.in.us, co.adams.in.us
        return ".".join(parts[-4:])
    return ".".join(parts[-2:])


def official(source, rec):
    """confirmed when the source is plainly official; PERSON when it may be; PROBLEM when it never is."""
    host = check.host_of(source)
    if any(host == h or host.endswith("." + h) for h in NOT_OFFICIAL):
        return PROBLEM, "%s is not an official page; it can point to one, but the source must be the official page" % host
    if any(host == h or host.endswith("." + h) for h in SELF_VOUCHING):
        return PERSON, ("a channel on %s is the government's only when its own website links to it; the source should "
                        "be that page on the government's website" % host)
    if host.endswith(".gov") or host.endswith(".mil") or LOCAL_US.match(host):
        return CONFIRMED, ""
    site = ((rec.get("website") or {}).get("url")) or ""
    if site and site_of(check.host_of(site)) == site_of(host):
        return CONFIRMED, ""
    for kind in ("codes", "agendas", "video"):
        v = pl.vendor_for(kind, {"url": source})
        if v and v["id"] in PUBLISHERS:
            return CONFIRMED, ""
    return PERSON, "%s is not a .gov site, the government's own website or a known vendor; a person confirms it is official" % host


# ---- what a change adds ---------------------------------------------------------------------------------------

def facts_added(old, new):
    """[(item, where, block)] for every block added or changed between two versions of a place file."""
    out = []
    for k in ("website", "zoning", "agendas", "video"):
        a, b = (old or {}).get(k) or {}, new.get(k) or {}
        if b and a != b:
            out.append((k, k, b))
    for k, key in (("codes", "url"), ("boards", "name")):
        before = {json.dumps(x, sort_keys=True, default=str) for x in (old or {}).get(k) or [] if isinstance(x, dict)}
        for i, b in enumerate(new.get(k) or []):
            if isinstance(b, dict) and json.dumps(b, sort_keys=True, default=str) not in before:
                out.append((k[:-1], "%s[%d]" % (k, i), b))
    return out


def protected_changes(old, new):
    if old is None:
        return ["the file is new; only the project's tools add governments"]
    return ["`%s` was changed; only the project's tools write it" % k for k in PROTECTED if old.get(k) != new.get(k)]


# ---- confirming one fact --------------------------------------------------------------------------------------

def page_links_to(source, url):
    """CONFIRMED when the source page links to url, PERSON when the review cannot tell, PROBLEM when it does not."""
    if norm_url(source) == norm_url(url):
        return CONFIRMED, "the source is the address itself"
    o, words, text, ctype = fetch(source)
    if o != "ok":
        return PERSON, "the source page could not be read by script (%s)" % words
    links = links_on(text, source)
    want = norm_url(url)
    if want in links or any(l.startswith(want) or want.startswith(l) and len(l) > len(want) * 0.8 for l in links):
        return CONFIRMED, "the source page links to it"
    if len(words_of(text)) < 400 or "<noscript" in text.lower():
        return PERSON, "the source page is built by script, so its links could not be read; a person checks"
    return PROBLEM, "the source page does not link to this address"


def opens(url, what="the address"):
    o, words, text, ctype = fetch(url)
    if o == "ok":
        return CONFIRMED, "%s opens" % what, ctype
    if o == "dead":
        return PROBLEM, "%s is gone (%s)" % (what, words), ""
    return PERSON, "%s could not be opened by script (%s)" % (what, words), ""


def worst(*results):
    order = {CONFIRMED: 0, PERSON: 1, PROBLEM: 2}
    return max(results, key=lambda r: order[r[0]])


def review_fact(item, block, rec, links=True):
    """[(result, reason)] for one fact."""
    res = []
    if not links:
        return [(PERSON, "links were not opened in this run")]
    src = block.get("source")
    url = block.get("url")
    if src and check.http(src):
        res.append(official(src, rec))
    elif item == "video" and block.get("status") == "none found":
        res.append((PERSON, "a 'none found' answer cannot be confirmed by script; a person spot checks it"))
    elif item == "zoning" and block.get("answer") in (None, "unknown"):
        return [(CONFIRMED, "no answer added")]
    if item == "website" and url:
        r, why, _ = opens(url, "the website")
        res.append((r, why))
    if item == "zoning":
        q = block.get("quote")
        if q and src:
            o, words, text, _ = fetch(src)
            if o != "ok":
                res.append((PERSON, "the source page could not be read by script (%s), so the quote was not checked" % words))
            elif plain(q) and plain(q) in words_of(text):
                res.append((CONFIRMED, "the quoted words are on the source page"))
            elif len(words_of(text)) < 400:
                res.append((PERSON, "the source page is built by script or is a scan; a person checks the quote"))
            else:
                res.append((PROBLEM, "the quoted words are not on the source page"))
        elif block.get("how_sure") == "confirmed":
            res.append((PROBLEM, "a confirmed answer needs the official words quoted"))
        else:
            res.append((PERSON, "no quote to check; a person reads the source"))
    if item == "board":
        name = block.get("name") or ""
        if src:
            o, words, text, _ = fetch(src)
            if o == "ok" and plain(name) and plain(name) in words_of(text):
                res.append((CONFIRMED, "the board's name is on the source page"))
            elif o == "ok" and len(words_of(text)) >= 400:
                res.append((PERSON, "the board's name as written is not on the source page; a person checks the wording"))
            else:
                res.append((PERSON, "the source page could not be read by script; a person checks the board"))
        if url:
            r, why, _ = opens(url, "the board's page")
            res.append((r, why))
    if item in ("code", "agendas", "video") and url and block.get("status", "found") != "none found":
        kind = {"code": "codes"}.get(item, item)
        if item == "video" and re.search(r"youtube\.com/watch|youtu\.be/", url):
            res.append((PROBLEM, "this is one recording; record the channel or archive that lists them all"))
        v = pl.vendor_for(kind, {"url": url})
        named = block.get("host" if item == "code" else "platform")
        if v and named and str(named).lower() not in v["_values"] and named != "other":
            res.append((PROBLEM, "the address is on %s, so `%s` should be %s" % (
                v["name"], "host" if item == "code" else "platform", " or ".join(repr(x) for x in v["values"][:2]))))
        linked = page_links_to(src, url) if src else None
        if linked:
            res.append(linked)
        if linked and linked[0] == CONFIRMED and norm_url(src) != norm_url(url) and                 check.no_request(check.host_of(url)):
            # the official page links to it; the host itself is never opened by script, and need not be
            res.append((CONFIRMED, "%s is not opened by script, but the official page links to it" % check.host_of(url)))
        else:
            r, why, _ = opens(url)
            res.append((r, why))
    g = block.get("get")
    if isinstance(g, dict) and g.get("how") not in (None, "cannot") and g.get("sample"):
        r, why, ctype = opens(g["sample"], "the download sample")
        res.append((r, why))
        if r == CONFIRMED:
            fmts = [f.strip().lower() for f in str(g.get("formats") or "").replace("/", ",").split(",") if f.strip()]
            wants = [t for f in fmts for t in FORMAT_TYPES.get(f, ())]
            if wants and not any(w in ctype.lower() for w in wants):
                res.append((PERSON, "the sample came back as %s, not %s; a person checks" % (
                    ctype.split(";")[0] or "an unknown type", ", ".join(fmts))))
    elif isinstance(g, dict) and g.get("how") == "cannot":
        res.append((PERSON, "says it cannot be downloaded (%s); a person spot checks" % g.get("blocks")))
    return res or [(PERSON, "nothing the review knows how to check")]


# ---- a whole change -------------------------------------------------------------------------------------------

def review_pairs(pairs, links=True, author=None):
    """pairs: [(path, old record or None, new record)]. Returns the report as a dict."""
    govs = []
    for path, old, new in pairs:
        g = {"file": path, "id": (new or {}).get("id"), "name": (new or {}).get("name"),
             "state": (new or {}).get("state"), "errors": [], "facts": []}
        rep = check.Report(path)
        check.check_record(rep, new, None)
        g["errors"] += ["format: " + e for e in rep.errors]
        g["warnings"] = rep.warnings
        g["errors"] += protected_changes(old, new or {})
        for item, where, block in facts_added(old, new or {}):
            results = review_fact(item, block, new, links=links)
            verdict = worst(*results)[0]
            # a confirmation of a script's finding is checked exactly like a new fact, and a person checks that it
            # names the pull request's own author, since moves are credited to that name
            if block.get("confirmed_by"):
                where += " (confirmed)"
                who = str(block["confirmed_by"]).split(",")[0].strip()
                if not author or who.lower() != ("github:" + author).lower():
                    results.append((PERSON, "confirmed by %s, who is not this change's author%s; a person checks it"
                                    % (who, "" if author else " (no author given)")))
                    verdict = worst(*results)[0]
            g["facts"].append({"item": item, "where": where, "url": block.get("url") or block.get("answer"),
                               "source": block.get("source"), "verdict": verdict,
                               "why": [w for r, w in results if w and (r != CONFIRMED or verdict == CONFIRMED)]})
        govs.append(g)
    n = {CONFIRMED: 0, PERSON: 0, PROBLEM: 0}
    for g in govs:
        for f in g["facts"]:
            n[f["verdict"]] += 1
    errors = sum(len(g["errors"]) for g in govs)
    if errors or n[PROBLEM]:
        verdict = "changes needed"
    elif n[PERSON]:
        verdict = "needs a person"
    else:
        verdict = "passed"
    return {"verdict": verdict, "governments": govs, "counts": n, "errors": errors, "links": links,
            "reviewed": time.strftime("%Y-%m-%d")}


def report_md(r):
    word = {"passed": "Passed: every fact was confirmed against its source page.",
            "needs a person": "Needs a person: nothing is wrong, but some facts could not be confirmed by script.",
            "changes needed": "Changes needed: some facts did not hold up, or the files break the format."}
    out = ["## Automated review: %s" % r["verdict"], "", word[r["verdict"]], "",
           "%d facts confirmed, %d for a person to look at, %d problems, %d format or field errors." % (
               r["counts"][CONFIRMED], r["counts"][PERSON], r["counts"][PROBLEM], r["errors"]), ""]
    if not r["links"]:
        out += ["Links were not opened in this run, so only the format and the fields were checked.", ""]
    for g in r["governments"]:
        out += ["### %s (%s)" % (g["name"], g["id"]), "", "`%s`" % g["file"], ""]
        for e in g["errors"]:
            out.append("- **Error:** " + e)
        for w in g.get("warnings") or []:
            out.append("- Warning: " + w)
        if g["facts"]:
            out += ["", "| Item | Address or answer | Result | Why |", "|---|---|---|---|"]
            for f in g["facts"]:
                out.append("| %s | %s | %s | %s |" % (f["where"], str(f["url"] or "").replace("|", "/"),
                                                     f["verdict"], "; ".join(f["why"]).replace("|", "/")))
        elif not g["errors"]:
            out.append("No facts were added or changed.")
        out.append("")
    out += ["The review opens each page once, honors robots rules, and never passes a bot check, a sign in or a "
            "refusal. A person merges every change."]
    return "\n".join(out)


# ---- reading a change from git --------------------------------------------------------------------------------

def git(*args, cwd=None):
    return subprocess.run(["git"] + list(args), cwd=cwd, capture_output=True, text=True, encoding="utf-8").stdout


def pairs_from_git(base, head, repo):
    names = git("diff", "--name-only", "--diff-filter=AMR", "%s...%s" % (base, head), "--", "places/data/",
                cwd=repo).split()
    pairs = []
    for name in names:
        if not name.endswith(".yaml") or pl.is_state_file(name):
            continue
        old_text = git("show", "%s:%s" % (base, name), cwd=repo)
        new_text = git("show", "%s:%s" % (head, name), cwd=repo)
        try:
            new = pl.loads(new_text)
        except Exception as e:
            pairs.append((name, None, {"id": None, "name": name, "_broken": str(e)[:200]}))
            continue
        old = pl.loads(old_text) if old_text.strip() else None
        pairs.append((name, old, new))
    return pairs


def main():
    ap = argparse.ArgumentParser(description="Review the place files a change touches, fact by fact.")
    ap.add_argument("--base", required=True, help="the git ref the change starts from (origin/main)")
    ap.add_argument("--head", default="HEAD", help="the git ref holding the change")
    ap.add_argument("--repo", default=pl.TOCQ, help="the repository folder")
    ap.add_argument("--no-links", action="store_true", help="check format and fields only; open no pages")
    ap.add_argument("--author", help="the change's GitHub account; a confirmation naming anyone else goes to a person")
    ap.add_argument("--out", help="write the report (Markdown) here")
    ap.add_argument("--json", help="write the report (JSON) here")
    args = ap.parse_args()
    pairs = pairs_from_git(args.base, args.head, args.repo)
    r = review_pairs(pairs, links=not args.no_links, author=args.author)
    text = report_md(r) if pairs else "## Automated review\n\nNo place files were changed."
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(r, f, indent=1)
    print(text)
    print("\nverdict:", r["verdict"] if pairs else "nothing to review")
    return 1 if r["verdict"] == "changes needed" else 0


if __name__ == "__main__":
    sys.exit(main())
