# vessel-fleets

Builds a list of vessels (name, IMO, MMSI and related details) for given vessel operators from Wikidata, writing **one CSV per fleet** into `data/wikidata`.

Uses [uv](https://github.com/astral-sh/uv) for Python package management.

## Setup

```bash
uv sync
```

## Usage

```bash
uv run fleets pull maersk zim
```

Each pull prints the ships it added, removed (with the reason) and renamed, and how many values changed.

| Option | Does |
|---|---|
| `--all` | pulls every fleet |
| `--dry-run` | shows the changes without writing them |
| `--include-former` | also lists ships the operator no longer runs |

`uv run fleets list` lists the fleets.

A ship is listed when its current `operator (P137)` is one of the fleet's Wikidata items. `owner (P127)` is ignored, so a ship its owner has chartered to someone else is not listed under the owner. Ships are left out once the operator statement has ended (`P582`) or is deprecated, or the ship has a retirement (`P730`) or demolition (`P576`) date, or a ship breaking event (`P793`) with no later event. Future ships are left out too: those classed as a watercraft project or proposed entity with no completion, commissioning or service entry yet, and those with a build, service entry or operator start date still to come.

**How it works:** one query to the Wikidata Query Service finds the candidates, and the Wikidata API supplies the details. Items are cached in `.cache/wikidata.sqlite` and only downloaded again after an edit, so the first pull of a large navy takes minutes and later ones are much quicker. Deleting the cache is safe. If Wikidata cannot be read, the CSV is left as it was.

**Caveats:**

* Wikidata coverage is incomplete — not every vessel has a Wikidata item, and not every item has IMO/MMSI populated. Treat output as a starting point, not a complete manifest.
* The query service can lag behind recent edits. A pull warns when it is 5 minutes or more behind.
* The Wikidata API allows [200 calls a minute](https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits) (10,000 ships) to a client whose User-Agent gives contact details. If you fork this, change `USER_AGENT` in `vessel_fleets/wikidata.py`. The tool waits when it reaches the limit.

## Fleets

| Operator | Fleet | Wikidata items |
|---|---|---|
| Maersk | `maersk` | [Q446750](https://www.wikidata.org/wiki/Q446750), [Q18224](https://www.wikidata.org/wiki/Q18224) |
| Maersk Tankers | `maersk_tankers` | [Q4164062](https://www.wikidata.org/wiki/Q4164062) |
| Farrell Lines | `farrell_lines` | [Q1397107](https://www.wikidata.org/wiki/Q1397107) |
| Aliança | `alianca` | [Q1378087](https://www.wikidata.org/wiki/Q1378087) |
| Mediterranean Shipping Company | `msc` | [Q869570](https://www.wikidata.org/wiki/Q869570) |
| MSC Cruises | `msc_cruises` | [Q663626](https://www.wikidata.org/wiki/Q663626) |
| Royal Caribbean Group | `royal_caribbean` | [Q929872](https://www.wikidata.org/wiki/Q929872) |
| Princess Cruises | `princess_cruises` | [Q745700](https://www.wikidata.org/wiki/Q745700) |
| Norwegian Cruise Line | `norwegian_cruise_line` | [Q130309](https://www.wikidata.org/wiki/Q130309) |
| Cunard | `cunard` | [Q730587](https://www.wikidata.org/wiki/Q730587) |
| Celebrity Cruises | `celebrity_cruises` | [Q1052823](https://www.wikidata.org/wiki/Q1052823) |
| Holland America Line | `holland_america` | [Q1624735](https://www.wikidata.org/wiki/Q1624735) |
| AIDA Cruises | `aida` | [Q293469](https://www.wikidata.org/wiki/Q293469) |
| Costa Cruises | `costa` | [Q1136349](https://www.wikidata.org/wiki/Q1136349) |
| P&O Cruises | `po_cruises` | [Q1759468](https://www.wikidata.org/wiki/Q1759468) |
| Carnival Cruise Line | `carnival` | [Q656554](https://www.wikidata.org/wiki/Q656554) |
| Stena Line | `stena_line` | [Q833903](https://www.wikidata.org/wiki/Q833903) |
| DFDS | `dfds` | [Q1243964](https://www.wikidata.org/wiki/Q1243964), [Q15410089](https://www.wikidata.org/wiki/Q15410089) |
| Tallink Silja | `tallink_silja` | [Q1536909](https://www.wikidata.org/wiki/Q1536909), [Q1755621](https://www.wikidata.org/wiki/Q1755621) |
| Viking Line | `viking_line` | [Q1544900](https://www.wikidata.org/wiki/Q1544900) |
| Color Line | `color_line` | [Q702833](https://www.wikidata.org/wiki/Q702833) |
| Wasaline | `wasaline` | [Q65240814](https://www.wikidata.org/wiki/Q65240814), [Q3463109](https://www.wikidata.org/wiki/Q3463109) |
| Africa Morocco Link | `africa_morocco_link` | [Q43445487](https://www.wikidata.org/wiki/Q43445487) |
| CMA CGM | `cma_cgm` | [Q1023867](https://www.wikidata.org/wiki/Q1023867), [Q466438](https://www.wikidata.org/wiki/Q466438), [Q138792895](https://www.wikidata.org/wiki/Q138792895), [Q143172073](https://www.wikidata.org/wiki/Q143172073), [Q143172355](https://www.wikidata.org/wiki/Q143172355) |
| Hapag-Lloyd | `hapag_lloyd` | [Q819094](https://www.wikidata.org/wiki/Q819094) |
| ONE | `one` | [Q30642747](https://www.wikidata.org/wiki/Q30642747) |
| Evergreen | `evergreen` | [Q706946](https://www.wikidata.org/wiki/Q706946), [Q131882719](https://www.wikidata.org/wiki/Q131882719), [Q1675041](https://www.wikidata.org/wiki/Q1675041) |
| HMM | `hmm` | [Q486923](https://www.wikidata.org/wiki/Q486923) |
| Yang Ming | `yang_ming` | [Q710318](https://www.wikidata.org/wiki/Q710318) |
| ZIM | `zim` | [Q203386](https://www.wikidata.org/wiki/Q203386) |
| COSCO | `cosco` | [Q26263180](https://www.wikidata.org/wiki/Q26263180), [Q117286](https://www.wikidata.org/wiki/Q117286), [Q2677734](https://www.wikidata.org/wiki/Q2677734), [Q1013412](https://www.wikidata.org/wiki/Q1013412) |
| OOCL | `oocl` | [Q727161](https://www.wikidata.org/wiki/Q727161), [Q142275670](https://www.wikidata.org/wiki/Q142275670) |
| Hapag-Lloyd Cruises | `hapag_lloyd_cruises` | [Q1576783](https://www.wikidata.org/wiki/Q1576783) |
| Viking River Cruises | `viking_river_cruises` | [Q2524174](https://www.wikidata.org/wiki/Q2524174) |
| Viking Ocean Cruises | `viking_ocean_cruises` | [Q17091043](https://www.wikidata.org/wiki/Q17091043) |
| Viking Expeditions | `viking_expeditions` | [Q142911514](https://www.wikidata.org/wiki/Q142911514) |
| Mitsui O.S.K. Lines | `mol` | [Q1778084](https://www.wikidata.org/wiki/Q1778084) |
| NYK Line | `nyk_line` | [Q1478918](https://www.wikidata.org/wiki/Q1478918) |
| K Line | `k_line` | [Q425880](https://www.wikidata.org/wiki/Q425880) |
| People's Liberation Army Navy | `pla_navy` | [Q755179](https://www.wikidata.org/wiki/Q755179) |
| Russian Navy | `russian_navy` | [Q465283](https://www.wikidata.org/wiki/Q465283) |
| United States Navy | `us_navy` | [Q11220](https://www.wikidata.org/wiki/Q11220) |
| Military Sealift Command | `military_sealift_command` | [Q333386](https://www.wikidata.org/wiki/Q333386) |
| United States Coast Guard | `us_coast_guard` | [Q11224](https://www.wikidata.org/wiki/Q11224) |
| Korean People's Navy | `korean_peoples_navy` | [Q1363476](https://www.wikidata.org/wiki/Q1363476) |
| İDO | `ido` | [Q2905397](https://www.wikidata.org/wiki/Q2905397) |
| Disney Cruise Line | `disney_cruise_line` | [Q420947](https://www.wikidata.org/wiki/Q420947) |
| ASDP Indonesia Ferry | `asdp_indonesia_ferry` | [Q97671497](https://www.wikidata.org/wiki/Q97671497) |
| Fjord1 | `fjord1` | [Q697074](https://www.wikidata.org/wiki/Q697074) |
| Lake Carriers' Association | `lake_carriers` | [Q4745178](https://www.wikidata.org/wiki/Q4745178), [Q110612585](https://www.wikidata.org/wiki/Q110612585), [Q25326998](https://www.wikidata.org/wiki/Q25326998), [Q108619379](https://www.wikidata.org/wiki/Q108619379), [Q85812730](https://www.wikidata.org/wiki/Q85812730), [Q108919209](https://www.wikidata.org/wiki/Q108919209), [Q143114608](https://www.wikidata.org/wiki/Q143114608), [Q143114609](https://www.wikidata.org/wiki/Q143114609), [Q143114610](https://www.wikidata.org/wiki/Q143114610), [Q143114612](https://www.wikidata.org/wiki/Q143114612), [Q143114613](https://www.wikidata.org/wiki/Q143114613), [Q143114614](https://www.wikidata.org/wiki/Q143114614) |
| BC Ferries | `bc_ferries` | [Q795723](https://www.wikidata.org/wiki/Q795723) |
| Attica Group | `attica_group` | [Q4818342](https://www.wikidata.org/wiki/Q4818342), [Q885881](https://www.wikidata.org/wiki/Q885881), [Q1758918](https://www.wikidata.org/wiki/Q1758918), [Q3129859](https://www.wikidata.org/wiki/Q3129859), [Q295671](https://www.wikidata.org/wiki/Q295671) |
| TUI Cruises | `tui_cruises` | [Q325780](https://www.wikidata.org/wiki/Q325780), [Q18636345](https://www.wikidata.org/wiki/Q18636345) |
| Svitzer | `svitzer` | [Q10686364](https://www.wikidata.org/wiki/Q10686364) |
| Boluda Towage | `boluda_towage` | [Q108187167](https://www.wikidata.org/wiki/Q108187167), [Q113458667](https://www.wikidata.org/wiki/Q113458667), [Q114508605](https://www.wikidata.org/wiki/Q114508605) |
| Fairplay Towage | `fairplay_towage` | [Q1393379](https://www.wikidata.org/wiki/Q1393379) |
| Wan Hai Lines | `wan_hai` | [Q2547786](https://www.wikidata.org/wiki/Q2547786) |
| X-Press Feeders | `x_press_feeders` | [Q26794611](https://www.wikidata.org/wiki/Q26794611) |
| Pacific International Lines | `pil` | [Q1499313](https://www.wikidata.org/wiki/Q1499313) |
| CMB.TECH | `cmb_tech` | [Q2188613](https://www.wikidata.org/wiki/Q2188613) |
| Navios Group | `navios` | [Q6982488](https://www.wikidata.org/wiki/Q6982488) |
| Star Bulk Carriers | `star_bulk` | [Q142381373](https://www.wikidata.org/wiki/Q142381373) |
| Berge Bulk | `berge_bulk` | [Q98636449](https://www.wikidata.org/wiki/Q98636449) |
| TORM | `torm` | [Q694872](https://www.wikidata.org/wiki/Q694872) |
| Bahri | `bahri` | [Q12188930](https://www.wikidata.org/wiki/Q12188930) |
| Frontline | `frontline` | [Q529157](https://www.wikidata.org/wiki/Q529157) |
| National Iranian Tanker Company | `nitc` | [Q6973855](https://www.wikidata.org/wiki/Q6973855) |
| Tidewater | `tidewater` | [Q7800873](https://www.wikidata.org/wiki/Q7800873), [Q30338699](https://www.wikidata.org/wiki/Q30338699) |
| Indian Navy | `indian_navy` | [Q356359](https://www.wikidata.org/wiki/Q356359) |
| Royal Thai Navy | `royal_thai_navy` | [Q2427907](https://www.wikidata.org/wiki/Q2427907) |
| Italian Navy | `italian_navy` | [Q833040](https://www.wikidata.org/wiki/Q833040) |
| Swedish Navy | `swedish_navy` | [Q1141396](https://www.wikidata.org/wiki/Q1141396) |
| Royal Navy | `royal_navy` | [Q172771](https://www.wikidata.org/wiki/Q172771) |
| Royal Fleet Auxiliary | `royal_fleet_auxiliary` | [Q1508488](https://www.wikidata.org/wiki/Q1508488) |
| French Navy | `french_navy` | [Q217406](https://www.wikidata.org/wiki/Q217406) |
| Grimaldi Lines | `grimaldi_lines` | [Q1546804](https://www.wikidata.org/wiki/Q1546804), [Q1057367](https://www.wikidata.org/wiki/Q1057367) |
| Finnlines | `finnlines` | [Q1418246](https://www.wikidata.org/wiki/Q1418246) |
| Minoan Lines | `minoan_lines` | [Q1759533](https://www.wikidata.org/wiki/Q1759533) |
| Brittany Ferries | `brittany_ferries` | [Q2925773](https://www.wikidata.org/wiki/Q2925773) |
| Irish Ferries | `irish_ferries` | [Q997355](https://www.wikidata.org/wiki/Q997355) |
| Atlantic Container Line | `atlantic_container_line` | [Q756363](https://www.wikidata.org/wiki/Q756363) |
| Wallenius Wilhelmsen | `wallenius_wilhelmsen` | [Q2090767](https://www.wikidata.org/wiki/Q2090767), [Q96414217](https://www.wikidata.org/wiki/Q96414217), [Q944620](https://www.wikidata.org/wiki/Q944620), [Q947372](https://www.wikidata.org/wiki/Q947372), [Q43453233](https://www.wikidata.org/wiki/Q43453233) |
| Hyundai Glovis | `hyundai_glovis` | [Q5962598](https://www.wikidata.org/wiki/Q5962598) |
| Odfjell | `odfjell` | [Q1060378](https://www.wikidata.org/wiki/Q1060378) |
| Stolt Tankers | `stolt_tankers` | [Q3179970](https://www.wikidata.org/wiki/Q3179970) |
| Spliethoff | `spliethoff` | [Q2147316](https://www.wikidata.org/wiki/Q2147316) |
| Royal Wagenborg | `royal_wagenborg` | [Q1614910](https://www.wikidata.org/wiki/Q1614910) |
| CroisiEurope | `croisieurope` | [Q1147111](https://www.wikidata.org/wiki/Q1147111) |
| AmaWaterways | `amawaterways` | [Q4738966](https://www.wikidata.org/wiki/Q4738966) |

To add a fleet, add a table to [`vessel_fleets/fleets.toml`](vessel_fleets/fleets.toml), which explains the settings, and a row here.

## Output

`data/wikidata/<operator-slug>.csv` with one row per vessel:

| Field | Meaning |
|---|---|
| `fleet` | name of the fleet, the same on every row |
| `operator` | English name of the ship's operator (`P137`) on Wikidata. Only the fleet's own items count; with several, it is chosen like the flag |
| `ship_name` | vessel name: the current official name (`P1448`, chosen like the flag, preferring English or multilingual), or the item's label when there is none |
| `imo` | IMO ship number |
| `mmsi` | MMSI |
| `flag` | flag name (English name from Wikidata) |
| `operator_start` / `operator_end` | year the operator started / stopped operating the vessel, from the `P580` / `P582` qualifiers on its Wikidata operator statement (blank if none; `operator_end` blank if any listed period is ongoing) |
| `year_built` | year built / year of build: the ship completed event, else inception (`P571`), else service entry (`P729`) |
| `year_out_of_service` | year taken out of service, from Wikidata `P730` service retirement (blank if none) |
| `year_demolished` | year demolished / dissolved, from Wikidata `P576` (blank if none) |
| `length_overall` | length overall (m) |
| `gross_tonnage` | gross tonnage |
| `deadweight` | deadweight (t) |
| `vessel_type` | ship type (not filled) |
| `source_url` | source page URL |

Rows are deduplicated within a fleet on IMO and written in ascending IMO order, so re-runs only differ where the data does. Pulling a fleet again replaces its CSV.

`data/` is not gitignored: generated CSVs can be committed when you want to keep a snapshot (only some are currently tracked).
