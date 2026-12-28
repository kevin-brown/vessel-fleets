"""Cruise line fleets, ocean and river.

Add a fleet by adding a subclass with a unique ``name``.
"""

from vessel_scraper.spiders.wikidata import WikidataOperatorSpider


class WikidataMSCCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_msc_cruises"
    default_operator = "MSC Cruises"
    default_entity_qids = ("Q663626",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "msc_cruises"


class WikidataRoyalCaribbeanSpider(WikidataOperatorSpider):
    name = "wikidata_royal_caribbean"
    default_operator = "Royal Caribbean Group"  # display name; ships matched by QID
    default_entity_qids = ("Q929872",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "royal_caribbean"


class WikidataPrincessCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_princess_cruises"
    default_operator = "Princess Cruises"
    default_entity_qids = ("Q745700",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "princess_cruises"


class WikidataNorwegianCruiseLineSpider(WikidataOperatorSpider):
    name = "wikidata_norwegian_cruise_line"
    default_operator = "Norwegian Cruise Line"
    default_entity_qids = ("Q130309",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "norwegian_cruise_line"


class WikidataCunardSpider(WikidataOperatorSpider):
    name = "wikidata_cunard"
    default_operator = "Cunard"
    default_entity_qids = ("Q730587",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "cunard"


class WikidataCelebrityCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_celebrity_cruises"
    default_operator = "Celebrity Cruises"
    default_entity_qids = ("Q1052823",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "celebrity_cruises"


class WikidataHollandAmericaSpider(WikidataOperatorSpider):
    name = "wikidata_holland_america"
    default_operator = "Holland America Line"
    default_entity_qids = ("Q1624735",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "holland_america"


class WikidataAidaSpider(WikidataOperatorSpider):
    name = "wikidata_aida"
    default_operator = "AIDA Cruises"
    default_entity_qids = ("Q293469",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "aida"


class WikidataCostaSpider(WikidataOperatorSpider):
    name = "wikidata_costa"
    default_operator = "Costa Cruises"
    default_entity_qids = ("Q1136349",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "costa"


class WikidataPOCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_po_cruises"
    default_operator = "P&O Cruises"
    default_entity_qids = ("Q1759468",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "po_cruises"


class WikidataCarnivalSpider(WikidataOperatorSpider):
    name = "wikidata_carnival"
    default_operator = "Carnival Cruise Line"
    default_entity_qids = ("Q656554",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "carnival"


class WikidataHapagLloydCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_hapag_lloyd_cruises"
    default_operator = "Hapag-Lloyd Cruises"
    default_entity_qids = ("Q1576783",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "hapag_lloyd_cruises"


class WikidataVikingRiverCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_viking_river_cruises"
    default_operator = "Viking River Cruises"
    default_entity_qids = ("Q2524174",)
    # Cruise ship, which covers river cruise ships. Not require_imo: most river
    # ships have no IMO number.
    default_instance_of = ("Q39804",)
    default_fleet_slug = "viking_river_cruises"


class WikidataVikingOceanCruisesSpider(WikidataOperatorSpider):
    name = "wikidata_viking_ocean_cruises"
    default_operator = "Viking Ocean Cruises"
    default_entity_qids = ("Q17091043",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "viking_ocean_cruises"


class WikidataVikingExpeditionsSpider(WikidataOperatorSpider):
    name = "wikidata_viking_expeditions"
    default_operator = "Viking Expeditions"
    default_entity_qids = ("Q142911514",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "viking_expeditions"


class WikidataDisneyCruiseLineSpider(WikidataOperatorSpider):
    name = "wikidata_disney_cruise_line"
    default_operator = "Disney Cruise Line"
    default_entity_qids = ("Q420947",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "disney_cruise_line"


class WikidataTUICruisesSpider(WikidataOperatorSpider):
    name = "wikidata_tui_cruises"
    default_operator = "TUI Cruises"
    # TUI Cruises (Mein Schiff) and Marella Cruises. Hapag-Lloyd Cruises has its
    # own spider.
    default_entity_qids = ("Q325780", "Q18636345")
    require_imo = True  # keeps ships, not the shared-name list items
    default_fleet_slug = "tui_cruises"


class WikidataCroisiEuropeSpider(WikidataOperatorSpider):
    name = "wikidata_croisieurope"
    default_operator = "CroisiEurope"
    default_entity_qids = ("Q1147111",)
    # Cruise ship, which covers river cruise ships. Not require_imo: most river
    # ships have no IMO number.
    default_instance_of = ("Q39804",)
    default_fleet_slug = "croisieurope"


class WikidataAmaWaterwaysSpider(WikidataOperatorSpider):
    name = "wikidata_amawaterways"
    default_operator = "AmaWaterways"
    default_entity_qids = ("Q4738966",)
    # Cruise ship, which covers river cruise ships. Not require_imo: most river
    # ships have no IMO number.
    default_instance_of = ("Q39804",)
    default_fleet_slug = "amawaterways"
