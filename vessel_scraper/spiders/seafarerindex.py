import json
import re

import scrapy
from scrapy import Request

SEAFARER_SHIPS_URL = "https://seafarerindex.com/api/data/ships"
SEAFARER_COMPANIES_URL = "https://seafarerindex.com/api/data/companies"


class SeafarerIndexSpider(scrapy.Spider):
    """Filter the Seafarer Index open vessel snapshot by operator and/or name.

    Seafarer Index publishes open JSON dumps (CC BY 4.0) of ships and
    companies/operators. Each ship carries ``owner_slug`` and
    ``manager_slug`` that reference a company slug.

    You can filter by operator name, by ship name pattern, or both:
        uv run scrapy crawl seafarerindex -a operator="Royal Caribbean"
        uv run scrapy crawl seafarerindex -a pattern="SEAS"
        uv run scrapy crawl seafarerindex -a operator="Maersk" -a pattern="MAERSK"

    Ships covered include container, cruise, tanker, bulk, ferry, offshore
    and more. Royal Caribbean, Maersk, MSC, CMA CGM, COSCO, Carnival, etc.
    are all present.

    Caveat: this is a static snapshot (regenerated daily), so it reflects the
    index at dump time, not live AIS. The ships dataset is capped at 1,000
    rows, so large fleets (e.g. Maersk's 900+) will be incomplete.

    Run:
        uv run scrapy crawl seafarerindex -a operator="Royal Caribbean"
    """

    name = "seafarerindex"

    custom_settings = {  # noqa: RUF012  # Scrapy reads this dict; never mutates it
        # Two polite requests to static JSON files.
        "DOWNLOAD_DELAY": 0.0,
        "CONCURRENT_REQUESTS_PER_DOMAIN": 1,
        "AUTOTHROTTLE_ENABLED": False,
    }

    def __init__(self, operator=None, operators=None, pattern=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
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
        self.operator_name_lc = self.operators[0].lower() if self.operators else None

    @staticmethod
    def _slug(name):
        return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")

    def _name_matches(self, name):
        if not self.pattern_re:
            return True
        return bool(self.pattern_re.search(name or ""))

    async def start(self):
        if self.operators:
            # Step 1: resolve operator name -> company slug(s).
            self.logger.info(
                "Resolving operator %r via Seafarer Index companies", self.operators[0]
            )
            yield Request(
                url=SEAFARER_COMPANIES_URL,
                callback=self.parse_companies,
            )
        else:
            # No operator filter; go straight to ships and filter by name pattern.
            self.logger.info(
                "Downloading ships and filtering by name pattern %r", self.pattern
            )
            yield Request(
                url=SEAFARER_SHIPS_URL,
                callback=self.parse_ships,
            )

    def parse_companies(self, response):
        try:
            companies = json.loads(response.text)
        except json.JSONDecodeError as exc:
            self.logger.error("Failed to parse companies JSON: %s", exc)
            return

        slugs = set()
        for c in companies:
            name = (c.get("name") or "").lower()
            slug = c.get("slug")
            aliases = c.get("aliases") or []
            if (
                self.operator_name_lc in name
                or self.operator_name_lc in (slug or "").lower()
                or any(self.operator_name_lc in str(a).lower() for a in aliases)
            ):
                slugs.add(slug)

        if not slugs:
            self.logger.error(
                "No Seafarer Index company matched operator %r. Known examples: "
                "royal-caribbean, maersk, msc, cma-cgm, hapag-lloyd, evergreen, cosco.",
                self.operators[0],
            )
            return

        self.company_slugs = slugs
        self.logger.info(
            "Resolved operator %r -> company slug(s) %r",
            self.operators[0], sorted(slugs),
        )

        # Step 2: download ships and filter by owner/manager slug (and name pattern).
        yield Request(
            url=SEAFARER_SHIPS_URL,
            callback=self.parse_ships,
        )

    def parse_ships(self, response):
        try:
            ships = json.loads(response.text)
        except json.JSONDecodeError as exc:
            self.logger.error("Failed to parse ships JSON: %s", exc)
            return

        total = 0
        matched = 0
        for s in ships:
            total += 1

            # Operator filter (if operators given).
            if self.operators:
                owner_slug = s.get("owner_slug")
                manager_slug = s.get("manager_slug")
                if owner_slug not in self.company_slugs and manager_slug not in self.company_slugs:
                    continue

            # Name pattern filter (if pattern given).
            if self.pattern_re and not self._name_matches(s.get("name")):
                continue

            matched += 1
            yield self._ship_to_item(s)

        self.logger.info(
            "Seafarer Index: %d ships scanned, %d matched",
            total, matched,
        )

    def _ship_to_item(self, s):
        dims = s.get("dimensions") or {}
        loa = dims.get("loa_m") if isinstance(dims, dict) else None

        fleet_name = self.operators[0] if self.operators else self.pattern

        return {
            "fleet": fleet_name,
            "operator": fleet_name,
            "operator_qid": None,
            "ship_name": s.get("name"),
            "ship_qid": s.get("wikidata_qid"),
            "imo": str(s.get("imo")) if s.get("imo") else None,
            "mmsi": str(s.get("mmsi")) if s.get("mmsi") else None,
            "flag_qid": None,
            "flag": s.get("flag_iso3"),
            "year_built": s.get("year_built"),
            "length_overall": loa,
            "gross_tonnage": s.get("gross_tonnage"),
            "deadweight": s.get("dwt"),
            "vessel_type": s.get("type"),
            "instance_of_qid": None,
            "source_url": SEAFARER_SHIPS_URL,
        }
