# vessel-fleets

A [Scrapy](https://scrapy.org/) scraper that builds a list of vessels (name, IMO, MMSI and related details) for given vessel operators, writing **one CSV per fleet** into the `data` directory.

Uses [uv](https://github.com/astral-sh/uv) for Python package management.

## Setup

```bash
uv sync
```

## Spiders

Three spiders are available. All take `-a operator=<name>` (one operator per crawl) and write `data/<slug>.csv` (wikidata spiders write to `data/wikidata/<slug>.csv`).

### 1. `wikidata` — operator QIDs → ships via Wikidata (recommended starting point)

Queries the Wikidata Query Service for all ships whose `operator (P137)` is any of the given entity QIDs (there is no name lookup; you supply the QIDs). `owner (P127)` is ignored, so a ship its owner has chartered to someone else is not listed under the owner. Enriches each ship via the Wikidata API (IMO, MMSI, flag, year built, length, tonnage).

```bash
uv run scrapy crawl wikidata -a qids=Q446750,Q18224 -a operator="Maersk"
```

`-a qids` is required (comma-separated); `-a operator` is only the display name used for the `fleet`/`operator` columns and the CSV name.

**Caveats:**

* Wikidata coverage is incomplete — not every vessel has a Wikidata item, and not every item has IMO/MMSI populated. Treat output as a starting point, not a complete manifest.
* The Wikidata Query Service (WDQS) is rate-limited. The spider is polite (`DOWNLOAD_DELAY`, `AUTOTHROTTLE`, low concurrency, descriptive `User-Agent`) and retries empty SPARQL responses a few times, but heavy/frequent runs may be throttled or return partial data.
* By default only ships currently operated by the given entities are returned (no past `P582` end date, not deprecated, no `P730` retirement or `P576` demolition date); pass `-a current_only=false` to include former ships.
* Wikidata requires `-a qids=<QID,...>`; use `-a pattern` with the other spiders for name-only searches.

**Per-operator spiders:** `wikidata_maersk`, `wikidata_maersk_tankers`, `wikidata_farrell_lines`, `wikidata_alianca`, `wikidata_msc`, `wikidata_cma_cgm`, `wikidata_hapag_lloyd`, `wikidata_one`, `wikidata_evergreen`, `wikidata_hmm`, `wikidata_yang_ming`, `wikidata_zim`, `wikidata_cosco`, `wikidata_oocl`, `wikidata_msc_cruises`, `wikidata_hapag_lloyd_cruises`, `wikidata_aida`, `wikidata_carnival`, `wikidata_stena_line`, `wikidata_dfds`, `wikidata_tallink_silja`, `wikidata_viking_line`, `wikidata_viking_river_cruises`, `wikidata_viking_ocean_cruises`, `wikidata_viking_expeditions`, `wikidata_color_line`, `wikidata_wasaline`, `wikidata_africa_morocco_link`, `wikidata_celebrity_cruises`, `wikidata_po_cruises`, `wikidata_costa`, `wikidata_cunard`, `wikidata_holland_america`, `wikidata_norwegian_cruise_line`, `wikidata_princess_cruises`, `wikidata_royal_caribbean`, `wikidata_mol`, `wikidata_nyk_line`, `wikidata_k_line`, `wikidata_pla_navy`, `wikidata_russian_navy`, `wikidata_us_navy`, `wikidata_us_coast_guard`, `wikidata_lake_carriers`, `wikidata_korean_peoples_navy`, `wikidata_ido`, `wikidata_disney_cruise_line`, `wikidata_asdp_indonesia_ferry`, `wikidata_fjord1`, `wikidata_bc_ferries`, `wikidata_attica_group`, `wikidata_tui_cruises`, `wikidata_svitzer`, `wikidata_boluda_towage`, `wikidata_fairplay_towage`, `wikidata_wan_hai`, `wikidata_x_press_feeders`, `wikidata_pil`, `wikidata_cmb_tech`, `wikidata_navios`, `wikidata_star_bulk`, `wikidata_berge_bulk`, `wikidata_torm`, `wikidata_bahri`, `wikidata_frontline`, `wikidata_nitc`, `wikidata_tidewater`, `wikidata_indian_navy`, `wikidata_royal_thai_navy`, `wikidata_italian_navy`, `wikidata_swedish_navy`, `wikidata_royal_navy`, `wikidata_royal_fleet_auxiliary`, `wikidata_french_navy`, `wikidata_grimaldi_lines`, `wikidata_finnlines`, `wikidata_minoan_lines`, `wikidata_atlantic_container_line`, `wikidata_wallenius_wilhelmsen`, `wikidata_hyundai_glovis`, `wikidata_odfjell`, `wikidata_stolt_tankers`, `wikidata_spliethoff`, `wikidata_royal_wagenborg`, `wikidata_croisieurope` and `wikidata_amawaterways` subclass the generic spider with the operator preset (see `vessel_scraper/spiders/wikidata_operators.py`), so no `-a` arguments are needed:

```bash
uv run scrapy crawl wikidata_maersk
```

To add a fleet, add a subclass there with a unique `name`, `default_operator` (display name) and `default_entity_qids` (the operator QIDs to match: ships whose operator `P137` is any of them); optionally set `require_imo = True` (keep only items with an IMO number; used by the ferry spiders instead of a class filter), `default_instance_of` (class QIDs; keeps only ships that are an instance of one of them or a subclass, e.g. `Q39804` cruise ship, as used by `wikidata_royal_caribbean`), `default_pattern` (ship-name regex) and `default_fleet_slug` (CSV name).

### Name pattern matching (all spiders except Wikidata)

All spiders except Wikidata also accept `-a pattern=<substring>` for case-insensitive substring matching on ship names. This is often more useful than operator lookup since open datasets rarely have complete operator fleets:

```bash
# Find all Royal Caribbean ships (name contains "SEAS")
uv run scrapy crawl seafarerindex -a pattern="SEAS"

# Find all Maersk ships (name contains "MAERSK")
uv run scrapy crawl seafarerindex -a pattern="MAERSK"

# Find tugs in the imwo workboat snapshot
uv run scrapy crawl imwo -a pattern="TUG"

# Combine operator + pattern (AND logic)
uv run scrapy crawl imwo -a operator="NMDC" -a pattern="AL"
uv run scrapy crawl seafarerindex -a operator="Maersk" -a pattern="MAERSK"
```

The pattern is a regular expression (case-insensitive), so you can use `^` and `$` anchors or `|` for alternation:
```bash
# Ships starting with "Queen"
uv run scrapy crawl seafarerindex -a pattern="^Queen"

# Ships named "SEAS" or "SEA"
uv run scrapy crawl seafarerindex -a pattern="SEA(S)?"
```

### 2. `imwo` — open snapshot CSV from imwo.org

Downloads a static vessel registry snapshot from https://imwo.org/vessels/vessels.csv (workboats, port/service vessels, dredgers, etc.) and filters rows whose **Owner or operator** contains the given operator name. This is a one-shot download rather than a live crawl, so it's fast and well suited to bulk fleet lookups.

```bash
uv run scrapy crawl imwo -a operator="NMDC"
uv run scrapy crawl imwo -a operator="Milaha"
uv run scrapy crawl imwo -a pattern="TUG"
```

**Caveat:** The snapshot covers mostly commercial/service/work vessels — it does **not** include cruise fleets such as Royal Caribbean (confirmed: 0 matches for "royal caribbean", "seas", or "cruise" in the snapshot).

### 3. `seafarerindex` — open JSON snapshot from Seafarer Index

Downloads open JSON dumps (CC BY 4.0) from https://seafarerindex.com — a ships dataset plus a companies/operators dataset. Each ship carries `owner_slug` / `manager_slug` referencing a company, so the spider resolves the operator name to a company slug, then filters the ships belonging to that operator. Covers container, cruise, tanker, bulk, ferry, offshore and more.

```bash
uv run scrapy crawl seafarerindex -a operator="Royal Caribbean"
uv run scrapy crawl seafarerindex -a operator="Maersk"
uv run scrapy crawl seafarerindex -a pattern="SEAS"
uv run scrapy crawl seafarerindex -a operator="MSC"
```

**Caveat:** This is a static snapshot (regenerated daily), so it reflects the index at dump time rather than live AIS. Operator coverage depends on what the index has indexed. The ships dataset is capped at 1,000 rows, so large fleets (e.g. Maersk's 900+) will be incomplete. Example company slugs include `royal-caribbean`, `maersk`, `msc`, `cma-cgm`, `hapag-lloyd`, `evergreen`, `cosco`, `carnival-corporation`, `norwegian-cruise-line`.

## Output

`data/<operator-slug>.csv` (`data/wikidata/<operator-slug>.csv` for the wikidata spiders) with one row per vessel:

| Field | Meaning |
|---|---|
| `fleet` / `operator` | operator name the vessel was listed under |
| `ship_name` | vessel name. The wikidata spiders use the current official name (`P1448`, chosen like the flag, preferring English or multilingual), and the item's label when there is none |
| `imo` | IMO ship number |
| `mmsi` | MMSI |
| `flag` | flag name (English name from Wikidata for the wikidata spider; name/ISO3 for seafarerindex) |
| `operator_start` / `operator_end` | year the operator started / stopped operating the vessel, from the `P580` / `P582` qualifiers on its Wikidata operator statement (wikidata spider only; blank if none; `operator_end` blank if any listed period is ongoing) |
| `year_built` | year built / year of build (all spiders); wikidata spider uses inception (`P571`), falling back to service entry (`P729`) |
| `year_out_of_service` | year taken out of service, from Wikidata `P730` service retirement (wikidata spider only; blank if none) |
| `year_demolished` | year demolished / dissolved, from Wikidata `P576` (wikidata spider only; blank if none) |
| `length_overall` | length overall (m) (all spiders) |
| `gross_tonnage` | gross tonnage (all spiders) |
| `deadweight` | deadweight (t) (imwo / seafarerindex spiders) |
| `vessel_type` | ship type (imwo / seafarerindex spiders) |
| `source_url` | source page URL |

Rows are deduplicated within a fleet on IMO and written in ascending IMO order, so re-runs only differ where the data does. Re-running a fleet overwrites its CSV.

`data/` is not gitignored: generated CSVs can be committed when you want to keep a snapshot (only some are currently tracked).

## Adding more sources

Add a new spider under `vessel_scraper/spiders/` (e.g. `marinetraffic.py`) following the same `VesselItem` + `FleetCsvPipeline` contract, then run it with `scrapy crawl <name> -a operator="..."`.
