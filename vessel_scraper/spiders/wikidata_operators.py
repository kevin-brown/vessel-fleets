"""Per-operator Wikidata spiders.

Each subclass pins an operator (and optionally a ship-name pattern or a known
QID) on top of the generic ``wikidata`` spider. Add a new fleet by adding a
subclass with a unique ``name``.

Run:
    uv run scrapy crawl wikidata_maersk
"""

from vessel_scraper.spiders.wikidata import WikidataOperatorSpider

# Wikidata types ferries inconsistently, so match any of these classes (or a
# subclass): ferry, ro-pax (roll-on/roll-off passenger ship), cruiseferry and
# roll-on/roll-off ship.
FERRY_CLASSES = ("Q25653", "Q1760328", "Q3276983", "Q473932")

# Watercraft (and any subclass), for fleets whose vessels mostly lack an IMO
# number. It leaves out the aircraft, piers and routes those operators also run.
WATERCRAFT_CLASSES = ("Q1229765",)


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
    """Military Sealift Command is a separate operator item and not included.

    The Coast Guard is a separate fleet, though many of its cutters also name the
    Navy as operator.
    """

    exclude_operator_qids = ("Q11224",)  # United States Coast Guard
    exclude_name_pattern = r"(USCGC|USCGD|USRC|USLHT)\b"

    name = "wikidata_us_navy"
    default_operator = "United States Navy"
    default_entity_qids = ("Q11220",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "us_navy"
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


class WikidataIDOSpider(WikidataOperatorSpider):
    """İstanbul Deniz Otobüsleri."""

    name = "wikidata_ido"
    default_operator = "İDO"
    default_entity_qids = ("Q2905397",)
    default_instance_of = WATERCRAFT_CLASSES
    default_fleet_slug = "ido"


class WikidataDisneyCruiseLineSpider(WikidataOperatorSpider):
    name = "wikidata_disney_cruise_line"
    default_operator = "Disney Cruise Line"
    default_entity_qids = ("Q420947",)
    default_instance_of = ("Q39804",)  # cruise ship
    default_fleet_slug = "disney_cruise_line"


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


class WikidataTUICruisesSpider(WikidataOperatorSpider):
    name = "wikidata_tui_cruises"
    default_operator = "TUI Cruises"
    # TUI Cruises (Mein Schiff) and Marella Cruises. Hapag-Lloyd Cruises has its
    # own spider.
    default_entity_qids = ("Q325780", "Q18636345")
    require_imo = True  # keeps ships, not the shared-name list items
    default_fleet_slug = "tui_cruises"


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


class WikidataGrimaldiLinesSpider(WikidataOperatorSpider):
    name = "wikidata_grimaldi_lines"
    default_operator = "Grimaldi Lines"
    # Grimaldi Lines and Grimaldi Group. Finnlines, Minoan Lines and Atlantic
    # Container Line have their own spiders.
    default_entity_qids = ("Q1546804", "Q1057367")
    require_imo = True  # many ships are typed only as "ship"; use the IMO number
    default_fleet_slug = "grimaldi_lines"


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
