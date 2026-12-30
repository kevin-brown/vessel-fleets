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
| EA Breeze | 9366512 | deadweight | none recorded | 12900 (design) and 12485 (freeboard) | ABS Record, two figures on one page; not counted until one is chosen |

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

GSL Valerie (IMO 9315874) is a ZIM charter from the Global Ship Lease page. Its Wikidata lines are drafted in `reports/next_quickstatements.txt`, not yet run. Still missing: builder (the GSL page says only "Hyundai") and owner, which is a leasing company and so not added.

## 3. EconDB ships tagged ZIM that are not on our lists

EconDB lists 140 ships as operated by ZIM. 64 of them, with IMOs, are not on our 74-ship list or the tracker list. The EconDB operator field is a tag, so each ship needs a check that ZIM actually operates it.

Registers run for these ships: IACS, EU MRV, US Coast Guard PSIX, DNV, Lloyd's Register and VesselFinder (lead only). Register results that filled a field are removed from the "Still missing" column. Every ship still needs an operator check, because the EconDB operator field is only a tag. ITU MARS was not run.

| Ship | IMO | Still missing (no reference yet) | VesselFinder lead (not a reference) | Verdict |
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
| Seamaster | 9625920 | builder / yard, deadweight, owner | deadweight 24129 | no ZIM link in these registers |
| Tzini | 9625906 | builder / yard, deadweight, owner | deadweight 24157 | no ZIM link in these registers |
| Oceana | 9634684 | owner |  | no ZIM link in these registers |
| Box Endurance | 9733820 | builder / yard, deadweight, manager (register) | deadweight 21667 | no ZIM link in these registers |
| ST. John | 9634646 | builder / yard, deadweight, owner | deadweight 21508 | no ZIM link in these registers |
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
| Medkon Perla | 9366457 | builder / yard, deadweight, owner | deadweight 12560 | no ZIM link in these registers |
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
| Admiral Mars | 9360984 | builder / yard, deadweight, owner | deadweight 8820 | no ZIM link in these registers |
| Vinafco 26 | 9138367 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 7200 | no ZIM link in these registers |
| Oleander | 9827334 | none (operator check still open) |  | no ZIM link in these registers |
| Phuc Hung | 9122332 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 7040 | no ZIM link in these registers |
| Tropic Tide | 9039028 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 7430 | no ZIM link in these registers |
| Madeleine I | 7801855 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 3484 | no ZIM link in these registers |
| Shinseto | 9673185 | builder / yard, class society, class status, deadweight, manager (register), owner | deadweight 1800 | no ZIM link in these registers |
| OCEANA | 9667095 | builder / yard, deadweight, manager (register), owner | deadweight 81594 | no ZIM link in these registers |
| PACIFIC TRADER | 9403839 | builder / yard, deadweight, manager (register), owner | deadweight 16934 | no ZIM link in these registers |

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
11. **Owners not added.** The register owner is a single-ship company, a ship-lease company or a KG named after one ship, so no owner line is drafted: 9200706 (Conti Croce Schiffahrts-GmbH & Co. KG MS "CONTI FREMANTLE"); 9290555 (Kommanditgesellschaft MS "SANTA LINEA" Offen Reederei GmbH & Co.); 9290567 (Kommanditgesellschaft MS "SANTA LORETTA" Offen Reederei GmbH & Co.); 9334521 (MS PONTRESINA GMBH & CO. KG); 9395020 (XIANG I9 INTERNATIONAL SHIP LEASE CO., LIMITED); 9401075 (CJV 1 LLC); 9453365 (CJV 2 LLC); 9481520 (MS "PORTO" GmbH & Co. KG); 9634684 (MS "OCEANA" Schifffahrtsgesellschaft mbH & Co. KG); 9799915 (MASTER AND OWNER OF MV CRYSTAL A GRAMERCY SHIPPING PTE. LTD.). Confirm each before any owner line is written.
12. **TVL Keelung (9698381)**: no ABS record. Still missing builder, deadweight, manager and owner from another source. VesselFinder lead 11775 dwt (not a reference).
13. **SL FALCON (9395020) flag**: ABS timeline shows Republic of Liberia from 27-May-2026, after Portugal (MAR) from 8 April 2021. Check the Wikidata flag and Equasis when it is available.
14. **Pacific Grace (9154828)**: ClassNK lists former names BRIGHT SILVER and NANTAI DRAGON. Check these against the labels and aliases before any rename line.
15. **Two Leonardo links** (infoship 24801 and 25015) were sent with no ship name or IMO. Say which ships they are for.
16. **Korean Register and RINA results** (Tiger Gaucho, Melina, Spyros V) were read from screenshots with no page URL. Their fields are counted in section 6, but a Wikidata line needs the register page address first.

Equasis was not searched, and EconDB pages were not requested in this session. Any EconDB page request should wait at least 10 seconds after the last one.

## 6. Register lookups

Each register below has been run for the ships it covers, except Bureau Veritas. Results that filled a missing field are in the tables in sections 1 to 3. The fields each register filled, and its limits, are summarised here.

| Register | Ships looked up | Missing fields filled | What it returns, and limits |
|---|---|---|---|
| DNV vessel register | 88 | 89 fields on 24 ships | Search by IMO gives a DNV id; the vessel record gives class status, owner, manager, builder, deadweight and type. The search alone gives only the name and class relation. 63 ships have no DNV record. |
| Lloyd's Register public search | 73 | 6 fields on 2 ships | Returns owner, class status and vessel type for the ships it holds. 71 ships had no record; that does not prove a ship is unclassed by Lloyd's. |
| ClassNK register | 5 | 20 fields on 5 ships | Owner, manager, builder and deadweight from the register page. |
| ABS Record | 9 | 20 fields on 8 ships | Owner, builder and design deadweight. TVL Keelung (9698381) has no record. EA Breeze deadweight is in conflict and not counted. |
| Korean Register | 1 | 4 fields on 1 ship | Owner, manager, builder and deadweight. No page URL in the screenshot. |
| RINA | 2 | 4 fields on 2 ships | Owner, builder and deadweight. No page URL in the screenshot. |
| VesselFinder | 78 | 0 | Ship tracker. Its deadweight and type values are leads only, not references, so none is counted. Leads are shown in the tables. |
| US Coast Guard PSIX | ships in sections 1 to 3 | 0 | Returns flag, status and newest certificate date only. None of these fills a missing field. An earlier version of this report said PSIX gives deadweight; that was wrong. |
| IACS and EU MRV | all | 0 | Already run for every ship. They fill nothing new. |

Counts are for fields that were missing before the lookup. A register's owner is counted unless the owner name is a single-ship company, a ship-lease company or a KG named after one ship; those are listed in section 5. The single-ship status of other owners has not been checked.

Bureau Veritas has not been run for these fields. The BV fleet search gives only a BV code, status and type. The nine BV-classed ships below need BV ship pages for builder and deadweight.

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
