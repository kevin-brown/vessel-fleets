"""Cargo, towage, offshore and other fleets.

Add a fleet by adding a subclass with a unique ``name``.
"""

from vessel_scraper.spiders.wikidata import WATERCRAFT_CLASSES, WikidataOperatorSpider


class WikidataMaerskSpider(WikidataOperatorSpider):
    name = "wikidata_maersk"
    default_operator = "Maersk"  # display name; ships are matched by QID below
    # Operator entities: Q18224 (Maersk) and Q446750 (Maersk Line).
    default_entity_qids = ("Q446750", "Q18224")
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "maersk"


class WikidataMaerskTankersSpider(WikidataOperatorSpider):
    """Maersk Tankers. Sold by A.P. Moller - Maersk in 2017; a separate fleet."""

    name = "wikidata_maersk_tankers"
    default_operator = "Maersk Tankers"
    default_entity_qids = ("Q4164062",)
    require_imo = True  # many ships are typed only as "ship"
    default_fleet_slug = "maersk_tankers"


class WikidataFarrellLinesSpider(WikidataOperatorSpider):
    """Farrell Lines. Maersk Line, Limited's US-flag ro-ro arm."""

    name = "wikidata_farrell_lines"
    default_operator = "Farrell Lines"
    default_entity_qids = ("Q1397107",)
    require_imo = True  # leaves out the old company's ships
    default_fleet_slug = "farrell_lines"


class WikidataAliancaSpider(WikidataOperatorSpider):
    """Aliança Navegação e Logística. Maersk's Brazilian coastal shipping arm."""

    name = "wikidata_alianca"
    default_operator = "Aliança"
    default_entity_qids = ("Q1378087",)
    require_imo = True
    default_fleet_slug = "alianca"


class WikidataMSCSpider(WikidataOperatorSpider):
    """MSC container ships (the cruise line is a separate operator item)."""

    name = "wikidata_msc"
    default_operator = "Mediterranean Shipping Company"
    default_entity_qids = ("Q869570",)
    # Cargo ship (Q105999) or container ship (Q17210); either class matches.
    default_instance_of = ("Q105999", "Q17210")
    default_fleet_slug = "msc"


class WikidataCMACGMSpider(WikidataOperatorSpider):
    name = "wikidata_cma_cgm"
    default_operator = "CMA CGM"
    # CMA CGM, and its container lines APL (American President Lines),
    # Mercosul Line, ANL and CNC.
    default_entity_qids = (
        "Q1023867",
        "Q466438",
        "Q138792895",
        "Q143172073",
        "Q143172355",
    )
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "cma_cgm"


class WikidataHapagLloydSpider(WikidataOperatorSpider):
    """Hapag-Lloyd container ships (Hapag-Lloyd Cruises is a separate item)."""

    name = "wikidata_hapag_lloyd"
    default_operator = "Hapag-Lloyd"
    default_entity_qids = ("Q819094",)
    require_imo = True
    default_fleet_slug = "hapag_lloyd"


class WikidataONESpider(WikidataOperatorSpider):
    """Ocean Network Express, not the NYK, MOL or K Line fleets behind it."""

    name = "wikidata_one"
    default_operator = "ONE"
    default_entity_qids = ("Q30642747",)
    require_imo = True
    default_fleet_slug = "one"


class WikidataEvergreenSpider(WikidataOperatorSpider):
    name = "wikidata_evergreen"
    default_operator = "Evergreen"
    # Evergreen Marine, a second item for Evergreen Marine Corp. (Taiwan), and
    # its Italian line Italia Marittima.
    default_entity_qids = ("Q706946", "Q131882719", "Q1675041")
    require_imo = True
    default_fleet_slug = "evergreen"


class WikidataHMMSpider(WikidataOperatorSpider):
    name = "wikidata_hmm"
    default_operator = "HMM"  # formerly Hyundai Merchant Marine
    default_entity_qids = ("Q486923",)
    require_imo = True
    default_fleet_slug = "hmm"


class WikidataYangMingSpider(WikidataOperatorSpider):
    name = "wikidata_yang_ming"
    default_operator = "Yang Ming"
    default_entity_qids = ("Q710318",)
    require_imo = True
    default_fleet_slug = "yang_ming"


class WikidataZIMSpider(WikidataOperatorSpider):
    name = "wikidata_zim"
    default_operator = "ZIM"
    default_entity_qids = ("Q203386",)
    require_imo = True
    default_fleet_slug = "zim"


class WikidataCOSCOSpider(WikidataOperatorSpider):
    """COSCO Shipping. OOCL, its subsidiary, is a separate fleet."""

    name = "wikidata_cosco"
    default_operator = "COSCO"
    # China COSCO Shipping (group), China Ocean Shipping, COSCO Shipping Lines
    # and China Shipping Container Lines (merged into the group in 2016).
    default_entity_qids = ("Q26263180", "Q117286", "Q2677734", "Q1013412")
    require_imo = True
    default_fleet_slug = "cosco"


class WikidataOOCLSpider(WikidataOperatorSpider):
    name = "wikidata_oocl"
    default_operator = "OOCL"
    # Orient Overseas Container Line, and a second item labelled "OOCL".
    default_entity_qids = ("Q727161", "Q142275670")
    require_imo = True
    default_fleet_slug = "oocl"


class WikidataMOLSpider(WikidataOperatorSpider):
    """Mitsui O.S.K. Lines. Its container ships are in the ONE fleet."""

    name = "wikidata_mol"
    default_operator = "Mitsui O.S.K. Lines"
    default_entity_qids = ("Q1778084",)
    require_imo = True
    default_fleet_slug = "mol"


class WikidataNYKLineSpider(WikidataOperatorSpider):
    """NYK Line. Its container ships are in the ONE fleet."""

    name = "wikidata_nyk_line"
    default_operator = "NYK Line"
    default_entity_qids = ("Q1478918",)
    require_imo = True
    default_fleet_slug = "nyk_line"


class WikidataKLineSpider(WikidataOperatorSpider):
    """K Line. Its container ships are in the ONE fleet."""

    name = "wikidata_k_line"
    default_operator = "K Line"
    default_entity_qids = ("Q425880",)
    require_imo = True
    default_fleet_slug = "k_line"


class WikidataLakeCarriersSpider(WikidataOperatorSpider):
    """The US-flag Great Lakes fleets of the Lake Carriers' Association.

    One fleet for all member companies, rather than many small ones. Only
    active ships are listed.
    """

    name = "wikidata_lake_carriers"
    default_operator = "Lake Carriers' Association"
    default_entity_qids = (
        "Q4745178",  # American Steamship Company
        "Q110612585",  # Great Lakes Fleet
        "Q25326998",  # Interlake Steamship Company
        "Q108619379",  # Lake Michigan Carferry Service
        "Q85812730",  # VanEnkevort Tug & Barge
        "Q108919209",  # Interlake Maritime Services (Interlake Logistics Solutions)
        "Q143114608",  # Andrie
        "Q143114609",  # Central Marine Logistics
        "Q143114610",  # Inland Lakes Management
        "Q143114612",  # Port City Marine Services
        "Q143114613",  # Original Soo Locks Boat Tours
        "Q143114614",  # Soo Marine Supply
    )
    default_instance_of = WATERCRAFT_CLASSES  # tour boats have no IMO number
    default_fleet_slug = "lake_carriers"
    # Only active ships: these are in long-term lay-up (checked December 2026).
    exclude_ship_qids = (
        "Q48816544",  # John Sherwin, since 1981
        "Q52295417",  # Edward L. Ryerson, since 2009
        "Q52295307",  # Cason J. Callaway, since 2023
        "Q83599506",  # Philip R. Clarke, since January 2025
    )


class WikidataSvitzerSpider(WikidataOperatorSpider):
    name = "wikidata_svitzer"
    default_operator = "Svitzer"
    default_entity_qids = ("Q10686364",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "svitzer"


class WikidataBoludaTowageSpider(WikidataOperatorSpider):
    name = "wikidata_boluda_towage"
    default_operator = "Boluda Towage"
    # Wikidata has several items for Boluda Corporacion Maritima, one of them for
    # its Rotterdam towage business (Q113458667).
    default_entity_qids = ("Q114508605", "Q113458667", "Q108187167", "Q136311109")
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "boluda_towage"


class WikidataFairplayTowageSpider(WikidataOperatorSpider):
    name = "wikidata_fairplay_towage"
    default_operator = "Fairplay Towage"
    default_entity_qids = ("Q1393379",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "fairplay_towage"


class WikidataWanHaiSpider(WikidataOperatorSpider):
    name = "wikidata_wan_hai"
    default_operator = "Wan Hai Lines"
    default_entity_qids = ("Q2547786",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "wan_hai"


class WikidataXPressFeedersSpider(WikidataOperatorSpider):
    name = "wikidata_x_press_feeders"
    default_operator = "X-Press Feeders"
    default_entity_qids = ("Q26794611",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "x_press_feeders"


class WikidataPILSpider(WikidataOperatorSpider):
    name = "wikidata_pil"
    default_operator = "Pacific International Lines"
    default_entity_qids = ("Q1499313",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "pil"


class WikidataCMBTechSpider(WikidataOperatorSpider):
    name = "wikidata_cmb_tech"
    default_operator = "CMB.TECH"
    default_entity_qids = ("Q2188613",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "cmb_tech"


class WikidataNaviosSpider(WikidataOperatorSpider):
    name = "wikidata_navios"
    default_operator = "Navios Group"
    default_entity_qids = ("Q6982488",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "navios"


class WikidataStarBulkSpider(WikidataOperatorSpider):
    name = "wikidata_star_bulk"
    default_operator = "Star Bulk Carriers"
    default_entity_qids = ("Q142381373",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "star_bulk"


class WikidataBergeBulkSpider(WikidataOperatorSpider):
    name = "wikidata_berge_bulk"
    default_operator = "Berge Bulk"
    default_entity_qids = ("Q98636449",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "berge_bulk"


class WikidataTORMSpider(WikidataOperatorSpider):
    name = "wikidata_torm"
    default_operator = "TORM"
    default_entity_qids = ("Q694872",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "torm"


class WikidataBahriSpider(WikidataOperatorSpider):
    name = "wikidata_bahri"
    default_operator = "Bahri"
    default_entity_qids = ("Q12188930",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "bahri"


class WikidataFrontlineSpider(WikidataOperatorSpider):
    name = "wikidata_frontline"
    default_operator = "Frontline"
    default_entity_qids = ("Q529157",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "frontline"


class WikidataNITCSpider(WikidataOperatorSpider):
    name = "wikidata_nitc"
    default_operator = "National Iranian Tanker Company"
    default_entity_qids = ("Q6973855",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "nitc"


class WikidataTidewaterSpider(WikidataOperatorSpider):
    name = "wikidata_tidewater"
    default_operator = "Tidewater"
    # Tidewater and its Norwegian subsidiary, Tidewater Marine AS.
    default_entity_qids = ("Q7800873", "Q30338699")
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "tidewater"


class WikidataGrimaldiLinesSpider(WikidataOperatorSpider):
    name = "wikidata_grimaldi_lines"
    default_operator = "Grimaldi Lines"
    # Grimaldi Lines and Grimaldi Group. Finnlines, Minoan Lines and Atlantic
    # Container Line have their own spiders.
    default_entity_qids = ("Q1546804", "Q1057367")
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "grimaldi_lines"


class WikidataAtlanticContainerLineSpider(WikidataOperatorSpider):
    name = "wikidata_atlantic_container_line"
    default_operator = "Atlantic Container Line"
    default_entity_qids = ("Q756363",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "atlantic_container_line"


class WikidataWalleniusWilhelmsenSpider(WikidataOperatorSpider):
    name = "wikidata_wallenius_wilhelmsen"
    default_operator = "Wallenius Wilhelmsen"
    default_entity_qids = (
        "Q2090767",  # Wallenius Wilhelmsen
        "Q96414217",  # Wallenius Wilhelmsen Logistics
        "Q944620",  # Wallenius Lines
        "Q947372",  # Wilh. Wilhelmsen
        "Q43453233",  # EUKOR Car Carriers
    )
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "wallenius_wilhelmsen"


class WikidataHyundaiGlovisSpider(WikidataOperatorSpider):
    name = "wikidata_hyundai_glovis"
    default_operator = "Hyundai Glovis"
    default_entity_qids = ("Q5962598",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "hyundai_glovis"


class WikidataOdfjellSpider(WikidataOperatorSpider):
    name = "wikidata_odfjell"
    default_operator = "Odfjell"
    default_entity_qids = ("Q1060378",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "odfjell"


class WikidataStoltTankersSpider(WikidataOperatorSpider):
    name = "wikidata_stolt_tankers"
    default_operator = "Stolt Tankers"
    # Stolt-Nielsen, the parent of Stolt Tankers.
    default_entity_qids = ("Q3179970",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "stolt_tankers"


class WikidataSpliethoffSpider(WikidataOperatorSpider):
    name = "wikidata_spliethoff"
    default_operator = "Spliethoff"
    default_entity_qids = ("Q2147316",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "spliethoff"


class WikidataRoyalWagenborgSpider(WikidataOperatorSpider):
    name = "wikidata_royal_wagenborg"
    default_operator = "Royal Wagenborg"
    default_entity_qids = ("Q1614910",)
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "royal_wagenborg"
