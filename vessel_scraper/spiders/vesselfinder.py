import re
from urllib.parse import urlencode

import scrapy
from scrapy import Request

BASE_URL = "https://www.vesselfinder.com"
SEARCH_URL = f"{BASE_URL}/vessels"

# Labels in the Vessel Particulars table -> item fields
PARTICULARS_LABELS = {
    "imo number": "imo",
    "vessel name": "ship_name",
    "ship type": "vessel_type",
    "flag": "flag",
    "year of build": "year_built",
    "length overall": "length_overall",
    "gross tonnage": "gross_tonnage",
    "deadweight": "deadweight",
}

# Maximum pages to crawl per operator search (keeps runs bounded).
MAX_PAGES = 50


class VesselFinderSpider(scrapy.Spider):
    """Search VesselFinder's vessel database by name and scrape details.

    VesselFinder's public search is by ship name / MMSI / IMO only — there is
    no operator filter. Pass a name or operator name as ``-a operator`` or
    ``-a pattern`` and the spider will match it against ship names; results are
    a best-effort subset, not a complete enumeration.

    You can filter by operator/name search term, by ship name pattern, or both:
        uv run scrapy crawl vesselfinder -a operator="Royal Caribbean"
        uv run scrapy crawl vesselfinder -a pattern="SEAS"
        uv run scrapy crawl vesselfinder -a operator="SEAS" -a pattern="SEAS"

    VesselFinder is a commercial site, so the spider crawls politely
    (5s delay, low concurrency). To keep runs bounded, it stops after 50
    search result pages.

    Run:
        uv run scrapy crawl vesselfinder -a operator="Royal Caribbean"
    """

    name = "vesselfinder"

    custom_settings = {  # noqa: RUF012  # Scrapy reads this dict; never mutates it
        # VesselFinder is a commercial site; crawl politely.
        "DOWNLOAD_DELAY": 5.0,
        "CONCURRENT_REQUESTS_PER_DOMAIN": 1,
        "AUTOTHROTTLE_TARGET_CONCURRENCY": 0.3,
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
        self.search_term = self.operators[0] if self.operators else self.pattern

    @staticmethod
    def _slug(name):
        return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")

    def _name_matches(self, name):
        if not self.pattern_re:
            return True
        return bool(self.pattern_re.search(name or ""))

    async def start(self):
        """Yield the initial VesselFinder search request; the callback chain
        (parse_search -> parse_detail) does the rest."""
        search_term = self.search_term
        params = urlencode({"name": search_term})
        url = f"{SEARCH_URL}?{params}"
        self.logger.info("Searching VesselFinder for %r", search_term)
        yield Request(
            url=url,
            callback=self.parse_search,
            cb_kwargs={"search_term": search_term, "page": 1},
        )

    def parse_search(self, response, search_term, page):
        rows = response.css("table.results tbody tr")
        self.logger.info(
            "Page %d: %d result rows for %r", page, len(rows), search_term
        )

        for row in rows:
            href = row.css("td.v2 a.ship-link::attr(href)").get()
            if not href:
                continue
            yield Request(
                url=response.urljoin(href),
                callback=self.parse_detail,
                cb_kwargs={"search_term": search_term},
            )

        # Pagination: VesselFinder's "next" link drops the search params, so
        # rebuild the URL preserving the name filter.
        next_page = response.css("a.pagination-next::attr(href)").get()
        if next_page and page < MAX_PAGES:
            params = urlencode({"name": search_term, "page": page + 1})
            yield Request(
                url=f"{SEARCH_URL}?{params}",
                callback=self.parse_search,
                cb_kwargs={"search_term": search_term, "page": page + 1},
            )

    def parse_detail(self, response, search_term):
        item = self._extract_detail(response)

        # Name pattern filter (if pattern given).
        if self.pattern_re and not self._name_matches(item.get("ship_name")):
            return

        fleet_name = self.operators[0] if self.operators else self.pattern
        item["fleet"] = fleet_name
        item["operator"] = fleet_name
        item["operator_qid"] = None
        item["source_url"] = response.url

        if item.get("ship_name") or item.get("imo"):
            yield item

    def _extract_detail(self, response):
        data = {}

        # Ship name from the page header.
        data["ship_name"] = response.css("h1.title::text").get("").strip()

        # IMO/MMSI from the AIS info table row "IMO / MMSI: 9161728 / 311316728".
        imo_mmsi = self._row_value(response, "imo / mmsi", table_css="table.aparams")
        if imo_mmsi and "/" in imo_mmsi:
            parts = [p.strip() for p in imo_mmsi.split("/", 1)]
            data["imo"] = parts[0] if parts[0] else None
            data["mmsi"] = parts[1] if len(parts) > 1 and parts[1] else None
        else:
            data["imo"] = None
            data["mmsi"] = None

        # Fallback: pull IMO from the Vessel Particulars table if missing.
        if not data.get("imo"):
            data["imo"] = self._row_value(
                response, "imo number", table_css="table.tpt1"
            )

        # Vessel Particulars table (table.tpt1).
        for label, field in PARTICULARS_LABELS.items():
            if field == "imo":
                continue  # handled above
            value = self._row_value(response, label, table_css="table.tpt1")
            if value:
                data[field] = value

        # Normalise numeric fields: strip trailing units like " m", " t".
        for field in ("length_overall", "gross_tonnage", "deadweight"):
            val = data.get(field)
            if isinstance(val, str):
                data[field] = re.sub(r"[^\d.\-+]", "", val) or None

        # Flag: also available from intro text; table value is preferred.
        if not data.get("flag"):
            data["flag"] = self._extract_flag_from_intro(response)

        return {
            "ship_qid": None,
            "ship_name": data.get("ship_name"),
            "imo": data.get("imo"),
            "mmsi": data.get("mmsi"),
            "flag_qid": None,
            "year_built": data.get("year_built"),
            "length_overall": data.get("length_overall"),
            "gross_tonnage": data.get("gross_tonnage"),
            "vessel_type": data.get("vessel_type"),
            "deadweight": data.get("deadweight"),
            "instance_of_qid": None,
        }

    @staticmethod
    def _row_value(response, label, table_css):
        """Return the cell value for the table row whose label contains label."""
        for row in response.css(f"{table_css} tbody tr"):
            cells = row.css("td")
            if len(cells) < 2:
                continue
            row_label = " ".join(cells[0].css("::text, *::text").getall()).strip()
            if label.lower() in row_label.lower():
                return " ".join(
                    cells[1].css("::text, *::text").getall()
                ).strip()
        return None

    @staticmethod
    def _extract_flag_from_intro(response):
        """Best-effort flag extraction from the intro paragraph."""
        intro = response.css("section.text-section p.text2::text").get("")
        m = re.search(r"under the flag of\s+([^\.]+)", intro)
        if m:
            return m.group(1).strip()
        return None
