# ZIM fleet review: ships that need information or a manual lookup


Updated 30 December 2026. This report lists only the ships that still have missing information or need a manual lookup. Earlier versions, with the full source notes, are in git history (commit `d47154e` and earlier).

Sources used: IACS vessels in class, DNV, US Coast Guard PSIX, ITU MARS, Bureau Veritas, Lloyd's Register, ABS, Korean Register, ClassNK, RINA, IMO GISIS (user upload), VesselFinder, EU MRV, Wikidata, and EconDB (user upload, used only to fill gaps and marked as a secondary source). Equasis is blocked this week.

> **Status note (31 December):** Sections 1 to 13 record the work as it was done, and some figures in them predate later batches. Sections 14 to 17 are the current review: every ship with an IMO, the data pulls still needed by place, the IACS check, and the ships without an IMO. Where a section and sections 14 to 17 disagree, use sections 14 to 17.

## 1. Our 74 ships: missing fields


22 of 74 ships have at least one field with no source yet. Fields counted: class society, class status, operator (Wikidata), owner, manager, builder, deadweight, vessel type.

| Ship | IMO | Missing fields | Lookup needed |
|---|---|---|---|
| Antwerp | 9398448 | class society, class status | class register |
| Carmel I | 9395927 | operator (Wikidata) | operator source |
| Four Star | 9280835 | class society, class status, owner, manager (register), builder / yard, vessel type | class register, manager (Equasis substitute or MRV), owner (Equasis substitute), register particulars, yard (GISIS or yard list). Broken up 2019-04-20 (GISIS): remove from ZIM list; Wikidata Q52354063 needs an end date |
| Jamaica (ZLD) | 9403229 | operator (Wikidata) | operator source |
| Mississippi | 9954187 | operator (Wikidata) | operator source |
| Nestos (ex ZIM Yangtze) | 9954175 | operator (Wikidata) | operator source |
| ZIM Alabama | 9677026 | operator (Wikidata) | operator source |
| ZIM Aries | 9963217 | operator (Wikidata), manager (register) | manager (Equasis substitute or MRV), operator source |
| ZIM Bangkok | 9936525 | operator (Wikidata) | operator source |
| ZIM Canada | 9945485 | manager (register), deadweight | manager (Equasis substitute or MRV), register particulars (VesselFinder lead 132069 t, not a reference) |
| ZIM Gemini | 9963229 | operator (Wikidata), manager (register) | manager (Equasis substitute or MRV), operator source |
| ZIM Norfolk | 9710220 | operator (Wikidata) | operator source |
| ZIM Savannah | 9250971 | operator (Wikidata) | operator source |
| ZIM Scorpio | 9963231 | operator (Wikidata), manager (register) | manager (Equasis substitute or MRV), operator source |
| ZIM Shekou | 9322322 | operator (Wikidata), builder / yard | operator source, yard (GISIS or yard list) |
| ZIM Sparrow | 9960497 | operator (Wikidata) | operator source |
| ZIM Thailand | 9936513 | operator (Wikidata) | operator source |
| ZIM USA | 9945473 | manager (register) | manager (Equasis substitute or MRV) |
| ZIM Vancouver | 9322334 | operator (Wikidata), builder / yard | operator source, yard (GISIS or yard list) |
| ZIM Wilmington | 9699115 | operator (Wikidata), manager (register) | manager (Equasis substitute or MRV), operator source |
| ZIM Xiamen | 9710232 | operator (Wikidata), manager (register) | manager (Equasis substitute or MRV), operator source |
| ZIM Yokohama | 9322346 | operator (Wikidata), manager (register), builder / yard | manager (Equasis substitute or MRV), operator source, yard (GISIS or yard list) |

### Conflicting figures to resolve


Antwerp gross tonnage differs by 64 tonnes (0.06%). It is treated as the same figure, and the more precise Korean Register value (113980.00) is kept, with both sources. The other figures below differ by more than rounding, so both are kept, each with its source. Length pairs are kept separate. Each length is a separate P2043 statement, with P1013 naming what it measures: length overall (Q2358152) for our figures, and a criterion item for the Coast Guard convention length. That criterion item is not yet confirmed, and no qualifier has been added to Wikidata or the QuickStatements file. Coast Guard flags are not dated and may be old, so treat them as leads.

| Ship | IMO | Field | Our figure | Register figure | Source of register figure |
|---|---|---|---|---|---|
| Antwerp | 9398448 | deadweight | 116440 | 90269 | Coast Guard |
| Ningbo | 9398400 | deadweight | 108427 | 84500 | Coast Guard |
| Vela | 9406180 | deadweight | 50420.12 | 56535 | DNV |
| ZIM Albatross | 9960540 | deadweight | 63055 | 69000 | Coast Guard |
| ZIM Asia | 9464716 | deadweight | 54308 | 52360 | Coast Guard |
| ZIM Coral | 9967964 | length overall (ours) and convention length (Coast Guard), kept separate | 272 | 266.82 | Coast Guard (convention length) |
| ZIM Diamond | 9968047 | length overall (ours) and convention length (Coast Guard), kept separate | 271.98 | 266.82 | Coast Guard (convention length) |
| ZIM Falcon | 9960514 | deadweight | 63027 | 65275 | Coast Guard |
| ZIM Iberia | 9431719 | deadweight | 50300 | 39272 | Coast Guard |
| ZIM Mount Blanc | 9931111 | deadweight | 160978 | 81372 | Coast Guard |
| ZIM Mount Denali | 9931123 | length overall (ours) and convention length (Coast Guard), kept separate | 366.08 | 360.0 | Coast Guard (convention length) |
| ZIM Mount Vinson | 9932531 | length overall (ours) and convention length (Coast Guard), kept separate | 366.08 | 360.0 | Coast Guard (convention length) |
| ZIM New Zealand | 9366471 | deadweight | 12900 | 12595 | Coast Guard |
| ZIM USA | 9945473 | length overall (ours) and convention length (Coast Guard), kept separate | 329.85 | 318.79 | Coast Guard (convention length) |
| ZIM Vietnam | 9244922 | deadweight | 101939 | 81208 | Coast Guard |
| Antwerp | 9398448 | gross tonnage | 113980.00 (merged) | 114044 (treated as the same, within rounding) | Korean Register ship record (113980.00, ITC gross 113980.00); CSV and Wikidata (114044) |
| EA Breeze | 9366512 | deadweight | none recorded | 12900 (design) and 12485 (freeboard) | ABS Record, two figures on one page; not counted until one is chosen |

### Conflicts resolved by GISIS


These conflicts were in the table above. The GISIS ship particulars now settle them, with the dates given by GISIS (section 4c and 4e). The MMSI row was settled by checking each MMSI prefix against the flag in force at the time.

| Ship | IMO | Field | Previously | Now | Settled by |
|---|---|---|---|---|---|
| Aquamarine | 9968097 | flag | Singapore vs Hong Kong (Coast Guard, undated) | Hong Kong 2025-01 to 2025-10; Singapore from 2025-10 | GISIS |
| Shenzhen | 9461491 | flag | Liberia vs Hong Kong (Coast Guard, undated) | Hong Kong 2021-06 to 2025-02; Liberia from 2025-02 | GISIS |
| ZIM Asia | 9464716 | MMSI | 636021664 vs 538090522 (ITU) | 538090522 is the Marshall Islands-era MMSI; 636021664 from 2022-03 | GISIS, MID check |
| ZIM Australia | 9366445 | flag | Liberia vs Marshall Islands (Coast Guard, undated) | Marshall Islands was an earlier flag from 2008-04; Liberia from 2021-12 | GISIS |
| ZIM New Zealand | 9366471 | flag | Liberia vs Marshall Islands (Coast Guard, undated) | Marshall Islands 2007-09 to 2016-02; Singapore 2016-02 to 2022-01; Liberia from 2022-01 | GISIS |
| ZIM Mount Denali | 9931123 | flag | Singapore vs Hong Kong (Coast Guard, undated) | Hong Kong 2023-06 to 2025-09; Singapore from 2025-09 | GISIS |
| ZIM Ruby | 9968009 | flag | Singapore vs Hong Kong (Coast Guard, undated) | Hong Kong 2024-04 to 2025-09; Singapore from 2025-09 | GISIS |
| ZIM Spinel | 9968035 | flag | Singapore vs Hong Kong (Coast Guard, undated) | Hong Kong 2024-08 to 2025-09; Singapore from 2025-09 | GISIS |
| ZIM USA | 9945473 | flag | Marshall Islands vs Hong Kong (Coast Guard, undated) | Hong Kong 2022-10 to 2025-10; Marshall Islands from 2025-10 | GISIS |
| ZIM Shekou | 9322322 | name | ZIM Shekou vs SHEKOU STAR (Lloyd's) | SHEKOU STAR from 2023-09; Zim Shekou earlier | GISIS |
| ZIM Vancouver | 9322334 | name | ZIM Vancouver vs VANCOUVER STAR (Lloyd's) | VANCOUVER STAR from 2023-09; Zim Vancouver earlier | GISIS |
| ZIM Yokohama | 9322346 | name | ZIM Yokohama vs YOKOHAMA STAR (Lloyd's) | YOKOHAMA STAR from 2023-09; Zim Yokohama earlier | GISIS |

## 2. Twelve tracker ships not on our list


These came from a MarineVesselTraffic list of 44 ZIM ships, checked against PSIX, VesselFinder, EU MRV, DNV, Lloyd's Register and Wikidata. None has a ZIM operator statement on Wikidata yet. DNV and Lloyd's records filled class, owner, builder, deadweight and manager fields for nine of the twelve; the table lists what is still missing. VesselFinder deadweight values are leads only, since trackers are not references. Full check results are in the register section below.

| Ship | IMO | Finding | Missing fields |
|---|---|---|---|
| ZIM Rotterdam | 9398450 | Probably ZIM (MRV owner ZF Rotterdam LP; GT and call sign match ZIM Antwerp). No DNV or Lloyd's record | operator, class, owner (single-ship LP), builder, deadweight (VesselFinder lead 116499 t, not a reference) |
| ZIM Shanghai | 9305570 | Probably ZIM in 2024 (MRV names it ZIM SHANGHAI); DNV names it SHANGHAI with manager Navilands; Wikidata says COSCO | operator (current) |
| ZIM Yantian | 9305582 | Probably ZIM in 2024 (MRV names it ZIM YANTIAN); DNV names it YANTIAN I with manager V.Ships Greece; Wikidata says COSCO | operator (current) |
| ZIM Monaco | 9389708 | Conflict: ZIM name only in a 2021 PSIX record; MRV names Danaos. DNV record matches (Continent Marine, Danaos, Samsung yard, 50775 dwt) | operator, Wikidata item |
| ZIM Tampa | 9196840 | Conflict: ZIM name only in a 2021 PSIX record; MRV names Achilleas; Wikidata says COSCO. Lloyd's record: Achilleas Maritime, classed | operator, builder, deadweight (VesselFinder lead 81594 t, not a reference) |
| ZIM Qingdao | 9318163 | Conflict: PSIX gives an Israeli flag; VesselFinder and MRV give Qingdao Star, Marshall Islands. Lloyd's record: Adrian Marine, classed | operator, builder, deadweight (VesselFinder lead 50689 t, not a reference), flag |
| ZIM Europe | 9189354 | Conflict: AIS and Wikidata say MSC Matera VI (MSC); ZIM name from a 2023 PSIX record | operator, class, owner, builder, deadweight |
| ZIM Haifa | 9218650 | No ZIM name in any register (Torrance, Liberia) | operator, class, owner, builder, deadweight |
| ZIM Hong Kong | 9290567 | Not ZIM (Santa Loretta, Germany; CPO operator) | operator, owner (single-ship KG, not added) |
| ZIM Newark | 9290555 | Not ZIM (Santa Linea, Germany); Wikidata label 'ZIM Newark' on a CPO item | operator, owner (single-ship KG, not added), Wikidata label |
| ZIM Kingston | 9389693 | Not ZIM (Kingston, Malta; Danaos MRV; ONE operator) | operator |
| ZIM Pusan | 9200706 | Not ZIM (ESL Mundra, Liberia; Hapag-Lloyd operator) | operator, owner (single-ship KG, not added) |

The DNV vessel records for 9305570 and 9305582 name them SHANGHAI and YANTIAN I, with managers Navilands Container Management and V.Ships Greece. Neither manager is ZIM, so these two ships still need a ZIM source before any operator line is drafted.

GSL Valerie (IMO 9315874) is a ZIM charter from the Global Ship Lease page. Its item is Q105333908; batch 94920 already added ZIM as operator, the flag, IMO, MMSI, tonnage and dimensions. This batch adds three references: instance of ship, IMO and length (221.00 m), from VesselFinder. Still open: the Wikidata beam (30.03 m, no source; VesselFinder says 30.00 m), a deadweight of 39,200 t with no source that duplicates the sourced 39,418 t, a builder (Q626585, no source; the GSL page says only "Hyundai"), and the owner, which is a leasing company and so not added.

## 3. EconDB ships tagged ZIM that are not on our lists


EconDB lists 140 ships as operated by ZIM. 64 of them, with IMOs, are not on our 74-ship list or the tracker list. The EconDB operator field is a tag, so each ship needs a check that ZIM actually operates it.

Registers run for these ships: IACS, EU MRV, US Coast Guard PSIX, DNV, Lloyd's Register, Bureau Veritas (seven ships) and VesselFinder (lead only). Register results that filled a field are removed from the "Still missing" column. Every ship still needs an operator check, because the EconDB operator field is only a tag. ITU MARS was not run.

| Ship | IMO | Still missing (no reference yet) | VesselFinder lead (not a reference), or value from a BV page | Verdict |
|---|---|---|---|---|
| Pusan C | 9307229 | builder / yard |  | no ZIM link in these registers |
| C Hamburg | 9450375 | none (operator check still open) |  | no ZIM link in these registers |
| GSL Alexandra | 9260457 | builder / yard, class society, class status, manager (register), owner |  | no ZIM link in these registers |
| Agate | 1100637 | none (operator check still open) |  | no ZIM link in these registers |
| Garnet | 1100649 | none (operator check still open) |  | no ZIM link in these registers |
| Zoi | 9216987 | builder / yard, manager (register), owner |  | no ZIM link in these registers |
| Colorado | 9973690 | none (operator check still open) |  | no ZIM link in these registers |
| Mackenzie | 9973688 | none (operator check still open) |  | no ZIM link in these registers |
| Seasmile | 9632820 | builder / yard |  | no ZIM link in these registers |
| Seaspan Emerald | 9407134 | none (operator check still open) |  | no ZIM link in these registers |
| Zhong Gu Lan Zhou | 9938949 | builder / yard, manager (register), owner |  | no ZIM link in these registers |
| Zhong Gu XI An | 9938951 | builder / yard, manager (register), owner |  | no ZIM link in these registers |
| Loncomilla | 9437385 | builder / yard, manager (register), owner |  | no ZIM link in these registers |
| Felixstowe | 9227039 | none (operator check still open) |  | no ZIM link in these registers |
| Melina | 9401075 | owner |  | no ZIM link in these registers |
| Synergy Oakland | 9450583 | none (operator check still open) |  | no ZIM link in these registers |
| Navios Indigo | 9324875 | none (operator check still open) |  | no ZIM link in these registers |
| Spyros V | 9453365 | owner |  | no ZIM link in these registers |
| Navios Amarillo | 9324849 | none (operator check still open) |  | no ZIM link in these registers |
| Porto | 9481520 | owner |  | no ZIM link in these registers |
| Pontresina | 9334521 | manager (register), owner |  | no ZIM link in these registers |
| Kanway Fortune | 9923968 | none (operator check still open) |  | no ZIM link in these registers |
| Green Earth | 9865984 | none (operator check still open) |  | no ZIM link in these registers |
| Infinity | 9730866 | manager (register) |  | no ZIM link in these registers |
| MTT Bangkok | 9974230 | builder / yard, deadweight, manager (register), owner | deadweight 24511 | no ZIM link in these registers |
| Haian Alfa | 9967043 | manager (register) |  | no ZIM link in these registers |
| Xin An | 9941104 | builder / yard, deadweight, manager (register), owner | deadweight 24491 | no ZIM link in these registers |
| Seamaster | 9783655 | builder / yard, deadweight | deadweight 36962 | no ZIM link in these registers |
| Seamaster | 9625920 | builder, owner | deadweight 24129, yard 4078 from BV page (builder not shown); BV owner PANSY SHIPPING LTD (single-ship check needed) | no ZIM link in these registers |
| Tzini | 9625906 | builder, owner | deadweight 24157, yard H4076 from BV page (builder not shown); BV owner SEASHELL SHIPPING LTD. (single-ship check needed) | no ZIM link in these registers |
| Oceana | 9634684 | owner |  | no ZIM link in these registers |
| Box Endurance | 9733820 | builder / yard, deadweight, manager (register) | deadweight 21667 | no ZIM link in these registers |
| ST. John | 9634646 | owner | deadweight 21508, builder GUANGZHOU WENCHONG SHIPYARD CO., LTD., yard GWS-418 from BV page; BV owner MARINE VENTURES SHIPPING LTD (single-ship check needed) | no ZIM link in these registers |
| Marla Tiger | 9932933 | none (operator check still open) |  | no ZIM link in these registers |
| Tiger Plata | 9744685 | none (operator check still open) |  | no ZIM link in these registers |
| Xian Feng Ju He | 1132290 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 29500 | no ZIM link in these registers |
| He Jin | 9138252 | builder / yard, deadweight, manager (register), owner | deadweight 22264 | no ZIM link in these registers |
| Contship Cup | 9509803 | none (operator check still open) |  | no ZIM link in these registers |
| Marti Cloud | 9477359 | none (operator check still open) |  | no ZIM link in these registers |
| SL Hawk | 9395111 | none (operator check still open) |  | no ZIM link in these registers |
| SL Falcon | 9395020 | manager (register), owner |  | no ZIM link in these registers |
| Jin Xiu He | 9177624 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 29500 | no ZIM link in these registers |
| EA Breeze | 9366512 | deadweight | deadweight 12485 | no ZIM link in these registers |
| Medkon Perla | 9366457 | owner | deadweight 12560, builder Sedef Shipyard, yard 142 from BV page; BV owner WAVE SHIPPING AND TRADE LTD. (single-ship check needed) | no ZIM link in these registers |
| Contship Era | 9507702 | builder / yard, deadweight, owner | deadweight 13874 | no ZIM link in these registers |
| Tiger Gaucho | 9405100 | none (operator check still open) |  | no ZIM link in these registers |
| Contship Art | 9664275 | builder / yard, deadweight, manager (register), owner | deadweight 13063 | no ZIM link in these registers |
| TVL Keelung | 9698381 | builder / yard, deadweight, manager (register), owner | deadweight 11775 | no ZIM link in these registers |
| Marti Caribs | 9675834 | builder / yard, deadweight, manager (register) | deadweight 13061 | no ZIM link in these registers |
| Seaboard Ranger | 9383297 | none (operator check still open) |  | no ZIM link in these registers |
| Crystal A | 9799915 | manager (register), owner |  | no ZIM link in these registers |
| Glory Guangzhou | 9741982 | none (operator check still open) |  | no ZIM link in these registers |
| New Mingzhou 68 | 9751755 | builder / yard, deadweight, manager (register), owner | deadweight 13266 | no ZIM link in these registers |
| Jona Sophie | 9144718 | none (operator check still open) |  | no ZIM link in these registers |
| Pacific Grace | 9154828 | none (operator check still open) |  | no ZIM link in these registers |
| Admiral Mars | 9360984 | owner | deadweight 8820, builder PETERS SCHIFFBAU GmbH, yard 684 from BV page; BV owner ADMIRAL MARS (LIBERIA) SHIPPING COMPANY LIMITED (single-ship check needed) | no ZIM link in these registers |
| Vinafco 26 | 9138367 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 7200 | no ZIM link in these registers |
| Oleander | 9827334 | none (operator check still open) |  | no ZIM link in these registers |
| Phuc Hung | 9122332 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 7040 | no ZIM link in these registers |
| Tropic Tide | 9039028 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 7430 | no ZIM link in these registers |
| Madeleine I | 7801855 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 3484 | no ZIM link in these registers |
| Shinseto | 9673185 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 1800 | no ZIM link in these registers |
| OCEANA | 9667095 | manager (register), owner | deadweight 81594, builder Shanghai Jiangnan Changxing, yard H1294 from BV page; BV owner HELMSMAN NAVIGATION CO.LTD. (single-ship check needed) | no ZIM link in these registers |
| PACIFIC TRADER | 9403839 | manager (register), owner | deadweight 16934, builder TUZLA GEMI ENDUSTRISI A.S., yard 38 from BV page; BV owner SOPRAVVENTO SHIPPING S.A. (single-ship check needed) | no ZIM link in these registers |

### EconDB ships without an IMO


None of these seven has a unique IACS name match, so none can take an IMO under the IACS rule. VesselFinder accepts no MMSI lookup (its details page returns 404 for an MMSI), so each ship was searched by name and the MMSI compared on the candidate's page.

| Ship | Call sign | MMSI | Type | Built | Result | Status |
|---|---|---|---|---|---|---|
| Zhong Hong 27 | BOQZ2 | 413285820 | Container | 2021 | Name search gives VesselFinder 9953171: Zhong Hong 27, container ship, China, built 2021, 25,427 dwt. The MMSI is not shown on the page. Not in PSIX, EU MRV, DNV or Lloyd's. | Possible match, not confirmed |
| Tian En 7 | – | 413696280 | Container | 2011 | Name search returns nothing. | Not found |
| Yuan Da Shi Dai | TEST | 413254340 | Container | 2020 | Name search gives VesselFinder 9916056, a general cargo ship, China, 8,800 dwt, built 2020. The type conflicts with the container entry. Not in PSIX, EU MRV, DNV or Lloyd's. | Doubtful |
| Xin Ou 15 | BQAZ9 | 413376010 | Container | 2010 | Name search returns nothing. | Not found |
| Tuo Yuan | BQHF3 | 413696150 | Container | – | Name search returns nothing. | Not found |
| Ze Yuan | BQHF4 | 413697940 | Container | – | Name search gives FENG ZE YUAN, IMO 9336270, MMSI 477407600. The MMSI does not match. | Rejected |
| Newport Cypress 99 | – | 574400594 | Cargo | – | Name search gives NEWPORT CYPRESS 96, IMO 574404073, Vietnam. The MMSI does not match. | Rejected |

No IMO is taken from any of these. Zhong Hong 27 needs its MMSI or call sign confirmed on a page that shows it (AIS or a register) before its IMO is used.


## 4. Ships without an IMO


The 66 ships on the schedule lookup queue have no IMO in any schedule dump. Each was matched by name against the IACS list (87,911 rows). Names were compared exactly, after removing punctuation and IACS date tags such as "(14/12/26)". IACS keeps several rows for one ship, so matches are counted by IMO.

Under the rule for this review, a name that matches exactly one IMO takes that IMO, and the usual register lookups run on it. Ships with several IMOs, or none, are in 4b.

Result: 50 ships match one IMO. Five of those IMOs are already in our ship lists (JONA SOPHIE, MEDKON PERLA, CONTSHIP ART, CONTSHIP ERA, MARTI CARIBS) and were not looked up again. The other 45 are new and are in 4a. Three ships match several IMOs and 13 match none (4b). The seven EconDB ships also match none (section 3).

### 4a. One IACS match: 45 new ships


Lookups run: VesselFinder (lead only), DNV, Lloyd's Register, US Coast Guard PSIX and EU MRV. DNV has a record for 14 ships, Lloyd's for 1 (MSC LICIA X), PSIX for 20, and EU MRV for 15. The PSIX column shows the name and flag returned for that IMO. A name that differs from IACS is marked **conflict**.

| Ship | Code | IMO | IACS class | DNV id | USCG PSIX | EU MRV (latest year) | VesselFinder lead |
|---|---|---|---|---|---|---|---|
| ATLANTIC SOUTH | AS6 | 9414137 | NV | G107117 | no record | – | Container Ship, 8508 dwt, built 2007, Singapore |
| CONTI CONQUEST | QO4 | 9293818 | NV | G130189 | CONTI CONQUEST (Liberia) | – | Container Ship, 106957 dwt, built 2006, Liberia |
| DONGJIN VENUS | DN3 | 9615339 | KR | – | no record | – | Container Ship, 12844 dwt, built 2011, Korea |
| EA BARU | FIU | 9295517 | NV, Reinstated | G142616 | FRANCOISE GILOT (Antigua And Barbuda) **conflict** | 2025: EA BARU, Eastaway Ship Management PTE. LTD. (+1 more) | Container Ship, 17350 dwt, built 2005, Liberia |
| ECO BORA | EB0 | 1020629 | ABS | – | ECO BORA (Malta) | – | Container Ship, 14586 dwt, built 2025, Malta |
| ECO PONENTE | EC0 | 9985966 | NV | 44657 | no record | 2025: ECO PONENTE, V.Ships France SAS | Container Ship, 13661 dwt, built 2024, France |
| ECO UMANDE | EU7 | 9959541 | NV | 44237 | no record | 2025: ECO UMANDE, Eastaway Ship Management PTE. LTD. | Container Ship, 13736 dwt, built 2024, Malta |
| ECO ZEPHYR | ZP4 | 9985978 | NV | 44658 | no record | 2025: ECO ZEPHYR, V.Ships France SAS | Container Ship, 13665 dwt, built 2024, France |
| EGY FUTURE | EG5 | 9127538 | NV, Reinstated | G93293 | EGY FUTURE (Netherlands Antilles) | – | Container Ship, 18425 dwt, built 1998, Egypt |
| ELBTOWER | E2T | 9968918 | ABS | – | ELBTOWER (Portugal) | 2025: ELBTOWER, ED JL 0296 GmbH & Co. KG | Container Ship, 20071 dwt, built 2024, Portugal |
| EVER PRIDE | EFV | 9249233 | NKK | – | no record | 2025: EVER PRIDE, EVERGREEN MARINE CORP. (TAIWAN) LTD | Container Ship, 19309 dwt, built 2003, United Kingdom |
| GSL EFFIE | LD2 | 9260433 | RINA | – | GSL EFFIE (Liberia) | – | Container Ship, 109000 dwt, built 2003, Liberia |
| HANSUNG WEIHAI | HS9 | 1056020 | KR | – | SEACRET FORMULA (United States) **conflict** | – | Container Ship, 5095 dwt, built 2025, Panama |
| HEUNG-A AKITA | QWA | 9693953 | KR | – | no record | – | Container Ship, 12447 dwt, built 2015, Korea |
| HONOR OCEAN | RBH | 9158745 | NKK | – | no record | – | Container Ship, 8018 dwt, built 1998, Panama |
| ITX EHIME | IE3 | 9629407 | NKK | – | no record | – | Container Ship, 12274 dwt, built 2013, Panama |
| ITX HIGO | UR4 | 9669639 | KR, Withdrawn | – | no record | – | Container Ship, 12454 dwt, built 2013, Panama |
| MAERSK NARVIK | MV9 | 9894648 | NKK | – | no record | – | Container Ship, 28697 dwt, built 2021, Panama |
| MAERSK NORESUND | II6 | 9894686 | NKK | – | no record | – | Container Ship, 28697 dwt, built 2021, Singapore |
| MAERSK SONGKHLA | KO3 | 9840726 | NKK | – | no record | – | Container Ship, 37398 dwt, built 2019, Singapore |
| MSC ALBANY | WCA | 9619438 | LRS, Withdrawn | – | MSC ALBANY (Liberia) | 2025: MSC ALBANY, ASM Maritime BV | Container Ship, 118155 dwt, built 2013, Liberia |
| MSC AMALFI | MA3 | 9605279 | NV | G116501 | MSC AMALFI (Malta) | 2025: MSC AMALFI, COSTAMARE SHIPPING COMPANY S.A | Container Ship, 117999 dwt, built 2014, Malta |
| MSC LICIA X | M3S | 1031226 | LRS | – | BEST YET (United States) **conflict** | – | Container Ship, 141260 dwt, built 2026, Portugal |
| MSC TORONTO VIII | M2T | 9299525 | NV | G130209 | MSC TORONTO (Portugal) **conflict** | 2025: MSC TORONTO, MSC SHIPMANAGEMENT LIMITED | Container Ship, 126123 dwt, built 2006, Portugal |
| OSAKA VOYAGER | OS5 | 9329576 | KR | – | no record | – | Container Ship, 8212 dwt, built 2005, Korea |
| PEGASUS GLORY | PG5 | 9980708 | KR | – | no record | – | Container Ship, 13041 dwt, built 2024, Liberia |
| PEGASUS PETA | PP1 | 9707522 | KR | – | no record | – | Container Ship, 12217 dwt, built 2014, Korea |
| POS SHANGHAI | PH4 | 9415985 | KR | – | no record | – | Container Ship, 12512 dwt, built 2009, Korea |
| POS YOKOHAMA | YPK | 9164603 | KR | – | no record | – | Container Ship, 10298 dwt, built 1998, Korea |
| ROTTERDAM TRADER | TS5 | 9255751 | PRS | – | no record | 2024: ROTTERDAM TRADER, Ada Marine Denizcilik Dis Ticaret Limited | Container Ship, 12262 dwt, built 2003, Antigua & Barbuda |
| SEABOARD SUN | SAY | 9014030 | RINA | – | SEABOARD SUN (Liberia) | – | Ro-Ro Cargo Ship, 7748 dwt, built 1991, Liberia |
| SINOKOR NIIGATA | GKW | 9209908 | KR | – | no record | – | Container Ship, 8516 dwt, built 1999, Korea |
| TOYAMA TRADER | TT8 | 9968114 | KR | – | no record | – | Container Ship, 12681 dwt, built 2023, Liberia |
| VOSTOCHNY VOYAGER | WGL | 9329590 | KR | – | no record | – | Container Ship, 8282 dwt, built 2005, Korea |
| X-PRESS MOY | XM6 | 9629419 | NV | 33418 | X-PRESS MOY (Singapore) | – | Container Ship, 12268 dwt, built 2013, Singapore |
| DP WORLD ROTTERDAM | D1P | 1037218 | ABS | – | SEA-YA! (United States) **conflict** | – | Container Ship, 14515 dwt, built 2026, Portugal |
| EA GATUN | VQX | 9395109 | ABS | – | AS FABIANA (Portugal) **conflict** | 2025: AS FABIANA, AS FABIANA OpCo B.V. | Container Ship, 18278 dwt, built 2007, Portugal |
| GLORY GUANDONG | GG2 | 9742039 | NKK | – | no record | – | Container Ship, 12343 dwt, built 2017, Hong Kong |
| JI YONG | HR1 | 9117820 | KR | – | no record | – | Container Ship, 10354 dwt, built 1995, Panama |
| NAVIOS SUMMER | NA2 | 9308003 | NV, Reinstated | G111355 | HENRY RICKMERS (Marshall Islands) **conflict** | – | Container Ship, 42822 dwt, built 2006, Marshall Islands |
| STAR COMET | WZZ | 9242596 | RINA | – | STAR COMET (Antigua And Barbuda) | 2024: STAR COMET, ADW 3. Schifffahrtsgesellschaft mbH & Co. KG | Container Ship, 7970 dwt, built 2002, Antigua & Barbuda |
| SUNNY PHOENIX | ZVB | 9227027 | NV | 23546 | SUNNY PHOENIX (Bahamas) | 2025: SUNNY PHOENIX, NOMA SHIPPING CO.,LTD. | Container Ship, 50789 dwt, built 2002, Bahamas |
| TROUPER | TU1 | 9326952 | NV | G111452 | MSC CARAIBES (Antigua And Barbuda) **conflict** | 2025: TROUPER, MS “Trouper” Schiffahrtsgesellschaft mbH & Co. KG | Container Ship, 11404 dwt, built 2005, Portugal |
| VISITOR | VOV | 9297606 | NV | G110630 | MAERSK FUNCHAL (Antigua And Barbuda) **conflict** | 2025: VISITOR, MS VISITOR Schiffahrtsgesellschaft mbH & Co KG | Container Ship, 11181 dwt, built 2004, Portugal |
| YONG SHUN | OA6 | 9528419 | BV | – | no record | – | General Cargo Ship, 9107 dwt, built 2009, Panama |

**Name conflicts to settle before any line is written.**

- **EA BARU (9295517)** also has a partial EU MRV report for 2025 under the name AS FRANZISKA, so one IMO carries three names across the registers.
- **EA BARU (9295517)**: IACS says EA BARU; FRANCOISE GILOT (Antigua And Barbuda).
- **HANSUNG WEIHAI (1056020)**: IACS says HANSUNG WEIHAI; SEACRET FORMULA (United States).
- **MSC LICIA X (1031226)**: IACS says MSC LICIA X; BEST YET (United States).
- **MSC TORONTO VIII (9299525)**: IACS says MSC TORONTO VIII; MSC TORONTO (Portugal).
- **DP WORLD ROTTERDAM (1037218)**: IACS says DP WORLD ROTTERDAM; SEA-YA! (United States).
- **EA GATUN (9395109)**: IACS says EA GATUN; AS FABIANA (Portugal).
- **NAVIOS SUMMER (9308003)**: IACS says NAVIOS SUMMER; HENRY RICKMERS (Marshall Islands).
- **TROUPER (9326952)**: IACS says TROUPER; MSC CARAIBES (Antigua And Barbuda).
- **VISITOR (9297606)**: IACS says VISITOR; MAERSK FUNCHAL (Antigua And Barbuda).

**IMO numbers beginning with 1.** ECO BORA (1020629), MSC LICIA X (1031226), DP WORLD ROTTERDAM (1037218) and HANSUNG WEIHAI (1056020) have IMO numbers beginning with 1. Lloyd's Register confirms MSC LICIA X under its IMO. For the other three, PSIX gives different names, and ECO BORA returns two names under its IMO (TOMBOY and ECO BORA). Their IMOs rest on the IACS name match alone, so check them before any Wikidata line.

**Owners from DNV.** These are shown as the register gives them. None is added to Wikidata. Each owner must pass the single-ship and lease check in section 5 first.

| Ship | IMO | DNV owner | DNV manager | DNV builder (yard no.) | DNV deadweight |
|---|---|---|---|---|---|
| ATLANTIC SOUTH | 9414137 | Silver Maritime Pte. Ltd. | Columbia Shipmanagement Ltd. | Zhoushan Qiuzhen NDT Co., Ltd. (2040) | 8509 |
| CONTI CONQUEST | 9293818 | Conti 17. Container Schiffahrts- GmbH & Co. KG MS "CONTI CONQUEST" | CPO Containerschiffreederei (GmbH & Co.) KG | Samsung Heavy Industries Co., Ltd. Geoje Shipyard (1528) | 106957 |
| EA BARU | 9295517 | Fidelio Shipping Ltd | Eastaway Ship Management Pte. Ltd. | Jiangsu Yangzijiang Shipbuilding Co., Ltd. (YZJ2003-656C) | 17097 |
| ECO PONENTE | 9985966 | SNC Diane 07 | Eastaway France | Jiangsu New Yangzi Shipbuilding Co., Ltd. (XL-197) | 13661 |
| ECO UMANDE | 9959541 | Eastaway France | Eastaway France | New Dayang Shipbuilding Co., Ltd. (NDY2001DF) | 13736 |
| ECO ZEPHYR | 9985978 | SNC Balos | Eastaway France | Jiangsu Yangzi Xinfu Shipbuilding Co., Ltd. (XL-198) | 13665 |
| EGY FUTURE | 9127538 | EGYPTION FEEDER SERVICES | Akkad Shipping (AK Ships) | Stocznia Gdynia S.A. (8125/8) | 18425 |
| MSC AMALFI | 9605279 | Cadence Shipping Co. | Costamare Shipping Co. S.A. | Shanghai Jiangnan Changxing Heavy Industry Co., Ltd. (H1070A) | 117999 |
| MSC TORONTO VIII | 9299525 | Istria Oceanway Limited | MSC Shipmanagement Limited | Hanjin Heavy Industries & Construction Co., Ltd. (N-138) | 126123 |
| X-PRESS MOY | 9629419 | Merryn Shipping Pte. Ltd. | Eastaway Ship Management Pte. Ltd. | Tsuneishi Group (Zhoushan) Shipbuilding Inc. | 12268 |
| NAVIOS SUMMER | 9308003 | Silvanus Marine Company | Navios Containers Management Inc | Hyundai Mipo Dockyard Co., Ltd. (0395) | 42822 |
| SUNNY PHOENIX | 9227027 | Noma shipping Co., Ltd. | Seaspan Ship Management Ltd. | Samsung Heavy Industries Co. Ltd., (1348) | 50789 |
| TROUPER | 9326952 | MS "TROUPER" Schiffahrtsgesellschaft mbH & Co. KG | Reederei Friedhelm Dede GmbH & Co. KG | J.J. Sietas KG Schiffswerft GmbH & Co. (1252) | 11404 |
| VISITOR | 9297606 | MS "VISITOR" Schiffahrtsgesellschaft mbH & Co. KG | Peter Döhle Schiffahrts-KG | J.J. Sietas KG Schiffswerft GmbH & Co. (1178) | 11181 |

### 4b. Several IACS IMOs, or none


| Ship | Code | IACS IMOs | Next step |
|---|---|---|---|
| STAR VOYAGER | SV1 | 9754795 (KR) and 9968334 (NKK) | Candidate 9754795: KR record shows a container ship, Korea flag, built 2016. 9968334 is a bulk carrier (ClassNK, Panama, built 2024). Confirm with the operator's schedule before use. |
| VALOR | VQL | 9258179 (NV), 9628154 (NV) and 9993717 (BV) | Candidate 9628154: DNV record shows a container ship, Malta flag, built 2013, Costamare-managed. 9258179 is a tanker (DNV, Liberia, 2004) and 9993717 a charter yacht (BV, Cayman Islands, 2025). Confirm with the operator's schedule before use. |
| MACKENZIE | ZB7 | 9703588 (BV) and 9973688 (NV) | Candidate 9973688: DNV record shows a container ship, Madeira flag, built 2024, 65,922 dwt. 9703588 is a bulk carrier (BV, Liberia, 2016). Confirm with the operator's schedule before use. |
| GREEN VIEW | BWX | none | Try AIS, former names or the operator's list. |
| HONOR GLORY | VSA | none | Try AIS, former names or the operator's list. |
| JIA DE | ZFY | none | Try AIS, former names or the operator's list. |
| MAGELLAN STAR | DTQ | none | Try AIS, former names or the operator's list. |
| NEW CAMELLIA | NW5 | none | Try AIS, former names or the operator's list. |
| NEWPORT CYPRESS 02 | QNX | none | Try AIS, former names or the operator's list. |
| BEIJIAO HONGKONG BARGE | BJB | none | Try AIS, former names or the operator's list. |
| GSL AFRICA | LZH | none | Try AIS, former names or the operator's list. |
| HELGOLAND TRADER | FMQ | none | Try AIS, former names or the operator's list. |
| HONG KONG NANSHA BARGE | HDK | none | Try AIS, former names or the operator's list. |
| HONG KONG YANTIAN BARGE | HFY | none | Try AIS, former names or the operator's list. |
| SHUN TAI 18 | UT6 | none | Try AIS, former names or the operator's list. |
| TAVRIYA 5 | TYI | none | Try AIS, former names or the operator's list. |

The 13 unmatched queue ships include five barges (names ending in BARGE), which may not be class-listed. The seven EconDB ships with no IMO and no IACS match are in section 3.

### 4c. Register records supplied for the GISIS ships


GISIS ship particulars give each ship's name and flag history with effective dates. Dates are as GISIS shows them. Wikidata is checked separately, and the lines will follow in the batch file.

| Ship | IMO | Names, newest first (effective) | Flags, newest first (effective) | Wikidata item |
|---|---|---|---|---|
| ROTTERDAM | 9398450 | ROTTERDAM (2024-02); Zim Rotterdam (2010-03) | Liberia (2010-03) | Q83592471, to confirm |
| SHANGHAI | 9305570 | SHANGHAI (2025-07); Zim Shanghai (2022-07); Cosco Guangzhou (2006-02) | Malta (2015-08); Greece (2006-02) | Q1024166 |
| YANTIAN I | 9305582 | YANTIAN I (2025-01); Zim Yantian (2022-06); Cosco Ningbo (2006-03) | Malta (2015-09); Greece (2006-03) | Q52375137 |
| MONACO | 9389708 | MONACO (2024-02); Zim Monaco (2009-01) | Malta (2009-01) | No item (new item needed) |
| TAMPA I | 9196840 | TAMPA I (2024-07); Zim Tampa (2021-11); Kobe (2020-05); Maersk Kobe (2007-12); Safmarine Himalaya (2003-06); Sealand Virginia (2000-07) | Liberia (2019-06); Malta (2013-07); Greece (2000) | Q83488297 |
| QINGDAO STAR | 9318163 | QINGDAO STAR (2023-10); Zim Qingdao (2006-08) | Marshall Islands (2023-10); Israel (2019-07); Liberia (2006-08) | Q105764351, to confirm |
| MSC MATERA VI | 9189354 | MSC MATERA VI (2025-10); Dimitris Y (2024-04); Zim Europe (2021-04); Dimitris Y (2015-04); Nedlloyd Hudson (2006-02); P&O Nedlloyd Hudson (2000-05) | Liberia (2015-04); United Kingdom (2000-02); Netherlands (2000) | Q52347133 |
| TORRANCE | 9218650 | TORRANCE (2024-03); Zim Haifa (2021-08); Torrance (2020-12); APL England (2001) | Liberia (2020-12); Singapore (2001) | Q83489284, to confirm |
| SANTA LINEA | 9290555 | SANTA LINEA (2025-11); Zim Newark (2022-03); Santa Linea (2019-02); MSC Chicago (2005-11) | Germany (2014-05); Liberia (2007-05); Germany (2005-11) | Q6717719 |
| KINGSTON | 9389693 | KINGSTON (2023-06); Zim Kingston (2017-05); OOCL Istanbul (2013-09); Zim Kingston (2008-11) | Malta (2008-11) | Q85978601 |
| ESL MUNDRA | 9200706 | ESL MUNDRA (2025-06); Pusan (2024-04); Zim Pusan (2022-06); Conti Stockholm (2014-09); Hanjin Athens (2004-12); YM Athens (2003-02); Hanjin Athens (2000-09); Conti Fremantle (1999-10) | Liberia (2020-04); MAR Portugal (2017-07); Germany (2002-07); Liberia (2000-09); Panama (2000) | Q52349107 |

SANTA LINEA resolves the held name conflict for 9290555: GISIS gives SANTA LINEA as the current name, which matches DNV. The Wikidata label ZIM Newark and official name MSC Chicago need correcting.

### 4d. Lookups for the 26 IMOs with no Wikidata item


IACS gives the class society and a name for 23 of them. Three have no IACS match (1132290, 7801855, 9122332). Register checks: US Coast Guard PSIX for all 26, Lloyd's Register public search (the four LR ships only), and ClassNK (the three NK ships). ABS, KR, CCS and NV pages are not reachable from here, so those ships need screenshots.

| IMO | IACS (class, name) | Register results | Still needed |
|---|---|---|---|
| 1020629 | ABS, ECO BORA | PSIX gives two names: TOMBOY (United States) and ECO BORA (Malta) | Which name and flag are current |
| 1056020 | KR, HANSUNG WEIHAI | PSIX: SEACRET FORMULA (United States) | Name and flag conflict with IACS |
| 1132290 | none | PSIX: KEN LOVES HER (United States) and XIAN FENG JU HE (Panama) | IACS and current name |
| 7801855 | none | No PSIX or Lloyd's record | All fields |
| 9122332 | none | PSIX: VINASHIN LINER 1 (Viet Nam). The Wikidata item named Phuc Hung has IMO 9385568, a different ship | Class, owner, and whether the Wikidata name is the same ship |
| 9164603 | KR, POS YOKOHAMA | No PSIX record | Register and flag |
| 9322334 | LRS, ZIM Vancouver | Lloyd's: VANCOUVER STAR, Marshall Islands, owner Union Shipping & Trading Corp, built 2007-08-08, container ship. PSIX: Marshall Islands, 2025-07-01 | Operator (ZIM, per the CSV) |
| 9329590 | KR, VOSTOCHNY VOYAGER | No PSIX or Lloyd's record | Register, flag, owner |
| 9699115 | ABS, ZIM WILMINGTON | PSIX: Singapore, 2024-12-10 | Owner and deadweight |
| 9730866 | ABS, Santa Marina | No PSIX record | Register, flag, owner |
| 9923968 | NK, KANWAY FORTUNE | ClassNK: Hong Kong, owner Kanway International Logistics Co., manager Han Yao Shipping, deadweight 24,713, built 27 May 2022, length 172.0 m | Operator and builder |
| 9932933 | ABS, MARLA TIGER | PSIX: Marshall Islands, 2022-09-14 | Owner and deadweight |
| 9936525 | NK, ZIM BANGKOK | ClassNK: Thailand, owner Thitti Bhum Co., manager RCL Shipmanagement, deadweight 137,022, built 16 Feb 2023. PSIX: Thailand, 2024-02-04 | Operator (ZIM, per the CSV) and builder |
| 9938949 | CCS, ZHONG GU LAN ZHOU | No PSIX or Lloyd's record | Register, flag, owner |
| 9938951 | CCS, ZHONG GU XI AN | No PSIX or Lloyd's record | Register, flag, owner |
| 9941104 | CCS, XIN AN | No PSIX or Lloyd's record | Register, flag, owner |
| 9954187 | NV, MISSISSIPPI | PSIX: Portugal, 2024-08-27 | Owner and deadweight |
| 9960497 | NV, Zim Sparrow | PSIX: Liberia, 2025-05-12 | Owner and deadweight |
| 9963217 | LRS, ZIM ARIES | Lloyd's: Liberia, owner Solt Holding Liberia 28 SA, built 2024-01-24, container ship. PSIX: Liberia, 2024-06-21 | Deadweight and builder |
| 9963229 | LRS, ZIM GEMINI | Lloyd's: Liberia, owner Solt Holding Liberia 29 SA, built 2024-03-21, container ship. PSIX: Liberia, 2024-08-21 | Deadweight and builder |
| 9963231 | LRS, ZIM SCORPIO | Lloyd's: Liberia, owner Solt Holding Liberia 30 SA, built 2024-05-02, container ship. PSIX: Liberia, 2024-09-27 | Deadweight and builder |
| 9967043 | ABS, HAIAN ALFA | No PSIX or Lloyd's record | Register, flag, owner |
| 9968114 | KR, TOYAMA TRADER | No PSIX or Lloyd's record | Register, flag, owner |
| 9968918 | ABS, ELBTOWER | PSIX: Portugal, 2026-09-04 | Owner and deadweight |
| 9974230 | NK, MTT BANGKOK (BV record withdrawn; class transferred to NK) | ClassNK: Panama, owner Lyra Carriers Company S.A., manager MTT Shipping Sdn Bhd, deadweight 24,510.6, built 17 Jul 2024 | Operator and builder |
| 9980708 | KR, PEGASUS GLORY | No PSIX or Lloyd's record | Register, flag, owner |

ClassNK gives flag, owner, manager and deadweight. Lloyd's gives flag and owner, but no manager or deadweight. Neither gives a builder. The Lloyd's pages were reached through its public search, which links to a restricted Class Direct record (classdirect.lr.org). Those records may need a login.

### 4e. GISIS records for three ships: flag, name and MMSI by date


GISIS gives the current MMSI only, with no dates. Each MMSI starts with a country code (MID), which can be checked against the flag in force at the time. A GISIS flag period with no MID match, or none on the list, is marked "no MMSI record".

| IMO | Ship | Name history (GISIS) | Flag history (GISIS) | MMSI and MID check |
|---|---|---|---|---|
| 9968097 | Aquamarine | AQUAMARINE from 2025-10; Zim Aquamarine from 2025-01 | Singapore from 2025-10; Hong Kong from 2025-01 | 563291600 (MID 563, Singapore), current from 2025-10. Hong Kong period (MID 477): no MMSI record |
| 9461491 | Shenzhen | SHENZHEN from 2025-02; Zim Shenzhen from 2023-03; Gulf Bridge from 2017-06; Hanjin Hamburg from 2011-01 | Liberia from 2025-02; Hong Kong from 2021-06; Marshall Islands from 2017-06; Panama from 2011-01 | 636024949 (MID 636, Liberia), current from 2025-02. Earlier periods: no MMSI record |
| 9464716 | ZIM Asia | ZIM ASIA from 2022-04; Als Ceres from 2017-08; Sct Distinction from 2016-11; MOL Distinction from 2010-07 | Liberia from 2022-03; Marshall Islands from 2010-07 and 2017-05 | 636021664 (MID 636, Liberia), current from 2022-03. 538090522 (MID 538, Marshall Islands) is the earlier MMSI, so the ITU and CSV figures are not in conflict. The GISIS flag list also has Germany entries (2017-05 and 2022-03) that conflict with the Marshall Islands periods in the same month. The Germany MMSI is not on record |

Points for the batch:
- Each MMSI should carry a start date equal to the start of the flag period it matches. That date is inferred from GISIS, so the batch must say so.
- ZIM Asia's Marshall Islands MMSI (538090522) needs an end date of 2022-03 and an ITU reference. ITU has no page URL on our list, so that line is blocked until a reference is found.
- The new flag and name periods need the Wikidata items for Panama and for GISIS. The Wikidata API was rate-limited when this was written, so those lines are not in the batch yet.

## 5. Ships that still need data pulls


Updated 30 December 2026. This list covers only what is still open after the batch in `reports/next_quickstatements.txt`. Ships whose lines are in the batch have been removed. Each row gives the field still missing and the source to pull it from.

### 5a. Ships with no Wikidata item yet


| IMO | Ship (register name) | Register status | Still needed | Source to pull from |
|---|---|---|---|---|
| 1020629 | ECO BORA (IACS ABS); PSIX also lists TOMBOY | Two names, two flags | Current name and flag; item | ABS record, PSIX; GISIS supplied, see section 13 |
| 1132290 | XIAN FENG JU HE / KEN LOVES HER (PSIX) | No IACS match | Current name, class, item | Lloyd's, ClassNK, PSIX; GISIS supplied, see section 13 |
| 7801855 | none | No IACS, PSIX or Lloyd's record | All fields | GISIS, MarineTraffic; GISIS supplied, see section 13 |
| 9122332 | VINASHIN LINER 1 (PSIX, Viet Nam) | No IACS match; Wikidata item "Phuc Hung" has a different IMO | Class, owner, and whether to create a new item | GISIS, Vietnam Register |
| 9164603 | POS YOKOHAMA (IACS KR) | No PSIX record | Flag, owner, item | KR register (screenshot), GISIS |
| 9322334 | VANCOUVER STAR (Lloyd's, IACS LRS) | GISIS names and flags received | Item, operator (ZIM, once confirmed) | Lloyd's, GISIS (screenshot received) |
| 9329590 | VOSTOCHNY VOYAGER (IACS KR) | No PSIX or Lloyd's record | Flag, owner, item | KR register (screenshot), GISIS |
| 9730866 | Santa Marina (IACS ABS) | No PSIX record | Flag, owner, item | ABS record (screenshot), GISIS |
| 9938949 | ZHONG GU LAN ZHOU (IACS CCS) | No PSIX or Lloyd's record | Flag, owner, item | CCS register, GISIS |
| 9938951 | ZHONG GU XI AN (IACS CCS) | No PSIX or Lloyd's record | Flag, owner, item | CCS register, GISIS |
| 9941104 | XIN AN (IACS CCS) | No PSIX or Lloyd's record | Flag, owner, item | CCS register, GISIS |
| 9960497 | SPARROW / Zim Sparrow (PSIX, IACS NV) | Names differ between IACS and PSIX | Item, GISIS names and flags | GISIS, NV register |
| 9967043 | HAIAN ALFA (IACS ABS) | No PSIX or Lloyd's record | Flag, owner, item | ABS record (screenshot), GISIS |
| 9968114 | TOYAMA TRADER (IACS KR) | No PSIX or Lloyd's record | Flag, owner, item | KR register (screenshot), GISIS |
| 9980708 | PEGASUS GLORY (IACS KR) | No PSIX or Lloyd's record | Flag, owner, item | KR register (screenshot), GISIS |
| 9974230 | MTT BANGKOK (ClassNK; IACS BV withdrawn) | ClassNK gives owner and deadweight | Item, builder, BV question | BV ship page, GISIS |

### 5b. Ships with an item where data is still missing or in doubt


| IMO | Ship | Still needed | Source to pull from |
|---|---|---|---|
| 9401075 | Melina | Deadweight: Wikidata 16,536.4 vs RINA 50,716 | RINA or a second register |
| 9395020 | As Felicia | Deadweight: Wikidata 18,291.35 vs ABS 18,993. Flag: Liberia from 2026-05-27 per ABS, to check | ABS record, Equasis when available |
| 9395111 | As Fiorella | Deadweight: Wikidata 18,270.45 vs ABS 18,973 | ABS record |
| 9398450 | ZIM Rotterdam | Current name, flag, MMSI and former names from GISIS. Wikidata item Q83592471 (confirmed by IMO) | GISIS (screenshot received for name and flag; not yet written) |
| 9318163 | ZIM Qingdao | Current name, flags and former names from GISIS. Wikidata item Q105764351 to confirm | GISIS (screenshot received; not yet written) |
| 9218650 | ZIM Haifa / Torrance | Current name, flags and former names from GISIS. Wikidata item Q83489284 to confirm | GISIS (screenshot received; not yet written) |
| 9154828 | Pacific Grace | Former names BRIGHT SILVER and NANTAI DRAGON to check against Wikidata aliases before any rename line | ClassNK, Wikidata |
| 9698381 | TVL Keelung | No ABS record. Missing builder, deadweight, manager and owner | Another class register (not yet identified) |
| 9305570 | ZIM Shanghai | Operator. The DNV manager is Navilands, not ZIM | ZIM fleet or charter page |
| 9305582 | ZIM Yantian | Operator. The DNV manager is V.Ships Greece, not ZIM | ZIM fleet or charter page |
| 9398448 | Antwerp | Class status: IACS says "Reassigned", but KR shows KRS1 and KRM1 | KR register |
| 9280835 | Four Star | Wikidata Q52354063 still lists ZIM as operator and owner; broken up 2019-04-19 needs an end date and a demolition date | Wikidata, GISIS |
| 9403229 | Jamaica (ZLD) | IACS says Zim Luanda; schedules say JAMAICA (ZLD). Flag record or owner page needed | Jamaica flag record, owner page |

### 5c. ZIM operator lines waiting on the ZIM company item


Owners named ZIM count as the operator, as you directed. The operator lines can't be written until the ZIM company's Wikidata item is confirmed.

| IMO | Ship | Owner | Status |
|---|---|---|---|
| 9366445 | ZIM Australia | Zim Australia LP (from 2021-12-28) | Operator line waiting |
| 9366471 | ZIM New Zealand | Zim New Zealand LP (from 2022-01-18) | Operator line waiting |
| 9464716 | ZIM Asia | Zim Asia LP (from 2022-03-28) | Operator line waiting |
| 9398450 | ZIM Rotterdam | ZF Rotterdam LP | ZF treated as ZIM (30 December). Batch adds ZIM as operator from 2024 (MRV) |
| 9461491 | Shenzhen | ZF Shenzhen LP | Not ZIM-named. Your rule for "ZF" is needed |

### 5d. Lookups the registers cannot answer from here


- **ABS, KR, CCS and NV:** their register pages need a screenshot. ABS and KR results so far come from screenshots, which carry no page address, so their lines need an S248 registry reference once the Wikidata item for each register is confirmed.
- **Equasis:** blocked this week. It is the substitute source for flag history, owners and managers on the 74 ships in section 1.
- **EconDB ZIM tags (section 3):** a ZIM source is needed for each ship, or remove it from the candidate list.
- **Multiple IACS matches:** STAR VOYAGER (9754795 or 9968334) and VALOR (9628154, 9258179 or 9993717) need an AIS match, call sign or operator schedule before an IMO is taken. MACKENZIE was resolved to 9973688 and is in the batch.
- **GISIS older, future and owner-unknown ships (earlier list items 8 to 10):** these have IMOs or operator sources still to pull.
- **Leonardo links (infoship 24801 and 25015):** no ship name or IMO was given. Say which ships they are for.

### 5e. Owners not added


The register owner in each case is a single-ship company, a ship-lease company or a KG named after one ship, so no owner line is drafted: 9200706 (Conti Croce Schiffahrts-GmbH & Co. KG MS "CONTI FREMANTLE"); 9290555 (Kommanditgesellschaft MS "SANTA LINEA" Offen Reederei GmbH & Co.); 9290567 (Kommanditgesellschaft MS "SANTA LORETTA" Offen Reederei GmbH & Co.); 9334521 (MS PONTRESINA GMBH & CO. KG); 9395020 (XIANG I9 INTERNATIONAL SHIP LEASE CO., LIMITED); 9401075 (CJV 1 LLC); 9453365 (CJV 2 LLC); 9481520 (MS "PORTO" GmbH & Co. KG); 9634684 (MS "OCEANA" Schifffahrtsgesellschaft mbH & Co. KG); 9799915 (MASTER AND OWNER OF MV CRYSTAL A GRAMERCY SHIPPING PTE. LTD.). Confirm each before any owner line is written.

### 5f. Removed from this list because they are now in the batch


- Deadweight for Santa Linea, Santa Loretta, Navios Amarillo, Navios Indigo and Seaspan Emerald.
- Six new items from DNV records: Agate, Garnet, Monaco, Oleander, Mackenzie and Colorado.
- Nine new items from PSIX and ClassNK records: ZIM Aries, ZIM Gemini, ZIM Scorpio, ZIM Bangkok, ZIM Wilmington, Marla Tiger, Mississippi, Elbtower and Kanway Fortune.
- Flags, names and MMSI dates from GISIS for Aquamarine, Shenzhen, ZIM Asia, ZIM Australia, ZIM Mount Denali, ZIM New Zealand, ZIM USA, ZIM Ruby, ZIM Spinel, Shekou Star, Yokohama Star and EA Baru.
- Former names for Aquamarine, Shenzhen, ZIM Asia and ZIM Australia. Current-name start dates for 12 ships.
- New item for Hansung Weihai (1056020) and MSC Licia X (1031226).


## 6. Register lookups


Each register below has been run for the ships it covers. Bureau Veritas has been run for seven ships and not yet for two. Results that filled a missing field are in the tables in sections 1 to 3. The fields each register filled, and its limits, are summarised here.

| Register | Ships looked up | Missing fields filled | What it returns, and limits |
|---|---|---|---|
| DNV vessel register | 88 | 89 fields on 24 ships | Search by IMO gives a DNV id; the vessel record gives class status, owner, manager, builder, deadweight and type. The search alone gives only the name and class relation. 63 ships have no DNV record. |
| Lloyd's Register public search | 73 | 6 fields on 2 ships | Returns owner, class status and vessel type for the ships it holds. 71 ships had no record; that does not prove a ship is unclassed by Lloyd's. |
| ClassNK register | 5 | 20 fields on 5 ships | Owner, manager, builder and deadweight from the register page. |
| ABS Record | 9 | 20 fields on 8 ships | Owner, builder and design deadweight. TVL Keelung (9698381) has no record. EA Breeze deadweight is in conflict and not counted. |
| Korean Register | 1 | 4 fields on 1 ship | Owner, manager, builder and deadweight. No page URL in the screenshot. |
| RINA | 2 | 4 fields on 2 ships | Owner, builder and deadweight. No page URL in the screenshot. |
| VesselFinder | 78 | 0 | Ship tracker. Its deadweight and type values are leads only, not references, so none is counted. Leads are shown in the tables. |
| US Coast Guard PSIX | ships in sections 1 to 4 | 0 | Returns flag, status and newest certificate date only. None of these fills a missing field. An earlier version of this report said PSIX gives deadweight; that was wrong. |
| IACS and EU MRV | all | 0 | Already run for every ship. They fill nothing new. |

Counts are for fields that were missing before the lookup. A register's owner is counted unless the owner name is a single-ship company, a ship-lease company or a KG named after one ship; those are listed in section 5. The single-ship status of other owners has not been checked.

Section 4a found 14 DNV records, one Lloyd's record, 20 PSIX records and 15 EU MRV records for ships that were not in sections 1 to 3. They fill no missing field there, so the counts above are unchanged. VesselFinder ran on all 45 as leads only.

Bureau Veritas ship pages were checked for seven ships; their values are in section 3. The BV fleet search gives only a BV code, status and type. The two BV-classed ships below still need BV ship pages for builder and deadweight.

### Bureau Veritas (BV-classed ships)


2 ships, 4 fields. Fields: builder / yard, deadweight. The seven ships checked on BV pages are in section 3.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Contship Era | 9507702 | EconDB | builder / yard, deadweight | 2 |
| MTT Bangkok | 9974230 | EconDB | builder / yard, deadweight | 2 |

## 7. Reconciliation with ship-db


Source: ship-db detail pages for the 85 ZIM-named IMOs on our list (`reports/shipdb_zim_detail.csv`). Each page has a link we can cite. The full comparison is in `reports/shipdb_reconciliation.csv`: one row per ship and field, showing the ship-db value, the other source and value, and whether they agree.

71 of the 85 ships are in the register data (`consolidated.json`). The other 14 come only from ship-db and our batch: ZIM Europe, Tampa, Pusan, Haifa, Newark, Hong Kong, Shanghai, Yantian, Qingdao, Kingston, Monaco, Rotterdam, Mackenzie and Colorado.

| Field | Compared | Agree | Differ | Other sources |
|---|---|---|---|---|
| Flag | 213 | 105 | 108 | PSIX, ITU, EconDB, DNV, Korean Register |
| MMSI | 88 | 55 | 33 | ITU, EconDB |
| Call sign | 160 | 111 | 49 | PSIX, ITU, DNV, Korean Register |
| Build year | 172 | 136 | 36 | PSIX, EconDB, DNV, Korean Register |
| Gross tonnage | 168 | 140 | 28 | PSIX, EconDB, DNV, Korean Register |
| Deadweight | 159 | 131 | 28 | PSIX, EconDB, DNV, Korean Register |
| Length overall | 153 | 111 | 42 | PSIX, EconDB, DNV, Korean Register |
| Breadth | 99 | 74 | 25 | PSIX, DNV, Korean Register |
| Owner | 49 | 36 | 13 | DNV, Korean Register, BV |
| Builder / yard | 46 | 44 | 2 | DNV, Korean Register |
| Operator | 54 | 43 | 11 | EconDB |

Nothing has been changed on Wikidata. The second-source lines in the batch use only ship-db's IMO, deadweight and dated former names, which ship-db is reliable for. Flags and MMSIs are not used.

### 7a. Hong Kong flags and MMSIs in ship-db for 2023–24 ships


21 ships are listed in ship-db as Hong Kong, with MMSIs starting 477, but PSIX lists Singapore. They are ZIM Sammy Ofer, Mount Everest, Mount Blanc, Mount Rainier, Mount Kilimanjaro, Mount Olympus, Mount Fuji, Mount Elbrus, Mount Vinson, Amber, Coral, Emerald, Opal, Pearl, Sapphire, Topaz, Diamond, Jade, Jasper, Moonstone and Alexandrite.

ship-db is a curated source. Its entries with end dates are reliable, but its current flag and MMSI are not dated and are not live data. So they cannot overrule PSIX or ITU, and they are not used as sources for flags or MMSIs. PSIX and GISIS decide these, and Equasis or MRV would settle the current flag if the GISIS pattern (Hong Kong until 2025, then Singapore) is confirmed.

### 7b. Other flag conflicts


| IMO | Ship | ship-db | PSIX | Note |
|---|---|---|---|---|
| 9322334 | ZIM Vancouver | Liberia | Marshall Islands | No GISIS flag history in our records (names only). No Wikidata item yet |
| 9322346 | ZIM Yokohama | Liberia | Israel | GISIS: Marshall Islands from 2023-09; Israel 2019–2023 (the Israel item Q801 is still unverified) |
| 9366445 | ZIM Australia | Liberia | Marshall Islands | GISIS: Liberia 2021-12 (batch line) |
| 9366471 | ZIM New Zealand | Liberia | Marshall Islands | GISIS: Liberia 2022-01 (batch line) |
| 9431719 | ZIM Iberia | Antigua & Barbuda | Liberia | Check PSIX date |
| 9461506 | ZIM Charleston | Hong Kong | Liberia | Check PSIX date |
| 9699115 | ZIM Wilmington | Marshall Island | Singapore | ship-db spelling; batch line uses Singapore (Q334) |
| 9954151 | ZIM Danube | Norway | Portugal | Check |
| 9954163 | ZIM Ganges | Portugal (MAR) | Portugal | Agrees once the register label is ignored |
| 9954175 | ZIM Yangtze | Portugal (MAR) | Marshall Islands | Check |
| 9945485 | ZIM Canada | Hong Kong | Marshall Islands | Check |

### 7c. Operator conflicts


ship-db names a non-ZIM operator for 11 ships, all of which are on our ZIM list. Under the list rule, a charter-in ship joins its operator's list, so these need the charter facts from public sources before any change:

- Hammonia Reederei: ZIM Australia, New Zealand, China, Asia
- Seaspan Ship Management: ZIM Shenzhen, Charleston, Mount Vinson
- Navios Containers Management: ZIM Baltimore, Pelican, Albatross
- Costamare Shipping: ZIM Vietnam

ZIM Australia, New Zealand and Asia have ZIM operator lines in the batch, based on the owner. Those lines conflict with the ship-db operator above, so the owner-based rule needs a second look for these three.

### 7d. Other conflicts


- **Gross tonnage:** PSIX is the value we use for ZIM Australia and ZIM America. ZIM Australia is 9,978 in ship-db and 10,308 in PSIX; Wikidata already has 10,308, sourced to PSIX. ZIM America is 74,661 in ship-db and 74,656 in PSIX, EconDB and DNV; Wikidata already has 74,656, sourced to GISIS and DNV, and the batch adds PSIX as a second source.
- **Build year:** PSIX gives 1 year earlier for several ships, for example ZIM Savannah (2002 vs 2001) and ZIM Charleston (2011 vs 2010). ZIM Iberia has 0 in PSIX.
- **Owner:** 13 differ, mostly ship-db giving the charter or operating company, for example ZIM Baltimore (ship-db MS "Bonaire" vs DNV Peran Maritime) and ZIM San Diego (Flamingo Navigation vs Korean Register ZIM San Diego LP).
- **MMSI:** 33 differ. Most are the Hong Kong 477 MMSIs from 7a. The others are one-off spelling or history issues to check one by one.

### 7e. Gaps ship-db can fill


Where none of the register sources has the field, ship-db is the only source we have. Each value needs its ship-db page as its reference (a second source only where an existing value agrees).

| Field | Ships |
|---|---|
| Builder / yard | 25 |
| Owner | 22 |
| Build year | 6 |
| MMSI | 2 |
| Deadweight | 1 |

The full list is in the reconciliation CSV and the ship-db detail CSV. Deadweight and build year need checking against PSIX before they are used, because PSIX and ship-db differ on several ships.

### 7f. Next steps


1. Confirm the current flag and MMSI for the 21 ships in 7a from Equasis or MRV. Equasis is blocked, so the user's screenshots or MRV are the options.
2. Settle the charter facts for the 11 operator conflicts from public sources, and check the owner-based ZIM operator lines against them.
3. Write second-source batch lines only for values that agree with an existing sourced statement, and new lines only for the gaps in 7e.

### 7g. Flag conflicts: GISIS decides


Where GISIS has a flag history for a ship, GISIS decides the flag, and ship-db and PSIX do not override it. The batch now contains GISIS-sourced lines for these ships:

- **Dated current flags added:** ZIM Shanghai (Malta from 2015-08), ZIM Yantian I (Malta from 2015-09, Greece ended 2015-09), ZIM Kingston (Malta from 2008-11), ZIM Tampa I (Liberia from 2019-06), MSC Matera VI (Liberia from 2015-04, United Kingdom 2000-02 to 2015-04), Santa Linea (Germany from 2014-05), ESL Mundra (Liberia from 2020-04).
- **Shenzhen periods fixed:** Marshall Islands 2017-06 to 2021-06 and Hong Kong 2021-06 to 2025-02, replacing undated statements. Liberia from 2025-02 was already in place.
- **Yokohama Star:** the undated Israel statement has no reference, so the batch removes it. The dated Israel period 2019-04 to 2023-09 stays, and Israel (Q801) is still unverified.

Removed, as the end date for these periods is unknown (somevalue on Wikidata) and GISIS shows no such period:

- **ZIM Australia (Q83637752):** Singapore flag with no start date and an unknown end. Its only reference is the 2025 EU MRV report, which the removal also drops.
- **ZIM New Zealand (Q105766101):** Singapore flag with no start date and an unknown end. The dated Singapore period 2016-02 to 2022-01 stays. Its only reference is the 2025 EU MRV report, which the removal also drops.
- **ZIM Ruby (Q143002984):** Hong Kong flag with no start date and an unknown end. The dated Hong Kong period 2024-04 to 2025-09 stays. Its only reference is the 2024 EU MRV report, which the removal also drops.

ZIM Spinel has no such statement. Its Hong Kong period is dated, so no removal is needed.

Not settled by GISIS, so no lines yet:

- **ZIM Qingdao Star (Q105764351):** the item is still to be confirmed, so no lines.
- **ZIM Torrance / Haifa:** covered in 7h.
- **ZIM Monaco, ZIM Vancouver:** no Wikidata item, so no lines.
- **The 21 Hong Kong ships in 7a:** no GISIS record, so PSIX stands until GISIS records or Equasis or MRV settle them.

### 7h. Operator calls, made 30 December


- **ZF counts as ZIM.** ZF Rotterdam LP (ZIM Rotterdam) and ZF Shenzhen LP (ZIM Shenzhen) are treated as ZIM-named owners, so ZIM is the operator.
- **ZIM Rotterdam (Q83592471):** the Wikidata item has IMO 9398450, so the item is confirmed. The batch adds ZIM as operator from 2024. That start is the earliest MRV year that names ZF Rotterdam LP (the 2024 MRV report). The MRV reports don't give a start date, so 2024 is inferred and the line uses year precision. The 2025 MRV report also names ZF Rotterdam LP.
- **ZIM Shenzhen (Q83632016):** Wikidata already has ZIM as operator from the existing statement, so no line is added.
- **Four Star (Q52354063):** the batch ends ZIM as operator and as owner from 2019-04, and adds the scrapped date (P576) as 2019-04. Both dates are from GISIS, which section 1 gives as 2019-04-20 and section 5 as 2019-04-19. Month precision covers both, so the line doesn't pick one.
- **ZIM Haifa / Torrance (Q83489284):** the item has IMO 9218650, so it's confirmed. Ship-db has the ZIM name for 2021 to 2024, which is a dated entry, so the batch adds ZIM as operator from 2021, with no end, sourced to the ship-db page you linked (wbn_nr=SSHK1335320), which lists the ship as Torrance from 2024 with no end date and ZIM Integrated as operator. The operator entry on that page is undated, so the open end rests on your ruling; the ZIM Haifa name ends in 2024. Ship-db gives years only, so the start uses year precision. The item's label is still the placeholder "IMO 9218650", which needs a separate label fix. The GISIS name history agrees: ZIM Haifa from 2021-08, and Torrance from 2024-03.
- **ZIM Haifa / Torrance name history (Q83489284):** the ZIM Haifa name ends in 2024, and the ZIM operator does not. The batch adds the name history from the ship-db page you linked: APL England 2001–2020, Torrance 2020–2021, ZIM Haifa 2021–2024, and Torrance from 2024. Each name is a separate statement with year precision, sourced to that page. The ZIM operator line from 2021 has no end date.
- **Torrance label (Q83489284):** the batch sets the English label to Torrance, replacing the placeholder "IMO 9218650", and adds ZIM Haifa and APL England as aliases.
- **Yokohama Star (Q105764479, IMO 9322346):** the batch adds ZIM as operator from 2007, with no end, sourced to the ship-db page you linked (wbn_nr=DNSDC42516330). That page lists ZIM names for 2007–2009 and 2012–2023 and ZIM Integrated as operator with no dates. The owner is Wellington Marine Investments, so the operator rests on your ruling, not the owner rule.
- **Nestos, ex ZIM Yangtze (Q138034855, IMO 9954175):** the batch adds ZIM as operator from 2024 to 2025, sourced to the ship-db page you linked (wbn_nr=HS%26BSN276010E). That page lists the ZIM Yangtze name for 2024–2025 and Nestos from 2025, with ZIM Integrated as operator and no dates.

## 8. ZIM-named ships without a ZIM operator


Ships on our list with ZIM in their name, where Wikidata has no current ZIM operator (ZIM Integrated, Q203386). "Open" means no operator line is written yet. The Four Star entry (9280835) is not listed: the batch ends its ZIM operator line from 2019-04.

### 8a. Item exists


| IMO | Ship | Wikidata item | Wikidata operator | Owner (ship-db) | Status |
|---|---|---|---|---|---|
| 9189354 | ZIM Europe (MSC Matera VI) | Q52347133 | Q869570 (MSC) | Hudson Marine LLC | No ZIM line. Not ZIM-operated on current evidence |
| 9196840 | ZIM Tampa | Q83488297 | Q2677734 | Achilles Maritime Corp. | Open. Costamare per ship-db |
| 9200706 | ZIM Pusan (ESL Mundra) | Q52349107 | Q819094 | Conti Fremantle P Shipping Ltd. | Open. NSB per ship-db |
| 9250971 | ZIM Savannah | Q117023857 | Q819094 | Actaea Co. Ltd. | Open. Danaos per ship-db |
| 9290555 | ZIM Newark (Santa Linea) | Q6717719 | Q57315799 | KG MS "Santa Linea" | Open. German single-ship KG |
| 9290567 | ZIM Hong Kong (Santa Loretta) | Q6717715 | Q57315799 | KG MS "Santa Loretta" | Open. German single-ship KG |
| 9305570 | ZIM Shanghai | Q1024166 | Q2677734 | Rena Maritime Corp. | Open. MRV 2024 names ZIM; no operator source |
| 9305582 | ZIM Yantian | Q52375137 | Q2677734 | Marine Maritime Corp. | Open. MRV 2024 names ZIM; no operator source |
| 9318163 | ZIM Qingdao Star | Q105764351 | none | Konza Shipping | In batch: ZIM 2006–2023, ship-db |
| 9322322 | ZIM Shekou | Q83488955 | none | Bank Circus Maritime | Open |
| 9389693 | ZIM Kingston | Q85978601 | Q30642747 | Balticsea Marine Inc. | Open |
| 9395927 | ZIM Carmel | Q84264552 | none | Proteus Shiptrade S.A. | Open |
| 9403229 | ZIM Luanda | Q85981943 | none | Blacksea Marine Inc. | Open |
| 9677026 | ZIM Alabama | Q83631850 | none | Kea Maritime Corp. | Open. ship-db name 2021–2024 |
| 9710220 | ZIM Norfolk | Q84264112 | none | Laertis Marine LLC | Open |
| 9710232 | ZIM Xiamen | Q84264116 | none | Penelope Marine LLC | Open |
| 9936513 | ZIM Thailand | Q141256307 | none | Santi Bhum Co. Ltd. | Open |
| 9322346 | ZIM Yokohama (Yokohama Star) | Q105764479 | none | Wellington Marine Investments (ZIM Integrated as operator on ship-db) | In batch: ZIM from 2007, no end, ship-db |
| 9954175 | ZIM Yangtze (Nestos) | Q138034855 | none | Elbconfidene GmbH & Co KG | In batch: ZIM 2024–2025, ship-db |
| 9398450 | ZIM Rotterdam | Q83592471 | none | Pelican Maritime S347 Co. Ltd. (ZF Rotterdam LP per MRV) | In batch: ZIM from 2024, MRV 2024 |
| 9218650 | ZIM Haifa / Torrance | Q83489284 | none | Klaipeda Maritime LLC | In batch: ZIM from 2021, no end, ship-db |
| 9936525 | ZIM Bangkok | Q143390178 | not checked | Regional Container Lines Pte. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9389708 | ZIM Monaco | Q143390153 | not checked | Continent Marine Inc. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963217 | ZIM Aries | Q143390165 | not checked | Solt Holding Liberia 28 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9973690 | ZIM Colorado | Q143390160 | not checked | MPC Container Ships ASA | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9973688 | ZIM Mackenzie | Q143390157 | not checked | MPC Container Ships ASA | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963229 | ZIM Gemini | Q143390169 | not checked | Solt Holding Liberia 29 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963231 | ZIM Scorpio | Q143390175 | not checked | Solt Holding Liberia 30 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9699115 | ZIM Wilmington | Q143390186 | not checked | Mainstay LLC | Open. Item found by IMO search after the earlier check; operator not yet checked |

### 8b. No Wikidata item yet


| IMO | Ship | Owner (ship-db) | Status |
|---|---|---|---|
| 9322334 | ZIM Vancouver | ZIM Integrated Shpg. Services Ltd. | Open. Item needed |
| 9960497 | ZIM Sparrow | Melpomene Shipping Corp. | Open. Item needed |

### 8c. Notes on batch changes


- **ZIM Qingdao / Qingdao Star (Q105764351, IMO 9318163):** the item carries IMO 9318163, so it is confirmed. The batch adds ZIM as operator from 2006 to 2023, sourced to the ship-db page (wbn_nr=DNSDC42509010E). That page lists the ZIM Qingdao name for 2006–2023 and Qingdao Star from 2023.
- **Unknown end dates (preview check, 30 December):** four flag statements already have an end qualifier marked unknown (somevalue): MSC Matera VI UK, Yantian I Greece, Shenzhen Marshall Islands and Shenzhen Hong Kong. The batch removes each unknown end before adding the dated one, so the statements don't end up with two end dates.
- **Batch 94941 (run 30 December):** all 160 commands ran, and verify finds all 160 on Wikidata. The batch file has been removed from the repository and is kept in scratch. Two warnings remain. ESL Mundra (Q52349107) has two start dates on the Hanjin Athens name, which was already on the item and isn't from this batch. EA Baru (Q83640973) has two flags with no end date, which still needs a decision.

## 9. Wikidata gaps by ship

Every ship in the 195-IMO fleet list, checked against its current Wikidata item (163 items, fetched 31 December after batch 94941 ran). "Missing" means no current statement (ended statements do not count). "Source on hand" means a register or ship-db value we already hold for that field, so a line can be written with that source. Ship-db flags, MMSIs, owners and operators are not live data, so they are listed only where the rule allows them. "No source yet" fields need a lookup.
### 9a. Summary

- Items: 163. Ships with no item: 32.

| Field | Items missing it | Of those, a source is on hand |
|---|---|---|
| name | 75 | 6 |
| owner | 160 | 76 |
| operator | 80 | 10 |
| build date | 101 | 19 |
| builder | 49 | 10 |
| MMSI | 48 | 4 |
| deadweight | 30 | 5 |
| flag | 11 | 4 |
| gross tonnage | 5 | 0 |
| length | 4 | 0 |

### 9b. Ships with a Wikidata item


| IMO | Item | Ship | Missing on Wikidata | Source on hand | No source yet |
|---|---|---|---|---|---|
| 1037218 | Q141302372 |  | name, flag, MMSI, operator, owner, builder, deadweight, gross tonnage, build date | - | name, flag, MMSI, operator, owner, builder, deadweight, gross tonnage, build date |
| 9244934 | Q84260493 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9509803 | Q84262132 |  | name, MMSI, operator, owner, builder, build date | - | name, MMSI, operator, owner, builder, build date |
| 9931094 | Q143002991 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9931109 | Q143002992 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9931111 | Q143002994 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9931123 | Q143002995 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9931135 | Q143002997 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9932490 | Q143002998 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9932505 | Q143002999 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9932517 | Q143003001 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9932529 | Q143003002 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9932531 | Q143003004 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9945473 | Q143003005 |  | owner, builder | owner (ship-db owner); builder (ship-db shipyard) | - |
| 9945485 | Q143003006 |  | owner, builder, deadweight | owner (ship-db owner); builder (ship-db shipyard); deadweight (ship-db deadweight) | - |
| 9954151 | Q143128037 |  | owner, builder | owner (DNV owner, ship-db owner); builder (DNV yard, ship-db shipyard) | - |
| 9954163 | Q143128038 |  | owner, builder | owner (DNV owner, ship-db owner); builder (DNV yard, ship-db shipyard) | - |
| 9959541 | Q131937292 |  | name, MMSI, operator, owner, builder, deadweight, build date | - | name, MMSI, operator, owner, builder, deadweight, build date |
| 9960502 | Q135904975 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9960514 | Q143128035 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9960540 | Q135750600 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9960552 | Q135905123 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9967952 | Q143002971 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9967964 | Q143002975 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9967976 | Q143002979 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9967988 | Q143002983 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9967990 | Q143002982 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968009 | Q143002984 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968011 | Q143002959 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968023 | Q143002985 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968035 | Q143002987 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968047 | Q143002988 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968059 | Q143002950 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968061 | Q143002955 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968073 | Q143002990 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968085 | Q143002967 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9968097 | Q143002963 |  | owner | owner (DNV owner, ship-db owner) | - |
| 9985966 | Q132151531 |  | name, flag, MMSI, operator, owner, deadweight, build date | - | name, flag, MMSI, operator, owner, deadweight, build date |
| 9985978 | Q132133351 |  | name, flag, MMSI, operator, owner, builder, deadweight, gross tonnage | - | name, flag, MMSI, operator, owner, builder, deadweight, gross tonnage |
| 9324849 | Q52375731 | ANL Windarra | operator, owner, build date | - | operator, owner, build date |
| 9395109 | Q83641594 | AS Fabiana | name, MMSI, owner, builder, deadweight, build date | - | name, MMSI, owner, builder, deadweight, build date |
| 9360984 | Q52377627 | Admiral Mars | operator, owner, build date | - | operator, owner, build date |
| 9415985 | Q86060079 | Al Yasra | MMSI, operator, owner, builder, build date | - | MMSI, operator, owner, builder, build date |
| 9398448 | Q84264842 | Antwerp | owner | owner (Korean Register owner, ship-db owner) | - |
| 9395020 | Q84261074 | As Felicia | name, MMSI, owner, builder, build date | - | name, MMSI, owner, builder, build date |
| 9395111 | Q84261081 | As Fiorella | name, MMSI, owner, builder, build date | - | name, MMSI, owner, builder, build date |
| 9366457 | Q84260167 | Asiatic Wave | name, MMSI, operator, owner, builder, build date | - | name, MMSI, operator, owner, builder, build date |
| 9414137 | Q84259982 | Atlantic South | name, MMSI, operator, owner, builder, build date | - | name, MMSI, operator, owner, builder, build date |
| 9453365 | Q83647897 | Bella Schulte | flag, MMSI, operator, owner, deadweight, build date | - | flag, MMSI, operator, owner, deadweight, build date |
| 9395927 | Q84264552 | Bermuda | name, operator, owner, build date | name (register name); operator (ship-db operator (not live)); owner (DNV owner, ship-db owner); build date (PSIX build year, DNV build date, ship-db built year) | - |
| 9733820 | Q104036045 | Box Endurance | name, operator, owner, build date | - | name, operator, owner, build date |
| 9216987 | Q84595025 | Buenos Aires Express | name, flag, MMSI, operator, owner, deadweight, build date | - | name, flag, MMSI, operator, owner, deadweight, build date |
| 9450375 | Q84262195 | CPO Hamburg | name, MMSI, owner, build date | - | name, MMSI, owner, build date |
| 9307229 | Q83631896 | CSCL Pusan | MMSI, operator, owner, deadweight, build date | - | MMSI, operator, owner, deadweight, build date |
| 9664275 | Q83637952 | Cap Avatele | name, MMSI, operator, owner, deadweight, build date | - | name, MMSI, operator, owner, deadweight, build date |
| 9461506 | Q105768286 | Charleston | owner | owner (BV owner, ship-db owner) | - |
| 9507702 | Q105770228 | Contship Era | name, operator, owner, build date | - | name, operator, owner, build date |
| 9799915 | Q84257974 | Crystal Arrow | name, MMSI, operator, owner, builder, build date | - | name, MMSI, operator, owner, builder, build date |
| 9615339 | Q117116284 | Dongjin Venus | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9295517 | Q83640973 | EA Baru | operator, owner, deadweight, build date | - | operator, owner, deadweight, build date |
| 9200706 | Q52349107 | ESL Mundra | owner, build date | owner (ship-db owner); build date (ship-db built year) | - |
| 9127538 | Q84265715 | Egy Future | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9293818 | Q83602958 | Ever Conquest | flag, MMSI, owner, deadweight, build date | - | flag, MMSI, owner, deadweight, build date |
| 9249233 | Q83632074 | Ever Pride | owner, builder, deadweight, build date | - | owner, builder, deadweight, build date |
| 9280835 | Q52354063 | Four Star | name, flag, operator, owner | name (register name); flag (PSIX flag, ship-db flag (not live)); operator (EconDB operator tag, ship-db operator (not live)); owner (ship-db owner) | - |
| 9260457 | Q117024061 | GSL Alexandra | owner, build date | - | owner, build date |
| 9260433 | Q52353098 | GSL Effie | owner, deadweight, build date | - | owner, deadweight, build date |
| 9403839 | Q83571906 | Gan-Sea | name, MMSI, operator, owner, builder, deadweight, build date | - | name, MMSI, operator, owner, builder, deadweight, build date |
| 9742039 | Q104097902 | Glory Guandong | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9741982 | Q104097900 | Glory Guangzhou | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9865984 | Q104380753 | Green Earth | name, operator, owner, build date | - | name, operator, owner, build date |
| 9117820 | Q117081859 | Harbour Ruby | name, operator, owner, build date | - | name, operator, owner, build date |
| 9960564 | Q141256450 | Hawk I | owner | owner (DNV owner, ship-db owner) | - |
| 9138252 | Q117011982 | He Jin | name, operator, owner, build date | - | name, operator, owner, build date |
| 9255751 | Q113520593 | Hermann Schepers | name, flag, MMSI, operator, owner, deadweight, gross tonnage, build date | - | name, flag, MMSI, operator, owner, deadweight, gross tonnage, build date |
| 9693953 | Q117110847 | Heung A Akita | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9138367 | Q117082180 | IMO 9138367 | name, operator, owner | - | name, operator, owner |
| 9783655 | Q89893388 | IMO 9783655 | name, MMSI, operator, owner, deadweight, gross tonnage, length, build date | - | name, MMSI, operator, owner, deadweight, gross tonnage, length, build date |
| 9936513 | Q141256307 | IMO 9936513 | name, flag, MMSI, operator, owner, builder | name (register name); flag (PSIX flag, ship-db flag (not live)); MMSI (ship-db MMSI (not live)); operator (ship-db operator (not live)); owner (ship-db owner); builder (ship-db shipyard) | - |
| 9405100 | Q105767142 | Iberian Express | name, operator, owner, build date | - | name, operator, owner, build date |
| 9477359 | Q84261988 | Jamila | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9389693 | Q85978601 | Kingston | MMSI, owner, build date | owner (ship-db owner); build date (ship-db built year) | MMSI |
| 9326952 | Q83493381 | Lucy Borchard | name, MMSI, operator, owner | - | name, MMSI, operator, owner |
| 9634684 | Q84263755 | MCC Shanghai | name, MMSI, operator, owner, builder, build date | - | name, MMSI, operator, owner, builder, build date |
| 9407134 | Q52378348 | MOL Emerald | name, operator, owner, build date | - | name, operator, owner, build date |
| 9619438 | Q83639830 | MSC Albany | MMSI, operator, owner, deadweight, build date | - | MMSI, operator, owner, deadweight, build date |
| 9605279 | Q84263723 | MSC Amalfi | MMSI, owner, builder, build date | - | MMSI, owner, builder, build date |
| 1031226 | Q142935814 | MSC Licia X | owner, builder, deadweight, length, build date | - | owner, builder, deadweight, length, build date |
| 9189354 | Q52347133 | MSC Matera VI | owner, deadweight, build date | owner (ship-db owner); deadweight (ship-db deadweight); build date (ship-db built year) | - |
| 9299525 | Q84264451 | MSC Toronto VIII | MMSI, owner, build date | - | MMSI, owner, build date |
| 9528419 | Q20894598 | MV Jindal Kamakshi | name, MMSI, operator, owner, builder, deadweight, gross tonnage, length | - | name, MMSI, operator, owner, builder, deadweight, gross tonnage, length |
| 9894648 | Q110378764 | Maersk Narvik | MMSI, owner, builder, deadweight, length, build date | - | MMSI, owner, builder, deadweight, length, build date |
| 9894686 | Q142911512 | Maersk Noresund | deadweight, build date | - | deadweight, build date |
| 9840726 | Q104379753 | Maersk Songkhla | builder, build date | - | builder, build date |
| 9710232 | Q84264116 | Maira XL | name, operator, owner, build date | name (register name); operator (ship-db operator (not live)); owner (ship-db owner); build date (PSIX build year, ship-db built year) | - |
| 9401075 | Q84259696 | Melina | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9324875 | Q52375742 | Navios Indigo | operator, owner, build date | - | operator, owner, build date |
| 9308003 | Q84260925 | Navios Summer | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9954175 | Q138034855 | Nestos | name, operator, owner, builder | name (register name); operator (ship-db operator (not live)); owner (DNV owner, ship-db owner); builder (DNV yard, ship-db shipyard) | - |
| 9751755 | Q104098386 | New Mingzhou 68 | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9398400 | Q84264845 | Ningbo | owner | owner (ship-db owner) | - |
| 9744685 | Q84264263 | Nordlily | name, MMSI, operator, owner, builder, build date | - | name, MMSI, operator, owner, builder, build date |
| 9667095 | Q117028584 | Oceana | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9329576 | Q105764699 | Osaka Voyager | name, operator, owner, build date | - | name, operator, owner, build date |
| 9177624 | Q83641450 | Pacific Fighter | name, MMSI, operator, owner, deadweight, build date | - | name, MMSI, operator, owner, deadweight, build date |
| 9154828 | Q117114085 | Pacific Grace | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9707522 | Q104034882 | Pegasus Peta | name, operator, owner, build date | - | name, operator, owner, build date |
| 9960526 | Q141256447 | Pelican I | owner | owner (DNV owner, ship-db owner) | - |
| 9334521 | Q105764899 | Pontresina | name, operator, owner, build date | - | name, operator, owner, build date |
| 9481520 | Q84262208 | Porto | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9158745 | Q117082422 | Ratha Bhum | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9144718 | Q83642582 | Renate P | name, MMSI, operator, owner, deadweight, build date | - | name, MMSI, operator, owner, deadweight, build date |
| 9398412 | Q84264850 | San Diego | owner | owner (Korean Register owner, ship-db owner) | - |
| 9290555 | Q6717719 | Santa Linea | owner, build date | owner (ship-db owner); build date (ship-db built year) | - |
| 9290567 | Q6717715 | Santa Loretta | owner, build date | owner (ship-db owner); build date (ship-db built year) | - |
| 9250971 | Q117023857 | Savannah | owner, build date | owner (ship-db owner); build date (PSIX build year, ship-db built year) | - |
| 9383297 | Q84261876 | Seaboard Ranger | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9014030 | Q117079710 | Seaboard Sun | name, operator, owner, build date | - | name, operator, owner, build date |
| 9960538 | Q141256448 | Seagull | owner | owner (DNV owner, ship-db owner) | - |
| 9625920 | Q117027922 | Seamaster | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9632820 | Q117028074 | Seasmile | name, operator, owner, build date | - | name, operator, owner, build date |
| 9227027 | Q107070006 | Seaspan Dalian | name, MMSI, operator, owner, deadweight, build date | - | name, MMSI, operator, owner, deadweight, build date |
| 9227039 | Q117023063 | Seaspan Felixstowe | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9437385 | Q84262112 | Seaspan Loncomilla | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9305570 | Q1024166 | Shanghai | owner, build date | owner (ship-db owner); build date (ship-db built year) | - |
| 9322322 | Q83488955 | Shekou Star | operator, owner, build date | operator (ship-db operator (not live)); owner (ship-db owner); build date (PSIX build year, ship-db built year) | - |
| 9461491 | Q83632016 | Shenzhen | owner | owner (BV owner, ship-db owner) | - |
| 9673185 | Q117110270 | Shinseto | name, operator, owner, build date | - | name, operator, owner, build date |
| 9209908 | Q117083040 | Sinokor Niigata | name, operator, owner, build date | - | name, operator, owner, build date |
| 9366512 | Q105766103 | Spirit Of Dubai | name, owner, builder, build date | - | name, owner, builder, build date |
| 9634646 | Q117028107 | St. John | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9242596 | Q83488881 | Star Comet | name, MMSI, operator, owner, deadweight, build date | - | name, MMSI, operator, owner, deadweight, build date |
| 9698381 | Q117111018 | Sunny Calla | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9669639 | Q117110156 | Sunny Iris | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9450583 | Q105767910 | Synergy Oakland | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9196840 | Q83488297 | Tampa I | MMSI, owner, deadweight, build date | MMSI (ship-db MMSI (not live)); owner (ship-db owner); deadweight (ship-db deadweight); build date (ship-db built year) | - |
| 9675834 | Q117110350 | Tampa Trader | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9398462 | Q83632377 | Tianjin | owner | owner (ship-db owner) | - |
| 9218650 | Q83489284 | Torrance | flag, MMSI, owner, deadweight, build date | flag (ship-db flag (not live)); MMSI (ship-db MMSI (not live)); owner (ship-db owner); deadweight (ship-db deadweight); build date (ship-db built year) | - |
| 9039028 | Q117080063 | Tropic Tide | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9625906 | Q117027920 | Tzini | name, operator, owner, builder, build date | - | name, operator, owner, builder, build date |
| 9710220 | Q84264112 | UASC Al Khor | name, operator, owner, build date | name (register name); operator (ship-db operator (not live)); owner (ship-db owner); build date (PSIX build year, ship-db built year) | - |
| 9629407 | Q84253835 | Vega Sky | name, MMSI, operator, owner, builder, build date | - | name, MMSI, operator, owner, builder, build date |
| 9406180 | Q84262091 | Vela | owner, builder | owner (DNV owner); builder (DNV yard) | - |
| 9297606 | Q84260697 | Visitor | name, MMSI, owner, build date | - | name, MMSI, owner, build date |
| 9430789 | Q83641665 | Vulpecula | owner, builder | owner (DNV owner); builder (DNV yard) | - |
| 9629419 | Q84253837 | X-Press Moy | name, MMSI, operator, owner, build date | - | name, MMSI, operator, owner, build date |
| 9305582 | Q52375137 | Yantian I | owner, build date | owner (ship-db owner); build date (ship-db built year) | - |
| 9322346 | Q105764479 | Yokohama Star | owner, build date | owner (ship-db owner); build date (PSIX build year, ship-db built year) | - |
| 9677026 | Q83631850 | ZIM Alabama | flag, operator, owner, build date | flag (PSIX flag, ITU flag, ship-db flag (not live)); operator (ship-db operator (not live)); owner (ship-db owner); build date (PSIX build year, ship-db built year) | - |
| 9464716 | Q84257824 | ZIM Asia | owner | owner (ship-db owner) | - |
| 9440801 | Q52379110 | ZIM Atlantic | owner | owner (DNV owner, ship-db owner) | - |
| 9366445 | Q83637752 | ZIM Australia | owner, builder | owner (ship-db owner); builder (ship-db shipyard) | - |
| 9395953 | Q84264551 | ZIM Baltimore | owner | owner (DNV owner, ship-db owner) | - |
| 9389382 | Q84258118 | ZIM China | none | - | - |
| 9431719 | Q84261751 | ZIM Iberia | owner | owner (DNV owner, ship-db owner) | - |
| 9403229 | Q85981943 | ZIM Luanda | operator, owner, build date | operator (ship-db operator (not live)); owner (DNV owner, ship-db owner); build date (PSIX build year, DNV build date, ship-db built year) | - |
| 9366471 | Q105766101 | ZIM New Zealand | owner, builder | owner (ship-db owner); builder (ship-db shipyard) | - |
| 9440837 | Q84262001 | ZIM Pacific | owner | owner (DNV owner, ship-db owner) | - |
| 9244922 | Q83488333 | ZIM Vietnam | owner | owner (DNV owner, ship-db owner) | - |
| 9231808 | Q52350963 | ZIM Virginia | owner | owner (ship-db owner) | - |
| 9318163 | Q105764351 | Zim Qingdao | name, operator, owner, build date | operator (ship-db operator (not live)); owner (ship-db owner); build date (ship-db built year) | name |
| 9398450 | Q83592471 | Zim Rotterdam | MMSI, owner, deadweight, build date | MMSI (ship-db MMSI (not live)); owner (ship-db owner); deadweight (ship-db deadweight); build date (ship-db built year) | - |

### 9c. Ships with no Wikidata item


Sixteen of the 32 ships with no item at the first check now have one: searched by IMO, they now have items (section 8a lists the ZIM-named ones). The 16 below have no item by IMO, and no item by name for the names searched. Name search (Wikidata label and alias) returned no ship match for these names. Four names failed on rate limits and need a retry. Matches for TOMBOY, SANTA MARINA, XIN AN and SPARROW were unrelated films, places or surnames.

| IMO | Ship | Search result | Next step |
|---|---|---|---|
| 1020629 | ECO BORA (register name) | No item by IMO or name | No item by name (searched; no ship match) |
| 1132290 | XIAN FENG JU HE / KEN LOVES HER | No item by IMO or name | Name search failed (rate limit); retry |
| 7801855 | none on record | No item by IMO or name | No name to search; IMO search found nothing |
| 9122332 | VINASHIN LINER 1 | No item by IMO or name | No item by name (searched; no ship match) |
| 9164603 | POS YOKOHAMA | No item by IMO or name | No item by name (searched; no ship match) |
| 9322334 | ZIM Vancouver / Vancouver Star | No item by IMO or name | No item by name (searched; no ship match) |
| 9329590 | VOSTOCHNY VOYAGER | No item by IMO or name | Name search failed (rate limit); retry |
| 9730866 | Santa Marina | No item by IMO or name | No item by name (searched; no ship match) |
| 9938949 | ZHONG GU LAN ZHOU | No item by IMO or name | No item by name (searched; no ship match) |
| 9938951 | ZHONG GU XI AN | No item by IMO or name | Name search failed (rate limit); retry |
| 9941104 | XIN AN | No item by IMO or name | No item by name (searched; no ship match) |
| 9960497 | ZIM Sparrow / Sparrow | No item by IMO or name | No item by name (searched; no ship match) |
| 9967043 | HAIAN ALFA | No item by IMO or name | No item by name (searched; no ship match) |
| 9968114 | TOYAMA TRADER | No item by IMO or name | Name search failed (rate limit); retry |
| 9980708 | PEGASUS GLORY | No item by IMO or name | No item by name (searched; no ship match) |
| 9974230 | MTT BANGKOK | No item by IMO or name | No item by name (searched; no ship match) |

## 10. GISIS screenshots (30 December)


Twelve GISIS ship particulars pages supplied by the user. All twelve ships are on the fleet list. The batch (98 commands, 12 items, preview clean) adds these, each sourced to GISIS (Q127514601), retrieved 30 December 2026:

| IMO | Ship | Added |
|---|---|---|
| 1037218 | DP World Rotterdam | Official name, label, MMSI (point in time), build date, gross tonnage |
| 9509803 | Contship Cup | Official names (Warnow Boatswain, then Contship Cup), label, MMSI, build date, flag start (Cyprus from 2012-03) |
| 9959541 | Eco Umande | Official name, label, MMSI, build date, flag history (Liberia 2024-03 to 2024-06, Malta from 2024-06) |
| 9985966 | Eco Ponente | Official name, label, MMSI, build date |
| 9985978 | Eco Zephyr | Official name, label, MMSI, gross tonnage |
| 9395927 | Carmel I | Official names (APL Bahrain, Zim Carmel, Carmel I), label, build date |
| 9255751 | Rotterdam Trader | Ten official names, label, MMSI, build date, gross tonnage |
| 9528419 | Yong Shun 8 | Five official names, label, MMSI, build date, gross tonnage, flags: Belize ended 2025-05 and Panama from 2025-05, earlier Comoros, India and St Vincent periods |
| 9177624 | Jin Xiu He | Four official names, label, MMSI, build date, flag history (Bahamas, Singapore, Liberia, Malta, then China from 2016-04) |
| 9242596 | Star Comet | Five official names, MMSI, build date |
| 9227027 | Sunny Phoenix | Four official names, label, MMSI, build date, flags: Hong Kong ended 2023-01 and Bahamas from 2023-01 (GISIS decides the conflict), earlier Cyprus period |
| 9783655 | Seamaster | Official name, label, MMSI, build date, gross tonnage, flag start (Panama from 2018-09) |

Judgement calls:

- **Dates.** GISIS gives the start of each name, flag and period. Where a name or flag has a later entry, its end is the next start date. Report precision: month where GISIS gives a month, year where it gives only a year.
- **MMSI.** Added as a point in time (P585) of 30 December 2026, the date of the GISIS snapshot.
- **Owners not added.** The registered owners are single-ship companies, which the skill says not to add. The owners of Contship Cup, Eco Umande, Eco Ponente, Eco Zephyr, Rotterdam Trader, Sunny Phoenix, Yong Shun 8 and Jin Xiu He are not in this batch.
- **Not in GISIS.** Operator, builder and deadweight are not on these pages, so they are not in this batch.
- **Flags left alone.** GISIS lists two flags with the same start date for DP World Rotterdam, Eco Ponente, Eco Zephyr, Carmel I, Rotterdam Trader and Star Comet. These look like a second register or a dual entry, and I could not tell which is the flag state, so the batch makes no flag change for them. Please say which flag to use for each.
- **Names not used.** The "Bermuda" entries in the Carmel I name list look like flag values in the name column, so they are not used as names. The Carmel I label was "Bermuda" and is now "Carmel I".
- **Comoros.** Q970 is Comoros, as confirmed by the user.
- **Existing values.** Where an item already had the same value, nothing was added.

## 11. Register sources added to Wikidata statements


The batch in `reports/next_quickstatements.txt` now has 115 commands on 20 items (preview clean, none would fail). Section 10 covers the GISIS screenshots. This section adds the register data we hold.

- **15 references on existing statements.** Each one is a Wikidata statement with no reference whose value matches a PSIX, Korean Register or DNV record exactly: 6 gross tonnage, 3 deadweight, 2 length, 4 flags. The reference is added to the existing statement; no value changes.
- **2 new flags, dated by PSIX certificate.** ZIM Alabama (9677026) Liberia, with a point in time of 2021-10-27. ZIM Thailand (9936513) Thailand, with a point in time of 2025-07-27. The PSIX records don't give a start date, so the certificate date is used as a point in time rather than a start.
- **Not added.** Four Star (9280835) has an Israel flag already, ended, so PSIX's Israel record adds nothing. Nestos (9954175) already has a build event with a date, so no build date is added.

Still unreferenced on Wikidata, and why:

| Property | Unreferenced | Matched by register data | Why not added |
|---|---|---|---|
| Flag (P8047) | 75 | 4 (plus 2 new flags above) | Most items have no register record; flag periods need dates the registers don't give |
| Gross tonnage (P1093) | 55 | 6 | Most items have no PSIX, Korean Register or DNV record |
| Builder (P176) | 67 | 0 | Shipyard names need matching to shipyard items, which aren't mapped |
| IMO (P458) | 84 | 0 | No register record for most items; ship-db covers only the ZIM ships already done in section 7 |
| Length (P2043) | 60 | 2 | As for gross tonnage |
| Deadweight (P4519) | 46 | 3 | As for gross tonnage |
| MMSI (P587) | 44 | 0 | ITU and EconDB records have no retrieval date, so a reference can't be dated |
| Official name (P1448) | 15 | 0 | Register names don't match the official names on the items |
| Operator (P137) | 8 | 0 | Operators are the user's call (ZIM rules) |
| Owner (P127) | not counted | 0 | Owners are mostly single-ship companies, which the skill says not to add |

Open point: PSIX gives the name ZIM BARCELONA for IMO 9280835, which is Four Star. GISIS gives FOUR STAR for the same IMO. No name was added from PSIX. Please confirm which name to use.

## 12. Official names and name history from ship-db


The batch now has 207 commands on 52 items (preview clean, no new problems). These lines are added to the batch:

- **75 ended name periods.** Former names and the ZIM name from the ship-db records, with start and end years, for ZIM-named ships already on Wikidata. Each one is sourced to the ship-db page for that ship. Years are used as given (year precision).
- **2 ongoing names.** Names from ship-db with a start year and no end year, which you approved. Each is dated by its start year and has no end.
- **15 start dates on existing names.** Where Wikidata already has the same name without a start date, the ship-db start year is added to that statement, so no duplicate is created.
- **1 label.** ZIM Qingdao's label changed to Qingdao Star, to match its current ship-db name.

Not added, for your decision:

| IMO | Item | Wikidata now | Ship-db | Why |
|---|---|---|---|---|
| 9196840 | ZIM Tampa (Q83488297) | TAMPA I (twice, live) | TAMPA I from 2025 | Two live statements with the same name; needs one removed |
| 9398450 | ZIM Rotterdam (Q83592471) | ZIM ROTTERDAM (live) | ROTTERDAM from 2024 | Name change: is ZIM ROTTERDAM now ended? |
| 9403229 | ZIM Luanda (Q85981943) | ZIM LUANDA (live) | JAMAICA from 2025 | Name change: is ZIM LUANDA now ended? |
| 9677026 | ZIM Alabama (Q83631850) | ZIM ALABAMA (live) | PANDA 006 from 2024 | Name change: is ZIM ALABAMA now ended? |
| 9290567 | ZIM Hong Kong / Santa Loretta (Q6717715) | SANTA LORETTA (live) | SANTA LORETTA from 2025 | The batch already adds a SANTA LORETTA period 2017–2022, so this statement's start is unclear |

Not covered: about 60 items still have no current official name. Their only source is a current name from ship-db (now usable) or a register, and for most of them neither is on hand.

## 13. GISIS records supplied 30 December (second set)

Five more GISIS ship particulars pages, all for ships on the fleet list. The GISIS source is Q127514601, retrieved 30 December 2026. The lines for these records are now in the batch: 258 commands on 57 items, preview clean.

| IMO | Ship (GISIS) | Names (effective) | Flags (effective) | MMSI | Built | GT | Registered owner (effective) |
|---|---|---|---|---|---|---|---|
| 1020629 | ECO BORA | ECO BORA (2025-09) | Malta (2025-09) | 249536000 | 2025-09 | 16,313 | Eco Bora H2509 SAS (2025-09-26) |
| 1056020 | HANSUNG WEIHAI | HANSUNG WEIHAI (2025-07) | Panama (2025-07) | 352005382 | 2025-07 | 4,867 | Hansung Weihai SA (2025-07-01) |
| 1132290 | XIAN FENG JU HE | XIAN FENG JU HE (2025-12) | Jamaica (2026-08); Panama (2025-12); China (2025-12) | 339301940 | 2025-12 | 18,637 | Yangzhou Xianfeng Shpg Affairs (2025-12-09) |
| 7801855 | MADELEINE I | MADELEINE I (2013-07); Sibirskiy-2103 (1980) | Paraguay (2011-09); Belize (2010-06); Russian Federation (2010-03); Belize (2010-03); Russian Federation (2004-01); Russian Federation (1992-01); U.S.S.R. [historical] (1980) | 755003696 | 1980-07 | 3,366 | Martek Shipping SA (2011-06-11) |
| 9322334 | VANCOUVER STAR | VANCOUVER STAR (2023-09); Zim Vancouver (2012-04); Pearl River I (2007-09); Zim Vancouver (2007-08) | Marshall Islands (2023-09); Israel (2019-04); Liberia (2007-08) | 538010794 | 2007-08 | 39,906 | Union Shipping & Trading Corp (2018-12-17) |

Notes:

- **1020629 (ECO BORA):** no Wikidata item by IMO or name, so the batch creates one (container ship, IMO, name, Malta flag, MMSI, build date, gross tonnage). This settles the name, flag and build date that section 5a was waiting on.
- **1056020 (HANSUNG WEIHAI):** has a Wikidata item (Q143390230). The item already has the name, Panama flag and MMSI, each with a reference. The batch adds the build date (2025-07) and gross tonnage (4,867).
- **1132290 (XIAN FENG JU HE):** no item, so the batch creates one with the current Jamaica flag from 2026-08. GISIS also lists Panama and China from 2025-12, with the same start date, so their order and dates need a decision. Those two flags are not in the batch.
- **7801855 (MADELEINE I):** no item, so the batch creates one with the Paraguay flag from 2011-09 and the two names (Sibirskiy-2103 to 2013-07, then MADELEINE I). The earlier flag history has entries with the same start dates (Belize and Russian Federation in 2010-03), so those are not in the batch.
- **9322334 (VANCOUVER STAR, ex Zim Vancouver):** no item, so the batch creates one with the four names, the three flags (Liberia, Israel, Marshall Islands), MMSI, build date and gross tonnage. ZIM as operator is still open (section 8b) and is not in the batch.

## 14. Current status of every ship with an IMO

196 ships have a confirmed IMO: the 195 on the fleet list and GSL Valerie (9315874). 165 have a Wikidata item; 31 do not. The batch creates four of those (Eco Bora, Xian Feng Ju He, Madeleine I, Vancouver Star). GSL Valerie has an item (Q105333908), so it is counted in the 165.

Columns: **Registers with a record** are the sources that returned a record for the ship. **Searched, no record** are sources that were searched and returned nothing, so they need no repeat. **Missing, not in batch** are Wikidata fields with no statement and no line in the batch. **In batch** are the fields the batch fills. **Unreferenced** are statements with no source. **IACS** is the class and status from the IACS list (section 16). Sorted by name.

| IMO | Ship | Item | IACS | Registers with a record | Searched, no record | Missing, not in batch | In batch | Unreferenced |
|---|---|---|---|---|---|---|---|---|
| 9360984 | Admiral Mars | Q52377627 | BV (Delivered) | EU MRV, EconDB | PSIX, DNV, Lloyd's | operator, owner | - | P8047, P587 |
| 1100637 | AGATE | none | NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | all (no item) | - | - |
| 9415985 | Al Yasra | Q86060079 | KR (Delivered) | none | PSIX, DNV | MMSI, operator, owner, builder | - | P1448, P4519, P1093, P2043, P458 |
| 9324849 | ANL Windarra | Q52375731 | NKK (Delivered), NV | PSIX, DNV, EconDB | Lloyd's | operator, owner | - | P1448, P8047, P587, P176, P2043 |
| 9398448 | Antwerp | Q84264842 | KR (Reassigned) | PSIX, ITU, KR, ship-db | DNV, Lloyd's | owner | - | - |
| 9968097 | Aquamarine | Q143002963 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9395109 | AS Fabiana | Q83641594 | ABS (Delivered) | PSIX, EU MRV | DNV | name, MMSI, owner, builder, deadweight | - | P8047, P137, P2043 |
| 9395020 | As Felicia | Q84261074 | ABS (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, MMSI, owner, builder | - | P8047, P137, P4519, P1093, P2043, P458 |
| 9395111 | As Fiorella | Q84261081 | ABS (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, MMSI, owner, builder | - | P8047, P137, P4519, P1093, P2043, P458 |
| 9366457 | Asiatic Wave | Q84260167 | BV (Delivered), NV (Withdrawn) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, MMSI, operator, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 9414137 | Atlantic South | Q84259982 | NV | DNV | PSIX | name, MMSI, operator, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 9453365 | Bella Schulte | Q83647897 | RINA (Delivered), NV (Withdrawn) | PSIX, EU MRV, EconDB | DNV, Lloyd's | flag, MMSI, operator, owner, deadweight | - | P176 |
| 9395927 | Bermuda | Q84264552 | NV (Delivered), NV (Delivered) | PSIX, ITU, DNV, ship-db, GISIS | - | operator, owner | name | P8047, P176, P4519, P1093, P2043, P458 |
| 9733820 | Box Endurance | Q104036045 | LRS (Delivered), LRS (Delivered) | PSIX, Lloyd's, EconDB | DNV | name, operator, owner | - | P8047, P587, P176, P4519, P1093, P2043, P458 |
| 9216987 | Buenos Aires Express | Q84595025 | RINA (Delivered), RINA (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, flag, MMSI, operator, owner, deadweight | - | P176, P1093, P2043, P458 |
| 9664275 | Cap Avatele | Q83637952 | LRS (Withdrawn), RINA (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, MMSI, operator, owner, deadweight | - | P8047, P176, P1093, P2043 |
| 9461506 | Charleston | Q105768286 | BV (Delivered), BV (Delivered) | PSIX, ITU, BV, ship-db | DNV | owner | - | - |
| 9960552 | Condor | Q135905123 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9507702 | Contship Era | Q105770228 | BV (Withdrawn), RINA (Delivered) | EU MRV, EconDB | PSIX, DNV, Lloyd's | name, operator, owner | - | P8047, P587, P176, P4519, P1093, P2043, P458 |
| 9450375 | CPO Hamburg | Q84262195 | NV (Delivered), NV (Delivered) | PSIX, DNV, EU MRV, EconDB | Lloyd's | name, MMSI, owner | - | P8047, P137, P176, P4519, P1093, P2043, P458 |
| 9799915 | Crystal Arrow | Q84257974 | ABS (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, MMSI, operator, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 9307229 | CSCL Pusan | Q83631896 | LRS (Delivered), LRS (Delivered) | PSIX, Lloyd's, EU MRV, EconDB | DNV | MMSI, operator, owner, deadweight | - | P8047, P176 |
| 9954151 | Danube | Q143128037 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner, builder | - | - |
| 9615339 | Dongjin Venus | Q117116284 | KR (Delivered), KR (Delivered) | none | PSIX, DNV | name, operator, owner, builder | - | P8047, P587, P458 |
| 1037218 | DP WORLD ROTTERDAM | Q141302372 | ABS (Delivered) | PSIX, GISIS | DNV | flag, operator, owner, builder, deadweight | name, MMSI, GT | P2043, P458 |
| 9295517 | EA Baru | Q83640973 | NV (Reinstated), NV (Reinstated) | PSIX, DNV, EU MRV | - | operator, owner, deadweight | - | P8047, P176 |
| 1020629 | ECO BORA | none | ABS (Delivered) | PSIX, GISIS | DNV | all (no item) | item created | - |
| 9985966 | ECO PONENTE | Q132151531 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | flag, operator, owner, deadweight | name, MMSI | P176, P1093, P2043, P458 |
| 9959541 | ECO UMANDE | Q131937292 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | operator, owner, builder, deadweight | name, MMSI | P8047, P1093, P2043, P458 |
| 9985978 | ECO ZEPHYR | Q132133351 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | flag, operator, owner, builder, deadweight | name, MMSI, GT | P2043, P571, P458 |
| 9127538 | Egy Future | Q84265715 | NV (Reinstated) | PSIX, DNV | - | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9968918 | ELBTOWER | none | ABS (Delivered) | PSIX, EU MRV | DNV | all (no item) | - | - |
| 9200706 | ESL Mundra | Q52349107 | NV (Reinstated), NV (Reinstated) | ship-db, GISIS | Lloyd's | owner | - | P1448, P176 |
| 9293818 | Ever Conquest | Q83602958 | NV, NV | PSIX, DNV | - | flag, MMSI, owner, deadweight | - | P137, P176 |
| 9249233 | Ever Pride | Q83632074 | NKK (Delivered) | EU MRV | PSIX, DNV | owner, builder, deadweight | - | P1093 |
| 9280835 | Four Star | Q52354063 | not in IACS | PSIX, ship-db, GISIS | ITU, DNV, Lloyd's | name, flag, operator, owner | - | - |
| 9403839 | Gan-Sea | Q83571906 | BV (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, MMSI, operator, owner, builder, deadweight | - | P458 |
| 9954163 | Ganges | Q143128038 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner, builder | - | - |
| 1100649 | GARNET | none | NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | all (no item) | - | - |
| 9742039 | Glory Guandong | Q104097902 | NKK (Delivered) | none | PSIX, DNV | name, operator, owner, builder | - | P8047, P587, P4519, P1093, P2043, P458 |
| 9741982 | Glory Guangzhou | Q104097900 | NKK (Delivered), NKK (Delivered) | EconDB | PSIX, DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P4519, P1093, P2043, P458 |
| 9865984 | Green Earth | Q104380753 | NKK (Delivered), NKK (Delivered) | EconDB | PSIX, DNV, Lloyd's | name, operator, owner | - | P8047, P587, P4519, P1093, P2043, P458 |
| 9260457 | GSL Alexandra | Q117024061 | RINA | PSIX, EconDB | DNV, Lloyd's | owner | - | P1448, P176, P458 |
| 9260433 | GSL Effie | Q52353098 | RINA (Delivered) | PSIX | DNV | owner, deadweight | - | P1448, P176, P1093, P2043, P458 |
| 9315874 | GSL VALERIE | Q105333908 | NV, NV | VesselFinder, batch 94920 | - | - | GSL Valerie: 3 reference lines (instance of, IMO, length) | P31, P458, P2043 (221 m), P2049, P2262, P2052, P729, P532, P176, P4519 (39,200 t) |
| 9967043 | HAIAN ALFA | none | ABS (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 1056020 | Hansung Weihai | Q143390230 | KR (Delivered) | PSIX, GISIS | DNV | operator, owner, builder, deadweight, GT, length, build | GT and build date (2025-07) in batch | - |
| 9117820 | Harbour Ruby | Q117081859 | KR (Delivered), KR (Delivered) | none | PSIX, DNV | name, operator, owner | - | P8047, P587, P458 |
| 9960564 | Hawk I | Q141256450 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9138252 | He Jin | Q117011982 | CCS (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, operator, owner | - | P8047, P587, P176, P458 |
| 9255751 | Hermann Schepers | Q113520593 | PRS (Delivered) | EU MRV, GISIS | PSIX, DNV | flag, operator, owner, deadweight | name, MMSI, GT | P176, P2043, P458 |
| 9693953 | Heung A Akita | Q117110847 | KR (Delivered), KR (Delivered) | none | PSIX, DNV | name, operator, owner, builder | - | P8047, P587, P458 |
| 9405100 | Iberian Express | Q105767142 | KR (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, operator, owner | - | P8047, P587, P176, P4519, P1093, P2043, P458 |
| 9138367 | IMO 9138367 | Q117082180 | not in IACS | EconDB | PSIX, DNV, Lloyd's | name, operator, owner | - | P8047, P587, P176, P458 |
| 9783655 | IMO 9783655 | Q89893388 | LRS (Delivered) | PSIX, Lloyd's, EU MRV, EconDB, GISIS | DNV | operator, owner, deadweight, length | name, MMSI, GT | P8047, P176, P458 |
| 9936513 | IMO 9936513 | Q141256307 | NKK (Delivered) | PSIX, ship-db | ITU, DNV | MMSI, operator, owner, builder | name, flag | P458 |
| 9968059 | Jade I | Q143002950 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9477359 | Jamila | Q84261988 | LRS (Delivered), LRS (Delivered), NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9968061 | Jasper | Q143002955 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9923968 | KANWAY FORTUNE | none | NKK (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 9389693 | Kingston | Q85978601 | NV | ship-db, GISIS | Lloyd's | MMSI, owner | - | P176, P4519, P1093, P2043, P458 |
| 9326952 | Lucy Borchard | Q83493381 | NV, NV | PSIX, DNV, EU MRV | - | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 7801855 | Madeleine I | none | not in IACS | EconDB, GISIS | PSIX, DNV, Lloyd's | all (no item) | item created | - |
| 9894648 | Maersk Narvik | Q110378764 | NKK (Delivered), NKK (Delivered) | none | PSIX, DNV | MMSI, owner, builder, deadweight, length | - | P8047, P1093, P458 |
| 9894686 | Maersk Noresund | Q142911512 | NKK (Delivered), NKK (Delivered) | none | PSIX, DNV | deadweight | - | - |
| 9840726 | Maersk Songkhla | Q104379753 | NKK (Delivered) | none | PSIX, DNV | builder | - | P587, P4519, P1093, P2043, P458 |
| 9710232 | Maira XL | Q84264116 | RINA (Delivered), RINA (Delivered), NV (Withdrawn) | PSIX, ITU, ship-db | DNV | operator, owner | name | P8047, P176, P4519, P1093, P2043, P458 |
| 9932933 | MARLA TIGER | none | ABS (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | all (no item) | - | - |
| 9634684 | MCC Shanghai | Q84263755 | NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | name, MMSI, operator, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 9401075 | Melina | Q84259696 | RINA (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9954187 | Mississippi | none | NV (Delivered) | PSIX, ITU, DNV | - | all (no item) | - | - |
| 9407134 | MOL Emerald | Q52378348 | NV | PSIX, DNV, EU MRV, EconDB | Lloyd's | name, operator, owner | - | P587, P176, P1093, P2043, P458 |
| 9968073 | Moonstone | Q143002990 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9619438 | MSC Albany | Q83639830 | LRS (Withdrawn), RINA | PSIX, EU MRV | DNV | MMSI, operator, owner, deadweight | - | P176 |
| 9605279 | MSC Amalfi | Q84263723 | NV (Delivered) | PSIX, DNV, EU MRV | - | MMSI, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 1031226 | MSC Licia X | Q142935814 | LRS (Delivered) | PSIX | DNV | owner, builder, deadweight, length, build | - | - |
| 9189354 | MSC Matera VI | Q52347133 | BV (Delivered), BV (Delivered) | ship-db, GISIS | Lloyd's | owner, deadweight | - | P1448, P587, P176, P2043 |
| 9299525 | MSC Toronto VIII | Q84264451 | NV, NV | PSIX, DNV, EU MRV | - | MMSI, owner | - | P176, P4519, P1093, P2043, P458 |
| 9974230 | MTT BANGKOK | none | BV (Withdrawn), NKK (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 9528419 | MV Jindal Kamakshi | Q20894598 | BV (Delivered) | GISIS | PSIX, DNV | operator, owner, builder, deadweight, length | name, MMSI, GT | P8047, P458 |
| 9324875 | Navios Indigo | Q52375742 | NV | PSIX, DNV, EU MRV, EconDB | Lloyd's | operator, owner | - | P1448, P8047, P587, P176 |
| 9308003 | Navios Summer | Q84260925 | NV (Reinstated), NV (Reinstated) | PSIX, DNV | - | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9954175 | Nestos | Q138034855 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | operator, owner, builder | name | P8047, P458 |
| 9751755 | New Mingzhou 68 | Q104098386 | CCS (Delivered) | EconDB | PSIX, DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P4519, P1093, P2043, P458 |
| 9398400 | Ningbo | Q84264845 | ABS (Delivered), KR (Withdrawn) | PSIX, ITU, ship-db | DNV | owner | - | P176, P4519 |
| 9744685 | Nordlily | Q84264263 | NV (Delivered), NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | name, MMSI, operator, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 9667095 | Oceana | Q117028584 | BV (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9827334 | OLEANDER | none | NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | all (no item) | - | - |
| 9329576 | Osaka Voyager | Q105764699 | KR (Delivered), KR (Delivered) | none | PSIX, DNV | name, operator, owner | - | P8047, P587, P176, P4519, P1093, P2043, P458 |
| 9177624 | Pacific Fighter | Q83641450 | not in IACS | PSIX, EconDB, GISIS | DNV, Lloyd's | operator, owner, deadweight | name, MMSI | P8047, P176, P1093 |
| 9154828 | Pacific Grace | Q117114085 | NKK (Delivered) | EconDB | PSIX, DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9980708 | PEGASUS GLORY | none | KR (Delivered) | none | PSIX, DNV | all (no item) | - | - |
| 9707522 | Pegasus Peta | Q104034882 | KR (Delivered) | none | PSIX, DNV | name, operator, owner | - | P8047, P587, P4519, P1093, P2043, P458 |
| 9960526 | Pelican I | Q141256447 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9122332 | Phuc Hung | none | not in IACS | PSIX, EconDB, GISIS | DNV, Lloyd's | all (no item) | - | - |
| 9334521 | Pontresina | Q105764899 | ABS (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, operator, owner | - | P8047, P587, P176, P4519, P1093, P2043, P458 |
| 9481520 | Porto | Q84262208 | NV (Delivered), NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9164603 | POS YOKOHAMA | none | KR (Delivered) | none | PSIX, DNV | all (no item) | - | - |
| 9158745 | Ratha Bhum | Q117082422 | NKK (Delivered) | none | PSIX, DNV | name, operator, owner, builder | - | P8047, P587, P458 |
| 9144718 | Renate P | Q83642582 | NV (Reinstated) | DNV, EU MRV, EconDB | PSIX, Lloyd's | name, MMSI, operator, owner, deadweight | - | P8047, P176, P2043 |
| 9398412 | San Diego | Q84264850 | KR (Delivered), KR (Delivered) | PSIX, ITU, KR, ship-db | DNV | owner | - | - |
| 9290555 | Santa Linea | Q6717719 | NV, NV | ship-db, GISIS | Lloyd's | owner | - | P137, P176, P2043 |
| 9290567 | Santa Loretta | Q6717715 | NV, NV | ship-db | Lloyd's | owner | - | P137 |
| 9730866 | Santa Marina | none | ABS (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 9968011 | Sapphire | Q143002959 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9250971 | Savannah | Q117023857 | NKK (Delivered) | PSIX, ITU, ship-db | DNV | owner | - | P8047, P587, P176, P458 |
| 9383297 | Seaboard Ranger | Q84261876 | NV (Delivered) | PSIX, DNV, EconDB | Lloyd's | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9014030 | Seaboard Sun | Q117079710 | RINA, RINA | PSIX | DNV | name, operator, owner | - | P8047, P587, P176, P458 |
| 9960538 | Seagull | Q141256448 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9625920 | Seamaster | Q117027922 | BV (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9632820 | Seasmile | Q117028074 | LRS (Delivered) | PSIX, Lloyd's, EU MRV, EconDB | DNV | name, operator, owner | - | P8047, P587, P176, P458 |
| 9227027 | Seaspan Dalian | Q107070006 | NV | PSIX, DNV, EU MRV, GISIS | - | operator, owner, deadweight | name, MMSI | P8047, P176, P458 |
| 9227039 | Seaspan Felixstowe | Q117023063 | NV | PSIX, DNV, EU MRV, EconDB | Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9437385 | Seaspan Loncomilla | Q84262112 | RINA (Delivered) | PSIX, EconDB | DNV, Lloyd's | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9305570 | Shanghai | Q1024166 | NV, NV | ship-db, GISIS | Lloyd's | owner | - | P587, P1093 |
| 9322322 | Shekou Star | Q83488955 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | operator, owner | - | P176, P1093, P2043, P458 |
| 9461491 | Shenzhen | Q83632016 | BV (Delivered), BV (Delivered) | PSIX, ITU, BV, ship-db, GISIS | DNV | owner | - | - |
| 9673185 | Shinseto | Q117110270 | not in IACS | EconDB | PSIX, DNV, Lloyd's | name, operator, owner | - | P8047, P587, P176, P458 |
| 9209908 | Sinokor Niigata | Q117083040 | KR (Delivered), KR (Delivered) | none | PSIX, DNV | name, operator, owner | - | P8047, P587, P176, P458 |
| 9366512 | Spirit Of Dubai | Q105766103 | ABS (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, owner, builder | - | P8047, P587, P4519, P1093, P2043, P458 |
| 9634646 | St. John | Q117028107 | BV (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9242596 | Star Comet | Q83488881 | RINA (Delivered) | PSIX, EU MRV, GISIS | DNV | operator, owner, deadweight | name, MMSI | P8047, P176, P458 |
| 9698381 | Sunny Calla | Q117111018 | ABS (Withdrawn), KR (Delivered), NKK (Withdrawn) | EconDB | PSIX, DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9669639 | Sunny Iris | Q117110156 | KR (Withdrawn), NKK (Delivered) | none | PSIX, DNV | name, operator, owner, builder | - | P8047, P587, P458 |
| 9450583 | Synergy Oakland | Q105767910 | NV | PSIX, DNV, EconDB | Lloyd's | name, operator, owner, builder | - | P8047, P587, P4519, P1093, P2043, P458 |
| 9196840 | Tampa I | Q83488297 | LRS (Delivered), LRS (Delivered) | Lloyd's, ship-db, GISIS | - | MMSI, owner, deadweight | - | P176, P1093, P2043, P458 |
| 9675834 | Tampa Trader | Q117110350 | LRS (Delivered), LRS (Delivered) | PSIX, DNV, Lloyd's, EconDB | - | name, operator, owner, builder | - | P8047, P587, P458 |
| 9398462 | Tianjin | Q83632377 | ABS (Delivered), KR (Withdrawn), KR (Withdrawn) | PSIX, ITU, ship-db | DNV | owner | - | P176 |
| 9218650 | Torrance | Q83489284 | RINA (Delivered), RINA (Delivered) | ship-db, GISIS | Lloyd's | flag, MMSI, owner, deadweight | - | P176 |
| 9968114 | TOYAMA TRADER | none | KR (Delivered) | none | PSIX, DNV | all (no item) | - | - |
| 9039028 | Tropic Tide | Q117080063 | BV | PSIX, EconDB | DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9625906 | Tzini | Q117027920 | BV (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9710220 | UASC Al Khor | Q84264112 | RINA (Delivered), RINA (Delivered), NV (Withdrawn), NV (Withdrawn) | PSIX, ITU, ship-db | DNV | operator, owner | name | P8047, P176, P4519, P1093, P2043, P458 |
| 9322334 | Vancouver Star (ex ZIM Vancouver) | none | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | all (no item) | item created | - |
| 9629407 | Vega Sky | Q84253835 | NKK (Delivered) | none | PSIX, DNV | name, MMSI, operator, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 9406180 | Vela | Q84262091 | NV (Delivered) | PSIX, ITU, DNV | - | owner, builder | - | - |
| 9297606 | Visitor | Q84260697 | NV | PSIX, DNV, EU MRV | - | name, MMSI, owner | - | P8047, P137, P176, P4519, P1093, P2043, P458 |
| 9329590 | VOSTOCHNY VOYAGER | none | KR (Delivered), KR (Delivered) | none | PSIX, DNV | all (no item) | - | - |
| 9430789 | Vulpecula | Q83641665 | NV (Delivered), NV (Delivered) | PSIX, ITU, DNV | - | owner, builder | - | - |
| 9509803 | Warnow Boatswain | Q84262132 | NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | operator, owner, builder | name, MMSI | P8047, P4519, P1093, P2043, P458 |
| 9629419 | X-Press Moy | Q84253837 | NV (Delivered) | PSIX, DNV | - | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 1132290 | Xian Feng Ju He | none | not in IACS | PSIX, EconDB, GISIS | DNV, Lloyd's | all (no item) | item created | - |
| 9941104 | XIN AN | none | CCS (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 9305582 | Yantian I | Q52375137 | NV, NV | ship-db, GISIS | Lloyd's | owner | - | P587, P176 |
| 9322346 | Yokohama Star | Q105764479 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner | - | P587, P4519, P1093, P2043, P458 |
| 9938949 | ZHONG GU LAN ZHOU | none | CCS (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 9938951 | ZHONG GU XI AN | none | CCS (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 9677026 | ZIM Alabama | Q83631850 | ABS (Delivered) | PSIX, ITU, ship-db | DNV | operator, owner | flag | P176 |
| 9960540 | ZIM Albatross | Q135750600 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9968085 | ZIM Alexandrite | Q143002967 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9967952 | ZIM Amber | Q143002971 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9244934 | ZIM America | Q84260493 | NV | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9963217 | ZIM Aries | none | LRS (Delivered) | PSIX, ITU, ship-db | DNV | all (no item) | - | - |
| 9464716 | ZIM Asia | Q84257824 | LRS (Delivered), LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner | - | P176, P4519 |
| 9440801 | ZIM Atlantic | Q52379110 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | P1448, P176 |
| 9366445 | ZIM Australia | Q83637752 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, builder | - | - |
| 9395953 | ZIM Baltimore | Q84264551 | NV (Delivered), NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9936525 | ZIM Bangkok | none | NKK (Delivered) | PSIX, ship-db | ITU, DNV | all (no item) | - | - |
| 9945485 | ZIM Canada | Q143003006 | LRS (Delivered) | PSIX, ITU, ship-db | DNV | owner, builder, deadweight | - | - |
| 9389382 | ZIM China | Q84258118 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | - | - | - |
| 9973690 | ZIM COLORADO | none | NV (Delivered) | PSIX, DNV, EconDB, ship-db | Lloyd's | all (no item) | - | - |
| 9967964 | ZIM Coral | Q143002975 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9968047 | ZIM Diamond | Q143002988 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9960502 | ZIM Eagle | Q135904975 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9967976 | ZIM Emerald | Q143002979 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9960514 | ZIM Falcon | Q143128035 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9963229 | ZIM Gemini | none | LRS (Delivered) | PSIX, ITU, ship-db | DNV | all (no item) | - | - |
| 9431719 | ZIM Iberia | Q84261751 | NV | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9403229 | ZIM Luanda | Q85981943 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | operator, owner | - | P1448, P176, P4519, P1093, P2043, P458 |
| 9973688 | ZIM MACKENZIE | none | NV (Delivered) | PSIX, DNV, EconDB, ship-db | Lloyd's | all (no item) | - | - |
| 9389708 | ZIM MONACO | none | NV | ship-db, GISIS | Lloyd's | all (no item) | - | - |
| 9931111 | ZIM Mount Blanc | Q143002994 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9931123 | ZIM Mount Denali | Q143002995 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9932529 | ZIM Mount Elbrus | Q143003002 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9931109 | ZIM Mount Everest | Q143002992 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932517 | ZIM Mount Fuji | Q143003001 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932490 | ZIM Mount Kilimanjaro | Q143002998 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932505 | ZIM Mount Olympus | Q143002999 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9931135 | ZIM Mount Rainier | Q143002997 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932531 | ZIM Mount Vinson | Q143003004 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9366471 | ZIM New Zealand | Q105766101 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, builder | - | P4519 |
| 9967988 | ZIM Opal | Q143002983 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9440837 | ZIM Pacific | Q84262001 | NV (Reinstated) | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9967990 | ZIM Pearl | Q143002982 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9318163 | Zim Qingdao | Q105764351 | LRS (Delivered), LRS (Delivered) | Lloyd's, ship-db, GISIS | - | operator, owner | name | P8047, P587, P176, P4519, P1093, P2043, P458 |
| 9398450 | Zim Rotterdam | Q83592471 | KR (Delivered), KR (Delivered) | ship-db, GISIS | Lloyd's | MMSI, owner, deadweight | - | P8047, P176 |
| 9968009 | ZIM Ruby | Q143002984 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9931094 | ZIM Sammy Ofer | Q143002991 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9963231 | ZIM Scorpio | none | LRS (Delivered) | PSIX, ITU, ship-db | DNV | all (no item) | - | - |
| 9960497 | ZIM Sparrow | none | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | all (no item) | - | - |
| 9968035 | ZIM Spinel | Q143002987 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9968023 | ZIM Topaz | Q143002985 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9945473 | ZIM USA | Q143003005 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, builder | - | - |
| 9244922 | ZIM Vietnam | Q83488333 | NV | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9231808 | ZIM Virginia | Q52350963 | ABS (Delivered) | PSIX, ship-db | ITU, DNV | owner | - | P587, P458 |
| 9699115 | ZIM Wilmington | none | ABS (Delivered) | PSIX, ITU, ship-db | DNV | all (no item) | - | - |

## 15. Data pulls still needed, by place

Each row is one place to pull from. The ship list is the IMOs that have no lookup yet on that source. A lookup that returned nothing is in the "Searched, no record" column of section 14 and is not listed again. Counts are ships.

| Place | Why | Ships still needing a lookup | Count |
|---|---|---|---|
| IACS list (Equasis export, 17 Dec 2026) | Class and status | Not in the export; check a class register or GISIS: 9280835, 9138367, 7801855, 9177624, 9122332, 9673185, 1132290 | 7 |
| US Coast Guard PSIX (cgmix.uscg.mil) | Flag, GT, LOA, dwt, build year for US callers | 9200706, 9315874, 9389693, 9189354, 9290555, 9290567, 9305570, 9196840, 9218650, 9305582, 9389708, 9318163, 9398450 | 13 |
| ITU MARS ship stations (mmsapp.itu.int) | Flag and MMSI; one request every 10 s | 9360984, 1100637, 9415985, 9324849, 9395109, 9395020, 9395111, 9366457, 9414137, 9453365, 9733820, 9216987, 9664275, 9507702, 9450375, 9799915, 9307229, 9615339, 1037218, 9295517, 1020629, 9985966, 9959541, 9985978, 9127538, 9968918, 9200706, 9293818, 9249233, 9403839, 1100649, 9742039, 9741982, 9865984, 9260457, 9260433, 9315874, 9967043, 1056020, 9117820, 9138252, 9255751, 9693953, 9405100, 9138367, 9783655, 9477359, 9923968, 9389693, 9326952, 7801855, 9894648, 9894686, 9840726, 9932933, 9634684, 9401075, 9407134, 9619438, 9605279, 1031226, 9189354, 9299525, 9974230, 9528419, 9324875, 9308003, 9751755, 9744685, 9667095, 9827334, 9329576, 9177624, 9154828, 9980708, 9707522, 9122332, 9334521, 9481520, 9164603, 9158745, 9144718, 9290555, 9290567, 9730866, 9383297, 9014030, 9625920, 9632820, 9227027, 9227039, 9437385, 9305570, 9673185, 9209908, 9366512, 9634646, 9242596, 9698381, 9669639, 9450583, 9196840, 9675834, 9218650, 9968114, 9039028, 9625906, 9629407, 9297606, 9329590, 9509803, 9629419, 1132290, 9941104, 9305582, 9938949, 9938951, 9973690, 9973688, 9389708, 9318163, 9398450 | 122 |
| Class register: DNV (vesselregister.dnv.com) | Owner, manager, yard, GT, dwt for NV-classed ships | 9200706, 9315874, 9389693, 9290555, 9290567, 9305570, 9305582, 9389708 | 8 |
| Class register: Lloyd's Register (lr.org) | Class status, owner, yard for LRS-classed ships | 9619438, 1031226, 9322322, 9322334, 9322346, 9963217, 9464716, 9366445, 9945485, 9963229, 9366471, 9963231, 9945473 | 13 |
| Class register: ClassNK | Class status, owner, yard for NKK-classed ships | 9324849, 9249233, 9742039, 9741982, 9865984, 9936513, 9923968, 9894648, 9894686, 9840726, 9974230, 9154828, 9158745, 9250971, 9698381, 9669639, 9629407, 9936525 | 18 |
| Class register: Korean Register (screenshot) | Owner, GT, dwt for KR-classed ships without a record | 9415985, 9615339, 1056020, 9117820, 9693953, 9405100, 9398400, 9329576, 9980708, 9707522, 9164603, 9209908, 9698381, 9669639, 9398462, 9968114, 9329590, 9398450 | 18 |
| Class register: ABS (screenshot) | Owner, GT, dwt for ABS-classed ships | 9395109, 9395020, 9395111, 9799915, 1037218, 1020629, 9968918, 9967043, 9932933, 9398400, 9334521, 9730866, 9366512, 9698381, 9398462, 9677026, 9231808, 9699115 | 18 |
| Class register: Bureau Veritas | Owner, yard, dwt for BV-classed ships without a record | 9360984, 9366457, 9507702, 9403839, 9189354, 9974230, 9528419, 9667095, 9625920, 9634646, 9039028, 9625906 | 12 |
| Class register: RINA, CCS, PRS | Class status and owner | 9453365, 9216987, 9664275, 9507702, 9260457, 9260433, 9138252, 9255751, 9710232, 9401075, 9619438, 9751755, 9014030, 9437385, 9242596, 9218650, 9710220, 9941104, 9938949, 9938951 | 20 |
| GISIS (user screenshots) | Names, flags, MMSI, owner, GT; decides flag conflicts | 155 ships with no GISIS screenshot yet; request IMOs in short lists | 155 |
| Equasis (user login) | Flag and owner history where GISIS has no record | 9415985, 9395109, 9395020, 9395111, 9366457, 9414137, 9453365, 9216987, 9664275, 9450375, 9799915, 9307229, 9127538, 9293818, 9403839, 9936513, 9477359, 9326952, 9894648, 9634684, 9401075, 9619438, 9605279, 9299525, 9308003, 9744685, 9481520, 9144718, 9383297, 9437385, 9629407, 9297606, 9629419 | 33 |
| ship-db (www.ship-db.de) | Dated names, owners, operators | Done for the 85 ZIM IMOs; no other pull planned | 0 |
| Wikidata (fix, not a pull) | Ships with no item | 1100637, 1020629, 9968918, 1100649, 9967043, 9923968, 7801855, 9932933, 9954187, 9974230, 9827334, 9980708, 9122332, 9164603, 9730866, 9968114, 9322334, 9329590, 1132290, 9941104, 9938949, 9938951, 9963217, 9936525, 9973690, 9963229, 9973688, 9389708, 9963231, 9960497, 9699115 | 31 |

## 16. IACS check for every ship with an IMO

All 196 ships with a confirmed IMO were checked against the IACS list (Equasis export, 17 December 2026). 189 are in the list with one or more class rows; 7 are not. Classes: NV 92, LRS 22, ABS 18, KR 20, NKK 18, BV 14, RINA 14, CCS 5, PRS 1. 55 ships have more than one class row (the full result is in the IACS column of section 14).

| IMO | Ship | Result | Next step |
|---|---|---|---|
| 1132290 | - | Not in IACS list | Class and status: a class register or GISIS |
| 7801855 | - | Not in IACS list | Class and status: a class register or GISIS |
| 9122332 | - | Not in IACS list | Class and status: a class register; the item is a different ship (Phuc Hung) |
| 9280835 | Four Star | Not in IACS list | Class and status: a class register |
| 9138367 | IMO 9138367 | Not in IACS list | Class and status: a class register |
| 9177624 | Pacific Fighter | Not in IACS list | Class and status: a class register |
| 9673185 | Shinseto | Not in IACS list | Class and status: a class register |

## 17. Ships without an IMO

23 ships have no confirmed IMO: 16 in 17b and 7 in 17c. Section 17a records the 45 ships from section 4a, each with a proposed IMO from one IACS name match. All 45 IMOs are now on the fleet list. Nothing from this section is in the batch.

### 17a. One IACS name match

The 45 ships in section 4a each took the IMO of their single IACS name match. All 45 IMOs are now on the fleet list, so none is missing an IMO. Their register pulls are in section 15.

### 17b. Several IACS matches, or none

| Ship | Code | IACS IMOs | Next step |
|---|---|---|---|
| STAR VOYAGER | SV1 | 9754795 (KR) and 9968334 (NKK) | Candidate 9754795: KR record shows a container ship, Korea flag, built 2016. 9968334 is a bulk carrier (ClassNK, Panama, built 2024). Confirm with the operator's schedule before use. |
| VALOR | VQL | 9258179 (NV), 9628154 (NV) and 9993717 (BV) | Candidate 9628154: DNV record shows a container ship, Malta flag, built 2013, Costamare-managed. 9258179 is a tanker (DNV, Liberia, 2004) and 9993717 a charter yacht (BV, Cayman Islands, 2025). Confirm with the operator's schedule before use. |
| MACKENZIE | ZB7 | 9703588 (BV) and 9973688 (NV) | Candidate 9973688: DNV record shows a container ship, Madeira flag, built 2024, 65,922 dwt. 9703588 is a bulk carrier (BV, Liberia, 2016). Confirm with the operator's schedule before use. |
| GREEN VIEW | BWX | none | Try AIS, former names or the operator's list. |
| HONOR GLORY | VSA | none | Try AIS, former names or the operator's list. |
| JIA DE | ZFY | none | Try AIS, former names or the operator's list. |
| MAGELLAN STAR | DTQ | none | Try AIS, former names or the operator's list. |
| NEW CAMELLIA | NW5 | none | Try AIS, former names or the operator's list. |
| NEWPORT CYPRESS 02 | QNX | none | Try AIS, former names or the operator's list. |
| BEIJIAO HONGKONG BARGE | BJB | none | Try AIS, former names or the operator's list. |
| GSL AFRICA | LZH | none | Try AIS, former names or the operator's list. |
| HELGOLAND TRADER | FMQ | none | Try AIS, former names or the operator's list. |
| HONG KONG NANSHA BARGE | HDK | none | Try AIS, former names or the operator's list. |
| HONG KONG YANTIAN BARGE | HFY | none | Try AIS, former names or the operator's list. |
| SHUN TAI 18 | UT6 | none | Try AIS, former names or the operator's list. |
| TAVRIYA 5 | TYI | none | Try AIS, former names or the operator's list. |

### 17c. EconDB ships without an IMO (section 3)

| Ship | Call sign | MMSI | Type | Built | Result | Status |
|---|---|---|---|---|---|---|
| Zhong Hong 27 | BOQZ2 | 413285820 | Container | 2021 | Name search gives VesselFinder 9953171: Zhong Hong 27, container ship, China, built 2021, 25,427 dwt. The MMSI is not shown on the page. Not in PSIX, EU MRV, DNV or Lloyd's. | Possible match, not confirmed |
| Tian En 7 | – | 413696280 | Container | 2011 | Name search returns nothing. | Not found |
| Yuan Da Shi Dai | TEST | 413254340 | Container | 2020 | Name search gives VesselFinder 9916056, a general cargo ship, China, 8,800 dwt, built 2020. The type conflicts with the container entry. Not in PSIX, EU MRV, DNV or Lloyd's. | Doubtful |
| Xin Ou 15 | BQAZ9 | 413376010 | Container | 2010 | Name search returns nothing. | Not found |
| Tuo Yuan | BQHF3 | 413696150 | Container | – | Name search returns nothing. | Not found |
| Ze Yuan | BQHF4 | 413697940 | Container | – | Name search gives FENG ZE YUAN, IMO 9336270, MMSI 477407600. The MMSI does not match. | Rejected |
| Newport Cypress 99 | – | 574400594 | Cargo | – | Name search gives NEWPORT CYPRESS 96, IMO 574404073, Vietnam. The MMSI does not match. | Rejected |

