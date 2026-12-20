import csv
import io
import re

import scrapy
from scrapy import Request

IMWO_CSV_URL = "https://imwo.org/vessels/vessels.csv"

# imwo.org CSV column -> item field
IMWO_COLUMNS = {
    "name": "ship_name",
    "imo": "imo",
    "mmsi": "mmsi",
    "owner or operator": "operator",
    "vessel type": "vessel_type",
    "year built": "year_built",
    "flag country or area": "flag",
    "gross tonnage": "gross_tonnage",
    "length overall": "length_overall",
    "deadweight": "deadweight",
}


class ImwoSpider(scrapy.Spider):
    """Download the imwo.org open vessel snapshot CSV and filter by operator
    and/or name.

    imwo.org publishes a machine-readable vessel registry (CSV) covering
    workboats, port/service vessels, dredgers and similar — complemented by
    owner/operator, flag, type, year built, tonnage and dimensions. Unlike the
    Wikidata and VesselFinder spiders this is a one-shot snapshot download
    rather than a live crawl, so it is well suited to bulk fleet lookups.

    You can filter by operator name, by ship name pattern, or both:
        uv run scrapy crawl imwo -a operator="NMDC"
        uv run scrapy crawl imwo -a pattern="TUG"
        uv run scrapy crawl imwo -a operator="NMDC" -a pattern="AL"

    Caveat: the snapshot covers mostly commercial/service/work vessels; cruise
    fleets such as Royal Caribbean are not represented.

    Run:
        uv run scrapy crawl imwo -a operator="NMDC"
    """

    name = "imwo"

    custom_settings = {  # noqa: RUF012  # Scrapy reads this dict; never mutates it
        # Single polite request to a static file.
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
        self.operator_lc = self.operators[0].lower() if self.operators else None

    @staticmethod
    def _slug(name):
        return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")

    def _name_matches(self, name):
        if not self.pattern_re:
            return True
        return bool(self.pattern_re.search(name or ""))

    async def start(self):
        self.logger.info("Downloading imwo.org vessel snapshot CSV")
        yield Request(
            url=IMWO_CSV_URL,
            callback=self.parse_csv,
        )

    def parse_csv(self, response):
        text = response.text
        reader = csv.DictReader(io.StringIO(text))

        total = 0
        matched = 0
        for row in reader:
            total += 1
            operator = (row.get("Owner or operator") or "").strip()

            # Operator filter (if operators given).
            if self.operators and self.operator_lc not in operator.lower():
                continue

            # Name pattern filter (if pattern given).
            if self.pattern_re and not self._name_matches(row.get("Name")):
                continue

            matched += 1
            yield self._row_to_item(row, operator)

        self.logger.info(
            "imwo snapshot: %d rows scanned, %d matched", total, matched,
        )

    def _row_to_item(self, row, operator):
        def col(name):
            return (row.get(name) or "").strip() or None

        fleet_name = self.operators[0] if self.operators else self.pattern

        item = {
            "fleet": fleet_name,
            "operator": operator,
            "operator_qid": None,
            "ship_name": col("Name"),
            "ship_qid": None,
            "imo": col("IMO"),
            "mmsi": col("MMSI"),
            "flag_qid": None,
            "flag": col("Flag country or area"),
            "year_built": col("Year built"),
            "length_overall": col("Length overall"),
            "gross_tonnage": col("Gross tonnage"),
            "deadweight": col("Deadweight"),
            "vessel_type": col("Vessel type"),
            "instance_of_qid": None,
            "source_url": IMWO_CSV_URL,
        }
        # Normalise year built to 4 digits if a full date was given.
        yb = item.get("year_built")
        if yb and len(yb) >= 4:
            item["year_built"] = yb[:4]
        return item
