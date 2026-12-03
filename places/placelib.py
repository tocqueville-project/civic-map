"""Shared pieces for the Tocqueville gap map: place file names, reading and writing place files, and gaps.

A place file is one small YAML file per local government under places/data/<ST>/. Its layout is
described in places/README.md and AGENTS.md. Everything here is plain Python plus PyYAML.
"""
import datetime
import os
import re
import unicodedata

import yaml

FORMAT_VERSION = 1
HERE = os.path.dirname(os.path.abspath(__file__))
TOCQ = os.path.dirname(HERE)
PROJECT = os.path.dirname(TOCQ)
DATA_DIR = os.path.join(HERE, "data")            # the place files
BUILD_DIR = os.path.join(PROJECT, "data", "places")   # built outputs, never committed
RAW_DIR = os.path.join(PROJECT, "data", "raw")

HEADER = "# Tocqueville place file, format 1. How to fill it in: AGENTS.md\n"

STATES = {
    "01": "AL", "02": "AK", "04": "AZ", "05": "AR", "06": "CA", "08": "CO", "09": "CT", "10": "DE", "11": "DC",
    "12": "FL", "13": "GA", "15": "HI", "16": "ID", "17": "IL", "18": "IN", "19": "IA", "20": "KS", "21": "KY",
    "22": "LA", "23": "ME", "24": "MD", "25": "MA", "26": "MI", "27": "MN", "28": "MS", "29": "MO", "30": "MT",
    "31": "NE", "32": "NV", "33": "NH", "34": "NJ", "35": "NM", "36": "NY", "37": "NC", "38": "ND", "39": "OH",
    "40": "OK", "41": "OR", "42": "PA", "44": "RI", "45": "SC", "46": "SD", "47": "TN", "48": "TX", "49": "UT",
    "50": "VT", "51": "VA", "53": "WA", "54": "WV", "55": "WI", "56": "WY",
}
STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado",
    "CT": "Connecticut", "DE": "Delaware", "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia",
    "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas",
    "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan",
    "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina",
    "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
    "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
    "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
    "WI": "Wisconsin", "WY": "Wyoming",
}
FIPS_OF = {v: k for k, v in STATES.items()}

# What each kind of id holds. The id is the jurisdiction plus the Census geography and code (FORMAT.md).
ID_RE = re.compile(r"^us-([a-z]{2})/(county-\d{5}|place-\d{7}|cousub-\d{10})$")

KINDS = ("county", "city", "town", "village", "borough", "township", "plantation", "municipality",
         "consolidated government")
ZONING_ANSWERS = ("yes", "partly", "no", "unknown")
HOW_SURE = ("confirmed", "likely", "unverified")
BOARD_KINDS = ("governing", "planning", "zoning", "other")
CODE_WHATS = ("code of ordinances", "zoning ordinance", "unified development ordinance", "land development code",
              "subdivision regulations", "comprehensive plan", "other")
CODE_HOSTS = ("municode", "ecode360", "american legal", "code publishing", "encodeplus", "municipal code online",
              "own site", "other")
VIDEO_STATUS = ("found", "none found")
# How a government's recordings are kept, and whether they carry words, so a script knows how to list them and
# whether a transcript can come from captions instead of speech to text.
VIDEO_ORGANIZED = ("one recording per meeting", "one recording per day", "livestream archive",
                   "live only, no recordings kept", "other")
VIDEO_CAPTIONS = ("captions on the video", "the government's own transcript", "none", "could not tell")
ACCESS = ("open", "sign in required", "human check", "could not open")

# Gaps, in the order they are listed. Each is something a person or an AI helper can fill.
GAP_ORDER = ("zoning", "code", "boards", "agendas", "video", "code_text", "transcripts")
GAP_WORDS = {
    "zoning": "whether it makes its own zoning rules",
    "code": "where its code of ordinances or zoning ordinance can be read",
    "boards": "its boards (council or commission, plan commission, zoning board)",
    "agendas": "where it posts meeting agendas",
    "video": "where it posts meeting video",
    "code_text": "a saved copy of its code text",
    "transcripts": "saved meeting transcripts",
}
# The five things a helper finds by reading the government's own pages; the map colors by how many are found.
FOUND_ITEMS = ("zoning", "code", "boards", "agendas", "video")


def today():
    return datetime.date.today().isoformat()


def slugify(text, limit=60):
    t = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode("ascii").lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    if len(t) > limit:
        t = t[:limit].rstrip("-")
    return t or "unnamed"


def state_of(place_id):
    m = ID_RE.match(place_id or "")
    return m.group(1).upper() if m else None


def local_part(place_id):
    return place_id.split("/", 1)[1]


def file_name(rec):
    return "%s-%s.yaml" % (local_part(rec["id"]), slugify(rec["name"]))


def file_path(rec, data_dir=DATA_DIR):
    return os.path.join(data_dir, state_of(rec["id"]), file_name(rec))


def iso(v):
    """Dates may be written with or without quotes; YAML reads unquoted ones as dates."""
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.isoformat()[:10]
    return v


def normalize(obj, key=None):
    """Undo YAML's guesses: unquoted dates come back as dates, and an unquoted yes or no comes back as true or
    false, so a zoning answer written as `answer: yes` still reads as the word yes."""
    if isinstance(obj, dict):
        return {k: normalize(v, k) for k, v in obj.items()}
    if isinstance(obj, list):
        return [normalize(v) for v in obj]
    if isinstance(obj, bool) and key == "answer":
        return "yes" if obj else "no"
    return iso(obj)


_Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def load(path):
    with open(path, encoding="utf-8") as f:
        data = yaml.load(f, Loader=_Loader)
    return normalize(data) if data is not None else None


def loads(text):
    data = yaml.load(text, Loader=_Loader)
    return normalize(data) if data is not None else None


class _Dumper(getattr(yaml, "CSafeDumper", yaml.SafeDumper)):
    pass


def _str_rep(dumper, value):
    style = "|" if "\n" in value else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", value, style=style)


_Dumper.add_representer(str, _str_rep)

# The order keys are written in, so every file reads the same way.
TOP_ORDER = ("id", "name", "kind", "state", "county_id", "counties", "has_government", "governed_by",
             "census", "website", "zoning", "codes", "boards", "agendas", "video", "saved", "notes", "updated")
BLOCK_ORDER = ("answer", "how_sure", "what", "name", "kind", "url", "host", "platform", "status", "access",
               "organized", "captions", "adopted", "quote", "source", "checked", "by", "confirmed_by",
               "confirmed", "note", "get")
CENSUS_ORDER = ("geoid", "cog_id", "gnis", "ocd_id", "census_name", "cog_name", "lsad", "funcstat", "population",
                "population_year", "lat", "lon", "also_geoids", "sources", "checked")


def _ordered(d, order):
    out = {}
    for k in order:
        if k in d:
            out[k] = d[k]
    for k in d:
        if k not in out:
            out[k] = d[k]
    return out


def tidy(rec):
    rec = _ordered(rec, TOP_ORDER)
    if isinstance(rec.get("census"), dict):
        rec["census"] = _ordered(rec["census"], CENSUS_ORDER)
    for k in ("website", "zoning", "agendas", "video"):
        if isinstance(rec.get(k), dict):
            rec[k] = _ordered(rec[k], BLOCK_ORDER)
    for k in ("codes", "boards"):
        if isinstance(rec.get(k), list):
            rec[k] = [_ordered(x, BLOCK_ORDER) if isinstance(x, dict) else x for x in rec[k]]
    for b in [rec.get("agendas"), rec.get("video")] + list(rec.get("codes") or []):
        if isinstance(b, dict) and isinstance(b.get("get"), dict):
            b["get"] = _ordered(b["get"], GET_ORDER)
    return rec


def dumps(rec):
    text = yaml.dump(tidy(rec), Dumper=_Dumper, sort_keys=False, allow_unicode=True, default_flow_style=False,
                     width=10000)
    # an empty value reads more plainly as a blank than as the word null
    text = re.sub(r": null$", ":", text, flags=re.M)
    return HEADER + text


def write(rec, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = dumps(rec)
    old = None
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = f.read()
    if old == text:
        return False
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return True


def iter_files(data_dir=DATA_DIR, states=None):
    """The local governments' place files (state and federal files are read with iter_state_files)."""
    if not os.path.isdir(data_dir):
        return
    for st in sorted(os.listdir(data_dir)):
        d = os.path.join(data_dir, st)
        if not os.path.isdir(d) or (states and st not in states):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".yaml") and not is_state_file(fn):
                yield os.path.join(d, fn)


# ---- state and federal files ---------------------------------------------------------------------------------
# One file per state, the District of Columbia and the federal government, beside the state's place files:
# data/FL/state-12-florida.yaml, data/US/federal-united-states.yaml. It records the jurisdiction's own sources:
# its codes of law, its legislature's chambers and committees, its agencies' meetings, and its official data feeds.

STATE_ID_RE = re.compile(r"^us(-[a-z]{2})?$")
STATE_FILE_RE = re.compile(r"^(state-\d{2}-[a-z0-9-]+|federal-united-states)\.yaml$")
STATE_TOP_ORDER = ("id", "name", "kind", "state", "census", "website", "law", "legislature", "agencies", "feeds",
                   "notes", "updated")
LAW_WHATS = ("statutes", "agency rules", "constitution", "rules register", "session laws", "other")
HELD_STATUS = ("built", "downloaded, not laid out", "not gathered", "no free official copy",
               "not published as a whole code", "none exists")
AGENCY_KINDS = ("utility commission", "other")
STATE_HEADER = ("# Tocqueville state file, format 1: this jurisdiction's own sources. How to fill it in: "
                "AGENTS.md\n")


def is_state_file(path):
    return STATE_FILE_RE.match(os.path.basename(path)) is not None


def state_file_name(rec):
    if rec["id"] == "us":
        return "federal-united-states.yaml"
    return "state-%s-%s.yaml" % (FIPS_OF[rec["state"]], slugify(rec["name"]))


def state_file_path(rec, data_dir=DATA_DIR):
    return os.path.join(data_dir, "US" if rec["id"] == "us" else rec["state"], state_file_name(rec))


def iter_state_files(data_dir=DATA_DIR, states=None):
    if not os.path.isdir(data_dir):
        return
    for st in sorted(os.listdir(data_dir)):
        d = os.path.join(data_dir, st)
        if not os.path.isdir(d) or (states and st not in states):
            continue
        for fn in sorted(os.listdir(d)):
            if is_state_file(fn):
                yield os.path.join(d, fn)


def dumps_state(rec):
    rec = _ordered(rec, STATE_TOP_ORDER)
    text = yaml.dump(rec, Dumper=_Dumper, sort_keys=False, allow_unicode=True, default_flow_style=False,
                     width=10000)
    text = re.sub(r": null$", ":", text, flags=re.M)
    return STATE_HEADER + text


def write_state(rec, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = dumps_state(rec)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            if f.read() == text:
                return False
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return True


# ---- what is found and what is missing ---------------------------------------------------------------------

def _filled(v):
    return v not in (None, "", [], {})


def has_code(rec):
    """A code counts when its address is known; a comprehensive plan alone is a plan, not a code."""
    return any(isinstance(c, dict) and _filled(c.get("url")) and c.get("what") != "comprehensive plan"
               for c in rec.get("codes") or [])


def board_kinds(rec):
    return {b.get("kind") for b in rec.get("boards") or [] if isinstance(b, dict) and _filled(b.get("name"))}


def found(rec):
    """Which of the five findable items this record holds."""
    out = {}
    zb = rec.get("zoning") or {}
    z = zb.get("answer")
    # an unverified answer is a lead to confirm, not a finding
    out["zoning"] = z in ("yes", "partly", "no") and zb.get("how_sure") in ("confirmed", "likely")
    out["code"] = has_code(rec)
    kinds = board_kinds(rec)
    needs_planning = z in ("yes", "partly")
    out["boards"] = "governing" in kinds and (not needs_planning or bool(kinds & {"planning", "zoning"}))
    out["agendas"] = _filled((rec.get("agendas") or {}).get("url"))
    v = rec.get("video") or {}
    out["video"] = _filled(v.get("url")) and v.get("status", "found") != "none found"
    return out


# ---- the map game: six pieces per government, each blank, found or checked ------------------------------------

PIECES = ("website", "agendas", "video", "boards", "code", "zoning")
# Credits that mean a person, or the project's own research, read the fact on an official page. Every other credit
# (MyTown, Wikidata, the Census Bureau's list, a script such as the home page reader) is a finding that waits for a
# person to confirm it, which they record with `confirmed_by` and `confirmed`.
CHECKED_BY = ("github:", "earlier research", "tocqueville", "the project's own build")


def is_checked(block):
    """True when a person or the project's own research read this fact on an official page."""
    if not isinstance(block, dict):
        return False
    if str(block.get("confirmed_by") or "").startswith("github:"):
        return True
    return str(block.get("by") or "").strip().lower().startswith(CHECKED_BY)


def pieces(rec):
    """{piece: 'blank' | 'found' | 'checked'} for the six pieces of a local government ({} when it has none).
    'found' means a script or an open dataset found it and no person has confirmed it yet."""
    if rec.get("has_government") is False:
        return {}
    f = found(rec)
    out = {}

    def state(present, blocks):
        if not present:
            return "blank"
        return "checked" if any(is_checked(b) for b in blocks) else "found"

    w = rec.get("website") or {}
    out["website"] = state(_filled(w.get("url")), [w])
    out["agendas"] = state(f["agendas"], [rec.get("agendas")])
    out["video"] = state(f["video"], [rec.get("video")])
    boards = [b for b in rec.get("boards") or [] if isinstance(b, dict) and b.get("kind") == "governing"]
    out["boards"] = state(f["boards"], boards)
    codes = [c for c in rec.get("codes") or [] if isinstance(c, dict) and _filled(c.get("url"))
             and c.get("what") != "comprehensive plan"]
    out["code"] = state(f["code"], codes)
    zb = rec.get("zoning") or {}
    # an unverified answer is a lead: shown as found, waiting for a person
    lead = zb.get("answer") in ("yes", "partly", "no") and zb.get("how_sure") == "unverified"
    out["zoning"] = "found" if lead else state(f["zoning"], [zb])
    return out


def gaps(rec):
    """The gaps of a place, in a fixed order. A county equivalent with no government of its own has none."""
    if rec.get("has_government") is False:
        return []
    f = found(rec)
    out = [k for k in FOUND_ITEMS if not f[k]]
    saved = rec.get("saved") or {}
    if not saved.get("code"):
        out.append("code_text")
    if not saved.get("transcripts"):
        out.append("transcripts")
    return [g for g in GAP_ORDER if g in out]


def score(rec):
    """How many of the five findable items are found, 0 to 5."""
    return sum(1 for v in found(rec).values() if v)


# ---- how to download it: the vendor guides and the `get` block ---------------------------------------------
# Each code, agenda page and video page moves through three stages: mapped (its address is known), ready (a way to
# download it by script is known and was shown to work) and saved (the project holds a copy). A vendor guide in
# vendors.yaml makes every address on that vendor ready at once; an address on a government's own site needs its
# own `get` block, written by the helper who downloaded one sample from it.

VENDORS_FILE = os.path.join(HERE, "vendors.yaml")
VENDOR_WORKS = ("by script", "by script, limited", "asks scripts to stay away", "refuses scripts", "not tested yet")
READY_WORKS = ("by script", "by script, limited")
VENDOR_SERVES = ("codes", "agendas", "video")
GET_HOW = ("whole file", "data feed", "web pages", "files", "video", "cannot")
GET_BLOCKS = ("sign in required", "human check", "refused", "asks scripts to stay away", "nothing to download")
GET_ORDER = ("how", "steps", "formats", "sample", "tried", "blocks", "source", "by", "note")
STAGE_ITEMS = ("code", "agendas", "video")
STAGE_WORDS = ("not mapped", "mapped", "ready to download", "saved")

_vendors = None


def vendors():
    """The vendor guides, each with its address pattern compiled."""
    global _vendors
    if _vendors is None:
        with open(VENDORS_FILE, encoding="utf-8") as f:
            _vendors = yaml.safe_load(f) or []
        for v in _vendors:
            v["_values"] = {str(x).lower() for x in v.get("values") or []}
            v["_re"] = re.compile(v["url_match"], re.I) if v.get("url_match") else None
    return _vendors


def vendor_for(kind, entry):
    """The vendor guide for one code entry (kind 'codes') or an agendas or video block, or None."""
    if not isinstance(entry, dict):
        return None
    named = str(entry.get("host" if kind == "codes" else "platform") or "").lower()
    url = entry.get("url") or ""
    # the address says where a thing really is; the written name is the fallback
    for v in vendors():
        if kind in (v.get("serves") or []) and v["_re"] and url and v["_re"].search(url):
            return v
    for v in vendors():
        if kind in (v.get("serves") or []) and named and named in v["_values"]:
            return v
    return None


def get_ready(entry):
    """A `get` block shows a way to download it when it names one, a sample it downloaded and the day it tried."""
    g = entry.get("get") if isinstance(entry, dict) else None
    return (isinstance(g, dict) and g.get("how") in GET_HOW and g.get("how") != "cannot"
            and _filled(g.get("sample")) and _filled(g.get("tried")))


def entry_ready(kind, entry):
    if get_ready(entry):
        return True
    g = entry.get("get") if isinstance(entry, dict) else None
    if isinstance(g, dict) and g.get("how") == "cannot":
        return False
    v = vendor_for(kind, entry)
    return bool(v and v.get("works") in READY_WORKS)


def stages(rec):
    """Each item's stage, 0 not mapped, 1 mapped, 2 ready to download, 3 saved."""
    saved = rec.get("saved") or {}
    codes = [c for c in rec.get("codes") or [] if isinstance(c, dict) and _filled(c.get("url"))
             and c.get("what") != "comprehensive plan"]
    a = rec.get("agendas") or {}
    v = rec.get("video") or {}
    has_video = _filled(v.get("url")) and v.get("status", "found") != "none found"

    def stage(mapped, ready, kept):
        return 3 if kept else 2 if ready else 1 if mapped else 0
    return {
        "code": stage(bool(codes), any(entry_ready("codes", c) for c in codes), bool(saved.get("code"))),
        "agendas": stage(_filled(a.get("url")), _filled(a.get("url")) and entry_ready("agendas", a),
                         bool(saved.get("meetings"))),
        "video": stage(has_video, has_video and entry_ready("video", v), bool(saved.get("transcripts"))),
    }


def state_stages(rec):
    """Each source in a state or federal file with its stage: a list of {part, name, stage, url, how}.

    A body of law is saved when the project has built or downloaded it, and ready when the state offers a whole-code
    download or a `get` block shows a way. A chamber, committee or agency's hearings are ready when the state offers
    downloads, a `get` block shows a way, or a vendor guide covers the video host."""
    out = []
    for e in rec.get("law") or []:
        if not isinstance(e, dict):
            continue
        held = (e.get("held") or {}).get("status")
        bulk = (e.get("bulk") or {}).get("status")
        mapped = _filled(e.get("url"))
        ready = bulk == "found" or get_ready(e)
        saved = held in ("built", "downloaded, not laid out")
        out.append({"part": "law", "name": e.get("name") or e.get("what"), "what": e.get("what"),
                    "stage": 3 if saved else 2 if ready else 1 if mapped else 0, "url": e.get("url"),
                    "format": e.get("format"), "held": held, "bulk": e.get("bulk") or {}, "get": e.get("get"),
                    "blocks": e.get("blocks")})

    def hearing(part, name, block, video):
        video = video if isinstance(video, dict) else {}
        url = video.get("url") or video.get("example")
        mapped = _filled(url)
        vendor = vendor_for("video", {"platform": video.get("platform"), "url": url or ""}) if mapped else None
        ready = mapped and (block.get("download") == "yes" or get_ready(block)
                            or bool(vendor and vendor.get("works") in READY_WORKS))
        out.append({"part": part, "name": name, "stage": 2 if ready else 1 if mapped else 0, "url": url,
                    "platform": video.get("platform"), "vendor": vendor.get("id") if vendor else None,
                    "download": block.get("download"), "get": block.get("get")})
    for b in rec.get("legislature") or []:
        if not isinstance(b, dict):
            continue
        hearing("legislature", b.get("body"), b, b.get("hearings_video"))
        for c in b.get("committees") or []:
            if isinstance(c, dict):
                # a committee's recordings sit in its chamber's archive, so the chamber's download answer holds
                hearing("committee", "%s: %s" % (b.get("body"), c.get("name")),
                        dict(c, download=b.get("download")), c.get("video"))
    for a in rec.get("agencies") or []:
        if isinstance(a, dict):
            hearing("agency", a.get("name"), a, a.get("hearings_video") or a.get("meetings_video"))
    return out


def helpers(rec):
    """Who filled what: {'name': number of moves} from the `by` and `confirmed_by` fields that name a GitHub
    account. Each fact a helper added is one move, and so is each finding they confirmed."""
    out = {}

    def credit(v):
        if isinstance(v, str) and v.startswith("github:"):
            name = v[7:].split(",")[0].strip()
            if name:
                out[name] = out.get(name, 0) + 1

    def walk(x):
        if isinstance(x, dict):
            credit(x.get("by"))
            credit(x.get("confirmed_by"))
            for k, y in x.items():
                if k not in ("by", "confirmed_by"):
                    walk(y)
        elif isinstance(x, list):
            for y in x:
                walk(y)
    walk(rec)
    return out
