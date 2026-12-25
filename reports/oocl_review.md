# OOCL fleet review, 25 December 2026

`next_quickstatements.txt` covers 91 ships: 72 items already on Wikidata and 19 new ones.
It passes `lint`, and `preview` shows no failing lines and no new problems. It has not been run.

## What it does

- Adds OOCL as operator to 62 existing items that lacked it (the CSV now has 11 ships).
- Creates 19 ships.
- Adds a referenced flag to every ship.
- Renames NYK Helios, Hermes and Hercules to OOCL Poland, Egypt and France, and Shanghai Trader to OOCL St. Lawrence.
- Fixes placeholder ("IMO 9198109") and mis-cased ("Oocl Texas") labels.

Current flags that change: OOCL Kuala Lumpur (Singapore to Hong Kong), OOCL Oakland
(Panama to Hong Kong) and OOCL St. Lawrence (Malta to Marshall Islands). The old flags are
ended with an unknown date.

## Judgement calls

- The source for operator and flag is the fleet table in OOIL's 2025 Annual Report, which is
  dated 31 December 2025. VesselFinder showed the same names today; it is not cited for those.
- IMO numbers come from matching ship names across the report, registries and VesselFinder.
  New items cite EU MRV or US Coast Guard for the number.
- No start dates and no owner statements were added.

## Left out

- **62 chartered ships under other names** (43 long-term, 19 short-term, many from COSCO) are
  in the annual report. By the usual rule they belong to OOCL's fleet, but I did not confirm
  that any charter is still running, so Wikidata is left as it is. This is the main gap.
- **OOCL Brazil and OOCL Durban** were chartered in at the end of 2025 and now show as
  ONE Brazil and ONE Durban.
- **OOCL Rauma** now shows as Elbspring. Its item (Q52379368) is unchanged.
- **OOCL Faith** was named in November, but I found no report of delivery.
- **Six 2026 ships** are not in the batch: see the first table below.

## Also noticed

- Q84727200 (Samson, a 1900 dredger) carries IMO 1094187, which VesselFinder gives to
  OOCL Chile. One of the two is probably wrong.
- `www.oocl.com` and `www.ooilgroup.com` answered with a bot check, so they did not help. Both have
  since been removed from the Default environment.

## Ships not in the batch

| IMO | Ship (per VesselFinder) | Missing | Where to get it |
|---|---|---|---|
| 9986324 | OOCL Wisdom | A citable source for the IMO number (no Wikidata item) | Equasis; Lloyd's Register or CCS register; EU MRV for 2026, once published |
| 9986336 | OOCL Grace | The same | The same |
| 1094151 | OOCL Chancay | A source for the operator; US Coast Guard PSIX lists it by name | Equasis company history; Seaspan releases and filings; OOIL's 2026 annual report; trade press |
| 1094175 | OOCL Peru | A source for the operator | Equasis company history; Seaspan releases and filings; OOIL's 2026 annual report; trade press |
| 1094163 | OOCL Ecuador | A source for the operator; US Coast Guard PSIX lists it by name | Equasis company history; Seaspan releases and filings; OOIL's 2026 annual report; trade press |
| 1094187 | OOCL Chile | A source for the operator; also see Samson (Q84727200) above | Equasis company history; Seaspan releases and filings; OOIL's 2026 annual report; trade press |

Equasis (https://www.equasis.org) needs your login: search by IMO number and send screenshots of the ship's name, flag and company history.

## Ships needing a second source

- **Operator:** 63 ships rest only on the annual report of 31 December 2025. The others are also in EU MRV 2025 with OOCL as the company (not yet cited in the batch).
  Sources: Equasis company history; the Tokyo MoU (https://apcis.tmou.org/public/) and Paris MoU (https://parismou.org/inspection-search) inspection records, which name the ISM company; OOIL's interim and annual reports.
- **Flag:** 42 ships have neither an EU MRV 2025 entry nor a US Coast Guard certificate from 2025 or later.
  Sources: Equasis flag history; class registers; Tokyo and Paris MoU inspections.

They are marked in the "Second source" column below.

## Missing information

Counted after the batch is applied. "Unsourced" means Wikidata has a value with no reference.

| Field | Ships missing it | Unsourced | Where it may come from |
|---|---|---|---|
| year | 23 | 65 | Annual report ("date placed in service"), already in hand |
| TEU | 88 | 3 | Annual report, already in hand |
| GT | 26 | 44 | Class registers (ABS, DNV, LR, CCS, ClassNK); Equasis |
| DWT | 70 | 20 | Class registers; Equasis |
| length | 25 | 41 | Class registers |
| beam | 89 | 1 | Class registers |
| call sign | 31 | 59 | US Coast Guard PSIX (in hand for ships calling at US ports); ITU MARS; Equasis |
| MMSI | 68 | 21 | ITU MARS (https://www.itu.int/en/ITU-R/terrestrial/mars); class registers; Equasis |
| builder | 32 | 57 | Class registers; shipbuilder releases (Samsung Heavy, NACKS, DACKS, Hudong-Zhonghua); trade press |
| port | 36 | 55 | EU MRV (in hand for ships calling in the EEA); class registers |
| owner | 91 | 0 | Annual report for owned or long-term lease (the legal owner is a group subsidiary or lessor); Equasis registered owner |

Also missing for every ship:

- **Flag start dates and earlier flags:** Equasis flag history; Tokyo and Paris MoU inspections bracket a change.
- **Operator start dates:** OOIL annual reports for earlier years (on https://www.hkexnews.hk), which carry the same fleet table; delivery releases for newer ships.

Class registers have not been checked yet for what they return, so treat those entries as likely rather than confirmed.

## Gaps by ship

| Ship | IMO | Item | Missing | Unsourced | Second source |
|---|---|---|---|---|---|
| OOCL Abu Dhabi | 9922524 | Q131747494 | TEU, DWT, beam, call sign, MMSI, owner | year, GT, length, builder, port, class, IMO | – |
| OOCL America | 9102291 | Q83489190 | TEU, DWT, beam, call sign, MMSI, port, owner | year, GT, length, builder, IMO | operator, flag |
| OOCL Asia | 9300790 | Q83641557 | TEU, DWT, beam, MMSI, port, owner | year, call sign, builder | operator |
| OOCL Atlanta | 9285005 | Q103310402 | TEU, DWT, length, beam, MMSI, builder, owner | year, GT, call sign, port, class, IMO | operator |
| OOCL Australia | 9332200 | Q83632115 | TEU, DWT, beam, MMSI, builder, owner | year, GT, call sign, port | operator, flag |
| OOCL Bangkok | 9627978 | Q83490517 | TEU, DWT, beam, MMSI, owner | year, GT, length, call sign, builder, port | operator, flag |
| OOCL Bauhinia | 9949716 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator, flag |
| OOCL Beijing | 9477878 | Q84262513 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Belgium | 9169419 | Q83609655 | TEU, DWT, beam, MMSI, owner | year, GT, length, builder, port, class, IMO | operator, flag |
| OOCL Berlin | 9622605 | Q52380450 | TEU, DWT, beam, owner | year, length, call sign, MMSI, builder, port | operator, flag |
| OOCL Bremerhaven | 9979254 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Brisbane | 9445502 | Q105767813 | TEU, beam, owner | year, GT, DWT, length, call sign, MMSI, builder, port, class, IMO | operator, flag |
| OOCL Brussels | 9622590 | Q52380446 | TEU, beam, owner | year, DWT, length, call sign, MMSI, builder, port | operator, flag |
| OOCL Busan | 9329540 | Q83632017 | TEU, DWT, beam, MMSI, owner | year, GT, call sign, builder, port | operator, flag |
| OOCL California | 9102289 | Q52342595 | TEU, DWT, beam, owner | year, call sign, MMSI, builder, port | operator, flag |
| OOCL Canada | 9477880 | Q84262515 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Charleston | 9461790 | Q83640393 | TEU, DWT, beam, call sign, MMSI, owner | year, GT, builder, port | operator, flag |
| OOCL Chennai | 9984429 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator, flag |
| OOCL Chicago | 9199270 | Q52347756 | TEU, DWT, beam, owner | year, call sign, MMSI, builder, port | operator, flag |
| OOCL Chongqing | 9622629 | Q52380458 | TEU, DWT, beam, owner | year, length, call sign, MMSI, builder, port | – |
| OOCL Daffodil | 9949730 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Dalian | 9445526 | Q83639177 | TEU, DWT, beam, MMSI, owner | GT, call sign, builder, port | operator, flag |
| OOCL Denmark | 9922548 | Q135237869 | TEU, GT, DWT, beam, call sign, MMSI, port, owner | year, length, builder, class, IMO | – |
| OOCL Egypt | 9622631 | Q52380463 | TEU, DWT, beam, port, owner | year, call sign, MMSI, builder | operator, flag |
| OOCL Europe | 9300805 | Q52375039 | TEU, DWT, beam, owner | year, GT, length, call sign, MMSI, builder, port, class, IMO | – |
| OOCL Felixstowe | 9922512 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | – |
| OOCL Finland | 9922536 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | – |
| OOCL France | 9622617 | Q52380453 | TEU, DWT, beam, port, owner | year, call sign, MMSI, builder | – |
| OOCL Gdynia | 9908102 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | – |
| OOCL Genoa | 9613587 | Q84263855 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator |
| OOCL Germany | 9776183 | Q41715153 | TEU, DWT, beam, owner | GT, length, call sign, port, class | – |
| OOCL Guangzhou | 9404869 | Q52378330 | TEU, DWT, beam, owner | year, GT, length, call sign, MMSI, builder, port, class, IMO | – |
| OOCL Hamburg | 9252008 | Q83489967 | TEU, DWT, beam, MMSI, port, owner | year, GT, length, call sign, builder, class | operator, flag |
| OOCL Ho Chi Minh City | 9613599 | Q84263857 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Hong Kong | 9776171 | Q30095850 | TEU, DWT, owner | GT, call sign, port, class | – |
| OOCL Houston | 9355757 | Q83637503 | TEU, DWT, beam, MMSI, owner | year, GT, call sign, builder, port | operator, flag |
| OOCL Indonesia | 9776224 | Q101927833 | TEU, DWT, length, beam, MMSI, owner | year, GT, call sign, builder, port, class, IMO | – |
| OOCL Iris | 9949766 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Italy | 9367205 | Q121084622 | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | class, IMO | operator, flag |
| OOCL Jakarta | 9404883 | Q85982494 | beam, MMSI, owner | year, TEU, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Japan | 9776195 | Q83492944 | TEU, DWT, beam, MMSI, owner | year, GT, length, call sign, builder, port, class, IMO | – |
| OOCL Kapok | 9949792 | Q138381982 | year, TEU, GT, DWT, beam, call sign, MMSI, builder, port, owner | length, class, IMO | operator |
| OOCL Kobe | 9329526 | Q112245853 | TEU, DWT, MMSI, owner | year, GT, length, beam, call sign, builder, port, class, IMO | – |
| OOCL Korea | 9627992 | Q117108980 | TEU, beam, call sign, builder, port, owner | year, MMSI, class, IMO | – |
| OOCL Kuala Lumpur | 9367176 | Q83631367 | TEU, DWT, beam, MMSI, port, owner | year, call sign, builder | operator, flag |
| OOCL Lavender | 9949807 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Le Havre | 9404857 | Q83638071 | TEU, DWT, beam, MMSI, owner | year, call sign, builder, port | operator, flag |
| OOCL Lilac | 9949742 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL London | 9417268 | Q86060133 | beam, MMSI, owner | year, TEU, GT, DWT, length, call sign, builder, port, class, IMO | operator |
| OOCL Luxembourg | 9417270 | Q85986135 | beam, MMSI, owner | year, TEU, GT, DWT, length, call sign, builder, port, class, IMO | – |
| OOCL Magnolia | 9949780 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Malaysia | 9627980 | Q83643359 | TEU, DWT, beam, MMSI, owner | year, call sign, builder, port | – |
| OOCL Memphis | 9486075 | Q84262522 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Miami | 9477892 | Q84262517 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Montreal | 9253739 | Q52352799 | TEU, DWT, beam, owner | year, call sign, MMSI, builder, port | – |
| OOCL Nagoya | 9445538 | Q83632158 | TEU, DWT, beam, MMSI, owner | year, call sign, builder, port | operator, flag |
| OOCL New York | 9198109 | Q84265883 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL New Zealand | 9445514 | Q105767814 | TEU, beam, owner | year, GT, DWT, length, call sign, MMSI, builder, port, class, IMO | operator, flag |
| OOCL Norfolk | 9440045 | Q83632100 | TEU, DWT, beam, MMSI, port, owner | year, call sign, builder | operator, flag |
| OOCL Oakland | 9367190 | Q83642445 | TEU, DWT, beam, MMSI, owner | year, GT, length, call sign, builder, port | operator, flag |
| OOCL Panama | 9355769 | Q52377396 | TEU, DWT, beam, owner | year, GT, length, call sign, MMSI, builder, port, class, IMO | operator, flag |
| OOCL Piraeus | 9908097 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | – |
| OOCL Poland | 9622588 | Q52380442 | TEU, DWT, beam, port, owner | year, call sign, MMSI, builder | operator, flag |
| OOCL Portugal | 9922615 | Q141256004 | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | class, IMO | – |
| OOCL Rotterdam | 9251999 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL San Francisco | 9199268 | Q52347747 | TEU, DWT, beam, owner | year, call sign, MMSI, builder, port | operator |
| OOCL Savannah | 9404871 | Q83642932 | TEU, DWT, beam, MMSI, owner | year, call sign, builder, port | operator, flag |
| OOCL Scandinavia | 9776212 | Q83642589 | TEU, DWT, beam, MMSI, port, owner | year, GT, length, call sign, builder | – |
| OOCL Seattle | 9984431 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Seoul | 9417244 | Q83631984 | TEU, DWT, beam, MMSI, port, owner | year, call sign, builder | – |
| OOCL Shanghai | 9198111 | Q84265884 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Singapore | 9628001 | Q52380490 | TEU, DWT, beam, owner | year, call sign, MMSI, builder, port | operator, flag |
| OOCL Southampton | 9310240 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator, flag |
| OOCL Spain | 9908126 | Q131675012 | TEU, DWT, beam, MMSI, builder, owner | year, GT, length, call sign, port, class, IMO | – |
| OOCL St. Lawrence | 9290414 | Q84264395 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator |
| OOCL Sunflower | 9949728 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Sweden | 9922603 | Q141968195 | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | class, IMO | – |
| OOCL Taipei | 9477907 | Q84262520 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator, flag |
| OOCL Texas | 9329552 | Q105764698 | TEU, beam, builder, owner | year, GT, DWT, length, call sign, MMSI, port, class, IMO | operator, flag |
| OOCL Tokyo | 9310238 | Q105333662 | TEU, beam, builder, owner | year, GT, DWT, length, call sign, MMSI, port, class, IMO | operator, flag |
| OOCL Tulip | 9949754 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Turkiye | 9908138 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | – |
| OOCL United Kingdom | 9776200 | Q83492975 | TEU, DWT, beam, MMSI, owner | year, length, call sign, builder, port, class, IMO | – |
| OOCL Utah | 9486087 | Q84262525 | TEU, beam, MMSI, owner | year, GT, DWT, length, call sign, builder, port, class, IMO | operator |
| OOCL Valencia | 9922598 | Q137773578 | TEU, DWT, beam, call sign, MMSI, builder, owner | year, GT, length, port, class, IMO | – |
| OOCL Veracruz | 9979266 | Q141257163 | TEU, GT, DWT, length, beam, call sign, MMSI, owner | year, builder, port, class, IMO | operator |
| OOCL Violet | 9949778 | new | year, TEU, GT, DWT, length, beam, call sign, MMSI, builder, port, owner | – | operator |
| OOCL Washington | 9417256 | Q52378770 | TEU, DWT, beam, owner | year, GT, call sign, MMSI, builder, port | operator |
| OOCL Yokohama | 9329538 | Q83638069 | TEU, DWT, beam, MMSI, owner | year, GT, call sign, builder, port | operator, flag |
| OOCL Zeebrugge | 9908140 | Q125447349 | TEU, GT, DWT, beam, call sign, MMSI, builder, port, owner | year, length, class, IMO | – |
| OOCL Zhoushan | 9332195 | Q105764801 | TEU, beam, builder, owner | year, GT, DWT, length, call sign, MMSI, port, class, IMO | operator, flag |
