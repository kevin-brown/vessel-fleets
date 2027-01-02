# COSCO container fleet review (updated 2 January 2027)

## 1. Current status
- A GISIS batch (`reports/gisis_quickstatements.txt`, 9 lines) is ready, not run: it replaces four unsourced gross tonnages and adds one owner (section 2, items 5 and 6).
- GISIS particulars are now captured for 12 ships: Full City, Maxine, and ten more from screenshots dated 1 January 2027 (section 7.3). Section 11 lists the ships whose MMSI, flag, name, owner, call sign, gross tonnage or build date (inception) on Wikidata are missing or unsourced, with a GISIS link for each IMO. GISIS has not been checked for the other ships yet.
- The fleet file, `data/wikidata/cosco.csv` (1 January pull from `main`), lists 210 ships. Full City (9073672) is not in it, but Wikidata still lists it under COSCO.
- Lookups are complete for all 210 ships: IACS, CCS, DNV, Lloyd's (public results only), USCG PSIX, EU MRV, ITU MARS by IMO (128 found) and VesselFinder by IMO (210 found). ABS (19 ships) and GISIS (2 ships) were checked from screenshots you supplied. ITU name searches cover 55 of the 82 ships it did not find by IMO; ITU then refused requests (section 7.2). Equasis has no access. The data is in `reports/registers/`, described in section 7.
- Batch 95857 removed the gross tonnage of 12 ships from Wikidata. Batch 95895 (the 12-line add-only file) restored it on 2 January, and verification passed (section 6). The 24-line file that ran as batch 95857 caused the loss. It has been replaced in the repo and must not be run again.
- Batch 95906 (the 117-line file, since removed after it ran) ran 117 of 117 on 2 January. Verify shows all 117 on Wikidata. Each value was also checked against the entity data: one statement, the right amount and unit, and a reference. It added 19 MMSIs, 3 call signs, 13 beams, 6 deadweights, and references to existing lengths, beams, deadweights and MMSIs.
- Batch 95931 (six MMSIs from VesselFinder, each with a VesselFinder reference) ran 6 of 6 on 2 January. Verify shows 6 on Wikidata, and each has one MMSI statement with the right value and a reference. The batch file has since been removed.
- The TEU move (batch 95912, 350 lines, 175 ships, since removed after it ran) is applied in Wikidata. 175 ships now carry TEU on P3437 with the TEU unit and the original references. 10 ships still carry TEU on P1083 because they were held back (section 2, item 4).
- Decisions are needed from you on the items in section 2.

## 2. Decisions and open questions
1. **Five UK-flagged ships** (COSCO Felixstowe, Hamburg, Hong Kong, Rotterdam and Singapore, IACS names). They were in an unrun batch (commit `35cdcd5`), which the corrective file replaced without them. Add them with a new batch, or drop them?
2. **Finish the ITU name search for the remaining 27 ships.** ITU refused requests with HTTP 403 at ship 56 of 82, so those 27 were not searched (section 7.2). Retry later, or leave as is?
3. **Existing values that differ from the register.** VesselFinder and Wikidata round differently, so many lengths, beams and deadweights differ only in rounding. About 200 such cases are not changed. Do you want any of them updated?
4. **TEU held back, 10 ships.** Eight have a register figure that differs from Wikidata: COSCO Pacific, Cosco Kaohsiung and COSCO Taicang (10,020 on Wikidata, 10,000 in ABS), COSCO Spain (13,350 against 13,360), Cosco England and COSCO Denmark (13,386 against 13,360), COSCO Shipping Yangpu and Carnation (16,136 against 16,000). Two have no reference: Cosco Philippines and Cosco Malaysia (8,500 each). Should the register figure replace the Wikidata figure for the eight, and should the two be sourced or left?
5. **GISIS tonnage, 4 ships: batch ready, not run.** `reports/gisis_quickstatements.txt` (9 lines, decided 2 January). Wikidata's tonnage on CSCL Globe, CSCL Indian Ocean, CSCL Mercury and CSCL Star has no references, so those four values are removed, and the GISIS figures are added with GISIS references: 188,638, 188,638, 151,993 and 151,987. The batch also adds Fei Yun He's owner, COSCO Shipping Lines (Q2677734), from 2000.
6. **Owner for COSCO Antwerp.** The GISIS owner is COSCO Shipholdings UK Ltd, a group company. Wikidata has no item under that name (exact label search, 2 January), and creating one is a new step. Create the item, or leave the owner missing?
7. **Equasis screenshots**, for the ships below, when convenient.

Equasis ship folder screenshots (name, flag and company history):

| IMO | Ship | Why |
|---|---|---|
| 9472139 | Cosco / Seaspan Development | Seaspan lists COSCO as charterer; Wikidata says Maersk |
| 9466245 | Cosco / Seaspan Glory | Same |
| 9472153 | Cosco / Seaspan Pride | Same |
| 9472177 | Seaspan Harmony | Is COSCO still the charterer? ITU still shows COSCO HARMONY |
| 9472165 | Seaspan Hope | Same |
| 9073672 | Full City / Rising Eagle | GISIS shows it broken up on 2025-09-25 and lists no COSCO company. When did COSCO stop operating it? |
| 9300300 | Tian Xiang He | CCS gives this name; Wikidata still says Cosco Xiamen. When was it renamed? |
| 9302554 | Fan Ya Ning De | CCS gives this name; Wikidata still says SCT Chile. When was it renamed? |
| 9290529 | Fan Ya Shang Hai (Maxine) | GISIS confirms IMO 9290529 and the name FAN YA SHANGHAI, in service, owner PanAsia Shipping Co Ltd since 2017-11-24. Still not in the IACS file; Equasis needed for its COSCO history |
| none | XIN China | No IMO number found in the IACS file, on VesselFinder or in ITU. Equasis name search may find it |

## 3. Gaps
- **Charters.** Seaspan's page still names COSCO as charterer, but ITU has Seaspan names for Harmony, Hope, Glory, Development and Pride. Their operator is not changed (section 10).
- **Full City (IMO 9073672)** is still listed under COSCO on Wikidata. GISIS shows it as RISING EAGLE since 2011-11, broken up from 2025-09-25, with registered owner Fleet Management Inc (Marshall Islands) since 1995. GISIS lists no COSCO company. The end-of-operation statement has not been written.
- **Old names on COSCO Boston, America and Africa** carry two start or end dates on one statement. This predates the review and there is no source for the correct periods.
- **Four ships** still have an older CSCL or China Ocean Shipping operator statement open.
- **Earlier flags and start dates** need Equasis histories.
- **Malta-flagged ships with Greek MMSI numbers:** COSCO Hellas and Yantian I (section 5.2).

## 4. Wikidata status of every covered ship

Covers all 210 ships in `data/wikidata/cosco.csv`, as pulled from `main` on 1 January 2027. On 2 January, batch 95857 removed the gross tonnage of 12 ships, and batch 95895 restored it (section 6). Batch 95931 added six MMSIs from VesselFinder (COSCO Shanghai, COSCO Antwerp, Xin Nan Tong, Cosco Shipping Danube, COSCO Shipping Orchid and Carnation), so those six rows no longer list MMSI as missing. Batch 95906 added the MMSI, call sign, length, beam and deadweight values and references, and the TEU move put 175 ships' TEU on P3437. The Missing and Unsourced columns below are read from Wikidata on 2 January, and TEU counts either P1083 or P3437. **Missing** means Wikidata has no statement for the property. **Unsourced** means it has one or more values, none with a reference. Ended statements and deprecated ranks are counted as present.

Property numbers are in brackets after each name: operator P137, flag P8047, MMSI P587, call sign P2317, yard no. P617, builder P176, GT P1093, DWT P4519, TEU P1083 (or P3437 after the move), length P2043, beam P2049, speed P2052, port P532, official name P1448, service date P729, owner P127, class P31.

| Ship | IMO | Wikidata | Missing | Unsourced | Sources checked that have the ship | Sources checked that do not have the ship |
|---|---|---|---|---|---|---|
| Areopolis | 9222467 | [Q84265910](https://www.wikidata.org/wiki/Q84265910) | TEU (P1083 or P3437), speed (P2052), owner (P127) | yard no. (P617), builder (P176), GT (P1093), DWT (P4519), port (P532), service date (P729), class (P31) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Beijing | 9308508 | [Q5173862](https://www.wikidata.org/wiki/Q5173862) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024, VesselFinder, ITU MARS | — |
| Caiyunhe | 9228758 | [Q117023107](https://www.wikidata.org/wiki/Q117023107) | port (P532), owner (P127) | yard no. (P617), builder (P176), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Aden | 9484003 | [Q84262595](https://www.wikidata.org/wiki/Q84262595) | owner (P127) | port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Africa | 9345439 | [Q52376217](https://www.wikidata.org/wiki/Q52376217) | yard no. (P617), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO America | 9345427 | [Q52376205](https://www.wikidata.org/wiki/Q52376205) | yard no. (P617), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Antwerp | 9246396 | [Q83575554](https://www.wikidata.org/wiki/Q83575554) | yard no. (P617), builder (P176), TEU (P1083 or P3437), speed (P2052), owner (P127) | call sign (P2317), GT (P1093), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| COSCO Aqaba | 9518359 | [Q117025580](https://www.wikidata.org/wiki/Q117025580) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Ashdod | 9518335 | [Q117025578](https://www.wikidata.org/wiki/Q117025578) | yard no. (P617), owner (P127) | builder (P176), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Asia | 9345403 | [Q105765296](https://www.wikidata.org/wiki/Q105765296) | yard no. (P617), builder (P176), port (P532), owner (P127) | length (P2043), beam (P2049), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Auckland | 9484261 | [Q84262597](https://www.wikidata.org/wiki/Q84262597) | owner (P127) | port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Belgium | 9516404 | [Q52379880](https://www.wikidata.org/wiki/Q52379880) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| COSCO Boston | 9335173 | [Q52375920](https://www.wikidata.org/wiki/Q52375920) | owner (P127) | builder (P176), length (P2043), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Colombo | 9484285 | [Q84262602](https://www.wikidata.org/wiki/Q84262602) | owner (P127) | port (P532), service date (P729), class (P31) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Denmark | 9516478 | [Q83490957](https://www.wikidata.org/wiki/Q83490957) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS, ABS | — |
| COSCO Durban | 9484297 | [Q84262603](https://www.wikidata.org/wiki/Q84262603) | owner (P127) | port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Cosco England | 9516428 | [Q52379894](https://www.wikidata.org/wiki/Q52379894) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS, ABS | — |
| COSCO Europe | 9345415 | [Q83570198](https://www.wikidata.org/wiki/Q83570198) | yard no. (P617), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Excellence | 9472189 | [Q52379533](https://www.wikidata.org/wiki/Q52379533) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, USCG PSIX, EU MRV 2025, VesselFinder, ABS | ITU MARS |
| COSCO Faith | 9472141 | [Q52379517](https://www.wikidata.org/wiki/Q52379517) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, USCG PSIX, EU MRV 2024, VesselFinder, ABS | ITU MARS |
| Cosco Fortune | 9472127 | [Q52379507](https://www.wikidata.org/wiki/Q52379507) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, USCG PSIX, EU MRV 2025, VesselFinder, ABS | ITU MARS |
| COSCO Fos | 9484302 | [Q84262605](https://www.wikidata.org/wiki/Q84262605) | owner (P127) | port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Cosco France | 9516416 | [Q52379888](https://www.wikidata.org/wiki/Q52379888) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS, ABS | — |
| COSCO Genoa | 9484326 | [Q84262606](https://www.wikidata.org/wiki/Q84262606) | owner (P127) | port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Haifa | 9484338 | [Q83640150](https://www.wikidata.org/wiki/Q83640150) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Hellas | 9308510 | [Q5173864](https://www.wikidata.org/wiki/Q5173864) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Houston | 9484273 | [Q84262599](https://www.wikidata.org/wiki/Q84262599) | owner (P127) | DWT (P4519), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Cosco Indonesia | 9448786 | [Q83632160](https://www.wikidata.org/wiki/Q83632160) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025, VesselFinder | DNV register, ITU MARS |
| COSCO Istanbul | 9484340 | [Q105769277](https://www.wikidata.org/wiki/Q105769277) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Italy | 9516454 | [Q52379900](https://www.wikidata.org/wiki/Q52379900) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| COSCO Izmir | 9484508 | [Q105769285](https://www.wikidata.org/wiki/Q105769285) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Cosco Japan | 9448748 | [Q83631971](https://www.wikidata.org/wiki/Q83631971) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025, VesselFinder | DNV register, ITU MARS |
| COSCO Jeddah | 9484352 | [Q105769278](https://www.wikidata.org/wiki/Q105769278) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Cosco Kaohsiung | 9355563 | [Q52377384](https://www.wikidata.org/wiki/Q52377384) | yard no. (P617), builder (P176), owner (P127) | length (P2043), port (P532), official name (P1448), service date (P729) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| COSCO Kiku | 9247871 | [Q117103303](https://www.wikidata.org/wiki/Q117103303) | yard no. (P617), builder (P176), port (P532), owner (P127) | service date (P729), class (P31) | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| COSCO Korea | 9448750 | [Q83639222](https://www.wikidata.org/wiki/Q83639222) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | DNV register, EU MRV 2024/2025 |
| Cosco Malaysia | 9448774 | [Q86062331](https://www.wikidata.org/wiki/Q86062331) | yard no. (P617), speed (P2052), owner (P127) | builder (P176), TEU (P1083 or P3437), port (P532), official name (P1448), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder | DNV register, EU MRV 2024/2025, ITU MARS |
| Cosco Netherlands | 9516430 | [Q83489287](https://www.wikidata.org/wiki/Q83489287) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS, ABS | — |
| COSCO New York | 9335185 | [Q83632015](https://www.wikidata.org/wiki/Q83632015) | owner (P127) | builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Oceania | 9334923 | [Q83632211](https://www.wikidata.org/wiki/Q83632211) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| COSCO Pacific | 9355551 | [Q105765722](https://www.wikidata.org/wiki/Q105765722) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| Cosco Philippines | 9448762 | [Q86062329](https://www.wikidata.org/wiki/Q86062329) | yard no. (P617), owner (P127) | builder (P176), DWT (P4519), TEU (P1083 or P3437), length (P2043), beam (P2049), port (P532), official name (P1448), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder | DNV register, EU MRV 2024/2025, ITU MARS |
| COSCO Piraeus | 9484364 | [Q143123665](https://www.wikidata.org/wiki/Q143123665) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Portugal | 9516466 | [Q83490575](https://www.wikidata.org/wiki/Q83490575) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS, ABS | — |
| Cosco Prince Rupert | 9448803 | [Q83592432](https://www.wikidata.org/wiki/Q83592432) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, Lloyd's public list, USCG PSIX, VesselFinder | DNV register, EU MRV 2024/2025, ITU MARS |
| COSCO Santos | 9484376 | [Q105769279](https://www.wikidata.org/wiki/Q105769279) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Sao Paulo | 9484388 | [Q105769280](https://www.wikidata.org/wiki/Q105769280) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shanghai | 9221097 | [Q83583085](https://www.wikidata.org/wiki/Q83583085) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Alps | 9757864 | [Q83493255](https://www.wikidata.org/wiki/Q83493255) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS | — |
| Cosco Shipping Andes | 9757888 | [Q83651959](https://www.wikidata.org/wiki/Q83651959) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Aquarius | 9789623 | [Q125258030](https://www.wikidata.org/wiki/Q125258030) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Argentina | 9945849 | [Q143123668](https://www.wikidata.org/wiki/Q143123668) | builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, DNV register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Aries | 9783497 | [Q83492965](https://www.wikidata.org/wiki/Q83492965) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| Cosco Shipping Azalea | 9785756 | [Q83493608](https://www.wikidata.org/wiki/Q83493608) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Brazil | 9945837 | [Q143123686](https://www.wikidata.org/wiki/Q143123686) | builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, DNV register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Camellia | 9785782 | [Q143123663](https://www.wikidata.org/wiki/Q143123663) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Capricorn | 9783514 | [Q83493177](https://www.wikidata.org/wiki/Q83493177) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Carnation | 9945904 | [Q143123651](https://www.wikidata.org/wiki/Q143123651) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder, ABS | EU MRV 2024/2025, ITU MARS |
| COSCO Shipping Chile | 9945887 | [Q143123676](https://www.wikidata.org/wiki/Q143123676) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| Cosco Shipping Danube | 9731913 | [Q83651939](https://www.wikidata.org/wiki/Q83651939) | yard no. (P617), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Cosco Shipping Denali | 9757876 | [Q83648421](https://www.wikidata.org/wiki/Q83648421) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Galaxy | 9795634 | [Q136929228](https://www.wikidata.org/wiki/Q136929228) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Gemini | 9783526 | [Q83648424](https://www.wikidata.org/wiki/Q83648424) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Himalayas | 9757840 | [Q83492888](https://www.wikidata.org/wiki/Q83492888) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Jasmine | 9785768 | [Q143123660](https://www.wikidata.org/wiki/Q143123660) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Kilimanjaro | 9757852 | [Q84255107](https://www.wikidata.org/wiki/Q84255107) | owner (P127) | yard no. (P617), DWT (P4519), beam (P2049), service date (P729) | IACS, CCS register, DNV register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Leo | 9783502 | [Q83493265](https://www.wikidata.org/wiki/Q83493265) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Libra | 9783538 | [Q83648427](https://www.wikidata.org/wiki/Q83648427) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Lily | 9945928 | [Q143123653](https://www.wikidata.org/wiki/Q143123653) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Lotus | 9785811 | [Q143002608](https://www.wikidata.org/wiki/Q143002608) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Mexico | 9945863 | [Q143123688](https://www.wikidata.org/wiki/Q143123688) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| Cosco Shipping Nebula | 9795622 | [Q83493340](https://www.wikidata.org/wiki/Q83493340) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Orchid | 9785770 | [Q143123690](https://www.wikidata.org/wiki/Q143123690) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Panama | 9945916 | [Q143123681](https://www.wikidata.org/wiki/Q143123681) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Peony | 9785744 | [Q143123657](https://www.wikidata.org/wiki/Q143123657) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, Lloyd's public list, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Peru | 9945875 | [Q143123674](https://www.wikidata.org/wiki/Q143123674) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| Cosco Shipping Pisces | 9789647 | [Q83493578](https://www.wikidata.org/wiki/Q83493578) | yard no. (P617), builder (P176), owner (P127) | service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Planet | 9795660 | [Q104378072](https://www.wikidata.org/wiki/Q104378072) | owner (P127) | yard no. (P617), beam (P2049), service date (P729) | IACS, CCS register, DNV register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Rhine | 9731951 | [Q101925008](https://www.wikidata.org/wiki/Q101925008) | yard no. (P617), owner (P127) | port (P532) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Cosco Shipping Rose | 9785809 | [Q83493498](https://www.wikidata.org/wiki/Q83493498) | owner (P127) | yard no. (P617), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Sagittarius | 9783473 | [Q63384636](https://www.wikidata.org/wiki/Q63384636) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Sakura | 9785794 | [Q143002616](https://www.wikidata.org/wiki/Q143002616) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Scorpio | 9789635 | [Q83648431](https://www.wikidata.org/wiki/Q83648431) | yard no. (P617), owner (P127) | builder (P176), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Seine | 9731949 | [Q104035969](https://www.wikidata.org/wiki/Q104035969) | yard no. (P617), owner (P127) | operator (P137), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Solar | 9795646 | [Q104378070](https://www.wikidata.org/wiki/Q104378070) | — | DWT (P4519), length (P2043), beam (P2049), service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Star | 9795658 | [Q104378071](https://www.wikidata.org/wiki/Q104378071) | owner (P127) | yard no. (P617), GT (P1093), length (P2043), beam (P2049), service date (P729), class (P31) | IACS, CCS register, DNV register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Taurus | 9783459 | [Q83493063](https://www.wikidata.org/wiki/Q83493063) | owner (P127) | service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Thames | 9731937 | [Q143123692](https://www.wikidata.org/wiki/Q143123692) | yard no. (P617), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Shipping Universe | 9795610 | [Q83493201](https://www.wikidata.org/wiki/Q83493201) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, Lloyd's public list, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Uruguay | 9945851 | [Q143123671](https://www.wikidata.org/wiki/Q143123671) | builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, DNV register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| COSCO Shipping Virgo | 9783461 | [Q83493137](https://www.wikidata.org/wiki/Q83493137) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, DNV register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| COSCO Shipping Volga | 9731925 | [Q104035968](https://www.wikidata.org/wiki/Q104035968) | yard no. (P617), owner (P127) | GT (P1093), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| COSCO Shipping Yangpu | 9945899 | [Q143123679](https://www.wikidata.org/wiki/Q143123679) | yard no. (P617), builder (P176), service date (P729), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| COSCO Spain | 9516442 | [Q52379896](https://www.wikidata.org/wiki/Q52379896) | owner (P127) | builder (P176), length (P2043), port (P532), service date (P729), class (P31) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| COSCO Surabaya | 9518347 | [Q117025579](https://www.wikidata.org/wiki/Q117025579) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Taicang | 9355575 | [Q83638049](https://www.wikidata.org/wiki/Q83638049) | yard no. (P617), builder (P176), port (P532), owner (P127) | service date (P729) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| COSCO Thailand | 9448798 | [Q52379238](https://www.wikidata.org/wiki/Q52379238) | yard no. (P617), TEU (P1083 or P3437), owner (P127) | builder (P176), port (P532), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX, VesselFinder | DNV register, EU MRV 2024/2025, ITU MARS |
| COSCO Valencia | 9484390 | [Q105769281](https://www.wikidata.org/wiki/Q105769281) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Venice | 9484405 | [Q105769282](https://www.wikidata.org/wiki/Q105769282) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| COSCO Vietnam | 9448815 | [Q83641795](https://www.wikidata.org/wiki/Q83641795) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, DNV register, Lloyd's public list, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| COSCO Wellington | 9484417 | [Q105769283](https://www.wikidata.org/wiki/Q105769283) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Arctic Ocean | 9695169 | [Q30688907](https://www.wikidata.org/wiki/Q30688907) | owner (P127) | yard no. (P617), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | DNV register |
| CSCL Asia | 9285976 | [Q2027712](https://www.wikidata.org/wiki/Q2027712) | owner (P127) | builder (P176), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Atlantic Ocean | 9695145 | [Q52380781](https://www.wikidata.org/wiki/Q52380781) | owner (P127) | yard no. (P617), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Autumn | 9645891 | [Q84263862](https://www.wikidata.org/wiki/Q84263862) | yard no. (P617), owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Bohai Sea | 9645889 | [Q84263886](https://www.wikidata.org/wiki/Q84263886) | yard no. (P617), owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL East China Sea | 9645918 | [Q84263865](https://www.wikidata.org/wiki/Q84263865) | yard no. (P617), owner (P127) | beam (P2049), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Globe | 9695121 | [Q18018931](https://www.wikidata.org/wiki/Q18018931) | owner (P127) | yard no. (P617), GT (P1093), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Indian Ocean | 9695157 | [Q30688904](https://www.wikidata.org/wiki/Q30688904) | owner (P127) | yard no. (P617), GT (P1093), port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | DNV register, EU MRV 2024/2025 |
| CSCL Jupiter | 9467263 | [Q65441135](https://www.wikidata.org/wiki/Q65441135) | yard no. (P617), owner (P127) | service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| CSCL Mars | 9467287 | [Q52379445](https://www.wikidata.org/wiki/Q52379445) | owner (P127) | yard no. (P617), builder (P176), official name (P1448), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| CSCL Mercury | 9467275 | [Q52379439](https://www.wikidata.org/wiki/Q52379439) | owner (P127) | yard no. (P617), GT (P1093), port (P532), official name (P1448), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| CSCL Neptune | 9467316 | [Q84262450](https://www.wikidata.org/wiki/Q84262450) | owner (P127) | GT (P1093), DWT (P4519), length (P2043), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| CSCL Pacific Ocean | 9695133 | [Q52380776](https://www.wikidata.org/wiki/Q52380776) | owner (P127) | yard no. (P617), GT (P1093), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | DNV register |
| CSCL Saturn | 9467299 | [Q52379448](https://www.wikidata.org/wiki/Q52379448) | owner (P127) | yard no. (P617), port (P532), official name (P1448), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| CSCL South China Sea | 9645920 | [Q84263867](https://www.wikidata.org/wiki/Q84263867) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Spring | 9645853 | [Q84263881](https://www.wikidata.org/wiki/Q84263881) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Star | 9466867 | [Q52379429](https://www.wikidata.org/wiki/Q52379429) | owner (P127) | yard no. (P617), builder (P176), GT (P1093), port (P532), official name (P1448), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| CSCL Summer | 9645865 | [Q83631997](https://www.wikidata.org/wiki/Q83631997) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Uranus | 9467304 | [Q52379457](https://www.wikidata.org/wiki/Q52379457) | owner (P127) | yard no. (P617), builder (P176), service date (P729), class (P31) | IACS, CCS register, EU MRV 2025, VesselFinder, ITU MARS | USCG PSIX |
| CSCL Venus | 9467251 | [Q52379437](https://www.wikidata.org/wiki/Q52379437) | owner (P127) | yard no. (P617), builder (P176), GT (P1093), port (P532), service date (P729) | IACS, CCS register, EU MRV 2024/2025, VesselFinder, ITU MARS | USCG PSIX |
| CSCL Winter | 9645877 | [Q84263884](https://www.wikidata.org/wiki/Q84263884) | owner (P127) | DWT (P4519), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| CSCL Yellow Sea | 9645906 | [Q84263863](https://www.wikidata.org/wiki/Q84263863) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Fan Ya Guang Zhou | 9302580 | [Q105303472](https://www.wikidata.org/wiki/Q105303472) | owner (P127) | MMSI (P587), yard no. (P617), builder (P176), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Fan Ya Tian Jin | 9295359 | [Q117024674](https://www.wikidata.org/wiki/Q117024674) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Fei Yun He | 9223760 | [Q117023008](https://www.wikidata.org/wiki/Q117023008) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Fengyunhe | 9160712 | [Q117082475](https://www.wikidata.org/wiki/Q117082475) | yard no. (P617), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Jinyunhe | 9228746 | [Q117023106](https://www.wikidata.org/wiki/Q117023106) | port (P532), owner (P127) | yard no. (P617), builder (P176), service date (P729) | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| Lakonia | 9248679 | [Q83632238](https://www.wikidata.org/wiki/Q83632238) | TEU (P1083 or P3437), speed (P2052), owner (P127) | yard no. (P617), builder (P176), GT (P1093), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Ling Yun He | 9223772 | [Q117023009](https://www.wikidata.org/wiki/Q117023009) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Miyunhe | 9228772 | [Q117023110](https://www.wikidata.org/wiki/Q117023110) | port (P532), owner (P127) | yard no. (P617), builder (P176), service date (P729) | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| Qing Yun He | 9214513 | [Q117022842](https://www.wikidata.org/wiki/Q117022842) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Qiyunhe | 9228760 | [Q117023109](https://www.wikidata.org/wiki/Q117023109) | port (P532), owner (P127) | yard no. (P617), builder (P176), service date (P729) | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| Seaspan Harmony | 9472177 | [Q52379529](https://www.wikidata.org/wiki/Q52379529) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, USCG PSIX, VesselFinder, ITU MARS, ABS | EU MRV 2024/2025 |
| Seaspan Hope | 9472165 | [Q52379523](https://www.wikidata.org/wiki/Q52379523) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), service date (P729) | IACS, USCG PSIX, EU MRV 2024/2025, VesselFinder, ABS | ITU MARS |
| SHANGHAI | 9305570 | [Q1024166](https://www.wikidata.org/wiki/Q1024166) | TEU (P1083 or P3437), speed (P2052), owner (P127) | yard no. (P617), GT (P1093), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| Songyunhe | 9160700 | [Q117082474](https://www.wikidata.org/wiki/Q117082474) | yard no. (P617), port (P532), owner (P127) | builder (P176), service date (P729) | IACS, CCS register, VesselFinder, ITU MARS | USCG PSIX, EU MRV 2024/2025 |
| TAMPA I | 9196840 | [Q83488297](https://www.wikidata.org/wiki/Q83488297) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), port (P532), owner (P127) | builder (P176), GT (P1093), length (P2043), service date (P729), class (P31) | IACS, Lloyd's public list, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| Teng Yun He | 9223758 | [Q117023007](https://www.wikidata.org/wiki/Q117023007) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian An He | 9400564 | [Q85981183](https://www.wikidata.org/wiki/Q85981183) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Bao He | 9390616 | [Q52378104](https://www.wikidata.org/wiki/Q52378104) | yard no. (P617), owner (P127) | MMSI (P587), builder (P176), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Chang He | 9300324 | [Q105303324](https://www.wikidata.org/wiki/Q105303324) | owner (P127) | MMSI (P587), yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Fu He | 9437567 | [Q105767635](https://www.wikidata.org/wiki/Q105767635) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Jin He | 9437531 | [Q86061184](https://www.wikidata.org/wiki/Q86061184) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Kang He | 9400576 | [Q85981188](https://www.wikidata.org/wiki/Q85981188) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Li He | 9400552 | [Q86059405](https://www.wikidata.org/wiki/Q86059405) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Long He | 9400538 | [Q83631883](https://www.wikidata.org/wiki/Q83631883) | yard no. (P617), builder (P176), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Qing He | 9437555 | [Q86061189](https://www.wikidata.org/wiki/Q86061189) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Sheng He | 9437543 | [Q86061186](https://www.wikidata.org/wiki/Q86061186) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Shun He | 9300312 | [Q105303321](https://www.wikidata.org/wiki/Q105303321) | owner (P127) | MMSI (P587), yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Xing He | 9400526 | [Q105767074](https://www.wikidata.org/wiki/Q105767074) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian Xiu He | 9400540 | [Q86059403](https://www.wikidata.org/wiki/Q86059403) | yard no. (P617), builder (P176), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Tian You | 9823625 | [Q97578340](https://www.wikidata.org/wiki/Q97578340) | TEU (P1083 or P3437), speed (P2052), owner (P127) | operator (P137), yard no. (P617), builder (P176), service date (P729), class (P31) | IACS, CCS register, EU MRV 2024/2025, VesselFinder | USCG PSIX, ITU MARS |
| Tian Yun He | 9400514 | [Q105767073](https://www.wikidata.org/wiki/Q105767073) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Ulsan | 9243306 | [Q84260510](https://www.wikidata.org/wiki/Q84260510) | builder (P176), TEU (P1083 or P3437), owner (P127) | GT (P1093), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024, VesselFinder, ITU MARS | — |
| Volans | 9430777 | [Q84262096](https://www.wikidata.org/wiki/Q84262096) | builder (P176), TEU (P1083 or P3437), speed (P2052), owner (P127) | GT (P1093), DWT (P4519), port (P532), service date (P729), class (P31) | IACS, DNV register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Xin Bei Lun | 9309966 | [Q105321701](https://www.wikidata.org/wiki/Q105321701) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Beijing | 9314246 | [Q8044473](https://www.wikidata.org/wiki/Q8044473) | owner (P127) | yard no. (P617), builder (P176), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Xin Cang Zhou | 9523093 | [Q117025648](https://www.wikidata.org/wiki/Q117025648) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Xin Chang Sha | 9312559 | [Q83489388](https://www.wikidata.org/wiki/Q83489388) | yard no. (P617), port (P532), owner (P127) | official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| Xin Chang Shu | 9304813 | [Q83607213](https://www.wikidata.org/wiki/Q83607213) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Chi Wan | 9304772 | [Q105321514](https://www.wikidata.org/wiki/Q105321514) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Chong Qing | 9262118 | [Q117024080](https://www.wikidata.org/wiki/Q117024080) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| Xin Da Lian | 9234331 | [Q117023624](https://www.wikidata.org/wiki/Q117023624) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| Xin Da Yang Zhou | 9337949 | [Q83631262](https://www.wikidata.org/wiki/Q83631262) | owner (P127) | yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Dan Dong | 9312597 | [Q105333751](https://www.wikidata.org/wiki/Q105333751) | yard no. (P617), builder (P176), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Fang Cheng | 9309930 | [Q105321698](https://www.wikidata.org/wiki/Q105321698) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Fei Zhou | 9337937 | [Q105765028](https://www.wikidata.org/wiki/Q105765028) | owner (P127) | MMSI (P587), yard no. (P617), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Fu Zhou | 9304796 | [Q52375125](https://www.wikidata.org/wiki/Q52375125) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Hai Kou | 9309954 | [Q105321700](https://www.wikidata.org/wiki/Q105321700) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Hang Zhou | 9523017 | [Q117025643](https://www.wikidata.org/wiki/Q117025643) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Xin Hong Kong | 9314222 | [Q83575873](https://www.wikidata.org/wiki/Q83575873) | owner (P127) | yard no. (P617), builder (P176), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder, ITU MARS | EU MRV 2024/2025 |
| Xin Huang Pu | 9310044 | [Q83639931](https://www.wikidata.org/wiki/Q83639931) | yard no. (P617), port (P532), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Hui Zhou | 9523108 | [Q117025649](https://www.wikidata.org/wiki/Q117025649) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Xin Lan Zhou | 9523031 | [Q117025645](https://www.wikidata.org/wiki/Q117025645) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Xin Lian Yun Gang | 9234355 | [Q83626433](https://www.wikidata.org/wiki/Q83626433) | yard no. (P617), port (P532), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| Xin Los Angeles | 9307217 | [Q4053391](https://www.wikidata.org/wiki/Q4053391) | yard no. (P617), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| Xin Mei Zhou | 9337925 | [Q83631986](https://www.wikidata.org/wiki/Q83631986) | yard no. (P617), port (P532), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Nan Sha | 9310056 | [Q105333652](https://www.wikidata.org/wiki/Q105333652) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Nan Tong | 9262132 | [Q83632012](https://www.wikidata.org/wiki/Q83632012) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| Xin Ning Bo | 9270464 | [Q117024187](https://www.wikidata.org/wiki/Q117024187) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Ou Zhou | 9337913 | [Q105765027](https://www.wikidata.org/wiki/Q105765027) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Pu Dong | 9270440 | [Q117024186](https://www.wikidata.org/wiki/Q117024186) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Qin Huang Dao | 9304784 | [Q26884315](https://www.wikidata.org/wiki/Q26884315) | port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Qin Zhou | 9523005 | [Q117025642](https://www.wikidata.org/wiki/Q117025642) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Xin Qing Dao | 9270452 | [Q52353549](https://www.wikidata.org/wiki/Q52353549) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Quan Zhou | 9310032 | [Q105333651](https://www.wikidata.org/wiki/Q105333651) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Ri Zhao | 9312561 | [Q105333746](https://www.wikidata.org/wiki/Q105333746) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Shan Tou | 9309942 | [Q105321699](https://www.wikidata.org/wiki/Q105321699) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Shanghai | 9307231 | [Q52375174](https://www.wikidata.org/wiki/Q52375174) | yard no. (P617), TEU (P1083 or P3437), speed (P2052), owner (P127) | service date (P729) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder, ITU MARS | — |
| Xin Su Zhou | 9262144 | [Q83632216](https://www.wikidata.org/wiki/Q83632216) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Tai Cang | 9320465 | [Q105764415](https://www.wikidata.org/wiki/Q105764415) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Tian Jin | 9234343 | [Q52351103](https://www.wikidata.org/wiki/Q52351103) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Wei Hai | 9312573 | [Q105333749](https://www.wikidata.org/wiki/Q105333749) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| Xin Wen Zhou | 9523043 | [Q117025646](https://www.wikidata.org/wiki/Q117025646) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Xin Wu Han | 9328596 | [Q105764682](https://www.wikidata.org/wiki/Q105764682) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Xia Men | 9270476 | [Q117024189](https://www.wikidata.org/wiki/Q117024189) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, EU MRV 2024/2025, VesselFinder | ITU MARS |
| Xin Xu Zhou | 9523081 | [Q117025647](https://www.wikidata.org/wiki/Q117025647) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Xin Ya Zhou | 9334935 | [Q52375909](https://www.wikidata.org/wiki/Q52375909) | yard no. (P617), port (P532), owner (P127) | MMSI (P587), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Yan Tai | 9304801 | [Q105321515](https://www.wikidata.org/wiki/Q105321515) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Yan Tian | 9234367 | [Q83626430](https://www.wikidata.org/wiki/Q83626430) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Yang Pu | 9320477 | [Q11082034](https://www.wikidata.org/wiki/Q11082034) | yard no. (P617), port (P532), owner (P127) | — | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Yang Shan | 9310020 | [Q105333650](https://www.wikidata.org/wiki/Q105333650) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Yang Zhou | 9262120 | [Q83637073](https://www.wikidata.org/wiki/Q83637073) | yard no. (P617), owner (P127) | port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Ying Kou | 9312585 | [Q105333750](https://www.wikidata.org/wiki/Q105333750) | yard no. (P617), owner (P127) | MMSI (P587), port (P532), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Zhan Jiang | 9378814 | [Q85974098](https://www.wikidata.org/wiki/Q85974098) | yard no. (P617), owner (P127) | port (P532), official name (P1448), service date (P729) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Zhang Zhou | 9328601 | [Q83490074](https://www.wikidata.org/wiki/Q83490074) | yard no. (P617), port (P532), owner (P127) | service date (P729), class (P31) | IACS, CCS register, USCG PSIX, VesselFinder | EU MRV 2024/2025, ITU MARS |
| Xin Zheng Zhou | 9523029 | [Q117025644](https://www.wikidata.org/wiki/Q117025644) | yard no. (P617), builder (P176), port (P532), owner (P127) | MMSI (P587), service date (P729), class (P31) | IACS, CCS register, VesselFinder | USCG PSIX, EU MRV 2024/2025, ITU MARS |
| Yantian | 9305594 | [Q83489987](https://www.wikidata.org/wiki/Q83489987) | TEU (P1083 or P3437), speed (P2052), owner (P127) | builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2025, VesselFinder, ITU MARS | — |
| YANTIAN I | 9305582 | [Q52375137](https://www.wikidata.org/wiki/Q52375137) | TEU (P1083 or P3437), speed (P2052), owner (P127) | yard no. (P617), builder (P176), port (P532), service date (P729) | IACS, DNV register, USCG PSIX, EU MRV 2024, VesselFinder, ITU MARS | — |

**Source columns:** the two right-hand columns cover the sources saved in `reports/registers/`. IACS covers all 210 ships. CCS, DNV and Lloyd's were searched only for ships their society classes (per IACS). USCG PSIX, EU MRV 2024/2025 and VesselFinder were searched for every ship. ITU MARS was searched by IMO for every ship. ABS and GISIS were checked only for the ships in their files. Equasis was not checked (no access).

## 5. Where a source disagrees with Wikidata (nothing changed)
### 5.1 ABS
The fleet file's gross tonnage matches ABS's estimated gross tonnage for most ships, not its registered (ITC) figure. That is a basis difference, not an error. Design deadweight differs for most COSCO ships in ABS, and the table below lists the larger differences.

| IMO | Ship | Field | Fleet file | ABS |
|---|---|---|---|---|
| 9355575 | COSCO Taicang | gross tonnage | 115933 | ITC 116897 |
| 9355563 | COSCO Kaohsiung | gross tonnage | 115776 | ITC 116739 |
| 9334923 | COSCO Oceania | gross tonnage | 115776 | ITC 116739 |
| 9355551 | COSCO Pacific | gross tonnage | 115776 | estimated 119031.05; ITC 116739 |
| 9945904 | COSCO Shipping Carnation | design DWT | 131016 | 163651 |
| 9472189 | COSCO Excellence | design DWT | 144622 | 159427 |
| 9472127 | COSCO Fortune | design DWT | 140637 | 159919 |
| 9472177 | Seaspan Harmony | design DWT | 140453 | 159735 |
| 9472165 | Seaspan Hope | design DWT | 141823 (equals its GT) | 159522 |
| 9516428, 9516430, 9516478, 9516466, 9516454 | COSCO England, Netherlands, Denmark, Portugal, Italy | design DWT | 156610–156618 | 157000 |

COSCO Shipping Yangpu's gross tonnage (157741) and deadweight (163684) match ABS.

### 5.2 ITU MARS
| IMO | Ship | Field | Fleet file / Wikidata | ITU MARS |
|---|---|---|---|---|
| 9308510 | COSCO Hellas | MMSI | 241459000 | 256932000 (Malta) |
| 9305582 | Yantian I | MMSI | 240499000 | 256938000 (Malta) |
| 9221097 | COSCO Shanghai | name | COSCO Shanghai | CRAB PASTE (MMSI 235068195, UK). ITU's record under this IMO has a different name, so check before using its MMSI |
| 9295359 | Fan Ya Tian Jin | name | Fan Ya Tian Jin | SCT VIETNAM |
| 9472177 | Seaspan Harmony | name | Seaspan Harmony | COSCO HARMONY (ITU not updated after the rename) |
| 9785770 | COSCO Shipping Orchid | name | COSCO Shipping Orchid | COSCO SHIPPING ORCHIO |

### 5.3 USCG, CCS and COSCO records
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

## 6. Gross tonnage lost in batch 95857
Batch 95857 ran all 24 lines of its file (since removed), and every command shows Done. Its first 12 lines added a gross tonnage statement (P1093, unitless, with a reference) to 12 ships. Its last 12 lines removed statements by GUID. As of 2 January, none of the 12 ships has a gross tonnage statement on Wikidata. `fleet.py verify` reported "12 on Wikidata, 12 not". The 12 "on" lines are the removals, which are satisfied because the statements are gone. The 12 "not" lines are the additions, which never appeared.

**What happened**, using Cosco Aden (Q84262595) as the worked example. Before the batch it had one gross tonnage statement, 40447, with GUID 88ACEBE9 and one reference. The add line for 40447 ran first. QuickStatements matched the existing statement, because the value is the same, and attached the DNV reference to it, so the statement had two references. The removal line then deleted that statement by GUID. I checked the other 11 ships only for their final state, not their revision history. Their add values match the values saved in a snapshot from before the batch.

**Why the cleanup was wrong.** Its removal lines were written from GUIDs in an earlier snapshot, which I had labelled as unit-Q199 duplicates. The entity data for Cosco Aden shows that statement is unitless (unit `1`), which is the correct form. So the batch removed the correct statements, and the add lines matched what was already there. Earlier text in this report said the unit-Q199 copies remained. That was wrong.

**Corrective batch 95895.** The 12 add-only lines (`/tmp/claude-0/s/930350575970/scratchpad/corrective_gt12.txt`, no removals) ran on 2 January: 12 of 12 done, no errors. `fleet.py verify` reports 12 on Wikidata, and the entity data confirms it: each item has one P1093 statement with the right amount, unitless (unit `1`), normal rank and a reference. The 24-line file should not be run again.

## 7. Register and registry lookups
### 7.1 CSV files
All 210 ships are in `reports/registers/`. Each file has one row per ship and, where it was looked up, a `lookup_status` column.

| File | Rows | Found | Notes |
|---|---|---|---|
| `cosco_iacs.csv` | 314 (210 ships) | all | From the IACS compressed file. One row per class society per ship, with survey dates and status. Some ships have more than one class society |
| `cosco_ccs.csv` | 160 | 160 | Full particulars from the CCS register (owner, operator, flag, dimensions, builder) |
| `cosco_dnv.csv` | 45 | 35 | Full particulars from the DNV register. The 10 not found are listed in the file |
| `cosco_lloyds_register.csv` | 28 | 28 | Summary only (class status, owner, build date, flag). Lloyd's does not publish more |
| `cosco_itu_mars.csv` | 211 | 128 of 210 by IMO | ITU MARS search by IMO for all 210 ships, with the search row and every detail field for each hit. The last row is a name search for XIN China, which found nothing. Also keeps ITU's update date for each record |
| `cosco_vesselfinder.csv` | 211 | 210 of 210 | VesselFinder details page by IMO for all 210 ships, with the AIS capture date ("Position Received") and the vessel's history. Owner and builder are hidden on the free page, so those fields are blank |
| `cosco_gisis.csv` | 12 | 12 | IMO GISIS public ship particulars, from screenshots you supplied (Full City and Maxine, then ten more dated 1 January 2027). Gives status, flag and owner history and the registered owner's IMO company number. Not a class register |
| `cosco_abs.csv` | 19 | 19 | ABS Record requires accepting its terms of use, so it was not searched directly. Details from screenshots for all 19 ships |

The register records show each register's own owner and operator fields, not a verified operator.

### 7.2 ITU MARS and VesselFinder
On 2 January 2027, one script searched each of the 210 ships by IMO on ITU MARS (search, then detail page) and VesselFinder (details page), with 10 seconds between ships. Neither site refused a request. ITU found 128 ships. The other 82 had no record under their IMO (section 7.2 covers their name searches).

- **ITU "Update Date"** is the date of the ITU record.
- **VesselFinder "last updated"** is the AIS capture date ("Position Received"). Across the 210 ships it runs from 2026-12-01 to 2027-01-02.
- On the free VesselFinder page, the owner, manager, builder, place of build and hull fields are hidden, so those columns are blank. ITU shows the owner for 112 of its 128 hits.
- **ITU name search, 2 January.** The 82 ships ITU did not find by IMO were searched by name, 10 seconds apart. ITU refused requests with HTTP 403 at ship 56 (Tian Kang He), so the remaining 27 ships were not searched. Of the 55 searched, 7 returned no result and 48 returned a record with the same name. None of the 48 carries an IMO number: ITU gives each a Chinese national ship ID (CN…) and an MMSI in the 413… range. They are candidates only and have not been matched to the COSCO ships. Those rows are in `cosco_itu_mars.csv` with `lookup_type` set to name.
- **XIN China** has no IMO number. Name searches for "XIN CHINA" on both sites returned nothing.

### 7.3 ABS and GISIS
ABS Record requires accepting its terms, so the 19 ABS ships come from screenshots you supplied, all taken the same day. ABS gives the builder and yard number for most of them, and the owner for all except COSCO France and COSCO Oceania. ABS gives no MMSI or service date, so those stay missing. The detail for each ship is in `cosco_abs.csv`.

GISIS was checked for Full City and Maxine from your screenshots. It gives status, flag and owner history and the registered owner's IMO company number. It is not a class register.

Ten more ships were captured from screenshots dated 1 January 2027: COSCO Antwerp, CSCL Globe, CSCL Indian Ocean, CSCL Mercury, CSCL Star, Areopolis, Fan Ya Guang Zhou, Fan Ya Tian Jin, Fei Yun He and Lakonia. Each is in `cosco_gisis.csv`. Compared with Wikidata on 2 January:

- **Agree:** MMSI and call sign for all ten, gross tonnage for six, and the current flag for all ten (COSCO Antwerp is United Kingdom, as VesselFinder shows).
- **Gross tonnage differs:** CSCL Globe and CSCL Indian Ocean (GISIS 188,638, Wikidata 187,541), CSCL Mercury (151,993 against 150,853) and CSCL Star (151,987 against 150,853). Wikidata's values are unsourced, so the batch in section 2, item 5 replaces them.
- **Build date missing on Wikidata:** all ten. GISIS gives the month of build, for example 2001-09 for COSCO Antwerp. These can be added once the references are settled.
- **Owner missing on Wikidata:** all ten. Only the group owners are added (section 2, item 6): COSCO Shipping Lines for Fei Yun He in the batch, and COSCO Shipholdings UK Ltd for COSCO Antwerp, which needs an item first.
- **Flag history:** COSCO Antwerp was under Hong Kong, China until 2009-02. Lakonia is listed under Liberia from 2025-04, and under Hong Kong, China from 2015-02 until then. Wikidata's flag for Lakonia is Liberia, which matches GISIS's current flag, but the period from 2015-02 to 2025-04 is not on Wikidata.

### 7.4 USCG and EU MRV
| File | Rows | Coverage | Notes |
|---|---|---|---|
| `cosco_uscg_psix.csv` | 211 | 168 ships matched, 42 with no record | One row per USCG vessel record with flag, status, newest certificate date and certificate types. IMO 9310056 matches two records |
| `cosco_uscg_documents.csv` | 3,756 | 156 ships | Every certificate on each USCG record |
| `cosco_uscg_tonnage.csv` | 602 | 157 ships | Tonnage records from USCG |
| `cosco_uscg_dimensions.csv` | 626 | 157 ships | Dimension records from USCG |
| `cosco_eu_mrv.csv` | 112 | 64 ships (52 in 2024, 60 in 2025) | All EU MRV columns for COSCO ships in the 2024 and 2025 reporting periods, including both company-name columns |

**Caution on USCG:** PSIX keeps old records. Of the 168 matched ships, 54 have a certificate issued since 2024 and 85 have a newest certificate from before 2020. Many matches are under former names (for example Areopolis shows as E.R. LUBECK), so a USCG match shows a ship was once in US waters, not that it is current.

## 8. Ship discovery
### 8.1 EU MRV
A search of the 2024 and 2025 emissions reports for COSCO companies and ship names found three ships that were not in the fleet file at the time. All three are now in `data/wikidata/cosco.csv`.

| IMO | Ship | Company in MRV |
|---|---|---|
| 9246396 | COSCO Antwerp | COSCO Shipholdings (UK) |
| 9221097 | COSCO Shanghai | COSCO Shipholdings (UK) |
| 9307231 | Xin Shanghai | Shanghai Ocean Shipping |

**Judgement call:** MRV names the company responsible for emissions reporting, not the operator. I took COSCO SHIPPING Lines as operator from that and the ships' names. Xin Shanghai's GT is 108,612 at CCS and 108,069 on Wikidata; it was left.

MRV cannot close the gap to the company's 466 ships: it covers only ships calling in Europe and does not name charterers.

### 8.2 CCS operator search and IACS name search
- **CCS register:** all but one of the 142 container ships operated by Shanghai Ocean Shipping were already in the fleet file. The exception is Tian Xiang He, in the open questions. Other COSCO operator names added nothing for COSCO SHIPPING Lines: the new ships belong to COSCO SHIPPING Bulk (2) and Specialized Carriers (14, multipurpose).
- **IACS names, the five UK-flagged ships:** COSCO Felixstowe, Hamburg, Hong Kong, Rotterdam and Singapore. Lloyd's shows them UK-flagged with owner COSCO Shipholdings UK, and the names are all that says COSCO SHIPPING Lines operates them. They were put in an unrun batch, which the corrective file later replaced without them. They are not in the fleet file or on Wikidata (section 2).
- **IACS names, candidates not added:**

| IMO | Ship | What is known |
|---|---|---|
| 9286011 | CSCL Africa | Current name in the IACS file (ABS). Operator not checked |
| 9314258 | CSCL Long Beach | Same |
| 9314234 | CSCL Zeebrugge | Same |

CSCL Brisbane, Lima, Montevideo and Sydney are now Seaspan names, with no charterer established. COSCO Fuzhou and COSCO Yingkou are DNV-classed and were not found in DNV's search.

### 8.3 Other sources tried (27 December)
No new COSCO SHIPPING Lines ship came out of these.

| Source | Result |
|---|---|
| Lloyd's and DNV name searches (COSCO, CSCL, XIN) | Nothing that was not already listed |
| US Coast Guard name search (COSCO, CSCL) | Mostly old names. The ships have since been renamed or sold, or are already listed here |
| [COSCO booking vessel lookup](https://elines.coscoshipping.com/ebusiness/sailingSchedule/searchByVesselName) | Includes old names and partners' ships, so it cannot show who operates a ship. Nothing new |
| [Tokyo MOU](https://apcis.tmou.org) | Needs a CAPTCHA, so you would have to search it |
| [Paris MOU](https://parismou.org/inspection-database/inspection-search) | Has an anti-bot check, so you would have to search it |

### 8.4 How ships were found
[COSCO Shipping Lines' vessel list](https://lines.coscoshipping.com/home/Services/ship/0) and [Seaspan's fleet page](https://www.seaspancorp.com/operating-fleet/), matched to IMO numbers by name and checked against build year and length. Particulars came from ITU, US Coast Guard, EU MRV, CCS and DNV records.

## 9. Charter sources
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

## 10. Second-source checks
- **Seaspan charters:** every Seaspan ship relies on Seaspan's undated fleet page. Try Seaspan's annual report (20-F) on [SEC EDGAR](https://www.sec.gov/edgar/search/), or Equasis.
- **Fan Ya Guang Zhou and Fan Ya Tian Jin:** the Coast Guard has these IMO numbers under older names. Try Equasis. ITU gives Fan Ya Tian Jin's IMO record the name SCT VIETNAM (section 5.2).
- **Earlier VesselFinder check:** before the full run, VesselFinder agreed with the 10 IMO numbers matched by name only, and with the 36 MMSI numbers taken from ITU records with no IMO number.

## 11. Ships to check in GISIS

GISIS is the IMO ship-particulars database. A lookup there could supply or source seven properties: MMSI (P587), flag (P8047), official name (P1448), owner (P127), call sign (P2317), gross tonnage (P1093) and [build date](https://www.wikidata.org/wiki/Property:P571) (inception, P571). A property counts here if Wikidata has no statement for it (**missing**), or has one with no reference (**unsourced**). Ships are sorted by how many of the seven could be filled, most first. Each IMO links to its GISIS record. GISIS has been captured for twelve ships (section 7.3), and the other ships have not been queried, since GISIS needs manual access. The links below go to each ship's GISIS page for manual lookup.

Owner is missing on 209 ships and build date (P571) on 206. Flag is present and referenced on every ship. 84 MMSI, name, call sign and GT values have no reference.

| # | Ship | GISIS lookup | Wikidata | MMSI | Flag | Name | Owner | Call sign | GT | [Build date](https://www.wikidata.org/wiki/Property:P571) | To fill |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | COSCO Antwerp | [9246396](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9246396) | [Q83575554](https://www.wikidata.org/wiki/Q83575554) | — | — | — | missing | unsourced | unsourced | missing | 4 |
| 2 | CSCL Globe | [9695121](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9695121) | [Q18018931](https://www.wikidata.org/wiki/Q18018931) | — | — | unsourced | missing | — | unsourced | missing | 4 |
| 3 | CSCL Indian Ocean | [9695157](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9695157) | [Q30688904](https://www.wikidata.org/wiki/Q30688904) | — | — | unsourced | missing | — | unsourced | missing | 4 |
| 4 | CSCL Mercury | [9467275](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9467275) | [Q52379439](https://www.wikidata.org/wiki/Q52379439) | — | — | unsourced | missing | — | unsourced | missing | 4 |
| 5 | CSCL Star | [9466867](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9466867) | [Q52379429](https://www.wikidata.org/wiki/Q52379429) | — | — | unsourced | missing | — | unsourced | missing | 4 |
| 6 | Areopolis | [9222467](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9222467) | [Q84265910](https://www.wikidata.org/wiki/Q84265910) | — | — | — | missing | — | unsourced | missing | 3 |
| 7 | Cosco Kaohsiung | [9355563](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9355563) | [Q52377384](https://www.wikidata.org/wiki/Q52377384) | — | — | unsourced | missing | — | — | missing | 3 |
| 8 | Cosco Malaysia | [9448774](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448774) | [Q86062331](https://www.wikidata.org/wiki/Q86062331) | — | — | unsourced | missing | — | — | missing | 3 |
| 9 | Cosco Philippines | [9448762](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448762) | [Q86062329](https://www.wikidata.org/wiki/Q86062329) | — | — | unsourced | missing | — | — | missing | 3 |
| 10 | COSCO Shipping Star | [9795658](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9795658) | [Q104378071](https://www.wikidata.org/wiki/Q104378071) | — | — | — | missing | — | unsourced | missing | 3 |
| 11 | COSCO Shipping Volga | [9731925](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9731925) | [Q104035968](https://www.wikidata.org/wiki/Q104035968) | — | — | — | missing | — | unsourced | missing | 3 |
| 12 | CSCL Arctic Ocean | [9695169](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9695169) | [Q30688907](https://www.wikidata.org/wiki/Q30688907) | — | — | unsourced | missing | — | — | missing | 3 |
| 13 | CSCL Asia | [9285976](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9285976) | [Q2027712](https://www.wikidata.org/wiki/Q2027712) | — | — | unsourced | missing | — | — | missing | 3 |
| 14 | CSCL Mars | [9467287](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9467287) | [Q52379445](https://www.wikidata.org/wiki/Q52379445) | — | — | unsourced | missing | — | — | missing | 3 |
| 15 | CSCL Neptune | [9467316](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9467316) | [Q84262450](https://www.wikidata.org/wiki/Q84262450) | — | — | — | missing | — | unsourced | missing | 3 |
| 16 | CSCL Pacific Ocean | [9695133](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9695133) | [Q52380776](https://www.wikidata.org/wiki/Q52380776) | — | — | — | missing | — | unsourced | missing | 3 |
| 17 | CSCL Saturn | [9467299](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9467299) | [Q52379448](https://www.wikidata.org/wiki/Q52379448) | — | — | unsourced | missing | — | — | missing | 3 |
| 18 | CSCL Venus | [9467251](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9467251) | [Q52379437](https://www.wikidata.org/wiki/Q52379437) | — | — | — | missing | — | unsourced | missing | 3 |
| 19 | Fan Ya Guang Zhou | [9302580](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9302580) | [Q105303472](https://www.wikidata.org/wiki/Q105303472) | unsourced | — | — | missing | — | — | missing | 3 |
| 20 | Fan Ya Tian Jin | [9295359](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9295359) | [Q117024674](https://www.wikidata.org/wiki/Q117024674) | unsourced | — | — | missing | — | — | missing | 3 |
| 21 | Fei Yun He | [9223760](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9223760) | [Q117023008](https://www.wikidata.org/wiki/Q117023008) | unsourced | — | — | missing | — | — | missing | 3 |
| 22 | Lakonia | [9248679](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9248679) | [Q83632238](https://www.wikidata.org/wiki/Q83632238) | — | — | — | missing | — | unsourced | missing | 3 |
| 23 | Ling Yun He | [9223772](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9223772) | [Q117023009](https://www.wikidata.org/wiki/Q117023009) | unsourced | — | — | missing | — | — | missing | 3 |
| 24 | Qing Yun He | [9214513](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9214513) | [Q117022842](https://www.wikidata.org/wiki/Q117022842) | unsourced | — | — | missing | — | — | missing | 3 |
| 25 | Teng Yun He | [9223758](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9223758) | [Q117023007](https://www.wikidata.org/wiki/Q117023007) | unsourced | — | — | missing | — | — | missing | 3 |
| 26 | Tian An He | [9400564](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9400564) | [Q85981183](https://www.wikidata.org/wiki/Q85981183) | — | — | unsourced | missing | — | — | missing | 3 |
| 27 | Tian Bao He | [9390616](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9390616) | [Q52378104](https://www.wikidata.org/wiki/Q52378104) | unsourced | — | — | missing | — | — | missing | 3 |
| 28 | Tian Chang He | [9300324](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9300324) | [Q105303324](https://www.wikidata.org/wiki/Q105303324) | unsourced | — | — | missing | — | — | missing | 3 |
| 29 | Tian Fu He | [9437567](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9437567) | [Q105767635](https://www.wikidata.org/wiki/Q105767635) | unsourced | — | — | missing | — | — | missing | 3 |
| 30 | Tian Jin He | [9437531](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9437531) | [Q86061184](https://www.wikidata.org/wiki/Q86061184) | — | — | unsourced | missing | — | — | missing | 3 |
| 31 | Tian Kang He | [9400576](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9400576) | [Q85981188](https://www.wikidata.org/wiki/Q85981188) | — | — | unsourced | missing | — | — | missing | 3 |
| 32 | Tian Li He | [9400552](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9400552) | [Q86059405](https://www.wikidata.org/wiki/Q86059405) | — | — | unsourced | missing | — | — | missing | 3 |
| 33 | Tian Qing He | [9437555](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9437555) | [Q86061189](https://www.wikidata.org/wiki/Q86061189) | — | — | unsourced | missing | — | — | missing | 3 |
| 34 | Tian Sheng He | [9437543](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9437543) | [Q86061186](https://www.wikidata.org/wiki/Q86061186) | — | — | unsourced | missing | — | — | missing | 3 |
| 35 | Tian Shun He | [9300312](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9300312) | [Q105303321](https://www.wikidata.org/wiki/Q105303321) | unsourced | — | — | missing | — | — | missing | 3 |
| 36 | Tian Xing He | [9400526](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9400526) | [Q105767074](https://www.wikidata.org/wiki/Q105767074) | unsourced | — | — | missing | — | — | missing | 3 |
| 37 | Tian Xiu He | [9400540](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9400540) | [Q86059403](https://www.wikidata.org/wiki/Q86059403) | — | — | unsourced | missing | — | — | missing | 3 |
| 38 | Tian Yun He | [9400514](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9400514) | [Q105767073](https://www.wikidata.org/wiki/Q105767073) | unsourced | — | — | missing | — | — | missing | 3 |
| 39 | Ulsan | [9243306](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9243306) | [Q84260510](https://www.wikidata.org/wiki/Q84260510) | — | — | — | missing | — | unsourced | missing | 3 |
| 40 | Volans | [9430777](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9430777) | [Q84262096](https://www.wikidata.org/wiki/Q84262096) | — | — | — | missing | — | unsourced | missing | 3 |
| 41 | Xin Bei Lun | [9309966](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9309966) | [Q105321701](https://www.wikidata.org/wiki/Q105321701) | unsourced | — | — | missing | — | — | missing | 3 |
| 42 | Xin Cang Zhou | [9523093](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523093) | [Q117025648](https://www.wikidata.org/wiki/Q117025648) | unsourced | — | — | missing | — | — | missing | 3 |
| 43 | Xin Chang Sha | [9312559](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9312559) | [Q83489388](https://www.wikidata.org/wiki/Q83489388) | — | — | unsourced | missing | — | — | missing | 3 |
| 44 | Xin Chi Wan | [9304772](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9304772) | [Q105321514](https://www.wikidata.org/wiki/Q105321514) | unsourced | — | — | missing | — | — | missing | 3 |
| 45 | Xin Chong Qing | [9262118](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9262118) | [Q117024080](https://www.wikidata.org/wiki/Q117024080) | unsourced | — | — | missing | — | — | missing | 3 |
| 46 | Xin Da Lian | [9234331](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9234331) | [Q117023624](https://www.wikidata.org/wiki/Q117023624) | unsourced | — | — | missing | — | — | missing | 3 |
| 47 | Xin Dan Dong | [9312597](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9312597) | [Q105333751](https://www.wikidata.org/wiki/Q105333751) | unsourced | — | — | missing | — | — | missing | 3 |
| 48 | Xin Fang Cheng | [9309930](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9309930) | [Q105321698](https://www.wikidata.org/wiki/Q105321698) | unsourced | — | — | missing | — | — | missing | 3 |
| 49 | Xin Fei Zhou | [9337937](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9337937) | [Q105765028](https://www.wikidata.org/wiki/Q105765028) | unsourced | — | — | missing | — | — | missing | 3 |
| 50 | Xin Fu Zhou | [9304796](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9304796) | [Q52375125](https://www.wikidata.org/wiki/Q52375125) | unsourced | — | — | missing | — | — | missing | 3 |
| 51 | Xin Hai Kou | [9309954](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9309954) | [Q105321700](https://www.wikidata.org/wiki/Q105321700) | unsourced | — | — | missing | — | — | missing | 3 |
| 52 | Xin Hang Zhou | [9523017](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523017) | [Q117025643](https://www.wikidata.org/wiki/Q117025643) | unsourced | — | — | missing | — | — | missing | 3 |
| 53 | Xin Hui Zhou | [9523108](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523108) | [Q117025649](https://www.wikidata.org/wiki/Q117025649) | unsourced | — | — | missing | — | — | missing | 3 |
| 54 | Xin Lan Zhou | [9523031](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523031) | [Q117025645](https://www.wikidata.org/wiki/Q117025645) | unsourced | — | — | missing | — | — | missing | 3 |
| 55 | Xin Nan Sha | [9310056](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9310056) | [Q105333652](https://www.wikidata.org/wiki/Q105333652) | unsourced | — | — | missing | — | — | missing | 3 |
| 56 | Xin Ning Bo | [9270464](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9270464) | [Q117024187](https://www.wikidata.org/wiki/Q117024187) | unsourced | — | — | missing | — | — | missing | 3 |
| 57 | Xin Ou Zhou | [9337913](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9337913) | [Q105765027](https://www.wikidata.org/wiki/Q105765027) | unsourced | — | — | missing | — | — | missing | 3 |
| 58 | Xin Pu Dong | [9270440](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9270440) | [Q117024186](https://www.wikidata.org/wiki/Q117024186) | unsourced | — | — | missing | — | — | missing | 3 |
| 59 | Xin Qin Huang Dao | [9304784](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9304784) | [Q26884315](https://www.wikidata.org/wiki/Q26884315) | unsourced | — | — | missing | — | — | missing | 3 |
| 60 | Xin Qin Zhou | [9523005](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523005) | [Q117025642](https://www.wikidata.org/wiki/Q117025642) | unsourced | — | — | missing | — | — | missing | 3 |
| 61 | Xin Qing Dao | [9270452](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9270452) | [Q52353549](https://www.wikidata.org/wiki/Q52353549) | unsourced | — | — | missing | — | — | missing | 3 |
| 62 | Xin Quan Zhou | [9310032](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9310032) | [Q105333651](https://www.wikidata.org/wiki/Q105333651) | unsourced | — | — | missing | — | — | missing | 3 |
| 63 | Xin Ri Zhao | [9312561](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9312561) | [Q105333746](https://www.wikidata.org/wiki/Q105333746) | unsourced | — | — | missing | — | — | missing | 3 |
| 64 | Xin Shan Tou | [9309942](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9309942) | [Q105321699](https://www.wikidata.org/wiki/Q105321699) | unsourced | — | — | missing | — | — | missing | 3 |
| 65 | Xin Tai Cang | [9320465](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9320465) | [Q105764415](https://www.wikidata.org/wiki/Q105764415) | unsourced | — | — | missing | — | — | missing | 3 |
| 66 | Xin Tian Jin | [9234343](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9234343) | [Q52351103](https://www.wikidata.org/wiki/Q52351103) | unsourced | — | — | missing | — | — | missing | 3 |
| 67 | Xin Wei Hai | [9312573](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9312573) | [Q105333749](https://www.wikidata.org/wiki/Q105333749) | unsourced | — | — | missing | — | — | missing | 3 |
| 68 | Xin Wen Zhou | [9523043](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523043) | [Q117025646](https://www.wikidata.org/wiki/Q117025646) | unsourced | — | — | missing | — | — | missing | 3 |
| 69 | Xin Wu Han | [9328596](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9328596) | [Q105764682](https://www.wikidata.org/wiki/Q105764682) | unsourced | — | — | missing | — | — | missing | 3 |
| 70 | Xin Xia Men | [9270476](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9270476) | [Q117024189](https://www.wikidata.org/wiki/Q117024189) | unsourced | — | — | missing | — | — | missing | 3 |
| 71 | Xin Xu Zhou | [9523081](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523081) | [Q117025647](https://www.wikidata.org/wiki/Q117025647) | unsourced | — | — | missing | — | — | missing | 3 |
| 72 | Xin Ya Zhou | [9334935](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9334935) | [Q52375909](https://www.wikidata.org/wiki/Q52375909) | unsourced | — | — | missing | — | — | missing | 3 |
| 73 | Xin Yan Tai | [9304801](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9304801) | [Q105321515](https://www.wikidata.org/wiki/Q105321515) | unsourced | — | — | missing | — | — | missing | 3 |
| 74 | Xin Yang Shan | [9310020](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9310020) | [Q105333650](https://www.wikidata.org/wiki/Q105333650) | unsourced | — | — | missing | — | — | missing | 3 |
| 75 | Xin Ying Kou | [9312585](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9312585) | [Q105333750](https://www.wikidata.org/wiki/Q105333750) | unsourced | — | — | missing | — | — | missing | 3 |
| 76 | Xin Zhan Jiang | [9378814](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9378814) | [Q85974098](https://www.wikidata.org/wiki/Q85974098) | — | — | unsourced | missing | — | — | missing | 3 |
| 77 | Xin Zheng Zhou | [9523029](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9523029) | [Q117025644](https://www.wikidata.org/wiki/Q117025644) | unsourced | — | — | missing | — | — | missing | 3 |
| 78 | Beijing | [9308508](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9308508) | [Q5173862](https://www.wikidata.org/wiki/Q5173862) | — | — | — | missing | — | — | missing | 2 |
| 79 | Caiyunhe | [9228758](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9228758) | [Q117023107](https://www.wikidata.org/wiki/Q117023107) | — | — | — | missing | — | — | missing | 2 |
| 80 | COSCO Aden | [9484003](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484003) | [Q84262595](https://www.wikidata.org/wiki/Q84262595) | — | — | — | missing | — | — | missing | 2 |
| 81 | COSCO Africa | [9345439](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9345439) | [Q52376217](https://www.wikidata.org/wiki/Q52376217) | — | — | — | missing | — | — | missing | 2 |
| 82 | COSCO America | [9345427](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9345427) | [Q52376205](https://www.wikidata.org/wiki/Q52376205) | — | — | — | missing | — | — | missing | 2 |
| 83 | COSCO Aqaba | [9518359](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9518359) | [Q117025580](https://www.wikidata.org/wiki/Q117025580) | — | — | — | missing | — | — | missing | 2 |
| 84 | COSCO Ashdod | [9518335](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9518335) | [Q117025578](https://www.wikidata.org/wiki/Q117025578) | — | — | — | missing | — | — | missing | 2 |
| 85 | COSCO Asia | [9345403](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9345403) | [Q105765296](https://www.wikidata.org/wiki/Q105765296) | — | — | — | missing | — | — | missing | 2 |
| 86 | COSCO Auckland | [9484261](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484261) | [Q84262597](https://www.wikidata.org/wiki/Q84262597) | — | — | — | missing | — | — | missing | 2 |
| 87 | COSCO Belgium | [9516404](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516404) | [Q52379880](https://www.wikidata.org/wiki/Q52379880) | — | — | — | missing | — | — | missing | 2 |
| 88 | COSCO Boston | [9335173](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9335173) | [Q52375920](https://www.wikidata.org/wiki/Q52375920) | — | — | — | missing | — | — | missing | 2 |
| 89 | COSCO Colombo | [9484285](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484285) | [Q84262602](https://www.wikidata.org/wiki/Q84262602) | — | — | — | missing | — | — | missing | 2 |
| 90 | COSCO Denmark | [9516478](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516478) | [Q83490957](https://www.wikidata.org/wiki/Q83490957) | — | — | — | missing | — | — | missing | 2 |
| 91 | COSCO Durban | [9484297](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484297) | [Q84262603](https://www.wikidata.org/wiki/Q84262603) | — | — | — | missing | — | — | missing | 2 |
| 92 | Cosco England | [9516428](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516428) | [Q52379894](https://www.wikidata.org/wiki/Q52379894) | — | — | — | missing | — | — | missing | 2 |
| 93 | COSCO Europe | [9345415](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9345415) | [Q83570198](https://www.wikidata.org/wiki/Q83570198) | — | — | — | missing | — | — | missing | 2 |
| 94 | COSCO Excellence | [9472189](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9472189) | [Q52379533](https://www.wikidata.org/wiki/Q52379533) | — | — | — | missing | — | — | missing | 2 |
| 95 | COSCO Faith | [9472141](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9472141) | [Q52379517](https://www.wikidata.org/wiki/Q52379517) | — | — | — | missing | — | — | missing | 2 |
| 96 | Cosco Fortune | [9472127](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9472127) | [Q52379507](https://www.wikidata.org/wiki/Q52379507) | — | — | — | missing | — | — | missing | 2 |
| 97 | COSCO Fos | [9484302](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484302) | [Q84262605](https://www.wikidata.org/wiki/Q84262605) | — | — | — | missing | — | — | missing | 2 |
| 98 | Cosco France | [9516416](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516416) | [Q52379888](https://www.wikidata.org/wiki/Q52379888) | — | — | — | missing | — | — | missing | 2 |
| 99 | COSCO Genoa | [9484326](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484326) | [Q84262606](https://www.wikidata.org/wiki/Q84262606) | — | — | — | missing | — | — | missing | 2 |
| 100 | COSCO Haifa | [9484338](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484338) | [Q83640150](https://www.wikidata.org/wiki/Q83640150) | — | — | — | missing | — | — | missing | 2 |
| 101 | COSCO Hellas | [9308510](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9308510) | [Q5173864](https://www.wikidata.org/wiki/Q5173864) | — | — | — | missing | — | — | missing | 2 |
| 102 | COSCO Houston | [9484273](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484273) | [Q84262599](https://www.wikidata.org/wiki/Q84262599) | — | — | — | missing | — | — | missing | 2 |
| 103 | Cosco Indonesia | [9448786](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448786) | [Q83632160](https://www.wikidata.org/wiki/Q83632160) | — | — | — | missing | — | — | missing | 2 |
| 104 | COSCO Istanbul | [9484340](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484340) | [Q105769277](https://www.wikidata.org/wiki/Q105769277) | — | — | — | missing | — | — | missing | 2 |
| 105 | COSCO Italy | [9516454](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516454) | [Q52379900](https://www.wikidata.org/wiki/Q52379900) | — | — | — | missing | — | — | missing | 2 |
| 106 | COSCO Izmir | [9484508](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484508) | [Q105769285](https://www.wikidata.org/wiki/Q105769285) | — | — | — | missing | — | — | missing | 2 |
| 107 | Cosco Japan | [9448748](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448748) | [Q83631971](https://www.wikidata.org/wiki/Q83631971) | — | — | — | missing | — | — | missing | 2 |
| 108 | COSCO Jeddah | [9484352](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484352) | [Q105769278](https://www.wikidata.org/wiki/Q105769278) | — | — | — | missing | — | — | missing | 2 |
| 109 | COSCO Kiku | [9247871](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9247871) | [Q117103303](https://www.wikidata.org/wiki/Q117103303) | — | — | — | missing | — | — | missing | 2 |
| 110 | COSCO Korea | [9448750](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448750) | [Q83639222](https://www.wikidata.org/wiki/Q83639222) | — | — | — | missing | — | — | missing | 2 |
| 111 | Cosco Netherlands | [9516430](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516430) | [Q83489287](https://www.wikidata.org/wiki/Q83489287) | — | — | — | missing | — | — | missing | 2 |
| 112 | COSCO New York | [9335185](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9335185) | [Q83632015](https://www.wikidata.org/wiki/Q83632015) | — | — | — | missing | — | — | missing | 2 |
| 113 | COSCO Oceania | [9334923](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9334923) | [Q83632211](https://www.wikidata.org/wiki/Q83632211) | — | — | — | missing | — | — | missing | 2 |
| 114 | COSCO Pacific | [9355551](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9355551) | [Q105765722](https://www.wikidata.org/wiki/Q105765722) | — | — | — | missing | — | — | missing | 2 |
| 115 | COSCO Piraeus | [9484364](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484364) | [Q143123665](https://www.wikidata.org/wiki/Q143123665) | — | — | — | missing | — | — | missing | 2 |
| 116 | COSCO Portugal | [9516466](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516466) | [Q83490575](https://www.wikidata.org/wiki/Q83490575) | — | — | — | missing | — | — | missing | 2 |
| 117 | Cosco Prince Rupert | [9448803](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448803) | [Q83592432](https://www.wikidata.org/wiki/Q83592432) | — | — | — | missing | — | — | missing | 2 |
| 118 | COSCO Santos | [9484376](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484376) | [Q105769279](https://www.wikidata.org/wiki/Q105769279) | — | — | — | missing | — | — | missing | 2 |
| 119 | COSCO Sao Paulo | [9484388](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484388) | [Q105769280](https://www.wikidata.org/wiki/Q105769280) | — | — | — | missing | — | — | missing | 2 |
| 120 | COSCO Shanghai | [9221097](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9221097) | [Q83583085](https://www.wikidata.org/wiki/Q83583085) | — | — | — | missing | — | — | missing | 2 |
| 121 | COSCO Shipping Alps | [9757864](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9757864) | [Q83493255](https://www.wikidata.org/wiki/Q83493255) | — | — | — | missing | — | — | missing | 2 |
| 122 | Cosco Shipping Andes | [9757888](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9757888) | [Q83651959](https://www.wikidata.org/wiki/Q83651959) | — | — | — | missing | — | — | missing | 2 |
| 123 | COSCO Shipping Aquarius | [9789623](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9789623) | [Q125258030](https://www.wikidata.org/wiki/Q125258030) | — | — | — | missing | — | — | missing | 2 |
| 124 | COSCO Shipping Argentina | [9945849](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945849) | [Q143123668](https://www.wikidata.org/wiki/Q143123668) | — | — | — | missing | — | — | missing | 2 |
| 125 | COSCO Shipping Aries | [9783497](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783497) | [Q83492965](https://www.wikidata.org/wiki/Q83492965) | — | — | — | missing | — | — | missing | 2 |
| 126 | Cosco Shipping Azalea | [9785756](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785756) | [Q83493608](https://www.wikidata.org/wiki/Q83493608) | — | — | — | missing | — | — | missing | 2 |
| 127 | COSCO Shipping Brazil | [9945837](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945837) | [Q143123686](https://www.wikidata.org/wiki/Q143123686) | — | — | — | missing | — | — | missing | 2 |
| 128 | COSCO Shipping Camellia | [9785782](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785782) | [Q143123663](https://www.wikidata.org/wiki/Q143123663) | — | — | — | missing | — | — | missing | 2 |
| 129 | COSCO Shipping Capricorn | [9783514](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783514) | [Q83493177](https://www.wikidata.org/wiki/Q83493177) | — | — | — | missing | — | — | missing | 2 |
| 130 | COSCO Shipping Carnation | [9945904](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945904) | [Q143123651](https://www.wikidata.org/wiki/Q143123651) | — | — | — | missing | — | — | missing | 2 |
| 131 | COSCO Shipping Chile | [9945887](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945887) | [Q143123676](https://www.wikidata.org/wiki/Q143123676) | — | — | — | missing | — | — | missing | 2 |
| 132 | Cosco Shipping Danube | [9731913](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9731913) | [Q83651939](https://www.wikidata.org/wiki/Q83651939) | — | — | — | missing | — | — | missing | 2 |
| 133 | Cosco Shipping Denali | [9757876](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9757876) | [Q83648421](https://www.wikidata.org/wiki/Q83648421) | — | — | — | missing | — | — | missing | 2 |
| 134 | COSCO Shipping Galaxy | [9795634](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9795634) | [Q136929228](https://www.wikidata.org/wiki/Q136929228) | — | — | — | missing | — | — | missing | 2 |
| 135 | COSCO Shipping Gemini | [9783526](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783526) | [Q83648424](https://www.wikidata.org/wiki/Q83648424) | — | — | — | missing | — | — | missing | 2 |
| 136 | COSCO Shipping Himalayas | [9757840](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9757840) | [Q83492888](https://www.wikidata.org/wiki/Q83492888) | — | — | — | missing | — | — | missing | 2 |
| 137 | COSCO Shipping Jasmine | [9785768](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785768) | [Q143123660](https://www.wikidata.org/wiki/Q143123660) | — | — | — | missing | — | — | missing | 2 |
| 138 | COSCO Shipping Kilimanjaro | [9757852](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9757852) | [Q84255107](https://www.wikidata.org/wiki/Q84255107) | — | — | — | missing | — | — | missing | 2 |
| 139 | COSCO Shipping Leo | [9783502](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783502) | [Q83493265](https://www.wikidata.org/wiki/Q83493265) | — | — | — | missing | — | — | missing | 2 |
| 140 | COSCO Shipping Libra | [9783538](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783538) | [Q83648427](https://www.wikidata.org/wiki/Q83648427) | — | — | — | missing | — | — | missing | 2 |
| 141 | COSCO Shipping Lily | [9945928](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945928) | [Q143123653](https://www.wikidata.org/wiki/Q143123653) | — | — | — | missing | — | — | missing | 2 |
| 142 | COSCO Shipping Lotus | [9785811](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785811) | [Q143002608](https://www.wikidata.org/wiki/Q143002608) | — | — | — | missing | — | — | missing | 2 |
| 143 | COSCO Shipping Mexico | [9945863](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945863) | [Q143123688](https://www.wikidata.org/wiki/Q143123688) | — | — | — | missing | — | — | missing | 2 |
| 144 | Cosco Shipping Nebula | [9795622](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9795622) | [Q83493340](https://www.wikidata.org/wiki/Q83493340) | — | — | — | missing | — | — | missing | 2 |
| 145 | COSCO Shipping Orchid | [9785770](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785770) | [Q143123690](https://www.wikidata.org/wiki/Q143123690) | — | — | — | missing | — | — | missing | 2 |
| 146 | COSCO Shipping Panama | [9945916](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945916) | [Q143123681](https://www.wikidata.org/wiki/Q143123681) | — | — | — | missing | — | — | missing | 2 |
| 147 | COSCO Shipping Peony | [9785744](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785744) | [Q143123657](https://www.wikidata.org/wiki/Q143123657) | — | — | — | missing | — | — | missing | 2 |
| 148 | COSCO Shipping Peru | [9945875](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945875) | [Q143123674](https://www.wikidata.org/wiki/Q143123674) | — | — | — | missing | — | — | missing | 2 |
| 149 | Cosco Shipping Pisces | [9789647](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9789647) | [Q83493578](https://www.wikidata.org/wiki/Q83493578) | — | — | — | missing | — | — | missing | 2 |
| 150 | COSCO Shipping Planet | [9795660](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9795660) | [Q104378072](https://www.wikidata.org/wiki/Q104378072) | — | — | — | missing | — | — | missing | 2 |
| 151 | COSCO Shipping Rhine | [9731951](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9731951) | [Q101925008](https://www.wikidata.org/wiki/Q101925008) | — | — | — | missing | — | — | missing | 2 |
| 152 | Cosco Shipping Rose | [9785809](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785809) | [Q83493498](https://www.wikidata.org/wiki/Q83493498) | — | — | — | missing | — | — | missing | 2 |
| 153 | COSCO Shipping Sagittarius | [9783473](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783473) | [Q63384636](https://www.wikidata.org/wiki/Q63384636) | — | — | — | missing | — | — | missing | 2 |
| 154 | COSCO Shipping Scorpio | [9789635](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9789635) | [Q83648431](https://www.wikidata.org/wiki/Q83648431) | — | — | — | missing | — | — | missing | 2 |
| 155 | COSCO Shipping Seine | [9731949](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9731949) | [Q104035969](https://www.wikidata.org/wiki/Q104035969) | — | — | — | missing | — | — | missing | 2 |
| 156 | COSCO Shipping Taurus | [9783459](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783459) | [Q83493063](https://www.wikidata.org/wiki/Q83493063) | — | — | — | missing | — | — | missing | 2 |
| 157 | COSCO Shipping Thames | [9731937](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9731937) | [Q143123692](https://www.wikidata.org/wiki/Q143123692) | — | — | — | missing | — | — | missing | 2 |
| 158 | COSCO Shipping Universe | [9795610](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9795610) | [Q83493201](https://www.wikidata.org/wiki/Q83493201) | — | — | — | missing | — | — | missing | 2 |
| 159 | COSCO Shipping Uruguay | [9945851](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945851) | [Q143123671](https://www.wikidata.org/wiki/Q143123671) | — | — | — | missing | — | — | missing | 2 |
| 160 | COSCO Shipping Virgo | [9783461](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9783461) | [Q83493137](https://www.wikidata.org/wiki/Q83493137) | — | — | — | missing | — | — | missing | 2 |
| 161 | COSCO Shipping Yangpu | [9945899](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945899) | [Q143123679](https://www.wikidata.org/wiki/Q143123679) | — | — | — | missing | — | — | missing | 2 |
| 162 | COSCO Spain | [9516442](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9516442) | [Q52379896](https://www.wikidata.org/wiki/Q52379896) | — | — | — | missing | — | — | missing | 2 |
| 163 | COSCO Surabaya | [9518347](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9518347) | [Q117025579](https://www.wikidata.org/wiki/Q117025579) | — | — | — | missing | — | — | missing | 2 |
| 164 | COSCO Taicang | [9355575](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9355575) | [Q83638049](https://www.wikidata.org/wiki/Q83638049) | — | — | — | missing | — | — | missing | 2 |
| 165 | COSCO Thailand | [9448798](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448798) | [Q52379238](https://www.wikidata.org/wiki/Q52379238) | — | — | — | missing | — | — | missing | 2 |
| 166 | COSCO Valencia | [9484390](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484390) | [Q105769281](https://www.wikidata.org/wiki/Q105769281) | — | — | — | missing | — | — | missing | 2 |
| 167 | COSCO Venice | [9484405](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484405) | [Q105769282](https://www.wikidata.org/wiki/Q105769282) | — | — | — | missing | — | — | missing | 2 |
| 168 | COSCO Vietnam | [9448815](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9448815) | [Q83641795](https://www.wikidata.org/wiki/Q83641795) | — | — | — | missing | — | — | missing | 2 |
| 169 | COSCO Wellington | [9484417](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9484417) | [Q105769283](https://www.wikidata.org/wiki/Q105769283) | — | — | — | missing | — | — | missing | 2 |
| 170 | CSCL Atlantic Ocean | [9695145](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9695145) | [Q52380781](https://www.wikidata.org/wiki/Q52380781) | — | — | — | missing | — | — | missing | 2 |
| 171 | CSCL Autumn | [9645891](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645891) | [Q84263862](https://www.wikidata.org/wiki/Q84263862) | — | — | — | missing | — | — | missing | 2 |
| 172 | CSCL Bohai Sea | [9645889](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645889) | [Q84263886](https://www.wikidata.org/wiki/Q84263886) | — | — | — | missing | — | — | missing | 2 |
| 173 | CSCL East China Sea | [9645918](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645918) | [Q84263865](https://www.wikidata.org/wiki/Q84263865) | — | — | — | missing | — | — | missing | 2 |
| 174 | CSCL Jupiter | [9467263](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9467263) | [Q65441135](https://www.wikidata.org/wiki/Q65441135) | — | — | — | missing | — | — | missing | 2 |
| 175 | CSCL South China Sea | [9645920](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645920) | [Q84263867](https://www.wikidata.org/wiki/Q84263867) | — | — | — | missing | — | — | missing | 2 |
| 176 | CSCL Spring | [9645853](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645853) | [Q84263881](https://www.wikidata.org/wiki/Q84263881) | — | — | — | missing | — | — | missing | 2 |
| 177 | CSCL Summer | [9645865](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645865) | [Q83631997](https://www.wikidata.org/wiki/Q83631997) | — | — | — | missing | — | — | missing | 2 |
| 178 | CSCL Uranus | [9467304](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9467304) | [Q52379457](https://www.wikidata.org/wiki/Q52379457) | — | — | — | missing | — | — | missing | 2 |
| 179 | CSCL Winter | [9645877](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645877) | [Q84263884](https://www.wikidata.org/wiki/Q84263884) | — | — | — | missing | — | — | missing | 2 |
| 180 | CSCL Yellow Sea | [9645906](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9645906) | [Q84263863](https://www.wikidata.org/wiki/Q84263863) | — | — | — | missing | — | — | missing | 2 |
| 181 | Fengyunhe | [9160712](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9160712) | [Q117082475](https://www.wikidata.org/wiki/Q117082475) | — | — | — | missing | — | — | missing | 2 |
| 182 | Jinyunhe | [9228746](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9228746) | [Q117023106](https://www.wikidata.org/wiki/Q117023106) | — | — | — | missing | — | — | missing | 2 |
| 183 | Miyunhe | [9228772](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9228772) | [Q117023110](https://www.wikidata.org/wiki/Q117023110) | — | — | — | missing | — | — | missing | 2 |
| 184 | Qiyunhe | [9228760](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9228760) | [Q117023109](https://www.wikidata.org/wiki/Q117023109) | — | — | — | missing | — | — | missing | 2 |
| 185 | Seaspan Harmony | [9472177](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9472177) | [Q52379529](https://www.wikidata.org/wiki/Q52379529) | — | — | — | missing | — | — | missing | 2 |
| 186 | Seaspan Hope | [9472165](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9472165) | [Q52379523](https://www.wikidata.org/wiki/Q52379523) | — | — | — | missing | — | — | missing | 2 |
| 187 | SHANGHAI | [9305570](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9305570) | [Q1024166](https://www.wikidata.org/wiki/Q1024166) | — | — | — | missing | — | unsourced | — | 2 |
| 188 | Songyunhe | [9160700](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9160700) | [Q117082474](https://www.wikidata.org/wiki/Q117082474) | — | — | — | missing | — | — | missing | 2 |
| 189 | TAMPA I | [9196840](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9196840) | [Q83488297](https://www.wikidata.org/wiki/Q83488297) | — | — | — | missing | — | unsourced | — | 2 |
| 190 | Tian Long He | [9400538](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9400538) | [Q83631883](https://www.wikidata.org/wiki/Q83631883) | — | — | — | missing | — | — | missing | 2 |
| 191 | Tian You | [9823625](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9823625) | [Q97578340](https://www.wikidata.org/wiki/Q97578340) | — | — | — | missing | — | — | missing | 2 |
| 192 | Xin Beijing | [9314246](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9314246) | [Q8044473](https://www.wikidata.org/wiki/Q8044473) | — | — | — | missing | — | — | missing | 2 |
| 193 | Xin Chang Shu | [9304813](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9304813) | [Q83607213](https://www.wikidata.org/wiki/Q83607213) | — | — | — | missing | — | — | missing | 2 |
| 194 | Xin Da Yang Zhou | [9337949](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9337949) | [Q83631262](https://www.wikidata.org/wiki/Q83631262) | — | — | — | missing | — | — | missing | 2 |
| 195 | Xin Hong Kong | [9314222](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9314222) | [Q83575873](https://www.wikidata.org/wiki/Q83575873) | — | — | — | missing | — | — | missing | 2 |
| 196 | Xin Huang Pu | [9310044](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9310044) | [Q83639931](https://www.wikidata.org/wiki/Q83639931) | — | — | — | missing | — | — | missing | 2 |
| 197 | Xin Lian Yun Gang | [9234355](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9234355) | [Q83626433](https://www.wikidata.org/wiki/Q83626433) | — | — | — | missing | — | — | missing | 2 |
| 198 | Xin Los Angeles | [9307217](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9307217) | [Q4053391](https://www.wikidata.org/wiki/Q4053391) | — | — | — | missing | — | — | missing | 2 |
| 199 | Xin Mei Zhou | [9337925](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9337925) | [Q83631986](https://www.wikidata.org/wiki/Q83631986) | — | — | — | missing | — | — | missing | 2 |
| 200 | Xin Nan Tong | [9262132](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9262132) | [Q83632012](https://www.wikidata.org/wiki/Q83632012) | — | — | — | missing | — | — | missing | 2 |
| 201 | Xin Shanghai | [9307231](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9307231) | [Q52375174](https://www.wikidata.org/wiki/Q52375174) | — | — | — | missing | — | — | missing | 2 |
| 202 | Xin Su Zhou | [9262144](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9262144) | [Q83632216](https://www.wikidata.org/wiki/Q83632216) | — | — | — | missing | — | — | missing | 2 |
| 203 | Xin Yan Tian | [9234367](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9234367) | [Q83626430](https://www.wikidata.org/wiki/Q83626430) | — | — | — | missing | — | — | missing | 2 |
| 204 | Xin Yang Pu | [9320477](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9320477) | [Q11082034](https://www.wikidata.org/wiki/Q11082034) | — | — | — | missing | — | — | missing | 2 |
| 205 | Xin Yang Zhou | [9262120](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9262120) | [Q83637073](https://www.wikidata.org/wiki/Q83637073) | — | — | — | missing | — | — | missing | 2 |
| 206 | Xin Zhang Zhou | [9328601](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9328601) | [Q83490074](https://www.wikidata.org/wiki/Q83490074) | — | — | — | missing | — | — | missing | 2 |
| 207 | Yantian | [9305594](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9305594) | [Q83489987](https://www.wikidata.org/wiki/Q83489987) | — | — | — | missing | — | — | missing | 2 |
| 208 | COSCO Shipping Sakura | [9785794](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9785794) | [Q143002616](https://www.wikidata.org/wiki/Q143002616) | — | — | — | missing | — | — | — | 1 |
| 209 | COSCO Shipping Solar | [9795646](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9795646) | [Q104378070](https://www.wikidata.org/wiki/Q104378070) | — | — | — | — | — | — | missing | 1 |
| 210 | YANTIAN I | [9305582](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9305582) | [Q52375137](https://www.wikidata.org/wiki/Q52375137) | — | — | — | missing | — | — | — | 1 |

