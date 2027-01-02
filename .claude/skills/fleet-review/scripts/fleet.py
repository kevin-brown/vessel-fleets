#!/usr/bin/env python3
"""Wikidata side of a fleet review: look up, check and verify ship statements.

Run from the repository root:

    uv run python .claude/skills/fleet-review/scripts/fleet.py <command> ...

    roster SLUG FILE   compare the IMO numbers in FILE with data/wikidata/SLUG.csv
    show ID...         names, flags, operators, owners (ID: QID or IMO number;
                       --ids adds statement ids, for -STATEMENT lines)
    lint FILE          check a QuickStatements file for syntax and references
    preview FILE       apply FILE to the live items in memory and show what changes
    verify FILE        report which lines of FILE are on Wikidata
    batch NUMBER       status and errors of a QuickStatements 3 batch

Nothing here edits Wikidata.
"""

import argparse
import copy
import csv
import datetime
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from vessel_fleets import rules
from vessel_fleets.cli import CACHE
from vessel_fleets.config import load_fleets
from vessel_fleets.wikidata import USER_AGENT, Wikidata, WikidataError

API = "https://www.wikidata.org/w/api.php"
TODAY = "+" + datetime.date.today().isoformat()
PROPS = {"P8047": "flag", "P137": "operator", "P127": "owner", "P1448": "name"}
RANKS = {"R-": "deprecated", "R0": "normal", "R+": "preferred", "Rdeprecated": "deprecated",
         "Rnormal": "normal", "Rpreferred": "preferred"}


# ---------------------------------------------------------------- web


class Unavailable(Exception):
    """A site could not be read, so the command cannot give a full answer."""


def fetch(url, params=None, accept="application/json", tries=5, limit_tries=15):
    """The page. Waits as long as a rate limit (429) asks, up to limit_tries times."""
    if params:
        url += "?" + urllib.parse.urlencode(params)
    failed = limited = 0
    while True:
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
            with urllib.request.urlopen(request, timeout=90) as response:
                return response.read().decode(errors="replace")
        except OSError as error:
            if getattr(error, "code", 0) == 429:
                limited += 1
                asked = error.headers.get("Retry-After") or ""
                wait = int(asked) + 1 if asked.isdigit() else 65
            else:
                failed += 1
                wait = 5 * failed
            if failed == tries or limited == limit_tries:
                raise Unavailable(f"{urllib.parse.urlsplit(url).netloc}: {error}") from error
            print(f"  {error}; trying again in {wait} s", file=sys.stderr)
            time.sleep(wait)


def api(**params):
    return json.loads(fetch(API, {**params, "format": "json"}))


def search_imo(imo):
    """QIDs of the items carrying this IMO number. More than one means duplicates."""
    for attempt in range(5):
        reply = api(action="query", list="search", srsearch=f"haswbstatement:P458={imo}")
        time.sleep(1)
        if "query" in reply:
            return [hit["title"] for hit in reply["query"]["search"]]
        time.sleep(15 * (attempt + 1))
    raise Unavailable("Wikidata search is busy")


def entities(qids):
    """Items by QID, in the small model used here. A redirect is reported."""
    out, qids = {}, sorted(set(qids))
    for i in range(0, len(qids), 50):
        reply = api(action="wbgetentities", ids="|".join(qids[i:i + 50]),
                    props="claims|labels|aliases|descriptions")
        for key, entity in reply["entities"].items():
            if "missing" in entity:
                sys.exit(f"{key} does not exist")
            if "redirects" in entity:
                key = entity["redirects"]["from"]
                print(f"! {key} now redirects to {entity['redirects']['to']}: use the new QID")
            out[key] = load(entity)
        time.sleep(1)
    return out


_names = {}


def names(qids):
    wanted = sorted({q for q in qids if q not in _names})
    for i in range(0, len(wanted), 50):
        reply = api(action="wbgetentities", ids="|".join(wanted[i:i + 50]), props="labels")
        for qid, entity in reply["entities"].items():
            labels = entity.get("labels", {})
            label = labels.get("en") or labels.get("mul") or next(iter(labels.values()), None)
            _names[qid] = label["value"] if label else qid
        time.sleep(1)
    return _names


# ---------------------------------------------------------------- values and items


def from_snak(snak):
    if snak["snaktype"] != "value":
        return (snak["snaktype"],)
    value, kind = snak["datavalue"]["value"], snak["datavalue"]["type"]
    if kind == "wikibase-entityid":
        return ("item", value["id"])
    if kind == "string":
        return ("string", value)
    if kind == "monolingualtext":
        return ("mono", value["language"], value["text"])
    if kind == "time":
        return ("time", value["time"][:11], value["precision"])
    if kind == "quantity":
        return ("quantity", float(value["amount"]), value["unit"].rsplit("/", 1)[-1])
    return (kind, json.dumps(value, sort_keys=True))


def from_token(token):
    if re.fullmatch(r"Q\d+", token):
        return ("item", token)
    if token in ("somevalue", "novalue"):
        return (token,)
    if m := re.fullmatch(r'"(.*)"', token):
        return ("string", m[1])
    if m := re.fullmatch(r'([a-z-]+):"(.*)"', token):
        return ("mono", m[1], m[2])
    if m := re.fullmatch(r"(\+\d{4}-\d\d-\d\d)T00:00:00Z/(9|10|11)", token):
        return ("time", m[1], int(m[2]))
    if m := re.fullmatch(r"([+-]?\d+(?:\.\d+)?)(?:U(\d+))?", token):
        return ("quantity", float(m[1]), f"Q{m[2]}" if m[2] else "1")
    raise ValueError(f"unsupported value {token!r}")


def loose(value):
    """Drop the day or month that a coarse date does not assert."""
    if value[0] == "time":
        return ("time", value[1][:{9: 5, 10: 8}.get(value[2], 11)], value[2])
    return value


def load(entity):
    return {
        "labels": {k: v["value"] for k, v in entity.get("labels", {}).items()},
        "descriptions": {k: v["value"] for k, v in entity.get("descriptions", {}).items()},
        "aliases": {k: [a["value"] for a in v] for k, v in entity.get("aliases", {}).items()},
        "claims": {
            prop: [{
                "id": s["id"],
                "value": from_snak(s["mainsnak"]),
                "rank": s["rank"],
                "quals": [(p, from_snak(x)) for p, snaks in s.get("qualifiers", {}).items()
                          for x in snaks],
                "refs": [frozenset((p, from_snak(x)) for p, snaks in r["snaks"].items()
                                   for x in snaks) for r in s.get("references", [])],
            } for s in statements]
            for prop, statements in entity.get("claims", {}).items()
        },
    }


def empty_item():
    return {"labels": {}, "descriptions": {}, "aliases": {}, "claims": {}}


def dates(statement, prop):
    """(date, precision) pairs of a time qualifier; an unknown date is ('', 0)."""
    return [(v[1], v[2]) if v[0] == "time" else ("", 0)
            for p, v in statement["quals"] if p == prop]


def ended(statement):
    return any(day <= TODAY for day, _ in dates(statement, "P582"))


def title_of(item, qid):
    labels = item["labels"]
    return labels.get("en") or labels.get("mul") or next(iter(labels.values()), qid)


def current(item, prop):
    return [s for s in item["claims"].get(prop, [])
            if s["rank"] != "deprecated" and not ended(s)]


def csv_flag(item):
    """The flag the CSV would show, using the fleet tool's own rule."""
    def raw(s):
        quals = {}
        for p, v in s["quals"]:
            snak = {"snaktype": "somevalue"} if v[0] == "somevalue" else {
                "snaktype": "value",
                "datavalue": {"value": {"time": v[1] + "T00:00:00Z"}}} if v[0] == "time" else None
            if snak:
                quals.setdefault(p, []).append(snak)
        return {"rank": s["rank"], "qualifiers": quals,
                "mainsnak": {"datavalue": {"value": s["value"]}}}

    chosen = rules.current(
        [raw(s) for s in item["claims"].get("P8047", []) if s["value"][0] == "item"])
    return chosen["mainsnak"]["datavalue"]["value"][1] if chosen else None


def value_text(value):
    if value[0] == "item":
        return names([value[1]])[value[1]]
    if value[0] == "mono":
        return value[2]
    return str(value[1]) if len(value) > 1 else value[0]


def date_text(found):
    if not found:
        return ""
    day, precision = found[0]
    if not day:
        return "?"
    return day[1:{9: 5, 10: 8}.get(precision, 11)]


def plain_name(name):
    """A name without case, punctuation or the spellings registries lose (æ, ø, å)."""
    name = name.casefold().translate(str.maketrans({"æ": "ae", "ø": "o", "å": "a"}))
    return "".join(c for c in name.replace("oe", "o") if c.isalnum())


def problems(item):
    """Things that are wrong or ambiguous on an item, as sentences."""
    found = []
    for prop, label in PROPS.items():
        for s in item["claims"].get(prop, []):
            def what(label=label, s=s):
                return f"{label} {value_text(s['value'])}"

            for qualifier, word in (("P580", "start"), ("P582", "end")):
                if len(dates(s, qualifier)) > 1:
                    found.append(f"{what()}: two {word} dates (two periods on one statement, or lines run twice)")
            start, end = dates(s, "P580"), dates(s, "P582")
            if start and end and start[0][0] and end[0][0]:
                size = {9: 5, 10: 8}.get(min(start[0][1], end[0][1]), 11)
                if end[0][0][:size] < start[0][0][:size]:
                    found.append(f"{what()}: ends before it starts")
            if s["rank"] == "preferred" and ended(s):
                found.append(f"{what()}: ended but still preferred, so plain queries return it")
    flags = [s for s in current(item, "P8047") if not dates(s, "P582")]
    if len(flags) > 1 and not any(s["rank"] == "preferred" for s in flags):
        found.append(f"{len(flags)} flags have no end date")
    official = {s["value"][2] for s in current(item, "P1448") if s["value"][0] == "mono"}
    label = item["labels"].get("en") or item["labels"].get("mul")
    if official and label and not any(plain_name(n) in plain_name(label) for n in official):
        found.append(f"label {label!r} does not match official name {sorted(official)}")
    return found


def describe(qid, item, ids=False):
    imo = [s["value"][1] for s in item["claims"].get("P458", []) if len(s["value"]) > 1]
    print(f"{qid} {title_of(item, qid)}  IMO {', '.join(imo) or 'none'}")
    for prop, label in {**PROPS, "P31": "class", "P730": "retired", "P576": "scrapped"}.items():
        ordered = sorted(item["claims"].get(prop, []),
                         key=lambda s: dates(s, "P580") or dates(s, "P582") or [("", 0)])
        for s in ordered:
            span = f"{date_text(dates(s, 'P580'))} – {date_text(dates(s, 'P582'))}"
            rank = "" if s["rank"] == "normal" else f" [{s['rank']}]"
            text = date_text([(s["value"][1], s["value"][2])]) if s["value"][0] == "time" \
                else value_text(s["value"])
            extra = f"  {span}" if prop in PROPS else ""
            refs = f"  ({len(s['refs'])} ref{'s' * (len(s['refs']) != 1)})" if prop in PROPS else ""
            guid = f"  {s['id']}" if ids and s["id"] else ""
            print(f"    {label:9}{text}{extra}{rank}{refs}{guid}")
    flag = csv_flag(item)
    print(f"    flag in the CSV: {names([flag])[flag] if flag else 'none'}")
    for problem in problems(item):
        print(f"    ! {problem}")


# ---------------------------------------------------------------- QuickStatements


def split(line):
    return [t.strip() for t in re.findall(r'(?:"[^"]*"|[^|\t"])+', line)]


def parse_line(tokens):
    head = tokens[0]
    if head == "CREATE" and len(tokens) == 1:
        return {"op": "create"}
    if head == "-STATEMENT" and len(tokens) == 2 and re.fullmatch(r"Q\d+\$[0-9A-Fa-f-]{36}", tokens[1]):
        return {"op": "delete", "item": tokens[1].split("$")[0], "sid": tokens[1]}
    if head == "REMOVE_QUAL" and len(tokens) == 6:
        return {"op": "unqualify", "item": tokens[1], "prop": tokens[2],
                "value": from_token(tokens[3]), "qual": (tokens[4], from_token(tokens[5]))}
    if re.fullmatch(r"-Q\d+", head) and re.fullmatch(r"A[a-z-]+", tokens[1]):
        texts = [re.fullmatch(r'"(.*)"', t) for t in tokens[2:]]
        if not texts or not all(texts):
            raise ValueError("labels, aliases and descriptions need quoted text")
        return {"op": "unalias", "item": head[1:], "lang": tokens[1][1:],
                "texts": [m[1] for m in texts]}
    plus = head.startswith("+")
    subject = head.lstrip("+")
    if not re.fullmatch(r"Q\d+|LAST", subject):
        raise ValueError("unsupported command")
    if re.fullmatch(r"[LAD][a-z-]+", tokens[1]):
        texts = [re.fullmatch(r'"(.*)"', t) for t in tokens[2:]]
        if not texts or not all(texts):
            raise ValueError("labels, aliases and descriptions need quoted text")
        kind = {"L": "label", "A": "alias", "D": "description"}[tokens[1][0]]
        return {"op": kind, "item": subject, "lang": tokens[1][1:], "texts": [m[1] for m in texts]}
    if not re.fullmatch(r"P\d+", tokens[1]):
        raise ValueError("expected a property")
    command = {"op": "set", "item": subject, "plus": plus, "prop": tokens[1],
               "value": from_token(tokens[2]), "rank": None, "quals": [], "refs": []}
    rest = tokens[3:]
    if rest and rest[0] in RANKS:
        command["rank"] = RANKS[rest.pop(0)]
    if len(rest) % 2:
        raise ValueError("a property or value is missing")
    group = []
    for key, token in zip(rest[::2], rest[1::2]):
        if m := re.fullmatch(r"(!?)S(\d+)", key):
            if m[1] and group:
                command["refs"].append(frozenset(group))
                group = []
            group.append((f"P{m[2]}", from_token(token)))
        elif re.fullmatch(r"P\d+", key):
            command["quals"].append((key, from_token(token)))
        else:
            raise ValueError(f"unexpected {key!r}")
    if group:
        command["refs"].append(frozenset(group))
    return command


def parse(path):
    commands, created, errors = [], 0, []
    for number, line in enumerate(Path(path).read_text().splitlines(), 1):
        if not line.strip():
            continue
        try:
            command = parse_line(split(line))
        except (ValueError, IndexError) as error:
            errors.append(f"line {number}: {error}: {line[:120]}")
            continue
        if command["op"] == "create":
            created += 1
            command["item"] = f"NEW{created}"
        elif command["item"] == "LAST":
            if not created:
                errors.append(f"line {number}: LAST without CREATE")
                continue
            command["item"] = f"NEW{created}"
        commands.append({**command, "line": number, "raw": line})
    return commands, errors


def apply(items, command):
    """Do in memory what QuickStatements 3 does. Returns an error or None."""
    op, qid = command["op"], command["item"]
    if op == "create":
        items[qid] = empty_item()
        return None
    item = items[qid]
    if op == "label":
        item["labels"][command["lang"]] = command["texts"][0]
    elif op == "description":
        item["descriptions"][command["lang"]] = command["texts"][0]
    elif op == "alias":
        have = item["aliases"].setdefault(command["lang"], [])
        have += [t for t in command["texts"] if t not in have]
    elif op == "unalias":
        have = item["aliases"].get(command["lang"], [])
        if not set(command["texts"]) <= set(have):
            return "no such alias"
        item["aliases"][command["lang"]] = [t for t in have if t not in command["texts"]]
    elif op == "delete":
        for statements in item["claims"].values():
            for s in statements:
                if s["id"] == command["sid"]:
                    statements.remove(s)
                    return None
        return "no statement with that id"
    elif op == "unqualify":
        for s in item["claims"].get(command["prop"], []):
            if s["value"] == command["value"] and command["qual"] in s["quals"]:
                s["quals"].remove(command["qual"])
                return None
        return "no statement with that value has exactly that qualifier"
    else:
        statements = item["claims"].setdefault(command["prop"], [])
        target = None if command["plus"] else next(
            (s for s in statements if s["value"] == command["value"]), None)
        if target is None:
            target = {"id": None, "value": command["value"], "rank": "normal",
                      "quals": [], "refs": []}
            statements.append(target)
        target["quals"] += command["quals"]
        target["refs"] += [r for r in command["refs"] if r not in target["refs"]]
        target["rank"] = command["rank"] or target["rank"]
    return None


def relabelled(commands):
    """The (item, language) pairs whose label the batch changes."""
    return {(c["item"], c["lang"]) for c in commands if c["op"] == "label"}


def is_live(command, item, later, renamed=frozenset()):
    """Is this command's effect present on the item?"""
    op = command["op"]
    same_lang = [c for c in later if c["item"] == command["item"] and c["op"] == op
                 and c.get("lang") == command.get("lang")]
    if op == "label":
        return bool(same_lang) or item["labels"].get(command["lang"]) == command["texts"][0]
    if op == "description":
        return bool(same_lang) or item["descriptions"].get(command["lang"]) == command["texts"][0]
    def changed_later(by):
        return {t for c in later if c["op"] == by and c["item"] == command["item"]
                and c["lang"] == command["lang"] for t in c["texts"]}

    if op == "unalias":
        have = set(item["aliases"].get(command["lang"], []))
        return not (set(command["texts"]) - changed_later("alias")) & have
    if op == "alias":
        have = list(item["aliases"].get(command["lang"], []))
        # The label stands in for an alias only if the batch leaves it alone.
        if (command["item"], command["lang"]) not in renamed:
            have.append(item["labels"].get(command["lang"]))
        return set(command["texts"]) - changed_later("unalias") <= set(have)
    if op == "delete":
        return not any(s["id"] == command["sid"] for v in item["claims"].values() for s in v)

    def pairs(found):
        return {(p, loose(v)) for p, v in found if p != "P813"}

    statements = [s for s in item["claims"].get(command["prop"], [])
                  if s["value"] == command["value"]]
    if op == "unqualify":
        qual = command["qual"]
        if any(c["op"] == "set" and c["item"] == command["item"] and c["prop"] == command["prop"]
               and c["value"] == command["value"] and qual in c["quals"] for c in later):
            return True
        return not any(pairs([qual]) <= pairs(s["quals"]) for s in statements)
    return any(
        pairs(command["quals"]) <= pairs(s["quals"])
        and all(any(pairs(group) <= pairs(ref) for ref in s["refs"]) for group in command["refs"])
        and command["rank"] in (None, s["rank"])
        for s in statements)


def load_batch(path):
    commands, errors = parse(path)
    if errors:
        sys.exit("\n".join(errors))
    items = entities(c["item"] for c in commands if c["item"].startswith("Q"))
    return commands, items


def valid_imo(imo):
    return (bool(re.fullmatch(r"\d{7}", imo))
            and sum(int(d) * w for d, w in zip(imo, range(7, 1, -1))) % 10 == int(imo[6]))


# ---------------------------------------------------------------- commands


def cmd_show(args):
    qids = []
    for ident in args.ids:
        if ident.upper().startswith("Q"):
            qids.append(ident.upper())
            continue
        if not valid_imo(ident):
            print(f"! {ident} is not a valid IMO number (check digit)")
        found = search_imo(ident)
        print(f"IMO {ident}: {', '.join(found) or 'no item'}"
              f"{'  ! duplicates: ask the user to merge' if len(found) > 1 else ''}")
        qids += found
    items = entities(qids)
    for qid in dict.fromkeys(qids):
        describe(qid, items[qid], args.ids_)


def cmd_roster(args):
    fleet = load_fleets().get(args.slug)
    if not fleet:
        sys.exit(f"no fleet {args.slug!r}; see vessel_fleets/fleets.toml")
    found = re.findall(r"(?<!\d)\d{7}(?!\d)", Path(args.file).read_text())
    for bad in sorted({n for n in found if not valid_imo(n)}):
        print(f"! {bad} fails the IMO check digit; ignored")
    roster = list(dict.fromkeys(n for n in found if valid_imo(n)))
    path = ROOT / "data" / "wikidata" / f"{args.slug}.csv"
    rows = []
    if path.exists():
        with open(path, newline="") as handle:
            rows = list(csv.DictReader(handle))
    else:
        print(f"! {path.name} has not been generated yet, so every ship shows as missing")
    listed = {row["imo"] for row in rows}
    missing = [n for n in roster if n not in listed]
    print(f"{len(roster)} on your list, {len(rows)} in the CSV, {len(missing)} missing\n")
    print("MISSING FROM THE CSV")
    hits = {imo: search_imo(imo) for imo in missing}
    wikidata = Wikidata(CACHE)
    members = wikidata.with_subclasses(fleet.classes)
    items = wikidata.items(dict.fromkeys(q for qids in hits.values() for q in qids))
    for imo, qids in hits.items():
        if not qids:
            print(f"  {imo}: no Wikidata item (search the name too before creating one)")
        if len(qids) > 1:
            print(f"  {imo}: duplicates {', '.join(qids)}; ask the user to merge")
        for qid in qids:
            why = "; ".join(rules.reasons_to_skip(items[qid], fleet, members)
                            or ["matches the fleet now, so the CSV is out of date"])
            print(f"  {imo} {qid} {rules.label(items[qid]) or qid}: "
                  f"{wikidata.with_names([why])[0]}")
    print("\nIN THE CSV BUT NOT ON YOUR LIST (sold, chartered out, scrapped, or your list is short)")
    for row in rows:
        if row["imo"] not in roster:
            print(f"  {row['imo'] or 'no IMO'} {row['ship_name']}  {row['source_url']}")


def cmd_lint(args):
    commands, errors = parse(args.file)
    warnings = []
    for c in commands:
        where = f"line {c['line']}"
        if c["op"] == "set":
            rank_only = c["rank"] and not c["quals"] and not c["refs"]
            sourced = [g for g in c["refs"] if {p for p, _ in g} & {"P248", "P854", "P143"}]
            if not rank_only and not sourced:
                errors.append(f"{where}: no reference: {c['raw'][:120]}")
            for group in sourced:
                properties = {p for p, _ in group}
                if "P854" in properties and "P813" not in properties:
                    warnings.append(f"{where}: URL without a retrieved date (S813)")
        if c["op"] == "set" and c["prop"] == "P1083" and c["value"][-1] == "Q488021":
            errors.append(f"{where}: TEU goes on P3437 Q187956 with P2234, not P1083: {c['raw'][:120]}")
        if c["op"] == "set" and c["prop"] == "P617":
            errors.append(f"{where}: yard number goes on the builder (P176) as a P617 qualifier: "
                          f"{c['raw'][:120]}")
        for number in re.findall(r'(?:P458\|"|IMO )(\d+)', c["raw"]):
            if not valid_imo(number):
                errors.append(f"{where}: {number} fails the IMO check digit")
    print("\n".join(errors + warnings))
    print(f"{len(commands)} commands, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def unit_text(unit):
    return "unitless" if unit == "1" else unit


def unit_clashes(wanted, found):
    """Quantities with the same amount as a wanted one, but another unit."""
    clashes = []
    for prop, want in wanted:
        if want[0] != "quantity":
            continue
        for p, have in found:
            if p == prop and have[0] == "quantity" and have[1] == want[1] and have[2] != want[2]:
                clashes.append(f"{prop} {want[1]:g} is {unit_text(want[2])} in the batch, "
                               f"{unit_text(have[2])} on Wikidata")
    return clashes


def clashes_for(command, item):
    """Unit clashes between a set line and the statements its item has now."""
    if item is None or command["op"] != "set" or command["plus"]:
        return []
    statements = item["claims"].get(command["prop"], [])
    clashes = unit_clashes([(command["prop"], command["value"])],
                           [(command["prop"], s["value"]) for s in statements])
    for s in statements:
        if s["value"] == command["value"]:
            clashes += unit_clashes(command["quals"], s["quals"])
    return clashes


def cmd_preview(args):
    commands, items = load_batch(args.file)
    done = [c["line"] for i, c in enumerate(commands)
            if c["item"] in items and c["op"] != "create"
            and is_live(c, items[c["item"]], [] if c["op"] == "unqualify" else commands[i + 1:],
                        relabelled(commands))]
    if done:
        print(f"! {len(done)} lines already hold on Wikidata (first: {done[:8]}). "
              "Running a line twice can double its dates.\n")
    before = copy.deepcopy(items)
    errors = 0
    for command in commands:
        for clash in clashes_for(command, items.get(command["item"])):
            errors += 1
            print(f"! line {command['line']}: unit clash, {clash}: {command['raw'][:120]}")
        if error := apply(items, command):
            errors += 1
            print(f"! line {command['line']}: {error}: {command['raw'][:120]}")
    names(s["value"][1] for item in items.values() for p in PROPS
          for s in item["claims"].get(p, []) if s["value"][0] == "item")
    for qid, item in items.items():
        old = before.get(qid, empty_item())
        if args.full or qid.startswith("NEW"):
            describe(qid, item)
            continue
        changes = []
        for what, get in (("flag", lambda i: {csv_flag(i)} - {None}),
                          ("operator", lambda i: {s["value"][1] for s in current(i, "P137")
                                                  if s["value"][0] == "item"})):
            was, now = get(old), get(item)
            if was != now:
                show = lambda qs: ", ".join(sorted(names(qs)[q] for q in qs)) or "none"
                changes.append(f"current {what}: {show(was)} -> {show(now)}")
        was, now = ({s["value"][2] for s in current(i, "P1448") if s["value"][0] == "mono"
                     and not dates(s, "P582")} for i in (old, item))
        if was != now:
            changes.append(f"official name: {', '.join(sorted(was)) or 'none'} -> "
                           f"{', '.join(sorted(now)) or 'none'}")
        if old["labels"].get("en") != item["labels"].get("en"):
            changes.append(f"label: {old['labels'].get('en')} -> {item['labels'].get('en')}")
        fresh = [p for p in problems(item) if p not in problems(old)]
        if changes or fresh:
            print(f"{qid} {title_of(item, qid)}")
            for change in changes:
                print(f"    {change}")
            for problem in fresh:
                print(f"    ! new problem: {problem}")
    print(f"\n{len(commands)} commands on {len(items)} items, {errors} that would fail")
    return 1 if errors else 0


def cmd_verify(args):
    commands, items = load_batch(args.file)
    # A created item has no QID in the file, so find it again by its IMO number.
    for c in commands:
        if c["op"] == "set" and c["item"].startswith("NEW") and c["prop"] == "P458":
            found = search_imo(c["value"][1])
            if len(found) == 1:
                items.update({c["item"]: entities(found)[found[0]]})
    missing = []
    for i, c in enumerate(commands):
        if c["op"] == "create":
            ok = c["item"] in items
        else:
            ok = c["item"] in items and is_live(c, items[c["item"]], commands[i + 1:],
                                                relabelled(commands))
        if not ok:
            missing.append(c)
    print(f"{len(commands)} commands: {len(commands) - len(missing)} on Wikidata, "
          f"{len(missing)} not")
    for c in missing[:60]:
        print(f"  line {c['line']}: {c['raw'][:140]}")
        for clash in clashes_for(c, items.get(c["item"])):
            print(f"      unit clash, {clash}")
    for qid, item in items.items():
        for problem in problems(item):
            print(f"! {qid} {title_of(item, qid)}: {problem}")
    return 1 if missing else 0


def cmd_batch(args):
    for path in ("summary/", "commands/?page=1&page_size=100&show_errors=1"):
        page = fetch(f"https://qs-dev.toolforge.org/batch/{args.number}/{path}", accept="text/html")
        page = re.sub(r"(?is)<(script|style).*?</\1>", " ", page)
        print(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page))).strip()[:4000])


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    roster = sub.add_parser("roster")
    roster.add_argument("slug")
    roster.add_argument("file")
    show = sub.add_parser("show")
    show.add_argument("ids", nargs="+")
    show.add_argument("--ids", dest="ids_", action="store_true", help="print statement ids")
    sub.add_parser("lint").add_argument("file")
    preview = sub.add_parser("preview")
    preview.add_argument("file")
    preview.add_argument("--full", action="store_true", help="print every item's timeline")
    sub.add_parser("verify").add_argument("file")
    sub.add_parser("batch").add_argument("number", type=int)
    args = parser.parse_args()
    return globals()[f"cmd_{args.command}"](args) or 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (Unavailable, WikidataError) as problem:
        # On both streams, so it is seen when only one is kept.
        message = f"INCOMPLETE: stopped early, do not use this result. {problem}"
        print(message, flush=True)
        sys.exit(message)
