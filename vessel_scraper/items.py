import scrapy


class VesselItem(scrapy.Item):
    """One vessel row, keyed primarily by IMO where available."""

    fleet = scrapy.Field()
    operator = scrapy.Field()
    operator_qid = scrapy.Field()
    ship_name = scrapy.Field()
    ship_qid = scrapy.Field()
    imo = scrapy.Field()
    mmsi = scrapy.Field()
    flag_qid = scrapy.Field()
    flag = scrapy.Field()
    operator_start = scrapy.Field()
    operator_end = scrapy.Field()
    year_built = scrapy.Field()
    year_demolished = scrapy.Field()
    year_out_of_service = scrapy.Field()
    length_overall = scrapy.Field()
    gross_tonnage = scrapy.Field()
    deadweight = scrapy.Field()
    vessel_type = scrapy.Field()
    instance_of_qid = scrapy.Field()
    source_url = scrapy.Field()
