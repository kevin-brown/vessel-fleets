"""Ferry operator fleets.

Add a fleet by adding a subclass with a unique ``name``.
"""

from vessel_scraper.spiders.wikidata import WATERCRAFT_CLASSES, WikidataOperatorSpider


class WikidataStenaLineSpider(WikidataOperatorSpider):
    name = "wikidata_stena_line"
    default_operator = "Stena Line"
    default_entity_qids = ("Q833903",)
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "stena_line"


class WikidataDFDSSpider(WikidataOperatorSpider):
    name = "wikidata_dfds"
    default_operator = "DFDS"
    default_entity_qids = ("Q1243964", "Q15410089")  # DFDS, DFDS Seaways
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "dfds"


class WikidataTallinkSiljaSpider(WikidataOperatorSpider):
    name = "wikidata_tallink_silja"
    default_operator = "Tallink Silja"
    default_entity_qids = ("Q1536909", "Q1755621")  # Tallink, Silja Line
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "tallink_silja"


class WikidataVikingLineSpider(WikidataOperatorSpider):
    name = "wikidata_viking_line"
    default_operator = "Viking Line"
    default_entity_qids = ("Q1544900",)
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "viking_line"


class WikidataColorLineSpider(WikidataOperatorSpider):
    name = "wikidata_color_line"
    default_operator = "Color Line"
    default_entity_qids = ("Q702833",)
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "color_line"


class WikidataWasalineSpider(WikidataOperatorSpider):
    name = "wikidata_wasaline"
    default_operator = "Wasaline"
    # Q65240814 is NLC Ferry, which trades as Wasaline. Aurora Botnia is filed
    # under Q3463109, the item for the former Wasa Line.
    default_entity_qids = ("Q65240814", "Q3463109")
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "wasaline"


class WikidataAfricaMoroccoLinkSpider(WikidataOperatorSpider):
    name = "wikidata_africa_morocco_link"
    default_operator = "Africa Morocco Link"
    default_entity_qids = ("Q43445487",)
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "africa_morocco_link"


class WikidataIDOSpider(WikidataOperatorSpider):
    """İstanbul Deniz Otobüsleri."""

    name = "wikidata_ido"
    default_operator = "İDO"
    default_entity_qids = ("Q2905397",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "ido"


class WikidataASDPIndonesiaFerrySpider(WikidataOperatorSpider):
    name = "wikidata_asdp_indonesia_ferry"
    default_operator = "ASDP Indonesia Ferry"
    default_entity_qids = ("Q97671497",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "asdp_indonesia_ferry"


class WikidataFjord1Spider(WikidataOperatorSpider):
    name = "wikidata_fjord1"
    default_operator = "Fjord1"
    default_entity_qids = ("Q697074",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "fjord1"


class WikidataBCFerriesSpider(WikidataOperatorSpider):
    name = "wikidata_bc_ferries"
    default_operator = "BC Ferries"
    default_entity_qids = ("Q795723",)
    default_instance_of = WATERCRAFT_CLASSES  # many small ferries have no IMO number
    default_fleet_slug = "bc_ferries"


class WikidataAtticaGroupSpider(WikidataOperatorSpider):
    name = "wikidata_attica_group"
    default_operator = "Attica Group"
    # Attica Group and its brands Blue Star Ferries, Superfast Ferries, Hellenic
    # Seaways and ANEK Lines. Africa Morocco Link has its own spider.
    default_entity_qids = ("Q4818342", "Q885881", "Q1758918", "Q3129859", "Q295671")
    require_imo = True  # ferries are typed inconsistently; use the IMO number
    default_fleet_slug = "attica_group"


class WikidataFinnlinesSpider(WikidataOperatorSpider):
    name = "wikidata_finnlines"
    default_operator = "Finnlines"
    default_entity_qids = ("Q1418246",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "finnlines"


class WikidataMinoanLinesSpider(WikidataOperatorSpider):
    name = "wikidata_minoan_lines"
    default_operator = "Minoan Lines"
    default_entity_qids = ("Q1759533",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "minoan_lines"
