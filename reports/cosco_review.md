# COSCO container fleet review (2026-12-25)

## Where it stands
- Batches [91464](https://qs-dev.toolforge.org/batch/91464/) and [92331](https://qs-dev.toolforge.org/batch/92331/) ran. In 92331, 877 of 889 lines verified; the other 12 are below.
- `data/wikidata/cosco.csv` (pulled from `main` after 92331) lists 211 ships. COSCO SHIPPING Lines reported 466 at the end of October 2026.
- `next_quickstatements.txt` holds a **23-line cleanup** followed by five more UK-flagged ships (26 lines). It has not been run. A unit mistake of mine (`U199`) in 92331 added a second copy of the gross tonnage on 12 ships. The cleanup removes those copies and puts the reference on the original figure.
- COSCO Hellas and Yantian I are flagged Malta but still carry Greek MMSI numbers (241459000 and 240499000). ITU should have the new ones.

## Gaps
- **Charters.** Seaspan's page still names COSCO as charterer, but ITU has Seaspan names for Harmony, Hope, Glory, Development and Pride. Their operator is not changed.
- **Full City (IMO 9073672)** is still listed under COSCO on Wikidata. GISIS (your screenshots) shows it as RISING EAGLE since 2011-11, status Broken Up from 2025-09-25, with registered owner Fleet Management Inc (Marshall Islands) since 1995. GISIS lists no COSCO company for this ship. Nothing is changed yet.
- **Old names on COSCO Boston, America and Africa** carry two start or end dates on one statement. This predates the review and there is no source for the correct periods.
- Four ships still have an older China Ocean Shipping or China Shipping Container Lines operator statement open.
- Earlier flags and start dates need Equasis histories.

## Open questions
Equasis ship folder screenshots (name, flag and company history), when convenient:

| IMO | Ship | Why |
|---|---|---|
| 9472139 | Cosco / Seaspan Development | Seaspan lists COSCO as charterer; Wikidata says Maersk |
| 9466245 | Cosco / Seaspan Glory | Same |
| 9472153 | Cosco / Seaspan Pride | Same |
| 9472177 | Seaspan Harmony | Is COSCO still the charterer? |
| 9472165 | Seaspan Hope | Same |
| 9073672 | Full City / Rising Eagle | GISIS shows it broken up on 2025-09-25 and lists no COSCO company. When did COSCO stop operating it? |
| 9300300 | Tian Xiang He | CCS gives this name; Wikidata still says Cosco Xiamen. When was it renamed? |
| 9302554 | Fan Ya Ning De | CCS gives this name; Wikidata still says SCT Chile. When was it renamed? |
| 9290529 | Fan Ya Shang Hai | GISIS confirms IMO 9290529 and the name FAN YA SHANGHAI, in service, owner PanAsia Shipping Co Ltd since 2017-11-24. Still not in the IACS file |

## Charter sources
About 280 of the company's 466 ships are not on its public list, mostly charters.

| Source | What it gives | Result |
|---|---|---|
| [Costamare fleet list](https://www.costamare.com/fleet/containership-fleet-list), as of 27 October 2026 | Charterer and expiry per ship | 10 ships in service, all added to the batch. Its newbuilds for COSCO are not delivered |
| [Seaspan fleet page](https://www.seaspancorp.com/operating-fleet/) | Charterer per ship | 16 ships, already covered. See open questions |
| [COSCO SHIPPING Development results, 2016](https://www1.hkexnews.hk/listedco/listconews/sehk/2017/0330/ltn201703301415.pdf) | It leases its vessels to COSCO SHIPPING Holdings on time charter | No ship names. It owned 74 container ships then. Press reports say they are bareboat chartered to COSCO SHIPPING Lines |
| [Global Ship Lease](https://www.globalshiplease.com) | Its quarterly results list charterers | **You:** its fleet page and GlobeNewswire refused my requests. Send the fleet table from the latest results. A search result shows Ian H chartered to COSCO until late 2027 |
| [Container News](https://container-news.com/cosco-extends-74-vessel-hire-on-bareboat-terms/) | Reporting on the 74-ship bareboat | **You:** the site blocked me |
| SEC filings (Danaos, Global Ship Lease and others) | Annual fleet tables | **You:** SEC refuses automated requests |
| Danaos, Euroseas, Navios Partners, MPC Container Ships, SFL fleet pages | Fleet lists | No COSCO charterer shown. Danaos does not list charterers per ship |

Costamare writes "COSCO" without naming the subsidiary. I have taken it to mean COSCO SHIPPING Lines, as with Seaspan. The charters' start dates are not given.

The renamed and reflagged Costamare ships may still carry old MMSI numbers on Wikidata. ITU can give the new ones.

## Found in EU MRV data
A search of the 2024 and 2025 emissions reports for COSCO companies and ship names found three ships that were in neither the CSV nor the batch.

| IMO | Ship | Company in MRV |
|---|---|---|
| 9246396 | COSCO Antwerp | COSCO Shipholdings (UK) |
| 9221097 | COSCO Shanghai | COSCO Shipholdings (UK) |
| 9307231 | Xin Shanghai | Shanghai Ocean Shipping |

**Judgement call:** MRV names the company responsible for emissions reporting, not the operator. I took COSCO SHIPPING Lines as operator from that and the ships' names. Xin Shanghai's GT is 108,612 at CCS and 108,069 on Wikidata; it was left.

MRV cannot close the gap to the company's 466 ships: it covers only ships calling in Europe and does not name charterers.

## CCS operator search and IACS name search
- **CCS register:** all but one of the 142 container ships operated by Shanghai Ocean Shipping were already in the fleet file. The exception is Tian Xiang He, in the open questions. Other COSCO operator names added nothing for COSCO SHIPPING Lines: the new ships belong to COSCO SHIPPING Bulk (2) and Specialized Carriers (14, multipurpose).
- **IACS names, added:** COSCO Felixstowe, Hamburg, Hong Kong, Rotterdam and Singapore. **Judgement call:** Lloyd's shows them UK-flagged with owner COSCO Shipholdings UK; that and the names are all that says COSCO SHIPPING Lines operates them.
- **IACS names, candidates not added:**

| IMO | Ship | What is known |
|---|---|---|
| 9286011 | CSCL Africa | Current name in the IACS file (ABS). Operator not checked |
| 9314258 | CSCL Long Beach | Same |
| 9314234 | CSCL Zeebrugge | Same |

CSCL Brisbane, Lima, Montevideo and Sydney are now Seaspan names, with no charterer established. COSCO Fuzhou and COSCO Yingkou are DNV-classed and were not found in DNV's search.

## Other sources tried (27 December)
No new COSCO SHIPPING Lines ship came out of these.

| Source | Result |
|---|---|
| Lloyd's and DNV name searches (COSCO, CSCL, XIN) | Nothing that was not already listed |
| US Coast Guard name search (COSCO, CSCL) | Mostly old names. The ships have since been renamed or sold, or are already listed here |
| [COSCO booking vessel lookup](https://elines.coscoshipping.com/ebusiness/sailingSchedule/searchByVesselName) | Includes old names and partners' ships, so it cannot show who operates a ship. Nothing new |
| [Tokyo MOU](https://apcis.tmou.org) | Needs a CAPTCHA, so you would have to search it |
| [Paris MOU](https://parismou.org/inspection-database/inspection-search) | Has an anti-bot check, so you would have to search it |

ITU MARS accepts IMO numbers. The 27 December attempt stopped at ship 136 of 210 when ITU began refusing automated requests with HTTP 403. On 2 January the full run completed with no refusals: all 210 ships were searched by IMO, 10 seconds apart, and ITU found 128 of them (see `reports/registers/cosco_itu_mars.csv`). The earlier note that ITU records carry no IMO number was wrong.

## Register lookups (CSV files)
All 210 ships are in `reports/registers/`. Each file has one row per ship and, where it was looked up, a `lookup_status` column.

| File | Rows | Found | Notes |
|---|---|---|---|
| `cosco_iacs.csv` | 314 (210 ships) | all | From the IACS compressed file. One row per class society per ship, with survey dates and status. Some ships have more than one class society |
| `cosco_ccs.csv` | 160 | 160 | Full particulars from the CCS register (owner, operator, flag, dimensions, builder) |
| `cosco_dnv.csv` | 45 | 35 | Full particulars from the DNV register. The 10 not found are listed in the file |
| `cosco_lloyds_register.csv` | 28 | 28 | Summary only (class status, owner, build date, flag). Lloyd's does not publish more |
| `cosco_itu_mars.csv` | 211 | 128 of 210 by IMO | ITU MARS search by IMO for all 210 ships, with the search row and every detail field for each hit. The last row is a name search for XIN China, which found nothing. Also keeps ITU's update date for each record |
| `cosco_vesselfinder.csv` | 211 | 210 of 210 | VesselFinder details page by IMO for all 210 ships, with the AIS capture date ("Position Received") and the vessel's history. Owner and builder are hidden on the free page, so those fields are blank |
| `cosco_gisis.csv` | 2 | 2 | IMO GISIS public ship particulars, from screenshots you supplied. Gives status, flag and owner history and the registered owner's IMO company number. Not a class register |
| `cosco_abs.csv` | 19 | 19 | ABS Record requires accepting its terms of use, so it was not searched directly. Details from screenshots for all 19 ships |

The register records have no owner information beyond the register's own; the owner and operator columns show what each register holds, not a verified operator.

## USCG and EU MRV lookups (CSV files)
Searched all 210 ships. Files are in `reports/registers/`.

| File | Rows | Coverage | Notes |
|---|---|---|---|
| `cosco_uscg_psix.csv` | 211 | 168 ships matched, 42 with no record | One row per USCG vessel record with flag, status, newest certificate date and certificate types. IMO 9310056 matches two records |
| `cosco_uscg_documents.csv` | 3,756 | 156 ships | Every certificate on each USCG record |
| `cosco_uscg_tonnage.csv` | 602 | 157 ships | Tonnage records from USCG |
| `cosco_uscg_dimensions.csv` | 626 | 157 ships | Dimension records from USCG |
| `cosco_eu_mrv.csv` | 112 | 64 ships (52 in 2024, 60 in 2025) | All EU MRV columns for COSCO ships in the 2024 and 2025 reporting periods, including both company-name columns |

**Caution on USCG:** PSIX keeps old records. Of the 168 matched ships, 54 have a certificate issued since 2024 and 85 have a newest certificate from before 2020. Many matches are under former names (for example Areopolis shows as E.R. LUBECK), so a USCG match shows a ship was once in US waters, not that it is current.

## Batch 95853: result and correction
Batch 95853 ran to 49 of 49 with no errors, and `fleet.py verify` reported all 49 lines on Wikidata. A direct check found that is wrong for the 23-line cleanup:
- Each of the 12 items has **no unitless tonnage statement** now. The 12 original unitless statements were removed, and the unit-Q199 copies remain. Q199 is Wikidata's "1" unit.
- The 11 re-add lines did not create unitless statements. The removal GUIDs in the batch were the unitless originals, so my earlier GUID mapping was backwards.
- `fleet.py verify` and `preview` match quantities without checking the unit, which is why they passed these lines.

A corrective file is in `reports/next_quickstatements.txt` (24 lines, not yet run): 12 unitless additions, one for Q104378072 from its existing CCS reference, then removal of the 12 unit-Q199 statements by their current GUIDs. Lint passes with no errors. The preview wrongly flags the 12 additions as already present, because of the unit-blind check.

## Wikidata status of every covered ship

Covers all 210 ships in `data/wikidata/cosco.csv`, as pulled from `main` on 1 January 2027. **Missing** means Wikidata has no statement for the property. **Unsourced** means it has one or more values, none with a reference. Ended statements and deprecated ranks are counted as present.

Property numbers are in brackets after each name: operator P137, flag P8047, MMSI P587, call sign P2317, yard no. P617, builder P176, GT P1093, DWT P4519, TEU P1083, length P2043, beam P2049, speed P2052, port P532, official name P1448, service date P729, owner P127, class P31.

| Ship | IMO | Wikidata | Missing | Unsourced | Sources checked that have the ship | Sources checked that do not have the ship |
|---|---|---|---|---|---|---|
| Areopolis | 9222467 | [Q84265910](https://www.wikidata.org/wiki/Q84265910) | MMSI (P587), TEU (P1083), speed (P2052), owner (P127) | call sign (P2317), yard no. (P617), builder (P176), GT (P1093), DWT (P4519), length (P2043), beam (P2049), port (P532), service date (P729), class (P31) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| Beijing | 9308508 | [Q5173862](https://www.wikidata.org/wiki/Q5173862) | TEU (P1083), speed (P2052), owner (P127) | call sign (P2317), builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024 | — |
| Caiyunhe | 9228758 | [Q117023107](https://www.wikidata.org/wiki/Q117023107) | port (P532), owner (P127) | MMSI (P587), yard no. (P617), builder (P176), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Aden | 9484003 | [Q84262595](https://www.wikidata.org/wiki/Q84262595) | owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Africa | 9345439 | [Q52376217](https://www.wikidata.org/wiki/Q52376217) | yard no. (P617), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO America | 9345427 | [Q52376205](https://www.wikidata.org/wiki/Q52376205) | yard no. (P617), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Antwerp | 9246396 | [Q83575554](https://www.wikidata.org/wiki/Q83575554) | MMSI (P587), yard no. (P617), builder (P176), DWT (P4519), TEU (P1083), beam (P2049), speed (P2052), owner (P127) | call sign (P2317), GT (P1093), length (P2043), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Aqaba | 9518359 | [Q117025580](https://www.wikidata.org/wiki/Q117025580) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Ashdod | 9518335 | [Q117025578](https://www.wikidata.org/wiki/Q117025578) | yard no. (P617), owner (P127) | builder (P176), service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Asia | 9345403 | [Q105765296](https://www.wikidata.org/wiki/Q105765296) | yard no. (P617), builder (P176), port (P532), owner (P127) | DWT (P4519), length (P2043), beam (P2049), service date (P729) | IACS, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Auckland | 9484261 | [Q84262597](https://www.wikidata.org/wiki/Q84262597) | owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Belgium | 9516404 | [Q52379880](https://www.wikidata.org/wiki/Q52379880) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX | EU MRV 2024/2025 |
| COSCO Boston | 9335173 | [Q52375920](https://www.wikidata.org/wiki/Q52375920) | owner (P127) | builder (P176), length (P2043), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Colombo | 9484285 | [Q84262602](https://www.wikidata.org/wiki/Q84262602) | owner (P127) | beam (P2049), port (P532), service date (P729), class (P31) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Denmark | 9516478 | [Q83490957](https://www.wikidata.org/wiki/Q83490957) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Durban | 9484297 | [Q84262603](https://www.wikidata.org/wiki/Q84262603) | owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| Cosco England | 9516428 | [Q52379894](https://www.wikidata.org/wiki/Q52379894) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Europe | 9345415 | [Q83570198](https://www.wikidata.org/wiki/Q83570198) | yard no. (P617), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Excellence | 9472189 | [Q52379533](https://www.wikidata.org/wiki/Q52379533) | TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, USCG PSIX, EU MRV 2025 | — |
| COSCO Faith | 9472141 | [Q52379517](https://www.wikidata.org/wiki/Q52379517) | yard no. (P617), TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, USCG PSIX, EU MRV 2024 | — |
| Cosco Fortune | 9472127 | [Q52379507](https://www.wikidata.org/wiki/Q52379507) | TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, USCG PSIX, EU MRV 2025 | — |
| COSCO Fos | 9484302 | [Q84262605](https://www.wikidata.org/wiki/Q84262605) | owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| Cosco France | 9516416 | [Q52379888](https://www.wikidata.org/wiki/Q52379888) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2025 | — |
| COSCO Genoa | 9484326 | [Q84262606](https://www.wikidata.org/wiki/Q84262606) | owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Haifa | 9484338 | [Q83640150](https://www.wikidata.org/wiki/Q83640150) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Hellas | 9308510 | [Q5173864](https://www.wikidata.org/wiki/Q5173864) | TEU (P1083), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Houston | 9484273 | [Q84262599](https://www.wikidata.org/wiki/Q84262599) | owner (P127) | DWT (P4519), beam (P2049), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| Cosco Indonesia | 9448786 | [Q83632160](https://www.wikidata.org/wiki/Q83632160) | yard no. (P617), DWT (P4519), TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025 | DNV register |
| COSCO Istanbul | 9484340 | [Q105769277](https://www.wikidata.org/wiki/Q105769277) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Italy | 9516454 | [Q52379900](https://www.wikidata.org/wiki/Q52379900) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX | EU MRV 2024/2025 |
| COSCO Izmir | 9484508 | [Q105769285](https://www.wikidata.org/wiki/Q105769285) | owner (P127) | yard no. (P617), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Cosco Japan | 9448748 | [Q83631971](https://www.wikidata.org/wiki/Q83631971) | TEU (P1083), speed (P2052), owner (P127) | builder (P176), beam (P2049), service date (P729) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025 | DNV register |
| COSCO Jeddah | 9484352 | [Q105769278](https://www.wikidata.org/wiki/Q105769278) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Cosco Kaohsiung | 9355563 | [Q52377384](https://www.wikidata.org/wiki/Q52377384) | yard no. (P617), builder (P176), owner (P127) | length (P2043), port (P532), official name (P1448), service date (P729) | IACS, USCG PSIX | EU MRV 2024/2025 |
| COSCO Kiku | 9247871 | [Q117103303](https://www.wikidata.org/wiki/Q117103303) | yard no. (P617), builder (P176), port (P532), owner (P127) | service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| COSCO Korea | 9448750 | [Q83639222](https://www.wikidata.org/wiki/Q83639222) | DWT (P4519), TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, Lloyd's public list, USCG PSIX | DNV register, EU MRV 2024/2025 |
| Cosco Malaysia | 9448774 | [Q86062331](https://www.wikidata.org/wiki/Q86062331) | yard no. (P617), speed (P2052), owner (P127) | builder (P176), DWT (P4519), TEU (P1083), length (P2043), beam (P2049), port (P532), official name (P1448), service date (P729) | IACS, Lloyd's public list, USCG PSIX | DNV register, EU MRV 2024/2025 |
| Cosco Netherlands | 9516430 | [Q83489287](https://www.wikidata.org/wiki/Q83489287) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2025 | — |
| COSCO New York | 9335185 | [Q83632015](https://www.wikidata.org/wiki/Q83632015) | owner (P127) | builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Oceania | 9334923 | [Q83632211](https://www.wikidata.org/wiki/Q83632211) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX | EU MRV 2024/2025 |
| COSCO Pacific | 9355551 | [Q105765722](https://www.wikidata.org/wiki/Q105765722) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX | EU MRV 2024/2025 |
| Cosco Philippines | 9448762 | [Q86062329](https://www.wikidata.org/wiki/Q86062329) | yard no. (P617), owner (P127) | builder (P176), DWT (P4519), TEU (P1083), length (P2043), beam (P2049), port (P532), official name (P1448), service date (P729) | IACS, Lloyd's public list, USCG PSIX | DNV register, EU MRV 2024/2025 |
| COSCO Piraeus | 9484364 | [Q143123665](https://www.wikidata.org/wiki/Q143123665) | MMSI (P587), yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Portugal | 9516466 | [Q83490575](https://www.wikidata.org/wiki/Q83490575) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2025 | — |
| Cosco Prince Rupert | 9448803 | [Q83592432](https://www.wikidata.org/wiki/Q83592432) | yard no. (P617), TEU (P1083), beam (P2049), speed (P2052), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, Lloyd's public list, USCG PSIX | DNV register, EU MRV 2024/2025 |
| COSCO Santos | 9484376 | [Q105769279](https://www.wikidata.org/wiki/Q105769279) | owner (P127) | yard no. (P617), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Sao Paulo | 9484388 | [Q105769280](https://www.wikidata.org/wiki/Q105769280) | owner (P127) | yard no. (P617), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shanghai | 9221097 | [Q83583085](https://www.wikidata.org/wiki/Q83583085) | MMSI (P587), yard no. (P617), DWT (P4519), TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), length (P2043), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Shipping Alps | 9757864 | [Q83493255](https://www.wikidata.org/wiki/Q83493255) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2025 | — |
| Cosco Shipping Andes | 9757888 | [Q83651959](https://www.wikidata.org/wiki/Q83651959) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Shipping Aquarius | 9789623 | [Q125258030](https://www.wikidata.org/wiki/Q125258030) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Shipping Argentina | 9945849 | [Q143123668](https://www.wikidata.org/wiki/Q143123668) | MMSI (P587), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, DNV register | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Aries | 9783497 | [Q83492965](https://www.wikidata.org/wiki/Q83492965) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| Cosco Shipping Azalea | 9785756 | [Q83493608](https://www.wikidata.org/wiki/Q83493608) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Brazil | 9945837 | [Q143123686](https://www.wikidata.org/wiki/Q143123686) | MMSI (P587), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, DNV register | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Camellia | 9785782 | [Q143123663](https://www.wikidata.org/wiki/Q143123663) | MMSI (P587), yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Capricorn | 9783514 | [Q83493177](https://www.wikidata.org/wiki/Q83493177) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Carnation | 9945904 | [Q143123651](https://www.wikidata.org/wiki/Q143123651) | MMSI (P587), yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Chile | 9945887 | [Q143123676](https://www.wikidata.org/wiki/Q143123676) | MMSI (P587), yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Cosco Shipping Danube | 9731913 | [Q83651939](https://www.wikidata.org/wiki/Q83651939) | MMSI (P587), yard no. (P617), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Cosco Shipping Denali | 9757876 | [Q83648421](https://www.wikidata.org/wiki/Q83648421) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, DNV register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Galaxy | 9795634 | [Q136929228](https://www.wikidata.org/wiki/Q136929228) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Gemini | 9783526 | [Q83648424](https://www.wikidata.org/wiki/Q83648424) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Himalayas | 9757840 | [Q83492888](https://www.wikidata.org/wiki/Q83492888) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Shipping Jasmine | 9785768 | [Q143123660](https://www.wikidata.org/wiki/Q143123660) | MMSI (P587), yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Kilimanjaro | 9757852 | [Q84255107](https://www.wikidata.org/wiki/Q84255107) | owner (P127) | yard no. (P617), DWT (P4519), beam (P2049), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Shipping Leo | 9783502 | [Q83493265](https://www.wikidata.org/wiki/Q83493265) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Libra | 9783538 | [Q83648427](https://www.wikidata.org/wiki/Q83648427) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Lily | 9945928 | [Q143123653](https://www.wikidata.org/wiki/Q143123653) | MMSI (P587), yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Lotus | 9785811 | [Q143002608](https://www.wikidata.org/wiki/Q143002608) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, EU MRV 2025 | — |
| COSCO Shipping Mexico | 9945863 | [Q143123688](https://www.wikidata.org/wiki/Q143123688) | MMSI (P587), yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Cosco Shipping Nebula | 9795622 | [Q83493340](https://www.wikidata.org/wiki/Q83493340) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Orchid | 9785770 | [Q143123690](https://www.wikidata.org/wiki/Q143123690) | MMSI (P587), yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Panama | 9945916 | [Q143123681](https://www.wikidata.org/wiki/Q143123681) | MMSI (P587), yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Peony | 9785744 | [Q143123657](https://www.wikidata.org/wiki/Q143123657) | MMSI (P587), yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Peru | 9945875 | [Q143123674](https://www.wikidata.org/wiki/Q143123674) | MMSI (P587), yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Cosco Shipping Pisces | 9789647 | [Q83493578](https://www.wikidata.org/wiki/Q83493578) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Planet | 9795660 | [Q104378072](https://www.wikidata.org/wiki/Q104378072) | owner (P127) | yard no. (P617), length (P2043), beam (P2049), service date (P729) | IACS, CCS register, DNV register | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Rhine | 9731951 | [Q101925008](https://www.wikidata.org/wiki/Q101925008) | yard no. (P617), owner (P127) | port (P532) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Cosco Shipping Rose | 9785809 | [Q83493498](https://www.wikidata.org/wiki/Q83493498) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2025 | — |
| COSCO Shipping Sagittarius | 9783473 | [Q63384636](https://www.wikidata.org/wiki/Q63384636) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Sakura | 9785794 | [Q143002616](https://www.wikidata.org/wiki/Q143002616) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, EU MRV 2025 | — |
| COSCO Shipping Scorpio | 9789635 | [Q83648431](https://www.wikidata.org/wiki/Q83648431) | yard no. (P617), owner (P127) | builder (P176), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Seine | 9731949 | [Q104035969](https://www.wikidata.org/wiki/Q104035969) | yard no. (P617), owner (P127) | operator (P137), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2025 | — |
| COSCO Shipping Solar | 9795646 | [Q104378070](https://www.wikidata.org/wiki/Q104378070) | — | DWT (P4519), length (P2043), beam (P2049), service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Star | 9795658 | [Q104378071](https://www.wikidata.org/wiki/Q104378071) | owner (P127) | yard no. (P617), GT (P1093), DWT (P4519), length (P2043), beam (P2049), service date (P729), class (P31) | IACS, CCS register, DNV register, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Taurus | 9783459 | [Q83493063](https://www.wikidata.org/wiki/Q83493063) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Thames | 9731937 | [Q143123692](https://www.wikidata.org/wiki/Q143123692) | MMSI (P587), yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Shipping Universe | 9795610 | [Q83493201](https://www.wikidata.org/wiki/Q83493201) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Uruguay | 9945851 | [Q143123671](https://www.wikidata.org/wiki/Q143123671) | MMSI (P587), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, DNV register | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Virgo | 9783461 | [Q83493137](https://www.wikidata.org/wiki/Q83493137) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025 | USCG PSIX |
| COSCO Shipping Volga | 9731925 | [Q104035968](https://www.wikidata.org/wiki/Q104035968) | yard no. (P617), owner (P127) | GT (P1093), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| COSCO Shipping Yangpu | 9945899 | [Q143123679](https://www.wikidata.org/wiki/Q143123679) | MMSI (P587), yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Spain | 9516442 | [Q52379896](https://www.wikidata.org/wiki/Q52379896) | owner (P127) | builder (P176), length (P2043), port (P532), service date (P729), class (P31) | IACS, USCG PSIX | EU MRV 2024/2025 |
| COSCO Surabaya | 9518347 | [Q117025579](https://www.wikidata.org/wiki/Q117025579) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Taicang | 9355575 | [Q83638049](https://www.wikidata.org/wiki/Q83638049) | yard no. (P617), builder (P176), DWT (P4519), port (P532), owner (P127) | service date (P729) | IACS, USCG PSIX | EU MRV 2024/2025 |
| COSCO Thailand | 9448798 | [Q52379238](https://www.wikidata.org/wiki/Q52379238) | yard no. (P617), DWT (P4519), TEU (P1083), beam (P2049), owner (P127) | builder (P176), length (P2043), port (P532), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX | DNV register, EU MRV 2024/2025 |
| COSCO Valencia | 9484390 | [Q105769281](https://www.wikidata.org/wiki/Q105769281) | owner (P127) | yard no. (P617), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Venice | 9484405 | [Q105769282](https://www.wikidata.org/wiki/Q105769282) | yard no. (P617), owner (P127) | DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| COSCO Vietnam | 9448815 | [Q83641795](https://www.wikidata.org/wiki/Q83641795) | yard no. (P617), TEU (P1083), beam (P2049), speed (P2052), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, DNV register, Lloyd's public list, USCG PSIX | EU MRV 2024/2025 |
| COSCO Wellington | 9484417 | [Q105769283](https://www.wikidata.org/wiki/Q105769283) | owner (P127) | yard no. (P617), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Arctic Ocean | 9695169 | [Q30688907](https://www.wikidata.org/wiki/Q30688907) | owner (P127) | yard no. (P617), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | DNV register |
| CSCL Asia | 9285976 | [Q2027712](https://www.wikidata.org/wiki/Q2027712) | owner (P127) | builder (P176), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Atlantic Ocean | 9695145 | [Q52380781](https://www.wikidata.org/wiki/Q52380781) | owner (P127) | yard no. (P617), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Autumn | 9645891 | [Q84263862](https://www.wikidata.org/wiki/Q84263862) | yard no. (P617), owner (P127) | length (P2043), beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Bohai Sea | 9645889 | [Q84263886](https://www.wikidata.org/wiki/Q84263886) | yard no. (P617), owner (P127) | length (P2043), beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL East China Sea | 9645918 | [Q84263865](https://www.wikidata.org/wiki/Q84263865) | yard no. (P617), owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Globe | 9695121 | [Q18018931](https://www.wikidata.org/wiki/Q18018931) | owner (P127) | yard no. (P617), GT (P1093), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Indian Ocean | 9695157 | [Q30688904](https://www.wikidata.org/wiki/Q30688904) | owner (P127) | yard no. (P617), GT (P1093), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | DNV register, EU MRV 2024/2025 |
| CSCL Jupiter | 9467263 | [Q65441135](https://www.wikidata.org/wiki/Q65441135) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025 | USCG PSIX |
| CSCL Mars | 9467287 | [Q52379445](https://www.wikidata.org/wiki/Q52379445) | owner (P127) | yard no. (P617), builder (P176), official name (P1448), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025 | USCG PSIX |
| CSCL Mercury | 9467275 | [Q52379439](https://www.wikidata.org/wiki/Q52379439) | owner (P127) | yard no. (P617), GT (P1093), port (P532), official name (P1448), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025 | USCG PSIX |
| CSCL Neptune | 9467316 | [Q84262450](https://www.wikidata.org/wiki/Q84262450) | yard no. (P617), owner (P127) | GT (P1093), DWT (P4519), length (P2043), beam (P2049), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025 | USCG PSIX |
| CSCL Pacific Ocean | 9695133 | [Q52380776](https://www.wikidata.org/wiki/Q52380776) | owner (P127) | yard no. (P617), GT (P1093), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | DNV register |
| CSCL Saturn | 9467299 | [Q52379448](https://www.wikidata.org/wiki/Q52379448) | owner (P127) | yard no. (P617), port (P532), official name (P1448), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| CSCL South China Sea | 9645920 | [Q84263867](https://www.wikidata.org/wiki/Q84263867) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Spring | 9645853 | [Q84263881](https://www.wikidata.org/wiki/Q84263881) | yard no. (P617), owner (P127) | length (P2043), beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Star | 9466867 | [Q52379429](https://www.wikidata.org/wiki/Q52379429) | owner (P127) | yard no. (P617), builder (P176), GT (P1093), port (P532), official name (P1448), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| CSCL Summer | 9645865 | [Q83631997](https://www.wikidata.org/wiki/Q83631997) | yard no. (P617), owner (P127) | length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Uranus | 9467304 | [Q52379457](https://www.wikidata.org/wiki/Q52379457) | owner (P127) | yard no. (P617), builder (P176), service date (P729), class (P31) | IACS, CCS register, EU MRV 2025 | USCG PSIX |
| CSCL Venus | 9467251 | [Q52379437](https://www.wikidata.org/wiki/Q52379437) | owner (P127) | yard no. (P617), builder (P176), GT (P1093), port (P532), service date (P729) | IACS, CCS register, EU MRV 2024/2025 | USCG PSIX |
| CSCL Winter | 9645877 | [Q84263884](https://www.wikidata.org/wiki/Q84263884) | owner (P127) | DWT (P4519), beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| CSCL Yellow Sea | 9645906 | [Q84263863](https://www.wikidata.org/wiki/Q84263863) | yard no. (P617), owner (P127) | length (P2043), beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Fan Ya Guang Zhou | 9302580 | [Q105303472](https://www.wikidata.org/wiki/Q105303472) | owner (P127) | MMSI (P587), yard no. (P617), builder (P176), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Fan Ya Tian Jin | 9295359 | [Q117024674](https://www.wikidata.org/wiki/Q117024674) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Fei Yun He | 9223760 | [Q117023008](https://www.wikidata.org/wiki/Q117023008) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Fengyunhe | 9160712 | [Q117082475](https://www.wikidata.org/wiki/Q117082475) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), builder (P176), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Jinyunhe | 9228746 | [Q117023106](https://www.wikidata.org/wiki/Q117023106) | port (P532), owner (P127) | MMSI (P587), yard no. (P617), builder (P176), service date (P729) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Lakonia | 9248679 | [Q83632238](https://www.wikidata.org/wiki/Q83632238) | MMSI (P587), TEU (P1083), speed (P2052), owner (P127) | yard no. (P617), builder (P176), GT (P1093), port (P532), service date (P729) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| Ling Yun He | 9223772 | [Q117023009](https://www.wikidata.org/wiki/Q117023009) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Miyunhe | 9228772 | [Q117023110](https://www.wikidata.org/wiki/Q117023110) | port (P532), owner (P127) | MMSI (P587), yard no. (P617), builder (P176), service date (P729) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Qing Yun He | 9214513 | [Q117022842](https://www.wikidata.org/wiki/Q117022842) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Qiyunhe | 9228760 | [Q117023109](https://www.wikidata.org/wiki/Q117023109) | port (P532), owner (P127) | MMSI (P587), yard no. (P617), builder (P176), service date (P729) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Seaspan Harmony | 9472177 | [Q52379529](https://www.wikidata.org/wiki/Q52379529) | TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, USCG PSIX | EU MRV 2024/2025 |
| Seaspan Hope | 9472165 | [Q52379523](https://www.wikidata.org/wiki/Q52379523) | yard no. (P617), TEU (P1083), beam (P2049), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, USCG PSIX, EU MRV 2024/2025 | — |
| SHANGHAI | 9305570 | [Q1024166](https://www.wikidata.org/wiki/Q1024166) | TEU (P1083), speed (P2052), owner (P127) | yard no. (P617), GT (P1093), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024/2025 | — |
| Songyunhe | 9160700 | [Q117082474](https://www.wikidata.org/wiki/Q117082474) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), builder (P176), service date (P729) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| TAMPA I | 9196840 | [Q83488297](https://www.wikidata.org/wiki/Q83488297) | yard no. (P617), TEU (P1083), beam (P2049), speed (P2052), port (P532), owner (P127) | builder (P176), GT (P1093), length (P2043), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025 | — |
| Teng Yun He | 9223758 | [Q117023007](https://www.wikidata.org/wiki/Q117023007) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian An He | 9400564 | [Q85981183](https://www.wikidata.org/wiki/Q85981183) | yard no. (P617), builder (P176), owner (P127) | DWT (P4519), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Bao He | 9390616 | [Q52378104](https://www.wikidata.org/wiki/Q52378104) | yard no. (P617), owner (P127) | MMSI (P587), builder (P176), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Chang He | 9300324 | [Q105303324](https://www.wikidata.org/wiki/Q105303324) | owner (P127) | MMSI (P587), yard no. (P617), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Fu He | 9437567 | [Q105767635](https://www.wikidata.org/wiki/Q105767635) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Jin He | 9437531 | [Q86061184](https://www.wikidata.org/wiki/Q86061184) | yard no. (P617), builder (P176), owner (P127) | DWT (P4519), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Kang He | 9400576 | [Q85981188](https://www.wikidata.org/wiki/Q85981188) | yard no. (P617), builder (P176), owner (P127) | DWT (P4519), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Li He | 9400552 | [Q86059405](https://www.wikidata.org/wiki/Q86059405) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Long He | 9400538 | [Q83631883](https://www.wikidata.org/wiki/Q83631883) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Qing He | 9437555 | [Q86061189](https://www.wikidata.org/wiki/Q86061189) | yard no. (P617), builder (P176), owner (P127) | DWT (P4519), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Sheng He | 9437543 | [Q86061186](https://www.wikidata.org/wiki/Q86061186) | yard no. (P617), builder (P176), owner (P127) | DWT (P4519), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Shun He | 9300312 | [Q105303321](https://www.wikidata.org/wiki/Q105303321) | owner (P127) | MMSI (P587), yard no. (P617), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Xing He | 9400526 | [Q105767074](https://www.wikidata.org/wiki/Q105767074) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian Xiu He | 9400540 | [Q86059403](https://www.wikidata.org/wiki/Q86059403) | yard no. (P617), builder (P176), owner (P127) | DWT (P4519), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Tian You | 9823625 | [Q97578340](https://www.wikidata.org/wiki/Q97578340) | TEU (P1083), speed (P2052), owner (P127) | operator (P137), yard no. (P617), builder (P176), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025 | USCG PSIX |
| Tian Yun He | 9400514 | [Q105767073](https://www.wikidata.org/wiki/Q105767073) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Ulsan | 9243306 | [Q84260510](https://www.wikidata.org/wiki/Q84260510) | MMSI (P587), builder (P176), TEU (P1083), owner (P127) | GT (P1093), DWT (P4519), length (P2043), beam (P2049), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024 | — |
| Volans | 9430777 | [Q84262096](https://www.wikidata.org/wiki/Q84262096) | MMSI (P587), builder (P176), TEU (P1083), speed (P2052), owner (P127) | GT (P1093), DWT (P4519), length (P2043), beam (P2049), port (P532), service date (P729), class (P31) | IACS, DNV register, USCG PSIX | EU MRV 2024/2025 |
| Xin Bei Lun | 9309966 | [Q105321701](https://www.wikidata.org/wiki/Q105321701) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Beijing | 9314246 | [Q8044473](https://www.wikidata.org/wiki/Q8044473) | owner (P127) | yard no. (P617), builder (P176), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Cang Zhou | 9523093 | [Q117025648](https://www.wikidata.org/wiki/Q117025648) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Xin Chang Sha | 9312559 | [Q83489388](https://www.wikidata.org/wiki/Q83489388) | yard no. (P617), port (P532), owner (P127) | official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Chang Shu | 9304813 | [Q83607213](https://www.wikidata.org/wiki/Q83607213) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Chi Wan | 9304772 | [Q105321514](https://www.wikidata.org/wiki/Q105321514) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Chong Qing | 9262118 | [Q117024080](https://www.wikidata.org/wiki/Q117024080) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Da Lian | 9234331 | [Q117023624](https://www.wikidata.org/wiki/Q117023624) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Da Yang Zhou | 9337949 | [Q83631262](https://www.wikidata.org/wiki/Q83631262) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Dan Dong | 9312597 | [Q105333751](https://www.wikidata.org/wiki/Q105333751) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Fang Cheng | 9309930 | [Q105321698](https://www.wikidata.org/wiki/Q105321698) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Fei Zhou | 9337937 | [Q105765028](https://www.wikidata.org/wiki/Q105765028) | owner (P127) | MMSI (P587), yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Fu Zhou | 9304796 | [Q52375125](https://www.wikidata.org/wiki/Q52375125) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Hai Kou | 9309954 | [Q105321700](https://www.wikidata.org/wiki/Q105321700) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Hang Zhou | 9523017 | [Q117025643](https://www.wikidata.org/wiki/Q117025643) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Xin Hong Kong | 9314222 | [Q83575873](https://www.wikidata.org/wiki/Q83575873) | owner (P127) | yard no. (P617), builder (P176), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Huang Pu | 9310044 | [Q83639931](https://www.wikidata.org/wiki/Q83639931) | yard no. (P617), port (P532), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Hui Zhou | 9523108 | [Q117025649](https://www.wikidata.org/wiki/Q117025649) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Xin Lan Zhou | 9523031 | [Q117025645](https://www.wikidata.org/wiki/Q117025645) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Xin Lian Yun Gang | 9234355 | [Q83626433](https://www.wikidata.org/wiki/Q83626433) | yard no. (P617), port (P532), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Los Angeles | 9307217 | [Q4053391](https://www.wikidata.org/wiki/Q4053391) | yard no. (P617), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Mei Zhou | 9337925 | [Q83631986](https://www.wikidata.org/wiki/Q83631986) | yard no. (P617), port (P532), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Nan Sha | 9310056 | [Q105333652](https://www.wikidata.org/wiki/Q105333652) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Nan Tong | 9262132 | [Q83632012](https://www.wikidata.org/wiki/Q83632012) | MMSI (P587), yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Ning Bo | 9270464 | [Q117024187](https://www.wikidata.org/wiki/Q117024187) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Ou Zhou | 9337913 | [Q105765027](https://www.wikidata.org/wiki/Q105765027) | yard no. (P617), owner (P127) | MMSI (P587), DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Pu Dong | 9270440 | [Q117024186](https://www.wikidata.org/wiki/Q117024186) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Qin Huang Dao | 9304784 | [Q26884315](https://www.wikidata.org/wiki/Q26884315) | port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Qin Zhou | 9523005 | [Q117025642](https://www.wikidata.org/wiki/Q117025642) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Xin Qing Dao | 9270452 | [Q52353549](https://www.wikidata.org/wiki/Q52353549) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Quan Zhou | 9310032 | [Q105333651](https://www.wikidata.org/wiki/Q105333651) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Ri Zhao | 9312561 | [Q105333746](https://www.wikidata.org/wiki/Q105333746) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Shan Tou | 9309942 | [Q105321699](https://www.wikidata.org/wiki/Q105321699) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Shanghai | 9307231 | [Q52375174](https://www.wikidata.org/wiki/Q52375174) | yard no. (P617), TEU (P1083), speed (P2052), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Su Zhou | 9262144 | [Q83632216](https://www.wikidata.org/wiki/Q83632216) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Tai Cang | 9320465 | [Q105764415](https://www.wikidata.org/wiki/Q105764415) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Tian Jin | 9234343 | [Q52351103](https://www.wikidata.org/wiki/Q52351103) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Wei Hai | 9312573 | [Q105333749](https://www.wikidata.org/wiki/Q105333749) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Wen Zhou | 9523043 | [Q117025646](https://www.wikidata.org/wiki/Q117025646) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Xin Wu Han | 9328596 | [Q105764682](https://www.wikidata.org/wiki/Q105764682) | yard no. (P617), owner (P127) | MMSI (P587), DWT (P4519), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Xia Men | 9270476 | [Q117024189](https://www.wikidata.org/wiki/Q117024189) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025 | — |
| Xin Xu Zhou | 9523081 | [Q117025647](https://www.wikidata.org/wiki/Q117025647) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Xin Ya Zhou | 9334935 | [Q52375909](https://www.wikidata.org/wiki/Q52375909) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Yan Tai | 9304801 | [Q105321515](https://www.wikidata.org/wiki/Q105321515) | yard no. (P617), owner (P127) | MMSI (P587), DWT (P4519), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Yan Tian | 9234367 | [Q83626430](https://www.wikidata.org/wiki/Q83626430) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Yang Pu | 9320477 | [Q11082034](https://www.wikidata.org/wiki/Q11082034) | yard no. (P617), port (P532), owner (P127) | — | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Yang Shan | 9310020 | [Q105333650](https://www.wikidata.org/wiki/Q105333650) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Yang Zhou | 9262120 | [Q83637073](https://www.wikidata.org/wiki/Q83637073) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Ying Kou | 9312585 | [Q105333750](https://www.wikidata.org/wiki/Q105333750) | yard no. (P617), owner (P127) | MMSI (P587), length (P2043), port (P532), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Zhan Jiang | 9378814 | [Q85974098](https://www.wikidata.org/wiki/Q85974098) | yard no. (P617), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Zhang Zhou | 9328601 | [Q83490074](https://www.wikidata.org/wiki/Q83490074) | yard no. (P617), port (P532), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX | EU MRV 2024/2025 |
| Xin Zheng Zhou | 9523029 | [Q117025644](https://www.wikidata.org/wiki/Q117025644) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register | USCG PSIX, EU MRV 2024/2025 |
| Yantian | 9305594 | [Q83489987](https://www.wikidata.org/wiki/Q83489987) | MMSI (P587), TEU (P1083), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2025 | — |
| YANTIAN I | 9305582 | [Q52375137](https://www.wikidata.org/wiki/Q52375137) | TEU (P1083), speed (P2052), owner (P127) | call sign (P2317), yard no. (P617), builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024 | — |

**Source columns:** the two right-hand columns cover the registers and registries saved in `reports/registers/`. IACS covers all 210 ships. CCS, DNV and Lloyd's were searched only for ships their society classes (per IACS). USCG PSIX and EU MRV 2024/2025 were searched for every ship. Not included: ABS (not searched), ITU MARS (an attempt was stopped partway, with no saved results), VesselFinder (not saved in the repo) and Equasis (no access).

## Where a source disagrees with Wikidata (nothing changed)
- **ABS screenshots, 19 ships:** the fleet file's gross tonnage matches ABS's "Estimated Gross Tonnage" for most ships, not its registered (ITC) figure. For example, COSCO Belgium is 153666 in the file and ABS estimated 153666, while ABS ITC is 154592. This is a basis difference, not a data error. COSCO Taicang (115933 in the file, ITC 116897), COSCO Kaohsiung (115776, ITC 116739) and COSCO Oceania (115776, ITC 116739) match neither ABS figure. The file's deadweight differs from ABS design deadweight for most of these ships, and ABS shows several deadweights per ship. Seaspan Hope's deadweight in the file (141823) equals its gross tonnage; ABS shows design deadweight 159522. COSCO Pacific: the file has 115776 and its deadweight (111315) matches ABS design deadweight. ABS estimated GT is 119031.05 and ITC is 116739, so the file matches neither. COSCO Portugal: the file's 153666 matches ABS estimated GT; its deadweight is 156610, against ABS design 157000. COSCO Shipping Carnation: the file's deadweight is 131016, against ABS design deadweight 163651 (the same as its freeboard deadweight). COSCO Shipping Yangpu's deadweight (163684) matches ABS.

| IMO | Ship | Field | Wikidata | Source says | Source |
|---|---|---|---|---|---|
| 9472189 | COSCO Excellence | gross tonnage | 141823 | 141832 | USCG |
| 9448750 | COSCO Korea | gross tonnage | 88600 | 91051 | USCG |
| 9448815 | COSCO Vietnam | gross tonnage | 88600 | 91051 | USCG |
| 9516428 | COSCO England | gross tonnage | 153666 | 154592 | USCG |
| 9516454 | COSCO Italy | gross tonnage | 153666 | 154592 | USCG |
| 9355563 | COSCO Kaohsiung | gross tonnage | 115776 | 116739 | USCG |
| 9334923 | COSCO Oceania | gross tonnage | 115776 | 116739 | USCG |
| 9785809 | COSCO Shipping Rose | gross tonnage | 148500 | 143179 | USCG |
| 9516442 | COSCO Spain | TEU | 13350 | 13386 | COSCO |
| 9355575 | COSCO Taicang | gross tonnage | 115933 | 116897 | USCG |
| 9695145 | CSCL Atlantic Ocean | gross tonnage | 187541 | 188638 | USCG |
| 9695157 | CSCL Indian Ocean | gross tonnage | 187541 | 188638 | USCG |
| 9466867 | CSCL Star | gross tonnage | 150853 | 151987 | USCG |
| 9304813 | Xin Chang Shu | gross tonnage | 69229 | 66452 | USCG |
| 9334935 | Xin Ya Zhou | gross tonnage | 90757 | 90644 | USCG |
| 9262120 | Xin Yang Zhou | beam | 33.0 | 32.2 | CCS |
| 9262144 | Xin Su Zhou | beam | 33.0 | 32.2 | CCS |
| 9304813 | Xin Chang Shu | GT | 69229.0 | 66452 | CCS |
| 9467263 | CSCL Jupiter | GT | 158000.0 | 151987 | CCS |
| 9518335 | Cosco Ashdod | builder | item Q115162051 | item Q115168196 | CCS |
| 9695121 | CSCL Globe | beam | 60.0 | 58.6 | CCS |
| 9695157 | CSCL Indian Ocean | beam | 60.0 | 58.6 | CCS |
| 9731925 | Cosco Shipping Volga | GT | 94623.0 | 95601 | CCS |
| 9783502 | COSCO Shipping Leo | GT | 199000.0 | 196670 | CCS |
| 9783514 | COSCO Shipping Capricorn | GT | 199000.0 | 196670 | CCS |
| 9785809 | Cosco Shipping Rose | GT | 148500.0 | 143179 | CCS |
| 9223758 | Teng Yun He | beam | 27.0 | 27.6 | CCS |
| 9223760 | Fei Yun He | beam | 27.0 | 27.6 | CCS |
| 9214513 | Qing Yun He | beam | 27.0 | 27.6 | CCS |
| 9223772 | Ling Yun He | beam | 27.0 | 27.6 | CCS |
| 9160712 | Fengyunhe | beam | 27.0 | 27.6 | CCS |
| 9228746 | Jinyunhe | beam | 27.0 | 27.6 | CCS |
| 9228772 | Miyunhe | beam | 27.0 | 27.6 | CCS |
| 9160700 | Songyunhe | beam | 27.0 | 27.6 | CCS |
| 9228758 | Caiyunhe | beam | 27.0 | 27.6 | CCS |
| 9228760 | Qiyunhe | beam | 27.0 | 27.6 | CCS |

Length, beam, deadweight and speed also differ on some ships, mostly by rounding or design figures. The existing values were kept.

## How ships were found
[COSCO Shipping Lines' vessel list](https://lines.coscoshipping.com/home/Services/ship/0) and [Seaspan's fleet page](https://www.seaspancorp.com/operating-fleet/), matched to IMO numbers by name and checked against build year and length. Particulars came from ITU, US Coast Guard, EU MRV, CCS and DNV records.

## Ships that need data lookups
Class societies are from the [IACS ships-in-class file](https://iacs.org.uk/membership/vessels-in-class/) of 17 December. Ships in two registers are listed once, under the one that gives most. Gaps are what will still be missing after the batch is run. CCS and DNV lookups are done and have no list: those registers cannot fill what is left. Lloyd's Register is also not on the list: ClassDirect is a paid source, so only the public results are used.

| Register | Ships | Still with gaps | Who looks it up |
|---|---|---|---|
| CCS | 161 | 116 | Done |
| DNV | 9 | 0 | Done |
| ABS | 19 | 0 | All 19 received (see below) |
| No current class | 2 | 2 | **You: Equasis screenshots** |

No register gives MMSI (use [ITU MARS](https://www.itu.int/mmsapp/ShipStation/list)), and none gave TEU or a service date (try the owner's or builder's delivery releases).

### ABS: screenshots needed
None. All 19 ABS ships have screenshots. Search links are in `reports/registers/cosco_abs.csv`.

### ABS screenshots received (19 ships)
Details below are from the ABS Record screenshots you supplied, retrieved the same day. Each ABS record is the source for the values quoted. The "Still missing" column shows what remains on the Wikidata gap list after ABS.

| IMO | Ship | ABS fills (gap, value) | Still missing after ABS | Notes |
|---|---|---|---|---|
| 9516404 | COSCO BELGIUM | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE111 | none | Owner COSCO BELGIUM SHIPPING LIMITED. Date of build 2013-02-28 |
| 9516478 | COSCO DENMARK | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE118 | none | Owner COSCO DENMARK SHIPPING LIMITED |
| 9516428 | COSCO ENGLAND | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE113 | none | Owner COSCO ENGLAND SHIPPING LIMITED. Speed not shown on the screenshot |
| 9472189 | COSCO EXCELLENCE | beam 48.2 m; TEU 13700; yard no. S454 | speed | Owner SEASPAN S454 PTE. LTD. Flag changed to Singapore 2025-11-13 |
| 9472127 | COSCO FORTUNE | beam 48.2 m; TEU 13100; yard no. 2178 | speed | Owner SEASPAN 2178 PTE. LTD. Flag changed to Singapore 2025-09-23 |
| 9516416 | COSCO FRANCE | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE112 | none | Owner not shown on the screenshots |
| 9472177 | SEASPAN HARMONY (was COSCO HARMONY) | beam 48.2 m; TEU 13100; yard no. S453 | speed | Owner SEASPAN S453 PTE. LTD. ABS records a rename to SEASPAN HARMONY on 2026-06-08 |
| 9516454 | COSCO ITALY | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE116 | none | Owner COSCO ITALY SHIPPING LIMITED |
| 9355563 | COSCO KAOHSIUNG (was COSCO INDIAN OCEAN) | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE050 | none | Owner COSCO INDIAN OCEAN SHIPPING LIMITED. ABS records a rename to COSCO KAOHSIUNG on 2010-08-11 |
| 9516430 | COSCO NETHERLANDS | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE114 | none | Owner COSCO NETHERLANDS SHIPPING LIMITED |
| 9334923 | COSCO OCEANIA | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE048 | none | Owner not shown on the screenshots |
| 9355551 | COSCO PACIFIC | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE049; owner COSCO PACIFIC SHIPPING LIMITED | none | Port Hong Kong. ABS timeline: COSCO PACIFIC 2008-07-09, HANJIN BILBAO 2009-06-06, COSCO PACIFIC again 2011-04-17 |
| 9516466 | COSCO PORTUGAL | builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; yard no. NE117; owner COSCO PORTUGAL SHIPPING LIMITED | none | Name and flag Hong Kong changed 2014-07-07 |
| 9945899 | COSCO SHIPPING YANGPU (was TBN, then N1071) | builder COSCO SHIPPING HEAVY INDUSTRY (YANGZHOU) CO., LTD.; yard no. N1071; owner COSCO SHIPPING TULIP LIMITED | MMSI, service date | Gross tonnage 157741 and design DWT 163684 match the fleet file. Name changed 2025-03-26. Dual class: China Classification Society. ABS owner is Tulip, not COSCO |
| 9945904 | COSCO SHIPPING CARNATION (was TBN, then N1072) | builder COSCO SHIPPING HEAVY INDUSTRY (YANGZHOU) CO., LTD.; yard no. N1072; owner COSCO SHIPPING CARNATION LIMITED | MMSI, service date | Gross tonnage 157741 matches the fleet file. Design DWT 163651 against 131016 in the file. Name changed 2025-03-26. Dual class: China Classification Society |
| 9472165 | SEASPAN HOPE (was COSCO HOPE) | yard no. S452; TEU 13114; beam 48.2 m; owner SEASPAN CONTAINERSHIP S452 LTD | speed, service date | Supports as reference: builder HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. ABS records a rename to SEASPAN HOPE on 2026-08-20. ABS gives the owner, not the operator |
| 9516442 | COSCO SPAIN | owner COSCO (CAYMAN) MERCURY CO. LTD. | service date | Supports as reference: builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD., length 365.9 m, port Hong Kong, container ship class. ABS build date 2014-02-14 is not a service date |
| 9355575 | COSCO TAICANG | yard no. NE051; builder NANTONG COSCO KHI SHIP ENGINEERING CO., LTD.; design DWT 111499; port Hong Kong; owner COSCO ATLANTIC SHIPPING LIMITED | service date | Gross tonnage does not match either ABS figure (see disagreements) |
| 9472141 | COSCO FAITH | yard no. 2180; TEU 13100; beam 48.2 m; owner SEASPAN 2180 LTD. | speed, service date | Supports as reference: builder HD HYUNDAI HEAVY INDUSTRIES CO., LTD., port Singapore. Owner is Seaspan, not COSCO |

### No current class: screenshots needed
Equasis ship info and history, please.

| IMO | Ship | Still missing |
|---|---|---|
| 9073672 | Full City | beam, DWT, TEU, official name, speed |
| 9290529 | Maxine | port, beam, DWT, TEU, yard no. |

XIN China is on COSCO's list, but I found no IMO number in the IACS file or on VesselFinder. Name searches for "XIN CHINA" on ITU MARS and VesselFinder returned no results either. An Equasis search by name may find it.

## Ships that need a second source
VesselFinder agrees with all 10 IMO numbers that were matched by name only, and all 36 MMSI numbers taken from ITU records with no IMO number. Still resting on one source:

- **Charters:** every Seaspan ship relies on Seaspan's undated fleet page. Try Seaspan's annual report (20-F) on [SEC EDGAR](https://www.sec.gov/edgar/search/), or Equasis.
- **Fan Ya Guang Zhou and Fan Ya Tian Jin:** the Coast Guard has these IMO numbers under older names. Try Equasis.

### Existing values with no reference
After the batch. A screenshot or register for the ship's class, above, may support these.

| IMO | Ship | Unsourced |
|---|---|---|
| 9228758 | Caiyunhe | MMSI, builder, yard no., service date |
| 9484003 | Cosco Aden | port, beam, service date |
| 9345439 | Cosco Africa | port, builder, service date |
| 9345427 | Cosco America | port, builder, service date |
| 9518359 | Cosco Aqaba | service date |
| 9518335 | Cosco Ashdod | builder, service date |
| 9345403 | Cosco Asia | length, beam, DWT, service date |
| 9484261 | Cosco Auckland | port, beam, service date |
| 9516404 | COSCO Belgium | port, service date |
| 9335173 | Cosco Boston | port, length, builder, service date |
| 9484285 | Cosco Colombo | port, beam, service date |
| 9516478 | COSCO Denmark | service date |
| 9484297 | Cosco Durban | port, beam, service date |
| 9516428 | Cosco England | port, service date |
| 9345415 | COSCO Europe | builder, service date |
| 9472189 | Cosco Excellence | builder, service date |
| 9472141 | Cosco Faith | port, builder, service date |
| 9472127 | Cosco Fortune | builder, service date |
| 9484302 | Cosco Fos | port, beam, service date |
| 9516416 | Cosco France | service date |
| 9484326 | Cosco Genoa | port, beam, service date |
| 9484338 | COSCO Haifa | port, yard no., service date |
| 9472177 | Cosco Harmony | port, builder, service date |
| 9472165 | Cosco Hope | builder, service date |
| 9484273 | Cosco Houston | port, beam, DWT, service date |
| 9448786 | Cosco Indonesia | builder, service date |
| 9484340 | Cosco Istanbul | port, yard no., service date |
| 9516454 | Cosco Italy | port, service date |
| 9484508 | Cosco Izmir | port, DWT, yard no., service date |
| 9448748 | Cosco Japan | beam, builder, service date |
| 9484352 | Cosco Jeddah | port, yard no., service date |
| 9355563 | Cosco Kaohsiung | port, length, service date, official name |
| 9247871 | Cosco Kiku | service date |
| 9448750 | COSCO Korea | port, builder, service date |
| 9448774 | Cosco Malaysia | port, length, beam, DWT, TEU, builder, service date, official name |
| 9516430 | Cosco Netherlands | service date |
| 9335185 | COSCO New York | port, builder, service date |
| 9334923 | COSCO Oceania | port, service date |
| 9355551 | Cosco Pacific | port, service date |
| 9448762 | Cosco Philippines | port, length, beam, DWT, TEU, builder, service date, official name |
| 9516466 | COSCO Portugal | service date |
| 9448803 | Cosco Prince Rupert | builder, service date |
| 9484376 | Cosco Santos | port, DWT, yard no., service date |
| 9484388 | Cosco Sao Paulo | port, DWT, yard no., service date |
| 9757864 | COSCO Shipping Alps | yard no., service date |
| 9757888 | Cosco Shipping Andes | port, yard no., service date |
| 9783497 | COSCO Shipping Aries | service date |
| 9785756 | Cosco Shipping Azalea | port, yard no., service date |
| 9783514 | COSCO Shipping Capricorn | service date |
| 9731913 | Cosco Shipping Danube | service date |
| 9757876 | Cosco Shipping Denali | port, yard no., service date |
| 9795634 | COSCO Shipping Galaxy | service date |
| 9783526 | COSCO Shipping Gemini | service date |
| 9757840 | COSCO Shipping Himalayas | yard no., service date |
| 9757852 | Cosco Shipping Kilimanjaro | beam, DWT, yard no., service date |
| 9783502 | COSCO Shipping Leo | port, service date |
| 9783538 | COSCO Shipping Libra | service date |
| 9795622 | Cosco Shipping Nebula | yard no., service date |
| 9789647 | Cosco Shipping Pisces | service date |
| 9795660 | Cosco Shipping Planet | port, length, beam, DWT, yard no., service date |
| 9731951 | COSCO Shipping Rhine | port |
| 9785809 | Cosco Shipping Rose | yard no., service date |
| 9783473 | COSCO Shipping Sagittarius | service date |
| 9789635 | COSCO Shipping Scorpio | builder, service date |
| 9731949 | COSCO Shipping Seine | service date |
| 9795646 | Cosco Shipping Solar | length, beam, DWT, service date |
| 9795658 | Cosco Shipping Star | length, beam, GT, DWT, yard no., service date |
| 9783459 | COSCO Shipping Taurus | service date |
| 9795610 | COSCO Shipping Universe | port, yard no., service date |
| 9783461 | COSCO Shipping Virgo | port, yard no., service date |
| 9731925 | Cosco Shipping Volga | port, GT, DWT, service date |
| 9516442 | Cosco Spain | port, length, builder, service date |
| 9518347 | Cosco Surabaya | service date |
| 9355575 | COSCO Taicang | service date |
| 9448798 | COSCO Thailand | port, length, builder, service date |
| 9484390 | Cosco Valencia | port, DWT, yard no., service date |
| 9484405 | Cosco Venice | port, DWT, service date |
| 9448815 | COSCO Vietnam | builder, service date |
| 9484417 | Cosco Wellington | port, DWT, yard no., service date |
| 9300300 | Cosco Xiamen | MMSI, call sign, port, length, GT, builder, yard no., service date, flag |
| 9695169 | CSCL Arctic Ocean | port, yard no., service date, official name |
| 9285976 | CSCL Asia | port, builder, service date, official name |
| 9695145 | CSCL Atlantic Ocean | port, yard no., service date |
| 9645891 | CSCL Autumn | port, length, beam, service date |
| 9645889 | CSCL Bohai Sea | port, length, beam, service date |
| 9645918 | CSCL East China Sea | port, beam, service date |
| 9695121 | CSCL Globe | port, GT, yard no., service date, official name |
| 9695157 | CSCL Indian Ocean | port, GT, yard no., service date, official name |
| 9467263 | CSCL Jupiter | service date |
| 9467287 | CSCL Mars | builder, yard no., service date, official name |
| 9467275 | CSCL Mercury | port, GT, yard no., service date, official name |
| 9467316 | CSCL Neptune | length, beam, GT, DWT, service date |
| 9695133 | CSCL Pacific Ocean | port, GT, yard no., service date |
| 9467299 | CSCL Saturn | port, yard no., service date, official name |
| 9645920 | CSCL South China Sea | port, service date |
| 9645853 | CSCL Spring | port, length, beam, service date |
| 9466867 | CSCL Star | port, GT, builder, yard no., service date, official name |
| 9645865 | CSCL Summer | port, length, service date |
| 9467304 | CSCL Uranus | builder, yard no., service date |
| 9467251 | CSCL Venus | port, GT, builder, yard no., service date |
| 9645877 | CSCL Winter | port, beam, DWT, service date |
| 9645906 | CSCL Yellow Sea | port, length, beam, service date |
| 9302580 | Fan Ya Guang Zhou | MMSI, port, DWT, builder, yard no., service date |
| 9295359 | Fan Ya Tian Jin | MMSI, service date |
| 9223760 | Fei Yun He | MMSI, service date |
| 9160712 | Fengyunhe | MMSI, builder, service date |
| 9073672 | Full City | MMSI, port, builder, service date |
| 9228746 | Jinyunhe | MMSI, builder, yard no., service date |
| 9223772 | Ling Yun He | MMSI, service date |
| 9290529 | Maxine | length, builder, service date, official name |
| 9228772 | Miyunhe | MMSI, builder, yard no., service date |
| 9214513 | Qing Yun He | MMSI, service date |
| 9228760 | Qiyunhe | MMSI, builder, yard no., service date |
| 9302554 | SCT Chile | MMSI, call sign, length, GT, builder, service date, official name, flag |
| 9160700 | Songyunhe | MMSI, builder, service date |
| 9223758 | Teng Yun He | MMSI, service date |
| 9400564 | Tian An He | port, DWT, service date, official name |
| 9390616 | Tian Bao He | MMSI, port, builder, service date |
| 9300324 | Tian Chang He | MMSI, port, length, yard no., service date |
| 9437567 | Tian Fu He | MMSI, port, DWT, service date |
| 9437531 | Tian Jin He | port, DWT, service date, official name |
| 9400576 | Tian Kang He | port, DWT, service date, official name |
| 9400552 | Tian Li He | port, service date, official name |
| 9400538 | Tian Long He | port, service date |
| 9437555 | Tian Qing He | port, DWT, service date, official name |
| 9437543 | Tian Sheng He | port, DWT, service date, official name |
| 9300312 | Tian Shun He | MMSI, port, length, yard no., service date |
| 9400526 | Tian Xing He | MMSI, port, DWT, service date |
| 9400540 | Tian Xiu He | port, DWT, service date, official name |
| 9823625 | Tian You | builder, yard no., service date |
| 9400514 | Tian Yun He | MMSI, port, DWT, service date |
| 9309966 | Xin Bei Lun | MMSI, port, length, service date |
| 9314246 | Xin Beijing | port, builder, yard no., service date |
| 9523093 | Xin Cang Zhou | MMSI, service date |
| 9312559 | Xin Chang Sha | service date, official name |
| 9304813 | Xin Chang Shu | port, service date |
| 9304772 | Xin Chi Wan | MMSI, port, service date |
| 9262118 | Xin Chong Qing | MMSI, service date |
| 9234331 | Xin Da Lian | MMSI, service date |
| 9337949 | Xin Da Yang Zhou | port, yard no., service date |
| 9312597 | Xin Dan Dong | MMSI, port, length, service date |
| 9309930 | Xin Fang Cheng | MMSI, port, length, service date |
| 9337937 | Xin Fei Zhou | MMSI, port, yard no., service date |
| 9304796 | Xin Fu Zhou | MMSI, port, service date |
| 9309954 | Xin Hai Kou | MMSI, port, length, service date |
| 9523017 | Xin Hang Zhou | MMSI, service date |
| 9314222 | Xin Hong Kong | port, builder, yard no., service date |
| 9310044 | Xin Huang Pu | service date |
| 9523108 | Xin Hui Zhou | MMSI, service date |
| 9523031 | Xin Lan Zhou | MMSI, service date |
| 9234355 | Xin Lian Yun Gang | service date |
| 9307217 | Xin Los Angeles | service date |
| 9337925 | Xin Mei Zhou | service date |
| 9310056 | Xin Nan Sha | MMSI, port, length, service date |
| 9262132 | Xin Nan Tong | port, service date |
| 9270464 | Xin Ning Bo | MMSI, service date |
| 9337913 | Xin Ou Zhou | MMSI, port, DWT, service date |
| 9270440 | Xin Pu Dong | MMSI, service date |
| 9304784 | Xin Qin Huang Dao | MMSI, service date |
| 9523005 | Xin Qin Zhou | MMSI, service date |
| 9270452 | Xin Qing Dao | MMSI, port, service date |
| 9310032 | Xin Quan Zhou | MMSI, port, length, service date |
| 9312561 | Xin Ri Zhao | MMSI, port, length, service date |
| 9309942 | Xin Shan Tou | MMSI, port, length, service date |
| 9262144 | Xin Su Zhou | port, service date |
| 9320465 | Xin Tai Cang | MMSI, port, length, service date |
| 9234343 | Xin Tian Jin | MMSI, port, service date |
| 9312573 | Xin Wei Hai | MMSI, port, length, service date |
| 9523043 | Xin Wen Zhou | MMSI, service date |
| 9328596 | Xin Wu Han | MMSI, port, length, DWT, service date |
| 9270476 | Xin Xia Men | MMSI, service date |
| 9523081 | Xin Xu Zhou | MMSI, service date |
| 9334935 | Xin Ya Zhou | MMSI, service date |
| 9304801 | Xin Yan Tai | MMSI, port, DWT, service date |
| 9234367 | Xin Yan Tian | port, service date |
| 9310020 | Xin Yang Shan | MMSI, port, length, service date |
| 9262120 | Xin Yang Zhou | port, service date |
| 9312585 | Xin Ying Kou | MMSI, port, length, service date |
| 9378814 | Xin Zhan Jiang | port, service date, official name |
| 9328601 | Xin Zhang Zhou | service date |
| 9523029 | Xin Zheng Zhou | MMSI, service date |
