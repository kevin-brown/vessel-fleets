# ZIM fleet review: ships that need information or a manual lookup

Updated 30 December 2026. This report lists only the ships that still have missing information or need a manual lookup. Earlier versions, with the full source notes, are in git history (commit `d47154e` and earlier).

Sources used: IACS vessels in class, DNV, US Coast Guard PSIX, ITU MARS, Bureau Veritas, Lloyd's Register, ABS, Korean Register, ClassNK, RINA, IMO GISIS (user upload), VesselFinder, EU MRV, Wikidata, and EconDB (user upload, used only to fill gaps and marked as a secondary source). Equasis is blocked this week.

> **Status note (31 December):** Batch 95020 (269 commands) has run, and verify finds all 269 on Wikidata. The report has five sections: open conflicts and decisions (1), ZIM operator calls (2), ships without an IMO (3), current status and IACS check (4), and data pulls (5). Sections that only recorded data now on Wikidata have been removed. Where the text says a line is "in the batch", "will follow" or "not yet", that was true before 95020.

## 1. Open conflicts and decisions

### 1a. Register figures that differ

"Wikidata figure" is the value on each ship's Wikidata item, read on 31 December 2026. It is not a figure this review measured. The reference in brackets is the source Wikidata gives for that statement. "No reference" means the statement has none, so it needs one before it can count as sourced.

Antwerp gross tonnage differs by 64 tonnes (0.06%). Wikidata holds both values as separate statements: 113980.00 (Korean Register) and 114044 (Coast Guard). They are not merged on the item yet. The more precise Korean Register value is the one to keep, if you agree. The other figures below differ by more than rounding, so both are kept, each with its source. Length pairs are kept separate. Each length is a separate P2043 statement, with P1013 naming what it measures: length overall (Q2358152) for the Wikidata figures, and a criterion item for the Coast Guard convention length. That criterion item is not yet confirmed, and no qualifier has been added to Wikidata or the QuickStatements file. Coast Guard flags are not dated and may be old, so treat them as leads.

"Traceable" says whether the register figure appears in a record saved during this review. A figure marked "not in saved records" needs to be pulled again before it is cited.

| Ship | IMO | Field | Wikidata figure (reference) | Register figure | Register source | Traceable |
|---|---|---|---|---|---|---|
| Antwerp | 9398448 | deadweight | 116440 (Korean Register) | 90269 | Coast Guard | yes |
| Ningbo | 9398400 | deadweight | 108427 (no reference) | 84500 | Coast Guard | yes |
| Vela | 9406180 | deadweight | 50420.12 (Coast Guard); 56535 (DNV) also on the item | 56535 | DNV | yes (on the item) |
| ZIM Albatross | 9960540 | deadweight | 63055 (DNV) | 69000 | Coast Guard | not in saved records |
| ZIM Asia | 9464716 | deadweight | 54308 (no reference) | 52360 | Coast Guard | yes |
| ZIM Coral | 9967964 | length overall (ours) and convention length (Coast Guard), kept separate | 272 (DNV) | 266.82 | Coast Guard (convention length) | yes (in the Coast Guard comparison file) |
| ZIM Diamond | 9968047 | length overall (ours) and convention length (Coast Guard), kept separate | 271.98 (DNV) | 266.82 | Coast Guard (convention length) | not in saved records |
| ZIM Falcon | 9960514 | deadweight | 63027 (DNV) | 65275 | Coast Guard | not in saved records |
| ZIM Iberia | 9431719 | deadweight | 50300 (DNV) | 39272 | Coast Guard | yes |
| ZIM Mount Blanc | 9931111 | deadweight | 160978 (DNV) | 81372 | Coast Guard | yes |
| ZIM Mount Denali | 9931123 | length overall (ours) and convention length (Coast Guard), kept separate | 366.08 (DNV) | 360.0 | Coast Guard (convention length) | not in saved records |
| ZIM Mount Vinson | 9932531 | length overall (ours) and convention length (Coast Guard), kept separate | 366.08 (DNV) | 360.0 | Coast Guard (convention length) | not in saved records |
| ZIM New Zealand | 9366471 | deadweight | 12900 (no reference) | 12595 | Coast Guard | yes |
| ZIM USA | 9945473 | length overall (ours) and convention length (Coast Guard), kept separate | 329.85 (Coast Guard) | 318.79 | Coast Guard (convention length) | not in saved records |
| ZIM Vietnam | 9244922 | deadweight | 101939 (DNV) | 81208 | Coast Guard | yes |
| Antwerp | 9398448 | gross tonnage | 113980.00 (Korean Register) and 114044 (Coast Guard), two statements | 114044 (Coast Guard) and 113980.00 (Korean Register) | Coast Guard; Korean Register | yes |
| EA Breeze (item label: Spirit Of Dubai) | 9366512 | deadweight | 12900 (no reference) | 12900 (design) and 12485 (freeboard) | ABS Record | yes |

Points to settle from this table:

- **Antwerp gross tonnage:** decide which value to keep. The Korean Register value is the more precise one.
- **Traceability:** the four deadweight and length figures marked "not in saved records" need a fresh pull from the Coast Guard before they are cited.
- **No-reference statements:** Ningbo, ZIM Asia, ZIM New Zealand and EA Breeze have deadweight figures on Wikidata with no reference. Each needs a source, or the value needs to be checked.
- **EA Breeze:** the item is labelled "Spirit Of Dubai". Check the current name before writing anything for this ship.

### 1b. Flags and names left for your decision

- **Flags left alone.** GISIS lists two flags with the same start date for DP World Rotterdam, Eco Ponente, Eco Zephyr, Carmel I, Rotterdam Trader and Star Comet. These look like a second register or a dual entry, and I could not tell which is the flag state, so the batch makes no flag change for them. Please say which flag to use for each.

Open point: PSIX gives the name ZIM BARCELONA for IMO 9280835, which is Four Star. GISIS gives FOUR STAR for the same IMO. No name was added from PSIX. Please confirm which name to use.

### 1c. Hong Kong flags and MMSIs in ship-db for 2023–24 ships

21 ships are listed in ship-db as Hong Kong, with MMSIs starting 477, but PSIX lists Singapore. They are ZIM Sammy Ofer, Mount Everest, Mount Blanc, Mount Rainier, Mount Kilimanjaro, Mount Olympus, Mount Fuji, Mount Elbrus, Mount Vinson, Amber, Coral, Emerald, Opal, Pearl, Sapphire, Topaz, Diamond, Jade, Jasper, Moonstone and Alexandrite.

ship-db is a curated source. Its entries with end dates are reliable, but its current flag and MMSI are not dated and are not live data. So they cannot overrule PSIX or ITU, and they are not used as sources for flags or MMSIs. PSIX and GISIS decide these, and Equasis or MRV would settle the current flag if the GISIS pattern (Hong Kong until 2025, then Singapore) is confirmed.

### 1d. Other flag conflicts in ship-db

Where GISIS has a dated flag history for a ship, GISIS decides the flag, over ship-db and PSIX. Where two GISIS periods share a start date, the order is unknown, so those periods are left for you to decide (the rule in section 1b). The GISIS screenshots are checked by IMO.

| IMO | Ship | ship-db | PSIX | Decision and status |
|---|---|---|---|---|
| 9322334 | ZIM Vancouver (Vancouver Star) | Liberia | Marshall Islands | GISIS decides: Liberia 2007-08 to 2019-04, Israel 2019-04 to 2023-09, Marshall Islands from 2023-09. The item was created in batch 95020 with these periods, so it is done |
| 9322346 | ZIM Yokohama (Yokohama Star) | Liberia | Israel | GISIS decides: Liberia 2007-08 to 2019-04, Israel 2019-04 to 2023-09, Marshall Islands from 2023-09. All three periods are already on Wikidata with GISIS references, so nothing to write |
| 9366445 | ZIM Australia | Liberia | Marshall Islands | GISIS decides: Liberia from 2021-12, Marshall Islands 2008-04 to 2021-12. The batch adds a GISIS reference to the Liberia statement, and the Marshall Islands period, which is not on Wikidata yet |
| 9366471 | ZIM New Zealand | Liberia | Marshall Islands | GISIS decides: Liberia from 2022-01, Singapore 2016-02 to 2022-01, Marshall Islands 2007-09 to 2016-02. The Singapore and Marshall Islands statements already have GISIS references. The batch adds a GISIS reference to the Liberia statement |
| 9431719 | ZIM Iberia | Antigua & Barbuda | Liberia | GISIS (IMO 9431719): Liberia from 2021-03 (current); Singapore and Germany both from 2018-07; Antigua and Barbuda and Germany both from 2009-04. The batch adds Liberia from 2021-03. The 2018-07 and 2009-04 pairs have the same start date, so the order is unknown and left for you. The Singapore statement on Wikidata has an unknown end |
| 9461506 | ZIM Charleston | Hong Kong | Liberia | GISIS (IMO 9461506): Liberia from 2025-04 (current), Hong Kong 2021-11 to 2025-04, Marshall Islands 2017-06 to 2021-11, Panama 2011-01 to 2017-06. The batch adds the GISIS reference and dates to each period, replacing the unknown ends on Hong Kong and Marshall Islands |
| 9699115 | ZIM Wilmington | Marshall Island | Singapore | GISIS (IMO 9699115): Singapore 2014-07, Marshall Islands 2016-08, Singapore 2024-07, then Singapore and Marshall Islands both from 2025-02. The current flag is open because the 2025-02 pair shares a start date. No Wikidata item exists, so nothing can be written until one is created |
| 9954151 | ZIM Danube | Norway | Portugal | GISIS (IMO 9954151): Portugal (MAR) from 2023-09. The batch adds this with the GISIS reference. The ship-db Norway is not used |
| 9954163 | ZIM Ganges | Portugal (MAR) | Portugal | GISIS (IMO 9954163): Portugal (MAR) from 2023-12. The batch adds this with the GISIS reference |
| 9954175 | ZIM Yangtze (Nestos) | Portugal (MAR) | Marshall Islands | GISIS (IMO 9954175): Malta from 2026-10 (current); Marshall Islands and Germany both from 2025-06; Portugal (MAR) and Germany both from 2024-02. The batch adds Malta from 2026-10. Wikidata has Liberia on this item with no start date and no reference, and GISIS does not list Liberia. The batch ends it at 2026-10. That end date is inferred from the start of the GISIS Malta period, not shown on GISIS. The 2024-02 to 2026-10 periods are open because of the shared dates |
| 9945485 | ZIM Canada | Hong Kong | Marshall Islands | GISIS (IMO 9945485): Hong Kong from 2022-11 to 2025-11, Marshall Islands from 2025-11 (current). The batch adds both, with the GISIS reference |

### 1e. Other conflicts in ship-db

- **Gross tonnage:** PSIX is the value we use for ZIM Australia and ZIM America. ZIM Australia is 9,978 in ship-db and 10,308 in PSIX; Wikidata already has 10,308, sourced to PSIX. ZIM America is 74,661 in ship-db and 74,656 in PSIX, EconDB and DNV; Wikidata already has 74,656, sourced to GISIS and DNV, and the batch adds PSIX as a second source.
- **Build year:** PSIX gives 1 year earlier for several ships, for example ZIM Savannah (2002 vs 2001) and ZIM Charleston (2011 vs 2010). ZIM Iberia has 0 in PSIX.
- **Owner:** 13 differ, mostly ship-db giving the charter or operating company, for example ZIM Baltimore (ship-db MS "Bonaire" vs DNV Peran Maritime) and ZIM San Diego (Flamingo Navigation vs Korean Register ZIM San Diego LP).
- **MMSI:** 33 differ. Most are the Hong Kong 477 MMSIs from 1c. The others are one-off spelling or history issues to check one by one.

### 1f. Gaps ship-db can fill

Where none of the register sources has the field, ship-db is the only source we have. Each value needs its ship-db page as its reference (a second source only where an existing value agrees).

| Field | Ships |
|---|---|
| Builder / yard | 25 |
| Owner | 22 |
| Build year | 6 |
| MMSI | 2 |
| Deadweight | 1 |

The full list is in the reconciliation CSV and the ship-db detail CSV. Deadweight and build year need checking against PSIX before they are used, because PSIX and ship-db differ on several ships.

### 1g. Next steps

1. Confirm the current flag and MMSI for the 21 ships in 1c from Equasis or MRV. Equasis is blocked, so the user's screenshots or MRV are the options.
2. Settle the charter facts for the 11 operator conflicts from public sources, and check the owner-based ZIM operator lines against them.
3. Write second-source batch lines only for values that agree with an existing sourced statement, and new lines only for the gaps in 1f.

### 1h. Name decisions for your call

Not added, for your decision:

| IMO | Item | Wikidata now | Ship-db | Why |
|---|---|---|---|---|
| 9196840 | ZIM Tampa (Q83488297) | TAMPA I (twice, live) | TAMPA I from 2025 | Two live statements with the same name; needs one removed |
| 9398450 | ZIM Rotterdam (Q83592471) | ZIM ROTTERDAM (live) | ROTTERDAM from 2024 | Name change: is ZIM ROTTERDAM now ended? |
| 9403229 | ZIM Luanda (Q85981943) | ZIM LUANDA (live) | JAMAICA from 2025 | Name change: is ZIM LUANDA now ended? |
| 9677026 | ZIM Alabama (Q83631850) | ZIM ALABAMA (live) | PANDA 006 from 2024 | Name change: is ZIM ALABAMA now ended? |
| 9290567 | ZIM Hong Kong / Santa Loretta (Q6717715) | SANTA LORETTA (live) | SANTA LORETTA from 2025 | The batch already adds a SANTA LORETTA period 2017–2022, so this statement's start is unclear |

Not covered: about 60 items still have no current official name. Their only source is a current name from ship-db (now usable) or a register, and for most of them neither is on hand.

## 2. ZIM operator calls

### 2a. Nine tracker ships still open

These came from a MarineVesselTraffic list of 44 ZIM ships, checked against PSIX, VesselFinder, EU MRV, DNV, Lloyd's Register and Wikidata. Four of the twelve are now resolved and are no longer listed here: ZIM Rotterdam and ZIM Haifa have ZIM as operator on Wikidata, ZIM Qingdao has ZIM as an ended operator (2006 to 2023), and GSL Valerie is in section 4a. The nine below still have no ZIM operator on Wikidata. VesselFinder deadweight values are leads only, since trackers are not references. Full check results are in the register section below.

| Ship | IMO | Finding | Missing fields |
|---|---|---|---|
| ZIM Shanghai | 9305570 | Probably ZIM in 2024 (MRV names it ZIM SHANGHAI); DNV names it SHANGHAI with manager Navilands; Wikidata says COSCO | operator (current) |
| ZIM Yantian | 9305582 | Probably ZIM in 2024 (MRV names it ZIM YANTIAN); DNV names it YANTIAN I with manager V.Ships Greece; Wikidata says COSCO | operator (current) |
| ZIM Monaco | 9389708 | Conflict: ZIM name only in a 2021 PSIX record; MRV names Danaos. DNV record matches (Continent Marine, Danaos, Samsung yard, 50775 dwt) | operator, Wikidata item |
| ZIM Tampa | 9196840 | Conflict: ZIM name only in a 2021 PSIX record; MRV names Achilleas; Wikidata says COSCO. Lloyd's record: Achilleas Maritime, classed | operator, builder, deadweight (VesselFinder lead 81594 t, not a reference) |
| ZIM Europe | 9189354 | Conflict: AIS and Wikidata say MSC Matera VI (MSC); ZIM name from a 2023 PSIX record | operator, class, owner, builder, deadweight |
| ZIM Hong Kong | 9290567 | Not ZIM (Santa Loretta, Germany; CPO operator) | operator, owner (single-ship KG, not added) |
| ZIM Newark | 9290555 | Not ZIM (Santa Linea, Germany); Wikidata label 'ZIM Newark' on a CPO item | operator, owner (single-ship KG, not added), Wikidata label |
| ZIM Kingston | 9389693 | Not ZIM (Kingston, Malta; Danaos MRV; ONE operator) | operator |
| ZIM Pusan | 9200706 | Not ZIM (ESL Mundra, Liberia; Hapag-Lloyd operator) | operator, owner (single-ship KG, not added) |

The DNV vessel records for 9305570 and 9305582 name them SHANGHAI and YANTIAN I, with managers Navilands Container Management and V.Ships Greece. Neither manager is ZIM, so these two ships still need a ZIM source before any operator line is drafted.

### 2b. Operator conflicts from ship-db

ship-db names a non-ZIM operator for 11 ships, all of which are on our ZIM list. Under the list rule, a charter-in ship joins its operator's list, so these need the charter facts from public sources before any change:

- Hammonia Reederei: ZIM Australia, New Zealand, China, Asia
- Seaspan Ship Management: ZIM Shenzhen, Charleston, Mount Vinson
- Navios Containers Management: ZIM Baltimore, Pelican, Albatross
- Costamare Shipping: ZIM Vietnam

ZIM Australia, New Zealand and Asia had ZIM operator lines written from the owner rule. Those lines conflict with the ship-db operator above, so the owner-based rule needs a second look for these three.

### 2c. Operator calls made 30 December

- **ZF counts as ZIM.** ZF Rotterdam LP (ZIM Rotterdam) and ZF Shenzhen LP (ZIM Shenzhen) are treated as ZIM-named owners, so ZIM is the operator.
- **ZIM Rotterdam (Q83592471):** the Wikidata item has IMO 9398450, so the item is confirmed. The batch adds ZIM as operator from 2024. That start is the earliest MRV year that names ZF Rotterdam LP (the 2024 MRV report). The MRV reports don't give a start date, so 2024 is inferred and the line uses year precision. The 2025 MRV report also names ZF Rotterdam LP.
- **ZIM Shenzhen (Q83632016):** Wikidata already has ZIM as operator from the existing statement, so no line is added.
- **Four Star (Q52354063):** the batch ends ZIM as operator and as owner from 2019-04, and adds the scrapped date (P576) as 2019-04. Both dates are from GISIS, which gives 2019-04-19 in one place and 2019-04-20 in another. Month precision covers both, so the line doesn't pick one.
- **ZIM Haifa / Torrance (Q83489284):** the item has IMO 9218650, so it's confirmed. Ship-db has the ZIM name for 2021 to 2024, which is a dated entry, so the batch adds ZIM as operator from 2021, with no end, sourced to the ship-db page you linked (wbn_nr=SSHK1335320), which lists the ship as Torrance from 2024 with no end date and ZIM Integrated as operator. The operator entry on that page is undated, so the open end rests on your ruling; the ZIM Haifa name ends in 2024. Ship-db gives years only, so the start uses year precision. The item's label is still the placeholder "IMO 9218650", which needs a separate label fix. The GISIS name history agrees: ZIM Haifa from 2021-08, and Torrance from 2024-03.
- **ZIM Haifa / Torrance name history (Q83489284):** the ZIM Haifa name ends in 2024, and the ZIM operator does not. The batch adds the name history from the ship-db page you linked: APL England 2001–2020, Torrance 2020–2021, ZIM Haifa 2021–2024, and Torrance from 2024. Each name is a separate statement with year precision, sourced to that page. The ZIM operator line from 2021 has no end date.
- **Torrance label (Q83489284):** the batch sets the English label to Torrance, replacing the placeholder "IMO 9218650", and adds ZIM Haifa and APL England as aliases.
- **Yokohama Star (Q105764479, IMO 9322346):** the batch adds ZIM as operator from 2007, with no end, sourced to the ship-db page you linked (wbn_nr=DNSDC42516330). That page lists ZIM names for 2007–2009 and 2012–2023 and ZIM Integrated as operator with no dates. The owner is Wellington Marine Investments, so the operator rests on your ruling, not the owner rule.
- **Nestos, ex ZIM Yangtze (Q138034855, IMO 9954175):** the batch adds ZIM as operator from 2024 to 2025, sourced to the ship-db page you linked (wbn_nr=HS%26BSN276010E). That page lists the ZIM Yangtze name for 2024–2025 and Nestos from 2025, with ZIM Integrated as operator and no dates.

### 2d. ZIM-named ships with an item and no ZIM operator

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
| 9318163 | ZIM Qingdao Star | Q105764351 | none | Konza Shipping | Done: ZIM 2006–2023, ship-db |
| 9322322 | ZIM Shekou | Q83488955 | none | Bank Circus Maritime | Open |
| 9389693 | ZIM Kingston | Q85978601 | Q30642747 | Balticsea Marine Inc. | Open |
| 9395927 | ZIM Carmel | Q84264552 | none | Proteus Shiptrade S.A. | Open |
| 9403229 | ZIM Luanda | Q85981943 | none | Blacksea Marine Inc. | Open |
| 9677026 | ZIM Alabama | Q83631850 | none | Kea Maritime Corp. | Open. ship-db name 2021–2024 |
| 9710220 | ZIM Norfolk | Q84264112 | none | Laertis Marine LLC | Open |
| 9710232 | ZIM Xiamen | Q84264116 | none | Penelope Marine LLC | Open |
| 9936513 | ZIM Thailand | Q141256307 | none | Santi Bhum Co. Ltd. | Open |
| 9322346 | ZIM Yokohama (Yokohama Star) | Q105764479 | none | Wellington Marine Investments (ZIM Integrated as operator on ship-db) | Done: ZIM from 2007, no end, ship-db |
| 9954175 | ZIM Yangtze (Nestos) | Q138034855 | none | Elbconfidene GmbH & Co KG | Done: ZIM 2024–2025, ship-db |
| 9398450 | ZIM Rotterdam | Q83592471 | none | Pelican Maritime S347 Co. Ltd. (ZF Rotterdam LP per MRV) | Done: ZIM from 2024, MRV 2024 |
| 9218650 | ZIM Haifa / Torrance | Q83489284 | none | Klaipeda Maritime LLC | Done: ZIM from 2021, no end, ship-db |
| 9936525 | ZIM Bangkok | Q143390178 | not checked | Regional Container Lines Pte. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9389708 | ZIM Monaco | Q143390153 | not checked | Continent Marine Inc. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963217 | ZIM Aries | Q143390165 | not checked | Solt Holding Liberia 28 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9973690 | ZIM Colorado | Q143390160 | not checked | MPC Container Ships ASA | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9973688 | ZIM Mackenzie | Q143390157 | not checked | MPC Container Ships ASA | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963229 | ZIM Gemini | Q143390169 | not checked | Solt Holding Liberia 29 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963231 | ZIM Scorpio | Q143390175 | not checked | Solt Holding Liberia 30 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9699115 | ZIM Wilmington | Q143390186 | not checked | Mainstay LLC | Open. Item found by IMO search after the earlier check; operator not yet checked |

### 2e. ZIM-named ships with no item

| IMO | Ship | Owner (ship-db) | Status |
|---|---|---|---|
| 9322334 | ZIM Vancouver | ZIM Integrated Shpg. Services Ltd. | Open. Item needed |
| 9960497 | ZIM Sparrow | Melpomene Shipping Corp. | Open. Item needed |

## 3. Ships without an IMO

### 3a. Several IACS matches, or none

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

The 13 unmatched queue ships include five barges (names ending in BARGE), which may not be class-listed. The seven EconDB ships with no IMO and no IACS match are in section 3b.

### 3b. EconDB ships without an IMO

EconDB lists 140 ships as operated by ZIM. 64 of them have IMOs and were checked against the registers. None shows a ZIM link, so none is added to ZIM's list; the 64 are not repeated here. The seven ships below have no IMO and no IACS match, so none takes one. Zhong Hong 27 needs its MMSI or call sign confirmed on a page that shows it before its IMO is used.

| Ship | Call sign | MMSI | Type | Built | Result | Status |
|---|---|---|---|---|---|---|
| Zhong Hong 27 | BOQZ2 | 413285820 | Container | 2021 | Name search gives VesselFinder 9953171: Zhong Hong 27, container ship, China, built 2021, 25,427 dwt. The MMSI is not shown on the page. Not in PSIX, EU MRV, DNV or Lloyd's. | Possible match, not confirmed |
| Tian En 7 | – | 413696280 | Container | 2011 | Name search returns nothing. | Not found |
| Yuan Da Shi Dai | TEST | 413254340 | Container | 2020 | Name search gives VesselFinder 9916056, a general cargo ship, China, 8,800 dwt, built 2020. The type conflicts with the container entry. Not in PSIX, EU MRV, DNV or Lloyd's. | Doubtful |
| Xin Ou 15 | BQAZ9 | 413376010 | Container | 2010 | Name search returns nothing. | Not found |
| Tuo Yuan | BQHF3 | 413696150 | Container | – | Name search returns nothing. | Not found |
| Ze Yuan | BQHF4 | 413697940 | Container | – | Name search gives FENG ZE YUAN, IMO 9336270, MMSI 477407600. The MMSI does not match. | Rejected |
| Newport Cypress 99 | – | 574400594 | Cargo | – | Name search gives NEWPORT CYPRESS 96, IMO 574404073, Vietnam. The MMSI does not match. | Rejected |

## 4. Current status and IACS check

### 4a. Current status of every ship with an IMO

196 ships have a confirmed IMO: the 195 on the fleet list and GSL Valerie (9315874). Before batch 95020, 165 had a Wikidata item and 31 did not. Batch 95020 added four items, so 169 now have one and 27 do not. Batch 95020 created four of those (Eco Bora, Xian Feng Ju He, Madeleine I, Vancouver Star). GSL Valerie has an item (Q105333908), so it is counted in the 165.

Columns: **Registers with a record** are the sources that returned a record for the ship. **Searched, no record** are sources that were searched and returned nothing, so they need no repeat. **Missing, not in batch** are Wikidata fields with no statement and no line in the batch. **In batch** are the fields the batch fills. **Unreferenced** are statements with no source. **IACS** is the class and status from the IACS list (section 4d). Sorted by name.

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
| 1020629 | ECO BORA | created in 95020 | ABS (Delivered) | PSIX, GISIS | DNV | - | created in 95020 | - |
| 9985966 | ECO PONENTE | Q132151531 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | flag, operator, owner, deadweight | name, MMSI | P176, P1093, P2043, P458 |
| 9959541 | ECO UMANDE | Q131937292 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | operator, owner, builder, deadweight | name, MMSI | P8047, P1093, P2043, P458 |
| 9985978 | ECO ZEPHYR | Q132133351 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | flag, operator, owner, builder, deadweight | name, MMSI, GT | P2043, P571, P458 |
| 9127538 | Egy Future | Q84265715 | NV (Reinstated) | PSIX, DNV | - | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 9968918 | ELBTOWER | none | ABS (Delivered) | PSIX, EU MRV | DNV | all (no item) | - | - |
| 9200706 | ESL Mundra | Q52349107 | NV (Reinstated), NV (Reinstated) | ship-db, GISIS | Lloyd's | ZIM operator, owner | - | P1448, P176 |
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
| 9315874 | GSL VALERIE | Q105333908 | NV, NV | VesselFinder, batch 94920 | - | - | Done in 95020: 3 reference lines (instance of, IMO, length) | P31, P458, P2043 (221 m), P2049, P2262, P2052, P729, P532, P176, P4519 (39,200 t) |
| 9967043 | HAIAN ALFA | none | ABS (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 1056020 | Hansung Weihai | Q143390230 | KR (Delivered) | PSIX, GISIS | DNV | operator, owner, builder, deadweight, GT, length, build | GT and build date (2025-07) done in 95020 | - |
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
| 9389693 | Kingston | Q85978601 | NV | ship-db, GISIS | Lloyd's | ZIM operator, MMSI, owner | - | P176, P4519, P1093, P2043, P458 |
| 9326952 | Lucy Borchard | Q83493381 | NV, NV | PSIX, DNV, EU MRV | - | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 7801855 | Madeleine I | created in 95020 | not in IACS | EconDB, GISIS | PSIX, DNV, Lloyd's | - | created in 95020 | - |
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
| 9189354 | MSC Matera VI | Q52347133 | BV (Delivered), BV (Delivered) | ship-db, GISIS | Lloyd's | ZIM operator, owner, deadweight | - | P1448, P587, P176, P2043 |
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
| 9290555 | Santa Linea | Q6717719 | NV, NV | ship-db, GISIS | Lloyd's | ZIM operator, owner | - | P137, P176, P2043 |
| 9290567 | Santa Loretta | Q6717715 | NV, NV | ship-db | Lloyd's | ZIM operator, owner | - | P137 |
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
| 9305570 | Shanghai | Q1024166 | NV, NV | ship-db, GISIS | Lloyd's | ZIM operator, owner | - | P587, P1093 |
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
| 9196840 | Tampa I | Q83488297 | LRS (Delivered), LRS (Delivered) | Lloyd's, ship-db, GISIS | - | ZIM operator, MMSI, owner, deadweight | - | P176, P1093, P2043, P458 |
| 9675834 | Tampa Trader | Q117110350 | LRS (Delivered), LRS (Delivered) | PSIX, DNV, Lloyd's, EconDB | - | name, operator, owner, builder | - | P8047, P587, P458 |
| 9398462 | Tianjin | Q83632377 | ABS (Delivered), KR (Withdrawn), KR (Withdrawn) | PSIX, ITU, ship-db | DNV | owner | - | P176 |
| 9218650 | Torrance | Q83489284 | RINA (Delivered), RINA (Delivered) | ship-db, GISIS | Lloyd's | flag, MMSI, owner, deadweight | - | P176 |
| 9968114 | TOYAMA TRADER | none | KR (Delivered) | none | PSIX, DNV | all (no item) | - | - |
| 9039028 | Tropic Tide | Q117080063 | BV | PSIX, EconDB | DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9625906 | Tzini | Q117027920 | BV (Delivered) | PSIX, EU MRV, EconDB | DNV, Lloyd's | name, operator, owner, builder | - | P8047, P587, P458 |
| 9710220 | UASC Al Khor | Q84264112 | RINA (Delivered), RINA (Delivered), NV (Withdrawn), NV (Withdrawn) | PSIX, ITU, ship-db | DNV | operator, owner | name | P8047, P176, P4519, P1093, P2043, P458 |
| 9322334 | Vancouver Star (ex ZIM Vancouver) | created in 95020 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | - | created in 95020 | - |
| 9629407 | Vega Sky | Q84253835 | NKK (Delivered) | none | PSIX, DNV | name, MMSI, operator, owner, builder | - | P8047, P4519, P1093, P2043, P458 |
| 9406180 | Vela | Q84262091 | NV (Delivered) | PSIX, ITU, DNV | - | owner, builder | - | - |
| 9297606 | Visitor | Q84260697 | NV | PSIX, DNV, EU MRV | - | name, MMSI, owner | - | P8047, P137, P176, P4519, P1093, P2043, P458 |
| 9329590 | VOSTOCHNY VOYAGER | none | KR (Delivered), KR (Delivered) | none | PSIX, DNV | all (no item) | - | - |
| 9430789 | Vulpecula | Q83641665 | NV (Delivered), NV (Delivered) | PSIX, ITU, DNV | - | owner, builder | - | - |
| 9509803 | Warnow Boatswain | Q84262132 | NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | operator, owner, builder | name, MMSI | P8047, P4519, P1093, P2043, P458 |
| 9629419 | X-Press Moy | Q84253837 | NV (Delivered) | PSIX, DNV | - | name, MMSI, operator, owner | - | P8047, P176, P4519, P1093, P2043, P458 |
| 1132290 | Xian Feng Ju He | created in 95020 | not in IACS | PSIX, EconDB, GISIS | DNV, Lloyd's | - | created in 95020 | - |
| 9941104 | XIN AN | none | CCS (Delivered) | EconDB | PSIX, DNV, Lloyd's | all (no item) | - | - |
| 9305582 | Yantian I | Q52375137 | NV, NV | ship-db, GISIS | Lloyd's | ZIM operator, owner | - | P587, P176 |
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
| 9389708 | ZIM MONACO | none | NV | ship-db, GISIS | Lloyd's | ZIM operator, all (no item) | - | - |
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

### 4b. Unreferenced statements by property

Still unreferenced on Wikidata, and why:

| Property | Unreferenced | Matched by register data | Why not added |
|---|---|---|---|
| Flag (P8047) | 75 | 4 (plus 2 new flags above) | Most items have no register record; flag periods need dates the registers don't give |
| Gross tonnage (P1093) | 55 | 6 | Most items have no PSIX, Korean Register or DNV record |
| Builder (P176) | 67 | 0 | Shipyard names need matching to shipyard items, which aren't mapped |
| IMO (P458) | 84 | 0 | No register record for most items; ship-db covers only the ZIM ships already done in section 1c |
| Length (P2043) | 60 | 2 | As for gross tonnage |
| Deadweight (P4519) | 46 | 3 | As for gross tonnage |
| MMSI (P587) | 44 | 0 | ITU and EconDB records have no retrieval date, so a reference can't be dated |
| Official name (P1448) | 15 | 0 | Register names don't match the official names on the items |
| Operator (P137) | 8 | 0 | Operators are the user's call (ZIM rules) |
| Owner (P127) | not counted | 0 | Owners are mostly single-ship companies, which the skill says not to add |

### 4c. Lookups for ships with no item

IACS gives the class society and a name for 23 of them. Three have no IACS match (1132290, 7801855, 9122332). Register checks: US Coast Guard PSIX for all 26, Lloyd's Register public search (the four LR ships only), and ClassNK (the three NK ships). ABS, KR, CCS and NV pages are not reachable from here, so those ships need screenshots.

| IMO | IACS (class, name) | Register results | Still needed |
|---|---|---|---|
| 1020629 | ABS, ECO BORA | PSIX gives two names: TOMBOY (United States) and ECO BORA (Malta) | Which name and flag are current |
| 1056020 | KR, HANSUNG WEIHAI | PSIX: SEACRET FORMULA (United States) | Name and flag conflict with IACS |
| 1132290 | created in 95020 | PSIX: KEN LOVES HER (United States) and XIAN FENG JU HE (Panama) | IACS and current name |
| 7801855 | created in 95020 | No PSIX or Lloyd's record | All fields |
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

### 4d. IACS check

All 196 ships with a confirmed IMO were checked against the IACS list (Equasis export, 17 December 2026). 189 are in the list with one or more class rows; 7 are not. Classes: NV 92, LRS 22, ABS 18, KR 20, NKK 18, BV 14, RINA 14, CCS 5, PRS 1. 55 ships have more than one class row (the full result is in the IACS column of section 4a).

| IMO | Ship | Result | Next step |
|---|---|---|---|
| 1132290 | - | Not in IACS list | Class and status: a class register or GISIS |
| 7801855 | - | Not in IACS list | Class and status: a class register or GISIS |
| 9122332 | - | Not in IACS list | Class and status: a class register; the item is a different ship (Phuc Hung) |
| 9280835 | Four Star | Not in IACS list | Class and status: a class register |
| 9138367 | IMO 9138367 | Not in IACS list | Class and status: a class register |
| 9177624 | Pacific Fighter | Not in IACS list | Class and status: a class register |
| 9673185 | Shinseto | Not in IACS list | Class and status: a class register |

## 5. Data pulls still needed, by place

Each row is one place to pull from. The ship list is the IMOs that have no lookup yet on that source. A lookup that returned nothing is in the "Searched, no record" column of section 4a and is not listed again. Counts are ships.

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

Also open: Bureau Veritas ship pages for Contship Era (9507702), MTT Bangkok (9974230). Bureau Veritas has no page for these two yet.

