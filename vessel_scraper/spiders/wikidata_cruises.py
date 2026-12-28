"""Cruise line fleets, ocean and river.

Add a fleet by adding a subclass with a unique ``name``.
"""

from vessel_scraper.spiders.wikidata import WikidataOperatorSpider


class WikidataCruiseOperatorSpider(WikidataOperatorSpider):
    """Base class for cruise lines: keeps only cruise ships.

    It has no spider name of its own.
    """

    default_instance_of = ("Q39804",)  # cruise ship


class WikidataMSCCruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_msc_cruises"
    default_operator = "MSC Cruises"
    default_entity_qids = ("Q663626",)
    default_fleet_slug = "msc_cruises"


class WikidataRoyalCaribbeanSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_royal_caribbean"
    default_operator = "Royal Caribbean Group"  # display name; ships matched by QID
    default_entity_qids = ("Q929872",)
    default_fleet_slug = "royal_caribbean"


class WikidataPrincessCruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_princess_cruises"
    default_operator = "Princess Cruises"
    default_entity_qids = ("Q745700",)
    default_fleet_slug = "princess_cruises"


class WikidataNorwegianCruiseLineSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_norwegian_cruise_line"
    default_operator = "Norwegian Cruise Line"
    default_entity_qids = ("Q130309",)
    default_fleet_slug = "norwegian_cruise_line"


class WikidataCunardSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_cunard"
    default_operator = "Cunard"
    default_entity_qids = ("Q730587",)
    default_fleet_slug = "cunard"


class WikidataCelebrityCruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_celebrity_cruises"
    default_operator = "Celebrity Cruises"
    default_entity_qids = ("Q1052823",)
    default_fleet_slug = "celebrity_cruises"


class WikidataHollandAmericaSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_holland_america"
    default_operator = "Holland America Line"
    default_entity_qids = ("Q1624735",)
    default_fleet_slug = "holland_america"


class WikidataAidaSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_aida"
    default_operator = "AIDA Cruises"
    default_entity_qids = ("Q293469",)
    default_fleet_slug = "aida"


class WikidataCostaSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_costa"
    default_operator = "Costa Cruises"
    default_entity_qids = ("Q1136349",)
    default_fleet_slug = "costa"


class WikidataPOCruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_po_cruises"
    default_operator = "P&O Cruises"
    default_entity_qids = ("Q1759468",)
    default_fleet_slug = "po_cruises"


class WikidataCarnivalSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_carnival"
    default_operator = "Carnival Cruise Line"
    default_entity_qids = ("Q656554",)
    default_fleet_slug = "carnival"


class WikidataHapagLloydCruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_hapag_lloyd_cruises"
    default_operator = "Hapag-Lloyd Cruises"
    default_entity_qids = ("Q1576783",)
    default_fleet_slug = "hapag_lloyd_cruises"


class WikidataVikingRiverCruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_viking_river_cruises"
    default_operator = "Viking River Cruises"
    default_entity_qids = ("Q2524174",)
    default_fleet_slug = "viking_river_cruises"


class WikidataVikingOceanCruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_viking_ocean_cruises"
    default_operator = "Viking Ocean Cruises"
    default_entity_qids = ("Q17091043",)
    default_fleet_slug = "viking_ocean_cruises"


class WikidataVikingExpeditionsSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_viking_expeditions"
    default_operator = "Viking Expeditions"
    default_entity_qids = ("Q142911514",)
    default_fleet_slug = "viking_expeditions"


class WikidataDisneyCruiseLineSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_disney_cruise_line"
    default_operator = "Disney Cruise Line"
    default_entity_qids = ("Q420947",)
    default_fleet_slug = "disney_cruise_line"


class WikidataTUICruisesSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_tui_cruises"
    default_operator = "TUI Cruises"
    # TUI Cruises (Mein Schiff) and Marella Cruises. Hapag-Lloyd Cruises has its
    # own spider.
    default_entity_qids = ("Q325780", "Q18636345")
    default_fleet_slug = "tui_cruises"


class WikidataCroisiEuropeSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_croisieurope"
    default_operator = "CroisiEurope"
    default_entity_qids = ("Q1147111",)
    default_fleet_slug = "croisieurope"


class WikidataAmaWaterwaysSpider(WikidataCruiseOperatorSpider):
    name = "wikidata_amawaterways"
    default_operator = "AmaWaterways"
    default_entity_qids = ("Q4738966",)
    default_fleet_slug = "amawaterways"
