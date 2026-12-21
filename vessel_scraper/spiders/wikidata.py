import json
import re
from urllib.parse import urlencode

import scrapy
from scrapy import Request

from vessel_scraper.items import VesselItem

WIKIDATA_API = "https://www.wikidata.org/w/api.php"
WDQS_ENDPOINT = "https://query.wikidata.org/sparql"

SPARQL_QUERY = """
SELECT ?ship ?shipLabel ?entity ?imo ?mmsi ?opStart ?opEnd WHERE {
  # Ships operated (P137) or owned (P127) by any of the given entities.
  VALUES ?entity { {entity_values} }
  VALUES (?stmtProp ?valueProp) { (p:P137 ps:P137) (p:P127 ps:P127) }
  ?ship ?stmtProp ?opStmt .
  ?opStmt ?valueProp ?entity .
  OPTIONAL { ?opStmt pq:P580 ?opStart. }
  OPTIONAL { ?opStmt pq:P582 ?opEnd. }
  # Exclude non-vessel items: ship classes (Q559026) and fleets (Q66049437).
  FILTER NOT EXISTS {
    VALUES ?excluded { wd:Q559026 wd:Q66049437 }
    ?ship wdt:P31 ?excluded.
  }
  OPTIONAL { ?ship wdt:P458 ?imo. }
  OPTIONAL { ?ship wdt:P587 ?mmsi. }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
""".strip()

# Wikidata property IDs -> item fields pulled during enrichment.
ENRICH_PROPS = {
    "P8047": "flag_qid",        # country of registry (wikibase-item -> stored as QID)
    "P2043": "length_overall",  # length (quantity)
    "P1093": "gross_tonnage",   # gross tonnage (quantity)
    "P571": "year_built",       # inception (time -> year)
    "P729": "year_service_entry",  # service entry (time -> year); fallback for year_built
    "P730": "year_out_of_service",  # service retirement (time -> year)
    "P576": "year_demolished",  # dissolved/abolished/demolished date (time -> year)
    "P31": "instance_of_qid",   # instance of (wikibase-item -> stored as QID)
}

BATCH_SIZE = 50
MAX_SPARQL_RETRIES = 3


class WikidataOperatorSpider(scrapy.Spider):
    """Look up an operator by name on Wikidata, then list its ships.

    Generic spider; operator-specific spiders subclass it and override the
    class attributes below (see ``wikidata_operators.py``).

    Run:
        uv run scrapy crawl wikidata -a operator="Maersk"
    """

    name = "wikidata"

    # Overridable defaults for subclasses; -a arguments still take precedence.
    output_subdir = "wikidata"  # CSVs are written to data/wikidata/
    default_operator = None   # name searched on Wikidata
    default_pattern = None    # optional regex filter on ship names
    # Operator/owner QIDs; if set, skip the name search. Ships are matched when
    # any of these is their operator (P137) or owner (P127).
    default_entity_qids = ()
    default_fleet_slug = None  # output CSV slug (defaults to the spider's operator)

    def __init__(self, operator=None, operators=None, pattern=None, qids=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        operator = operator or self.default_operator
        pattern = pattern or self.default_pattern
        if qids:
            self.entity_qids = [q.strip().upper() for q in qids.split(",") if q.strip()]
        else:
            self.entity_qids = list(self.default_entity_qids)
        if operators:
            self.operators = [o.strip() for o in operators.split(",") if o.strip()]
        elif operator:
            self.operators = [operator.strip()]
        else:
            self.operators = []
        if pattern:
            self.pattern = pattern.strip()
            self.pattern_re = re.compile(pattern.strip(), re.IGNORECASE)
        else:
            self.pattern = None
            self.pattern_re = None
        # Scrapy runs one operator per crawl; use the first given and warn on extras.
        if len(self.operators) > 1:
            self.logger.warning(
                "One operator per crawl; using %r (%d more given)",
                self.operators[0], len(self.operators) - 1,
            )
        if self.operators:
            self.fleet_slug = self._slug(self.operators[0])
        elif self.pattern:
            self.fleet_slug = self._slug(self.pattern)
        else:
            raise ValueError(
                "Provide -a operator=<name>, -a pattern=<substring>, or both"
            )
        if self.default_fleet_slug:
            self.fleet_slug = self.default_fleet_slug
        self.operator_name_lc = self.operators[0].lower() if self.operators else None

    @staticmethod
    def _slug(name):
        return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")

    async def start(self):
        """Yield the initial operator search request; the callback chain
        (parse_search -> parse_sparql -> parse_enrichment) does the rest.

        Wikidata requires an operator QID for the SPARQL query, so -a operator
        is mandatory. -a pattern is an optional additional filter on ship names.
        """
        if not self.operators:
            raise ValueError(
                "Wikidata spider requires -a operator=<name> (use -a pattern "
                "with the vesselfinder, imwo, or seafarerindex spiders instead)"
            )
        operator = self.operators[0]
        if self.entity_qids:
            # Known QIDs: skip the search round-trip.
            self.logger.info("Using configured QIDs %s for %r", self.entity_qids, operator)
            for request in self._begin(self.entity_qids, operator, operator):
                yield request
            return
        params = {
            "action": "wbsearchentities",
            "search": operator,
            "language": "en",
            "format": "json",
            "limit": "5",
            "type": "item",
        }
        url = f"{WIKIDATA_API}?{urlencode(params)}"
        self.logger.info("Looking up operator %r on Wikidata", operator)
        yield Request(
            url=url,
            callback=self.parse_search,
            cb_kwargs={"operator": operator},
        )

    def parse_search(self, response, operator):
        data = json.loads(response.text)
        results = data.get("search", [])
        if not results:
            self.logger.error("No Wikidata entity found for operator %r", operator)
            return

        chosen = results[0]
        qid = chosen["id"]
        label = (
            chosen.get("display", {}).get("label", {}).get("value")
            or chosen.get("label", operator)
        )
        self.logger.info(
            "Resolved operator %r -> %s (%s). %d additional candidates skipped.",
            operator, label, qid, len(results) - 1,
        )
        yield from self._begin([qid], label, operator)

    def _begin(self, qids, label, operator):
        self.entity_qids = list(qids)
        self.operator_qid = ",".join(qids)
        self.operator_label = label
        if not self.default_fleet_slug:
            self.fleet_slug = self._slug(operator)

        self._partial_items = {}
        self._op_periods = {}
        self._flag_labels = {}
        self._ship_order = []
        yield from self._sparql_requests()

    def _sparql_requests(self, retries=0):
        values = " ".join(f"wd:{q}" for q in self.entity_qids)
        query = SPARQL_QUERY.replace("{entity_values}", values)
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
            ship_name = b.get("shipLabel", {}).get("value")
            if ship_name == ship_qid:
                # Label service falls back to the QID when it has no label.
                ship_name = None
            # Name pattern filter (if pattern given).
            if self.pattern_re and not self.pattern_re.search(ship_name or ""):
                continue
            start = b.get("opStart", {}).get("value", "")[:4] or None
            end = b.get("opEnd", {}).get("value", "")[:4] or None
            if ship_qid not in self._partial_items:
                self._partial_items[ship_qid] = {
                    "ship_qid": ship_qid,
                    "ship_name": ship_name,
                    "imo": b.get("imo", {}).get("value"),
                    "mmsi": b.get("mmsi", {}).get("value"),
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
            if not merged.get("ship_name"):
                merged["ship_name"] = self._pick_label(entity)
            merged.update(self._extract_claims(entity))
            fleet_name = self.operators[0] if self.operators else self.pattern
            merged["fleet"] = self.operator_label or fleet_name
            merged["operator"] = self.operator_label or fleet_name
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
    def _extract_claims(entity):
        out = {}
        claims = entity.get("claims") or {}
        for prop, field in ENRICH_PROPS.items():
            vals = claims.get(prop)
            if not vals:
                continue
            datavalue = vals[0].get("mainsnak", {}).get("datavalue", {})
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
            elif prop in ("P8047", "P31"):
                # wikibase-item: keep the QID
                out[field] = value if isinstance(value, str) else value.get("id")
            else:
                out[field] = value
        # Fall back to service entry when there is no inception date.
        service_entry = out.pop("year_service_entry", None)
        if not out.get("year_built") and service_entry:
            out["year_built"] = service_entry
        return out
