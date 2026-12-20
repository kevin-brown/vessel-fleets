BOT_NAME = "vessel_fleets"

SPIDER_MODULES = ["vessel_scraper.spiders"]
NEWSPIDER_MODULE = "vessel_scraper.spiders"

# Wikidata's query service and API require a descriptive User-Agent and enforce
# rate limits. We do not obey robots.txt here because we are calling public JSON
#/SPARQL APIs rather than crawling HTML; politeness is enforced via delay,
# low concurrency, and autothrottle instead.
ROBOTSTXT_OBEY = False

DOWNLOAD_DELAY = 1.0
CONCURRENT_REQUESTS = 1
CONCURRENT_REQUESTS_PER_DOMAIN = 1

AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 1.0
AUTOTHROTTLE_MAX_DELAY = 20.0
AUTOTHROTTLE_TARGET_CONCURRENCY = 0.5

USER_AGENT = (
    "vessel-fleets/0.1 "
    "(https://github.com/kevin/vessel-fleets; vessel-fleet data scraping)"
)

DEFAULT_REQUEST_HEADERS = {
    "Accept": "application/json, application/sparql-results+json, */*",
}

ITEM_PIPELINES = {
    "vessel_scraper.pipelines.FleetCsvPipeline": 300,
}

FEED_EXPORT_ENCODING = "utf-8"
LOG_LEVEL = "INFO"
