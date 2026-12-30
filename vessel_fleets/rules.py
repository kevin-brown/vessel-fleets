"""What counts as a ship of a fleet, and what is written about it.

Everything here works on an item as the Wikidata API returns it, without going
online.
"""

import re
from datetime import UTC, datetime

# Never ships: ship classes, fleets, ships never built (abandoned entity) and wrecks.
NOT_SHIPS = {"Q559026", "Q66049437", "Q30620203", "Q852190"}

# Planned ships: watercraft project and proposed entity. Items often keep the class
# after the ship enters service.
PLANNED = {"Q16214696", "Q64728694"}

# Significant events (P793).
DECOMMISSIONING = "Q7497952"
COMMISSIONING = "Q14475832"
RECOMMISSIONING = "Q52681713"
SHIP_COMPLETED = "Q27581330"
SHIP_BREAKING = "Q336332"

# Values of "criterion used" (P1013) on a length (P2043).
LENGTH_OVERALL = "Q2358152"
LENGTH_BETWEEN_PERPENDICULARS = "Q2716072"

# Mass units for deadweight, as a factor to tonnes. "1" is a bare number.
TONNE_FACTORS = {"Q191118": 1, "1": 1, "Q11570": 0.001}

# The properties the rules read. The cache keeps only these.
PROPERTIES = (
    "P31",  # instance of
    "P137",  # operator
    "P458",  # IMO number
    "P571",  # inception
    "P576",  # demolished
    "P587",  # MMSI
    "P729",  # service entry
    "P730",  # service retirement
    "P793",  # significant event
    "P1093",  # gross tonnage
    "P1448",  # official name
    "P2043",  # length
    "P4519",  # payload mass
    "P8047",  # country of registry
)


# ---------------------------------------------------------------- statements


def today():
    return datetime.now(UTC).strftime("%Y-%m-%d")


def claims(entity, prop):
    return (entity.get("claims") or {}).get(prop, [])


def value(statement):
    """The statement's value, or None when it is unknown or there is none."""
    return statement.get("mainsnak", {}).get("datavalue", {}).get("value")


def item_id(statement):
    found = value(statement)
    return found.get("id") if isinstance(found, dict) else None


def best(entity, prop):
    """The preferred statements, else the normal ones, as in a simple query."""
    found = claims(entity, prop)
    return [s for s in found if s.get("rank") == "preferred"] or [
        s for s in found if s.get("rank") == "normal"
    ]


def has_value(entity, prop):
    return any(s["mainsnak"]["snaktype"] != "novalue" for s in best(entity, prop))


def times(statement, prop):
    """Dates of a qualifier, as YYYY-MM-DD. A date that is only known to exist is ''."""
    for snak in (statement.get("qualifiers") or {}).get(prop, []):
        if snak.get("snaktype") == "value":
            yield snak["datavalue"]["value"]["time"].lstrip("+")[:10]
        elif snak.get("snaktype") == "somevalue":
            yield ""


def applies(statement):
    """Not deprecated, and with no end time (P582) that is past or unknown."""
    return statement.get("rank") != "deprecated" and not any(
        end <= today() for end in times(statement, "P582")
    )


def current(statements):
    """The one statement that applies today, or None.

    Prefers the preferred rank, then the latest start time (P580), then the newest
    reference date (P813 retrieved or P577 published). Undated statements sort
    before dated ones, and the first statement wins a tie.
    """
    def reference_dates(statement):
        for reference in statement.get("references") or []:
            for prop in ("P813", "P577"):
                yield from times({"qualifiers": reference.get("snaks")}, prop)

    return max(
        (s for s in statements if applies(s) and value(s) is not None),
        key=lambda s: (
            s.get("rank") == "preferred",
            max(times(s, "P580"), default=""),
            max(reference_dates(s), default=""),
        ),
        default=None,
    )


# ---------------------------------------------------------------- facts


def label(entity):
    labels = entity.get("labels") or {}
    found = labels.get("en") or labels.get("mul") or next(iter(labels.values()), None)
    return found["value"] if found else None


def ship_name(entity):
    """The official name (P1448) that applies today, else the label.

    An English or multilingual official name wins over one in another language.
    """
    names = claims(entity, "P1448")
    chosen = current(
        [s for s in names if (value(s) or {}).get("language") in ("en", "mul")]
    ) or current(names)
    return value(chosen)["text"] if chosen else label(entity)


def imo(entity):
    return min((value(s) for s in best(entity, "P458") if value(s)), default=None)


def flag(entity):
    """QID of the current country of registry, or None."""
    chosen = current(claims(entity, "P8047"))
    return item_id(chosen) if chosen else None


def current_operators(entity):
    return {item_id(s) for s in claims(entity, "P137") if applies(s)} - {None}


def is_decommissioned(entity):
    """Whether the ship was decommissioned and not commissioned again."""
    events = {}
    for statement in claims(entity, "P793"):
        if statement.get("rank") == "deprecated":
            continue
        date = next(reversed([d for d in times(statement, "P585") if d]), "")
        if date <= today():  # a planned event has not happened yet
            events.setdefault(item_id(statement), []).append(date)
    if DECOMMISSIONING not in events:
        return False
    ended = max(events[DECOMMISSIONING])
    if not ended:  # undated: trust any recommissioning
        return RECOMMISSIONING not in events
    return not (
        any(date >= ended for date in events.get(RECOMMISSIONING, []))
        or any(date > ended for date in events.get(COMMISSIONING, []))
    )


def is_broken_up(entity):
    """Whether the ship was broken up, with no other event after that.

    Dates are compared as far as both are known, so an event in 1954 does not
    follow a breaking dated only 1954.
    """
    broken, others = [], []
    for statement in claims(entity, "P793"):
        if statement.get("rank") == "deprecated":
            continue
        date = max(times(statement, "P585"), default="").replace("-00", "")
        if date <= today():  # a planned event has not happened yet
            (broken if item_id(statement) == SHIP_BREAKING else others).append(date)
    if not broken:
        return False
    last = max(broken)
    return not last or not any(
        date[: len(last)] > last[: len(date)] for date in others
    )


def is_future(entity):
    """Whether the ship is only planned, or still being built."""
    def past(dates):
        return any("" < date <= today() for date in dates)

    def day(prop):
        found = claims(entity, prop)
        date = value(found[0]) if found else None
        return date["time"].lstrip("+")[:10] if date else ""

    if max(day("P571"), day("P729")) > today():
        return True
    if not {item_id(s) for s in best(entity, "P31")} & PLANNED:
        return False
    in_service = past([day("P729")]) or any(
        past(times(s, "P585"))
        for s in claims(entity, "P793")
        if s.get("rank") != "deprecated" and item_id(s) in (SHIP_COMPLETED, COMMISSIONING)
    )
    return not in_service


def year(entity, prop):
    found = claims(entity, prop)
    date = value(found[0]) if found else None
    return date["time"].lstrip("+")[:4] if date else None


def year_built(entity):
    """Year of the ship completed event, else inception, else service entry.

    With several completion events, the most precise date wins.
    """
    dates = [
        (snak["datavalue"]["value"].get("precision", 0), date)
        for s in claims(entity, "P793")
        if s.get("rank") != "deprecated" and item_id(s) == SHIP_COMPLETED
        for snak in (s.get("qualifiers") or {}).get("P585", [])
        if snak.get("snaktype") == "value"
        and (date := snak["datavalue"]["value"]["time"].lstrip("+")[:10]) <= today()
    ]
    completed = max(dates, key=lambda d: d[0])[1][:4] if dates else None
    return completed or year(entity, "P571") or year(entity, "P729")


def amount(statement):
    return str(value(statement)["amount"]).lstrip("+") if statement else None


def length_overall(entity):
    """The current length overall, else a current length of no stated kind.

    Any other criterion, such as between perpendiculars, is never used.
    """
    def criteria(statement):
        return [
            snak.get("datavalue", {}).get("value", {}).get("id")
            for snak in (statement.get("qualifiers") or {}).get("P1013", [])
        ]

    lengths = claims(entity, "P2043")
    return amount(
        current([
            s for s in lengths
            if LENGTH_OVERALL in criteria(s)
            and LENGTH_BETWEEN_PERPENDICULARS not in criteria(s)
        ])
        or current([s for s in lengths if not criteria(s)])
    )


def deadweight(entity):
    chosen = current(claims(entity, "P4519"))
    if not chosen:
        return None
    factor = TONNE_FACTORS.get(value(chosen).get("unit", "1").rsplit("/", 1)[-1])
    if factor is None:
        return None
    return f"{float(value(chosen)['amount']) * factor:.3f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- fleets


def fleet_statements(entity, fleet, former=False):
    """The operator statements that put the ship in this fleet."""
    return [
        s for s in claims(entity, "P137")
        if item_id(s) in fleet.operators and (former or applies(s))
    ]


def reasons_to_skip(entity, fleet, class_members, former=False):
    """Why the item is not listed in the fleet. Empty if it is.

    ``class_members`` holds the fleet's classes and all their subclasses. With
    ``former``, ships the fleet no longer operates count too.
    """
    if "redirect" in entity:
        return [f"merged into {entity['redirect']}"]
    if "missing" in entity:
        return ["deleted from Wikidata"]
    reasons = []
    if not fleet_statements(entity, fleet, former):
        if fleet_statements(entity, fleet, former=True):
            reasons.append("its operator statement has ended or is deprecated")
        else:
            others = ", ".join(sorted(current_operators(entity))) or "none"
            reasons.append(f"no operator statement for this fleet (current: {others})")
    elif all(
        any(start > today() for start in times(s, "P580"))
        for s in fleet_statements(entity, fleet, former)
    ):
        reasons.append("its operator statement starts in the future")
    if is_future(entity):
        reasons.append("is not in service yet")
    kinds = {item_id(s) for s in best(entity, "P31")} - {None}
    if found := kinds & NOT_SHIPS:
        reasons.append(f"is a {', '.join(sorted(found))}")
    if fleet.classes and not kinds & class_members:
        reasons.append(f"class is not one of: {', '.join(fleet.classes)}")
    if fleet.require_imo and not has_value(entity, "P458"):
        reasons.append("has no IMO number")
    if found := current_operators(entity) & set(fleet.exclude_operators):
        reasons.append(f"is operated by {', '.join(sorted(found))}")
    excluded = {
        item_id(s) for s in claims(entity, "P31") if s.get("rank") != "deprecated"
    } & set(fleet.exclude_classes)
    if excluded:
        reasons.append(f"is a {', '.join(sorted(excluded))}")
    if fleet.exclude_name and any(
        re.match(fleet.exclude_name, name or "") for name in (ship_name(entity), label(entity))
    ):
        reasons.append("its name belongs to another service")
    if not (ship_name(entity) or imo(entity)):
        reasons.append("has neither a name nor an IMO number")
    if not former:
        if has_value(entity, "P730"):
            reasons.append("has a retirement date")
        if has_value(entity, "P576"):
            reasons.append("has a demolition date")
        if is_broken_up(entity):
            reasons.append("was broken up")
        if entity.get("id") in fleet.exclude_ships:
            reasons.append("is left out by name in fleets.toml")
        if fleet.exclude_decommissioned and is_decommissioned(entity):
            reasons.append("was decommissioned")
    return reasons


def fleet_operator(statements):
    """QID of the operator that applies today, else of the last one to end."""
    return item_id(
        current(statements)
        or max(statements, key=lambda s: max(times(s, "P582"), default=""))
    )


def row(entity, fleet, former=False):
    """The ship's CSV row. The operator and flag are still QIDs."""
    periods = fleet_statements(entity, fleet, former)
    starts = [d[:4] for s in periods for d in times(s, "P580") if d]
    ends = [d[:4] for s in periods for d in (list(times(s, "P582")) or [""])]
    mmsi = current(claims(entity, "P587"))
    return {
        "fleet": fleet.name,
        "operator": fleet_operator(periods),
        "ship_name": ship_name(entity),
        "imo": imo(entity),
        "mmsi": value(mmsi) if mmsi else None,
        "flag": flag(entity),
        "operator_start": min(starts, default=None),
        # An open-ended period means the operator is still current.
        "operator_end": max(ends) if ends and all(ends) else None,
        "year_built": year_built(entity),
        "year_demolished": year(entity, "P576"),
        "year_out_of_service": year(entity, "P730"),
        "length_overall": length_overall(entity),
        "gross_tonnage": amount(current(claims(entity, "P1093"))),
        "deadweight": deadweight(entity),
        "vessel_type": None,
        "source_url": f"https://www.wikidata.org/wiki/{entity['id']}",
    }
