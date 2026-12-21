"""Per-operator Wikidata spiders.

Each subclass pins an operator (and optionally a ship-name pattern or a known
QID) on top of the generic ``wikidata`` spider. Add a new fleet by adding a
subclass with a unique ``name``.

Run:
    uv run scrapy crawl wikidata_maersk
"""

from vessel_scraper.spiders.wikidata import WikidataOperatorSpider


class WikidataMaerskSpider(WikidataOperatorSpider):
    name = "wikidata_maersk"
    default_operator = "A.P. Moller-Maersk"
    default_fleet_slug = "maersk"


class WikidataMSCSpider(WikidataOperatorSpider):
    """MSC container ships (the cruise line is a separate operator item)."""

    name = "wikidata_msc"
    default_operator = "Mediterranean Shipping Company"
    default_fleet_slug = "msc"


class WikidataMSCCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_msc_cruises"
    default_operator = "MSC Cruises"
    default_fleet_slug = "msc_cruises"


class WikidataRoyalCaribbeanSpider(WikidataOperatorSpider):
    name = "wikidata_royal_caribbean"
    default_operator = "Royal Caribbean Group"
    default_fleet_slug = "royal_caribbean"
