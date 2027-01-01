"""Pull fleets from Wikidata into data/wikidata/<slug>.csv."""

import argparse
import csv
import os
import sys
from collections import Counter
from pathlib import Path

from vessel_fleets import rules
from vessel_fleets.config import load_fleets
from vessel_fleets.wikidata import Wikidata, WikidataError

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "wikidata"
CACHE = ROOT / ".cache" / "wikidata.sqlite"

FIELDS = (
    "fleet",
    "operator",
    "ship_name",
    "imo",
    "mmsi",
    "flag",
    "operator_start",
    "operator_end",
    "year_built",
    "year_demolished",
    "year_out_of_service",
    "length_overall",
    "gross_tonnage",
    "deadweight",
    "vessel_type",
    "source_url",
)


def read_csv(path):
    """Rows by QID."""
    if not path.exists():
        return {}
    with open(path, newline="", encoding="utf-8") as handle:
        return {r["source_url"].rsplit("/", 1)[-1]: r for r in csv.DictReader(handle)}


def write_csv(path, rows):
    """Replace the file in one step, so a failure leaves the old one whole."""
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(".csv.partial")
    try:
        with open(partial, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(partial, path)
    finally:
        partial.unlink(missing_ok=True)


def collect(wikidata, fleet, listed=(), former=False):
    """The fleet's rows by QID, and why each other candidate was left out.

    ``listed`` ships are checked even if the query service does not name them.
    """
    candidates = wikidata.operated_by(fleet.operators, former)
    if listed and not candidates:
        raise WikidataError("the query service returned no ships")
    members = wikidata.with_subclasses(fleet.classes)
    items = wikidata.items({**dict.fromkeys(listed), **candidates})
    skipped = {q: rules.reasons_to_skip(i, fleet, members, former) for q, i in items.items()}
    kept = [items[q] for q, reasons in skipped.items() if not reasons]

    # Two items can share an IMO number; the first by link address is kept.
    rows, by_imo = {}, {}
    for entity in sorted(kept, key=lambda e: e["id"]):
        found = rules.row(entity, fleet, former)
        if found["imo"] in by_imo:
            skipped[entity["id"]] = [f"has the same IMO number as {by_imo[found['imo']]}"]
            continue
        if found["imo"]:
            by_imo[found["imo"]] = entity["id"]
        rows[entity["id"]] = found

    names = wikidata.labels({
        r[field] for r in rows.values() for field in ("operator", "flag") if r[field]
    })
    for found in rows.values():
        for field in ("operator", "flag"):
            found[field] = names.get(found[field])
    # By IMO number, then the ships without one by link address.
    order = sorted(rows, key=lambda q: (not rows[q]["imo"], rows[q]["imo"] or "", q))
    return {q: rows[q] for q in order}, skipped


def report(wikidata, old, new, skipped):
    """Print what changed against the previous file."""
    removed = [q for q in old if q not in new]
    reasons = wikidata.with_names(["; ".join(skipped[q]) for q in removed])
    for qid, why in zip(removed, reasons):
        print(f"  - {old[qid]['ship_name']} ({qid}): {why}")
    for qid in new:
        if qid not in old:
            print(f"  + {new[qid]['ship_name']} ({qid})")
    changed = Counter()
    for qid in old.keys() & new.keys():
        was, now = old[qid], new[qid]
        fields = [f for f in FIELDS if (was.get(f) or "") != (now[f] or "")]
        changed.update(fields)
        if "ship_name" in fields:
            print(f"  ~ {was['ship_name']} -> {now['ship_name']} ({qid})")
    if changed:
        print("  changed: " + ", ".join(f"{f} {n}" for f, n in changed.most_common()))
    if not (removed or changed or new.keys() - old.keys()):
        print("  no changes")


def pull(args, fleets):
    wanted = list(fleets) if args.all else list(dict.fromkeys(args.slugs))
    if unknown := [s for s in wanted if s not in fleets]:
        sys.exit(f"no such fleet: {', '.join(unknown)} (see: fleets list)")
    if not wanted:
        sys.exit("name a fleet, or use --all")
    wikidata = Wikidata(args.cache)
    try:
        if (behind := wikidata.minutes_behind()) >= 5:
            print(f"! The query service is {behind} minutes behind, so newer edits are missing")
    except WikidataError as error:
        sys.exit(f"nothing pulled: {error}")
    failed = []
    for slug in wanted:
        path = args.output / f"{slug}.csv"
        old = read_csv(path)
        before = wikidata.downloaded
        try:
            new, skipped = collect(wikidata, fleets[slug], old, args.include_former)
            print(f"{slug}: {len(new)} ships (was {len(old)}), "
                  f"{len(skipped)} checked, {wikidata.downloaded - before} downloaded")
            report(wikidata, old, new, skipped)
        except WikidataError as error:
            print(f"{slug}: failed, file left as it was: {error}", file=sys.stderr)
            failed.append(slug)
            continue
        if not args.dry_run:
            write_csv(path, new.values())
    if failed:
        print(f"failed: {' '.join(failed)}", file=sys.stderr)
    return 1 if failed else 0


def show_list(args, fleets):
    for slug, fleet in fleets.items():
        print(f"{slug:28}{fleet.name:34}{' '.join(fleet.operators)}")
    return 0


def main():
    parser = argparse.ArgumentParser(prog="fleets", description=__doc__)
    commands = parser.add_subparsers(required=True)
    pulling = commands.add_parser("pull", help="update the CSV of one or more fleets")
    pulling.add_argument("slugs", nargs="*", metavar="fleet")
    pulling.add_argument("--all", action="store_true", help="every fleet")
    pulling.add_argument("--dry-run", action="store_true", help="show the changes only")
    pulling.add_argument("--include-former", action="store_true",
                         help="also list ships the operator no longer runs")
    pulling.add_argument("--output", type=Path, default=DATA, help="folder for the CSVs")
    pulling.add_argument("--cache", type=Path, default=CACHE, help="cache file")
    pulling.set_defaults(run=pull)
    commands.add_parser("list", help="list the fleets").set_defaults(run=show_list)
    args = parser.parse_args()
    return args.run(args, load_fleets())


if __name__ == "__main__":
    sys.exit(main())
