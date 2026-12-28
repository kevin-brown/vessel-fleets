"""Navy, coast guard and naval auxiliary fleets.

Add a fleet by adding a subclass with a unique ``name``.
"""

from vessel_scraper.spiders.wikidata import WATERCRAFT_CLASSES, WikidataOperatorSpider


class WikidataPLANavySpider(WikidataOperatorSpider):
    name = "wikidata_pla_navy"
    default_operator = "People's Liberation Army Navy"
    default_entity_qids = ("Q755179",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "pla_navy"
    exclude_decommissioned = True


class WikidataRussianNavySpider(WikidataOperatorSpider):
    name = "wikidata_russian_navy"
    default_operator = "Russian Navy"
    default_entity_qids = ("Q465283",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "russian_navy"
    exclude_decommissioned = True


class WikidataUSNavySpider(WikidataOperatorSpider):
    """The Coast Guard and Military Sealift Command are separate fleets.

    Many of their ships also name the Navy as operator.
    """

    # United States Coast Guard, Military Sealift Command
    exclude_operator_qids = ("Q11224", "Q333386")
    exclude_name_pattern = r"(USCGC|USCGD|USRC|USLHT)\b"
    exclude_instance_of = ("Q4827316",)  # auxiliary repair dock

    name = "wikidata_us_navy"
    default_operator = "United States Navy"
    default_entity_qids = ("Q11220",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "us_navy"
    exclude_decommissioned = True


class WikidataMilitarySealiftCommandSpider(WikidataOperatorSpider):
    """The US Navy's civilian-crewed transport and support ships."""

    name = "wikidata_military_sealift_command"
    default_operator = "Military Sealift Command"
    default_entity_qids = ("Q333386",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "military_sealift_command"
    exclude_decommissioned = True


class WikidataUSCoastGuardSpider(WikidataOperatorSpider):
    name = "wikidata_us_coast_guard"
    default_operator = "United States Coast Guard"
    default_entity_qids = ("Q11224",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "us_coast_guard"
    exclude_decommissioned = True


class WikidataKoreanPeoplesNavySpider(WikidataOperatorSpider):
    """North Korea's navy."""

    name = "wikidata_korean_peoples_navy"
    default_operator = "Korean People's Navy"
    default_entity_qids = ("Q1363476",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "korean_peoples_navy"
    exclude_decommissioned = True


class WikidataIndianNavySpider(WikidataOperatorSpider):
    name = "wikidata_indian_navy"
    default_operator = "Indian Navy"
    default_entity_qids = ("Q356359",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "indian_navy"
    exclude_decommissioned = True


class WikidataRoyalThaiNavySpider(WikidataOperatorSpider):
    name = "wikidata_royal_thai_navy"
    default_operator = "Royal Thai Navy"
    default_entity_qids = ("Q2427907",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "royal_thai_navy"
    exclude_decommissioned = True


class WikidataItalianNavySpider(WikidataOperatorSpider):
    """The Royal Italian Navy (to 1946) is a separate item and not included."""

    name = "wikidata_italian_navy"
    default_operator = "Italian Navy"
    default_entity_qids = ("Q833040",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "italian_navy"
    exclude_decommissioned = True


class WikidataSwedishNavySpider(WikidataOperatorSpider):
    name = "wikidata_swedish_navy"
    default_operator = "Swedish Navy"
    default_entity_qids = ("Q1141396",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "swedish_navy"
    exclude_decommissioned = True


class WikidataRoyalNavySpider(WikidataOperatorSpider):
    name = "wikidata_royal_navy"
    default_operator = "Royal Navy"
    default_entity_qids = ("Q172771",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "royal_navy"
    exclude_decommissioned = True


class WikidataRoyalFleetAuxiliarySpider(WikidataOperatorSpider):
    """The Royal Navy's civilian-crewed support ships."""

    name = "wikidata_royal_fleet_auxiliary"
    default_operator = "Royal Fleet Auxiliary"
    default_entity_qids = ("Q1508488",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "royal_fleet_auxiliary"
    exclude_decommissioned = True


class WikidataFrenchNavySpider(WikidataOperatorSpider):
    name = "wikidata_french_navy"
    default_operator = "French Navy"
    default_entity_qids = ("Q217406",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "french_navy"
    exclude_decommissioned = True
