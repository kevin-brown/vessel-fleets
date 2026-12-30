# ZIM fleet review: ships that need information or a manual lookup

Updated 30 December 2026. This report lists only the ships that still have missing information or need a manual lookup. Earlier versions, with the full source notes, are in git history (commit `d47154e` and earlier).

Sources used: IACS vessels in class, DNV, US Coast Guard PSIX, ITU MARS, Bureau Veritas, Lloyd's Register, ABS, Korean Register, ClassNK, RINA, IMO GISIS (user upload), VesselFinder, EU MRV, Wikidata, and EconDB (user upload, used only to fill gaps and marked as a secondary source). Equasis is blocked this week.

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
| ZIM Canada | 9945485 | manager (register), deadweight | manager (Equasis substitute or MRV), register particulars |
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
| Aquamarine | 9968097 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| Ningbo | 9398400 | deadweight | 108427 | 84500 | Coast Guard |
| Shenzhen | 9461491 | flag | Liberia | Hong Kong | Coast Guard (undated) |
| Vela | 9406180 | deadweight | 50420.12 | 56535 | DNV |
| ZIM Albatross | 9960540 | deadweight | 63055 | 69000 | Coast Guard |
| ZIM Asia | 9464716 | deadweight | 54308 | 52360 | Coast Guard |
| ZIM Asia | 9464716 | MMSI | 636021664 | 538090522 | ITU |
| ZIM Australia | 9366445 | flag | Liberia | Marshall Islands | Coast Guard (undated) |
| ZIM Coral | 9967964 | length overall (ours) and convention length (Coast Guard), kept separate | 272 | 266.82 | Coast Guard (convention length) |
| ZIM Diamond | 9968047 | length overall (ours) and convention length (Coast Guard), kept separate | 271.98 | 266.82 | Coast Guard (convention length) |
| ZIM Falcon | 9960514 | deadweight | 63027 | 65275 | Coast Guard |
| ZIM Iberia | 9431719 | deadweight | 50300 | 39272 | Coast Guard |
| ZIM Mount Blanc | 9931111 | deadweight | 160978 | 81372 | Coast Guard |
| ZIM Mount Denali | 9931123 | length overall (ours) and convention length (Coast Guard), kept separate | 366.08 | 360.0 | Coast Guard (convention length) |
| ZIM Mount Denali | 9931123 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| ZIM Mount Vinson | 9932531 | length overall (ours) and convention length (Coast Guard), kept separate | 366.08 | 360.0 | Coast Guard (convention length) |
| ZIM New Zealand | 9366471 | deadweight | 12900 | 12595 | Coast Guard |
| ZIM New Zealand | 9366471 | flag | Liberia | Marshall Islands | Coast Guard (undated) |
| ZIM Ruby | 9968009 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| ZIM Spinel | 9968035 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| ZIM USA | 9945473 | length overall (ours) and convention length (Coast Guard), kept separate | 329.85 | 318.79 | Coast Guard (convention length) |
| ZIM USA | 9945473 | flag | Marshall Islands | Hong Kong | Coast Guard (undated) |
| ZIM Vietnam | 9244922 | deadweight | 101939 | 81208 | Coast Guard |
| ZIM Shekou | 9322322 | name | ZIM Shekou | SHEKOU STAR | Lloyd's Register public search (name) |
| ZIM Vancouver | 9322334 | name | ZIM Vancouver | VANCOUVER STAR | Lloyd's Register public search (name) |
| ZIM Yokohama | 9322346 | name | ZIM Yokohama | YOKOHAMA STAR | Lloyd's Register public search (name) |
| Antwerp | 9398448 | gross tonnage | 113980.00 (merged) | 114044 (treated as the same, within rounding) | Korean Register ship record (113980.00, ITC gross 113980.00); CSV and Wikidata (114044) |

## 2. Twelve tracker ships not on our list

These came from a MarineVesselTraffic list of 44 ZIM ships, checked against PSIX, VesselFinder, EU MRV, DNV and Wikidata. None has a ZIM operator statement on Wikidata yet. Missing for all: class, operator, owner and builder. Deadweight is missing because the VesselFinder parse failed for all 12. Full check results are in the register section below.

| Ship | IMO | Finding | Missing fields |
|---|---|---|---|
| ZIM Rotterdam | 9398450 | Probably ZIM (MRV owner ZF Rotterdam LP; GT and call sign match ZIM Antwerp) | operator, class, owner (single-ship LP), builder, deadweight |
| ZIM Shanghai | 9305570 | Probably ZIM in 2024 (MRV names it ZIM SHANGHAI); Wikidata says COSCO | operator (current), class, owner, builder, deadweight |
| ZIM Yantian | 9305582 | Probably ZIM in 2024 (MRV names it ZIM YANTIAN); Wikidata says COSCO | operator (current), class, owner, builder, deadweight |
| ZIM Monaco | 9389708 | Conflict: ZIM name only in a 2021 PSIX record; MRV names Danaos | operator, class, owner, builder, deadweight, Wikidata item |
| ZIM Tampa | 9196840 | Conflict: ZIM name only in a 2021 PSIX record; MRV names Achilleas; Wikidata says COSCO | operator, class, owner, builder, deadweight |
| ZIM Qingdao | 9318163 | Conflict: PSIX gives an Israeli flag; VesselFinder and MRV give Qingdao Star, Marshall Islands | operator, class, owner, builder, deadweight, flag |
| ZIM Europe | 9189354 | Conflict: AIS and Wikidata say MSC Matera VI (MSC); ZIM name from a 2023 PSIX record | operator, class, owner, builder, deadweight |
| ZIM Haifa | 9218650 | No ZIM name in any register (Torrance, Liberia) | operator, class, owner, builder, deadweight |
| ZIM Hong Kong | 9290567 | Not ZIM (Santa Loretta, Germany; CPO operator) | operator, class, owner, builder, deadweight |
| ZIM Newark | 9290555 | Not ZIM (Santa Linea, Germany); Wikidata label 'ZIM Newark' on a CPO item | operator, class, owner, builder, deadweight, Wikidata label |
| ZIM Kingston | 9389693 | Not ZIM (Kingston, Malta; Danaos MRV; ONE operator) | operator, class, owner, builder, deadweight |
| ZIM Pusan | 9200706 | Not ZIM (ESL Mundra, Liberia; Hapag-Lloyd operator) | operator, class, owner, builder, deadweight |

The DNV vessel records for 9305570 and 9305582 name them SHANGHAI and YANTIAN I, with managers Navilands Container Management and V.Ships Greece. Neither manager is ZIM, so these two ships still need a ZIM source before any operator line is drafted.

GSL Valerie (IMO 9315874) is a ZIM charter from the Global Ship Lease page. Its Wikidata lines are drafted in `reports/next_quickstatements.txt`, not yet run. Still missing: builder (the GSL page says only "Hyundai") and owner, which is a leasing company and so not added.

## 3. EconDB ships tagged ZIM that are not on our lists

EconDB lists 140 ships as operated by ZIM. 64 of them, with IMOs, are not on our 74-ship list or the tracker list. The EconDB operator field is a tag, so each ship needs a check that ZIM actually operates it.

Lookups run in this update: VesselFinder, IACS, EU MRV, US Coast Guard PSIX, DNV and Lloyd's Register public search. 64 of 64 ships have every register checked. ITU MARS was not run.

| Ship | IMO | VesselFinder (name, flag, GT, built) | IACS | PSIX (newest cert) | EU MRV company | DNV | Lloyd's | Verdict |
|---|---|---|---|---|---|---|---|---|
| Pusan C | 9307229 | PUSAN C, Cyprus, GT 108069, 2006 | LRS (Delivered) | PUSAN C, Cyprus, cert 2026-08-15 | Danaos Shipping Co LTD (2024) | not found | PUSAN C; Classed; owner Karlita Shipping Co Ltd | no ZIM link in these registers |
| C Hamburg | 9450375 | C HAMBURG, Liberia, GT 91203, 2009 | NV (Delivered) | C HAMBURG, Liberia, cert 2026-03-27 | Danaos Shipping Co LTD (2024) | record (C HAMBURG; services MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| GSL Alexandra | 9260457 | GSL ALEXANDRA, Liberia, GT 93496, 2004 | in IACS (row incomplete) | GSL ALEXANDRA, Liberia, cert 2026-04-29 | – | not found | not found | no ZIM link in these registers |
| Agate | 1100637 | AGATE, Marshall Islands, GT 75680, 2026 | NV (Delivered) | MISS MARILYN, United States, cert none | – | record (AGATE; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Garnet | 1100649 | GARNET, Marshall Islands, GT 75680, 2026 | NV (Delivered) | MEDITATION, United States, cert none | – | record (GARNET; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Zoi | 9216987 | ZOI, Liberia, GT 65059, 2000 | RINA (Delivered) | ZOI, Liberia, cert 2022-04-22 | – | not found | not found | no ZIM link in these registers |
| Colorado | 9973690 | COLORADO, Portugal, GT 52228, 2024 | NV (Delivered) | COLORADO, Portugal, cert 2025-07-03 | – | record (COLORADO; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Mackenzie | 9973688 | MACKENZIE, Portugal, GT 52228, 2024 | NV (Delivered) | MACKENZIE, Portugal, cert 2024-10-22 | – | record (MACKENZIE; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Seasmile | 9632820 | SEASMILE, Malta, GT 52467, 2013 | LRS (Delivered) | SEASMILE, Malta, cert 2017-06-29 | Thenamaris ConBulk Inc. (2025) | not found | SEASMILE; Classed; owner Quick Star Marine SA | no ZIM link in these registers |
| Seaspan Emerald | 9407134 | SEASPAN EMERALD, Singapore, GT 54940, 2009 | in IACS (row incomplete) | SEASPAN EMERALD, Hong Kong, cert 2024-09-05 | Seaspan Ship Management Ltd. (2025) | record (SEASPAN EMERALD; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Zhong Gu Lan Zhou | 9938949 | ZHONG GU LAN ZHOU, China, GT 54466, 2023 | CCS (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Zhong Gu XI An | 9938951 | ZHONG GU XI AN, China, GT 54466, 2023 | CCS (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Loncomilla | 9437385 | LONCOMILLA, Liberia, GT 40541, 2009 | RINA (Delivered) | LONCOMILLA, Liberia, cert 2025-12-18 | – | not found | not found | no ZIM link in these registers |
| Felixstowe | 9227039 | FELIXSTOWE, Bahamas, GT 39941, 2002 | in IACS (row incomplete) | FELIXSTOWE, Bahamas, cert 2026-01-09 | MIKI KISEN INC. (2025) | record (FELIXSTOWE; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Melina | 9401075 | MELINA, Marshall Islands, GT 40030, 2009 | RINA (Delivered) | MELINA, Marshall Islands, cert 2025-02-04 | TECHNOMAR SHIPPING INC-LIB (2024) | not found | not found | no ZIM link in these registers |
| Synergy Oakland | 9450583 | SYNERGY OAKLAND, Cyprus, GT 40030, 2009 | in IACS (row incomplete) | SYNERGY OAKLAND, Cyprus, cert 2024-01-18 | – | record (SYNERGY OAKLAND; services none) | not found | no ZIM link in these registers |
| Navios Indigo | 9324875 | NAVIOS INDIGO, Marshall Islands, GT 39906, 2007 | in IACS (row incomplete) | NAVIOS INDIGO, Marshall Islands, cert 2024-03-19 | Navios Containers Management (2024) | record (NAVIOS INDIGO; services ERS) | not found | no ZIM link in these registers |
| Spyros V | 9453365 | SPYROS V, Malta, GT 40542, 2011 | RINA (Delivered) | SPYROS V, Malta, cert 2025-11-13 | TECHNOMAR SHIPPING INC-LIB (2025) | not found | not found | no ZIM link in these registers |
| Navios Amarillo | 9324849 | NAVIOS AMARILLO, Marshall Islands, GT 39906, 2007 | NKK (Delivered) | NAVIOS AMARILLO, Marshall Islands, cert 2025-07-22 | – | record (NAVIOS AMARILLO; services ERS) | not found | no ZIM link in these registers |
| Porto | 9481520 | PORTO, Liberia, GT 28561, 2010 | NV (Delivered) | PORTO, Liberia, cert 2025-05-29 | – | record (PORTO; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Pontresina | 9334521 | PONTRESINA, Liberia, GT 28270, 2008 | ABS (Delivered) | PONTRESINA, Liberia, cert 2023-05-19 | – | not found | not found | no ZIM link in these registers |
| Kanway Fortune | 9923968 | KANWAY FORTUNE, Hong Kong, GT 18526, 2022 | NKK (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Green Earth | 9865984 | GREEN EARTH, Singapore, GT 17954, 2020 | NKK (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Infinity | 9730866 | INFINITY, Marshall Islands, GT 17119, 2017 | ABS (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| MTT Bangkok | 9974230 | MTT BANGKOK, Panama, GT 18680, 2024 | BV (Withdrawn) | not found | – | not found | not found | no ZIM link in these registers |
| Haian Alfa | 9967043 | HAIAN ALFA, Viet Nam, GT 18852, 2023 | ABS (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Xin An | 9941104 | XIN AN, Hong Kong, GT 18724, 2022 | CCS (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Seamaster | 9783655 | SEAMASTER, Panama, GT 22716, 2018 | LRS (Delivered) | SEAMASTER, Panama, cert 2024-03-25 | INTEROCEAN SHIP MANAGEMENT & SERVICES LTD. (2025) | not found | SEAMASTER; Classed; owner Master Maritime Co Ltd | no ZIM link in these registers |
| Seamaster | 9625920 | SEAMASTER, Malta, GT 20239, 2013 | BV (Delivered) | SEAMASTER, Malta, cert 2023-08-28 | Eastern Mediterranean Maritime Limited (2025) | not found | not found | no ZIM link in these registers |
| Tzini | 9625906 | TZINI, Malta, GT 20239, 2013 | BV (Delivered) | TZINI, Malta, cert 2026-04-28 | Eastern Mediterranean Maritime Limited (2025) | not found | not found | no ZIM link in these registers |
| Oceana | 9634684 | OCEANA, Antigua & Barbuda, GT 17769, 2013 | NV (Delivered) | OCEANA, Antigua And Barbuda, cert 2023-09-08 | – | record (OCEANA; services MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Box Endurance | 9733820 | BOX ENDURANCE, Liberia, GT 17907, 2015 | LRS (Delivered) | BOX ENDURANCE, Liberia, cert 2026-10-30 | – | not found | BOX ENDURANCE; Classed; owner Aigli Navigation Inc | no ZIM link in these registers |
| ST. John | 9634646 | ST. JOHN, Malta, GT 16889, 2014 | BV (Delivered) | ST. JOHN, Malta, cert 2025-04-07 | Eastern Mediterranean Maritime Limited (2025) | not found | not found | no ZIM link in these registers |
| Marla Tiger | 9932933 | MARLA TIGER, Marshall Islands, GT 18658, 2022 | ABS (Delivered) | MARLA TIGER, Marshall Islands, cert 2022-09-14 | MARLA DRY BULK SHIPMANAGEMENT (2025) | not found | not found | no ZIM link in these registers |
| Tiger Plata | 9744685 | TIGER PLATA, Singapore, GT 18807, 2016 | NV (Delivered) | X-PRESS MAHAWELI, Singapore, cert 2021-10-19 | – | record (TIGER PLATA; services MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Xian Feng Ju He | 1132290 | XIAN FENG JU HE, Jamaica, GT 18637, 2025 | not in IACS | KEN LOVES HER, United States, cert none | – | not found | not found | no ZIM link in these registers |
| He Jin | 9138252 | HE JIN, China, GT 15906, 1997 | CCS (Delivered) | ANTJE SCHULTE, Antigua And Barbuda, cert 2010-12-28 | – | not found | not found | no ZIM link in these registers |
| Contship Cup | 9509803 | CONTSHIP CUP, Cyprus, GT 17068, 2012 | NV (Delivered) | CONTSHIP CUP, Cyprus, cert 2025-06-01 | – | record (CONTSHIP CUP; services MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Marti Cloud | 9477359 | MARTI CLOUD, Liberia, GT 16137, 2010 | LRS (Delivered) | MARTI CLOUD, Liberia, cert 2025-09-12 | – | record (MARTI CLOUD; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| SL Hawk | 9395111 | SL HAWK, Liberia, GT 15375, 2007 | ABS (Delivered) | AS FIORELLA, Portugal, cert 2022-07-22 | AS FIORELLA OpCo B.V. (2025) | not found | not found | no ZIM link in these registers |
| SL Falcon | 9395020 | SL FALCON, Liberia, GT 15375, 2006 | ABS (Delivered) | SL FALCON, Liberia, cert 2026-07-27 | – | not found | not found | no ZIM link in these registers |
| Jin Xiu He | 9177624 | JIN XIU HE, China, GT 18597, 1998 | not in IACS | PACIFIC FIGHTER, Liberia, cert 2008-07-13 | – | not found | not found | no ZIM link in these registers |
| EA Breeze | 9366512 | EA BREEZE, Liberia, GT 10308, 2009 | ABS (Delivered) | BERRA K, Marshall Islands, cert 2013-12-14 | Spirit of Dubai GmbH & Cie. KG (2025) | not found | not found | no ZIM link in these registers |
| Medkon Perla | 9366457 | MEDKON PERLA, Panama, GT 9978, 2007 | BV (Delivered) | SERAP K, Turkey, cert 2007-09-07 | Okyanus Ege Denizcilik Ticaret A.S. (2025) | not found | not found | no ZIM link in these registers |
| Contship Era | 9507702 | CONTSHIP ERA, Liberia, GT 9909, 2009 | BV (Withdrawn) | not found | CONTSHIPS MANAGEMENT INC. (2025) | not found | not found | no ZIM link in these registers |
| Tiger Gaucho | 9405100 | TIGER GAUCHO, Panama, GT 9957, 2008 | KR (Delivered) | MELANESIAN CHIEF, Liberia, cert 2024-06-01 | – | not found | not found | no ZIM link in these registers |
| Contship Art | 9664275 | CONTSHIP ART, Cyprus, GT 9932, 2014 | LRS (Withdrawn) | CONTSHIP ART, Cyprus, cert 2026-05-14 | – | not found | not found | no ZIM link in these registers |
| TVL Keelung | 9698381 | TVL KEELUNG, Hong Kong, GT 9563, 2015 | ABS (Withdrawn) | not found | – | not found | not found | no ZIM link in these registers |
| Marti Caribs | 9675834 | MARTI CARIBS, Liberia, GT 9932, 2016 | LRS (Delivered) | MARTI CARIBS, Liberia, cert 2026-06-08 | – | record (MARTI CARIBS; services MLC,ISPS,ISM-VE) | MARTI CARIBS; Classed; owner Marti Caribs Shipping Co Ltd | no ZIM link in these registers |
| Seaboard Ranger | 9383297 | SEABOARD RANGER, Liberia, GT 9948, 2009 | NV (Delivered) | SEABOARD RANGER, Liberia, cert 2025-08-15 | – | record (SEABOARD RANGER; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Crystal A | 9799915 | CRYSTAL A, Singapore, GT 9993, 2017 | ABS (Delivered) | CRYSTAL A, Singapore, cert none | – | not found | not found | no ZIM link in these registers |
| Glory Guangzhou | 9741982 | GLORY GUANGZHOU, Hong Kong, GT 9993, 2016 | NKK (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| New Mingzhou 68 | 9751755 | NEW MINGZHOU 68, Hong Kong, GT 9998, 2017 | CCS (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Jona Sophie | 9144718 | JONA SOPHIE, Portugal, GT 9962, 1997 | NV (Reinstated) | not found | Reederei Stefan Patjens GmbH & Co. KG (2025) | record (JONA SOPHIE; services MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Pacific Grace | 9154828 | PACIFIC GRACE, Panama, GT 9352, 1997 | NKK (Delivered) | not found | – | not found | not found | no ZIM link in these registers |
| Admiral Mars | 9360984 | ADMIRAL MARS, Liberia, GT 7112, 2007 | BV (Delivered) | not found | ALBASHIPS DENIZCILIK ANONIM SIRKETI (2025) | not found | not found | no ZIM link in these registers |
| Vinafco 26 | 9138367 | VINAFCO 26, Viet Nam, GT 6362, 1997 | not in IACS | not found | – | not found | not found | no ZIM link in these registers |
| Oleander | 9827334 | OLEANDER, Marshall Islands, GT 8313, 2019 | NV (Delivered) | OLEANDER, Marshall Islands, cert 2024-07-05 | – | record (OLEANDER; services ERS,MLC,ISPS,ISM-VE) | not found | no ZIM link in these registers |
| Phuc Hung | 9122332 | PHUC HUNG, Viet Nam, GT 4914, 1996 | not in IACS | VINASHIN LINER 1, Viet Nam, cert none | – | not found | not found | no ZIM link in these registers |
| Tropic Tide | 9039028 | TROPIC TIDE, St Vincent & Grenadines, GT 6536, 1993 | in IACS (row incomplete) | TROPIC TIDE, Saint Vincent And The Grenadines, cert 2025-04-21 | – | not found | not found | no ZIM link in these registers |
| Madeleine I | 7801855 | MADELEINE I, Paraguay, GT 3366, 1980 | not in IACS | not found | – | not found | not found | no ZIM link in these registers |
| Shinseto | 9673185 | SHINSETO, Japan, GT 749, 2013 | not in IACS | not found | – | not found | not found | no ZIM link in these registers |
| OCEANA | 9667095 | OCEANA, Marshall Islands, GT 44066, 2014 | BV (Delivered) | OCEANA, Marshall Islands, cert 2026-08-06 | – | not found | not found | no ZIM link in these registers |
| PACIFIC TRADER | 9403839 | PACIFIC TRADER, Liberia, GT 12164, 2009 | BV (Delivered) | PACIFIC TRADER, Liberia, cert 2020-06-08 | – | not found | not found | no ZIM link in these registers |

### EconDB ships without an IMO

| Ship | Call sign | MMSI | Type | Built | Lookup needed |
|---|---|---|---|---|---|
| Zhong Hong 27 | BOQZ2 | 413285820 | Container | 2021 | No IMO; identify from MMSI or call sign |
| Tian En 7 | – | 413696280 | Container | 2011 | No IMO; identify from MMSI or call sign |
| Yuan Da Shi Dai | TEST | 413254340 | Container | 2020 | No IMO; identify from MMSI or call sign |
| Xin Ou 15 | BQAZ9 | 413376010 | Container | 2010 | No IMO; identify from MMSI or call sign |
| Tuo Yuan | BQHF3 | 413696150 | Container | – | No IMO; identify from MMSI or call sign |
| Ze Yuan | BQHF4 | 413697940 | Container | – | No IMO; identify from MMSI or call sign |
| Newport Cypress 99 | – | 574400594 | Cargo | – | No IMO; identify from MMSI or call sign |

## 4. Ships without an IMO

These 66 ships are on the schedule lookup queue. None has an IMO in any schedule dump, so no register can be searched for them. The IACS names are candidates only: a name match is not an identification. Each needs an IMO from AIS, a call sign or the operator before any register lookup.

| Ship | Schedule code | IACS name candidates (IMO, class) |
|---|---|---|
| ATLANTIC SOUTH | AS6 | 9414137 (NV, ATLANTIC SOUTH) |
| CONTI CONQUEST | QO4 | 9293818 (NV, CONTI CONQUEST) |
| DONGJIN VENUS | DN3 | 9615339 (KR, DONGJIN VENUS) |
| EA BARU | FIU | 9295517 (NV, EA BARU) |
| ECO BORA | EB0 | 1020629 (ABS, ECO BORA) |
| ECO PONENTE | EC0 | 9985966 (NV, ECO PONENTE) |
| ECO UMANDE | EU7 | 9959541 (NV, ECO UMANDE) |
| ECO ZEPHYR | ZP4 | 9985978 (NV, ECO ZEPHYR) |
| EGY FUTURE | EG5 | 9127538 (NV, EGY FUTURE) |
| ELBTOWER | E2T | 9968918 (ABS, ELBTOWER) |
| EVER PRIDE | EFV | 9249233 (NKK, EVER PRIDE) |
| GREEN VIEW | BWX | none found under this name |
| GSL EFFIE | LD2 | 9260433 (RINA, GSL EFFIE) |
| HANSUNG WEIHAI | HS9 | 1056020 (KR, HANSUNG WEIHAI) |
| HEUNG-A AKITA | QWA | 9693953 (KR, HEUNG-A AKITA) |
| HONOR GLORY | VSA | none found under this name |
| HONOR OCEAN | RBH | 9158745 (NKK, HONOR OCEAN) |
| ITX EHIME | IE3 | 9629407 (NKK, ITX EHIME) |
| ITX HIGO | UR4 | 9669639 (NKK, ITX HIGO) |
| JIA DE | ZFY | none found under this name |
| JONA SOPHIE | HUV | 9144718 (NV, JONA SOPHIE) |
| MAERSK NARVIK | MV9 | 9894648 (NKK, MAERSK NARVIK) |
| MAERSK NORESUND | II6 | 9894686 (NKK, MAERSK NORESUND) |
| MAERSK SONGKHLA | KO3 | 9840726 (NKK, MAERSK SONGKHLA) |
| MAGELLAN STAR | DTQ | none found under this name |
| MEDKON PERLA | WKE | 9366457 (BV, MEDKON PERLA) |
| MSC ALBANY | WCA | 9619438 (RINA, MSC ALBANY) |
| MSC AMALFI | MA3 | 9605279 (NV, MSC AMALFI) |
| MSC LICIA X | M3S | 1031226 (LRS, MSC LICIA X) |
| MSC TORONTO VIII | M2T | 9299525 (NV, MSC TORONTO VIII) |
| NEW CAMELLIA | NW5 | none found under this name |
| NEWPORT CYPRESS 02 | QNX | none found under this name |
| OSAKA VOYAGER | OS5 | 9329576 (KR, OSAKA VOYAGER) |
| PEGASUS GLORY | PG5 | 9980708 (KR, PEGASUS GLORY) |
| PEGASUS PETA | PP1 | 9707522 (KR, PEGASUS PETA) |
| POS SHANGHAI | PH4 | 9415985 (KR, POS SHANGHAI) |
| POS YOKOHAMA | YPK | 9164603 (KR, POS YOKOHAMA) |
| ROTTERDAM TRADER | TS5 | 9255751 (PRS, ROTTERDAM TRADER) |
| SEABOARD SUN | SAY | 9014030 (RINA, SEABOARD SUN) |
| SINOKOR NIIGATA | GKW | 9209908 (KR, SINOKOR NIIGATA) |
| STAR VOYAGER | SV1 | 9754795 (KR, STAR VOYAGER); 9968334 (NKK, STAR VOYAGER) |
| TOYAMA TRADER | TT8 | 9968114 (KR, TOYAMA TRADER) |
| VALOR | VQL | 9258179 (NV, VALOR); 9628154 (NV, VALOR); 9993717 (BV, VALOR) |
| VOSTOCHNY VOYAGER | WGL | 9329590 (KR, VOSTOCHNY VOYAGER) |
| X-PRESS MOY | XM6 | 9629419 (NV, X-PRESS MOY) |
| BEIJIAO HONGKONG BARGE | BJB | none found under this name |
| CONTSHIP ART | TP4 | 9664275 (RINA, CONTSHIP ART) |
| CONTSHIP ERA | OE4 | 9507702 (RINA, CONTSHIP ERA) |
| DP WORLD ROTTERDAM | D1P | 1037218 (ABS, DP WORLD ROTTERDAM) |
| EA GATUN | VQX | 9395109 (ABS, EA GATUN) |
| GLORY GUANDONG | GG2 | 9742039 (NKK, GLORY GUANDONG) |
| GSL AFRICA | LZH | none found under this name |
| HELGOLAND TRADER | FMQ | none found under this name |
| HONG KONG NANSHA BARGE | HDK | none found under this name |
| HONG KONG YANTIAN BARGE | HFY | none found under this name |
| JI YONG | HR1 | 9117820 (KR, JI YONG) |
| MACKENZIE | ZB7 | 9703588 (BV, MACKENZIE); 9973688 (NV, MACKENZIE) |
| MARTI CARIBS | WTP | 9675834 (LRS, MARTI CARIBS) |
| NAVIOS SUMMER | NA2 | 9308003 (NV, NAVIOS SUMMER) |
| SHUN TAI 18 | UT6 | none found under this name |
| STAR COMET | WZZ | 9242596 (RINA, STAR COMET) |
| SUNNY PHOENIX | ZVB | 9227027 (NV, SUNNY PHOENIX) |
| TAVRIYA 5 | TYI | none found under this name |
| TROUPER | TU1 | 9326952 (NV, TROUPER) |
| VISITOR | VOV | 9297606 (NV, VISITOR) |
| YONG SHUN | OA6 | 9528419 (BV, Yong Shun) |

## 5. Manual lookups still needed

1. **Equasis substitute** (IHS Sea-web or Miramar, if available): flag history, registered owner and ISM manager for the 74 ships above, since Equasis is blocked this week.
2. **Operator source** for ZIM Rotterdam (9398450), ZIM Shanghai (9305570) and ZIM Yantian (9305582): a ZIM charter or fleet page for the owners Danaos, RENA Maritime or Marina Maritime.
3. **Jamaica (9403229)**: IACS names it Zim Luanda; the schedules say JAMAICA (ZLD). A Jamaica flag record or the owner's page would settle it.
4. **Antwerp (9398448)**: the IACS row says "Reassigned" for Korean Register, but the KR record shows KRS1 and KRM1. The class status is open.
5. **Four Star (9280835)**: broken up 19 April 2019 (GISIS). Wikidata Q52354063 still lists ZIM as operator and owner. Needs an end date and a demolition date.
6. **EconDB ZIM tags** (section 3): a source for each ship that ZIM operates it, or removal from the candidate list.
7. **IMOs for the 66 queue ships** (section 4) and the seven EconDB ships without an IMO.
8. **Older ZIM ships on GISIS** (ZIM Asia, Atlantic, Pacific, Iberia and Jamaica, all 1996–97, 41,507 GT, Liberian flag): their IMOs and status (sold, scrapped or trading).
9. **Future ships on GISIS** (ZIM Apex, Breakthrough, Crest, Edge, Excellence, Frontier, Genesis, Horizon, Inspiration and Momentum, built 2027–28): IMOs and ZIM operator sources.
10. **Owner-unknown ships on GISIS** (ZIM Amsterdam, Brittania and Hamburg, 2015): their IMOs and owners.

Equasis was not searched, and EconDB pages were not requested in this session. Any EconDB page request should wait at least 10 seconds after the last one.

## 6. Register lookups, grouped by register

Lookups already run are listed first, then the registers still to run. Each section lists the ships a register filled, or could fill, at least one missing field for. Within each section, ships are ordered by how many fields the register filled (or could fill).

Only fields a register returns in our lookups are counted. Class-society registers (KR, ABS, BV, ClassNK, RINA) apply only to ships that IACS lists under that society; their counts are still an upper bound until each lookup is run.

**IACS** and **EU MRV** have already been run against every ship here, so they can fill nothing new and have no section.

### DNV vessel register (run)

Each ship is searched by IMO, which gives a DNV id, then the vessel record for that id is read. The record gives class status, owner, manager, builder, deadweight and vessel type. The search response alone gives only the name and class relation, so the earlier DNV counts were too low. These are replaced by this section.

Status: all 88 ships with a DNV-fillable gap have been queried. DNV filled 94 fields across 24 ships. 63 queried ships have no DNV record; that means DNV does not hold them, not that a field is wrong.

| Ship | IMO | Group | Fields filled | Count | Values from the DNV record |
|---|---|---|---|---|---|
| Synergy Oakland | 9450583 | EconDB | builder / yard, class society, class status, deadweight, manager (register), owner | 6 | builder / yard: Samsung Heavy Industries Co., Ltd., - Koje Shipyard; class society: DNV; class status: In DNV Class; deadweight: 50500 t; manager (register): Eurobulk Ltd.; owner: Oakland Shipping Ltd |
| (no name) | 9290567 | tracker | builder / yard, class society, class status, manager (register), owner | 5 | builder / yard: Samsung Heavy Industries Co., Ltd. - Geoje Shipyard; class society: DNV; class status: In DNV Class; manager (register): CPO Containerschiffreederei (GmbH & Co.) KG; owner: Kommanditgesellschaft MS "SANTA LORETTA" Offen Reederei GmbH & Co. |
| (no name) | 9290555 | tracker | builder / yard, class society, class status, manager (register), owner | 5 | builder / yard: Samsung Heavy Industries Co., Ltd. - Geoje Shipyard; class society: DNV; class status: In DNV Class; manager (register): CPO Containerschiffreederei (GmbH & Co.) KG; owner: Kommanditgesellschaft MS "SANTA LINEA" Offen Reederei GmbH & Co. |
| Navios Indigo | 9324875 | EconDB | builder / yard, class society, class status, deadweight, owner | 5 | builder / yard: Dalian Shipyard Co., Ltd.; class society: DNV; class status: In DNV Class; deadweight: 50608 t; owner: Isolde Shipping Inc. |
| (no name) | 9389708 | tracker | builder / yard, class society, class status, owner | 4 | builder / yard: Samsung Heavy Industries Co., Ltd. - Koje Shipyard; class society: DNV; class status: In DNV Class; owner: Continent Marine Inc. |
| (no name) | 9389693 | tracker | builder / yard, class society, class status, owner | 4 | builder / yard: Samsung Heavy Industries Co., Ltd. - Koje Shipyard; class society: DNV; class status: In DNV Class; owner: Balticsea Marine Inc. |
| (no name) | 9200706 | tracker | builder / yard, class society, class status, owner | 4 | builder / yard: Hanjin Heavy Industries Co., Ltd.; class society: DNV; class status: In DNV Class; owner: Conti Croce Schiffahrts-GmbH & Co. KG MS "CONTI FREMANTLE" |
| Contship Cup | 9509803 | EconDB | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Zhejiang Ouhua Shipbuilding Co., Ltd.; deadweight: 21281 t; manager (register): Contships Management Inc.; owner: Corsica Navigation Co. |
| Felixstowe | 9227039 | EconDB | builder / yard, class society, class status, owner | 4 | builder / yard: Samsung Heavy Industries Co. Ltd.,; class society: DNV; class status: In DNV Class; owner: Miki Kisen Inc. / N.T. Shipping S.A. |
| Marti Cloud | 9477359 | EconDB | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Jiangsu Yangzijiang Shipbuilding Co., Ltd.; deadweight: 17152 t; manager (register): Schiffahrtsgesellschaft Oltmann mbH & Co. KG; owner: Marti Cloud Shipping Company Limited |
| Oceana | 9634684 | EconDB | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Guangzhou Wenchong Shipyard Co., Ltd.; deadweight: 21773 t; manager (register): Leonhardt & Blumberg Shipmanagement GmbH & Co. KG; owner: MS "OCEANA" Schifffahrtsgesellschaft mbH & Co. KG |
| Oleander | 9827334 | EconDB | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Jiangsu New Yangzi Shipbuilding Co., Ltd.; deadweight: 6884 t; manager (register): Nordic Hamburg Shipmanagement GmbH & Co. KG; owner: Sargasso Sea Inc |
| Porto | 9481520 | EconDB | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Wadan Yards MTW GmbH; deadweight: 39268 t; manager (register): Reederei F. Laeisz GmbH; owner: MS "PORTO" GmbH & Co. KG |
| Seaboard Ranger | 9383297 | EconDB | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Yangzhou Dayang Shipbuilding Co., Ltd.; deadweight: 13685 t; manager (register): Hartmann Dry Cargo Germany GmbH & Co. KG; owner: Bahour Mosharraq Ltd. (One Partner) |
| Seaspan Emerald | 9407134 | EconDB | builder / yard, class society, class status, owner | 4 | builder / yard: Hyundai Heavy Industries Co., Ltd.; class society: DNV; class status: In DNV Class; owner: Seaspan 1970 Pte. Ltd. |
| Tiger Plata | 9744685 | EconDB | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Zhejiang Ouhua Shipbuilding Co., Ltd.; deadweight: 23491 t; manager (register): Eastaway Ship Management Pte. Ltd.; owner: Kensington Shipping Pte. Ltd. |
| ZIM Shanghai | 9305570 | tracker | builder / yard, class society, class status, owner | 4 | builder / yard: Hyundai Heavy Ind. Co., Ltd.; class society: DNV; class status: In DNV Class; owner: Rena Maritime Corp. |
| ZIM Yantian | 9305582 | tracker | builder / yard, class society, class status, owner | 4 | builder / yard: Hyundai Heavy Ind. Co., Ltd.; class society: DNV; class status: In DNV Class; owner: Marina Maritime Corp. |
| Agate | 1100637 | EconDB | builder / yard, manager (register), owner | 3 | builder / yard: HJ Shipbuilding & Construction Co., Ltd.; manager (register): Oceanroutes Management Inc.; owner: Coralie Owning Company Limited |
| Colorado | 9973690 | EconDB | builder / yard, manager (register), owner | 3 | builder / yard: HJ Shipbuilding & Construction Co., Ltd.; manager (register): Wilhelmsen Ahrenkiel Ship Management GmbH & Co. KG; owner: MPC ECOBOX OPCO 6 GmbH & Co. KG |
| Garnet | 1100649 | EconDB | builder / yard, manager (register), owner | 3 | builder / yard: HJ Shipbuilding & Construction Co., Ltd.; manager (register): Oceanroutes Management Inc.; owner: Sylvia Owning Company Limited |
| Jona Sophie | 9144718 | EconDB | builder / yard, deadweight, owner | 3 | builder / yard: J.J. Sietas KG Schiffswerft GmbH & Co.; deadweight: 12950 t; owner: 8. NAVIGATOR Schiffsbeteiligungs GmbH & Co. KG |
| Mackenzie | 9973688 | EconDB | builder / yard, manager (register), owner | 3 | builder / yard: HJ Shipbuilding & Construction Co., Ltd.; manager (register): Wilhelmsen Ahrenkiel Ship Management GmbH & Co. KG; owner: MPC ECOBOX OPCO 5 GmbH & Co. KG |
| C Hamburg | 9450375 | EconDB | builder / yard, owner | 2 | builder / yard: Hyundai Heavy Industries Co., Ltd.; owner: Oceancarrier (No 3) Corp |

### Lloyd's Register public search (run)

All 73 ships in this section were searched by IMO, at 10-second spacing. The search returned a record for 2 ships, filling 6 fields. The other 71 ships returned no record. That includes most of the DNV-classed ships, which is consistent with their class being DNV. The search covers only ships Lloyd's holds in its public index, so a missing record does not prove a ship is unclassed by Lloyd's.

| Ship | IMO | Group | Fields filled | Count | Values from the Lloyd's record |
|---|---|---|---|---|---|
| TAMPA I | 9196840 | tracker | class society, class status, owner | 3 | class society: Lloyd's Register; class status: Classed; owner: Achilleas Maritime Corp |
| QINGDAO STAR | 9318163 | tracker | class society, class status, owner | 3 | class society: Lloyd's Register; class status: Classed; owner: Adrian Marine Inc-LIB |

### VesselFinder

52 ships, 52 fields. Fields: deadweight, vessel type.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Admiral Mars | 9360984 | EconDB | deadweight | 1 |
| Box Endurance | 9733820 | EconDB | deadweight | 1 |
| Contship Art | 9664275 | EconDB | deadweight | 1 |
| Contship Cup | 9509803 | EconDB | deadweight | 1 |
| Contship Era | 9507702 | EconDB | deadweight | 1 |
| Crystal A | 9799915 | EconDB | deadweight | 1 |
| EA Breeze | 9366512 | EconDB | deadweight | 1 |
| Four Star | 9280835 | ours | vessel type | 1 |
| Glory Guangzhou | 9741982 | EconDB | deadweight | 1 |
| Green Earth | 9865984 | EconDB | deadweight | 1 |
| Haian Alfa | 9967043 | EconDB | deadweight | 1 |
| He Jin | 9138252 | EconDB | deadweight | 1 |
| Infinity | 9730866 | EconDB | deadweight | 1 |
| Jin Xiu He | 9177624 | EconDB | deadweight | 1 |
| Jona Sophie | 9144718 | EconDB | deadweight | 1 |
| Kanway Fortune | 9923968 | EconDB | deadweight | 1 |
| Madeleine I | 7801855 | EconDB | deadweight | 1 |
| Marla Tiger | 9932933 | EconDB | deadweight | 1 |
| Marti Caribs | 9675834 | EconDB | deadweight | 1 |
| Marti Cloud | 9477359 | EconDB | deadweight | 1 |
| Medkon Perla | 9366457 | EconDB | deadweight | 1 |
| Melina | 9401075 | EconDB | deadweight | 1 |
| MTT Bangkok | 9974230 | EconDB | deadweight | 1 |
| Navios Amarillo | 9324849 | EconDB | deadweight | 1 |
| Navios Indigo | 9324875 | EconDB | deadweight | 1 |
| New Mingzhou 68 | 9751755 | EconDB | deadweight | 1 |
| Oceana | 9634684 | EconDB | deadweight | 1 |
| OCEANA | 9667095 | EconDB | deadweight | 1 |
| Oleander | 9827334 | EconDB | deadweight | 1 |
| Pacific Grace | 9154828 | EconDB | deadweight | 1 |
| PACIFIC TRADER | 9403839 | EconDB | deadweight | 1 |
| Phuc Hung | 9122332 | EconDB | deadweight | 1 |
| Pontresina | 9334521 | EconDB | deadweight | 1 |
| Porto | 9481520 | EconDB | deadweight | 1 |
| Seaboard Ranger | 9383297 | EconDB | deadweight | 1 |
| Seamaster | 9783655 | EconDB | deadweight | 1 |
| Seamaster | 9625920 | EconDB | deadweight | 1 |
| Shinseto | 9673185 | EconDB | deadweight | 1 |
| SL Falcon | 9395020 | EconDB | deadweight | 1 |
| SL Hawk | 9395111 | EconDB | deadweight | 1 |
| Spyros V | 9453365 | EconDB | deadweight | 1 |
| ST. John | 9634646 | EconDB | deadweight | 1 |
| Synergy Oakland | 9450583 | EconDB | deadweight | 1 |
| Tiger Gaucho | 9405100 | EconDB | deadweight | 1 |
| Tiger Plata | 9744685 | EconDB | deadweight | 1 |
| Tropic Tide | 9039028 | EconDB | deadweight | 1 |
| TVL Keelung | 9698381 | EconDB | deadweight | 1 |
| Tzini | 9625906 | EconDB | deadweight | 1 |
| Vinafco 26 | 9138367 | EconDB | deadweight | 1 |
| Xian Feng Ju He | 1132290 | EconDB | deadweight | 1 |
| Xin An | 9941104 | EconDB | deadweight | 1 |
| ZIM Canada | 9945485 | ours | deadweight | 1 |

VesselFinder rerun complete: all 76 ships in the rerun returned a numeric deadweight (the earlier parse read every deadweight as a unit label). Two ships were checked separately. ZIM Canada (9945485) returned 132069 dwt. Four Star (9280835) returned 66597 dwt and Container Ship, but GISIS records it broken up on 2019-04-20, so that VesselFinder listing is stale and should not be used.

### US Coast Guard PSIX

51 ships, 51 fields. Fields: deadweight.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Admiral Mars | 9360984 | EconDB | deadweight | 1 |
| Box Endurance | 9733820 | EconDB | deadweight | 1 |
| Contship Art | 9664275 | EconDB | deadweight | 1 |
| Contship Cup | 9509803 | EconDB | deadweight | 1 |
| Contship Era | 9507702 | EconDB | deadweight | 1 |
| Crystal A | 9799915 | EconDB | deadweight | 1 |
| EA Breeze | 9366512 | EconDB | deadweight | 1 |
| Glory Guangzhou | 9741982 | EconDB | deadweight | 1 |
| Green Earth | 9865984 | EconDB | deadweight | 1 |
| Haian Alfa | 9967043 | EconDB | deadweight | 1 |
| He Jin | 9138252 | EconDB | deadweight | 1 |
| Infinity | 9730866 | EconDB | deadweight | 1 |
| Jin Xiu He | 9177624 | EconDB | deadweight | 1 |
| Jona Sophie | 9144718 | EconDB | deadweight | 1 |
| Kanway Fortune | 9923968 | EconDB | deadweight | 1 |
| Madeleine I | 7801855 | EconDB | deadweight | 1 |
| Marla Tiger | 9932933 | EconDB | deadweight | 1 |
| Marti Caribs | 9675834 | EconDB | deadweight | 1 |
| Marti Cloud | 9477359 | EconDB | deadweight | 1 |
| Medkon Perla | 9366457 | EconDB | deadweight | 1 |
| Melina | 9401075 | EconDB | deadweight | 1 |
| MTT Bangkok | 9974230 | EconDB | deadweight | 1 |
| Navios Amarillo | 9324849 | EconDB | deadweight | 1 |
| Navios Indigo | 9324875 | EconDB | deadweight | 1 |
| New Mingzhou 68 | 9751755 | EconDB | deadweight | 1 |
| Oceana | 9634684 | EconDB | deadweight | 1 |
| OCEANA | 9667095 | EconDB | deadweight | 1 |
| Oleander | 9827334 | EconDB | deadweight | 1 |
| Pacific Grace | 9154828 | EconDB | deadweight | 1 |
| PACIFIC TRADER | 9403839 | EconDB | deadweight | 1 |
| Phuc Hung | 9122332 | EconDB | deadweight | 1 |
| Pontresina | 9334521 | EconDB | deadweight | 1 |
| Porto | 9481520 | EconDB | deadweight | 1 |
| Seaboard Ranger | 9383297 | EconDB | deadweight | 1 |
| Seamaster | 9783655 | EconDB | deadweight | 1 |
| Seamaster | 9625920 | EconDB | deadweight | 1 |
| Shinseto | 9673185 | EconDB | deadweight | 1 |
| SL Falcon | 9395020 | EconDB | deadweight | 1 |
| SL Hawk | 9395111 | EconDB | deadweight | 1 |
| Spyros V | 9453365 | EconDB | deadweight | 1 |
| ST. John | 9634646 | EconDB | deadweight | 1 |
| Synergy Oakland | 9450583 | EconDB | deadweight | 1 |
| Tiger Gaucho | 9405100 | EconDB | deadweight | 1 |
| Tiger Plata | 9744685 | EconDB | deadweight | 1 |
| Tropic Tide | 9039028 | EconDB | deadweight | 1 |
| TVL Keelung | 9698381 | EconDB | deadweight | 1 |
| Tzini | 9625906 | EconDB | deadweight | 1 |
| Vinafco 26 | 9138367 | EconDB | deadweight | 1 |
| Xian Feng Ju He | 1132290 | EconDB | deadweight | 1 |
| Xin An | 9941104 | EconDB | deadweight | 1 |
| ZIM Canada | 9945485 | ours | deadweight | 1 |

### Bureau Veritas (BV-classed ships)

9 ships, 18 fields. Fields: builder / yard, deadweight.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Admiral Mars | 9360984 | EconDB | builder / yard, deadweight | 2 |
| Contship Era | 9507702 | EconDB | builder / yard, deadweight | 2 |
| Medkon Perla | 9366457 | EconDB | builder / yard, deadweight | 2 |
| MTT Bangkok | 9974230 | EconDB | builder / yard, deadweight | 2 |
| OCEANA | 9667095 | EconDB | builder / yard, deadweight | 2 |
| PACIFIC TRADER | 9403839 | EconDB | builder / yard, deadweight | 2 |
| Seamaster | 9625920 | EconDB | builder / yard, deadweight | 2 |
| ST. John | 9634646 | EconDB | builder / yard, deadweight | 2 |
| Tzini | 9625906 | EconDB | builder / yard, deadweight | 2 |

### ClassNK (NKK-classed ships)

5 ships, 10 fields. Fields: builder / yard, deadweight.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Glory Guangzhou | 9741982 | EconDB | builder / yard, deadweight | 2 |
| Green Earth | 9865984 | EconDB | builder / yard, deadweight | 2 |
| Kanway Fortune | 9923968 | EconDB | builder / yard, deadweight | 2 |
| Navios Amarillo | 9324849 | EconDB | builder / yard, deadweight | 2 |
| Pacific Grace | 9154828 | EconDB | builder / yard, deadweight | 2 |

### ABS Record (ABS-classed ships)

9 ships, 9 fields. Fields: owner.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Crystal A | 9799915 | EconDB | owner | 1 |
| EA Breeze | 9366512 | EconDB | owner | 1 |
| Haian Alfa | 9967043 | EconDB | owner | 1 |
| Infinity | 9730866 | EconDB | owner | 1 |
| Marla Tiger | 9932933 | EconDB | owner | 1 |
| Pontresina | 9334521 | EconDB | owner | 1 |
| SL Falcon | 9395020 | EconDB | owner | 1 |
| SL Hawk | 9395111 | EconDB | owner | 1 |
| TVL Keelung | 9698381 | EconDB | owner | 1 |

### Korean Register (KR-classed ships)

1 ships, 3 fields. Fields: builder / yard, deadweight, owner.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Tiger Gaucho | 9405100 | EconDB | builder / yard, deadweight, owner | 3 |

### RINA (RINA-classed ships)

2 ships, 2 fields. Fields: deadweight.

| Ship | IMO | Group | Fields it could fill | Count |
|---|---|---|---|---|
| Melina | 9401075 | EconDB | deadweight | 1 |
| Spyros V | 9453365 | EconDB | deadweight | 1 |

## 7. Register screenshots: ClassNK, ABS, Korean Register, RINA

Uploaded screenshots and links from ClassNK, ABS, Korean Register and RINA. They fill 54 missing fields across 16 ships. Each row cites its register page; the owner and manager fields are as the register shows them. The IACS class society is already known for these ships, so class fields are not counted here.

| Ship | IMO | Register | Fields filled | Count | Values from the register |
|---|---|---|---|---|---|
| GLORY GUANGZHOU | 9741982 | ClassNK | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: TSUNEISHI GROUP (ZHOUSHAN) SHIPBUILDING INC.; deadweight: 12330; manager (register): SHANGHAI JINJIANG SHIPPING (GROUP) CO., LTD; owner: GLORY GUANGZHOU SHIPPING COMPANY LIMITED |
| GREEN EARTH | 9865984 | ClassNK | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: HYUNDAI MIPO DOCKYARD CO., LTD.; deadweight: 22330; manager (register): XT MANAGEMENT LTD; owner: SHINTO MARITIME PTE. LTD. |
| KANWAY FORTUNE | 9923968 | ClassNK | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: CSSC Huangpu Wenchong Shipbuilding Co., Ltd.; deadweight: 24713; manager (register): HAN YAO SHIPPING CO., LTD.; owner: KANWAY INTERNATIONAL LOGISTICS CO., LIMITED |
| NAVIOS AMARILLO | 9324849 | ClassNK | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: DALIAN SHIPBUILDING INDUSTRY CO., LTD.; deadweight: 50769; manager (register): NAVIOS CONTAINERS MANAGEMENT INC.; owner: ANTHIMAR MARINE INC. |
| PACIFIC GRACE | 9154828 | ClassNK | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: Kyokuyo Shipyard Corporation; deadweight: 12368; manager (register): GEMADEPT CORPORATION; owner: GEMADEPT SHIPPING SINGAPORE PTE. LTD. |
| TIGER GAUCHO | 9405100 | KR | builder / yard, deadweight, manager (register), owner | 4 | builder / yard: China Changjiang National Shipping Group Nanjing Jinling Shipyard; deadweight: 13760; manager (register): Bravo Ship Management Pvt. Ltd.; owner: ANYA NAVIGATION S.A. |
| CRYSTAL A | 9799915 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: TSUNEISHI GROUP (ZHOUSHAN) SHIPBUILDING INC.; deadweight: 12310; owner: MASTER AND OWNER OF MV CRYSTAL A GRAMERCY SHIPPING PTE. LTD. |
| EA BREEZE | 9366512 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: SEDEF GEMI INSAATI AS; deadweight: 12900 (design); 12485 (freeboard); owner: TEMEGGONG SHIPPING PTE. LTD. |
| HAIAN ALFA | 9967043 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: HUANGHAI SHIPBUILDING CO., LTD; deadweight: 24405.2; owner: HAI AN TRANSPORT AND STEVEDORING JOINT STOCK COMPANY |
| INFINITY | 9730866 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: CSBC CORPORATION, TAIWAN; deadweight: 21512; owner: CONTINENT MARITIME, S.A. |
| MARLA TIGER | 9932933 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: IMABARI SHIPBUILDING CO., LTD.; deadweight: 22396; owner: ABBEY MARINE INC. |
| MELINA | 9401075 | RINA | builder / yard, deadweight, owner | 3 | builder / yard: SAMSUNG HEAVY INDUSTRIES CO., LTD. (Geoje); deadweight: 50716; owner: CJV 1 LLC |
| PONTRESINA | 9334521 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: JURONG SHIPYARD PTE LTD; deadweight: 32949; owner: MS PONTRESINA GMBH & CO. KG |
| SL FALCON | 9395020 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: ZHEJIANG OUHUA SHIPBUILDING CO., LTD.; deadweight: 18993; owner: XIANG I9 INTERNATIONAL SHIP LEASE CO., LIMITED |
| SL HAWK | 9395111 | ABS | builder / yard, deadweight, owner | 3 | builder / yard: ZHEJIANG OUHUA SHIPBUILDING CO., LTD.; deadweight: 18973; owner: YAMATOGAWA RIVER SHIPPING LIMITED |
| SPYROS V | 9453365 | RINA | builder / yard, deadweight, owner | 3 | builder / yard: JIANGSU YANGZIJIANG SHIPBUILDING CO., LTD.; deadweight: 49892; owner: CJV 2 LLC |

Notes:

- **Not added as owners (rule: leasing and single-ship companies are not owners):** SL FALCON (9395020) owner XIANG I9 INTERNATIONAL SHIP LEASE CO., LIMITED is a ship-lease company; CRYSTAL A (9799915) owner is MASTER AND OWNER OF MV CRYSTAL A GRAMERCY SHIPPING PTE. LTD., a single-ship company; MELINA (9401075) owner CJV 1 LLC and SPYROS V (9453365) owner CJV 2 LLC look like single-ship vehicles. These are recorded here, not as Wikidata owner lines, until the operator and owner question is settled.
- **Conflict:** EA BREEZE (9366512) ABS gives design deadweight 12900 t and freeboard deadweight 12485 t. Both are shown; the report does not pick one.
- **Not found:** TVL Keelung (9698381) has no ABS record.
- **Class status:** ClassNK pages show classification characters but no class status line, so ClassNK ships have no class status counted here. ABS pages show "Classed".
- **Flag evidence for later:** the ABS timeline for SL FALCON (9395020) shows the flag changed to Republic of Liberia on 27-May-2026, after Portugal (MAR) from 08-Apr-2021. Check against Equasis when it is available. The ABS timeline for HAIAN ALFA (9967043) shows Viet Nam from 19-Dec-2023.
- **Former names:** PACIFIC GRACE (9154828) shows former names BRIGHT SILVER and NANTAI DRAGON on ClassNK; check these against the item labels and aliases later.
- **Links without a ship named:** two Leonardo register links (infoship 24801 and 25015) were sent without the ship name or IMO, so they are not counted.

