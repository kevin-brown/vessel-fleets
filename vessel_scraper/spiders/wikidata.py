import json
import re
from datetime import datetime, timezone
from urllib.parse import urlencode

import scrapy
from scrapy import Request

from vessel_scraper.items import VesselItem

WIKIDATA_API = "https://www.wikidata.org/w/api.php"
WDQS_ENDPOINT = "https://query.wikidata.org/sparql"

SPARQL_QUERY = """
SELECT ?ship ?shipLabel ?entity ?imo ?opStart ?opEnd WHERE {
  # Ships operated (P137) by any of the given entities.
  VALUES ?entity { {entity_values} }
  ?ship p:P137 ?opStmt .
  ?opStmt ps:P137 ?entity .
  {instance_filter}
  {current_filter}
  {imo_filter}
  OPTIONAL { ?opStmt pq:P580 ?opStart. }
  OPTIONAL { ?opStmt pq:P582 ?opEnd. }
  # Exclude non-vessel items: ship classes (Q559026) and fleets (Q66049437),
  # ships never built (abandoned entity, Q30620203) and wrecks (Q852190).
  FILTER NOT EXISTS {
    VALUES ?excluded { wd:Q559026 wd:Q66049437 wd:Q30620203 wd:Q852190 }
    ?ship wdt:P31 ?excluded.
  }
  OPTIONAL { ?ship wdt:P458 ?imo. }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
# A ship with several IMO or operator values returns several rows. The
# first one is kept, so a fixed order makes each run pick the same one.
ORDER BY ?imo ?ship ?opStart ?opEnd
""".strip()

CURRENT_FILTER = """
  FILTER NOT EXISTS { ?opStmt wikibase:rank wikibase:DeprecatedRank. }
  FILTER NOT EXISTS {
    ?opStmt pq:P582 ?opEndAny.
    FILTER(!isLiteral(?opEndAny) || ?opEndAny <= NOW())
  }
  FILTER NOT EXISTS { ?ship wdt:P730 ?retired. }
  FILTER NOT EXISTS { ?ship wdt:P576 ?demolished. }
""".strip()

# Wikidata property IDs -> item fields pulled during enrichment.
ENRICH_PROPS = {
    "P587": "mmsi",             # MMSI (string)
    "P8047": "flag_qid",        # country of registry (wikibase-item -> stored as QID)
    "P2043": "length_overall",  # length (quantity)
    "P1093": "gross_tonnage",   # gross tonnage (quantity)
    "P4519": "deadweight",      # payload mass (quantity, tonnes)
    "P571": "year_built",       # inception (time -> year)
    "P729": "year_service_entry",  # service entry (time -> year); fallback for year_built
    "P730": "year_out_of_service",  # service retirement (time -> year)
    "P576": "year_demolished",  # dissolved/abolished/demolished date (time -> year)
    "P31": "instance_of_qid",   # instance of (wikibase-item -> stored as QID)
}

# Properties that change over a ship's life: a new flag brings a new MMSI, and a
# remeasurement a new tonnage. Use the current value, not the first one listed.
CURRENT_VALUE_PROPS = {"P587", "P8047", "P2043", "P1093", "P4519"}

# Mass units for deadweight, as a factor to tonnes. "1" is a bare number.
TONNE_FACTORS = {"Q191118": 1, "1": 1, "Q11570": 0.001}

# Significant events (P793) that take a ship out of service, or put it back.
DECOMMISSIONING = "Q7497952"
COMMISSIONING = "Q14475832"
RECOMMISSIONING = "Q52681713"
# The significant event that dates a ship's build.
SHIP_COMPLETED = "Q27581330"

# Values of "criterion used" (P1013) on a length (P2043).
LENGTH_OVERALL = "Q2358152"
LENGTH_BETWEEN_PERPENDICULARS = "Q2716072"

# Watercraft (and any subclass), for fleets whose vessels mostly lack an IMO
# number. It leaves out the aircraft, piers and routes those operators also run.
WATERCRAFT_CLASSES = ("Q1229765",)

BATCH_SIZE = 50
MAX_SPARQL_RETRIES = 3


class WikidataOperatorSpider(scrapy.Spider):
    """Base class: list the ships operated by a set of Wikidata entities.

    Ships are matched when any of the given QIDs is their operator (P137). Owner
    (P127) is ignored: an owner can charter a ship to someone else. It has no
    spider name of its own; the per-operator spiders in ``wikidata_operators.py``
    subclass it and set the class attributes below. Military, cruise and ferry
    operators are in ``wikidata_military.py``, ``wikidata_cruises.py`` and
    ``wikidata_ferries.py``.
    """

    # Set by subclasses.
    output_subdir = "wikidata"  # CSVs are written to data/wikidata/
    default_operator = None   # display name used for the fleet/operator columns
    default_entity_qids = ()  # operator QIDs to match
    default_fleet_slug = None  # output CSV slug (defaults to the display name)
    # If set, keep only ships whose instance of (P31) is one of these classes or
    # a subclass of one (P279*), e.g. ("Q39804",) for cruise ships.
    default_instance_of = ()
    # Keep only items with an IMO number (P458): ships have one, ports, routes
    # and companies do not. A class-agnostic alternative to default_instance_of.
    require_imo = False
    # Leave out another service's ships: those it currently operates, and those
    # whose name matches the regex (e.g. a hull prefix).
    exclude_operator_qids = ()
    exclude_name_pattern = None
    # Leave out ships that are an instance of (P31) any of these classes.
    exclude_instance_of = ()
    # With current_only, also leave out these ship items: for example ships in
    # long-term lay-up, which Wikidata has no settled way to mark.
    exclude_ship_qids = ()
    # With current_only, also drop ships whose last decommissioning (P793) has no
    # later commissioning. Many warships record no other end of service.
    exclude_decommissioned = False
    # Only return ships currently operated by the entities: drops ended
    # statements (P582 end time in the past or unknown), deprecated statements,
    # and ships with a service-retirement (P730) or demolition (P576) date.
    # Override per run with -a current_only=false.
    current_only = True

    def __init__(self, current_only=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if current_only is not None:
            self.current_only = str(current_only).strip().lower() not in ("0", "false", "no")
        self.instance_of = list(self.default_instance_of)
        self.entity_qids = list(self.default_entity_qids)
        self.operator_label = self.default_operator
        self.operator_qid = ",".join(self.entity_qids)
        self.fleet_slug = self.default_fleet_slug or self._slug(self.operator_label)

    @staticmethod
    def _slug(name):
        return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")

    async def start(self):
        """Kick off the SPARQL query; parse_sparql -> parse_enrichment do the rest."""
        self.logger.info("Querying ships for %s (%s)", self.operator_label, self.entity_qids)
        self._partial_items = {}
        self._op_periods = {}
        self._flag_labels = {}
        self._ship_order = []
        for request in self._sparql_requests():
            yield request

    def _sparql_requests(self, retries=0):
        values = " ".join(f"wd:{q}" for q in self.entity_qids)
        if self.instance_of:
            classes = " ".join(f"wd:{q}" for q in self.instance_of)
            instance_filter = (
                f"VALUES ?shipClass {{ {classes} }}\n"
                "  ?ship wdt:P31/wdt:P279* ?shipClass .\n"
                # Walk up from each ship's class. Starting from a broad class
                # such as watercraft times out.
                '  hint:Prior hint:gearing "forward".'
            )
        else:
            instance_filter = ""
        current_filter = CURRENT_FILTER if self.current_only else ""
        imo_filter = "?ship wdt:P458 ?requiredImo ." if self.require_imo else ""
        query = (
            SPARQL_QUERY.replace("{entity_values}", values)
            .replace("{instance_filter}", instance_filter)
            .replace("{current_filter}", current_filter)
            .replace("{imo_filter}", imo_filter)
        )
        params = {"format": "json", "query": query}
        yield Request(
            url=f"{WDQS_ENDPOINT}?{urlencode(params)}",
            callback=self.parse_sparql,
            cb_kwargs={"sparql_retries": retries},
            dont_filter=retries > 0,
            headers={
                "Accept": "application/sparql-results+json",
                "User-Agent": self.settings.get("USER_AGENT"),
            },
        )

    def parse_sparql(self, response, sparql_retries=0):
        data = json.loads(response.text)
        bindings = data.get("results", {}).get("bindings", [])
        if not bindings and sparql_retries < MAX_SPARQL_RETRIES:
            # WDQS is rate-limit-prone and can return an empty result set on a
            # transient overload; retry the same query a few times.
            self.logger.warning(
                "SPARQL returned 0 ships for operator %s, retrying (%d/%d)",
                self.operator_qid, sparql_retries + 1, MAX_SPARQL_RETRIES,
            )
            yield from self._sparql_requests(sparql_retries + 1)
            return
        self.logger.info(
            "SPARQL returned %d ships for operator %s", len(bindings), self.operator_qid
        )

        for b in bindings:
            ship_qid = b["ship"]["value"].rsplit("/", 1)[-1]
            if self.current_only and ship_qid in self.exclude_ship_qids:
                continue
            ship_name = b.get("shipLabel", {}).get("value")
            if ship_name == ship_qid:
                # Label service falls back to the QID when it has no label.
                ship_name = None
            start = b.get("opStart", {}).get("value", "")[:4] or None
            end = b.get("opEnd", {}).get("value", "")[:4] or None
            if ship_qid not in self._partial_items:
                self._partial_items[ship_qid] = {
                    "ship_qid": ship_qid,
                    "ship_name": ship_name,
                    "imo": b.get("imo", {}).get("value"),
                }
                self._ship_order.append(ship_qid)
            # A ship can have several operator statements for the same operator
            # (separate periods); collect them and merge below.
            self._op_periods.setdefault(ship_qid, []).append((start, end))

        for ship_qid, periods in self._op_periods.items():
            starts = [s for s, _ in periods if s]
            ends = [e for _, e in periods]
            self._partial_items[ship_qid]["operator_start"] = min(starts) if starts else None
            # An open-ended period means the operator is still (or unknown) current.
            self._partial_items[ship_qid]["operator_end"] = (
                max(ends) if all(ends) else None
            )

        # Enrich in batches via wbgetentities (fewer requests, better rate-limit
        # behavior than one request per ship).
        for i in range(0, len(self._ship_order), BATCH_SIZE):
            chunk = self._ship_order[i : i + BATCH_SIZE]
            partials = [self._partial_items[q] for q in chunk]
            params = {
                "action": "wbgetentities",
                "ids": "|".join(chunk),
                "format": "json",
                "props": "claims|labels",
            }
            yield Request(
                url=f"{WIKIDATA_API}?{urlencode(params)}",
                callback=self.parse_enrichment,
                cb_kwargs={"partials": partials},
            )

    def parse_enrichment(self, response, partials):
        data = json.loads(response.text)
        entities = data.get("entities", {}) or {}
        items = []

        for qid, entity in entities.items():
            partial = self._partial_items.get(qid)
            if partial is None:
                continue

            merged = dict(partial)
            merged["ship_name"] = (
                self._official_name(entity)
                or merged.get("ship_name")
                or self._pick_label(entity)
            )
            # Leave out another service's ships by name.
            if self.exclude_name_pattern and any(
                re.match(self.exclude_name_pattern, name or "")
                for name in (merged["ship_name"], self._pick_label(entity))
            ):
                continue
            # Checked here because a SPARQL filter can time out a large query.
            if self._current_operators(entity) & set(self.exclude_operator_qids):
                continue
            if any(
                s.get("rank") != "deprecated"
                and s.get("mainsnak", {}).get("datavalue", {}).get("value", {}).get("id")
                in self.exclude_instance_of
                for s in (entity.get("claims") or {}).get("P31", [])
            ):
                continue
            if (self.current_only and self.exclude_decommissioned
                    and self._is_decommissioned(entity)):
                continue
            merged.update(self._extract_claims(entity))
            merged["fleet"] = self.operator_label
            merged["operator"] = self.operator_label
            merged["operator_qid"] = self.operator_qid
            merged["source_url"] = f"https://www.wikidata.org/wiki/{qid}"

            item = VesselItem(**merged)
            if item.get("ship_name") or item.get("imo"):
                items.append(item)

        # Resolve flag QIDs to English names before emitting the items.
        flag_qids = sorted(
            {i["flag_qid"] for i in items if i.get("flag_qid")} - self._flag_labels.keys()
        )
        if flag_qids:
            params = {
                "action": "wbgetentities",
                "ids": "|".join(flag_qids),
                "format": "json",
                "props": "labels",
            }
            yield Request(
                url=f"{WIKIDATA_API}?{urlencode(params)}",
                callback=self.parse_flag_labels,
                cb_kwargs={"items": items},
                dont_filter=True,
            )
        else:
            yield from self._emit(items)

    def parse_flag_labels(self, response, items):
        entities = json.loads(response.text).get("entities", {}) or {}
        for qid, entity in entities.items():
            self._flag_labels[qid] = self._pick_label(entity)
        yield from self._emit(items)

    def _emit(self, items):
        for item in items:
            item["flag"] = self._flag_labels.get(item.get("flag_qid"))
            yield item

    @classmethod
    def _official_name(cls, entity):
        """The official name (P1448) that applies today, or None.

        An English or multilingual name wins over one in another language.
        """
        statements = (entity.get("claims") or {}).get("P1448", [])

        def language(statement):
            value = statement.get("mainsnak", {}).get("datavalue", {}).get("value", {})
            return value.get("language")

        chosen = cls._current_statement(
            [s for s in statements if language(s) in ("en", "mul")]
        ) or cls._current_statement(statements)
        return chosen["mainsnak"]["datavalue"]["value"]["text"] if chosen else None

    @staticmethod
    def _pick_label(entity):
        labels = entity.get("labels") or {}
        for lang in ("en", "mul"):
            if lang in labels:
                return labels[lang]["value"]
        for label in labels.values():
            return label["value"]
        return None

    @staticmethod
    def _current_operators(entity):
        """QIDs of the operators (P137) whose statements apply today."""
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        operators = set()
        for statement in (entity.get("claims") or {}).get("P137", []):
            ended = any(
                snak.get("snaktype") == "somevalue"
                or snak.get("snaktype") == "value"
                and snak["datavalue"]["value"]["time"].lstrip("+")[:10] <= today
                for snak in (statement.get("qualifiers") or {}).get("P582", [])
            )
            value = statement.get("mainsnak", {}).get("datavalue", {}).get("value", {})
            if statement.get("rank") != "deprecated" and not ended and "id" in value:
                operators.add(value["id"])
        return operators

    @staticmethod
    def _is_decommissioned(entity):
        """Whether the ship was decommissioned and not commissioned again."""
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        events = {}
        for statement in (entity.get("claims") or {}).get("P793", []):
            if statement.get("rank") == "deprecated":
                continue
            event = statement.get("mainsnak", {}).get("datavalue", {}).get("value", {}).get("id")
            date = ""
            for snak in (statement.get("qualifiers") or {}).get("P585", []):
                if snak.get("snaktype") == "value":
                    date = snak["datavalue"]["value"]["time"].lstrip("+")[:10]
            if date <= today:  # a planned event has not happened yet
                events.setdefault(event, []).append(date)

        if DECOMMISSIONING not in events:
            return False
        ended = max(events[DECOMMISSIONING])
        if not ended:  # undated: trust any recommissioning
            return RECOMMISSIONING not in events
        return not (
            any(date >= ended for date in events.get(RECOMMISSIONING, []))
            or any(date > ended for date in events.get(COMMISSIONING, []))
        )

    @staticmethod
    def _completion_year(entity):
        """The year of the ship completed event (P793), or None.

        With several completion events, the most precise date wins.
        """
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        dates = []
        for statement in (entity.get("claims") or {}).get("P793", []):
            if statement.get("rank") == "deprecated":
                continue
            event = statement.get("mainsnak", {}).get("datavalue", {}).get("value", {}).get("id")
            if event != SHIP_COMPLETED:
                continue
            for snak in (statement.get("qualifiers") or {}).get("P585", []):
                if snak.get("snaktype") == "value":
                    value = snak["datavalue"]["value"]
                    date = value["time"].lstrip("+")[:10]
                    if date <= today:
                        dates.append((value.get("precision", 0), date))
        if not dates:
            return None
        # max() keeps the first listed date on ties.
        return max(dates, key=lambda d: d[0])[1][:4]

    @classmethod
    def _length_statement(cls, statements):
        """The current length overall, else a current length of no stated kind.

        Any other criterion, such as between perpendiculars, is never used.
        """
        def criteria(statement):
            return [
                snak.get("datavalue", {}).get("value", {}).get("id")
                for snak in (statement.get("qualifiers") or {}).get("P1013", [])
            ]

        overall = [
            s for s in statements
            if LENGTH_OVERALL in criteria(s)
            and LENGTH_BETWEEN_PERPENDICULARS not in criteria(s)
        ]
        unstated = [s for s in statements if not criteria(s)]
        return cls._current_statement(overall) or cls._current_statement(unstated)

    @staticmethod
    def _current_statement(statements):
        """Pick the statement that applies today, or None if they have all ended.

        Skips deprecated statements and those with an end time (P582) that is in
        the past or unknown. Prefers the preferred rank, then the latest start
        time (P580), then the newest reference date (P813 retrieved or P577
        published); undated statements sort before dated ones.
        """
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

        def times(statement, prop):
            for snak in (statement.get("qualifiers") or {}).get(prop, []):
                if snak.get("snaktype") == "value":
                    yield snak["datavalue"]["value"]["time"].lstrip("+")[:10]
                elif snak.get("snaktype") == "somevalue":
                    yield ""  # known to exist, date unknown

        def reference_dates(statement):
            for reference in statement.get("references") or []:
                for prop in ("P813", "P577"):
                    for snak in (reference.get("snaks") or {}).get(prop, []):
                        if snak.get("snaktype") == "value":
                            yield snak["datavalue"]["value"]["time"].lstrip("+")[:10]

        current = [
            s for s in statements
            if s.get("rank") != "deprecated"
            and "datavalue" in s.get("mainsnak", {})
            and not any(end <= today for end in times(s, "P582"))
        ]
        # max() keeps the first statement on ties.
        return max(
            current,
            key=lambda s: (
                s.get("rank") == "preferred",
                max(times(s, "P580"), default=""),
                max(reference_dates(s), default=""),
            ),
            default=None,
        )

    @classmethod
    def _extract_claims(cls, entity):
        out = {}
        claims = entity.get("claims") or {}
        for prop, field in ENRICH_PROPS.items():
            vals = claims.get(prop)
            if not vals:
                continue
            if prop == "P2043":
                statement = cls._length_statement(vals)
            elif prop in CURRENT_VALUE_PROPS:
                statement = cls._current_statement(vals)
            else:
                statement = vals[0]
            if statement is None:
                continue
            datavalue = statement.get("mainsnak", {}).get("datavalue", {})
            value = datavalue.get("value")
            if value is None:
                continue

            if prop in ("P571", "P576", "P729", "P730"):
                # time value like "+2005-03-15T00:00:00Z" -> keep the year
                raw = value.get("time", "") if isinstance(value, dict) else str(value)
                raw = raw.lstrip("+")
                out[field] = raw[:4] if raw else None
            elif prop in ("P2043", "P1093"):
                # quantity: {"amount": "...", "unit": "..."}
                amount = value.get("amount") if isinstance(value, dict) else value
                out[field] = str(amount).lstrip("+") if amount is not None else None
            elif prop == "P4519":
                unit = value.get("unit", "1").rsplit("/", 1)[-1]
                if unit in TONNE_FACTORS:
                    tonnes = float(value["amount"]) * TONNE_FACTORS[unit]
                    out[field] = f"{tonnes:.3f}".rstrip("0").rstrip(".")
            elif prop in ("P8047", "P31"):
                # wikibase-item: keep the QID
                out[field] = value if isinstance(value, str) else value.get("id")
            else:
                out[field] = value
        # Build year: the completion event, then inception, then service entry.
        service_entry = out.pop("year_service_entry", None)
        year_built = cls._completion_year(entity) or out.get("year_built") or service_entry
        if year_built:
            out["year_built"] = year_built
        return out
