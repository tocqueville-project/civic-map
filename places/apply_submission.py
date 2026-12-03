"""Turn a hand-back (what a helper's AI produced, pasted into a GitHub issue form) into place file changes.

The hand-back is one YAML list, one item per government, each with its `id` and only the blocks the helper filled
(the task file from the map page shows the shape; AGENTS.md part 3 explains it). This script:

  - reads the YAML block from the issue's text;
  - finds each government's place file by its id;
  - fills blocks that are empty, adds new code and board entries, and adds `get`, `organized` and `captions` to an
    entry the file already has for the same address; it never overwrites a fact the file already holds with a
    different one (that is listed for a person instead);
  - credits every block it adds to the issue's author (`by: github:<name>, with an AI assistant`), whatever the
    hand-back says, so no one can sign work in someone else's name;
  - when a helper hands back the same fact a script or an open dataset already found (the same address, board or
    zoning answer), records that they confirmed it (`confirmed_by`, `confirmed`) and keeps the finder's credit;
  - writes the files, then runs the automated review (review.py) on them and writes its report.

    python -I places/apply_submission.py --body-file issue.md --author NAME [--issue N]
        [--report report.md] [--no-links] [--dry-run]

It never runs anything from the hand-back; the YAML is read as data only.
"""
import argparse
import copy
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import placelib as pl  # noqa: E402
import review  # noqa: E402

FILLABLE = ("website", "zoning", "codes", "boards", "agendas", "video")
ADD_TO_SAME = ("get", "organized", "captions", "access", "note", "adopted")


def yaml_from_body(body):
    """The YAML a helper pasted: the first ```yaml block, else the issue form's answer section, else the body."""
    m = re.search(r"```(?:ya?ml)?\s*\n(.*?)```", body, re.S)
    if m:
        return m.group(1)
    m = re.search(r"###\s*What your AI produced\s*\n(.*?)(?:\n###\s|\Z)", body, re.S)
    return m.group(1) if m else body


def file_for(pid):
    if not isinstance(pid, str) or not pl.ID_RE.match(pid):
        return None
    hits = glob.glob(os.path.join(pl.DATA_DIR, pl.state_of(pid), pl.local_part(pid) + "-*.yaml"))
    return hits[0] if len(hits) == 1 else None


def filled(b):
    if not isinstance(b, dict) or not b:
        return False
    if "answer" in b:
        return b.get("answer") not in (None, "", "unknown")
    return bool(b.get("url")) or b.get("status") == "none found"


def same(a, b):
    return review.norm_url(a.get("url") or "") == review.norm_url(b.get("url") or "") and bool(a.get("url"))


def credit(block, by, today):
    # a hand-back never writes who confirmed a fact; only confirm() does, for the issue's author
    block.pop("confirmed_by", None)
    block.pop("confirmed", None)
    block["by"] = by
    block.setdefault("checked", today)
    if isinstance(block.get("get"), dict):
        block["get"]["by"] = by
        block["get"].setdefault("tried", today)


def confirm(cur, by, today, what, notes):
    """Mark a finding as confirmed by this helper, unless a person or the project's research already checked it."""
    if pl.is_checked(cur):
        return
    cur["confirmed_by"] = by
    cur["confirmed"] = today
    notes.append("%s: confirmed what %s had found" % (what, str(cur.get("by") or "a script").split(",")[0]))


def merge(rec, item, by, today):
    """Apply one government's hand-back to its record. Returns (new record, notes)."""
    new = copy.deepcopy(rec)
    notes = []
    for k in item:
        if k not in FILLABLE and k != "id":
            notes.append("`%s` was left out: a hand-back may only fill %s" % (k, ", ".join(FILLABLE)))
    for k in ("website", "zoning", "agendas", "video"):
        b = item.get(k)
        if not isinstance(b, dict) or not b:
            continue
        b = copy.deepcopy(b)
        credit(b, by, today)
        cur = new.get(k) or {}
        # an unverified zoning lead, or a website address taken from the Census Bureau's list (often out of date),
        # gives way to what a helper read on the government's own pages
        unsure = (k == "zoning" and cur.get("how_sure") == "unverified") or \
                 (k == "website" and str(cur.get("by") or "").startswith("Census Bureau"))
        if not filled(cur) or unsure:
            new[k] = b
        elif k != "zoning" and same(cur, b):
            added = [x for x in ADD_TO_SAME if x in b and x not in cur]
            for x in added:
                cur[x] = b[x]
            if added:
                notes.append("%s: added %s to the address the file already had" % (k, ", ".join(added)))
            confirm(cur, by, today, k, notes)
            new[k] = cur
        elif k == "zoning" and cur.get("answer") == b.get("answer"):
            if b.get("quote") and not cur.get("quote"):
                cur["quote"] = b["quote"]
                if b.get("how_sure") == "confirmed":
                    cur["how_sure"] = "confirmed"
                notes.append("zoning: added the official words quoted")
            confirm(cur, by, today, k, notes)
            new[k] = cur
        elif cur != b:
            notes.append("%s: not applied, because the file already holds a different answer (%s); a person "
                         "decides which is right" % (k, cur.get("url") or cur.get("answer")))
    for k, key in (("codes", "url"), ("boards", "name")):
        entries = item.get(k)
        if not isinstance(entries, list):
            continue
        have = new.get(k) or []
        for e in entries:
            if not isinstance(e, dict):
                continue
            e = copy.deepcopy(e)
            credit(e, by, today)
            match = next((h for h in have if isinstance(h, dict) and (
                same(h, e) if key == "url" else review.plain(h.get("name")) == review.plain(e.get("name")))), None)
            if match is None:
                have.append(e)
            else:
                added = [x for x in ADD_TO_SAME + ("url",) if x in e and x not in match]
                for x in added:
                    match[x] = e[x]
                if added:
                    notes.append("%s: added %s to %s" % (k, ", ".join(added), e.get(key)))
                confirm(match, by, today, "%s %s" % (k, e.get(key)), notes)
        new[k] = have
    if new != rec:
        new["updated"] = today
    return new, notes


def main():
    ap = argparse.ArgumentParser(description="Apply a hand-back from a GitHub issue to the place files.")
    ap.add_argument("--body-file", required=True)
    ap.add_argument("--author", required=True, help="the GitHub account that opened the issue")
    ap.add_argument("--issue", default="")
    ap.add_argument("--report", help="write the review report (Markdown) here")
    ap.add_argument("--json", help="write a short result (JSON) here: files changed, verdict")
    ap.add_argument("--no-links", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="review the changes without writing the files")
    args = ap.parse_args()
    today = pl.today()
    author = re.sub(r"[^A-Za-z0-9-]", "", args.author)[:39]
    by = "github:%s, with an AI assistant" % author
    with open(args.body_file, encoding="utf-8") as f:
        body = f.read()
    problems, pairs, notes = [], [], {}
    try:
        items = pl.loads(yaml_from_body(body))
    except Exception as e:
        items = None
        problems.append("The hand-back is not valid YAML: %s" % str(e).replace("\n", " ")[:300])
    if isinstance(items, dict):
        items = [items]
    if items is not None and not isinstance(items, list):
        problems.append("The hand-back must be a YAML list, one item per government, each with its `id`.")
        items = []
    for item in items or []:
        if not isinstance(item, dict):
            problems.append("An item is not a block of fields: %r" % (str(item)[:80],))
            continue
        path = file_for(item.get("id"))
        if not path:
            problems.append("No place file has the id %r." % item.get("id"))
            continue
        old = pl.load(path)
        new, n = merge(old, item, by, today)
        rel = os.path.relpath(path, pl.TOCQ).replace(os.sep, "/")
        notes[rel] = n
        if new != old:
            pairs.append((rel, old, new))
            if not args.dry_run:
                pl.write(new, path)
    r = review.review_pairs(pairs, links=not args.no_links, author=author)
    head = ["## Hand-back%s from @%s" % ((" in issue #" + args.issue) if args.issue else "", author), ""]
    head.append("%d government(s) changed." % len(pairs))
    for p in problems:
        head.append("- **Not applied:** " + p)
    for rel, ns in notes.items():
        for x in ns:
            head.append("- `%s`: %s" % (rel, x))
    text = "\n".join(head) + "\n\n" + (review.report_md(r) if pairs else "Nothing was changed, so nothing was reviewed.")
    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            f.write(text)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump({"changed": [p[0] for p in pairs], "verdict": r["verdict"] if pairs else "nothing changed",
                       "names": [p[2].get("name") for p in pairs], "problems": problems}, f)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
