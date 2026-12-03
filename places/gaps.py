"""List places with gaps, biggest first, straight from the place files (no build needed).

    python -I places/gaps.py --state IN
    python -I places/gaps.py --state OH --kind township --gap code --limit 40
    python -I places/gaps.py --state IN --county "Hamilton County"
    python -I places/gaps.py --state IN --csv gaps-in.csv

Each line gives the population, the government, its kind, its county, what is still missing and the file to edit.
A county equivalent with no government of its own is never listed; its gaps belong to the government that runs it.
"""
import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import placelib as pl  # noqa: E402

FILL_GAPS = ("zoning", "code", "boards", "agendas", "video")   # the ones a helper fills by reading web pages


def main():
    ap = argparse.ArgumentParser(description="List Tocqueville places with gaps, biggest first.")
    ap.add_argument("--state", help="postal code, such as IN; several separated by commas")
    ap.add_argument("--kind", help="county, city, town, village, borough, township, ...")
    ap.add_argument("--gap", help="only places missing this: " + ", ".join(pl.GAP_ORDER))
    ap.add_argument("--county", help="only places in this county (its name, such as 'Hamilton County')")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--all-gaps", action="store_true", help="also count code text and transcripts, which tools fill")
    ap.add_argument("--csv", help="write every match to this CSV file as well")
    args = ap.parse_args()
    states = set(s.strip().upper() for s in args.state.split(",")) if args.state else None
    recs = []
    for path in pl.iter_files(states=states):
        try:
            r = pl.load(path)
        except Exception:
            continue
        if not isinstance(r, dict) or r.get("has_government") is False:
            continue
        if args.kind and r.get("kind") != args.kind:
            continue
        g = pl.gaps(r)
        shown = g if args.all_gaps else [x for x in g if x in FILL_GAPS]
        if not shown or (args.gap and args.gap not in g):
            continue
        recs.append((path, r, shown))
    names = {}   # county id -> county name
    for path in pl.iter_files(states=states):
        if os.path.basename(path).startswith("county-"):
            r = pl.load(path)
            if r:
                names[r["id"]] = r.get("name")
    if args.county:
        want = args.county.strip().lower()
        county_ids = {i for i, n in names.items() if (n or "").lower() == want}
        recs = [x for x in recs if x[1]["id"] in county_ids or x[1].get("county_id") in county_ids
                or set(x[1].get("counties") or []) & county_ids]
    recs.sort(key=lambda x: -((x[1].get("census") or {}).get("population") or 0))
    print("%d places with gaps%s" % (len(recs), " (showing the %d largest)" % args.limit if len(recs) > args.limit else ""))
    print("%11s  %-34s %-12s %-22s %s" % ("population", "government", "kind", "county", "missing"))
    for path, r, shown in recs[: args.limit]:
        pop = (r.get("census") or {}).get("population")
        print("%11s  %-34s %-12s %-22s %s" % ("{:,}".format(pop) if pop else "", r["name"][:34], r["kind"][:12],
                                             (names.get(r.get("county_id")) or "")[:22], ", ".join(shown)))
        print("%11s  %s" % ("", os.path.relpath(path, pl.PROJECT).replace(os.sep, "/")))
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["id", "name", "kind", "state", "county", "population", "missing", "file"])
            for path, r, shown in recs:
                w.writerow([r["id"], r["name"], r["kind"], r["state"], names.get(r.get("county_id")) or "",
                            (r.get("census") or {}).get("population") or "", "; ".join(shown),
                            os.path.relpath(path, pl.PROJECT).replace(os.sep, "/")])
        print("wrote", args.csv)


if __name__ == "__main__":
    main()
