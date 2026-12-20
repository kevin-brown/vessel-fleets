# vessel-fleets

A [Scrapy](https://scrapy.org/) scraper that builds a list of vessels (name, IMO, MMSI and related details) for given vessel operators, writing **one CSV per fleet** into the `data/` directory.

The first (and currently only) source is **Wikidata**: the operator is looked up by name, then all ships where `operator (P137)` points to that operator are fetched via the Wikidata Query Service and enriched with IMO, MMSI, flag, year built, length and tonnage.

## Setup

This project uses [uv](https://github.com/astral-sh/uv) for Python package management.

```bash
# Install dependencies into a .venv
uv sync
```

## Usage

Run the `wikidata` spider with the operator name:

```bash
uv run scrapy crawl wikidata -a operator="Maersk"
uv run scrapy crawl wikidata -a operator="Mediterranean Shipping Company"
```

One operator per crawl. Each run overwrites `data/<slug>.csv` (e.g. `data/maersk.csv`) so re-running a fleet refreshes it rather than duplicating rows. Rows are deduplicated within a fleet on IMO.

## Output

`data/<operator-slug>.csv` with one row per vessel:

| Field | Meaning |
|---|---|
| `fleet` / `operator` | operator name the vessel was listed under |
| `operator_qid` | Wikidata item ID for the operator |
| `ship_name` | vessel name |
| `ship_qid` | Wikidata item ID for the vessel |
| `imo` | IMO ship number (P458) |
| `mmsi` | MMSI (P587) |
| `flag_qid` | country of registry (P8047), as a Wikidata QID |
| `year_built` | year from inception/commission date |
| `length_overall` | length (P2043) |
| `gross_tonnage` | gross tonnage (P1093) |
| `instance_of_qid` | instance of (P31), as a Wikidata QID |
| `source_url` | Wikidata entity page for the vessel |

## Notes & caveats

* **Wikidata coverage is incomplete** — not every vessel in a fleet has a Wikidata item, and not every item has IMO/MMSI/operator populated. Treat output as a starting point, not a complete manifest.
* **Wikidata Query Service (WDQS) is rate-limited.** The spider is polite by default (`DOWNLOAD_DELAY`, `AUTOTHROTTLE`, low concurrency, descriptive `User-Agent`) and retries the SPARQL lookup a few times if WDQS returns an empty result set under load, but heavy/frequent runs may still be throttled or return partial data.
* `data/` is gitignored — generated CSVs are not committed.

## Adding more sources

Add a new spider under `vessel_scraper/spiders/` (e.g. `vesselfinder.py`) following the same `VesselItem` + `FleetCsvPipeline` contract, then run it with `scrapy crawl <name> -a operator="..."`.
