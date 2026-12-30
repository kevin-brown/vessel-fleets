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

GSL Valerie (IMO 9315874) is a ZIM charter from the Global Ship Lease page. Its Wikidata lines are drafted in `reports/next_quickstatements.txt`, not yet run. Still missing: builder (the GSL page says only "Hyundai") and owner, which is a leasing company and so not added.

## 3. EconDB ships tagged ZIM that are not on our lists

EconDB lists 140 ships as operated by ZIM. 64 of them, with IMOs, are not on our 74-ship list or the tracker list. The EconDB operator field is a tag, so each one needs a check that ZIM actually operates it.

| Ship | IMO | Built | GT | EconDB owner | EconDB manager | Lookup needed |
|---|---|---|---|---|---|---|
| Admiral Mars | 9360984 | 2007 | 7112.0 | Peter Döhle Schiffahrts K.G. | ALBASHIPS DENIZCILIK ANONIM SIRKETI | Confirm ZIM operates it (EconDB tag only) |
| Agate | 1100637 | – | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Box Endurance | 9733820 | 2015 | 17907.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| C Hamburg | 9450375 | 2009 | 91203.0 | Danaos Shipping Co.Ltd. | Danaos Shipping Co. Ltd. | Confirm ZIM operates it (EconDB tag only) |
| Colorado | 9973690 | 2024 | 52228.0 | – | Wilhelmsen Ahrenkiel Ship Management GmbH & Co. KG | Confirm ZIM operates it (EconDB tag only) |
| Contship Art | 9664275 | 2014 | 9950.0 | Contships Management Inc | – | Confirm ZIM operates it (EconDB tag only) |
| Contship Cup | 9509803 | 2012 | 17068.0 | Marlow Navigation Co Ltd | Contships Management Inc. | Confirm ZIM operates it (EconDB tag only) |
| Contship Era | 9507702 | 2009 | 9909.0 | – | CONTSHIPS MANAGEMENT INC. | Confirm ZIM operates it (EconDB tag only) |
| Crystal A | 9799915 | 2017 | 9993.0 | X-Press Feeders | – | Confirm ZIM operates it (EconDB tag only) |
| EA Breeze | 9366512 | 2009 | – | – | Spirit of Dubai GmbH & Cie. KG | Confirm ZIM operates it (EconDB tag only) |
| Felixstowe | 9227039 | 2002 | 39941.0 | Seaspan | Seaspan Ship Management Ltd. | Confirm ZIM operates it (EconDB tag only) |
| Garnet | 1100649 | – | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Glory Guangzhou | 9741982 | 2016 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Green Earth | 9865984 | 2020 | 17954.0 | XT Shipping Group | – | Confirm ZIM operates it (EconDB tag only) |
| GSL Alexandra | 9260457 | 2004 | 93496.0 | Maersk | – | Confirm ZIM operates it (EconDB tag only) |
| Haian Alfa | 9967043 | 2023 | 18852.0 | Hai An Transport and Stevedoring JSC | – | Confirm ZIM operates it (EconDB tag only) |
| He Jin | 9138252 | 1997 | 15906.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Infinity | 9730866 | 2017 | 17119.0 | Kotoku Kaiun KK | – | Confirm ZIM operates it (EconDB tag only) |
| Jin Xiu He | 9177624 | 1998 | 18597.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Jona Sophie | 9144718 | 1997 | 9962.0 | – | Reederei Stefan Patjens GmbH & Co. KG | Confirm ZIM operates it (EconDB tag only) |
| Kanway Fortune | 9923968 | 2022 | 18526.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Loncomilla | 9437385 | 2009 | 40541.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Mackenzie | 9973688 | 2024 | – | – | Wilhelmsen Ahrenkiel Ship Management GmbH & Co. KG | Confirm ZIM operates it (EconDB tag only) |
| Madeleine I | 7801855 | 1980 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Marla Tiger | 9932933 | 2022 | – | Shoei Kisen Kaisha Ltd | MARLA DRY BULK SHIPMANAGEMENT | Confirm ZIM operates it (EconDB tag only) |
| Marti Caribs | 9675834 | 2016 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Marti Cloud | 9477359 | 2010 | 16162.0 | Schiffahrtsgesellschaft Oltmann mbH & Co. KG | Schiffahrtsgesellschaft Oltmann mbH & Co. KG | Confirm ZIM operates it (EconDB tag only) |
| Medkon Perla | 9366457 | 2007 | 9978.0 | – | Okyanus Ege Denizcilik Ticaret A.S. | Confirm ZIM operates it (EconDB tag only) |
| Melina | 9401075 | 2009 | 40030.0 | – | TECHNOMAR SHIPPING INC-LIB | Confirm ZIM operates it (EconDB tag only) |
| MTT Bangkok | 9974230 | 2024 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Navios Amarillo | 9324849 | 2007 | 39906.0 | Navios Corporation | – | Confirm ZIM operates it (EconDB tag only) |
| Navios Indigo | 9324875 | 2007 | 39906.0 | Navios Corporation | Navios Containers Management Inc | Confirm ZIM operates it (EconDB tag only) |
| New Mingzhou 68 | 9751755 | 2017 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Oceana | 9634684 | 2013 | 17769.0 | Buss Shipping GmbH & Co. KG | Leonhardt & Blumberg Shipmanagement GmbH & Co. KG | Confirm ZIM operates it (EconDB tag only) |
| OCEANA | 9667095 | – | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Oleander | 9827334 | 2019 | – | – | Nordic Hamburg Shipmanagement GmbH & Co. KG | Confirm ZIM operates it (EconDB tag only) |
| Pacific Grace | 9154828 | 1997 | 9352.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| PACIFIC TRADER | 9403839 | 2009 | 12164.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Phuc Hung | 9122332 | 1996 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Pontresina | 9334521 | 2008 | 28270.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Porto | 9481520 | 2010 | 28561.0 | – | Reederei F. Laeisz GmbH | Confirm ZIM operates it (EconDB tag only) |
| Pusan C | 9307229 | 2006 | 108069.0 | Danaos Shipping Co.Ltd. | Danaos Shipping Co LTD | Confirm ZIM operates it (EconDB tag only) |
| Seaboard Ranger | 9383297 | 2009 | – | – | Hartmann Dry Cargo Germany GmbH & Co. KG | Confirm ZIM operates it (EconDB tag only) |
| Seamaster | 9783655 | 2018 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Seamaster | 9625920 | 2013 | 20239.0 | Eastern Mediterranean Maritime Limited | Eastern Mediterranean Maritime Limited | Confirm ZIM operates it (EconDB tag only) |
| Seasmile | 9632820 | 2013 | 52467.0 | – | Thenamaris ConBulk Inc. | Confirm ZIM operates it (EconDB tag only) |
| Seaspan Emerald | 9407134 | 2009 | – | Seaspan | Seaspan Ship Management Ltd. | Confirm ZIM operates it (EconDB tag only) |
| Shinseto | 9673185 | 2013 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| SL Falcon | 9395020 | 2006 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| SL Hawk | 9395111 | 2007 | 15375.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Spyros V | 9453365 | 2011 | 40542.0 | – | TECHNOMAR SHIPPING INC-LIB | Confirm ZIM operates it (EconDB tag only) |
| ST. John | 9634646 | 2014 | 16889.0 | Eastern Mediterranean Maritime Limited | Eastern Mediterranean Maritime Limited | Confirm ZIM operates it (EconDB tag only) |
| Synergy Oakland | 9450583 | 2009 | 40030.0 | Euroseas LTD | Eurobulk Ltd. | Confirm ZIM operates it (EconDB tag only) |
| Tiger Gaucho | 9405100 | 2008 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Tiger Plata | 9744685 | 2016 | 18826.0 | X-Press Feeders | Eastaway Ship Management Pte. Ltd. | Confirm ZIM operates it (EconDB tag only) |
| Tropic Tide | 9039028 | 1993 | 6536.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| TVL Keelung | 9698381 | 2015 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Tzini | 9625906 | 2013 | 20239.0 | Eastern Mediterranean Maritime Limited | Eastern Mediterranean Maritime Limited | Confirm ZIM operates it (EconDB tag only) |
| Vinafco 26 | 9138367 | 1997 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Xian Feng Ju He | 1132290 | – | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Xin An | 9941104 | 2022 | 18514.0 | Dandong Marine | – | Confirm ZIM operates it (EconDB tag only) |
| Zhong Gu Lan Zhou | 9938949 | 2023 | – | – | – | Confirm ZIM operates it (EconDB tag only) |
| Zhong Gu XI An | 9938951 | 2023 | 54466.0 | – | – | Confirm ZIM operates it (EconDB tag only) |
| Zoi | 9216987 | 2000 | 65059.0 | Technomar Shipping Inc | – | Confirm ZIM operates it (EconDB tag only) |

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
