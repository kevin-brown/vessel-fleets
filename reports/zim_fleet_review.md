# ZIM fleet review: ships that need information or a manual lookup

Updated 30 December 2026. This report lists only the ships that still have missing information or need a manual lookup. Earlier versions, with the full source notes, are in git history (commit `d47154e` and earlier).

Sources used: IACS vessels in class, DNV, US Coast Guard PSIX, ITU MARS, Bureau Veritas, Lloyd's Register, ABS, Korean Register, ClassNK, RINA, IMO GISIS (user upload), VesselFinder, EU MRV, Wikidata, and EconDB (user upload, used only to fill gaps and marked as a secondary source). Equasis is blocked this week.

> **Status note (31 December):** Batches 95020 (269 commands), 95026 (26 commands, Wilmington, Vancouver and Sparrow) and 95027 (34 commands, the flag lines and the register figure changes) have run, and verify finds every line on Wikidata. The report has five sections: open conflicts and decisions (1), ZIM operator calls (2), ships without an IMO (3), current status and IACS check (4), and data pulls (5). Sections that only recorded data now on Wikidata have been removed. Where the text says a line is "in the batch", "will follow" or "not yet", that was true before those batches ran.

## 1. Open conflicts and decisions

### 1a. Flags and names left for your decision

- **Flags left alone.** GISIS lists two flags with the same start date for DP World Rotterdam, Eco Ponente, Eco Zephyr, Carmel I, Rotterdam Trader and Star Comet. These look like a second register or a dual entry, and I could not tell which is the flag state, so the batch makes no flag change for them. Please say which flag to use for each.

Open point: PSIX gives the name ZIM BARCELONA for IMO 9280835, which is Four Star. GISIS gives FOUR STAR for the same IMO. No name was added from PSIX. Please confirm which name to use.

### 1b. Hong Kong flags and MMSIs in ship-db for 2023–24 ships

21 ships are listed in ship-db as Hong Kong, with MMSIs starting 477, but PSIX lists Singapore. They are ZIM Sammy Ofer, Mount Everest, Mount Blanc, Mount Rainier, Mount Kilimanjaro, Mount Olympus, Mount Fuji, Mount Elbrus, Mount Vinson, Amber, Coral, Emerald, Opal, Pearl, Sapphire, Topaz, Diamond, Jade, Jasper, Moonstone and Alexandrite.

ship-db is a curated source. Its entries with end dates are reliable, but its current flag and MMSI are not dated and are not live data. So they cannot overrule PSIX or ITU, and they are not used as sources for flags or MMSIs. PSIX and GISIS decide these, and Equasis or MRV would settle the current flag if the GISIS pattern (Hong Kong until 2025, then Singapore) is confirmed.

### 1c. Other flag conflicts in ship-db

Where GISIS has a dated flag history for a ship, GISIS decides the flag, over ship-db and PSIX. Where two GISIS periods share a start date, the order is unknown, so those periods are left for you to decide (the rule in section 1a). The GISIS screenshots are checked by IMO.

| IMO | Ship | ship-db | PSIX | Decision and status |
|---|---|---|---|---|
| 9431719 | ZIM Iberia | Antigua & Barbuda | Liberia | GISIS (IMO 9431719): Liberia from 2021-03 (current) is in batch 95027. Open: Singapore and Germany both from 2018-07, and Antigua and Barbuda and Germany both from 2009-04, because the order of each pair is unknown. The Singapore statement on Wikidata still has an unknown end |
| 9699115 | ZIM Wilmington | Marshall Island | Singapore | GISIS (IMO 9699115): Singapore 2014-07, Marshall Islands 2016-08, Singapore 2024-07, then Singapore and Marshall Islands both from 2025-02. Open: the current flag, because the 2025-02 pair shares a start date. The MMSI and call sign wait on this too: GISIS and ABS say Singapore, while ITU and ship-db say Marshall Islands |
| 9954175 | ZIM Yangtze (Nestos) | Portugal (MAR) | Marshall Islands | GISIS (IMO 9954175): Malta from 2026-10 (current) and the Liberia end at 2026-10 are in batch 95027. The 2026-10 end is inferred from the start of the GISIS Malta period, so check it. Open: Marshall Islands and Germany both from 2025-06, and Portugal (MAR) and Germany both from 2024-02, because the order of each pair is unknown |

### 1d. Other conflicts in ship-db

- **Gross tonnage:** PSIX is the value we use for ZIM Australia and ZIM America. ZIM Australia is 9,978 in ship-db and 10,308 in PSIX; Wikidata already has 10,308, sourced to PSIX. ZIM America is 74,661 in ship-db and 74,656 in PSIX, EconDB and DNV; Wikidata already has 74,656, sourced to GISIS and DNV, and the batch adds PSIX as a second source.
- **Build year:** PSIX gives 1 year earlier for several ships, for example ZIM Savannah (2002 vs 2001) and ZIM Charleston (2011 vs 2010). ZIM Iberia has 0 in PSIX.
- **Owner:** 13 differ, mostly ship-db giving the charter or operating company, for example ZIM Baltimore (ship-db MS "Bonaire" vs DNV Peran Maritime) and ZIM San Diego (Flamingo Navigation vs Korean Register ZIM San Diego LP).
- **MMSI:** 33 differ. Most are the Hong Kong 477 MMSIs from 1b. The others are one-off spelling or history issues to check one by one.

### 1e. Gaps ship-db can fill

Where none of the register sources has the field, ship-db is the only source we have. Each value needs its ship-db page as its reference (a second source only where an existing value agrees).

The counts below are the ships where no register source has the field. Lines for deadweight and build year are in `reports/quickstatements_dw_year.txt` (37 commands, batch 95032, run and verified: 37 on Wikidata, 0 not). Where PSIX and ship-db differ, the PSIX value is written, as instructed. Before writing, each value was checked against the PSIX record for the ship. Where PSIX agrees, the PSIX page is the reference. Where PSIX has no value, the ship-db page is the reference.

| Field | Ships | Status |
|---|---|---|
| Builder / yard | 25 | 15 written in `reports/quickstatements_builders.txt` (ship-db page as reference). ZIM USA and ZIM Canada (Jiangsu New Yangzi Xinfu) and ZIM Sparrow (Zhoushan Changhong) are left out: no Wikidata yard item found for those yards |
| Owner | 22 | Not written. Owner names do not match Wikidata labels exactly (0 of 81). Fuzzy search has checked 43 of 81 names, results in the scratch folder; 38 still to check. Many owners look like single-ship companies, which the rules exclude |
| Build year | 6 | 28 written in the batch file, 23 from ship-db and PSIX agreement and 5 from PSIX where they differed |
| MMSI | 2 | Not written. The ship-db MMSI is not a source for MMSI, so ITU or another source is needed |
| Deadweight | 1 | 9 written in the batch file, 3 where PSIX agrees or has no value and 6 from PSIX where they differed |

Where PSIX and ship-db differ, the PSIX value is written:

- **Deadweight:** ZIM Europe 54,622, ZIM Tampa 81,563, ZIM Rotterdam 90,472, ZIM Aries and ZIM Gemini 86,950, ZIM Scorpio 86,951. PSIX gives ZIM Aries and ZIM Gemini the same figure, which may be a copy between sister ships. Check it before the batch runs.
- **Build year:** MSC Matera VI 1999, ESL Mundra 2000, ZIM Tampa 2000, ZIM Savannah 2001, ZIM Luanda 2008. The PSIX record for ZIM Luanda (IMO 9403229) is named JAMAICA, which is probably a former name. The IMO matches.

Builder QIDs were confirmed by you. For the Mihara yard (ZIM Thailand and ZIM Bangkok), Imabari Shipbuilding Hiroshima Shipyard (Q11484094) was used, the closest of five Imabari items; the other four were not checked against the yard's location.

The batch works from the gap on Wikidata, which is wider than the counts above: 28 of the 85 ZIM ship-db IMOs have no build year on Wikidata, and 9 have no deadweight. The full ship list is in the ship-db detail CSV.

### 1f. Next steps

1. Confirm the current flag and MMSI for the 21 ships in 1b from Equasis or MRV. Equasis is blocked, so the user's screenshots or MRV are the options.
2. Settle the charter facts for the 11 operator conflicts from public sources, and check the owner-based ZIM operator lines against them.
3. Write second-source batch lines only for values that agree with an existing sourced statement, and new lines only for the gaps in 1e.
4. Clean up Wikidata after the merge from main. The nine value changes brought in by the merge were sourced and are accepted. Still open: ZIM Vietnam, Albatross, Coral and Diamond keep the old DNV values as second statements beside the PSIX values. The Mount Denali and Mount Vinson length of 360.0 m is PSIX's convention length (1181.10 ft), not overall length (1200.80 ft and 1201.00 ft); the old DNV 366.08 m is still there. Deadweight also differs from PSIX: Denali 160978 against 160900, Vinson 161070 against 161002, and Diamond 81593 against 81583.
5. Name case: `reports/quickstatements_name_title.txt` (28 commands, lint and preview clean) switches 14 names to title case. Not run yet.

### 1g. Name decisions for your call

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
| 9322322 | ZIM Shekou | Q83488955 | none | Bank Circus Maritime | Open |
| 9389693 | ZIM Kingston | Q85978601 | Q30642747 | Balticsea Marine Inc. | Open |
| 9395927 | ZIM Carmel | Q84264552 | none | Proteus Shiptrade S.A. | Open |
| 9403229 | ZIM Luanda | Q85981943 | none | Blacksea Marine Inc. | Open |
| 9677026 | ZIM Alabama | Q83631850 | none | Kea Maritime Corp. | Open. ship-db name 2021–2024 |
| 9710220 | ZIM Norfolk | Q84264112 | none | Laertis Marine LLC | Open |
| 9710232 | ZIM Xiamen | Q84264116 | none | Penelope Marine LLC | Open |
| 9936513 | ZIM Thailand | Q141256307 | none | Santi Bhum Co. Ltd. | Open |
| 9936525 | ZIM Bangkok | Q143390178 | not checked | Regional Container Lines Pte. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9389708 | ZIM Monaco | Q143390153 | not checked | Continent Marine Inc. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963217 | ZIM Aries | Q143390165 | not checked | Solt Holding Liberia 28 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9973690 | ZIM Colorado | Q143390160 | not checked | MPC Container Ships ASA | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9973688 | ZIM Mackenzie | Q143390157 | not checked | MPC Container Ships ASA | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963229 | ZIM Gemini | Q143390169 | not checked | Solt Holding Liberia 29 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |
| 9963231 | ZIM Scorpio | Q143390175 | not checked | Solt Holding Liberia 30 S.A. | Open. Item found by IMO search after the earlier check; operator not yet checked |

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
| 9218650 | Torrance | Q83489284 | RINA (Delivered), RINA (Delivered) | ship-db, GISIS | Lloyd's | flag, MMSI, owner | - | P176 |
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
| 9945485 | ZIM Canada | Q143003006 | LRS (Delivered) | PSIX, ITU, ship-db | DNV | owner, builder | - | - |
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
| 9398450 | Zim Rotterdam | Q83592471 | KR (Delivered), KR (Delivered) | ship-db, GISIS | Lloyd's | MMSI, owner | - | P8047, P176 |
| 9968009 | ZIM Ruby | Q143002984 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9931094 | ZIM Sammy Ofer | Q143002991 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9963231 | ZIM Scorpio | none | LRS (Delivered) | PSIX, ITU, ship-db | DNV | all (no item) | - | - |
| 9960497 | ZIM Sparrow | Q143414463 (item exists; flag Liberia, built 2023, dwt 62890 now on Wikidata) | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner, builder | - | - |
| 9968035 | ZIM Spinel | Q143002987 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9968023 | ZIM Topaz | Q143002985 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9945473 | ZIM USA | Q143003005 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, builder | - | - |
| 9244922 | ZIM Vietnam | Q83488333 | NV | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9231808 | ZIM Virginia | Q52350963 | ABS (Delivered) | PSIX, ship-db | ITU, DNV | owner | - | P587, P458 |
| 9699115 | ZIM Wilmington (Q143390186) | item exists | ABS (Delivered) | PSIX, ITU, ship-db | DNV | see batch reports/quickstatements_zim_three.txt | - | - |

### 4b. Unreferenced statements by property

Still unreferenced on Wikidata, and why:

| Property | Unreferenced | Matched by register data | Why not added |
|---|---|---|---|
| Flag (P8047) | 75 | 4 (plus 2 new flags above) | Most items have no register record; flag periods need dates the registers don't give |
| Gross tonnage (P1093) | 55 | 6 | Most items have no PSIX, Korean Register or DNV record |
| Builder (P176) | 67 | 0 | Shipyard names need matching to shipyard items, which aren't mapped |
| IMO (P458) | 84 | 0 | No register record for most items; ship-db covers only the ZIM ships already done in section 1b |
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
| US Coast Guard PSIX (cgmix.uscg.mil) | Flag, GT, LOA, dwt, build year for US callers | Done 31 December: 13 ships, all with a flag record (Liberia: ESL Mundra, GSL Valerie, ZIM Europe, ZIM Tampa, Torrance, Rotterdam; Malta: Kingston, Shanghai, Yantian I, ZIM Monaco; Germany: Santa Linea, Santa Loretta; Israel: ZIM Qingdao) | 0 |
| ITU MARS ship stations (mmsapp.itu.int) | Flag and MMSI | Done 31 December: 122 IMOs looked up, 83 with a record, 39 with none (see the note below the table) | 0 |
| Class register: DNV (vesselregister.dnv.com) | Owner, manager, yard, GT, dwt for NV-classed ships | Done 31 December: 8 ships, all with a record. Flags agree with PSIX. Four owners are single-ship companies | 0 |
| Class register: Lloyd's Register (lr.org) | Class status, owner, yard for LRS-classed ships | Done 31 December: 12 of 13 ships have a record (class status, registered owner, flag, build date, Lloyd's ID). 9619438 (MSC Albany) has none | 1 |
| Class register: ClassNK | Class status, owner, yard for NKK-classed ships | Done 31 December through the ClassNK ship detail pages (register/regships/one_dsp.aspx?imo=): 17 of 18 ships have a record, with flag, registered owner and manager. No record for 9698381 (TVL Keelung) | 1 |
| Class register: Korean Register (screenshot) | Owner, GT, dwt for KR-classed ships without a record | 9415985, 9615339, 1056020, 9117820, 9693953, 9405100, 9398400, 9329576, 9980708, 9707522, 9164603, 9209908, 9698381, 9669639, 9398462, 9968114, 9329590, 9398450 | 18 |
| Class register: ABS (screenshot) | Owner, GT, dwt for ABS-classed ships | 9395109, 9395020, 9395111, 9799915, 1037218, 1020629, 9968918, 9967043, 9932933, 9398400, 9334521, 9730866, 9366512, 9698381, 9398462, 9677026, 9231808, 9699115 | 18 |
| Class register: Bureau Veritas | Owner, yard, dwt for BV-classed ships | Done 31 December through the BV Fleet ship particulars (browser, with retries): 12 of 14 ships with owner, builder, yard number, build date, GT and deadweight. Saved in reports/bv_particulars.csv. Two left: 9507702 (Contship Era, no BV result on 4 tries) and 9255751 (BV lists it as HERMANN SCHEPERS, class withdrawn; its particulars popup did not load on 4 tries) | 2 |
| Class register: RINA, CCS, PRS | Class status and owner | RINA done (see above). CCS done through the CCS international ship list (ccs.org.cn, IMO search): 5 of 5 CCS-classed ships found, with flag, tonnage and type; owner and manager are not shown there. PRS: the sea-going register is not published online. prs.pl publishes only inland waterways and yacht registers, and neither lists these ships. Rotterdam Trader (9255751) is PRS-classed per IACS and not in the CCS list | 1 |
| GISIS (user screenshots) | Names, flags, MMSI, owner, GT; decides flag conflicts | 155 ships with no GISIS screenshot yet; request IMOs in short lists | 155 |
| Equasis (user login) | Flag and owner history where GISIS has no record | 9415985, 9395109, 9395020, 9395111, 9366457, 9414137, 9453365, 9216987, 9664275, 9450375, 9799915, 9307229, 9127538, 9293818, 9403839, 9936513, 9477359, 9326952, 9894648, 9634684, 9401075, 9619438, 9605279, 9299525, 9308003, 9744685, 9481520, 9144718, 9383297, 9437385, 9629407, 9297606, 9629419 | 33 |
| ship-db (www.ship-db.de) | Dated names, owners, operators | Done for the 85 ZIM IMOs; no other pull planned | 0 |
| Wikidata (fix, not a pull) | Ships with no item | 1100637, 1020629, 9968918, 1100649, 9967043, 9923968, 7801855, 9932933, 9954187, 9974230, 9827334, 9980708, 9122332, 9164603, 9730866, 9968114, 9329590, 1132290, 9941104, 9938949, 9938951, 9936525, 9973690, 9973688, 9389708 | 25 |

**ITU MARS note (31 December).** The 83 ITU records cover flag, MMSI and call sign. Comparing the latest ITU record with current Wikidata values gives these results:

- **Agree:** ZIM Tampa (Q83488297) and ZIM Rotterdam (Q83592471) are both Liberia on Wikidata and in ITU. Neither has an MMSI on Wikidata, so ITU's MMSIs (636019355 and 636014222) are available as a source once you decide to add them.
- **Gaps ITU can fill:** ZIM Torrance (Q83489284) has no open flag on Wikidata, and ITU gives Liberia. ZIM Canada (9945485), ZIM USA (9945473), Yokohama Star (9322346) and ZIM Xiamen (9710232) have no open flag on Wikidata, and ITU gives Marshall Islands or Liberia. A flag line needs GISIS to agree where GISIS has a record, so check GISIS before writing any of these.
- **Open:** ZIM Wilmington (9699115) ITU gives Marshall Islands and MMSI 538007097. The report's GISIS and ABS records say Singapore. The flag stays open, and the MMSI waits on it.
- **Conflicts across the fleet:** 17 ships have an ITU flag that differs from the open Wikidata flag, and 13 have an ITU MMSI that differs from Wikidata's MMSI. These are not written anywhere yet. Admiral Mars (9360984) is one example: ITU gives Liberia and MMSI 636020280, Wikidata gives Cyprus and MMSI 209350000. The full list is in the scratch folder as `itu_compare.json`.

Also open: Bureau Veritas ship pages for Contship Era (9507702), MTT Bangkok (9974230). Bureau Veritas has no page for these two yet.

## 6. Ships needing a GISIS lookup

These are the 155 ships in section 5 without a GISIS record or GISIS search result. The table keeps the ones where GISIS could fill at least one gap, sorted by how many. The fields are the seven that GISIS pages in the uploads show and the report uses: name, flag, MMSI, owner, GT, call sign and build year. Call sign and build year were added after the uploaded GISIS pages were read, and they are counted only where Wikidata lacks them (call sign: P2317; build year: P571, checked by SPARQL). Operator, builder, deadweight and length are left out because no GISIS screenshot has shown them. For ships with no item, all seven fields are counted.

Five ships were left out of the earlier version of this table because their only gaps were fields GISIS had not shown. Call sign and build year were not in that check, so those five have not been re-checked and may now belong in the table.

The Ship column uses the current name on the ship's register where it differs from the name previously shown: ABS, KR, RINA, BV, ClassNK, DNV and Lloyd's Register, from the register CSVs in `reports/`. Former names are not shown here. Wikidata may still carry the old name for some of these ships; that is a separate correction. The GISIS column links to each ship's GISIS page, in the form https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=<IMO>. The GISIS upload column names the upload screenshot where one exists: 31 of the 150 ships have one. Those rows stay in the table until the user confirms their values.

| # | IMO | Ship | Item | Fields GISIS could fill | Count | GISIS lookup | GISIS upload |
|---|---|---|---|---|---|---|---|
| 1 | 1100637 | AGATE | Q143390151 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 1100637](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=1100637) | 126.webp |
| 2 | 1100649 | GARNET | Q143390152 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 1100649](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=1100649) | 127.webp |
| 3 | 9164603 | POS YOKOHAMA | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9164603](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9164603) | 128.webp |
| 4 | 9329590 | VOSTOCHNY VOYAGER | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9329590](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9329590) | 129.webp |
| 5 | 9730866 | INFINITY | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9730866](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9730866) | 130.webp |
| 6 | 9827334 | OLEANDER | Q143390155 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9827334](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9827334) | 131.webp |
| 7 | 9923968 | KANWAY FORTUNE | Q143390202 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9923968](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9923968) | 132.webp |
| 8 | 9932933 | MARLA TIGER | Q143390190 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9932933](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932933) | 133.webp |
| 9 | 9936525 | ZIM Bangkok | Q143390178 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9936525](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9936525) | 134.webp |
| 10 | 9938949 | ZHONG GU LAN ZHOU | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9938949](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9938949) | 135.webp |
| 11 | 9938951 | ZHONG GU XI AN | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9938951](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9938951) | 136.webp |
| 12 | 9941104 | XIN AN | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9941104](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9941104) | 137.webp |
| 13 | 9954187 | Mississippi | Q143390194 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9954187](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9954187) | 138.webp |
| 14 | 9963217 | ZIM Aries | Q143390165 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9963217](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9963217) | 36.png |
| 15 | 9963229 | ZIM Gemini | Q143390169 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9963229](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9963229) | 35.png |
| 16 | 9963231 | ZIM Scorpio | Q143390175 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9963231](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9963231) | 34.png |
| 17 | 9967043 | HAIAN ALFA | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9967043](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967043) | 139.webp |
| 18 | 9968114 | TOYAMA TRADER | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9968114](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968114) | 140.webp |
| 19 | 9968918 | ELBTOWER | Q143390198 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9968918](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968918) | 141.webp |
| 20 | 9973688 | MACKENZIE | Q143390157 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9973688](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9973688) | 142.webp |
| 21 | 9973690 | COLORADO | Q143390160 | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9973690](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9973690) | 143.webp |
| 22 | 9974230 | MTT BANGKOK | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9974230](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9974230) | 144.webp |
| 23 | 9980708 | PEGASUS GLORY | none | name, flag, MMSI, owner, GT, call sign, build year | 7 | [search IMO 9980708](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9980708) | 145.webp |
| 24 | 9216987 | ZOI | Q84595025 | name, flag, MMSI, owner, build year | 5 | [search IMO 9216987](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9216987) |  |
| 25 | 9403839 | PACIFIC TRADER | Q83571906 | name, MMSI, owner, call sign, build year | 5 | [search IMO 9403839](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9403839) |  |
| 26 | 9127538 | Egy Future | Q84265715 | name, MMSI, owner, build year | 4 | [search IMO 9127538](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9127538) |  |
| 27 | 9144718 | JONA SOPHIE | Q83642582 | name, MMSI, owner, build year | 4 | [search IMO 9144718](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9144718) |  |
| 28 | 9293818 | CONTI CONQUEST | Q83602958 | flag, MMSI, owner, build year | 4 | [search IMO 9293818](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9293818) |  |
| 29 | 9297606 | Visitor | Q84260697 | name, MMSI, owner, build year | 4 | [search IMO 9297606](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9297606) |  |
| 30 | 9308003 | Navios Summer | Q84260925 | name, MMSI, owner, build year | 4 | [search IMO 9308003](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9308003) |  |
| 31 | 9366457 | MEDKON PERLA | Q84260167 | name, MMSI, owner, build year | 4 | [search IMO 9366457](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9366457) |  |
| 32 | 9383297 | Seaboard Ranger | Q84261876 | name, MMSI, owner, build year | 4 | [search IMO 9383297](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9383297) |  |
| 33 | 9395020 | SL FALCON | Q84261074 | name, MMSI, owner, build year | 4 | [search IMO 9395020](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395020) |  |
| 34 | 9395109 | AS Fabiana | Q83641594 | name, MMSI, owner, build year | 4 | [search IMO 9395109](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395109) |  |
| 35 | 9395111 | SL HAWK | Q84261081 | name, MMSI, owner, build year | 4 | [search IMO 9395111](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395111) |  |
| 36 | 9401075 | Melina | Q84259696 | name, MMSI, owner, build year | 4 | [search IMO 9401075](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9401075) |  |
| 37 | 9414137 | Atlantic South | Q84259982 | name, MMSI, owner, build year | 4 | [search IMO 9414137](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9414137) |  |
| 38 | 9437385 | LONCOMILLA | Q84262112 | name, MMSI, owner, build year | 4 | [search IMO 9437385](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9437385) |  |
| 39 | 9450375 | C HAMBURG | Q84262195 | name, MMSI, owner, build year | 4 | [search IMO 9450375](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9450375) |  |
| 40 | 9453365 | SPYROS V | Q83647897 | flag, MMSI, owner, build year | 4 | [search IMO 9453365](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9453365) |  |
| 41 | 9477359 | MARTI CLOUD | Q84261988 | name, MMSI, owner, build year | 4 | [search IMO 9477359](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9477359) |  |
| 42 | 9481520 | Porto | Q84262208 | name, MMSI, owner, build year | 4 | [search IMO 9481520](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9481520) |  |
| 43 | 9629407 | Vega Sky | Q84253835 | name, MMSI, owner, build year | 4 | [search IMO 9629407](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9629407) |  |
| 44 | 9629419 | X-Press Moy | Q84253837 | name, MMSI, owner, build year | 4 | [search IMO 9629419](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9629419) |  |
| 45 | 9634684 | OCEANA | Q84263755 | name, MMSI, owner, build year | 4 | [search IMO 9634684](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9634684) |  |
| 46 | 9664275 | CONTSHIP ART | Q83637952 | name, MMSI, owner, build year | 4 | [search IMO 9664275](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9664275) |  |
| 47 | 9744685 | TIGER PLATA | Q84264263 | name, MMSI, owner, build year | 4 | [search IMO 9744685](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9744685) |  |
| 48 | 9799915 | CRYSTAL A | Q84257974 | name, MMSI, owner, build year | 4 | [search IMO 9799915](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9799915) |  |
| 49 | 9014030 | Seaboard Sun | Q117079710 | name, owner, call sign, build year | 4 | [search IMO 9014030](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9014030) |  |
| 50 | 9039028 | Tropic Tide | Q117080063 | name, owner, call sign, build year | 4 | [search IMO 9039028](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9039028) |  |
| 51 | 9117820 | Harbour Ruby | Q117081859 | name, owner, call sign, build year | 4 | [search IMO 9117820](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9117820) |  |
| 52 | 9138252 | He Jin | Q117011982 | name, owner, call sign, build year | 4 | [search IMO 9138252](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9138252) |  |
| 53 | 9138367 | IMO 9138367 | Q117082180 | name, owner, call sign, build year | 4 | [search IMO 9138367](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9138367) |  |
| 54 | 9154828 | Pacific Grace | Q117114085 | name, owner, call sign, build year | 4 | [search IMO 9154828](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9154828) |  |
| 55 | 9158745 | Ratha Bhum | Q117082422 | name, owner, call sign, build year | 4 | [search IMO 9158745](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9158745) |  |
| 56 | 9209908 | Sinokor Niigata | Q117083040 | name, owner, call sign, build year | 4 | [search IMO 9209908](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9209908) |  |
| 57 | 9227039 | FELIXSTOWE | Q117023063 | name, owner, call sign, build year | 4 | [search IMO 9227039](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9227039) |  |
| 58 | 9307229 | CSCL Pusan | Q83631896 | MMSI, owner, call sign, build year | 4 | [search IMO 9307229](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9307229) |  |
| 59 | 9615339 | Dongjin Venus | Q117116284 | name, owner, call sign, build year | 4 | [search IMO 9615339](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9615339) |  |
| 60 | 9625906 | Tzini | Q117027920 | name, owner, call sign, build year | 4 | [search IMO 9625906](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9625906) |  |
| 61 | 9625920 | Seamaster | Q117027922 | name, owner, call sign, build year | 4 | [search IMO 9625920](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9625920) |  |
| 62 | 9632820 | Seasmile | Q117028074 | name, owner, call sign, build year | 4 | [search IMO 9632820](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9632820) |  |
| 63 | 9634646 | St. John | Q117028107 | name, owner, call sign, build year | 4 | [search IMO 9634646](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9634646) |  |
| 64 | 9667095 | Oceana | Q117028584 | name, owner, call sign, build year | 4 | [search IMO 9667095](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9667095) |  |
| 65 | 9669639 | Sunny Iris | Q117110156 | name, owner, call sign, build year | 4 | [search IMO 9669639](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9669639) |  |
| 66 | 9673185 | Shinseto | Q117110270 | name, owner, call sign, build year | 4 | [search IMO 9673185](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9673185) |  |
| 67 | 9675834 | MARTI CARIBS | Q117110350 | name, owner, call sign, build year | 4 | [search IMO 9675834](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9675834) |  |
| 68 | 9693953 | Heung A Akita | Q117110847 | name, owner, call sign, build year | 4 | [search IMO 9693953](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9693953) |  |
| 69 | 9698381 | Sunny Calla | Q117111018 | name, owner, call sign, build year | 4 | [search IMO 9698381](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9698381) |  |
| 70 | 9894648 | Maersk Narvik | Q110378764 | MMSI, owner, call sign, build year | 4 | [search IMO 9894648](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9894648) |  |
| 71 | 9326952 | TROUPER | Q83493381 | name, MMSI, owner | 3 | [search IMO 9326952](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9326952) |  |
| 72 | 9299525 | MSC Toronto VIII | Q84264451 | MMSI, owner, build year | 3 | [search IMO 9299525](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9299525) |  |
| 73 | 9329576 | Osaka Voyager | Q105764699 | name, owner, build year | 3 | [search IMO 9329576](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9329576) |  |
| 74 | 9334521 | Pontresina | Q105764899 | name, owner, build year | 3 | [search IMO 9334521](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9334521) |  |
| 75 | 9366512 | EA BREEZE | Q105766103 | name, owner, build year | 3 | [search IMO 9366512](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9366512) |  |
| 76 | 9405100 | TIGER GAUCHO | Q105767142 | name, owner, build year | 3 | [search IMO 9405100](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9405100) |  |
| 77 | 9407134 | SEASPAN EMERALD | Q52378348 | name, owner, build year | 3 | [search IMO 9407134](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9407134) |  |
| 78 | 9415985 | Al Yasra | Q86060079 | MMSI, owner, build year | 3 | [search IMO 9415985](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9415985) |  |
| 79 | 9450583 | Synergy Oakland | Q105767910 | name, owner, build year | 3 | [search IMO 9450583](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9450583) |  |
| 80 | 9507702 | Contship Era | Q105770228 | name, owner, build year | 3 | [search IMO 9507702](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9507702) |  |
| 81 | 9605279 | MSC Amalfi | Q84263723 | MMSI, owner, build year | 3 | [search IMO 9605279](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9605279) |  |
| 82 | 9619438 | MSC Albany | Q83639830 | MMSI, owner, build year | 3 | [search IMO 9619438](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9619438) |  |
| 83 | 9707522 | Pegasus Peta | Q104034882 | name, owner, build year | 3 | [search IMO 9707522](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9707522) |  |
| 84 | 9733820 | Box Endurance | Q104036045 | name, owner, build year | 3 | [search IMO 9733820](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9733820) |  |
| 85 | 9741982 | Glory Guangzhou | Q104097900 | name, owner, build year | 3 | [search IMO 9741982](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9741982) |  |
| 86 | 9742039 | Glory Guandong | Q104097902 | name, owner, build year | 3 | [search IMO 9742039](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9742039) |  |
| 87 | 9751755 | New Mingzhou 68 | Q104098386 | name, owner, build year | 3 | [search IMO 9751755](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9751755) |  |
| 88 | 9865984 | Green Earth | Q104380753 | name, owner, build year | 3 | [search IMO 9865984](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9865984) |  |
| 89 | 1031226 | MSC Licia X | Q142935814 | owner, call sign, build year | 3 | [search IMO 1031226](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=1031226) | 101.png |
| 90 | 9936513 | ZIM THAILAND | Q141256307 | MMSI, owner | 2 | [search IMO 9936513](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9936513) |  |
| 91 | 9249233 | Ever Pride | Q83632074 | owner, build year | 2 | [search IMO 9249233](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9249233) |  |
| 92 | 9260433 | GSL Effie | Q52353098 | owner, build year | 2 | [search IMO 9260433](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9260433) |  |
| 93 | 9260457 | GSL Alexandra | Q117024061 | owner, build year | 2 | [search IMO 9260457](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9260457) |  |
| 94 | 9295517 | EA Baru | Q83640973 | owner, build year | 2 | [search IMO 9295517](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9295517) | 99.png |
| 95 | 9324849 | NAVIOS AMARILLO | Q52375731 | owner, build year | 2 | [search IMO 9324849](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9324849) |  |
| 96 | 9324875 | Navios Indigo | Q52375742 | owner, build year | 2 | [search IMO 9324875](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9324875) |  |
| 97 | 9360984 | Admiral Mars | Q52377627 | owner, build year | 2 | [search IMO 9360984](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9360984) |  |
| 98 | 9231808 | ZIM Virginia | Q52350963 | owner | 1 | [search IMO 9231808](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9231808) |  |
| 99 | 9244922 | ZIM Vietnam | Q83488333 | owner | 1 | [search IMO 9244922](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9244922) |  |
| 100 | 9244934 | ZIM America | Q84260493 | owner | 1 | [search IMO 9244934](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9244934) |  |
| 101 | 9250971 | Savannah | Q117023857 | owner | 1 | [search IMO 9250971](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9250971) |  |
| 102 | 9290567 | Santa Loretta | Q6717715 | owner | 1 | [search IMO 9290567](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9290567) |  |
| 103 | 9395953 | ZIM Baltimore | Q84264551 | owner | 1 | [search IMO 9395953](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395953) |  |
| 104 | 9398400 | Ningbo | Q84264845 | owner | 1 | [search IMO 9398400](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398400) |  |
| 105 | 9398412 | San Diego | Q84264850 | owner | 1 | [search IMO 9398412](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398412) |  |
| 106 | 9398448 | Antwerp | Q84264842 | owner | 1 | [search IMO 9398448](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398448) |  |
| 107 | 9398462 | Tianjin | Q83632377 | owner | 1 | [search IMO 9398462](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398462) |  |
| 108 | 9403229 | JAMAICA | Q85981943 | owner | 1 | [search IMO 9403229](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9403229) |  |
| 109 | 9406180 | Vela | Q84262091 | owner | 1 | [search IMO 9406180](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9406180) |  |
| 110 | 9430789 | Vulpecula | Q83641665 | owner | 1 | [search IMO 9430789](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9430789) |  |
| 111 | 9431719 | ZIM Iberia | Q84261751 | owner | 1 | [search IMO 9431719](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9431719) | 119.png |
| 112 | 9440801 | ZIM Atlantic | Q52379110 | owner | 1 | [search IMO 9440801](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9440801) |  |
| 113 | 9440837 | ZIM Pacific | Q84262001 | owner | 1 | [search IMO 9440837](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9440837) |  |
| 114 | 9461506 | Charleston | Q105768286 | owner | 1 | [search IMO 9461506](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9461506) | 120.png |
| 115 | 9677026 | PANDA 006 | Q83631850 | owner | 1 | [search IMO 9677026](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9677026) |  |
| 116 | 9710220 | ZIM NORFOLK | Q84264112 | owner | 1 | [search IMO 9710220](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9710220) |  |
| 117 | 9710232 | ZIM XIAMEN | Q84264116 | owner | 1 | [search IMO 9710232](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9710232) |  |
| 118 | 9931094 | ZIM Sammy Ofer | Q143002991 | owner | 1 | [search IMO 9931094](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931094) |  |
| 119 | 9931109 | ZIM Mount Everest | Q143002992 | owner | 1 | [search IMO 9931109](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931109) |  |
| 120 | 9931111 | ZIM Mount Blanc | Q143002994 | owner | 1 | [search IMO 9931111](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931111) |  |
| 121 | 9931135 | ZIM Mount Rainier | Q143002997 | owner | 1 | [search IMO 9931135](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931135) |  |
| 122 | 9932490 | ZIM Mount Kilimanjaro | Q143002998 | owner | 1 | [search IMO 9932490](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932490) |  |
| 123 | 9932505 | ZIM Mount Olympus | Q143002999 | owner | 1 | [search IMO 9932505](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932505) |  |
| 124 | 9932517 | ZIM Mount Fuji | Q143003001 | owner | 1 | [search IMO 9932517](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932517) |  |
| 125 | 9932529 | ZIM Mount Elbrus | Q143003002 | owner | 1 | [search IMO 9932529](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932529) |  |
| 126 | 9932531 | ZIM Mount Vinson | Q143003004 | owner | 1 | [search IMO 9932531](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932531) |  |
| 127 | 9945485 | ZIM Canada | Q143003006 | owner | 1 | [search IMO 9945485](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9945485) | 125.png |
| 128 | 9954151 | Danube | Q143128037 | owner | 1 | [search IMO 9954151](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9954151) | 122.png |
| 129 | 9954163 | Ganges | Q143128038 | owner | 1 | [search IMO 9954163](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9954163) | 123.png |
| 130 | 9954175 | Nestos | Q138034855 | owner | 1 | [search IMO 9954175](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9954175) | 124.png |
| 131 | 9960497 | SPARROW | Q143414463 (item exists; flag Liberia, built 2023, dwt 62890 now on Wikidata) | owner | 1 | [search IMO 9960497](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960497) |  |
| 132 | 9960502 | ZIM Eagle | Q135904975 | owner | 1 | [search IMO 9960502](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960502) |  |
| 133 | 9960514 | ZIM Falcon | Q143128035 | owner | 1 | [search IMO 9960514](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960514) |  |
| 134 | 9960526 | Pelican I | Q141256447 | owner | 1 | [search IMO 9960526](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960526) |  |
| 135 | 9960538 | Seagull | Q141256448 | owner | 1 | [search IMO 9960538](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960538) |  |
| 136 | 9960540 | ZIM Albatross | Q135750600 | owner | 1 | [search IMO 9960540](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960540) |  |
| 137 | 9960552 | Condor | Q135905123 | owner | 1 | [search IMO 9960552](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960552) |  |
| 138 | 9960564 | Hawk I | Q141256450 | owner | 1 | [search IMO 9960564](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960564) |  |
| 139 | 9967952 | ZIM Amber | Q143002971 | owner | 1 | [search IMO 9967952](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967952) |  |
| 140 | 9967964 | ZIM Coral | Q143002975 | owner | 1 | [search IMO 9967964](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967964) |  |
| 141 | 9967976 | ZIM Emerald | Q143002979 | owner | 1 | [search IMO 9967976](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967976) |  |
| 142 | 9967988 | ZIM Opal | Q143002983 | owner | 1 | [search IMO 9967988](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967988) |  |
| 143 | 9967990 | ZIM Pearl | Q143002982 | owner | 1 | [search IMO 9967990](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967990) |  |
| 144 | 9968011 | Sapphire | Q143002959 | owner | 1 | [search IMO 9968011](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968011) |  |
| 145 | 9968023 | ZIM Topaz | Q143002985 | owner | 1 | [search IMO 9968023](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968023) |  |
| 146 | 9968047 | ZIM Diamond | Q143002988 | owner | 1 | [search IMO 9968047](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968047) |  |
| 147 | 9968059 | Jade I | Q143002950 | owner | 1 | [search IMO 9968059](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968059) |  |
| 148 | 9968061 | Jasper | Q143002955 | owner | 1 | [search IMO 9968061](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968061) |  |
| 149 | 9968073 | Moonstone | Q143002990 | owner | 1 | [search IMO 9968073](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968073) |  |
| 150 | 9968085 | ZIM Alexandrite | Q143002967 | owner | 1 | [search IMO 9968085](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968085) |  |
