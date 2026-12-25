# OOCL fleet review, 25 December 2026

`next_quickstatements.txt` covers 97 ships: 72 items already on Wikidata and 25 new ones (1402 lines).
It passes `lint`, and `preview` shows no failing lines and no new problems. It has not been run.

## What it does

- Adds OOCL as operator, and a referenced flag, to every ship; creates the missing ones.
- Renames NYK Helios, Hermes and Hercules to OOCL Poland, Egypt and France, and Shanghai Trader to OOCL St. Lawrence. Fixes placeholder and mis-cased labels.
- Adds or sources IMO, MMSI, call sign, official name, class, tonnage, dimensions, capacity, build year, builder, port of registry and owner, where a source gives them.

Current flags that change: OOCL Kuala Lumpur (Singapore to Hong Kong), OOCL Oakland (Panama to Hong Kong) and OOCL St. Lawrence (Malta to Marshall Islands).
Their old flags, call signs and port are ended with an unknown date.

## Sources and judgement calls

- Operator, flag, capacity, year and ownership: OOIL's 2025 Annual Report (as of 31 December 2025).
- ITU MARS, the DNV and CCS registers and EU MRV supply second references and particulars. ITU records can be a few years old.
- **203 statements rest on VesselFinder alone** (mostly deadweight, beam and length). It is a ship tracker, which the review rules treat as a lead, not a reference. To leave them out, delete the lines containing `vesselfinder` before running.
- The four Seaspan ships (Chancay, Chile, Ecuador, Peru): the 2026 Interim Report says OOCL takes four chartered Seaspan ships in the second half of 2026 without naming them; DNV names them, with Seaspan as manager.
- OOCL Grace and Wisdom: operator from a naming release and the Interim Report; IMO from DNV or ITU.
- Owner is Orient Overseas (International) Limited (Q7102304), only for ships the report lists as owned. The single-ship companies in the registers were not used.
- No operator or flag start dates.

## Left out

- **62 chartered ships under other names** (43 long-term, 19 short-term) are in the annual report. I did not confirm that any charter is still running. This is the main gap.
- **OOCL Brazil and OOCL Durban** now show as ONE Brazil and ONE Durban. **OOCL Rauma** now shows as Elbspring.
- **OOCL Faith** was named in November, but I found no report of delivery.

## Statements the batch removes

All had no reference.

- Samson (Q84727200), a 1900 dredger: IMO 1094187, which DNV gives to OOCL Chile.
- OOCL Germany: gross tonnage 199,000. ITU and VesselFinder give 210,890.
- OOCL Busan: service entry 2007. The annual report gives 2008.
- OOCL Kapok: length 366 with no unit, replaced by DNV's 366.99 m.
- OOCL Norfolk: call sign 9HIY9, a Maltese one, replaced by VREX4 from ITU.

One to look at: OOCL Malaysia's length of 356.5 m looks like a typo for 366.5 m (VesselFinder gives 366.47, and its sister ships agree). It has a reference, so I left it.

## Sources that disagree with Wikidata

The existing value was kept and nothing added.

| Ship | IMO | Field | On Wikidata | Source says |
|---|---|---|---|---|
| OOCL Asia | 9300790 | gross tonnage | 89097 | 89010 (ITU) |
| OOCL Bangkok | 9627978 | length | 365.5 m | 366.47 (VesselFinder) |
| OOCL Beijing | 9477878 | gross tonnage | 91563 | 92131 (DNV) |
| OOCL Brisbane | 9445502 | length | 260 m | 260.05 (VesselFinder) |
| OOCL Canada | 9477880 | gross tonnage | 91563 | 92131 (DNV) |
| OOCL Canada | 9477880 | beam | 42.9 m | 42.82 (DNV) |
| OOCL Egypt | 9622631 | length | 366 m, 365.5 m | 366.47 (VesselFinder) |
| OOCL Europe | 9300805 | gross tonnage | 89010 | 89097 (ITU) |
| OOCL France | 9622617 | length | 366 m | 366.47 (VesselFinder) |
| OOCL Genoa | 9613587 | gross tonnage | 91499 | 92111 (DNV) |
| OOCL Genoa | 9613587 | beam | 42.9 m | 42.78 (DNV) |
| OOCL Germany | 9776183 | length | 400 m | 399.87 (VesselFinder) |
| OOCL Guangzhou | 9404869 | length | 260 m | 260.05 (VesselFinder) |
| OOCL Ho Chi Minh City | 9613599 | gross tonnage | 91499 | 92111 (DNV) |
| OOCL Ho Chi Minh City | 9613599 | beam | 42.91 m | 42.8 (DNV) |
| OOCL Korea | 9627992 | length | 366 m | 366.47 (VesselFinder) |
| OOCL Korea | 9627992 | beam | 48 m | 48.2 (VesselFinder) |
| OOCL Kuala Lumpur | 9367176 | length | 281 m | 280.54 (VesselFinder) |
| OOCL Malaysia | 9627980 | length | 356.5 m | 366.47 (VesselFinder) |
| OOCL Memphis | 9486075 | beam | 42.91 m | 42.8 (DNV) |
| OOCL Miami | 9477892 | beam | 42.93 m | 42.81 (DNV) |
| OOCL New Zealand | 9445514 | length | 260 m | 260.05 (VesselFinder) |
| OOCL Norfolk | 9440045 | length | 260.1 m | 260.05 (VesselFinder) |
| OOCL Panama | 9355769 | length | 260 m | 260.05 (VesselFinder) |
| OOCL Poland | 9622588 | length | 366 m, 365.5 m | 366.47 (VesselFinder) |
| OOCL Seoul | 9417244 | gross tonnage | 89097 | 89010 (ITU) |
| OOCL Shanghai | 9198111 | beam | 40.35 m | 40 (DNV) |
| OOCL Singapore | 9628001 | length | 366 m, 365.5 m | 366.47 (VesselFinder) |
| OOCL St. Lawrence | 9290414 | beam | 32.3 m | 32.2 (DNV) |
| OOCL Taipei | 9477907 | gross tonnage | 91499 | 91953 (DNV) |
| OOCL Taipei | 9477907 | beam | 42.92 m | 42.8 (DNV) |
| OOCL Texas | 9329552 | length | 260 m | 260.05 (VesselFinder) |
| OOCL Tokyo | 9310238 | gross tonnage | 89010 | 89097 (ITU) |
| OOCL Utah | 9486087 | gross tonnage | 91499 | 92111 (DNV) |
| OOCL Utah | 9486087 | beam | 42.91 m | 42.8 (DNV) |

## Ships needing a second source

50 ships have one operator reference and 6 have one flag reference; they are marked in the last column of the table below.
Sources: Equasis (needs your login); Tokyo MoU (https://apcis.tmou.org/public/) and Paris MoU (https://parismou.org/inspection-search) inspection records; OOIL's 2026 annual report when published.

## Missing information

Counted after the batch is applied. "Unsourced" means Wikidata has a value with no reference.

| Field | Ships missing it | Unsourced | Where it may come from |
|---|---|---|---|
| year | 1 | 0 | Delivery releases; trade press; Equasis |
| TEU | 6 | 0 | CCS or other class registers; OOIL annual report for 2026 (due spring 2027) |
| GT | 0 | 8 | Class registers; Equasis |
| DWT | 0 | 0 | Class registers (ABS, LR, CCS); Equasis |
| length | 0 | 7 | Class registers |
| beam | 0 | 9 | Class registers |
| draught | 53 | 3 | Class registers (DNV covers only the ships it classes) |
| call sign | 0 | 0 | ITU MARS; Equasis |
| MMSI | 0 | 0 | ITU MARS; Equasis |
| builder | 34 | 46 | ABS or Lloyd's Register (not open to automated requests; open in a browser); shipbuilder releases |
| port | 19 | 28 | EU MRV; class registers |
| owner | 19 | 0 | Equasis registered owner; company filings (the other ships are leased) |

Also missing for every ship: flag start dates and earlier flags (Equasis flag history; MoU inspections), and operator start dates (earlier OOIL annual reports on https://www.hkexnews.hk).

## Gaps by ship

| Ship | IMO | Item | Missing | Unsourced | Second source |
|---|---|---|---|---|---|
| OOCL Abu Dhabi | 9922524 | Q131747494 | draught | builder | – |
| OOCL America | 9102291 | Q83489190 | port | builder | operator |
| OOCL Asia | 9300790 | Q83641557 | port | builder | operator |
| OOCL Atlanta | 9285005 | Q103310402 | draught, builder | port | operator |
| OOCL Australia | 9332200 | Q83632115 | draught, builder | port | operator |
| OOCL Bangkok | 9627978 | Q83490517 | – | length, draught, builder, port | operator |
| OOCL Bauhinia | 9949716 | new | draught, builder, port | – | operator |
| OOCL Beijing | 9477878 | Q84262513 | – | GT | – |
| OOCL Belgium | 9169419 | Q83609655 | – | builder, port | operator |
| OOCL Berlin | 9622605 | Q52380450 | – | builder, port | operator |
| OOCL Bremerhaven | 9979254 | new | draught, builder, owner | – | operator |
| OOCL Brisbane | 9445502 | Q105767813 | draught | length, builder, port | operator |
| OOCL Brussels | 9622590 | Q52380446 | – | builder, port | operator |
| OOCL Busan | 9329540 | Q83632017 | draught | builder, port | operator |
| OOCL California | 9102289 | Q52342595 | – | builder, port | operator |
| OOCL Canada | 9477880 | Q84262515 | – | GT, beam | – |
| OOCL Chancay | 1094151 | new | TEU, owner | – | – |
| OOCL Charleston | 9461790 | Q83640393 | draught | builder, port | operator |
| OOCL Chennai | 9984429 | new | draught, builder, port, owner | – | operator |
| OOCL Chicago | 9199270 | Q52347756 | – | builder, port | operator |
| OOCL Chile | 1094187 | new | TEU, owner | – | flag |
| OOCL Chongqing | 9622629 | Q52380458 | – | builder | – |
| OOCL Daffodil | 9949730 | new | draught, builder, port | – | operator |
| OOCL Dalian | 9445526 | Q83639177 | draught | builder, port | operator |
| OOCL Denmark | 9922548 | Q135237869 | draught | builder | – |
| OOCL Ecuador | 1094163 | new | TEU, owner | – | flag |
| OOCL Egypt | 9622631 | Q52380463 | port, owner | builder | operator |
| OOCL Europe | 9300805 | Q52375039 | draught | GT, builder | – |
| OOCL Felixstowe | 9922512 | new | draught, builder | – | – |
| OOCL Finland | 9922536 | new | draught, builder | – | – |
| OOCL France | 9622617 | Q52380453 | owner | builder | – |
| OOCL Gdynia | 9908102 | new | draught, builder | – | – |
| OOCL Genoa | 9613587 | Q84263855 | – | GT, beam | – |
| OOCL Germany | 9776183 | Q41715153 | draught, owner | length | – |
| OOCL Grace | 9986336 | new | TEU, builder, owner | – | flag |
| OOCL Guangzhou | 9404869 | Q52378330 | draught | length, builder | – |
| OOCL Hamburg | 9252008 | Q83489967 | draught, port | builder | operator |
| OOCL Ho Chi Minh City | 9613599 | Q84263857 | – | GT, beam | – |
| OOCL Hong Kong | 9776171 | Q30095850 | owner | – | – |
| OOCL Houston | 9355757 | Q83637503 | draught | builder, port | operator |
| OOCL Indonesia | 9776224 | Q101927833 | draught, owner | builder | – |
| OOCL Iris | 9949766 | new | draught, builder, port | – | operator |
| OOCL Italy | 9367205 | Q121084622 | draught, builder, port | – | operator |
| OOCL Jakarta | 9404883 | Q85982494 | draught | builder, port | operator |
| OOCL Japan | 9776195 | Q83492944 | draught, owner | builder | – |
| OOCL Kapok | 9949792 | Q138381982 | builder | – | – |
| OOCL Kobe | 9329526 | Q112245853 | – | draught, builder | – |
| OOCL Korea | 9627992 | Q117108980 | draught, builder | – | – |
| OOCL Kuala Lumpur | 9367176 | Q83631367 | port | builder | operator |
| OOCL Lavender | 9949807 | new | draught, builder | – | – |
| OOCL Le Havre | 9404857 | Q83638071 | draught | builder, port | operator |
| OOCL Lilac | 9949742 | new | draught, builder, port | – | operator, flag |
| OOCL London | 9417268 | Q86060133 | – | builder, port | operator |
| OOCL Luxembourg | 9417270 | Q85986135 | – | builder | – |
| OOCL Magnolia | 9949780 | new | builder | – | – |
| OOCL Malaysia | 9627980 | Q83643359 | – | builder | – |
| OOCL Memphis | 9486075 | Q84262522 | owner | beam | – |
| OOCL Miami | 9477892 | Q84262517 | owner | beam | – |
| OOCL Montreal | 9253739 | Q52352799 | – | – | – |
| OOCL Nagoya | 9445538 | Q83632158 | – | builder, port | operator |
| OOCL New York | 9198109 | Q84265883 | – | – | – |
| OOCL New Zealand | 9445514 | Q105767814 | draught | length, builder, port | operator |
| OOCL Norfolk | 9440045 | Q83632100 | port | builder | operator |
| OOCL Oakland | 9367190 | Q83642445 | draught | builder, port | operator |
| OOCL Panama | 9355769 | Q52377396 | draught | length, builder, port | operator |
| OOCL Peru | 1094175 | new | TEU, owner | – | flag |
| OOCL Piraeus | 9908097 | new | draught, builder | – | – |
| OOCL Poland | 9622588 | Q52380442 | port | builder | operator |
| OOCL Portugal | 9922615 | Q141256004 | draught, builder | – | – |
| OOCL Rotterdam | 9251999 | new | draught, builder, port | – | operator |
| OOCL San Francisco | 9199268 | Q52347747 | – | builder, port | operator |
| OOCL Savannah | 9404871 | Q83642932 | draught | builder, port | operator |
| OOCL Scandinavia | 9776212 | Q83642589 | draught | builder | – |
| OOCL Seattle | 9984431 | new | draught, builder, port, owner | – | operator |
| OOCL Seoul | 9417244 | Q83631984 | – | builder | – |
| OOCL Shanghai | 9198111 | Q84265884 | – | beam | – |
| OOCL Singapore | 9628001 | Q52380490 | – | builder, port | operator |
| OOCL Southampton | 9310240 | new | draught, builder, port | – | operator |
| OOCL Spain | 9908126 | Q131675012 | builder | draught | – |
| OOCL St. Lawrence | 9290414 | Q84264395 | owner | beam, builder | operator |
| OOCL Sunflower | 9949728 | new | draught, builder, port | – | operator |
| OOCL Sweden | 9922603 | Q141968195 | draught, builder | – | – |
| OOCL Taipei | 9477907 | Q84262520 | – | GT, beam | – |
| OOCL Texas | 9329552 | Q105764698 | draught, builder | length, port | operator |
| OOCL Tokyo | 9310238 | Q105333662 | draught, builder | GT, port | operator |
| OOCL Tulip | 9949754 | new | draught, builder, port | – | operator |
| OOCL Turkiye | 9908138 | new | draught, builder | – | – |
| OOCL United Kingdom | 9776200 | Q83492975 | draught | builder | – |
| OOCL Utah | 9486087 | Q84262525 | – | GT, beam | – |
| OOCL Valencia | 9922598 | Q137773578 | draught, builder | – | – |
| OOCL Veracruz | 9979266 | Q141257163 | draught, owner | builder | operator |
| OOCL Violet | 9949778 | new | draught, builder | – | – |
| OOCL Washington | 9417256 | Q52378770 | – | builder, port | operator |
| OOCL Wisdom | 9986324 | new | year, TEU, draught, builder, port, owner | – | operator, flag |
| OOCL Yokohama | 9329538 | Q83638069 | draught | builder, port | operator |
| OOCL Zeebrugge | 9908140 | Q125447349 | draught, builder | – | – |
| OOCL Zhoushan | 9332195 | Q105764801 | draught, builder | port | operator |
