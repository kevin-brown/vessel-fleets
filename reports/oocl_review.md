# OOCL fleet review, 25 December 2026

The batch ran as [QuickStatements batch 92272](https://qs-dev.toolforge.org/batch/92272/): 159 ships, 1654 commands, all verified on Wikidata on 26 December 2026.
`data/wikidata/oocl.csv` now lists 158 of them (Manet is ended).

A second run, [batch 92328](https://qs-dev.toolforge.org/batch/92328/), added class register data for 72 ships: 563 commands, all verified on Wikidata on 26 December 2026.
The "Missing information" and "Gaps by ship" sections were counted before it.

## What the batch did

- Adds OOCL as operator to every ship and creates the missing ones. OOCL-named ships also get a referenced flag.
- Renames NYK Helios, Hermes and Hercules to OOCL Poland, Egypt and France, and Shanghai Trader to OOCL St. Lawrence. Fixes placeholder and mis-cased labels.
- Adds or sources IMO, MMSI, call sign, official name, class, tonnage, dimensions, capacity, build year, builder, port of registry and owner, where a source gives them.

Current flags that change: OOCL Kuala Lumpur (Singapore to Hong Kong), OOCL Oakland (Panama to Hong Kong) and OOCL St. Lawrence (Malta to Marshall Islands).
Their old flags, call signs and port are ended with an unknown date.

## Sources and judgement calls

- Operator, flag, capacity, year and ownership: OOIL's 2025 Annual Report (as of 31 December 2025).
- ITU MARS, the DNV and CCS registers and EU MRV supply second references and particulars. ITU records can be a few years old.
- **203 statements rest on VesselFinder alone** (mostly deadweight, beam and length). It is a ship tracker, which the review rules treat as a lead, not a reference. These are worth replacing with a register source.
- The four Seaspan ships (Chancay, Chile, Ecuador, Peru): the 2026 Interim Report says OOCL takes four chartered Seaspan ships in the second half of 2026 without naming them; DNV names them, with Seaspan as manager.
- OOCL Grace and Wisdom: operator from a naming release and the Interim Report; IMO from DNV or ITU.
- Owner is Orient Overseas (International) Limited (Q7102304), only for ships the report lists as owned. The single-ship companies in the registers were not used.
- No operator or flag start dates.

## Left out

- The 62 chartered ships under other names get only an operator statement, dated to a point in time (see the last section). The counts above and the gap tables cover the 97 OOCL-named ships.
- **OOCL Brazil and OOCL Durban** now show as ONE Brazil and ONE Durban. **OOCL Rauma** now shows as Elbspring.
- **OOCL Faith** was named in November, but I found no report of delivery.

## Statements the batch removed

All but the last had no reference.

- Samson (Q84727200), a 1900 dredger: IMO 1094187, which DNV gives to OOCL Chile.
- OOCL Germany: gross tonnage 199,000. ITU and VesselFinder give 210,890.
- OOCL Busan: service entry 2007. The annual report gives 2008.
- OOCL Kapok: length 366 with no unit, replaced by DNV's 366.99 m.
- OOCL Norfolk: call sign 9HIY9, a Maltese one, replaced by VREX4 from ITU.

- OOCL Malaysia: length 356.5 m, a typo (removed at your request, along with its Port of Hamburg reference), replaced by VesselFinder's 366.47 m.

## Sources that disagree with Wikidata

The existing value was kept and nothing added.

| Ship | IMO | Field | On Wikidata | Source says |
|---|---|---|---|---|
| OOCL Asia | 9300790 | gross tonnage | 89097 | 89010 (ITU) |
| OOCL Bangkok | 9627978 | length | 365.5 m | 366.47 (VesselFinder) |
| OOCL Beijing | 9477878 | gross tonnage | 91563 | 92131 (DNV) |
| OOCL Canada | 9477880 | gross tonnage | 91563 | 92131 (DNV) |
| OOCL Canada | 9477880 | beam | 42.9 m | 42.82 (DNV) |
| OOCL Europe | 9300805 | gross tonnage | 89010 | 89097 (ITU) |
| OOCL Genoa | 9613587 | gross tonnage | 91499 | 92111 (DNV) |
| OOCL Genoa | 9613587 | beam | 42.9 m | 42.78 (DNV) |
| OOCL Ho Chi Minh City | 9613599 | gross tonnage | 91499 | 92111 (DNV) |
| OOCL Ho Chi Minh City | 9613599 | beam | 42.91 m | 42.8 (DNV) |
| OOCL Memphis | 9486075 | beam | 42.91 m | 42.8 (DNV) |
| OOCL Miami | 9477892 | beam | 42.93 m | 42.81 (DNV) |
| OOCL Seoul | 9417244 | gross tonnage | 89097 | 89010 (ITU) |
| OOCL St. Lawrence | 9290414 | beam | 32.3 m | 32.2 (DNV) |
| OOCL Taipei | 9477907 | gross tonnage | 91499 | 91953 (DNV) |
| OOCL Taipei | 9477907 | beam | 42.92 m | 42.8 (DNV) |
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
| length | 0 | 1 | Class registers |
| beam | 0 | 8 | Class registers |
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
| OOCL Brisbane | 9445502 | Q105767813 | draught | builder, port | operator |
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
| OOCL Germany | 9776183 | Q41715153 | draught, owner | – | – |
| OOCL Grace | 9986336 | new | TEU, builder, owner | – | flag |
| OOCL Guangzhou | 9404869 | Q52378330 | draught | builder | – |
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
| OOCL New Zealand | 9445514 | Q105767814 | draught | builder, port | operator |
| OOCL Norfolk | 9440045 | Q83632100 | port | builder | operator |
| OOCL Oakland | 9367190 | Q83642445 | draught | builder, port | operator |
| OOCL Panama | 9355769 | Q52377396 | draught | builder, port | operator |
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
| OOCL Shanghai | 9198111 | Q84265884 | – | – | – |
| OOCL Singapore | 9628001 | Q52380490 | – | builder, port | operator |
| OOCL Southampton | 9310240 | new | draught, builder, port | – | operator |
| OOCL Spain | 9908126 | Q131675012 | builder | draught | – |
| OOCL St. Lawrence | 9290414 | Q84264395 | owner | beam, builder | operator |
| OOCL Sunflower | 9949728 | new | draught, builder, port | – | operator |
| OOCL Sweden | 9922603 | Q141968195 | draught, builder | – | – |
| OOCL Taipei | 9477907 | Q84262520 | – | GT, beam | – |
| OOCL Texas | 9329552 | Q105764698 | draught, builder | port | operator |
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

## Chartered ships

Each gets `operator: OOCL` with point in time 31 December 2025, referenced to the page of the annual report.

- Manet (now MSC Zambezi II) also gets an end time of "unknown value". The end rests on the new name; the annual report reference does not show it.
- COSCO Hope is left current for both operators. VesselFinder shows it as Seaspan Hope, but [Seaspan's fleet page](https://www.seaspancorp.com/operating-fleet/) still listed it as "Cosco Hope", chartered to COSCO, on 26 December 2026.
- Buxmelody, Stratford, SPIL Nirmala and ALS Vesta have been renamed too, but the new names do not show who has them, so they are left current. The spider will list these and every other chartered ship not ended.
- 15 of the chartered ships also have a current COSCO operator statement, so they will be in both fleets. No OOCL-named ship does.
- Matches rest on name, build year and ship type (capacity is consistent with tonnage). Renamed ships were matched through Wikidata, EU MRV or a web search.
- Items still showing an older name were not renamed.
- Bright Tsubaki and Moresby Chief have no ITU or DNV record found, so their IMO number cites VesselFinder.

| Ship in the report | IMO | Item | Note |
|---|---|---|---|
| Androusa | 9431769 | Q84261764 | item label is "ALS Jupiter" |
| Anina | 9354351 | Q83488687 | – |
| Baltrum | 9937385 | new | – |
| Box Endeavour | 9706281 | Q84264082 | – |
| Bright Tsubaki | 9989819 | new | – |
| Buxmelody | 9377145 | Q84261347 | renamed since: Green View |
| Cape Fortius | 9734147 | Q84264174 | – |
| Cape Syros | 9676204 | Q84263916 | – |
| Cebu | 9968437 | new | – |
| Dolphin II | 9318125 | Q105764348 | – |
| GSL Maren | 9504592 | Q84262386 | item label is "Bardu" |
| Integra | 9730854 | new | – |
| Irenes Rainbow | 9964132 | new | – |
| Lady Jane | 9297474 | Q83607686 | item label is "Sydney Trader" |
| Manet | 9224958 | Q84258381 | renamed since: Msc Zambezi Ii; item label is "MSC Zambezi II" |
| Nordic Istria | 9474383 | Q105768896 | – |
| Norfolk | 9440813 | Q84261998 | item label is "CPO Norfolk" |
| Pepi Star | 9971020 | new | – |
| Phen Basin | 9340752 | Q83488149 | item label is "Kota Laju" |
| Pride C | 9978640 | new | – |
| Rena P | 9301859 | Q52375071 | – |
| Rio Grande | 9363376 | Q52377679 | item label is "Zim Rio Grande" |
| San Lorenzo | 9625293 | Q117027902 | – |
| Stratford | 9305491 | Q83601719 | renamed since: Rdo Brisbane; item label is "Lloyd Don Carlos" |
| Seatrade Peru | 9976214 | new | – |
| Seattle C | 9360910 | Q105765870 | item label is "IMO 9360910" |
| Singapore | 9256224 | Q84264331 | – |
| SPIL Nirmala | 9367803 | Q105766161 | renamed since: Nirmala |
| Stephania K | 9971018 | new | – |
| Tender Soul | 9963516 | new | – |
| Vancouver | 9363364 | Q83632341 | item label is "YM Vancouver" |
| Northern Majestic | 9252565 | Q83570211 | item label is "San Francisco Express" |
| Glen Canyon | 9302097 | Q83632040 | item label is "Glen Canyon Bridge" |
| Orca I | 9318113 | Q83637371 | item label is "CMA CGM Orca" |
| Dear Panel | 9972543 | new | – |
| Symeon P | 9972555 | new | – |
| Protostar | 9360257 | Q84261358 | item label is "Protostar N" |
| ALS Venus | 9525948 | Q84262539 | – |
| ALS Vesta | 9525950 | Q84262541 | renamed since: Vesta |
| Moresby Chief | 9848766 | new | – |
| AS Anne | 9700251 | Q84263981 | item label is "Queen Esther" |
| Monica | 9971006 | new | – |
| Inferro | 9825415 | new | – |
| COSCO Belgium | 9516404 | Q52379880 | – |
| COSCO Denmark | 9516478 | Q83490957 | – |
| COSCO Excellence | 9472189 | Q52379533 | – |
| COSCO Hope | 9472165 | Q52379523 | renamed since: Seaspan Hope |
| COSCO Italy | 9516454 | Q52379900 | – |
| COSCO Portugal | 9516466 | Q83490575 | – |
| COSCO Shipping Alps | 9757864 | Q83493255 | – |
| COSCO Shipping Andes | 9757888 | Q83651959 | – |
| COSCO Shipping Aquarius | 9789623 | Q125258030 | – |
| COSCO Shipping Planet | 9795660 | Q104378072 | – |
| COSCO Shipping Rose | 9785809 | Q83493498 | – |
| COSCO Shipping Sakura | 9785794 | Q143002616 | – |
| CSCL Neptune | 9467316 | Q84262450 | – |
| Future | 9149847 | Q117018302 | – |
| Mimmi Schulte | 9743473 | Q104097944 | – |
| Montpellier | 9314973 | Q83576021 | item label is "E.R. Montpellier" |
| Teng Yun He | 9223758 | Q117023007 | – |
| Xin Bei Lun | 9309966 | Q105321701 | – |
| Xin Yan Tai | 9304801 | Q105321515 | – |

## Class register data pulls

Class societies come from the [IACS vessels-in-class file](https://iacs.org.uk/membership/vessels-in-class/) of 17 December 2026. Gaps are as Wikidata stood after batch 92272.
"VF only" means the only reference is VesselFinder. **High**: an OOCL-named ship with 5 or more missing or VF-only facts. **Medium**: any ship with 3 or more. **Low**: 1 or 2.

| Register | Ships | High | Medium | Low | Access |
|---|---|---|---|---|---|
| ABS | 52 | 0 | 32 | 20 | ABS Record asks for a reCAPTCHA, so you need to open it yourself. |
| Lloyd's Register | 9 | 2 | 4 | 3 | Not tried yet. |

### ABS

| Priority | Ship | IMO | Missing | VF only |
|---|---|---|---|---|
| Medium | OOCL Australia | 9332200 | draught, builder | DWT, beam |
| Medium | OOCL Brisbane | 9445502 | draught | DWT, length, beam |
| Medium | OOCL Denmark | 9922548 | draught | DWT, length, beam |
| Medium | OOCL Egypt | 9622631 | port | DWT, length, beam |
| Medium | OOCL Europe | 9300805 | draught | DWT, length, beam |
| Medium | OOCL Germany | 9776183 | draught | DWT, length, beam |
| Medium | OOCL Guangzhou | 9404869 | draught | DWT, length, beam |
| Medium | OOCL Indonesia | 9776224 | draught | DWT, length, beam |
| Medium | OOCL Jakarta | 9404883 | draught | DWT, length, beam |
| Medium | OOCL Japan | 9776195 | draught | DWT, length, beam |
| Medium | OOCL New Zealand | 9445514 | draught | DWT, length, beam |
| Medium | OOCL Panama | 9355769 | draught | DWT, length, beam |
| Medium | OOCL Poland | 9622588 | port | DWT, length, beam |
| Medium | OOCL Scandinavia | 9776212 | draught | DWT, length, beam |
| Medium | OOCL Spain | 9908126 | builder | DWT, length, beam |
| Medium | OOCL United Kingdom | 9776200 | draught | DWT, length, beam |
| Medium | OOCL Asia | 9300790 | port | DWT, beam |
| Medium | OOCL Berlin | 9622605 | – | DWT, length, beam |
| Medium | OOCL Brussels | 9622590 | – | DWT, length, beam |
| Medium | OOCL Busan | 9329540 | draught | DWT, beam |
| Medium | OOCL Charleston | 9461790 | draught | DWT, beam |
| Medium | OOCL Chongqing | 9622629 | – | DWT, length, beam |
| Medium | OOCL Dalian | 9445526 | draught | DWT, beam |
| Medium | OOCL Houston | 9355757 | draught | DWT, beam |
| Medium | OOCL Kobe | 9329526 | – | DWT, length, beam |
| Medium | OOCL Le Havre | 9404857 | draught | DWT, beam |
| Medium | OOCL London | 9417268 | – | DWT, length, beam |
| Medium | OOCL Luxembourg | 9417270 | – | DWT, length, beam |
| Medium | OOCL Malaysia | 9627980 | – | DWT, length, beam |
| Medium | OOCL Norfolk | 9440045 | port | DWT, beam |
| Medium | OOCL Singapore | 9628001 | – | DWT, length, beam |
| Medium | OOCL Yokohama | 9329538 | draught | DWT, beam |
| Low | OOCL Bangkok | 9627978 | – | DWT, beam |
| Low | OOCL California | 9102289 | – | DWT, beam |
| Low | OOCL Chicago | 9199270 | – | DWT, beam |
| Low | OOCL France | 9622617 | – | DWT, beam |
| Low | OOCL Korea | 9627992 | draught, builder | – |
| Low | OOCL Lavender (dual class) | 9949807 | draught, builder | – |
| Low | OOCL Nagoya | 9445538 | – | DWT, beam |
| Low | OOCL San Francisco | 9199268 | – | DWT, beam |
| Low | OOCL Savannah | 9404871 | draught | DWT |
| Low | OOCL Seoul | 9417244 | – | DWT, beam |
| Low | OOCL Violet (dual class) | 9949778 | draught, builder | – |
| Low | OOCL Washington | 9417256 | – | DWT, beam |
| Low | OOCL Hong Kong | 9776171 | – | DWT |
| Low | Buxmelody | 9377145 | MMSI | – |
| Low | COSCO Belgium | 9516404 | builder | – |
| Low | COSCO Denmark | 9516478 | builder | – |
| Low | COSCO Excellence | 9472189 | beam | – |
| Low | COSCO Hope | 9472165 | beam | – |
| Low | COSCO Italy | 9516454 | builder | – |
| Low | COSCO Portugal | 9516466 | builder | – |
### Lloyd's Register

| Priority | Ship | IMO | Missing | VF only |
|---|---|---|---|---|
| High | OOCL Lilac | 9949742 | draught, builder, port | MMSI, GT, DWT, length, beam |
| High | OOCL Tulip | 9949754 | draught, builder, port | DWT, length, beam |
| Medium | Moresby Chief (dual class) | 9848766 | MMSI, call sign, GT, DWT, length, beam, draught, build date, builder, port | IMO, flag |
| Medium | Irenes Rainbow | 9964132 | GT, DWT, length, beam, draught, build date, builder, port | – |
| Medium | Phen Basin | 9340752 | MMSI, DWT, beam, draught, builder | – |
| Medium | COSCO Shipping Aquarius (dual class) | 9789623 | draught, build date, builder | – |
| Low | OOCL Belgium | 9169419 | – | DWT, length |
| Low | Mimmi Schulte | 9743473 | builder, port | – |
| Low | Box Endeavour | 9706281 | MMSI | – |
