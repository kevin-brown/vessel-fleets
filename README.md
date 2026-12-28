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

**Per-operator spiders:** these subclass the generic spider with the operator preset (see `vessel_scraper/spiders/wikidata_operators.py`), so no `-a` arguments are needed.

| Operator | Spider | Wikidata items |
|---|---|---|
| Maersk | `wikidata_maersk` | [Q446750](https://www.wikidata.org/wiki/Q446750), [Q18224](https://www.wikidata.org/wiki/Q18224) |
| Maersk Tankers | `wikidata_maersk_tankers` | [Q4164062](https://www.wikidata.org/wiki/Q4164062) |
| Farrell Lines | `wikidata_farrell_lines` | [Q1397107](https://www.wikidata.org/wiki/Q1397107) |
| Aliança | `wikidata_alianca` | [Q1378087](https://www.wikidata.org/wiki/Q1378087) |
| Mediterranean Shipping Company | `wikidata_msc` | [Q869570](https://www.wikidata.org/wiki/Q869570) |
| MSC Cruises | `wikidata_msc_cruises` | [Q663626](https://www.wikidata.org/wiki/Q663626) |
| Royal Caribbean Group | `wikidata_royal_caribbean` | [Q929872](https://www.wikidata.org/wiki/Q929872) |
| Princess Cruises | `wikidata_princess_cruises` | [Q745700](https://www.wikidata.org/wiki/Q745700) |
| Norwegian Cruise Line | `wikidata_norwegian_cruise_line` | [Q130309](https://www.wikidata.org/wiki/Q130309) |
| Cunard | `wikidata_cunard` | [Q730587](https://www.wikidata.org/wiki/Q730587) |
| Celebrity Cruises | `wikidata_celebrity_cruises` | [Q1052823](https://www.wikidata.org/wiki/Q1052823) |
| Holland America Line | `wikidata_holland_america` | [Q1624735](https://www.wikidata.org/wiki/Q1624735) |
| AIDA Cruises | `wikidata_aida` | [Q293469](https://www.wikidata.org/wiki/Q293469) |
| Costa Cruises | `wikidata_costa` | [Q1136349](https://www.wikidata.org/wiki/Q1136349) |
| P&O Cruises | `wikidata_po_cruises` | [Q1759468](https://www.wikidata.org/wiki/Q1759468) |
| Carnival Cruise Line | `wikidata_carnival` | [Q656554](https://www.wikidata.org/wiki/Q656554) |
| Stena Line | `wikidata_stena_line` | [Q833903](https://www.wikidata.org/wiki/Q833903) |
| DFDS | `wikidata_dfds` | [Q1243964](https://www.wikidata.org/wiki/Q1243964), [Q15410089](https://www.wikidata.org/wiki/Q15410089) |
| Tallink Silja | `wikidata_tallink_silja` | [Q1536909](https://www.wikidata.org/wiki/Q1536909), [Q1755621](https://www.wikidata.org/wiki/Q1755621) |
| Viking Line | `wikidata_viking_line` | [Q1544900](https://www.wikidata.org/wiki/Q1544900) |
| Color Line | `wikidata_color_line` | [Q702833](https://www.wikidata.org/wiki/Q702833) |
| Wasaline | `wikidata_wasaline` | [Q65240814](https://www.wikidata.org/wiki/Q65240814), [Q3463109](https://www.wikidata.org/wiki/Q3463109) |
| Africa Morocco Link | `wikidata_africa_morocco_link` | [Q43445487](https://www.wikidata.org/wiki/Q43445487) |
| CMA CGM | `wikidata_cma_cgm` | [Q1023867](https://www.wikidata.org/wiki/Q1023867), [Q466438](https://www.wikidata.org/wiki/Q466438), [Q138792895](https://www.wikidata.org/wiki/Q138792895), [Q143172073](https://www.wikidata.org/wiki/Q143172073), [Q143172355](https://www.wikidata.org/wiki/Q143172355) |
| Hapag-Lloyd | `wikidata_hapag_lloyd` | [Q819094](https://www.wikidata.org/wiki/Q819094) |
| ONE | `wikidata_one` | [Q30642747](https://www.wikidata.org/wiki/Q30642747) |
| Evergreen | `wikidata_evergreen` | [Q706946](https://www.wikidata.org/wiki/Q706946), [Q131882719](https://www.wikidata.org/wiki/Q131882719), [Q1675041](https://www.wikidata.org/wiki/Q1675041) |
| HMM | `wikidata_hmm` | [Q486923](https://www.wikidata.org/wiki/Q486923) |
| Yang Ming | `wikidata_yang_ming` | [Q710318](https://www.wikidata.org/wiki/Q710318) |
| ZIM | `wikidata_zim` | [Q203386](https://www.wikidata.org/wiki/Q203386) |
| COSCO | `wikidata_cosco` | [Q26263180](https://www.wikidata.org/wiki/Q26263180), [Q117286](https://www.wikidata.org/wiki/Q117286), [Q2677734](https://www.wikidata.org/wiki/Q2677734), [Q1013412](https://www.wikidata.org/wiki/Q1013412) |
| OOCL | `wikidata_oocl` | [Q727161](https://www.wikidata.org/wiki/Q727161), [Q142275670](https://www.wikidata.org/wiki/Q142275670) |
| Hapag-Lloyd Cruises | `wikidata_hapag_lloyd_cruises` | [Q1576783](https://www.wikidata.org/wiki/Q1576783) |
| Viking River Cruises | `wikidata_viking_river_cruises` | [Q2524174](https://www.wikidata.org/wiki/Q2524174) |
| Viking Ocean Cruises | `wikidata_viking_ocean_cruises` | [Q17091043](https://www.wikidata.org/wiki/Q17091043) |
| Viking Expeditions | `wikidata_viking_expeditions` | [Q142911514](https://www.wikidata.org/wiki/Q142911514) |
| Mitsui O.S.K. Lines | `wikidata_mol` | [Q1778084](https://www.wikidata.org/wiki/Q1778084) |
| NYK Line | `wikidata_nyk_line` | [Q1478918](https://www.wikidata.org/wiki/Q1478918) |
| K Line | `wikidata_k_line` | [Q425880](https://www.wikidata.org/wiki/Q425880) |
| People's Liberation Army Navy | `wikidata_pla_navy` | [Q755179](https://www.wikidata.org/wiki/Q755179) |
| Russian Navy | `wikidata_russian_navy` | [Q465283](https://www.wikidata.org/wiki/Q465283) |
| United States Navy | `wikidata_us_navy` | [Q11220](https://www.wikidata.org/wiki/Q11220) |
| United States Coast Guard | `wikidata_us_coast_guard` | [Q11224](https://www.wikidata.org/wiki/Q11224) |
| Korean People's Navy | `wikidata_korean_peoples_navy` | [Q1363476](https://www.wikidata.org/wiki/Q1363476) |
| İDO | `wikidata_ido` | [Q2905397](https://www.wikidata.org/wiki/Q2905397) |
| Disney Cruise Line | `wikidata_disney_cruise_line` | [Q420947](https://www.wikidata.org/wiki/Q420947) |
| ASDP Indonesia Ferry | `wikidata_asdp_indonesia_ferry` | [Q97671497](https://www.wikidata.org/wiki/Q97671497) |
| Fjord1 | `wikidata_fjord1` | [Q697074](https://www.wikidata.org/wiki/Q697074) |
| Lake Carriers' Association | `wikidata_lake_carriers` | [Q4745178](https://www.wikidata.org/wiki/Q4745178), [Q110612585](https://www.wikidata.org/wiki/Q110612585), [Q25326998](https://www.wikidata.org/wiki/Q25326998), [Q108619379](https://www.wikidata.org/wiki/Q108619379), [Q85812730](https://www.wikidata.org/wiki/Q85812730), [Q108919209](https://www.wikidata.org/wiki/Q108919209), [Q143114608](https://www.wikidata.org/wiki/Q143114608), [Q143114609](https://www.wikidata.org/wiki/Q143114609), [Q143114610](https://www.wikidata.org/wiki/Q143114610), [Q143114612](https://www.wikidata.org/wiki/Q143114612), [Q143114613](https://www.wikidata.org/wiki/Q143114613), [Q143114614](https://www.wikidata.org/wiki/Q143114614) |
| BC Ferries | `wikidata_bc_ferries` | [Q795723](https://www.wikidata.org/wiki/Q795723) |
| Attica Group | `wikidata_attica_group` | [Q4818342](https://www.wikidata.org/wiki/Q4818342), [Q885881](https://www.wikidata.org/wiki/Q885881), [Q1758918](https://www.wikidata.org/wiki/Q1758918), [Q3129859](https://www.wikidata.org/wiki/Q3129859), [Q295671](https://www.wikidata.org/wiki/Q295671) |
| TUI Cruises | `wikidata_tui_cruises` | [Q325780](https://www.wikidata.org/wiki/Q325780), [Q18636345](https://www.wikidata.org/wiki/Q18636345) |
| Svitzer | `wikidata_svitzer` | [Q10686364](https://www.wikidata.org/wiki/Q10686364) |
| Boluda Towage | `wikidata_boluda_towage` | [Q114508605](https://www.wikidata.org/wiki/Q114508605), [Q113458667](https://www.wikidata.org/wiki/Q113458667), [Q108187167](https://www.wikidata.org/wiki/Q108187167), [Q136311109](https://www.wikidata.org/wiki/Q136311109) |
| Fairplay Towage | `wikidata_fairplay_towage` | [Q1393379](https://www.wikidata.org/wiki/Q1393379) |
| Wan Hai Lines | `wikidata_wan_hai` | [Q2547786](https://www.wikidata.org/wiki/Q2547786) |
| X-Press Feeders | `wikidata_x_press_feeders` | [Q26794611](https://www.wikidata.org/wiki/Q26794611) |
| Pacific International Lines | `wikidata_pil` | [Q1499313](https://www.wikidata.org/wiki/Q1499313) |
| CMB.TECH | `wikidata_cmb_tech` | [Q2188613](https://www.wikidata.org/wiki/Q2188613) |
| Navios Group | `wikidata_navios` | [Q6982488](https://www.wikidata.org/wiki/Q6982488) |
| Star Bulk Carriers | `wikidata_star_bulk` | [Q142381373](https://www.wikidata.org/wiki/Q142381373) |
| Berge Bulk | `wikidata_berge_bulk` | [Q98636449](https://www.wikidata.org/wiki/Q98636449) |
| TORM | `wikidata_torm` | [Q694872](https://www.wikidata.org/wiki/Q694872) |
| Bahri | `wikidata_bahri` | [Q12188930](https://www.wikidata.org/wiki/Q12188930) |
| Frontline | `wikidata_frontline` | [Q529157](https://www.wikidata.org/wiki/Q529157) |
| National Iranian Tanker Company | `wikidata_nitc` | [Q6973855](https://www.wikidata.org/wiki/Q6973855) |
| Tidewater | `wikidata_tidewater` | [Q7800873](https://www.wikidata.org/wiki/Q7800873), [Q30338699](https://www.wikidata.org/wiki/Q30338699) |
| Indian Navy | `wikidata_indian_navy` | [Q356359](https://www.wikidata.org/wiki/Q356359) |
| Royal Thai Navy | `wikidata_royal_thai_navy` | [Q2427907](https://www.wikidata.org/wiki/Q2427907) |
| Italian Navy | `wikidata_italian_navy` | [Q833040](https://www.wikidata.org/wiki/Q833040) |
| Swedish Navy | `wikidata_swedish_navy` | [Q1141396](https://www.wikidata.org/wiki/Q1141396) |
| Royal Navy | `wikidata_royal_navy` | [Q172771](https://www.wikidata.org/wiki/Q172771) |
| Royal Fleet Auxiliary | `wikidata_royal_fleet_auxiliary` | [Q1508488](https://www.wikidata.org/wiki/Q1508488) |
| French Navy | `wikidata_french_navy` | [Q217406](https://www.wikidata.org/wiki/Q217406) |
| Grimaldi Lines | `wikidata_grimaldi_lines` | [Q1546804](https://www.wikidata.org/wiki/Q1546804), [Q1057367](https://www.wikidata.org/wiki/Q1057367) |
| Finnlines | `wikidata_finnlines` | [Q1418246](https://www.wikidata.org/wiki/Q1418246) |
| Minoan Lines | `wikidata_minoan_lines` | [Q1759533](https://www.wikidata.org/wiki/Q1759533) |
| Atlantic Container Line | `wikidata_atlantic_container_line` | [Q756363](https://www.wikidata.org/wiki/Q756363) |
| Wallenius Wilhelmsen | `wikidata_wallenius_wilhelmsen` | [Q2090767](https://www.wikidata.org/wiki/Q2090767), [Q96414217](https://www.wikidata.org/wiki/Q96414217), [Q944620](https://www.wikidata.org/wiki/Q944620), [Q947372](https://www.wikidata.org/wiki/Q947372), [Q43453233](https://www.wikidata.org/wiki/Q43453233) |
| Hyundai Glovis | `wikidata_hyundai_glovis` | [Q5962598](https://www.wikidata.org/wiki/Q5962598) |
| Odfjell | `wikidata_odfjell` | [Q1060378](https://www.wikidata.org/wiki/Q1060378) |
| Stolt Tankers | `wikidata_stolt_tankers` | [Q3179970](https://www.wikidata.org/wiki/Q3179970) |
| Spliethoff | `wikidata_spliethoff` | [Q2147316](https://www.wikidata.org/wiki/Q2147316) |
| Royal Wagenborg | `wikidata_royal_wagenborg` | [Q1614910](https://www.wikidata.org/wiki/Q1614910) |
| CroisiEurope | `wikidata_croisieurope` | [Q1147111](https://www.wikidata.org/wiki/Q1147111) |
| AmaWaterways | `wikidata_amawaterways` | [Q4738966](https://www.wikidata.org/wiki/Q4738966) |

Run one by its spider name:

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
