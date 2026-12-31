# ZIM fleet review: ships that need information or a manual lookup

Updated 31 December 2026. This report lists only the ships that still have missing information or need a manual lookup. Earlier versions, with the full source notes, are in git history (commit `d47154e` and earlier).

Sources used: IACS vessels in class, DNV, US Coast Guard PSIX, ITU MARS, Bureau Veritas, Lloyd's Register, ABS, Korean Register, ClassNK, RINA, IMO GISIS (user upload), VesselFinder, EU MRV, Wikidata, and EconDB (user upload, used only to fill gaps and marked as a secondary source). Equasis needs a login, so user screenshots are used instead.

> **Status note (31 December):** Batch 95311 (203 commands: the combined GISIS lines and the MMSI and call sign differences) ran with no errors, and verify finds all 203 lines on Wikidata. Batches 95020, 95026 and 95027 ran earlier, and verify found every line on Wikidata. The report has six sections: open conflicts and decisions (1), ZIM operator calls (2), ships without an IMO (3), current status and IACS check (4), data pulls (5) and GISIS lookups (6). Sections that only recorded data now on Wikidata have been removed. Where the text says a line is "in the batch", "will follow" or "not yet", that was true before those batches ran.

## 1. Open conflicts and decisions

### 1a. Flags and names left for your decision

- **Same-month flags resolved.** GISIS lists flags most recent first. Where an older flag shares a start month with a newer one, the older flag is treated as a one-month period. This settles DP World Rotterdam, Eco Ponente, Eco Zephyr, Carmel I, Rotterdam Trader and Star Comet, and the other same-month ships in sections 1c and 2. The lines were in batch 95238, which has run.

Open point: PSIX gives the name ZIM BARCELONA for IMO 9280835, which is Four Star. GISIS gives FOUR STAR for the same IMO. No name was added from PSIX. Please confirm which name to use.

### 1d. Other conflicts in ship-db

- **Gross tonnage:** PSIX is the value we use for ZIM Australia and ZIM America. ZIM Australia is 9,978 in ship-db and 10,308 in PSIX; Wikidata already has 10,308, sourced to PSIX. ZIM America is 74,661 in ship-db and 74,656 in PSIX, EconDB and DNV; Wikidata already has 74,656, sourced to GISIS and DNV, and the batch adds PSIX as a second source.
- **Build year:** PSIX gives 1 year earlier for several ships, for example ZIM Savannah (2002 vs 2001) and ZIM Charleston (2011 vs 2010). ZIM Iberia has 0 in PSIX.
- **Owner:** 13 differ, mostly ship-db giving the charter or operating company, for example ZIM Baltimore (ship-db MS "Bonaire" vs DNV Peran Maritime) and ZIM San Diego (Flamingo Navigation vs Korean Register ZIM San Diego LP).
- **MMSI:** 33 differ. Most are the Hong Kong 477 MMSIs from 1b. The others are one-off spelling or history issues to check one by one.

### 1f. Next steps

1. Confirm the current flag and MMSI for the 21 ships formerly in section 1b (ship-db gives them Hong Kong flags and 477 MMSIs, but PSIX gives Singapore). 17 are in the section 6 GISIS list, which decides their flag. Sapphire, Jade, Jasper and Moonstone were not in that list before; they are now in section 6. Equasis is blocked, and ship-db cannot settle flags or MMSIs.
2. Settle the charter facts for the 11 operator conflicts from public sources, and check the owner-based ZIM operator lines against them.
3. Write second-source batch lines only for values that agree with an existing sourced statement, and new lines only for the gaps in item 5.
4. Clean up Wikidata after the merge from main. The nine value changes brought in by the merge were sourced and are accepted. Still open: ZIM Vietnam, Albatross, Coral and Diamond keep the old DNV values as second statements beside the PSIX values. The Mount Denali and Mount Vinson length of 360.0 m is PSIX's convention length (1181.10 ft), not overall length (1200.80 ft and 1201.00 ft); the old DNV 366.08 m is still there. Deadweight also differs from PSIX: Denali 160978 against 160900, Vinson 161070 against 161002, and Diamond 81593 against 81583.
5. Gaps from the ship-db field check (formerly section 1e): Wikidata has no owner (P127) for 202 of the 208 ships, checked live on 31 December, and the earlier count of 22 ship-db owners not yet written has not been rechecked. 43 of 81 names are checked, 38 are not, and many owners are single-ship companies, which the rules exclude. Wikidata has no MMSI (P587) for 10 ships, checked live on 31 December: 9415985, 9395109, 9799915, 9936513, 9419060, 9122332, 9144718, 9754795, 9389708 and 9398450. ITU or another source is needed. Builders are left out for ZIM USA, ZIM Canada and ZIM Sparrow, because no Wikidata yard item was found. ZIM Aries and ZIM Gemini both have deadweight 86,950, which may be copied between sister ships; the check asked for before their batch ran is not confirmed.
6. 31 of the 208 items have no official name (P1448), as checked live on 31 December. Their only source is a current name from ship-db (now usable) or a register, and for most of them neither is on hand.

## 2. ZIM operator calls

### 2a. Nine tracker ships still open

These came from a MarineVesselTraffic list of 44 ZIM ships, checked against PSIX, VesselFinder, EU MRV, DNV, Lloyd's Register and Wikidata. Four of the twelve are now resolved and are no longer listed here: ZIM Rotterdam and ZIM Haifa have ZIM as operator on Wikidata, ZIM Qingdao has ZIM as an ended operator (2006 to 2023), and GSL Valerie is in section 4a. The nine below still have no ZIM operator on Wikidata. VesselFinder deadweight values are leads only, since trackers are not references. Full check results are in the register section below.

| Ship | IMO | Finding | Missing fields |
|---|---|---|---|
| ZIM Shanghai | 9305570 | Probably ZIM in 2024 (MRV names it ZIM SHANGHAI); DNV names it SHANGHAI with manager Navilands; Wikidata says COSCO | operator (current) |
| ZIM Yantian | 9305582 | Probably ZIM in 2024 (MRV names it ZIM YANTIAN); DNV names it YANTIAN I with manager V.Ships Greece; Wikidata says COSCO | operator (current) |
| ZIM Monaco | 9389708 | Conflict: ZIM name only in a 2021 PSIX record; MRV names Danaos. DNV record matches (Continent Marine, Danaos, Samsung yard, 50775 dwt) | operator (item now exists, Q143390153) |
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
| 9936525 | ZIM Bangkok | Q143390178 | none | Regional Container Lines Pte. | Open. Item found by IMO search; no operator statement on Wikidata |
| 9389708 | ZIM Monaco | Q143390153 | none | Continent Marine Inc. | Open. Item found by IMO search; no operator statement on Wikidata |
| 9963217 | ZIM Aries | Q143390165 | none | Solt Holding Liberia 28 S.A. | Open. Item found by IMO search; no operator statement on Wikidata |
| 9973690 | ZIM Colorado | Q143390160 | none | MPC Container Ships ASA | Open. Item found by IMO search; no operator statement on Wikidata |
| 9973688 | ZIM Mackenzie | Q143390157 | none | MPC Container Ships ASA | Open. Item found by IMO search; no operator statement on Wikidata |
| 9963229 | ZIM Gemini | Q143390169 | none | Solt Holding Liberia 29 S.A. | Open. Item found by IMO search; no operator statement on Wikidata |
| 9963231 | ZIM Scorpio | Q143390175 | none | Solt Holding Liberia 30 S.A. | Open. Item found by IMO search; no operator statement on Wikidata |

## 3. Ships without an IMO

### 3b. EconDB ships without an IMO

EconDB lists 140 ships as operated by ZIM. 64 of them have IMOs and were checked against the registers. None shows a ZIM link, so none is added to ZIM's list; the 64 are not repeated here. The five ships below have no IMO and no IACS match. Tian En 7, Ze Yuan, Tuo Yuan and Newport Cypress 99 are treated as inland vessels without an IMO (per the user). Xin Ou 15 has no IMO (per the user); the user did not say it is inland. Zhong Hong 27 (9953171) and Yuan Da Shi Dai (9916056) have moved to section 4a.

| Ship | Call sign | MMSI | Type | Built | Result | Status |
|---|---|---|---|---|---|---|
| Tian En 7 | – | 413696280 | Container | 2011 | ITU MMSApp: MMSI 413696280 is confirmed, but the ITU record names it LIANGXIANG (GT 6967), with no IMO and no call sign. Name search returns nothing. The user says this is an inland vessel without an IMO. | Inland, no IMO (user) |
| Xin Ou 15 | BQAZ9 | 413376010 | Container | 2010 | Name search returns nothing. Per the user, this ship has no IMO; the user did not say whether it is inland. | No IMO (user), not stated as inland |
| Tuo Yuan | BQHF3 | 413696150 | Container | – | Name search returns nothing. Per the user, this MMSI is an inland vessel. | Inland, no IMO (user) |
| Ze Yuan | BQHF4 | 413697940 | Container | – | Name search gives FENG ZE YUAN, IMO 9336270, MMSI 477407600. That MMSI does not match, so the IMO is not used. | Inland, no IMO (user) |
| Newport Cypress 99 | – | 574400594 | Cargo | – | Name search gives NEWPORT CYPRESS 96, IMO 574404073, Vietnam. That MMSI does not match, so the IMO is not used. Per the user, this MMSI is an inland vessel with no IMO. | Inland, no IMO (user) |

## 4. Current status and IACS check

### 4a. Current status of every ship with an IMO

208 ships have a confirmed IMO: the 195 on the fleet list, GSL Valerie (9315874), and VALOR (9628154), STAR VOYAGER (9754795), GSL AFRICA (9473626), HELGOLAND TRADER (9266530), MAGELLAN STAR (9437115), HONOR GLORY (9172595), GREEN VIEW (9377145), JIA DE (9419060) and NEW CAMELLIA (9304497) and TAVRIYA 5 (8811651) formerly in section 3a, Zhong Hong 27 (9953171) and Yuan Da Shi Dai (9916056) formerly in section 3b. NEW CAMELLIA is a near-certain name match, not yet confirmed: VesselFinder gives it as a Japanese passenger/Ro-Ro cargo ship, not a container ship. Checked live on 31 December, after batches 95238 and 95246: 203 of the 208 had a Wikidata item. Batch 95281 created the other five (9122332 VINASHIN LINER 1, 9730866 Santa Marina, 9754795 STAR VOYAGER, 9953171 ZHONG HONG 27 and 9916056 YUAN DA SHI DAI), and all 54 of its lines are on Wikidata, so all 208 now have one item each. Batch 95292 then referenced 27 existing MMSIs to their ITU records and added 17 MMSIs from ITU, with ITU's update date as the retrieval date. Batch 95238 created nine of the items, listed in section 4a with the batch as their source.

Columns: **Registers with a record** are the sources that returned a record for the ship. **Searched, no record** are sources that were searched and returned nothing, so they need no repeat. **Missing** are Wikidata fields with no statement, checked live on 31 December; operator gaps for ZIM ships are the user's call. **In batch** are items created in an earlier batch (95020, 95238 or 95281). **Unreferenced** are the properties with at least one statement that has no reference, checked live on 31 December. **IACS** is the class and status from the IACS list (section 4d).

| IMO | Ship | Item | IACS | Registers with a record | Searched, no record | Missing, not in batch | In batch | Unreferenced |
|---|---|---|---|---|---|---|---|---|
| 9360984 | Admiral Mars | Q52377627 | BV (Delivered) | EU MRV, EconDB | PSIX, DNV, Lloyd's | owner, build year, operator | - | P8047, P2317, P587 |
| 1100637 | AGATE | Q143390151 | NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | owner, operator, length, builder | - | - |
| 9415985 | Al Yasra | Q86060079 | KR (Delivered) | KR | PSIX, DNV | MMSI, owner, build year, operator, builder | - | P458, P1093, P2317, P2043, P4519, P1448 |
| 9324849 | ANL Windarra | Q52375731 | NKK (Delivered), NV | PSIX, DNV, EconDB | Lloyd's | owner, build year, operator | - | P8047, P2317, P2043, P176, P587, P1448 |
| 9398448 | Antwerp | Q84264842 | KR (Reassigned) | PSIX, ITU, KR, ship-db | DNV, Lloyd's | owner | - | - |
| 9968097 | Aquamarine | Q143002963 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9395109 | AS Fabiana | Q83641594 | ABS (Delivered) | PSIX, EU MRV, ABS | DNV | name, MMSI, owner, build year, builder, deadweight | - | P8047, P2043, P137 |
| 9395020 | As Felicia | Q84261074 | ABS (Delivered) | PSIX, EconDB, ABS, ITU | DNV, Lloyd's | name, owner, build year, builder | - | P458, P8047, P1093, P2317, P2043, P4519, P137 |
| 9395111 | As Fiorella | Q84261081 | ABS (Delivered) | PSIX, EU MRV, EconDB, ABS, ITU | DNV, Lloyd's | name, owner, build year, builder | - | P458, P8047, P1093, P2317, P2043, P4519, P137 |
| 9366457 | MEDKON PERLA | Q84260167 | BV (Delivered), NV (Withdrawn) | PSIX, EU MRV, EconDB, GISIS | DNV, Lloyd's | owner, operator, builder | - | P458, P8047, P1093, P2317, P2043 |
| 9414137 | Atlantic South | Q84259982 | NV | DNV, GISIS | PSIX | owner, operator, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9453365 | SPYROS V | Q83647897 | RINA (Delivered), NV (Withdrawn) | PSIX, EU MRV, EconDB, GISIS | DNV, Lloyd's | flag, owner, operator, deadweight | - | P2317, P176 |
| 9395927 | Bermuda | Q84264552 | NV (Delivered), NV (Delivered) | PSIX, ITU, DNV, ship-db, GISIS | - | owner, operator | - | P458, P2317, P176 |
| 9733820 | Box Endurance | Q104036045 | LRS (Delivered), LRS (Delivered) | PSIX, Lloyd's, EconDB, ITU | DNV | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9216987 | Buenos Aires Express | Q84595025 | RINA (Delivered), RINA (Delivered) | PSIX, EconDB, GISIS | DNV, Lloyd's | flag, owner, operator, deadweight | - | P458, P1093, P2317, P2043, P176 |
| 9664275 | CONTSHIP ART | Q83637952 | LRS (Withdrawn), RINA (Delivered) | PSIX, EconDB, GISIS | DNV, Lloyd's | owner, operator, deadweight | - | P8047, P1093, P2317, P2043, P176 |
| 9461506 | Charleston | Q105768286 | BV (Delivered), BV (Delivered) | PSIX, ITU, BV, ship-db, GISIS | DNV | owner | - | - |
| 9960552 | Condor | Q135905123 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9507702 | Contship Era | Q105770228 | BV (Withdrawn), RINA (Delivered) | EU MRV, EconDB | PSIX, DNV, Lloyd's | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519, P587 |
| 9450375 | C HAMBURG | Q84262195 | NV (Delivered), NV (Delivered) | PSIX, DNV, EU MRV, EconDB, GISIS | Lloyd's | owner | - | P458, P8047, P1093, P2317, P2043, P176, P4519, P137 |
| 9799915 | Crystal Arrow | Q84257974 | ABS (Delivered) | PSIX, EconDB, ABS | DNV, Lloyd's | name, MMSI, owner, build year, operator, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9307229 | PUSAN C | Q83631896 | LRS (Delivered), LRS (Delivered) | PSIX, Lloyd's, EU MRV, EconDB, GISIS | DNV | owner, operator, deadweight | - | P8047, P176 |
| 9954151 | Danube | Q143128037 | NV (Delivered) | PSIX, ITU, DNV, ship-db, GISIS | - | owner | - | - |
| 9615339 | Dongjin Venus | Q117116284 | KR (Delivered), KR (Delivered) | KR, ITU | PSIX, DNV | name, owner, call sign, build year, operator, builder | - | P458, P8047 |
| 1037218 | DP WORLD ROTTERDAM | Q141302372 | ABS (Delivered) | PSIX, GISIS, ABS | DNV | owner, call sign, operator, builder, deadweight | - | P458, P2043 |
| 9295517 | EA Baru | Q83640973 | NV (Reinstated), NV (Reinstated) | PSIX, DNV, EU MRV, GISIS | - | owner, operator, deadweight | - | P2317, P176 |
| 1020629 | ECO BORA | Q143411605 | ABS (Delivered) | PSIX, GISIS, ABS | DNV | owner, call sign, operator, length, builder, deadweight | created in 95020 | - |
| 9985966 | ECO PONENTE | Q132151531 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | owner, call sign, operator, deadweight | - | P458, P1093, P2043, P176 |
| 9959541 | ECO UMANDE | Q131937292 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | owner, call sign, operator, builder, deadweight | - | P458, P1093, P2043 |
| 9985978 | ECO ZEPHYR | Q132133351 | NV (Delivered) | DNV, EU MRV, GISIS | PSIX | owner, call sign, operator, builder, deadweight | - | P458, P2043, P571 |
| 9127538 | Egy Future | Q84265715 | NV (Reinstated) | PSIX, DNV, GISIS | - | owner, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9968918 | ELBTOWER | Q143390198 | ABS (Delivered) | PSIX, EU MRV, ABS, GISIS | DNV | owner, operator, length, builder, deadweight | - | - |
| 9200706 | ESL Mundra | Q52349107 | NV (Reinstated), NV (Reinstated) | ship-db, GISIS | Lloyd's | owner | - | P176, P1448 |
| 9293818 | CONTI CONQUEST | Q83602958 | NV, NV | PSIX, DNV, ITU, GISIS | - | flag, owner, deadweight | - | P176, P137 |
| 9249233 | Ever Pride | Q83632074 | NKK (Delivered) | EU MRV | PSIX, DNV | owner, build year, builder, deadweight | - | P1093 |
| 9280835 | Four Star | Q52354063 | not in IACS | PSIX, ship-db, GISIS | ITU, DNV, Lloyd's | operator | - | - |
| 9403839 | Gan-Sea | Q83571906 | BV (Delivered) | PSIX, EconDB, GISIS | DNV, Lloyd's | owner, operator, builder | - | P458 |
| 9954163 | Ganges | Q143128038 | NV (Delivered) | PSIX, ITU, DNV, ship-db, GISIS | - | owner | - | - |
| 1100649 | GARNET | Q143390152 | NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | owner, operator, length, builder | - | - |
| 9742039 | Glory Guandong | Q104097902 | NKK (Delivered) | ITU | PSIX, DNV | name, owner, build year, operator, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9741982 | Glory Guangzhou | Q104097900 | NKK (Delivered), NKK (Delivered) | EconDB, ITU | PSIX, DNV, Lloyd's | name, owner, build year, operator, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9865984 | Green Earth | Q104380753 | NKK (Delivered), NKK (Delivered) | EconDB, ITU | PSIX, DNV, Lloyd's | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9377145 | GREEN VIEW | Q84261347 | ABS (Delivered) | ITU | - | name, owner, build year | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9473626 | GSL AFRICA | Q105768848 | NKK (Delivered), NKK (Delivered) | ITU | - | name, owner, build year, operator, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9260457 | GSL Alexandra | Q117024061 | RINA | PSIX, EconDB | DNV, Lloyd's | build year | - | P458, P176, P1448 |
| 9260433 | GSL Effie | Q52353098 | RINA (Delivered) | PSIX | DNV | build year, deadweight | - | P458, P1093, P2043, P176, P1448 |
| 9315874 | GSL VALERIE | Q105333908 | NV, NV | VesselFinder, batch 94920 | - | owner, build year | - | P176, P4519 |
| 9967043 | HAIAN ALFA | Q143457564 | ABS (Delivered) | EconDB, ABS, GISIS | PSIX, DNV, Lloyd's | owner, operator, length, builder, deadweight | created in 95238 | - |
| 1056020 | Hansung Weihai | Q143390230 | KR (Delivered) | PSIX, GISIS, KR | DNV | owner, call sign, operator, length, builder, deadweight | - | - |
| 9117820 | Harbour Ruby | Q117081859 | KR (Delivered), KR (Delivered) | KR | PSIX, DNV | name, owner, call sign, build year, operator | - | P458, P8047, P587 |
| 9960564 | Hawk I | Q141256450 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9138252 | He Jin | Q117011982 | CCS (Delivered) | PSIX, EconDB, ITU, GISIS | DNV, Lloyd's | owner, operator | - | P458, P8047, P176 |
| 9266530 | HELGOLAND TRADER | Q84260548 | NKK (Delivered) | ITU | - | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9255751 | Hermann Schepers | Q113520593 | PRS (Delivered) | EU MRV, GISIS | PSIX, DNV | owner, call sign, operator, deadweight | - | P458, P2043, P176 |
| 9693953 | Heung A Akita | Q117110847 | KR (Delivered), KR (Delivered) | KR, ITU | PSIX, DNV | name, owner, call sign, build year, operator, builder | - | P458, P8047 |
| 9172595 | HONOR GLORY | Q52346170 | KR (Delivered) | - | - | name, owner, build year, operator, builder, deadweight | - | P458, P8047, P1093, P2317, P2043, P587 |
| 9405100 | Iberian Express | Q105767142 | KR (Delivered) | PSIX, EconDB, KR | DNV, Lloyd's | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519, P587 |
| 9138367 | VINAFCO 26 | Q117082180 | not in IACS | EconDB, GISIS | PSIX, DNV, Lloyd's | owner, operator | - | P458, P8047, P176 |
| 9783655 | IMO 9783655 | Q89893388 | LRS (Delivered) | PSIX, Lloyd's, EU MRV, EconDB, GISIS | DNV | owner, operator, length, deadweight | - | P458, P2317, P176 |
| 9936513 | IMO 9936513 | Q141256307 | NKK (Delivered) | PSIX, ship-db | ITU, DNV | MMSI, owner, operator | - | P458 |
| 9968059 | Jade I | Q143002950 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9477359 | MARTI CLOUD | Q84261988 | LRS (Delivered), LRS (Delivered), NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | owner, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9968061 | Jasper | Q143002955 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9419060 | JIA DE | Q85986651 | CCS (Delivered) | - | - | MMSI, owner, build year, operator, builder | - | P458, P1093, P2317, P2043, P4519, P1448 |
| 9923968 | KANWAY FORTUNE | Q143390202 | NKK (Delivered) | EconDB, GISIS | PSIX, DNV, Lloyd's | owner, operator, length, builder | - | - |
| 9389693 | Kingston | Q85978601 | NV | ship-db, GISIS, ITU | Lloyd's | owner | - | P458, P1093, P2317, P2043, P176, P4519 |
| 9326952 | TROUPER | Q83493381 | NV, NV | PSIX, DNV, EU MRV, GISIS | - | owner, operator | - | P458, P8047, P1093, P2043, P176, P4519 |
| 7801855 | Madeleine I | Q143411608 | not in IACS | EconDB, GISIS | PSIX, DNV, Lloyd's | owner, call sign, operator, length, builder, deadweight | created in 95020 | - |
| 9894648 | Maersk Narvik | Q110378764 | NKK (Delivered), NKK (Delivered) | ITU, GISIS | PSIX, DNV | owner, length, builder, deadweight | - | P458, P8047, P1093 |
| 9894686 | Maersk Noresund | Q142911512 | NKK (Delivered), NKK (Delivered) | none | PSIX, DNV | build year, deadweight | - | - |
| 9840726 | Maersk Songkhla | Q104379753 | NKK (Delivered) | ITU | PSIX, DNV | build year, builder | - | P458, P1093, P2317, P2043, P4519 |
| 9437115 | MAGELLAN STAR | Q65963092 | ABS (Withdrawn), RINA (Delivered) | - | - | owner, build year, builder, deadweight | - | P458, P8047, P1093, P2317, P2043, P587, P1448, P137 |
| 9710232 | Maira XL | Q84264116 | RINA (Delivered), RINA (Delivered), NV (Withdrawn) | PSIX, ITU, ship-db | DNV | owner, operator | - | P458, P2317, P2043, P176, P4519 |
| 9932933 | MARLA TIGER | Q143390190 | ABS (Delivered) | PSIX, EU MRV, EconDB, ABS, GISIS | DNV, Lloyd's | owner, operator, length, builder, deadweight | - | - |
| 9634684 | OCEANA | Q84263755 | NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | owner, operator, builder | - | P458, P8047, P1093, P2043, P4519 |
| 9401075 | Melina | Q84259696 | RINA (Delivered) | PSIX, EU MRV, EconDB, ITU, GISIS | DNV, Lloyd's | owner, operator | - | P458, P8047, P1093, P2043, P176, P4519 |
| 9954187 | Mississippi | Q143390194 | NV (Delivered) | PSIX, ITU, DNV, GISIS | - | owner, operator, length, builder, deadweight | - | - |
| 9407134 | SEASPAN EMERALD | Q52378348 | NV | PSIX, DNV, EU MRV, EconDB, GISIS | Lloyd's | owner, operator | - | P458, P1093, P2317, P2043, P176, P587 |
| 9968073 | Moonstone | Q143002990 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9619438 | MSC Albany | Q83639830 | LRS (Withdrawn), RINA | PSIX, EU MRV, ITU | DNV, Lloyd's | owner, build year, operator, deadweight | - | P176 |
| 9605279 | MSC Amalfi | Q84263723 | NV (Delivered) | PSIX, DNV, EU MRV, ITU | - | owner, build year, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 1031226 | MSC Licia X | Q142935814 | LRS (Delivered) | PSIX, GISIS | DNV | owner, length, builder, deadweight | - | - |
| 9189354 | MSC Matera VI | Q52347133 | BV (Delivered), BV (Delivered) | ship-db, GISIS | Lloyd's | owner | - | P2317, P2043, P176, P587, P1448 |
| 9299525 | MSC Toronto VIII | Q84264451 | NV, NV | PSIX, DNV, EU MRV, GISIS | - | owner | - | P458, P1093, P2317, P2043, P176, P4519 |
| 9974230 | MTT BANGKOK | Q143457571 | BV (Withdrawn), NKK (Delivered) | EconDB, GISIS | PSIX, DNV, Lloyd's | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9528419 | MV Jindal Kamakshi | Q20894598 | BV (Delivered) | GISIS | PSIX, DNV | owner, call sign, operator, length, builder, deadweight | - | P458 |
| 9324875 | Navios Indigo | Q52375742 | NV | PSIX, DNV, EU MRV, EconDB, ITU | Lloyd's | owner, build year, operator | - | P8047, P2317, P176, P1448 |
| 9308003 | Navios Summer | Q84260925 | NV (Reinstated), NV (Reinstated) | PSIX, DNV, ITU, GISIS | - | owner, operator | - | P458, P8047, P1093, P2043, P176, P4519 |
| 9954175 | Nestos | Q138034855 | NV (Delivered) | PSIX, ITU, DNV, ship-db, GISIS | - | owner, operator | - | P458, P2317 |
| 9304497 | NEW CAMELLIA | Q24866958 | not in IACS | ITU | - | name, owner, build year, operator | - | P8047, P1093, P2317, P2043 |
| 9751755 | New Mingzhou 68 | Q104098386 | CCS (Delivered) | EconDB, ITU | PSIX, DNV, Lloyd's | name, owner, build year, operator, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9398400 | Ningbo | Q84264845 | ABS (Delivered), KR (Withdrawn) | PSIX, ITU, ship-db, ABS | DNV, KR | owner | - | P176 |
| 9744685 | TIGER PLATA | Q84264263 | NV (Delivered), NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | owner, operator, builder | - | P458, P8047, P1093, P2317, P2043, P4519 |
| 9667095 | Oceana | Q117028584 | BV (Delivered) | PSIX, EconDB, GISIS | DNV, Lloyd's | owner, operator, builder | - | P458, P8047, P587 |
| 9827334 | OLEANDER | Q143390155 | NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | owner, operator, length, builder | - | - |
| 9329576 | Osaka Voyager | Q105764699 | KR (Delivered), KR (Delivered) | KR, ITU | PSIX, DNV | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9177624 | Pacific Fighter | Q83641450 | not in IACS | PSIX, EconDB, GISIS | DNV, Lloyd's | owner, operator, deadweight | - | P1093, P2317, P176 |
| 9154828 | Pacific Grace | Q117114085 | NKK (Delivered) | EconDB, ITU, GISIS | PSIX, DNV, Lloyd's | name, owner, call sign, build year, operator, builder | - | P458, P8047 |
| 9980708 | PEGASUS GLORY | Q143457576 | KR (Delivered) | KR, GISIS | PSIX, DNV | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9707522 | Pegasus Peta | Q104034882 | KR (Delivered) | KR | PSIX, DNV | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P4519, P587 |
| 9960526 | Pelican I | Q141256447 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9122332 | VINASHIN LINER 1 | Q143465340 | not in IACS | PSIX, EconDB, GISIS | DNV, Lloyd's | MMSI, owner, call sign, build year, operator | - | - |
| 9334521 | Pontresina | Q105764899 | ABS (Delivered) | PSIX, EconDB, ABS, ITU | DNV, Lloyd's | name, owner, build year, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9481520 | Porto | Q84262208 | NV (Delivered), NV (Delivered) | PSIX, DNV, EconDB, ITU, GISIS | Lloyd's | owner, operator | - | P458, P8047, P1093, P2043, P176, P4519 |
| 9164603 | POS YOKOHAMA | Q143457544 | KR (Delivered) | KR, GISIS | PSIX, DNV | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9158745 | HONOR OCEAN | Q117082422 | NKK (Delivered) | GISIS | PSIX, DNV | name, owner, call sign, build year, operator, builder | - | P458, P8047, P587 |
| 9144718 | JONA SOPHIE | Q83642582 | NV (Reinstated) | DNV, EU MRV, EconDB, GISIS | PSIX, Lloyd's | name, MMSI, owner, build year, operator, deadweight | - | P8047, P2317, P2043, P176 |
| 9398412 | San Diego | Q84264850 | KR (Delivered), KR (Delivered) | PSIX, ITU, KR, ship-db | DNV | owner | - | - |
| 9290555 | Santa Linea | Q6717719 | NV, NV | ship-db, GISIS | Lloyd's | owner | - | P2317, P2043, P176, P137 |
| 9290567 | Santa Loretta | Q6717715 | NV, NV | ship-db | Lloyd's | owner | - | P137 |
| 9730866 | Santa Marina | Q143465332 | ABS (Delivered) | EconDB, ABS, GISIS | PSIX, DNV, Lloyd's | owner, operator | - | - |
| 9968011 | Sapphire | Q143002959 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9250971 | Savannah | Q117023857 | NKK (Delivered) | PSIX, ITU, ship-db | DNV | owner | - | P458, P176 |
| 9383297 | Seaboard Ranger | Q84261876 | NV (Delivered) | PSIX, DNV, EconDB, ITU, GISIS | Lloyd's | owner, operator | - | P458, P8047, P1093, P2043, P176, P4519 |
| 9014030 | Seaboard Sun | Q117079710 | RINA, RINA | PSIX, ITU, GISIS | DNV | owner, operator | - | P458, P8047, P176 |
| 9960538 | Seagull | Q141256448 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9625920 | Seamaster | Q117027922 | BV (Delivered) | PSIX, EU MRV, EconDB, ITU, GISIS | DNV, Lloyd's | owner, operator, builder | - | P458, P8047 |
| 9632820 | Seasmile | Q117028074 | LRS (Delivered) | PSIX, Lloyd's, EU MRV, EconDB, ITU, GISIS | DNV | owner, operator | - | P458, P8047, P176 |
| 9227027 | Seaspan Dalian | Q107070006 | NV | PSIX, DNV, EU MRV, GISIS | - | owner, operator, deadweight | - | P458, P2317, P176 |
| 9227039 | FELIXSTOWE | Q117023063 | NV | PSIX, DNV, EU MRV, EconDB, GISIS | Lloyd's | name, owner, call sign, build year, operator, builder | - | P458, P8047, P587 |
| 9437385 | LONCOMILLA | Q84262112 | RINA (Delivered) | PSIX, EconDB, GISIS | DNV, Lloyd's | owner, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9305570 | Shanghai | Q1024166 | NV, NV | ship-db, GISIS, ITU | Lloyd's | owner | - | P1093 |
| 9322322 | Shekou Star | Q83488955 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, operator | - | P458, P2317, P2043, P176 |
| 9461491 | Shenzhen | Q83632016 | BV (Delivered), BV (Delivered) | PSIX, ITU, BV, ship-db, GISIS | DNV | owner | - | - |
| 9673185 | Shinseto | Q117110270 | not in IACS | EconDB, ITU, GISIS | PSIX, DNV, Lloyd's | owner, operator | - | P458, P8047, P176 |
| 9209908 | Sinokor Niigata | Q117083040 | KR (Delivered), KR (Delivered) | KR, ITU | PSIX, DNV | name, owner, call sign, build year, operator | - | P458, P8047, P176 |
| 9366512 | Spirit Of Dubai | Q105766103 | ABS (Delivered) | PSIX, EU MRV, EconDB, ABS, ITU | DNV, Lloyd's | name, owner, build year, builder | - | P458, P8047, P1093, P2317, P2043 |
| 9634646 | St. John | Q117028107 | BV (Delivered) | PSIX, EU MRV, EconDB, ITU, GISIS | DNV, Lloyd's | owner, operator, builder | - | P458, P8047 |
| 9242596 | Star Comet | Q83488881 | RINA (Delivered) | PSIX, EU MRV, GISIS | DNV | owner, operator, deadweight | - | P458, P2317, P176 |
| 9754795 | STAR VOYAGER | Q143465343 | KR (Delivered), KR (Delivered) | KR | - | MMSI, owner, operator | - | - |
| 9698381 | Sunny Calla | Q117111018 | ABS (Withdrawn), KR (Delivered), NKK (Withdrawn) | EconDB, KR | PSIX, DNV, Lloyd's, ClassNK, ABS | name, owner, call sign, build year, operator, builder | - | P458, P8047, P587 |
| 9669639 | ITX HIGO | Q117110156 | KR (Withdrawn), NKK (Delivered) | ITU, GISIS | PSIX, DNV, KR | owner, operator, builder | - | P458, P8047 |
| 9450583 | Synergy Oakland | Q105767910 | NV | PSIX, DNV, EconDB, ITU, GISIS | Lloyd's | owner, operator, builder | - | P458, P8047, P1093, P2043, P4519 |
| 9196840 | Tampa I | Q83488297 | LRS (Delivered), LRS (Delivered) | Lloyd's, ship-db, GISIS, ITU | - | owner | - | P458, P1093, P2043, P176 |
| 9675834 | MARTI CARIBS | Q117110350 | LRS (Delivered), LRS (Delivered) | PSIX, DNV, Lloyd's, EconDB, GISIS | - | owner, operator, builder | - | P458, P8047, P587 |
| 8811651 | TAVRIYA 5 | Q117073381 | not in IACS | - | - | name, owner, call sign, build year, operator | - | P458, P8047, P176, P587 |
| 9398462 | Tianjin | Q83632377 | ABS (Delivered), KR (Withdrawn), KR (Withdrawn) | PSIX, ITU, ship-db | DNV, KR | owner | - | P176 |
| 9218650 | Torrance | Q83489284 | RINA (Delivered), RINA (Delivered) | ship-db, GISIS, ITU | Lloyd's | flag, owner, call sign | - | P176 |
| 9968114 | TOYAMA TRADER | Q143457567 | KR (Delivered) | KR, GISIS | PSIX, DNV | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9039028 | Tropic Tide | Q117080063 | BV | PSIX, EconDB, GISIS | DNV, Lloyd's | owner, operator, builder | - | P458, P8047, P587 |
| 9625906 | Tzini | Q117027920 | BV (Delivered) | PSIX, EU MRV, EconDB, ITU, GISIS | DNV, Lloyd's | owner, operator, builder | - | P458, P8047 |
| 9710220 | UASC Al Khor | Q84264112 | RINA (Delivered), RINA (Delivered), NV (Withdrawn), NV (Withdrawn) | PSIX, ITU, ship-db | DNV | owner, operator | - | P458, P2317, P176, P4519 |
| 9628154 | VALOR | Q84263785 | NV (Delivered) | DNV, ITU | - | owner, build year | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 9322334 | Vancouver Star (ex ZIM Vancouver) | Q143411610 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, call sign, operator, length | created in 95020 | - |
| 9629407 | ITX EHIME | Q84253835 | NKK (Delivered) | GISIS | PSIX, DNV | owner, operator, builder | - | P458, P8047, P1093, P2043, P4519 |
| 9406180 | Vela | Q84262091 | NV (Delivered) | PSIX, ITU, DNV | - | owner, builder | - | - |
| 9297606 | Visitor | Q84260697 | NV | PSIX, DNV, EU MRV, ITU, GISIS | - | owner | - | P458, P8047, P1093, P2043, P176, P4519, P137 |
| 9329590 | VOSTOCHNY VOYAGER | Q143457548 | KR (Delivered), KR (Delivered) | KR, GISIS | PSIX, DNV | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9430789 | Vulpecula | Q83641665 | NV (Delivered), NV (Delivered) | PSIX, ITU, DNV | - | owner, builder | - | - |
| 9509803 | Warnow Boatswain | Q84262132 | NV (Delivered) | PSIX, DNV, EconDB, GISIS | Lloyd's | owner, operator, builder | - | P458, P1093, P2317, P2043, P4519 |
| 9629419 | X-Press Moy | Q84253837 | NV (Delivered) | PSIX, DNV, GISIS | - | owner, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519 |
| 1132290 | Xian Feng Ju He | Q143411607 | not in IACS | PSIX, EconDB, GISIS | DNV, Lloyd's | owner, operator, length, builder, deadweight | created in 95020 | - |
| 9941104 | XIN AN | Q143457559 | CCS (Delivered) | EconDB, GISIS | PSIX, DNV, Lloyd's | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9305582 | Yantian I | Q52375137 | NV, NV | ship-db, GISIS | Lloyd's | owner | - | P2317, P176, P587 |
| 9322346 | Yokohama Star | Q105764479 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner | - | P458, P2317, P2043, P587 |
| 9916056 | Yuan Da Shi Dai | Q143465339 | not in IACS | VesselFinder, GISIS | PSIX, EU MRV, DNV, Lloyd's | owner, call sign, operator | - | - |
| 9938949 | ZHONG GU LAN ZHOU | Q143457552 | CCS (Delivered) | EconDB, GISIS | PSIX, DNV, Lloyd's | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9938951 | ZHONG GU XI AN | Q143457556 | CCS (Delivered) | EconDB, GISIS | PSIX, DNV, Lloyd's | owner, operator, length, builder, deadweight | created in 95238 | - |
| 9953171 | Zhong Hong 27 | Q143465335 | not in IACS | GISIS | PSIX, EU MRV, DNV, Lloyd's | owner, operator | - | - |
| 9677026 | ZIM Alabama | Q83631850 | ABS (Delivered) | PSIX, ITU, ship-db | DNV | owner, operator | - | P2317, P176 |
| 9960540 | ZIM Albatross | Q135750600 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9968085 | ZIM Alexandrite | Q143002967 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9967952 | ZIM Amber | Q143002971 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9244934 | ZIM America | Q84260493 | NV | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9963217 | ZIM Aries | Q143390165 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, operator, length | - | - |
| 9464716 | ZIM Asia | Q84257824 | LRS (Delivered), LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner | - | P176 |
| 9440801 | ZIM Atlantic | Q52379110 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | P176, P1448 |
| 9366445 | ZIM Australia | Q83637752 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner | - | - |
| 9395953 | ZIM Baltimore | Q84264551 | NV (Delivered), NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9936525 | ZIM Bangkok | Q143390178 | NKK (Delivered) | PSIX, ship-db, GISIS | ITU, DNV | owner, operator, length | - | - |
| 9945485 | ZIM Canada | Q143003006 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, builder | - | - |
| 9389382 | ZIM China | Q84258118 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | - | - | - |
| 9973690 | ZIM COLORADO | Q143390160 | NV (Delivered) | PSIX, DNV, EconDB, ship-db, GISIS | Lloyd's | owner, operator, length | - | - |
| 9967964 | ZIM Coral | Q143002975 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9968047 | ZIM Diamond | Q143002988 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9960502 | ZIM Eagle | Q135904975 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9967976 | ZIM Emerald | Q143002979 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9960514 | ZIM Falcon | Q143128035 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner | - | - |
| 9963229 | ZIM Gemini | Q143390169 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, operator, length | - | - |
| 9431719 | ZIM Iberia | Q84261751 | NV | PSIX, ITU, DNV, ship-db, GISIS | - | owner | - | P176 |
| 9403229 | ZIM Luanda | Q85981943 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner, operator | - | P458, P2317, P2043, P176, P4519, P1448 |
| 9973688 | ZIM MACKENZIE | Q143390157 | NV (Delivered) | PSIX, DNV, EconDB, ship-db, GISIS | Lloyd's | owner, operator, length | - | - |
| 9389708 | ZIM MONACO | Q143390153 | NV | ship-db, GISIS | Lloyd's | name, flag, MMSI, owner, call sign, operator, length | - | - |
| 9931111 | ZIM Mount Blanc | Q143002994 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9931123 | ZIM Mount Denali | Q143002995 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9932529 | ZIM Mount Elbrus | Q143003002 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9931109 | ZIM Mount Everest | Q143002992 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932517 | ZIM Mount Fuji | Q143003001 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932490 | ZIM Mount Kilimanjaro | Q143002998 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932505 | ZIM Mount Olympus | Q143002999 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9931135 | ZIM Mount Rainier | Q143002997 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9932531 | ZIM Mount Vinson | Q143003004 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9366471 | ZIM New Zealand | Q105766101 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner | - | - |
| 9967988 | ZIM Opal | Q143002983 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9440837 | ZIM Pacific | Q84262001 | NV (Reinstated) | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9967990 | ZIM Pearl | Q143002982 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9318163 | Zim Qingdao | Q105764351 | LRS (Delivered), LRS (Delivered) | Lloyd's, ship-db, GISIS | - | owner, operator | - | P458, P8047, P1093, P2317, P2043, P176, P4519, P587 |
| 9398450 | Zim Rotterdam | Q83592471 | KR (Delivered), KR (Delivered) | ship-db, GISIS, KR | Lloyd's | MMSI, owner | - | P8047, P176 |
| 9968009 | ZIM Ruby | Q143002984 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9931094 | ZIM Sammy Ofer | Q143002991 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9963231 | ZIM Scorpio | Q143390175 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, operator, length | - | - |
| 9960497 | ZIM Sparrow | Q143414463 | NV (Delivered) | PSIX, ITU, DNV, ship-db | - | owner, builder | - | - |
| 9968035 | ZIM Spinel | Q143002987 | NV (Delivered) | PSIX, DNV, ship-db, GISIS | ITU | owner | - | - |
| 9968023 | ZIM Topaz | Q143002985 | NV (Delivered) | PSIX, DNV, ship-db | ITU | owner | - | - |
| 9945473 | ZIM USA | Q143003005 | LRS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner, builder | - | - |
| 9244922 | ZIM Vietnam | Q83488333 | NV | PSIX, ITU, DNV, ship-db | - | owner | - | P176 |
| 9231808 | ZIM Virginia | Q52350963 | ABS (Delivered) | PSIX, ship-db | ITU, DNV | owner | - | P458, P587 |
| 9699115 | ZIM Wilmington | Q143390186 | ABS (Delivered) | PSIX, ITU, ship-db, GISIS | DNV | owner | - | - |

### 4b. Unreferenced statements by property

Still unreferenced on Wikidata, and why:

| Property | Unreferenced | Matched by register data | Why not added |
|---|---|---|---|
| Flag (P8047) | 70 | 4 | Most items have no register record; flag periods need dates the registers don't give |
| Gross tonnage (P1093) | 57 | 6 | Most items have no PSIX, Korean Register or DNV record |
| Builder (P176) | 71 | 0 | Shipyard names need matching to shipyard items, which aren't mapped |
| IMO (P458) | 92 | 0 | No register record for most items; ship-db covers only the ZIM ships already done in section 1b |
| Length (P2043) | 65 | 2 | As for gross tonnage |
| Deadweight (P4519) | 45 | 3 | As for gross tonnage |
| MMSI (P587) | 21 | 44 (batch 95292: 27 references to ITU, 17 new MMSIs from ITU) | 21 remain (checked live on 31 December; before that, 16 ships had no ITU record for their MMSI and 6 had an ITU name that differs from the report) (see reports/itu_mmsi_lookup.csv). The 44 use ITU's update date as the retrieval date |
| Call sign (P2317) | 61 | - | Not counted before. Batch 95311 added GISIS call signs where they differ from Wikidata, with their own references |
| Build date (P571) | 1 | - | Not counted before |
| Official name (P1448) | 11 | 0 | Register names don't match the official names on the items |
| Operator (P137) | 9 | 0 | Operators are the user's call (ZIM rules) |
| Owner (P127) | not counted | 0 | Owners are mostly single-ship companies, which the skill says not to add |

### 4d. IACS check

All 208 ships with a confirmed IMO were checked against the IACS list (Equasis export, 17 December 2026). 197 are in the list with one or more class rows; 11 are not. Classes: NV 93, LRS 22, ABS 20, KR 22, NKK 20, BV 14, RINA 15, CCS 6, PRS 1. 58 ships have more than one class row (the full result is in the IACS column of section 4a).

| IMO | Ship | Result | Next step |
|---|---|---|---|
| 1132290 | - | Not in IACS list | Class and status: a class register or GISIS |
| 7801855 | - | Not in IACS list | Class and status: a class register or GISIS |
| 9122332 | - | Not in IACS list | Class and status: a class register; the item is a different ship (Phuc Hung) |
| 9280835 | Four Star | Not in IACS list | Class and status: a class register |
| 9138367 | VINAFCO 26 | Not in IACS list | Class and status: a class register |
| 9177624 | Pacific Fighter | Not in IACS list | Class and status: a class register |
| 9673185 | Shinseto | Not in IACS list | Class and status: a class register |
| 9304497 | New Camellia | Not in IACS list | Class and status: a class register; the VesselFinder type (passenger/Ro-Ro cargo) differs from the container entry |
| 8811651 | TAVRIYA 5 | Not in IACS list | Class and status: a class register. The former name TAVRIYA is from the user, citing Shipspotting (not opened here) |
| 9953171 | Zhong Hong 27 | Not in IACS list | Class and status: a class register. IMO and MMSI confirmed on GISIS |
| 9916056 | Yuan Da Shi Dai | Not in IACS list | Class and status: a class register. IMO and MMSI confirmed on GISIS |

## 5. Data pulls still needed, by place

Each row is one place to pull from. The ship list is the IMOs that have no lookup yet on that source. A lookup that returned nothing is in the "Searched, no record" column of section 4a and is not listed again. Counts are ships.

| Place | Why | Ships still needing a lookup | Count |
|---|---|---|---|
| IACS list (Equasis export, 17 Dec 2026) | Class and status | Not in the export. Check a class register or GISIS: 9280835, 9138367, 7801855, 9304497, 9177624, 9122332, 9673185, 8811651, 1132290, 9916056, 9953171 | 11 |
| US Coast Guard PSIX (cgmix.uscg.mil) | Flag, GT, LOA, dwt, build year for US callers | Done 31 December: 13 ships, all with a flag record (Liberia: ESL Mundra, GSL Valerie, ZIM Europe, ZIM Tampa, Torrance, Rotterdam; Malta: Kingston, Shanghai, Yantian I, ZIM Monaco; Germany: Santa Linea, Santa Loretta; Israel: ZIM Qingdao) | 0 |
| ITU MARS ship stations (mmsapp.itu.int) | Flag and MMSI | Done 31 December: 122 IMOs looked up, 83 with a record, 39 with none (see the note below the table) | 0 |
| Class register: DNV (vesselregister.dnv.com) | Owner, manager, yard, GT, dwt for NV-classed ships | Done 31 December: 8 ships, all with a record. Flags agree with PSIX. Four owners are single-ship companies | 0 |
| Class register: Lloyd's Register (lr.org) | Class status, owner, yard for LRS-classed ships | Done 31 December: 12 of 13 ships have a record (class status, registered owner, flag, build date, Lloyd's ID). 9619438 (MSC Albany) was checked and has no record | 0 |
| Class register: ClassNK | Class status, owner, yard for NKK-classed ships | Done 31 December through the ClassNK ship detail pages (register/regships/one_dsp.aspx?imo=): 17 of 18 ships have a record, with flag, registered owner and manager. 9698381 (TVL Keelung) was checked and has no record | 0 |
| Class register: Korean Register (screenshot) | Owner, GT, dwt for KR-classed ships without a record | None left. 9398400, 9669639 and 9398462 were checked on the KR register and have no record | 0 |
| Class register: ABS (screenshot) | Owner, GT, dwt for ABS-classed ships. ABS lookup: https://absrecord.eagle.org/#/absrecord/extSearch?ImoNum=<IMO> | None left. 9698381 (TVL Keelung) was checked on the ABS register and returned no record | 0 |
| Class register: Bureau Veritas | Owner, yard, dwt for BV-classed ships | Done 31 December through the BV Fleet ship particulars (browser, with retries): 12 of 14 ships with owner, builder, yard number, build date, GT and deadweight. Saved in reports/register_bv.csv (bv_particulars.csv merged into it). Two left: 9507702 (Contship Era, no BV result on 4 tries) and 9255751 (BV lists it as HERMANN SCHEPERS, class withdrawn; its particulars popup did not load on 4 tries) | 2 |
| Class register: RINA, CCS, PRS | Class status and owner | RINA done (see above). CCS done through the CCS international ship list (ccs.org.cn, IMO search): 5 of 5 CCS-classed ships found, with flag, tonnage and type; owner and manager are not shown there. PRS: the sea-going register is not published online. prs.pl publishes only inland waterways and yacht registers, and neither lists these ships. Rotterdam Trader (9255751) is PRS-classed per IACS and not in the CCS list | 1 |
| GISIS (user screenshots) | Names, flags, MMSI, owner, GT; decides flag conflicts | 92 ships with no GISIS screenshot yet; request IMOs in short lists | 92 |
| Equasis (user login) | Flag and owner history where GISIS has no record | 9415985, 9395109, 9395020, 9395111, 9799915, 9936513, 9619438, 9605279 | 8 |
| ship-db (www.ship-db.de) | Dated names, owners, operators | Done for the 85 ZIM IMOs; no other pull planned | 0 |

**ITU MARS note (31 December).** The 83 ITU records cover flag, MMSI and call sign. Comparing the latest ITU record with current Wikidata values gives these results:

- **Agree:** ZIM Tampa (Q83488297) and ZIM Rotterdam (Q83592471) are both Liberia on Wikidata and in ITU. Wikidata already has ZIM Tampa's ITU MMSI, 636019355, with a reference. ZIM Rotterdam has no MMSI on Wikidata, so ITU's 636014222 is available as a source once you decide to add it.
- **Gaps ITU can fill:** ZIM Torrance (Q83489284) still has no flag on Wikidata, and ITU gives Liberia. ZIM Canada (Q143003006), ZIM USA (Q143003005) and Yokohama Star (Q105764479) now have open Marshall Islands flags with references, which match ITU. ZIM Xiamen (IMO 9710232, item Q84264116) has an open Liberia flag, which matches ITU; its Wikidata label is still "Maira XL" and needs checking. A flag line needs GISIS to agree where GISIS has a record, so check GISIS before writing any of these.
- **Open:** ZIM Wilmington (9699115) has an MMSI on Wikidata, 563233800, with a reference. ITU gives Marshall Islands and MMSI 538007097, which is not on Wikidata. Wikidata has Singapore and Marshall Islands flags, both referenced, and the report's GISIS and ABS records say Singapore. The flag question and the ITU MMSI both stay open.
- **Conflicts across the fleet:** 17 ships have an ITU flag that differs from the open Wikidata flag, and 13 have an ITU MMSI that differs from Wikidata's MMSI. These are not written anywhere yet. Admiral Mars (9360984) is one example: ITU gives Liberia and MMSI 636020280, Wikidata gives Cyprus and MMSI 209350000. The full list is in the scratch folder as `itu_compare.json`.

Also open: Bureau Veritas ship pages for Contship Era (9507702), MTT Bangkok (9974230). Bureau Veritas has no page for these two yet.

## 6. Ships needing a GISIS lookup

These are the 92 ships in section 5 without a GISIS record or GISIS search result. The table keeps the 91 where GISIS could fill at least one gap, sorted by count, highest first, then by IMO. The fields are the seven that GISIS pages in the uploads show and the report uses: name, flag, MMSI, owner, GT, call sign and build year. Call sign and build year are counted only where Wikidata lacks them (call sign: P2317; build year: P571). Operator, builder, deadweight and length are left out because no GISIS screenshot has shown them. The gaps come from the Missing column of section 4a, which was checked against live Wikidata on 31 December.

Not in the table, because GISIS could fill no gap: ZIM China (9389382).

The Ship column uses the current name on the ship's register where it differs from the name previously shown: ABS, KR, RINA, BV, ClassNK, DNV and Lloyd's Register, from the register CSVs in `reports/`. For 9730866 the name is the GISIS name (Santa Marina from June 2017), not the ABS name (INFINITY). Former names are not shown here. Wikidata may still carry the old name for some of these ships; that is a separate correction. The GISIS column links to each ship's GISIS page, in the form https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=<IMO>.

The GISIS upload column is blank for every row. A page that has been uploaded is recorded in `reports/gisis_uploads.csv`, and its ship is taken out of this table.

| # | IMO | Ship | Item | Fields GISIS could fill | Count | GISIS lookup | GISIS upload |
|---|---|---|---|---|---|---|---|
| 1 | 8811651 | TAVRIYA 5 | Q117073381 | name, owner, call sign, build year | 4 | [search IMO 8811651](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=8811651) |  |
| 2 | 9117820 | Harbour Ruby | Q117081859 | name, owner, call sign, build year | 4 | [search IMO 9117820](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9117820) |  |
| 3 | 9122332 | VINASHIN LINER 1 | Q143465340 | MMSI, owner, call sign, build year | 4 | [search IMO 9122332](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9122332) |  |
| 4 | 9209908 | Sinokor Niigata | Q117083040 | name, owner, call sign, build year | 4 | [search IMO 9209908](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9209908) |  |
| 5 | 9395109 | AS Fabiana | Q83641594 | name, MMSI, owner, build year | 4 | [search IMO 9395109](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395109) |  |
| 6 | 9615339 | Dongjin Venus | Q117116284 | name, owner, call sign, build year | 4 | [search IMO 9615339](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9615339) |  |
| 7 | 9693953 | Heung A Akita | Q117110847 | name, owner, call sign, build year | 4 | [search IMO 9693953](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9693953) |  |
| 8 | 9698381 | Sunny Calla | Q117111018 | name, owner, call sign, build year | 4 | [search IMO 9698381](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9698381) |  |
| 9 | 9799915 | CRYSTAL A | Q84257974 | name, MMSI, owner, build year | 4 | [search IMO 9799915](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9799915) |  |
| 10 | 9172595 | HONOR GLORY | Q52346170 | name, owner, build year | 3 | [search IMO 9172595](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9172595) |  |
| 11 | 9266530 | HELGOLAND TRADER | Q84260548 | name, owner, build year | 3 | [search IMO 9266530](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9266530) |  |
| 12 | 9304497 | NEW CAMELLIA | Q24866958 | name, owner, build year | 3 | [search IMO 9304497](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9304497) |  |
| 13 | 9329576 | Osaka Voyager | Q105764699 | name, owner, build year | 3 | [search IMO 9329576](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9329576) |  |
| 14 | 9334521 | Pontresina | Q105764899 | name, owner, build year | 3 | [search IMO 9334521](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9334521) |  |
| 15 | 9366512 | Spirit Of Dubai | Q105766103 | name, owner, build year | 3 | [search IMO 9366512](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9366512) |  |
| 16 | 9377145 | GREEN VIEW | Q84261347 | name, owner, build year | 3 | [search IMO 9377145](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9377145) |  |
| 17 | 9395020 | SL FALCON | Q84261074 | name, owner, build year | 3 | [search IMO 9395020](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395020) |  |
| 18 | 9395111 | SL HAWK | Q84261081 | name, owner, build year | 3 | [search IMO 9395111](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395111) |  |
| 19 | 9405100 | Iberian Express | Q105767142 | name, owner, build year | 3 | [search IMO 9405100](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9405100) |  |
| 20 | 9415985 | Al Yasra | Q86060079 | MMSI, owner, build year | 3 | [search IMO 9415985](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9415985) |  |
| 21 | 9419060 | JIA DE | Q85986651 | MMSI, owner, build year | 3 | [search IMO 9419060](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9419060) |  |
| 22 | 9473626 | GSL AFRICA | Q105768848 | name, owner, build year | 3 | [search IMO 9473626](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9473626) |  |
| 23 | 9507702 | Contship Era | Q105770228 | name, owner, build year | 3 | [search IMO 9507702](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9507702) |  |
| 24 | 9707522 | Pegasus Peta | Q104034882 | name, owner, build year | 3 | [search IMO 9707522](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9707522) |  |
| 25 | 9733820 | Box Endurance | Q104036045 | name, owner, build year | 3 | [search IMO 9733820](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9733820) |  |
| 26 | 9741982 | Glory Guangzhou | Q104097900 | name, owner, build year | 3 | [search IMO 9741982](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9741982) |  |
| 27 | 9742039 | Glory Guandong | Q104097902 | name, owner, build year | 3 | [search IMO 9742039](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9742039) |  |
| 28 | 9751755 | New Mingzhou 68 | Q104098386 | name, owner, build year | 3 | [search IMO 9751755](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9751755) |  |
| 29 | 9865984 | Green Earth | Q104380753 | name, owner, build year | 3 | [search IMO 9865984](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9865984) |  |
| 30 | 9249233 | Ever Pride | Q83632074 | owner, build year | 2 | [search IMO 9249233](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9249233) |  |
| 31 | 9315874 | GSL VALERIE | Q105333908 | owner, build year | 2 | [search IMO 9315874](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9315874) |  |
| 32 | 9324849 | NAVIOS AMARILLO | Q52375731 | owner, build year | 2 | [search IMO 9324849](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9324849) |  |
| 33 | 9324875 | Navios Indigo | Q52375742 | owner, build year | 2 | [search IMO 9324875](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9324875) |  |
| 34 | 9360984 | Admiral Mars | Q52377627 | owner, build year | 2 | [search IMO 9360984](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9360984) |  |
| 35 | 9437115 | MAGELLAN STAR | Q65963092 | owner, build year | 2 | [search IMO 9437115](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9437115) |  |
| 36 | 9605279 | MSC Amalfi | Q84263723 | owner, build year | 2 | [search IMO 9605279](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9605279) |  |
| 37 | 9619438 | MSC Albany | Q83639830 | owner, build year | 2 | [search IMO 9619438](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9619438) |  |
| 38 | 9628154 | VALOR | Q84263785 | owner, build year | 2 | [search IMO 9628154](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9628154) |  |
| 39 | 9754795 | STAR VOYAGER | Q143465343 | MMSI, owner | 2 | [search IMO 9754795](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9754795) |  |
| 40 | 9936513 | ZIM THAILAND | Q141256307 | MMSI, owner | 2 | [search IMO 9936513](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9936513) |  |
| 41 | 9231808 | ZIM Virginia | Q52350963 | owner | 1 | [search IMO 9231808](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9231808) |  |
| 42 | 9244922 | ZIM Vietnam | Q83488333 | owner | 1 | [search IMO 9244922](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9244922) |  |
| 43 | 9244934 | ZIM America | Q84260493 | owner | 1 | [search IMO 9244934](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9244934) |  |
| 44 | 9250971 | Savannah | Q117023857 | owner | 1 | [search IMO 9250971](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9250971) |  |
| 45 | 9260433 | GSL Effie | Q52353098 | build year | 1 | [search IMO 9260433](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9260433) |  |
| 46 | 9260457 | GSL Alexandra | Q117024061 | build year | 1 | [search IMO 9260457](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9260457) |  |
| 47 | 9290567 | Santa Loretta | Q6717715 | owner | 1 | [search IMO 9290567](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9290567) |  |
| 48 | 9395953 | ZIM Baltimore | Q84264551 | owner | 1 | [search IMO 9395953](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9395953) |  |
| 49 | 9398400 | Ningbo | Q84264845 | owner | 1 | [search IMO 9398400](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398400) |  |
| 50 | 9398412 | San Diego | Q84264850 | owner | 1 | [search IMO 9398412](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398412) |  |
| 51 | 9398448 | Antwerp | Q84264842 | owner | 1 | [search IMO 9398448](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398448) |  |
| 52 | 9398462 | Tianjin | Q83632377 | owner | 1 | [search IMO 9398462](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9398462) |  |
| 53 | 9403229 | JAMAICA | Q85981943 | owner | 1 | [search IMO 9403229](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9403229) |  |
| 54 | 9406180 | Vela | Q84262091 | owner | 1 | [search IMO 9406180](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9406180) |  |
| 55 | 9430789 | Vulpecula | Q83641665 | owner | 1 | [search IMO 9430789](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9430789) |  |
| 56 | 9440801 | ZIM Atlantic | Q52379110 | owner | 1 | [search IMO 9440801](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9440801) |  |
| 57 | 9440837 | ZIM Pacific | Q84262001 | owner | 1 | [search IMO 9440837](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9440837) |  |
| 58 | 9677026 | PANDA 006 | Q83631850 | owner | 1 | [search IMO 9677026](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9677026) |  |
| 59 | 9710220 | ZIM NORFOLK | Q84264112 | owner | 1 | [search IMO 9710220](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9710220) |  |
| 60 | 9710232 | ZIM XIAMEN | Q84264116 | owner | 1 | [search IMO 9710232](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9710232) |  |
| 61 | 9840726 | Maersk Songkhla | Q104379753 | build year | 1 | [search IMO 9840726](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9840726) |  |
| 62 | 9894686 | Maersk Noresund | Q142911512 | build year | 1 | [search IMO 9894686](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9894686) |  |
| 63 | 9931094 | ZIM Sammy Ofer | Q143002991 | owner | 1 | [search IMO 9931094](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931094) |  |
| 64 | 9931109 | ZIM Mount Everest | Q143002992 | owner | 1 | [search IMO 9931109](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931109) |  |
| 65 | 9931111 | ZIM Mount Blanc | Q143002994 | owner | 1 | [search IMO 9931111](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931111) |  |
| 66 | 9931135 | ZIM Mount Rainier | Q143002997 | owner | 1 | [search IMO 9931135](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9931135) |  |
| 67 | 9932490 | ZIM Mount Kilimanjaro | Q143002998 | owner | 1 | [search IMO 9932490](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932490) |  |
| 68 | 9932505 | ZIM Mount Olympus | Q143002999 | owner | 1 | [search IMO 9932505](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932505) |  |
| 69 | 9932517 | ZIM Mount Fuji | Q143003001 | owner | 1 | [search IMO 9932517](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932517) |  |
| 70 | 9932529 | ZIM Mount Elbrus | Q143003002 | owner | 1 | [search IMO 9932529](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932529) |  |
| 71 | 9932531 | ZIM Mount Vinson | Q143003004 | owner | 1 | [search IMO 9932531](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9932531) |  |
| 72 | 9960497 | SPARROW | Q143414463 | owner | 1 | [search IMO 9960497](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960497) |  |
| 73 | 9960502 | ZIM Eagle | Q135904975 | owner | 1 | [search IMO 9960502](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960502) |  |
| 74 | 9960514 | ZIM Falcon | Q143128035 | owner | 1 | [search IMO 9960514](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960514) |  |
| 75 | 9960526 | Pelican I | Q141256447 | owner | 1 | [search IMO 9960526](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960526) |  |
| 76 | 9960538 | Seagull | Q141256448 | owner | 1 | [search IMO 9960538](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960538) |  |
| 77 | 9960540 | ZIM Albatross | Q135750600 | owner | 1 | [search IMO 9960540](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960540) |  |
| 78 | 9960552 | Condor | Q135905123 | owner | 1 | [search IMO 9960552](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960552) |  |
| 79 | 9960564 | Hawk I | Q141256450 | owner | 1 | [search IMO 9960564](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9960564) |  |
| 80 | 9967952 | ZIM Amber | Q143002971 | owner | 1 | [search IMO 9967952](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967952) |  |
| 81 | 9967964 | ZIM Coral | Q143002975 | owner | 1 | [search IMO 9967964](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967964) |  |
| 82 | 9967976 | ZIM Emerald | Q143002979 | owner | 1 | [search IMO 9967976](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967976) |  |
| 83 | 9967988 | ZIM Opal | Q143002983 | owner | 1 | [search IMO 9967988](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967988) |  |
| 84 | 9967990 | ZIM Pearl | Q143002982 | owner | 1 | [search IMO 9967990](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9967990) |  |
| 85 | 9968011 | Sapphire | Q143002959 | owner | 1 | [search IMO 9968011](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968011) |  |
| 86 | 9968023 | ZIM Topaz | Q143002985 | owner | 1 | [search IMO 9968023](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968023) |  |
| 87 | 9968047 | ZIM Diamond | Q143002988 | owner | 1 | [search IMO 9968047](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968047) |  |
| 88 | 9968059 | Jade I | Q143002950 | owner | 1 | [search IMO 9968059](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968059) |  |
| 89 | 9968061 | Jasper | Q143002955 | owner | 1 | [search IMO 9968061](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968061) |  |
| 90 | 9968073 | Moonstone | Q143002990 | owner | 1 | [search IMO 9968073](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968073) |  |
| 91 | 9968085 | ZIM Alexandrite | Q143002967 | owner | 1 | [search IMO 9968085](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9968085) |  |