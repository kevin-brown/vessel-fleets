# US Navy review (27-28 December 2026)

Scope: ships operated by the United States Navy (Q11220). Military Sealift Command and the Coast Guard are separate fleets.

This report combines the fleet review, the ship class review and the Royal Navy names review. The reasons list for ships probably left in the data file is at the end.

## Contents

- Batch runs and event conflicts (done)
- Foreign-named and lost-in-service ships left alone
- Unrun files, progress and NavSource notes
- Ship classes
- Royal Navy names
- Ships still in the data file that probably should not be, by reason


Scope: ships operated by the United States Navy (Q11220). Military Sealift Command and the Coast Guard are separate fleets.

## Batch run: 93303 (6,429 lines on 1,865 items)

Run and verified: every line is on Wikidata, with no doubled dates and no ended statement still preferred. References were not rechecked. The run file is deleted.

## Batch run: 93511 (4,162 lines)

Events (1,883), hull numbers (1,244), call signs (776), builders (219), and official names and aliases (40). Run and verified: every line is on Wikidata, with no doubled dates. References were not rechecked. The run file is deleted.

## Batch run: 93547 (214 lines)

Military Sealift Command moves (128), departures (59) and Royal Navy names (27). Run and verified: every line is on Wikidata, with no doubled dates. References were not rechecked. The run file is deleted.

- Guam (HST 1, Q7866557): the ended Navy statement is still preferred rank, so plain queries still return it. The next batch sets it back to normal.
- 12 register references have a stray `&nbsp;&nbsp;` at the end of their title (Regulus, Denebola and ten tugs). Cosmetic.

## Event date conflicts

40 lines were checked against what Wikidata holds.

- 17 lines were separate events (another commissioning cycle) and were run in batch 93586. Essex (1809) and Philadelphia (1803) are now recommissionings, as NavSource says. A 1919 decommissioning was added for George F. Elliott.
- 6 were dropped because the Naval Vessel Register agrees with Wikidata: Russell, Ross, Ramage, Decatur, Chicago and New Hampshire. NavSource often gives the delivery date as the commissioning date.
- 1 was dropped as a misreading: Despatch's "23 September to 19 October 1880" is already on Wikidata as two events.
- Missouri is settled: DANFS agrees with Wikidata (commissioned 1903-12-01), so the line was dropped. Its five later recommissionings and one decommissioning, from the same entry, were run in batch 93586. DANFS gives the launch as 1901-12-23, Wikidata 12-28; not changed.
- From the DANFS pages: SC-3, SC-6, Manatee, Ringgold and Neches agree with Wikidata, so those lines were dropped. Helena (commissioned and launched), Truxtun, Merrimac and Tunny (1945 decommissioning) were wrong on Wikidata; batch 93586 replaced those dates. None of the replaced statements had a reference.
- Albert T. Harris: DANFS has one decommissioning after 1951, in 1968, and nothing in 1961-62. The NavSource 1961 recommissioning and 1962 decommissioning were both dropped.
- Chevalier (DANFS: commissioned 1942-07-20) and Marie (Navy photo caption NH 100241: commissioned October 1917) agree with Wikidata, so those lines were dropped.
- Still unsettled: Niagara, Uncas and Rescue. For Niagara and Uncas, Wikidata's commissioning date is the date the Navy acquired the boat.
- Tunny: DANFS says back in commission 1952-02-28, Wikidata 02-25. Not changed.
- Seen along the way: the register gives Decatur's launch as 1996-11-10 (Wikidata 11-08) and Ramage's as 1994-02-11 (Wikidata 02-01). Not changed.

## Batch run: 93586 (34 lines)

Guam rank reset, 23 service events and the DANFS date corrections. Run and verified: additions are on Wikidata, removed dates and the replaced Tunny statement are gone, and no dates are doubled. References were not rechecked. The run file is deleted.

## Foreign-named ships left alone

- Vigra and Hessa (merged, lines added): the operator chose NavSource's end date, 12 October 1945. That conflicts with NavSource's own account of their wartime service under Norway; other accounts say October 1943.
- HMAS Melbourne and Newcastle: Adelaide-class frigates built for the Royal Australian Navy. Their US Navy statements are removed in `next_wrong_fleet_quickstatements.txt`, and they are listed under "Ships with pending fixes".
- ROCS Thái Nguyên: the item's alias is USS Riley, which went to Taiwan, not Vietnam. Not clear which ship it is.

## Ships lost in service, left alone

Matching had missed losses worded as "sank", "wrecked" or "captured". These looked like candidates but were not added:

- USS Tide, Hornbill and Crow (Q7874749, Q7870252, Q7868658): the NavSource page under that name appears to be a different ship from the item.
- USS Queen City (Q7873184): NavSource dates the loss 24 June 1865, which does not fit a Civil War capture.
- USS Patrol No. 7 (Q7872713): struck before the date it sank, then raised and sold.
- USS Raven III (Q7873301): sank, then sold on an unknown date.
- CSS Louisiana and CSS Patrick Henry (Q5014311, Q5014335): Confederate ships carrying a US Navy statement, which looks wrong.
- USS Albert Gallatin (Q7867165): a Revenue Cutter Service ship, not a Navy one.

## Not yet run

These files are lint clean and have not been previewed against live items. Run each once.

| File | Lines | What |
|---|---|---|
| `next_unmatched_more_quickstatements.txt` | 142 | Combines two earlier files. Ends the Navy statement for 114 ships: HM landing ships and patrol craft, 26 war losses from the Navy's casualty list, 47 other ships NavSource shows as lost in service, Vigra and Hessa (end set to 12 October 1945 from NavSource, as the operator chose), 11 ships now in foreign navies, and 18 ships settled by hull number in their Wikipedia article (section patrol boats, tugs, a dry dock, and three from DANFS) |
| `next_sp_quickstatements.txt` | 360 | Ends the Navy statement for 180 First World War patrol boats and auxiliaries, with 180 start dates, from NavSource |
| `next_danfs_quickstatements.txt` | 40 | Ends the Navy statement from the printed Dictionary of American Naval Fighting Ships, volumes 1-8, cited by volume. Checked against the scanned entries: 2 items with no matching entry were removed (Vigilant, Mariner), and 12 unverified or conflicting items were moved to a held file; two dates were corrected (Tacoma to 7 February 1924, St. Marys River to 1 October 1958); Rockville is year-precision. The held items are: Provo, West Gotomska, West Mahomet, Uncas, Ivy, Modoc, Sellstrom, Shokokon, Yazoo, Yuma, Short Splice, OO'O (Wawasee). |
| `next_wikipedia_quickstatements.txt` | 793 | Ends the Navy statement from English Wikipedia: 787 cited as imported from Wikipedia, 6 cited to DANFS |
| `next_event_conflicts_quickstatements.txt` | 3 | Events whose date disagrees with Wikidata, with no second source yet. Do not run |

## In progress

- **Coverage:** 1,141 of the 2,268 ships in `us_navy.csv` have an end line in an unrun file. The rest are in the reasons list below.
- **Yard and district craft:** the YP, ARD and unnumbered tug pages are crawled and added to `data/navsource/us_navy_ships.csv` (426 rows). Earlier, the four tug lists added 564 rows. A tug name is reused across many hulls, so a tug has a line only where its hull number settles it (`next_unmatched_more_quickstatements.txt`).
- **Wikipedia:** all 2,130 articles read; 793 lines written. Six were left out because NavSource gives a different year: [Mission San Gabriel](https://www.wikidata.org/wiki/Q7866632), [Mission Solano](https://www.wikidata.org/wiki/Q7866648), [Mission Soledad](https://www.wikidata.org/wiki/Q7866649), [Mission San Carlos](https://www.wikidata.org/wiki/Q7866628), [Restless](https://www.wikidata.org/wiki/Q7873414) and [Pansy](https://www.wikidata.org/wiki/Q7872642).
- **Section patrol craft (SP):** 360 lines (180 ships) in `next_sp_quickstatements.txt`. Other name matches that have no settled hull number are not in any file.
- **DANFS:** 54 lines from volumes 1-8. The ship details from those volumes are in `data/danfs/us_navy_ships.csv`: 5,691 entries, 651 with a Wikidata ID. Only the `hull` and `name` matches are reliable enough to use without checking.

## NavSource

4,464 lines on 1,159 items cite NavSource, a volunteer-run archive, not an official record. Drop lines containing `navsource.net` if you want official sources only.

### Covered

Yard and district tugs, amphibious ships (LSTs and the rest), fleet oilers, T-AGOS, destroyers, Old Navy steam and sail, mine warfare, patrol vessels, auxiliaries, destroyer escorts, frigates, submarines, cruisers, battleships and carriers. `data/navsource/us_navy_ships.csv` keeps the facts from 17,728 entries, 1,722 of them matched to a Wikidata item. Unmatched rows can be matched later or used for new items.

### How ships were matched

- **Hull-numbered ships:** on hull number, plus name where the ship had one.
- **Old Navy:** no hull numbers, so name and year together. A start date is left out where the page's first commissioning is unclear.
- **Auxiliaries:** 51 pages had no US hull number I could read, many of them unnumbered colliers and other early ships.
- **Frigates:** some pages have no chronology I could read, mostly ships with no date for leaving the Navy.
- **Submarines:** three losses that the page dates only to a two-month span are left out.
- **Cruisers, battleships and carriers:** many older ones, such as the Essex-class carriers, have no matching item on the Navy list, so there was nothing to end.
- **Patrol vessels:** 278 pages had no US hull number I could read and were not matched.
- **Fleet oilers:** most ships on that index are not on the US Navy list, or their item has no hull number to match.
- **LSTs:** 452 pages read. 8 had no date for leaving the Navy, 1 was about another ship, and 8 LSTs had no page link.

### What the dates mean

- The end is the first date the page shows the ship leaving: struck, sold, transferred, returned to its owner or lost. A struck date can be later than the last service.
- A ship that left and came back gets one start and one end, so the gap does not show.
- A ship transferred to the Military Sea Transportation Service or the Coast Guard is ended at that date, as those are separate fleets.
- **T-AGOS:** no Navy start dates, as they went to Military Sealift Command on delivery. Victorious, Able, Effective, Loyal and Impeccable are MSC ships still listed under the Navy; Invincible and Prevail were reclassified and left as they are.

## How the scans were read

- The 1949 register has no text layer. I read it with OCR, matching each date digit against confidently read examples, and matched ships on hull number (and name, where the ship had one). All 23 dates checked against one page were right; the rest were not checked by eye, and only two OCR failure modes are guarded against (unreadable and disagreeing readings).
- Rows it could not read confidently were left out, so another pass could find more.
- The 1949 register rows use the disposal month, which can be later than the strike.
- A few ships disposed of by 1949 were later taken back. The date ends the service the register records, not any later one.
- The yacht list dates were read off the page images.

## Current fleet

The online register lists 237 ships in commission, and all have a Wikidata item. USS Pueblo keeps its North Korean flag on Wikidata; it is still held there.

## What is left after the batch

Snapshot taken before the Military Sealift Command ships were removed from the US Navy list and before the later batches. The current file has 2,268 ships.

2,415 ships in the re-pulled `us_navy.csv`: the 2,408 below plus the 7 added.

The year is the earliest on record for the ship (built, launched, commissioned or acquired), not the year it left. The type comes from the Wikidata hull number, class and description, so a few ships will be in the wrong row. The 7 added ships are not in the table.

| Type | before 1861 | 1861-65 | 1866-1916 | 1917-20 | 1921-40 | 1941-45 | 1946-91 | 1992 on | no date | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| Patrol vessels and gunboats | 23 | 75 | 12 | 176 | 5 | 41 | 4 | 3 | 104 | 443 |
| Sail and early steam ships | 250 | 56 | 32 |  | 2 | 2 |  | 1 | 48 | 391 |
| Auxiliaries, cargo and sealift |  |  | 20 | 31 | 10 | 138 | 69 | 53 | 50 | 371 |
| Tugs and harbour craft | 1 | 19 | 13 | 7 | 8 | 77 | 35 | 5 | 37 | 202 |
| Submarines |  |  | 3 | 7 | 6 | 22 | 42 | 36 | 14 | 130 |
| Destroyers |  |  |  | 11 | 7 | 19 | 12 | 74 | 5 | 128 |
| Amphibious ships and landing craft |  |  |  | 1 | 2 | 65 | 17 | 21 | 11 | 117 |
| Mine warfare |  |  | 1 | 14 | 7 | 74 | 8 |  | 8 | 112 |
| Destroyer escorts and frigates (1917 on) |  |  |  |  |  | 53 | 10 | 1 | 36 | 100 |
| Battleships, cruisers and monitors |  | 37 | 5 |  | 3 | 1 | 7 |  | 16 | 69 |
| Aircraft carriers |  |  |  |  | 1 | 18 | 8 | 6 | 6 | 39 |
| Littoral combat ships |  |  |  |  |  |  |  | 26 |  | 26 |
| Type not recorded |  |  | 19 | 35 | 16 | 75 | 39 | 7 | 89 | 280 |

By name prefix: 1,794 USS, 180 USNS, 137 SS, 42 HMS, 19 MV, 7 USAT and 229 others.

- **Old ships are most of it.** Where there is a date, most ships are from 1945 or earlier, and they need a sourced end date.
- **1917-20 patrol vessels (176):** mostly the First World War era. The Shipscribe SP and ID tables did not give a single match or a full date for all of them.
- **USNS, MV and SS names:** many are probably Military Sealift Command or merchant ships. Sorting them out means a roster check, not end dates.
- **HMS names (42):** check whether these were ever US Navy ships.
- **1992 on:** mostly ships still in service.

## Not settled

- **17 struck or disposed ships** in the online register have no usable date.
- **SP/ID items left out:** 32 had no single matching row, 6 no full date, 8 were unclear.
- **Ships' Data 1920 to 1938:** most entries have no number to match, and Navy names are reused too often to match on name alone.
- `us_navy_stale_candidates.csv`: made before this batch, so some are now covered.
- Service craft and MSC ships were not checked against a current roster.

## Sources that added nothing

- `Army_Hulls_ocr.pdf`: Army hull and design numbers only.
- Shipscribe's "Auxiliary Vessel Types, 1946-1980": a menu of links.

## Ship classes

A first attempt at matching the class each NavSource page names to a Wikidata class item. No statements have been written from this.

### Where things stand

- 1,721 Wikidata items are matched to a NavSource page. 1,182 already have a class (P289) and 539 do not.
- A class name was read from 1,219 of the matched pages. 374 of the items with no class have no readable class name, or a name I could not use.

| Result | Classes with ships to fill | Ships missing a class |
|---|---|---|
| Strong: at least two sister ships already use the item, and 80% or more agree | 6 | 40 |
| Likely: name and type match, or one sister ship uses the item | 7 | 14 |
| Check: possible, but something does not line up | 11 | 28 |
| No item found | 63 | 83 |

### Strong matches

| Class on NavSource | Type | Ships | Missing a class | Wikidata item | Basis |
|---|---|---|---|---|---|
| SC-1 | SC | 30 | 20 | [SC-1-class submarine chaser](https://www.wikidata.org/wiki/Q1498818) | 10 of 10 classed ships |
| Stalwart | T-AGOS | 10 | 8 | [Stalwart-class research vessel](https://www.wikidata.org/wiki/Q3679501) | 2 of 2 classed ships |
| SC-497 | SC | 12 | 7 | [SC-497-class submarine chaser](https://www.wikidata.org/wiki/Q7389038) | 5 of 5 classed ships |
| LST-1 | LST | 194 | 3 | [LST-1-class tank landing ship](https://www.wikidata.org/wiki/Q21718851) | 190 of 191 classed ships |
| LST-542 | LST | 295 | 1 | [LST-542-class tank landing ship](https://www.wikidata.org/wiki/Q21718887) | 294 of 294 classed ships |
| Unadilla | steam and sail | 4 | 1 | [Unadilla-class gunboat](https://www.wikidata.org/wiki/Q7882221) | 3 of 3 classed ships |

### Likely matches

| Class on NavSource | Type | Ships | Missing a class | Wikidata item | Basis |
|---|---|---|---|---|---|
| Sotoyomo | ATA | 7 | 5 | [Sotoyomo-class fleet tug](https://www.wikidata.org/wiki/Q15917477) | 1 of 2 classed ships |
| YMS-1 | YMS | 4 | 3 | [YMS-1-class minesweeper](https://www.wikidata.org/wiki/Q2544760) | 1 of 1 classed ships |
| YMS-1 | AMS | 2 | 2 | [YMS-1-class minesweeper](https://www.wikidata.org/wiki/Q2544760) | name and type match |
| Aggressive | AM | 8 | 1 | [Aggressive-class minesweeper](https://www.wikidata.org/wiki/Q2487815) | 4 of 7 classed ships |
| Bluebird | AMS | 1 | 1 | [Bluebird-class minesweeper](https://www.wikidata.org/wiki/Q3273171) | name and type match |
| Rigel | AF | 1 | 1 | [Rigel-class stores ship](https://www.wikidata.org/wiki/Q19820286) | name and type match |
| Suamico | AO | 1 | 1 | [Suamico-class oiler](https://www.wikidata.org/wiki/Q7630467) | name and type match |

### To check

| Class on NavSource | Type | Ships | Missing a class | Wikidata item | Basis |
|---|---|---|---|---|---|
| Mission Buenaventura | T-AO | 15 | 15 | [Mission Buenaventura-class fleet oiler](https://www.wikidata.org/wiki/Q6878542) | name only, check the type |
| Suamico | T-AO | 4 | 4 | [Suamico-class oiler](https://www.wikidata.org/wiki/Q7630467) | name only, check the type |
| APc-1 | Auxiliary Ship | 1 | 1 | [APc-1-class transport](https://www.wikidata.org/wiki/Q105730767) | name only, check the type |
| Accentor | IX | 1 | 1 | [Accentor-class minesweeper](https://www.wikidata.org/wiki/Q4672336) | name only, check the type |
| Armadillo | IX | 1 | 1 | [Armadillo-class tanker](https://www.wikidata.org/wiki/Q4792535) | name only, check the type |
| Castor | AKS | 1 | 1 | [Castor-class patrol vessel](https://www.wikidata.org/wiki/Q23015251) | name only, check the type |
| Charleston | C | 1 | 1 | [Charleston-class amphibious cargo ship](https://www.wikidata.org/wiki/Q5084199) | name only, check the type |
| Mission Buenaventura | Fleet Oiler | 1 | 1 | [Mission Buenaventura-class fleet oiler](https://www.wikidata.org/wiki/Q6878542) | name only, check the type |
| PCE-842 | ADG | 1 | 1 | [PCE-842-class patrol craft](https://www.wikidata.org/wiki/Q16932190) | name only, check the type |
| Sacramento | steam and sail | 1 | 1 | [Sacramento-class fast combat support ship](https://www.wikidata.org/wiki/Q7396952) | name only, check the type |
| YMS-1 | AGS | 1 | 1 | [YMS-1-class minesweeper](https://www.wikidata.org/wiki/Q2544760) | name only, check the type |

### No item found

These need a class item created, or a better search. Names are as read from the pages, so a few may be misread.

- LCI-351 (LCI(L)): 7
- Enceladus (AK): 5
- Falcon (AMS): 4
- Mizar (AF): 3
- Ossipee (steam and sail): 2
- Potomac (steam and sail): 2
- Sassacus (steam and sail): 2
- Blakely (TB): 2
- Camanche (ACM): 2
- Amcu-7 (LCI(L)): 1
- LCI(L)-1 (LCI(L)): 1
- Mattaponi (AO): 1
- American Explorer (T-AO): 1
- Lassen (AE): 1
- Mount Hood (AE): 1
- Pontiac (AF): 1
- Alstede (AF): 1
- Niagara (AGP): 1
- Asterion (AK): 1
- Hancock (AP): 1
- Wakefield (AP): 1
- Joseph Hewes (AP): 1
- Monticello (AP): 1
- Leedstown (AP): 1
- General John Pope (AP): 1
- Harry Lee (AP): 1
- Catskill (AP): 1
- Chimo (ARC): 1
- Canopus (AS): 1
- Accelerate (ARS): 1
- Navajo (ATF): 1
- Tangier (AV): 1
- NFJ Adams (IX): 1
- Zebra Nightingale (IX): 1
- Flamingo (IX): 1
- Tillamook (AT): 1
- NETZ Bagaduce (AT): 1
- Algorma (AT): 1
- Sonoma (AT): 1
- Alabama (steam and sail): 1
- Cairo (steam and sail): 1
- USN Mohican (steam and sail): 1
- Neosho (steam and sail): 1
- Bainbridge (steam and sail): 1
- Alert (steam and sail): 1
- Wahneta (steam and sail): 1
- LST-1 (ARL): 1
- Davis (TB): 1
- Morris (TB): 1
- Manley (TB): 1
- Fox Reedbird (AMC): 1
- William Pipit (AMC): 1
- Victor Rhea (AMC): 1
- How Acme (AMC): 1
- Craft Sweeper/Harkness (AMC): 1
- Amcu-7 (AMCU): 1
- Albatross (MSC): 1
- El Sud (ID): 1
- Pcs-1376 (PCS): 1
- Geodetic Survey PCS-1376 (PCS): 1
- Asheville (PG): 1
- Foam (ID): 1
- Wasp (CV): 1

### Where Wikidata and NavSource differ

9 ships already have a class that is not the one matched above. Some are conversions or flights with their own items, so none should be changed without a look.

| Ship | NavSource class | Wikidata class |
|---|---|---|
| [LST-507](https://www.wikidata.org/wiki/Q7870975) | LST-1 | [LST-491-class tank landing ship](https://www.wikidata.org/wiki/Q21716925) |
| [LST-726](https://www.wikidata.org/wiki/Q10386837) | LST-491 | [LST-542-class tank landing ship](https://www.wikidata.org/wiki/Q21718887) |
| [AO-5 Neches](https://www.wikidata.org/wiki/Q7872172) | Maumee | [Kanawha-class fleet replenishment oiler](https://www.wikidata.org/wiki/Q19401749) |
| [ATA-210 Catawba](https://www.wikidata.org/wiki/Q4653553) | Sotoyomo | [Diaguita-class fleet tug](https://www.wikidata.org/wiki/Q63967943) |
| [AM / MSO-461 Observer](https://www.wikidata.org/wiki/Q7872384) | Aggressive | [Agile-class minesweeper](https://www.wikidata.org/wiki/Q9361419) |
| [AM / MSO-466 Prime](https://www.wikidata.org/wiki/Q7873100) | Aggressive | [Agile-class minesweeper](https://www.wikidata.org/wiki/Q9361419) |
| [AM / MSO-472 Valor](https://www.wikidata.org/wiki/Q7875007) | Aggressive | [Agile-class minesweeper](https://www.wikidata.org/wiki/Q9361419) |
| [SS-427 Turbot](https://www.wikidata.org/wiki/Q6135878) | Tench | [Balao-class submarine](https://www.wikidata.org/wiki/Q699842) |
| [SS-428 Ulua](https://www.wikidata.org/wiki/Q5234774) | Tench | [Balao-class submarine](https://www.wikidata.org/wiki/Q699842) |

### How this was done

- The class name is the first one in each page's heading or specifications. A converted ship may belong to another class as well.
- Items were found from what matched ships already use, then by label among all Wikidata ship classes.
- Flights of the Arleigh Burke class are counted together.

## Royal Navy names

The tables show what the English Wikipedia dump of December 2026 says. Wikipedia is a lead, not a reference.

The 27 Royal Navy lines, run in batch 93547, end the Navy statement for these ships, citing NavSource. Where NavSource differs from the tables below, the batch follows NavSource:

- **Struck date used** where NavSource gives one, else the sale or handover.
- **Affleck** ends at its sale on 24 January 1947, as it came back to the Navy after being struck.
- **Goodson** ends at its transfer on 9 October 1943. NavSource says it was never commissioned in the US Navy, was torpedoed in June 1944 and did not return.
- **Confiance** ends in 1820, when NavSource says it was abandoned.

Not in the batch, with no NavSource page found: Little Belt, Detroit, Duke of Gloucester, Ambush and Ariel.

### Lend-Lease ships (20)

Built in the US or Canada, lent to the Royal Navy, then returned for disposal. "Proposed end" is the last date the US Navy held the ship, matching the rule used for other ships that left and came back.

| Ship | Went to the Royal Navy | Returned | Proposed end | What happened then |
|---|---|---|---|---|
| [HMS Affleck](https://www.wikidata.org/wiki/Q5631224) ([article](https://en.wikipedia.org/wiki/HMS_Affleck)) | 1943, before commissioning | Aug 1945 | 24 Jan 1947 | sold |
| [HMS Begum](https://www.wikidata.org/wiki/Q5631533) ([article](https://en.wikipedia.org/wiki/HMS_Begum_(D38))) | 2 Aug 1943 | not given | 16 Apr 1947 | sold (struck 19 Jun 1946) |
| [HMS Bentinck](https://www.wikidata.org/wiki/Q5631548) ([article](https://en.wikipedia.org/wiki/HMS_Bentinck_(K314))) | on delivery | 5 Jan 1946 | 26 May 1946 | sold for scrap |
| [HMS Berry](https://www.wikidata.org/wiki/Q5631558) ([article](https://en.wikipedia.org/wiki/HMS_Berry)) | on delivery | after the war | 12 Mar 1946 | struck |
| [HMS Bligh](https://www.wikidata.org/wiki/Q5631601) ([article](https://en.wikipedia.org/wiki/HMS_Bligh)) | on delivery | 17 Oct 1945 | 13 Jun 1946 | sold for scrap |
| [HMS Braithwaite](https://www.wikidata.org/wiki/Q5631652) ([article](https://en.wikipedia.org/wiki/HMS_Braithwaite)) | on delivery | 17 Dec 1945 | 21 Jan 1946 | struck, sold June 1946 |
| [HMS Burges](https://www.wikidata.org/wiki/Q5631713) ([article](https://en.wikipedia.org/wiki/HMS_Burges_(K347))) | 2 Jun 1943 | 27 Feb 1946 | 31 Jul 1947 | sold for scrap (the page is muddled on this date) |
| [HMS Calder](https://www.wikidata.org/wiki/Q5631740) ([article](https://en.wikipedia.org/wiki/HMS_Calder_(K349))) | on delivery | 19 Oct 1945 | 15 Jan 1948 | sold for scrap |
| [HMS Conn](https://www.wikidata.org/wiki/Q5631939) ([article](https://en.wikipedia.org/wiki/HMS_Conn)) | during construction | 26 Nov 1945 | 21 Jan 1948 | sold for scrap |
| [HMS Deane](https://www.wikidata.org/wiki/Q5632087) ([article](https://en.wikipedia.org/wiki/HMS_Deane)) | 1943 | 4 Mar 1946 | 7 Nov 1946 | sold for scrap |
| [HMS Fencer](https://www.wikidata.org/wiki/Q74860) ([article](https://en.wikipedia.org/wiki/HMS_Fencer)) | 27 Feb 1943 | 11 Dec 1946 | 28 Jan 1947 | struck, sold 30 Dec 1947 |
| [HMS Goodson](https://www.wikidata.org/wiki/Q5632595) ([article](https://en.wikipedia.org/wiki/HMS_Goodson)) | 9 Oct 1943 | 21 Oct 1944 | 9 Jan 1947 | sold for scrap |
| [HMS Grindall](https://www.wikidata.org/wiki/Q11713697) ([article](https://en.wikipedia.org/wiki/HMS_Grindall)) | 23 Sep 1943 | 20 Aug 1945 | 1 Nov 1945 | struck, after US service as USS Grindall |
| [HMS Honesty](https://www.wikidata.org/wiki/Q5632813) ([article](https://en.wikipedia.org/wiki/HMS_Honesty)) | 28 May 1943 | 5 Jan 1946 | 10 Dec 1946 | sold, never commissioned in the US Navy |
| [HMS Inglis](https://www.wikidata.org/wiki/Q5632881) ([article](https://en.wikipedia.org/wiki/HMS_Inglis)) | 12 Jan 1944 | 20 Mar 1946 | Sep 1947 | scrapped |
| [HMS Linaria](https://www.wikidata.org/wiki/Q5633133) ([article](https://en.wikipedia.org/wiki/HMS_Linaria)) | 19 Jun 1943 | 27 Jul 1946 | 15 Jan 1948 | sold, never commissioned in the US Navy |
| [HMS Rosebay](https://www.wikidata.org/wiki/Q5634104) ([article](https://en.wikipedia.org/wiki/HMS_Rosebay)) | 28 Jul 1943 | 20 Mar 1946 | 19 Nov 1946 | to the Maritime Commission |
| [HMS Statice](https://www.wikidata.org/wiki/Q5634477) ([article](https://en.wikipedia.org/wiki/HMS_Statice)) | 20 Sep 1943 | 21 Jun 1946 | 7 May 1947 | sold |
| [HMS Tattoo](https://www.wikidata.org/wiki/Q5634573) ([article](https://en.wikipedia.org/wiki/HMS_Tattoo)) | 26 Oct 1943 | Jan 1947 | Mar 1947 | sold to Turkey |
| [HMS Zanzibar](https://www.wikidata.org/wiki/Q5635032) ([article](https://en.wikipedia.org/wiki/HMS_Zanzibar)) | 21 Jun 1944 | 21 May 1946 | 29 Oct 1946 | struck, sold 17 Jun 1947 |

### Borrowed from the Royal Navy (1)

Served in the US Navy as USS Tenacity.

| Ship | Proposed end | Why |
|---|---|---|
| [HMS Candytuft](https://www.wikidata.org/wiki/Q12804976) ([article](https://en.wikipedia.org/wiki/HMS_Candytuft_(K09))) | 22 Aug 1945 | returned to the Royal Navy |

### British ships the US captured and used (8)

The end is when US service stopped.

| Ship | Proposed end | Why |
|---|---|---|
| [HMS Alert](https://www.wikidata.org/wiki/Q65063623) ([article](https://en.wikipedia.org/wiki/HMS_Alert_(1804))) | 1829 | broken up by the US Navy |
| [HMS Chippeway](https://www.wikidata.org/wiki/Q5631880) ([article](https://en.wikipedia.org/wiki/HMS_Chippeway)) | Dec 1813 | burned by the British |
| [HMS Confiance](https://www.wikidata.org/wiki/Q5631935) ([article](https://en.wikipedia.org/wiki/HMS_Confiance_(1814))) | 1825 | hulk sold; the infobox says abandoned and sunk in 1820 |
| [HMS Detroit](https://www.wikidata.org/wiki/Q5632117) ([article](https://en.wikipedia.org/wiki/HMS_Detroit_(1812))) | 9 Oct 1812 | grounded and burnt after recapture |
| [HMS Duke of Gloucester](https://www.wikidata.org/wiki/Q5632216) ([article](https://en.wikipedia.org/wiki/HMS_Duke_of_Gloucester_(1807))) | 29 May 1813 | burned by the British |
| [HMS Epervier](https://www.wikidata.org/wiki/Q614369) ([article](https://en.wikipedia.org/wiki/HMS_Epervier_(1812))) | 1815 | disappeared in July or August |
| [HMS Little Belt](https://www.wikidata.org/wiki/Q1565021) ([article](https://en.wikipedia.org/wiki/HMS_Little_Belt_(1812))) | Dec 1813 | burnt by the British |
| [HMS Linnet (1814)](https://www.wikidata.org/wiki/Q5633138) ([article](https://en.wikipedia.org/wiki/HMS_Linnet_(1814))) | 1825 | sold |

### Continental Navy and early gunboats (3)

The Continental Navy came before the US Navy, so check these should be under it at all.

| Ship | Proposed end | Why |
|---|---|---|
| [HMS Ambush](https://www.wikidata.org/wiki/Q5631302) ([article](https://en.wikipedia.org/wiki/HMS_Ambush_(1814))) | 14 Dec 1814 | US Gunboat No. 5, captured by the British |
| [HMS Diligent](https://www.wikidata.org/wiki/Q22570288) ([article](https://en.wikipedia.org/wiki/HMS_Diligent_(1777))) | 14 Aug 1779 | Continental Navy brig, burnt to avoid capture |
| [HMS Ariel](https://www.wikidata.org/wiki/Q5631410) ([article](https://en.wikipedia.org/wiki/HMS_Ariel_(1777))) | June 1781 | French ship lent to the Continental Navy from October 1780 |

### No US Navy service found (9)

An end date would be wrong for these. The fix would be to remove or deprecate the operator statement, which needs your say-so.

| Ship | What the page shows |
|---|---|
| [HMS Atalanta](https://www.wikidata.org/wiki/Q5631443) ([article](https://en.wikipedia.org/wiki/HMS_Atalanta_(1814))) | American privateer schooner Siro, captured by the British |
| [HMS Columbia](https://www.wikidata.org/wiki/Q107418514) ([article](https://en.wikipedia.org/wiki/HMS_Columbia_(1812))) | American privateer Curlew, captured by the British |
| [HMS Pictou](https://www.wikidata.org/wiki/Q1565193) ([article](https://en.wikipedia.org/wiki/HMS_Pictou_(1814))) | American privateer Zebra, captured by the British |
| [HMS Highflyer](https://www.wikidata.org/wiki/Q5632779) ([article](https://en.wikipedia.org/wiki/HMS_Highflyer_(1813))) | American privateer, captured by the British |
| [HMS Linnet (1806)](https://www.wikidata.org/wiki/Q5633137) ([article](https://en.wikipedia.org/wiki/HMS_Linnet_(1806))) | British cutter, later the American privateer Bunkers Hill |
| [HMS Loyalist](https://www.wikidata.org/wiki/Q5633203) ([article](https://en.wikipedia.org/wiki/HMS_Loyalist_(1779))) | Connecticut State Navy ship Oliver Cromwell, captured 1779 |
| [HMS Walney](https://www.wikidata.org/wiki/Q5634898) ([article](https://en.wikipedia.org/wiki/USCGC_Sebago_(1930))) | US Coast Guard cutter Sebago, lent to the Royal Navy in 1941 |
| [HMS Florizel](https://www.wikidata.org/wiki/Q16974862) ([article](https://en.wikipedia.org/wiki/HMS_Florizel)) | built for the Royal Navy under Lend-Lease; the page shows no US commission |
| [HMS Saint Lucia](https://www.wikidata.org/wiki/Q5634167) ([article](https://en.wikipedia.org/wiki/HMS_Saint_Lucia)) | former French schooner; the US-flag infobox on the page shows no navy service |

### No article (1)

- [HMS Shiel](https://www.wikidata.org/wiki/Q130583272)

## Ships still in the data file that probably should not be

Grouped by reason. Each ship is in the first group that fits. Only ships still in `data/wikidata/us_navy.csv` are listed, and only where no unrun file already ends their Navy statement: those ships will drop out after the batch and are counted at the end. Nothing here is a batch line; each ship still needs a source for a date.

| Reason | Still in the file, no pending line | Pending in an unrun file |
|---|---|---|
| The register says it is gone | 2 | 0 |
| Belongs to Military Sealift Command | 37 | 91 |
| Royal Navy names | 12 | 3 |
| Built before 1900, with no leaving date on record | 196 | 273 |
| Built 1900 to 1945, with no leaving date on record | 189 | 671 |
| Built 1946 to 1991, with no leaving date on record | 8 | 61 |

Total still listed: **444**. Not listed: 236 current ships in the register, 37 others from 1992 on, and 413 with no date. One hundred and seventy-eight more ships with pending fixes are listed in their own section at the end. Some of those are probably stale too.

### 1. The register says it is gone (2)

The online Naval Vessel Register lists the same name and hull as stricken or disposed of. Strongest evidence on this list.

- [SS Cape Mohican](https://www.wikidata.org/wiki/Q7393327): AKR 5065: [register](https://www.nvr.navy.mil/nvr/getHull.htm?shipId=129) says disposed
- [SS Keystone State](https://www.wikidata.org/wiki/Q7393924): ACS 1: [register](https://www.nvr.navy.mil/nvr/getHull.htm?shipId=1316) says disposed

### 2. Belongs to Military Sealift Command (37)

USNS or T- hull. MSC is a separate fleet, so these should not be on the US Navy item.

Pending in: `next_danfs_quickstatements.txt` (4), `next_unmatched_more_quickstatements.txt` (1), `next_wikipedia_quickstatements.txt` (70)

- [USNS Asterion](https://www.wikidata.org/wiki/Q7866498): 1944
- [USNS Balboa](https://www.wikidata.org/wiki/Q124250345): no date
- [USNS Bald Eagle](https://www.wikidata.org/wiki/Q7866499): 1942
- [USNS Bethesda](https://www.wikidata.org/wiki/Q122852975): no date
- [USNS Clarksburg](https://www.wikidata.org/wiki/Q11706323): 1945
- [USNS Coastal Crusader](https://www.wikidata.org/wiki/Q7866525): 1945
- [USNS Coastal Sentry](https://www.wikidata.org/wiki/Q7866526): 1944
- [USNS Courier](https://www.wikidata.org/wiki/Q7866533): 1961
- [USNS Cumberland](https://www.wikidata.org/wiki/Q7866535): 1944
- [USNS David C. Shanks](https://www.wikidata.org/wiki/Q7866538): no date
- [USNS General Maurice Rose](https://www.wikidata.org/wiki/Q112008617): no date
- [USNS General Simon B. Buckner](https://www.wikidata.org/wiki/Q110884369): no date
- [USNS George W. Goethals](https://www.wikidata.org/wiki/Q7866549): 1941
- [USNS Gyre](https://www.wikidata.org/wiki/Q7866561): 1972
- [USNS Henry Gibbins](https://www.wikidata.org/wiki/Q7866569): 1941
- [USNS Marine Adder](https://www.wikidata.org/wiki/Q7866605): 1945
- [USNS Milford](https://www.wikidata.org/wiki/Q11706321): 1945
- [USNS Mission Buenaventura](https://www.wikidata.org/wiki/Q7866618): 1944
- [USNS Mission San Carlos](https://www.wikidata.org/wiki/Q7866628): 1943
- [USNS Mission San Gabriel](https://www.wikidata.org/wiki/Q7866632): 1944
- [USNS Mission San Rafael](https://www.wikidata.org/wiki/Q7866640): 1943
- [USNS Mission Santa Cruz](https://www.wikidata.org/wiki/Q7866645): 1943
- [USNS Mission Solano](https://www.wikidata.org/wiki/Q7866648): 1943
- [USNS Mission Soledad](https://www.wikidata.org/wiki/Q7866649): 1943
- [USNS Navajo](https://www.wikidata.org/wiki/Q72669648): no date
- [USNS Potomac](https://www.wikidata.org/wiki/Q7866676): no date
- [USNS Prevail](https://www.wikidata.org/wiki/Q7866677): 1985
- [USNS Private Frank J. Petrarca](https://www.wikidata.org/wiki/Q7866679): 1945
- [USNS Private Jose F. Valdez](https://www.wikidata.org/wiki/Q11676458): 1944
- [USNS Rincon](https://www.wikidata.org/wiki/Q7866697): 1945
- [USNS Rollins](https://www.wikidata.org/wiki/Q7866701): 1945
- [USNS Sgt. George D Keathley](https://www.wikidata.org/wiki/Q7866716): 1944
- [USNS Sgt. George Peterson](https://www.wikidata.org/wiki/Q7866717): 1945
- [USNS Sword Knot](https://www.wikidata.org/wiki/Q7866742): 1945
- [USNS Timber Hitch](https://www.wikidata.org/wiki/Q7866747): 1944
- [USNS Twin Falls](https://www.wikidata.org/wiki/Q7866752): 1944
- [USNS Vela](https://www.wikidata.org/wiki/Q7866753): 1944

### 3. Royal Navy names (12)

Many did serve. See the Royal Navy section below for what each article shows.

Pending in: `next_wikipedia_quickstatements.txt` (3)

- [HMS Ambush](https://www.wikidata.org/wiki/Q5631302): Royal Navy name
- [HMS Atalanta](https://www.wikidata.org/wiki/Q5631443): Royal Navy name
- [HMS Columbia](https://www.wikidata.org/wiki/Q107418514): Royal Navy name
- [HMS Detroit](https://www.wikidata.org/wiki/Q5632117): Royal Navy name
- [HMS Florizel](https://www.wikidata.org/wiki/Q16974862): Royal Navy name
- [HMS Highflyer](https://www.wikidata.org/wiki/Q5632779): Royal Navy name
- [HMS Linnet](https://www.wikidata.org/wiki/Q5633137): Royal Navy name
- [HMS Loyalist](https://www.wikidata.org/wiki/Q5633203): Royal Navy name
- [HMS Pictou](https://www.wikidata.org/wiki/Q1565193): Royal Navy name
- [HMS Saint Lucia](https://www.wikidata.org/wiki/Q5634167): Royal Navy name
- [HMS Shiel](https://www.wikidata.org/wiki/Q130583272): Royal Navy name
- [HMS Walney](https://www.wikidata.org/wiki/Q5634898): Royal Navy name

### 4. Built before 1900, with no leaving date on record (196)

Not among the register's commissioned ships, and nothing else is known about its leaving. Most of these were gone long ago. The year is the earliest on record.

Pending in: `next_danfs_quickstatements.txt` (9), `next_sp_quickstatements.txt` (1), `next_unmatched_more_quickstatements.txt` (9), `next_wikipedia_quickstatements.txt` (229)

- [Turtle](https://www.wikidata.org/wiki/Q758540): 1775
- [USS Hannah](https://www.wikidata.org/wiki/Q7869995): 1775
- [USS Hornet](https://www.wikidata.org/wiki/Q2347010): 1775
- [USS Warren](https://www.wikidata.org/wiki/Q7875283): 1775
- [USS Washington](https://www.wikidata.org/wiki/Q7875302): 1775
- [USS Boston](https://www.wikidata.org/wiki/Q1893673): 1776
- [USS Delaware](https://www.wikidata.org/wiki/Q7868808): 1776
- [USS Hancock](https://www.wikidata.org/wiki/Q7869991): 1776
- [USS Lady Washington](https://www.wikidata.org/wiki/Q11664963): 1776
- [USS New Haven](https://www.wikidata.org/wiki/Q7872230): 1776
- [USS Providence](https://www.wikidata.org/wiki/Q7873132): 1776
- [USS Providence](https://www.wikidata.org/wiki/Q7873134): 1776
- [USS Randolph](https://www.wikidata.org/wiki/Q7873279): 1776
- [USS Sachem](https://www.wikidata.org/wiki/Q7873716): 1776
- [USS Spitfire](https://www.wikidata.org/wiki/Q7874304): 1776
- [USS Washington](https://www.wikidata.org/wiki/Q7875304): 1776
- [USS Yankee Hero](https://www.wikidata.org/wiki/Q7875695): 1776
- [USS Congress](https://www.wikidata.org/wiki/Q7868522): 1777
- [USS Dolphin](https://www.wikidata.org/wiki/Q7868898): 1777
- [USS Effingham](https://www.wikidata.org/wiki/Q9364097): 1777
- [USS Alliance](https://www.wikidata.org/wiki/Q7867222): 1778
- [USS Confederacy](https://www.wikidata.org/wiki/Q7868516): 1778
- [USS Deane](https://www.wikidata.org/wiki/Q7868788): 1778
- [Defence](https://www.wikidata.org/wiki/Q5251142): 1779
- [USS Active](https://www.wikidata.org/wiki/Q7867015): 1779
- [USS Saratoga](https://www.wikidata.org/wiki/Q7873858): 1780
- [USS America](https://www.wikidata.org/wiki/Q7867270): 1782
- [USS Bourbon](https://www.wikidata.org/wiki/Q7867805): 1783
- [USS St. Mary's](https://www.wikidata.org/wiki/Q7874336): 1797
- [USS Baltimore](https://www.wikidata.org/wiki/Q2479290): 1798
- [USS Essex](https://www.wikidata.org/wiki/Q461843): 1798
- [USS Portsmouth](https://www.wikidata.org/wiki/Q3547435): 1798
- [USS Richmond](https://www.wikidata.org/wiki/Q3547444): 1798
- [USS Congress](https://www.wikidata.org/wiki/Q931229): 1799
- [USS Experiment](https://www.wikidata.org/wiki/Q2339911): 1799
- [USS Patapsco](https://www.wikidata.org/wiki/Q3547432): 1799
- [Bonetta](https://www.wikidata.org/wiki/Q85748186): 1800
- [USS President](https://www.wikidata.org/wiki/Q644880): 1800
- [USS Argus](https://www.wikidata.org/wiki/Q3547372): 1803
- [USS Marietta](https://www.wikidata.org/wiki/Q7871536): 1805
- [USS Vengeance](https://www.wikidata.org/wiki/Q7875054): 1805
- [USS Cyane](https://www.wikidata.org/wiki/Q1564562): 1806
- [USS Viper](https://www.wikidata.org/wiki/Q7875116): 1806
- [USS Comet](https://www.wikidata.org/wiki/Q7868473): 1810
- [Fanny](https://www.wikidata.org/wiki/Q5434000): 1812
- [USS Eagle](https://www.wikidata.org/wiki/Q7869009): 1812
- [USS Growler](https://www.wikidata.org/wiki/Q7869886): 1812
- [USS Louisiana](https://www.wikidata.org/wiki/Q7871345): 1812
- [USS Ohio](https://www.wikidata.org/wiki/Q7872413): 1812
- [USS Sea Horse](https://www.wikidata.org/wiki/Q7873963): 1812
- [USS Detroit](https://www.wikidata.org/wiki/Q7868852): 1813
- [USS Erie](https://www.wikidata.org/wiki/Q7869207): 1813
- [USS Frances](https://www.wikidata.org/wiki/Q7869472): 1813
- [USS Frolic](https://www.wikidata.org/wiki/Q6311902): 1813
- [USS General Pike](https://www.wikidata.org/wiki/Q7869642): 1813
- [USS Niagara](https://www.wikidata.org/wiki/Q7872265): 1813
- [USS Ontario](https://www.wikidata.org/wiki/Q7872451): 1813
- [USS Scorpion](https://www.wikidata.org/wiki/Q7873923): 1813
- [USS Sylph](https://www.wikidata.org/wiki/Q7874544): 1813
- [USS Washington](https://www.wikidata.org/wiki/Q7875309): 1813
- [USS Wasp](https://www.wikidata.org/wiki/Q9364230): 1813
- [USS Chippewa](https://www.wikidata.org/wiki/Q7868340): 1814
- [USS Eagle](https://www.wikidata.org/wiki/Q7869010): 1814
- [USS Java](https://www.wikidata.org/wiki/Q11667047): 1814
- [USS Jefferson](https://www.wikidata.org/wiki/Q7870524): 1814
- [USS Jones](https://www.wikidata.org/wiki/Q7870586): 1814
- [USS Mohawk](https://www.wikidata.org/wiki/Q7871892): 1814
- [USS Saratoga](https://www.wikidata.org/wiki/Q11671089): 1814
- [USS Superior](https://www.wikidata.org/wiki/Q7874477): 1814
- [USS Franklin](https://www.wikidata.org/wiki/Q7869488): 1815
- [USS Alligator](https://www.wikidata.org/wiki/Q7867228): 1820
- [USS New York](https://www.wikidata.org/wiki/Q7872244): 1820
- [USS Porpoise](https://www.wikidata.org/wiki/Q637355): 1820
- [USS Dolphin](https://www.wikidata.org/wiki/Q3015131): 1821
- [USS Shark](https://www.wikidata.org/wiki/Q7874070): 1821
- [USS Ferret](https://www.wikidata.org/wiki/Q16222881): 1822
- [USS Virginia](https://www.wikidata.org/wiki/Q7875123): 1825
- [USS Hudson](https://www.wikidata.org/wiki/Q7870278): 1826
- [USS Natchez](https://www.wikidata.org/wiki/Q7872131): 1827
- [USS Experiment](https://www.wikidata.org/wiki/Q4680606): 1832
- [USS Columbia](https://www.wikidata.org/wiki/Q11654117): 1836
- [USS Pioneer](https://www.wikidata.org/wiki/Q7872910): 1836
- [USS Pennsylvania](https://www.wikidata.org/wiki/Q1414955): 1837
- [Iowa](https://www.wikidata.org/wiki/Q6064232): 1838
- [USS Alabama](https://www.wikidata.org/wiki/Q7867118): 1838
- [USS Nautilus](https://www.wikidata.org/wiki/Q4052257): 1838
- [USS Bainbridge](https://www.wikidata.org/wiki/Q1603655): 1842
- [USS Raritan](https://www.wikidata.org/wiki/Q7873293): 1843
- [USS St. Mary's](https://www.wikidata.org/wiki/Q7874337): 1844
- [USS Water Witch](https://www.wikidata.org/wiki/Q7875334): 1845
- [USS Mount Washington](https://www.wikidata.org/wiki/Q11703529): 1846
- [USS Union](https://www.wikidata.org/wiki/Q7874979): 1846
- [Libertad](https://www.wikidata.org/wiki/Q16242503): 1847
- [USS Admittance](https://www.wikidata.org/wiki/Q11671872): 1847
- [USS Advance](https://www.wikidata.org/wiki/Q7867069): 1847
- [USS Corwin](https://www.wikidata.org/wiki/Q7868592): 1849
- [USS Rescue](https://www.wikidata.org/wiki/Q7873402): 1850
- [CSS Nashville](https://www.wikidata.org/wiki/Q5014326): 1853
- [SS Republic](https://www.wikidata.org/wiki/Q471944): 1853
- [CSS Patrick Henry](https://www.wikidata.org/wiki/Q5014335): 1859
- [USS Cherokee](https://www.wikidata.org/wiki/Q7868280): 1859
- [Era No. 5](https://www.wikidata.org/wiki/Q5384780): 1860
- [USS Jeannette](https://www.wikidata.org/wiki/Q2713398): 1860
- [CSS Louisiana](https://www.wikidata.org/wiki/Q5014311): 1861
- [USS Antelope](https://www.wikidata.org/wiki/Q7867322): 1861
- [USS Arthur](https://www.wikidata.org/wiki/Q7867436): 1861
- [USS Clifton](https://www.wikidata.org/wiki/Q7868402): 1861
- [USS Dart](https://www.wikidata.org/wiki/Q7868742): 1861
- [USS Henry Andrew](https://www.wikidata.org/wiki/Q7870116): 1861
- [USS Kingfisher](https://www.wikidata.org/wiki/Q7870803): 1861
- [USS Mound City](https://www.wikidata.org/wiki/Q4548346): 1861
- [USS New England](https://www.wikidata.org/wiki/Q7872222): 1861
- [USS Noble](https://www.wikidata.org/wiki/Q7872311): 1861
- [USS Orion](https://www.wikidata.org/wiki/Q16250543): 1861
- [USS Patriot](https://www.wikidata.org/wiki/Q7872698): 1861
- [USS Phoenix](https://www.wikidata.org/wiki/Q7872856): 1861
- [USS Potomac](https://www.wikidata.org/wiki/Q7873050): 1861
- [USS Reliance](https://www.wikidata.org/wiki/Q7873374): 1861
- [USS Restless](https://www.wikidata.org/wiki/Q7873414): 1861
- [USS Sam Houston](https://www.wikidata.org/wiki/Q7873767): 1861
- [USS Sarah and Caroline](https://www.wikidata.org/wiki/Q11704215): 1861
- [USS Shepherd Knapp](https://www.wikidata.org/wiki/Q11704232): 1861
- [USS Stephen Young](https://www.wikidata.org/wiki/Q16900700): 1861
- [USS Timor](https://www.wikidata.org/wiki/Q16889791): 1861
- [USS Wissahickon](https://www.wikidata.org/wiki/Q7875620): 1861
- [USS Breaker](https://www.wikidata.org/wiki/Q7867841): 1862
- [USS Colonel Kinsman](https://www.wikidata.org/wiki/Q7868448): 1862
- [USS Mingo](https://www.wikidata.org/wiki/Q7871830): 1862
- [USS Pansy](https://www.wikidata.org/wiki/Q7872642): 1862
- [USS Sallie Wood](https://www.wikidata.org/wiki/Q7873755): 1862
- [USS Sangamon](https://www.wikidata.org/wiki/Q7873828): 1862
- [USS Velocity](https://www.wikidata.org/wiki/Q7875044): 1862
- [Bronenosets](https://www.wikidata.org/wiki/Q7382228): 1863
- [Intelligent Whale](https://www.wikidata.org/wiki/Q1520677): 1863
- [Russian monitor Edinorog](https://www.wikidata.org/wiki/Q7382230): 1863
- [Russian monitor Koldun](https://www.wikidata.org/wiki/Q7382229): 1863
- [Russian monitor Latnik](https://www.wikidata.org/wiki/Q7382231): 1863
- [Russian monitor Lava](https://www.wikidata.org/wiki/Q7382234): 1863
- [Russian monitor Perun](https://www.wikidata.org/wiki/Q7382236): 1863
- [Russian monitor Strelets](https://www.wikidata.org/wiki/Q7382241): 1863
- [Russian monitor Tifon](https://www.wikidata.org/wiki/Q7382239): 1863
- [Russian monitor Uragan](https://www.wikidata.org/wiki/Q7382240): 1863
- [Russian monitor Veschun](https://www.wikidata.org/wiki/Q11711401): 1863
- [USS Algonquin](https://www.wikidata.org/wiki/Q7867201): 1863
- [USS Julia](https://www.wikidata.org/wiki/Q11703646): 1863
- [USS Ontario](https://www.wikidata.org/wiki/Q7872452): 1863
- [USS Queen City](https://www.wikidata.org/wiki/Q7873184): 1863
- [USS Snowdrop](https://www.wikidata.org/wiki/Q3544649): 1863
- [USS Tahgayuta](https://www.wikidata.org/wiki/Q7874574): 1863
- [USS Two Sisters](https://www.wikidata.org/wiki/Q7874938): 1863
- [USS Wave](https://www.wikidata.org/wiki/Q7875358): 1863
- [River Queen](https://www.wikidata.org/wiki/Q3433489): 1864
- [USS Catawba](https://www.wikidata.org/wiki/Q7868151): 1864
- [USS Emerald](https://www.wikidata.org/wiki/Q11705018): 1864
- [USS Keosauqua](https://www.wikidata.org/wiki/Q11705983): 1864
- [USS Napa](https://www.wikidata.org/wiki/Q7872105): 1864
- [USS Naubuc](https://www.wikidata.org/wiki/Q7872144): 1864
- [USS Polaris](https://www.wikidata.org/wiki/Q7872812): 1864
- [USS Puritan](https://www.wikidata.org/wiki/Q7873158): 1864
- [USS Spuyten Duyvil](https://www.wikidata.org/wiki/Q7874322): 1864
- [USS Swift](https://www.wikidata.org/wiki/Q7874538): 1864
- [USS Winnipec](https://www.wikidata.org/wiki/Q7875603): 1864
- [USS Ashuelot](https://www.wikidata.org/wiki/Q7867451): 1865
- [USS Isaac N. Seymour](https://www.wikidata.org/wiki/Q7870432): 1865
- [USS Koka](https://www.wikidata.org/wiki/Q7870850): 1865
- [USS Leyden](https://www.wikidata.org/wiki/Q7871249): 1865
- [USS Neshaminy](https://www.wikidata.org/wiki/Q7872203): 1865
- [USS Nina](https://www.wikidata.org/wiki/Q7872294): 1865
- [USS Suncook](https://www.wikidata.org/wiki/Q7874466): 1865
- [USS Waxsaw](https://www.wikidata.org/wiki/Q7875368): 1865
- [USS Willamette](https://www.wikidata.org/wiki/Q7875523): 1865
- [USS Antietam](https://www.wikidata.org/wiki/Q7867326): 1869
- [USC&GS Arago](https://www.wikidata.org/wiki/Q7865920): 1871
- [USS Albert Gallatin](https://www.wikidata.org/wiki/Q7867165): 1871
- [USS Tigress](https://www.wikidata.org/wiki/Q7874757): 1871
- [SS Pennsylvania](https://www.wikidata.org/wiki/Q7394194): 1872
- [USS Mistletoe](https://www.wikidata.org/wiki/Q7871869): 1872
- [SS Indiana](https://www.wikidata.org/wiki/Q7393850): 1873
- [USS Arctic](https://www.wikidata.org/wiki/Q11713831): 1873
- [SS City of Peking](https://www.wikidata.org/wiki/Q7393386): 1874
- [USC&GS Eagre](https://www.wikidata.org/wiki/Q11706197): 1875
- [USS Vandalia](https://www.wikidata.org/wiki/Q7875026): 1876
- [Holland I](https://www.wikidata.org/wiki/Q5880982): 1878
- [USS Rodgers](https://www.wikidata.org/wiki/Q7873533): 1879
- [Holland III](https://www.wikidata.org/wiki/Q5880984): 1883
- [USC&GS Carlile P. Patterson](https://www.wikidata.org/wiki/Q7865923): 1884
- [Ambrose Light](https://www.wikidata.org/wiki/Q4741816): 1885
- [Callao](https://www.wikidata.org/wiki/Q7573398): 1888
- [City of Seattle](https://www.wikidata.org/wiki/Q5123910): 1888
- [USS Harvard](https://www.wikidata.org/wiki/Q7870044): 1888
- [USS Yale](https://www.wikidata.org/wiki/Q7875686): 1888
- [SS Northwestern](https://www.wikidata.org/wiki/Q17510986): 1889
- [USS Merrimac](https://www.wikidata.org/wiki/Q7871744): 1894
- [USS Plunger](https://www.wikidata.org/wiki/Q7872953): 1897
- [Retvizan](https://www.wikidata.org/wiki/Q2032888): 1899
- [USS Saranac](https://www.wikidata.org/wiki/Q7873854): 1899

### 5. Built 1900 to 1945, with no leaving date on record (189)

Not among the register's commissioned ships, and nothing else is known about its leaving. The year is the earliest on record.

Pending in: `next_danfs_quickstatements.txt` (36), `next_unmatched_more_quickstatements.txt` (76), `next_sp_quickstatements.txt` (175), `next_wikipedia_quickstatements.txt` (311)

- [Sue H. Elmore](https://www.wikidata.org/wiki/Q18155543): 1900
- [USS General W. C. Gorgas](https://www.wikidata.org/wiki/Q786453): 1901
- [USS Despatch](https://www.wikidata.org/wiki/Q7868846): 1902
- [USS Republic](https://www.wikidata.org/wiki/Q1676983): 1903
- [SS Prinz Eitel Friedrich](https://www.wikidata.org/wiki/Q320975): 1904
- [USS Dewey](https://www.wikidata.org/wiki/Q7868863): 1905
- [USS Tigress](https://www.wikidata.org/wiki/Q7874758): 1905
- [USS Carolina](https://www.wikidata.org/wiki/Q7868096): 1906
- [Yankee](https://www.wikidata.org/wiki/Q8048729): 1907
- [SS Cleveland](https://www.wikidata.org/wiki/Q1100677): 1908
- [Metapan](https://www.wikidata.org/wiki/Q124031750): 1909
- [ARA Moreno](https://www.wikidata.org/wiki/Q9565): 1910
- [SS Registan](https://www.wikidata.org/wiki/Q17183247): 1910
- [Ōmi Maru](https://www.wikidata.org/wiki/Q8081612): 1912
- [Adventuress](https://www.wikidata.org/wiki/Q2825403): 1913
- [SS Washingtonian](https://www.wikidata.org/wiki/Q7394527): 1913
- [Chilean submarine Rucumilla](https://www.wikidata.org/wiki/Q4299625): 1915
- [USS Maui](https://www.wikidata.org/wiki/Q7871611): 1916
- [SS Black Osprey](https://www.wikidata.org/wiki/Q11705866): 1917
- [USC&GS Surveyor](https://www.wikidata.org/wiki/Q11706059): 1917
- [USS A-1](https://www.wikidata.org/wiki/Q3544619): 1917
- [USS Advance](https://www.wikidata.org/wiki/Q11702436): 1917
- [USS Nedeva II](https://www.wikidata.org/wiki/Q11706095): 1917
- [USS Olympic](https://www.wikidata.org/wiki/Q7872427): 1917
- [USS Ora](https://www.wikidata.org/wiki/Q7872465): 1917
- [USS Patrol](https://www.wikidata.org/wiki/Q7872703): 1917
- [USS SC-142](https://www.wikidata.org/wiki/Q7873658): 1917
- [Huron](https://www.wikidata.org/wiki/Q7892543): 1918
- [ORP Jastrząb](https://www.wikidata.org/wiki/Q7072942): 1918
- [SS David C. Reid](https://www.wikidata.org/wiki/Q7393463): 1918
- [SS Edenton](https://www.wikidata.org/wiki/Q7393521): 1918
- [SS Empire Barracuda](https://www.wikidata.org/wiki/Q7393570): 1918
- [SS West Cressey](https://www.wikidata.org/wiki/Q7394532): 1918
- [SS West Elcajon](https://www.wikidata.org/wiki/Q7394531): 1918
- [SS West Eldara](https://www.wikidata.org/wiki/Q7394533): 1918
- [SS West Hosokie](https://www.wikidata.org/wiki/Q7394535): 1918
- [SS West Humhaw](https://www.wikidata.org/wiki/Q7394536): 1918
- [SS West Loquassuck](https://www.wikidata.org/wiki/Q7394538): 1918
- [Seisho Maru](https://www.wikidata.org/wiki/Q7446943): 1918
- [USS Domino](https://www.wikidata.org/wiki/Q7868909): 1918
- [USS Grebe](https://www.wikidata.org/wiki/Q11682373): 1918
- [USS Hurst](https://www.wikidata.org/wiki/Q11705675): 1918
- [USS Ozette](https://www.wikidata.org/wiki/Q7872565): 1918
- [USS Resolute](https://www.wikidata.org/wiki/Q7873411): 1918
- [USS St. Mihiel](https://www.wikidata.org/wiki/Q7874341): 1918
- [SS City of Flint](https://www.wikidata.org/wiki/Q7393374): 1919
- [SS Palo Alto](https://www.wikidata.org/wiki/Q2048338): 1919
- [SS Robin Moor](https://www.wikidata.org/wiki/Q7394300): 1919
- [Tōfuku Maru](https://www.wikidata.org/wiki/Q7813012): 1919
- [USS Eagle 56](https://www.wikidata.org/wiki/Q7869014): 1919
- [Lyndonia](https://www.wikidata.org/wiki/Q11713846): 1920
- [SS Empire Arrow](https://www.wikidata.org/wiki/Q7393555): 1920
- [SS Papoose](https://www.wikidata.org/wiki/Q7394180): 1920
- [SS Peralta](https://www.wikidata.org/wiki/Q7394197): 1921
- [SS Rakuyō Maru](https://www.wikidata.org/wiki/Q7394267): 1921
- [USS Canandaigua](https://www.wikidata.org/wiki/Q7868036): 1922
- [USS Constellation](https://www.wikidata.org/wiki/Q9364084): 1923
- [SS Montevideo Maru](https://www.wikidata.org/wiki/Q7394081): 1926
- [SS Exodus](https://www.wikidata.org/wiki/Q1384118): 1928
- [SS Ural Maru](https://www.wikidata.org/wiki/Q7394492): 1928
- [K-1](https://www.wikidata.org/wiki/Q6322525): 1929
- [Shearwater](https://www.wikidata.org/wiki/Q7492220): 1929
- [Yasukuni Maru](https://www.wikidata.org/wiki/Q8050027): 1929
- [Kinai Maru](https://www.wikidata.org/wiki/Q6410353): 1930
- [Ryoyo Maru](https://www.wikidata.org/wiki/Q7385347): 1930
- [Schooner Black Douglas](https://www.wikidata.org/wiki/Q7432739): 1930
- [SS Antigua](https://www.wikidata.org/wiki/Q16222767): 1931
- [Trabajador](https://www.wikidata.org/wiki/Q16224123): 1931
- [Nankai Maru](https://www.wikidata.org/wiki/Q6963727): 1932
- [Japanese submarine I-73](https://www.wikidata.org/wiki/Q11379200): 1935
- [NRP Sagres](https://www.wikidata.org/wiki/Q604597): 1936
- [S/Y Manitou](https://www.wikidata.org/wiki/Q16048284): 1937
- [Japanese minelayer Aotaka](https://www.wikidata.org/wiki/Q6158829): 1938
- [Japanese minelayer Hatsutaka](https://www.wikidata.org/wiki/Q11396606): 1938
- [Japanese submarine I-23](https://www.wikidata.org/wiki/Q11379203): 1938
- [Michel](https://www.wikidata.org/wiki/Q571358): 1939
- [U-505](https://www.wikidata.org/wiki/Q698787): 1939
- [Japanese submarine I-28](https://www.wikidata.org/wiki/Q4386735): 1940
- [USS Hobson](https://www.wikidata.org/wiki/Q3180685): 1940
- [John B. Caddell](https://www.wikidata.org/wiki/Q6219861): 1941
- [Mayasan Maru](https://www.wikidata.org/wiki/Q6796875): 1941
- [Motor Torpedo Boat PT-59](https://www.wikidata.org/wiki/Q6918162): 1941
- [RV Calypso](https://www.wikidata.org/wiki/Q1027849): 1941
- [SS Abraham Clark](https://www.wikidata.org/wiki/Q7393111): 1941
- [SS Benjamin Harrison](https://www.wikidata.org/wiki/Q7393247): 1941
- [SS Gyōkū Maru](https://www.wikidata.org/wiki/Q7393777): 1941
- [SS Meriwether Lewis](https://www.wikidata.org/wiki/Q7394047): 1941
- [SS Star of Oregon](https://www.wikidata.org/wiki/Q7394412): 1941
- [SS Timothy Pickering](https://www.wikidata.org/wiki/Q7394457): 1941
- [SS Zachary Taylor](https://www.wikidata.org/wiki/Q7394576): 1941
- [U-1228](https://www.wikidata.org/wiki/Q3551958): 1941
- [USS Frederick Funston](https://www.wikidata.org/wiki/Q7869495): 1941
- [USS Ideal](https://www.wikidata.org/wiki/Q7870350): 1941
- [USS PGM-1](https://www.wikidata.org/wiki/Q7872601): 1941
- [USS Pocahontas](https://www.wikidata.org/wiki/Q7872966): 1941
- [USS Wabaquasset](https://www.wikidata.org/wiki/Q7875177): 1941
- [Yankee Clipper](https://www.wikidata.org/wiki/Q30079714): 1941
- [Camanche](https://www.wikidata.org/wiki/Q5024924): 1942
- [French aircraft carrier La Fayette](https://www.wikidata.org/wiki/Q15054061): 1942
- [MS Sunnhordland](https://www.wikidata.org/wiki/Q1526963): 1942
- [MV Cape Pine](https://www.wikidata.org/wiki/Q5635487): 1942
- [Ro-45](https://www.wikidata.org/wiki/Q6159089): 1942
- [SS Abner Doubleday](https://www.wikidata.org/wiki/Q7393110): 1942
- [SS Amelia Earhart](https://www.wikidata.org/wiki/Q7393158): 1942
- [SS Booker T. Washington](https://www.wikidata.org/wiki/Q7393262): 1942
- [SS Clara Barton](https://www.wikidata.org/wiki/Q7393408): 1942
- [SS Daniel Webster](https://www.wikidata.org/wiki/Q7393457): 1942
- [SS George E. Badger](https://www.wikidata.org/wiki/Q7393739): 1942
- [SS James Longstreet](https://www.wikidata.org/wiki/Q7393888): 1942
- [SS John Harvey](https://www.wikidata.org/wiki/Q7393901): 1942
- [SS Paul Hamilton](https://www.wikidata.org/wiki/Q7394190): 1942
- [SS Schenectady](https://www.wikidata.org/wiki/Q3023231): 1942
- [SS Thomas Heyward](https://www.wikidata.org/wiki/Q7394448): 1942
- [SS William A. Graham](https://www.wikidata.org/wiki/Q7394554): 1942
- [USS Courser](https://www.wikidata.org/wiki/Q7868610): 1942
- [USS Flamingo](https://www.wikidata.org/wiki/Q7869399): 1942
- [USS Orca](https://www.wikidata.org/wiki/Q7872472): 1942
- [USS PGM-3](https://www.wikidata.org/wiki/Q7872607): 1942
- [USS PGM-4](https://www.wikidata.org/wiki/Q7872608): 1942
- [USS PGM-5](https://www.wikidata.org/wiki/Q7872609): 1942
- [USS PGM-8](https://www.wikidata.org/wiki/Q7872613): 1942
- [USS Sassacus](https://www.wikidata.org/wiki/Q7873875): 1942
- [ROCS Thái Nguyên](https://www.wikidata.org/wiki/Q123511881): 1943
- [SS A. B. Hammond](https://www.wikidata.org/wiki/Q7393103): 1943
- [SS A. Frank Lever](https://www.wikidata.org/wiki/Q7393104): 1943
- [SS A. J. Cermak](https://www.wikidata.org/wiki/Q7393105): 1943
- [SS A. Mitchell Palmer](https://www.wikidata.org/wiki/Q7393106): 1943
- [SS Ben Robertson](https://www.wikidata.org/wiki/Q7393242): 1943
- [SS Charles Bulfinch](https://www.wikidata.org/wiki/Q7393349): 1943
- [SS David E. Hughes](https://www.wikidata.org/wiki/Q7393464): 1943
- [SS Geronimo](https://www.wikidata.org/wiki/Q7393746): 1943
- [SS Gouverneur Morris](https://www.wikidata.org/wiki/Q7393760): 1943
- [SS Hat Creek](https://www.wikidata.org/wiki/Q7393791): 1943
- [SS Henry R. Schoolcraft](https://www.wikidata.org/wiki/Q7393805): 1943
- [SS Melville E. Stone](https://www.wikidata.org/wiki/Q16224217): 1943
- [SS Montfort Stokes](https://www.wikidata.org/wiki/Q7394074): 1943
- [SS Pierre L'Enfant](https://www.wikidata.org/wiki/Q7394211): 1943
- [SS Richmond P. Hobson](https://www.wikidata.org/wiki/Q7394284): 1943
- [SS Robert M. T. Hunter](https://www.wikidata.org/wiki/Q7394297): 1943
- [SS Sackett's Harbor](https://www.wikidata.org/wiki/Q7394313): 1943
- [SS Samarkand](https://www.wikidata.org/wiki/Q7394320): 1943
- [SS Sea Scamp](https://www.wikidata.org/wiki/Q7394368): 1943
- [SS Solomon Juneau](https://www.wikidata.org/wiki/Q7394391): 1943
- [SS U.S.O.](https://www.wikidata.org/wiki/Q7394481): 1943
- [SS Uriah M. Rose](https://www.wikidata.org/wiki/Q7394491): 1943
- [USS ATR-46](https://www.wikidata.org/wiki/Q63967907): 1943
- [USS Acontius](https://www.wikidata.org/wiki/Q7867012): 1943
- [USS Admiral E. W. Eberle](https://www.wikidata.org/wiki/Q11707203): 1943
- [USS Curtis W. Howard](https://www.wikidata.org/wiki/Q7868684): 1943
- [USS General W. H. Gordon](https://www.wikidata.org/wiki/Q7869665): 1943
- [USS General William Mitchell](https://www.wikidata.org/wiki/Q7869667): 1943
- [USS George M. Campbell](https://www.wikidata.org/wiki/Q7869699): 1943
- [USS Graffias](https://www.wikidata.org/wiki/Q7869794): 1943
- [USS John J. Van Buren](https://www.wikidata.org/wiki/Q7870556): 1943
- [USS Meeker County](https://www.wikidata.org/wiki/Q7871686): 1943
- [USS PGM-7](https://www.wikidata.org/wiki/Q7872612): 1943
- [USS Prowess](https://www.wikidata.org/wiki/Q7873136): 1943
- [USS Russell M. Cox](https://www.wikidata.org/wiki/Q7873598): 1943
- [Arisan Maru](https://www.wikidata.org/wiki/Q4790874): 1944
- [RV Crest](https://www.wikidata.org/wiki/Q79117696): 1944
- [SS Amerigo Vespucci](https://www.wikidata.org/wiki/Q7393151): 1944
- [SS Marine Electric](https://www.wikidata.org/wiki/Q7394019): 1944
- [SS Marine Sulphur Queen](https://www.wikidata.org/wiki/Q3943934): 1944
- [SS Martin Behrman](https://www.wikidata.org/wiki/Q7394027): 1944
- [SS Richard K. Call](https://www.wikidata.org/wiki/Q7394283): 1944
- [USS Adept](https://www.wikidata.org/wiki/Q7867035): 1944
- [USS Arivaca](https://www.wikidata.org/wiki/Q7867415): 1944
- [USS Deucalion](https://www.wikidata.org/wiki/Q44077635): 1944
- [USS Garfield County](https://www.wikidata.org/wiki/Q7869579): 1944
- [USS Koka](https://www.wikidata.org/wiki/Q7870852): 1944
- [USS LST-748](https://www.wikidata.org/wiki/Q10386857): 1944
- [USS Liguria](https://www.wikidata.org/wiki/Q7871267): 1944
- [USS Madera County](https://www.wikidata.org/wiki/Q7871427): 1944
- [USS Nahasho](https://www.wikidata.org/wiki/Q7872071): 1944
- [USS Nakarna](https://www.wikidata.org/wiki/Q11671667): 1944
- [USS Plumas County](https://www.wikidata.org/wiki/Q7872950): 1944
- [USS Sassaba](https://www.wikidata.org/wiki/Q139831729): 1944
- [FV Wizard](https://www.wikidata.org/wiki/Q5427351): 1945
- [MS Transpet](https://www.wikidata.org/wiki/Q6718263): 1945
- [Motor Torpedo Boat PT 796](https://www.wikidata.org/wiki/Q6918167): 1945
- [Motor torpedo boat PT-617](https://www.wikidata.org/wiki/Q6918164): 1945
- [SS Bessemer Victory](https://www.wikidata.org/wiki/Q7393255): 1945
- [SS Charles H. Cugle](https://www.wikidata.org/wiki/Q7393352): 1945
- [SS Gustavus Victory](https://www.wikidata.org/wiki/Q16224235): 1945
- [USS Aventinus](https://www.wikidata.org/wiki/Q139831967): 1945
- [USS Big Horn River](https://www.wikidata.org/wiki/Q18456544): 1945
- [USS Fabius](https://www.wikidata.org/wiki/Q139831981): 1945
- [USS Indra](https://www.wikidata.org/wiki/Q7870384): 1945
- [USS Panameta](https://www.wikidata.org/wiki/Q136108536): 1945

### 6. Built 1946 to 1991, with no leaving date on record (8)

Weaker: not among the register's commissioned ships, and no leaving date found. The year is the earliest on record.

Pending in: `next_danfs_quickstatements.txt` (1), `next_unmatched_more_quickstatements.txt` (8), `next_wikipedia_quickstatements.txt` (20)

- [Sicherungsboot 27m](https://www.wikidata.org/wiki/Q108800475): 1956
- [Asherah](https://www.wikidata.org/wiki/Q4804864): 1964
- [DSV Alvin](https://www.wikidata.org/wiki/Q449016): 1964
- [Kennedy](https://www.wikidata.org/wiki/Q7671785): 1967
- [GSF Explorer](https://www.wikidata.org/wiki/Q1564035): 1972
- [Pisces V](https://www.wikidata.org/wiki/Q7198244): 1973
- [Hughes Mining Barge](https://www.wikidata.org/wiki/Q1634687): 1974
- [Shippingport](https://www.wikidata.org/wiki/Q7874109): 1977

## Ships with pending fixes

Ships that were in the reason groups above but now have a line in an unrun file. Each has a fix for its operator or class, not just a leaving date. They are listed here, not in the groups.

- [High-speed No. 11 special boat](https://www.wikidata.org/wiki/Q117168341): 1958. Class item, not a ship. Its US Navy statement stays. Its P31 "auxiliary vessel" is removed and "ship class" is added, cited to Japanese Wikipedia. Fix in `next_wrong_fleet_quickstatements.txt`.
- [SS Grand Canyon State](https://www.wikidata.org/wiki/Q7393766): 1964. Operator changed to Military Sealift Command from 27 October 1987, and the US Navy statement removed. Official names "SS President Polk" and "SS Grand Canyon State" added, with launch and alias. Fix in `next_grand_canyon_state_quickstatements.txt`.
- [HNLMS Zwaardvis](https://www.wikidata.org/wiki/Q13728696): 1966. Royal Netherlands Navy submarine, not a US Navy ship. The US Navy statement is removed. Fix in `next_wrong_fleet_quickstatements.txt`.
- [HMAS Melbourne](https://www.wikidata.org/wiki/Q744351): 1985. Built for the Royal Australian Navy, never a US Navy ship. The US Navy statement is removed. Fix in `next_wrong_fleet_quickstatements.txt`.
- [HMAS Newcastle](https://www.wikidata.org/wiki/Q644877): 1989. Built for the Royal Australian Navy, never a US Navy ship. The US Navy statement is removed. Fix in `next_wrong_fleet_quickstatements.txt`.
- [RV Pacific Escort I](https://www.wikidata.org/wiki/Q7278060): 1985. US Navy from 1985, struck at an unknown date and sold commercially. The Navy start and an unknown end are added. Fix in `next_pacific_escort_quickstatements.txt`.
- [MV American Tern](https://www.wikidata.org/wiki/Q11705386): 1989. Chartered to the Military Sealift Command from 2002 and scrapped in 2010. The US Navy statement is replaced with an MSC statement from 2002 to 2010. Fix in `next_american_tern_quickstatements.txt`.
- [TS Golden Bear](https://www.wikidata.org/wiki/Q2512671): 1986. Stricken from the Navy and transferred to the Maritime Administration on 1 October 1994. The US Navy statement ends then, and MARAD is added as owner from the same day. Fix in `next_golden_bear_quickstatements.txt`.
- [Iran Ajr](https://www.wikidata.org/wiki/Q10323640): 1978. An Iranian navy landing craft, never a US Navy ship. The US Navy statement is replaced with an Imperial Iranian Navy statement from 1978 to the seizure and scuttling on 26 September 1987. Fix in `next_chartered_and_seized_quickstatements.txt`.
- [MV Maj. Bernard F. Fisher](https://www.wikidata.org/wiki/Q6719792): 1984. A Military Sealift Command charter from October 1999, not a US Navy ship. The US Navy statement is replaced with an MSC statement from that date. Fix in `next_chartered_and_seized_quickstatements.txt`.
- [USS Cape Flattery](https://www.wikidata.org/wiki/Q139831920): 1989. Struck from the Navy register on 13 August 1999 and sold on 26 September 2000, per NavSource. The article cites the Naval Vessel Register, which I could not reach from here. The US Navy statement gets an end date of 13 August 1999. Fix in `next_cape_flattery_class_quickstatements.txt`.
- Battle Point (YTT-10) and Discovery Bay (YTT-11): active Cape Flattery-class torpedo trials craft with no item in the data file. Both are created in the same file, with the US Navy from 30 November 1991 and 14 April 1994. They are not in any count above, which covers only ships already in the file.
- [ROCS Kee Lung](https://www.wikidata.org/wiki/Q7277330): 1979. This is the former USS Scott (DDG-995), which the US Navy commissioned on 24 October 1981 and struck on 10 December 1998. It was sold to Taiwan and commissioned as ROCS Kee Lung in 2005. The US Navy statement gets the 1981 start and 1998 end, and the Republic of China Navy statement gets a 2005 start. Fix in `next_kee_lung_quickstatements.txt`.
- [MV Cape Kennedy](https://www.wikidata.org/wiki/Q11698191): 1978. A Ready Reserve Force ship owned by the Maritime Administration. NavSource says it is assigned to the Military Sealift Command Sealift Program Office when activated, so the US Navy statement is replaced with an MSC statement with an unknown start. Fix in `next_cape_msc_quickstatements.txt`.
- [MV Cape Knox](https://www.wikidata.org/wiki/Q6719347): 1978. The same case as Cape Kennedy: a Maritime Administration Ready Reserve Force ship, assigned to MSC when activated. The US Navy statement is replaced with an MSC statement with an unknown start. Fix in `next_cape_msc_quickstatements.txt`.
- [MV Capt. Steven L. Bennett](https://www.wikidata.org/wiki/Q6719355): 1984. A Military Sealift Command prepositioning ship, scrapped at Alang on 18 March 2016. The US Navy statement is replaced with an MSC statement with an unknown start, ending at the scrapping. The article does not give an MSC start date. Fix in `next_sourced_quickstatements.txt`.
- [MV Virginian](https://www.wikidata.org/wiki/Q6720175): 1983. MSC chartered it from 1992 until its release from MSC service on 30 September 2002. The US Navy statement is replaced with an MSC statement for that period. Sealift Incorporated owned and operated it from 2003, which is not in this fleet. Scrapped on 22 August 2012 per the infobox, although the body also says August 2013. Fix in `next_sourced_quickstatements.txt`. The data file also has a second item, USS Virginian (Q7875129), which may be a duplicate and needs a merge decision.
- [MV Sea Isle City](https://www.wikidata.org/wiki/Q6720029): 1981. A Kuwaiti-built tanker that was reflagged to the US in 1987, run commercially by Keystone Shipping and not a Navy ship. The US Navy statement is removed, and the scrapping in India in August 2002 is added as an event. Fix in `next_sourced_quickstatements.txt`.
- [MV Cape Orlando](https://www.wikidata.org/wiki/Q6719349): 1980. A Ready Reserve Fleet ship owned by the Maritime Administration, per the article revision. The MARAD owner statement is added with no start date. The US Navy operator statement is replaced with an MSC statement, as the ship is a Maritime Administration reserve ship assigned to MSC. Fix in `next_sourced_quickstatements.txt`.
- [ROCS Ma Kong](https://www.wikidata.org/wiki/Q7277332): 1978. Formerly USS Chandler (DDG-996). Decommissioned from the US Navy in September 1999 and sold to Taiwan on 30 May 2003. The US Navy statement ends in 1999 and the Republic of China Navy statement starts on commissioning, 3 November 2006. Fix in `next_sourced_quickstatements.txt`.
- [ROCS Su Ao](https://www.wikidata.org/wiki/Q7277336): 1978. Formerly USS Callaghan (DDG-994). Decommissioned from the US Navy on 31 March 1998 and sold to Taiwan on 30 May 2003. The US Navy statement ends on the decommissioning date and the Republic of China Navy statement starts on the sale date. Fix in `next_sourced_quickstatements.txt`.
- [ROCS Tso Ying](https://www.wikidata.org/wiki/Q7277338): 1978. Formerly USS Kidd (DDG-993). Acquired by Taiwan on 30 May 2003 and commissioned on 3 November 2006. The US Navy statement ends on the acquisition date and the Republic of China Navy statement starts on commissioning. Fix in `next_sourced_quickstatements.txt`.
- [USS Leyte Gulf](https://www.wikidata.org/wiki/Q495509): 1985. Commissioned 26 September 1987 and decommissioned 20 September 2024, per the article revision. The US Navy statement is dated from commissioning to decommissioning, and the decommissioning event is added. Fix in `next_sourced_quickstatements.txt`.
- [Dolores Chouest](https://www.wikidata.org/wiki/Q6719452): 1978. The article gives Military Sealift Command as operator, in service from 15 February 2007. The US Navy statement is replaced with an MSC statement from that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [MV TSgt John A. Chapman](https://www.wikidata.org/wiki/Q2659868): 1977. Chartered to Military Sealift Command, with Sealift Incorporated as owner and operator under that charter. The article gives 8 April 2005 as the start, and the MSC end is not dated. The US Navy statement is replaced with an MSC statement from that date, with an unknown end, and the 2014 scrapping at Alang is added as an event. Fix in `next_sourced_quickstatements.txt`.
- [MV Cape Rise](https://www.wikidata.org/wiki/Q16954380): 1977. The article gives the Maritime Administration as owner, and as purchaser on 9 August 1993. The MARAD owner statement is added from that date, citing the article by title. The US Navy operator statement is replaced with an MSC statement, as the ship is a Maritime Administration reserve ship assigned to MSC. Fix in `next_sourced_quickstatements.txt`.
- [MV Cape Ray](https://www.wikidata.org/wiki/Q15720576): 1977. The article gives the Maritime Administration as owner. Its body says it was acquired on 29 April 1994, citing NavSource, but its infobox says 17 December 1994. The MARAD owner statement uses 29 April 1994. The US Navy operator statement is replaced with an MSC statement, as the ship is a Maritime Administration reserve ship assigned to MSC. Fix in `next_sourced_quickstatements.txt`.
- [MV Buffalo Soldier](https://www.wikidata.org/wiki/Q6719325): 1977. The article says the ship was chartered to Military Sealift Command as a Maritime Prepositioning ship at Diego Garcia, and returned to its owners at the end of the MSC charter in 2001. The US Navy statement is replaced with an MSC statement with an unknown start, ending in 2001. The item also lists France as the flag, which the article does not cover. Fix in `next_sourced_quickstatements.txt`.
- [SS Bridgeton](https://www.wikidata.org/wiki/Q7393272): 1976. A Kuwaiti oil tanker, reflagged to the US in 1987 and never a Navy ship. The article says it was later reflagged to Panama, renamed Pacific Blue, and scrapped at Alang in 2002. The US Navy statement is removed, and the 2002 scrapping is added as an event with year precision. Fix in `next_sourced_quickstatements.txt`.
- [SS Cape Isabel](https://www.wikidata.org/wiki/Q7393322): 1975. The article gives the Maritime Administration as owner, and as acquiring the ship on 9 June 1986. The MARAD owner statement is added from that date, citing the article revision. The US Navy operator statement is replaced with an MSC statement with an unknown start. NavSource says the ship is one of MSC's Sealift Program Office roll-on/roll-off ships. Fix in `next_sourced_quickstatements.txt`.
- [SS Cape Inscription](https://www.wikidata.org/wiki/Q7393319): 1974. NavSource says the Maritime Administration acquired the ship on 8 September 1987, and that it is laid up in the National Defense Reserve Fleet at Long Beach. It also says the ship is one of MSC's Sealift Program Office roll-on/roll-off ships. The MARAD owner statement is added from 8 September 1987, and the US Navy operator statement is replaced with an MSC statement with an unknown start. Fix in `next_sourced_quickstatements.txt`.
- [MV Cory Chouest](https://www.wikidata.org/wiki/Q6719413): 1974. The article says the Navy leased the ship in 1989 as an ocean surveillance ship, and that it went off charter and was returned to its owners in October 2008. The US Navy statement is ended with a start of 1989 and an end of October 2008, citing the article revision. The owner is not changed, per the rule that the operator decides the list. Fix in `next_sourced_quickstatements.txt`.
- [USS X-1](https://www.wikidata.org/wiki/Q289152): 1955. NavSource gives the Navy service from 7 October 1955 and the struck date of 16 February 1973. The US Navy statement is ended on 16 February 1973. Fix in `next_sourced_quickstatements.txt`.
- [USS Hurricane](https://www.wikidata.org/wiki/Q7870312): 1993. NavSource and Wikipedia both give commissioning on 15 October 1993 and decommissioning on 20 March 2023. The US Navy statement is dated to those dates. Fix in `next_sourced_quickstatements.txt`.
- [Mascoutah (YTB-772)](https://www.wikidata.org/wiki/Q7871585): 1964. NavSource gives service from 11 October 1964 and transfer to MARAD on 15 June 1986. The US Navy statement is dated to those dates. Fix in `next_sourced_quickstatements.txt`.
- [Menasha (YTB-773)](https://www.wikidata.org/wiki/Q7871705): 1965. NavSource gives service from January 1965 and transfer to MARAD on 15 June 1986. The US Navy statement is dated to those dates. Fix in `next_sourced_quickstatements.txt`.
- [Santaquin (YTB-824)](https://www.wikidata.org/wiki/Q7873837): 1973. NavSource and Wikipedia both give delivery and service from 30 September 1973, and NavSource says the tug is still active. The US Navy statement is dated from that day, with no end. Fix in `next_sourced_quickstatements.txt`.
- [Wanamassa (YTB-820)](https://www.wikidata.org/wiki/Q7875254): 1973. NavSource gives delivery to the Navy on 28 July 1973, and says the tug is still active. The US Navy statement is dated from that day, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USS Naugatuck (YTM-753)](https://www.wikidata.org/wiki/Q7872147): 1963. Wikipedia gives naming and reclassification as Navy ship on 21 January 1963 and scrapping in 1974. No NavSource page for this hull was found, so the source is Wikipedia only. The US Navy statement is dated from 1963 with no end, and a scrapping event for 1974 is added. Fix in `next_sourced_quickstatements.txt`.
- [MV Cape Ducato](https://www.wikidata.org/wiki/Q6719343): 1972. NavSource says it is one of MSC's 31 roll-on/roll-off ships and is laid up in the NDRF. Wikipedia gives MARAD acquisition on 18 November 1985. The US Navy statement is replaced with an MSC statement with an unknown start, and MARAD is added as owner from 1985. Fix in `next_sourced_quickstatements.txt`.
- [SS Altair](https://www.wikidata.org/wiki/Q434007): 1973. NavSource and Wikipedia both say it was acquired by the Navy and assigned to MSC in 1982, and returned to MARAD custody on 1 October 2007. The US Navy statement is replaced with an MSC statement from 1982 to 2007. The dates differ slightly between sources (5 January vs 1 May 1982), so the year is used. Fix in `next_sourced_quickstatements.txt`.
- [SS Antares](https://www.wikidata.org/wiki/Q7393168): 1972. NavSource and Wikipedia both give acquisition by the Navy on 16 April 1982, assignment to MSC, and return to MARAD custody on 1 October 2007. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [SS Bellatrix](https://www.wikidata.org/wiki/Q7393239): 1973. NavSource gives acquisition in 1981 and Wikipedia gives October 1981. Both give return to MARAD custody on 1 October 2007. The US Navy statement is replaced with an MSC statement from October 1981 to 2007. Fix in `next_sourced_quickstatements.txt`.
- [SS Capella](https://www.wikidata.org/wiki/Q7393328): 1972. Wikipedia gives acquisition on 16 April 1982. NavSource gives no acquisition date and gives return to MARAD custody on 1 October 2007. The US Navy statement is replaced with an MSC statement from 1982 to 2007. Fix in `next_sourced_quickstatements.txt`.
- [SS Algol](https://www.wikidata.org/wiki/Q7393140): 1972. NavSource and Wikipedia both give acquisition by the Navy in October 1981 and return to MARAD custody on 1 October 2007. The US Navy statement is replaced with an MSC statement from October 1981 to 2007. The Wikipedia infobox gives MARAD from 1981, which the body does not support, so it is not used. Fix in `next_sourced_quickstatements.txt`.
- [SS Cape May](https://www.wikidata.org/wiki/Q11708601): 1972. NavSource says MARAD acquired it on 25 July 1986 and assigned it to MSC's Ready Reserve Force. The US Navy statement is replaced with an MSC statement from that date, and MARAD is added as owner. Fix in `next_sourced_quickstatements.txt`.
- [SS Gem State](https://www.wikidata.org/wiki/Q7393736): 1965. Wikipedia gives placement in service as ACS-2 with MSC on 7 May 1984. NavSource gives MARAD assignment to MSC's Ready Reserve Force, with no date. The US Navy statement is replaced with an MSC statement from 1984, with no end. Fix in `next_sourced_quickstatements.txt`.
- [SS Flickertail State](https://www.wikidata.org/wiki/Q7393703): 1968. NavSource gives service with MSC from 6 February 1988 and Wikipedia gives 9 February 1988, so the year is used. The US Navy statement is replaced with an MSC statement from 1988, with no end. Fix in `next_sourced_quickstatements.txt`.
- [SS Gopher State](https://www.wikidata.org/wiki/Q7393757): 1972. Wikipedia gives service with MSC from 12 October 1987. NavSource gives no date. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [SS Curtiss](https://www.wikidata.org/wiki/Q7393448): 1968. NavSource and Wikipedia both give the rename to T-AVB-4 on 14 May 1986, and assignment to MSC's Sealift Program Office. The US Navy statement is replaced with an MSC statement from that date. Fix in `next_sourced_quickstatements.txt`.
- [SS Wright](https://www.wikidata.org/wiki/Q7394569): 1968. NavSource and Wikipedia both give the rename to T-AVB-3 on 14 May 1986, and assignment to MSC's Sealift Program Office. The US Navy statement is replaced with an MSC statement from that date. Fix in `next_sourced_quickstatements.txt`.
- [SS Diamond State](https://www.wikidata.org/wiki/Q7393484): 1961. NavSource says it was in MSC's Ready Reserve Force from 22 February 1989, and withdrawn to the NDRF on 28 July 2006. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [SS Green Mountain State](https://www.wikidata.org/wiki/Q7393769): 1963. NavSource gives MSC Ready Reserve Force service from 15 March 1992, and withdrawal to the NDRF on 28 July 2006. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [SS Beaver State](https://www.wikidata.org/wiki/Q7393229): 1964. NavSource says it was in MSC's Ready Reserve Force, and withdrawn to the NDRF on 28 July 2006. The start is not reliable (NavSource gives 1997 for service, which looks like a typo), so the MSC start is unknown. The label is "SS Beaver State" but the article is "Pacific Tracker", which is the same ship renamed in 2009. Fix in `next_sourced_quickstatements.txt`.
- [SS Cornhusker State](https://www.wikidata.org/wiki/Q7393434): 1969. NavSource says it was placed in service with MSC on 7 May 1984 and is still in reserve status. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [SS Cape Jacob](https://www.wikidata.org/wiki/Q7393324): 1962. NavSource says it was a MARAD ship operated by States Steamship, and was renamed Cape Jacob and assigned to the Maritime Prepositioning Ship Squadron Three on 1 June 1993. The US Navy statement is replaced with an MSC statement from that date. Fix in `next_sourced_quickstatements.txt`.
- [SS Cape Gibson](https://www.wikidata.org/wiki/Q17063949): 1968. NavSource says it was a MARAD ship in the Ready Reserve Fleet, assigned to MSC when activated, and reassigned to Texas A&M as a training ship on 19 October 2009. It arrived for recycling on 3 October 2020. The US Navy statement is replaced with an MSC statement with an unknown start and an end of October 2009, and a scrapping event is added for 2020. Fix in `next_sourced_quickstatements.txt`.
- [CCGS Labrador](https://www.wikidata.org/wiki/Q3334393): 1949. The article and the item describe a Royal Canadian Navy ship. There is no US Navy service, so the US Navy statement is removed. Fix in `next_sourced_quickstatements.txt`.
- [HNLMS Tijgerhaai](https://www.wikidata.org/wiki/Q5030451): 1966. The article describes a Dutch Navy ship, commissioned 1972. There is no US Navy service, so the US Navy statement is removed. Fix in `next_sourced_quickstatements.txt`.
- [BAP Río Chira](https://www.wikidata.org/wiki/Q4834630): 1972. NavSource says it was built for Peru as PGM-111 and commissioned as BAP Rio Chira in 1972. There is no US Navy service, so the US Navy statement is removed. Fix in `next_sourced_quickstatements.txt`.
- [SS Manhattan](https://www.wikidata.org/wiki/Q492522): 1961. The article describes an Esso tanker scrapped in China c.1987. No NavSource page matches, and there is no US Navy service, so the US Navy statement is removed. Fix in `next_sourced_quickstatements.txt`.
- [ST Beaujolais](https://www.wikidata.org/wiki/Q7394907): 1954. The article describes a Tide Water tanker, later MARAD, sold for scrap in 2006. There is no US Navy service, so the US Navy statement is removed. Fix in `next_sourced_quickstatements.txt`.
- [SS Wilson](https://www.wikidata.org/wiki/Q7394560): 1968. The article describes the Hong Kong Mail, a commercial ship for Sealift Inc., scrapped June 2008. There is no US Navy service, so the US Navy statement is removed. Fix in `next_sourced_quickstatements.txt`.
- [SS Fredericksburg](https://www.wikidata.org/wiki/Q7393719): 1958. The article describes a commercial tanker, scrapped in 2004. NavSource's page with this name is a Civil War ironclad. There is no US Navy service, so the US Navy statement is removed. Fix in `next_sourced_quickstatements.txt`.
- [USNS Big Horn](https://www.wikidata.org/wiki/Q7866503): 1989. NavSource says it was placed in service with MSC on 21 May 1992 and is still in service. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS Bob Hope](https://www.wikidata.org/wiki/Q7866506): 1995. NavSource gives delivery on 18 November 1998 and struck from the Naval Register on 19 December 2022. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [USNS Charlton](https://www.wikidata.org/wiki/Q7866520): 1999. NavSource gives delivery on 23 May 2000 and says it is still in service. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS Comet](https://www.wikidata.org/wiki/Q7866529): 1957. NavSource gives placement in service under MSC on 24 January 1958, and removal to the NDRF on 28 July 2006. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [USNS Invincible](https://www.wikidata.org/wiki/Q7866580): 1986. NavSource gives service with MSC from 30 January 1987. It was reclassified as a range instrumentation ship in 2000, with custody still held by MSC, so no end is given. The US Navy statement is replaced with an MSC statement from 1987, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS John Ericsson](https://www.wikidata.org/wiki/Q7866581): 1989. NavSource gives service with MSC from 18 March 1991 and says it is still in service. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS Lawrence H. Gianella](https://www.wikidata.org/wiki/Q7866593): 1985. NavSource gives service with MSC from 19 April 1986 and placed out of service on 23 May 2019. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [USNS Maury](https://www.wikidata.org/wiki/Q7866611): 2011. NavSource gives service with MSC from 31 March 1989, placed out of service in September 1994 and struck on 1 October 1994. The US Navy statement is replaced with an MSC statement ending September 1994. Fix in `next_sourced_quickstatements.txt`.
- [USNS Millinocket](https://www.wikidata.org/wiki/Q7866617): 2012. NavSource gives delivery on 25 March 2014 and struck and laid up on 2 May 2025. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [USNS Narragansett](https://www.wikidata.org/wiki/Q1115924): 1977. NavSource gives delivery and assignment to MSC on 9 November 1979, and placed out of service on 18 October 1999. The US Navy statement is replaced with an MSC statement for that period. Fix in `next_sourced_quickstatements.txt`.
- [USNS Red Cloud](https://www.wikidata.org/wiki/Q7866693): 1998. NavSource gives service with MSC from 18 January 2000 and says it is still in service. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS Watson](https://www.wikidata.org/wiki/Q7866763): 1996. NavSource gives delivery on 23 June 1998 and service with MSC, and says it is still in service. The US Navy statement is replaced with an MSC statement from 23 June 1998, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS Zeus](https://www.wikidata.org/wiki/Q7866774): 1981. NavSource gives delivery on 19 March 1984 and assignment to MSC, and says it is still in service. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS Fall River](https://www.wikidata.org/wiki/Q11707282): 2013. NavSource gives delivery and service from 16 September 2014, and says it is still in service. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS Spearhead](https://www.wikidata.org/wiki/Q7866735): 2010. NavSource gives delivery and service from 5 December 2012, and says it is still in service. The US Navy statement is replaced with an MSC statement from that date, with no end. Fix in `next_sourced_quickstatements.txt`.
- [USNS James M. Gilliss](https://www.wikidata.org/wiki/Q5653894): 1961. NavSource gives service with MSC from 5 November 1962 and laid up in the NDRF on 18 March 1980. The US Navy statement is replaced with an MSC statement for that period. The later Mexican service is already recorded on Wikidata. Fix in `next_sourced_quickstatements.txt`.
- [Enterprise](https://www.wikidata.org/wiki/Q5380272): 1776. Wikipedia infobox gives the end as February 1777 (*Returned to the). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Boston](https://www.wikidata.org/wiki/Q1993048): 1776. Wikipedia infobox gives the end as 13 October 1776 (Burned to prevent capture). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Champion](https://www.wikidata.org/wiki/Q7868199): 1777. Wikipedia infobox gives the end as 21 November 1777 (Scuttled on 21 November 1777). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Peacock](https://www.wikidata.org/wiki/Q16204381): 1813. Wikipedia infobox gives the end as October 1827 (Wrecked, 17–19 July 1841). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Beagle](https://www.wikidata.org/wiki/Q7867629): 1822. Wikipedia infobox gives the end as March 1825 (Sold). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Active](https://www.wikidata.org/wiki/Q7867018): 1837. Wikipedia infobox gives the end as July 1838 (Sold). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Yorktown](https://www.wikidata.org/wiki/Q7875716): 1839. Wikipedia infobox gives the end as 11 August 1843 (Sunk, 6 September 1850). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Princeton](https://www.wikidata.org/wiki/Q7873106): 1842. Wikipedia infobox gives the end as October 1849 (Broken up). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Saginaw](https://www.wikidata.org/wiki/Q7873737): 1858. Wikipedia infobox gives the end as 3 January 1862 (Wrecked 29 October 1870). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Courier](https://www.wikidata.org/wiki/Q7868603): 1861. Wikipedia infobox gives the end as 14 June 1864 (Wrecked 14 June 1864). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Howell Cobb](https://www.wikidata.org/wiki/Q11704088): 1861. Wikipedia infobox gives the end as circa July 1862 (Returned to the United States Coast and Geodetic Survey|Unit). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Adirondack](https://www.wikidata.org/wiki/Q7867037): 1862. Wikipedia infobox gives the end as 23 August 1862 (Wrecked 23 August 1862). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Diana](https://www.wikidata.org/wiki/Q11703279): 1862. Wikipedia infobox gives the end as 28 March 1863 (Recaptured by Confederate forces, 28 March 1863). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Fern](https://www.wikidata.org/wiki/Q7869355): 1862. Wikipedia infobox gives the end as 12 August 1865 (Sold). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS General Pillow](https://www.wikidata.org/wiki/Q7869643): 1862. Wikipedia infobox gives the end as July 1865 (Sold, 26 November 1865). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Sacramento](https://www.wikidata.org/wiki/Q7873722): 1862. Wikipedia infobox gives the end as 21 August 1865 (Grounded and wrecked, 19 June 1867). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Canonicus](https://www.wikidata.org/wiki/Q7868047): 1863. Wikipedia infobox gives the end as 30 June 1869 (Sold, 19 February 1908). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Ammonoosuc](https://www.wikidata.org/wiki/Q7867280): 1864. Wikipedia infobox gives the end as 26 June 1883 (*Sold for scrap 27 September 1883). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Mahopac](https://www.wikidata.org/wiki/Q7871453): 1864. Wikipedia infobox gives the end as 14 January 1902 (Sold, 25 March 1902). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Tonawanda](https://www.wikidata.org/wiki/Q7874809): 1864. Wikipedia infobox gives the end as 22 December 1865 (ship breaking|Scrapped, 1873–1874). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Tunxis](https://www.wikidata.org/wiki/Q7874907): 1864. Wikipedia infobox gives the end as September 1864 (Broken up, 1874). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Gladiator](https://www.wikidata.org/wiki/Q7869737): 1876. Wikipedia infobox gives the end as 20 December 1918 (Both vessels returned to owner). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Boston](https://www.wikidata.org/wiki/Q2410297): 1883. Wikipedia infobox gives the end as 4 November 1893 (Scuttled 7 April 1946). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Charleston](https://www.wikidata.org/wiki/Q2701192): 1887. Wikipedia infobox gives the end as 27 July 1896 (Grounded 2 November 1899 near Camiguin Island, Philippines a). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Panther](https://www.wikidata.org/wiki/Q7872646): 1889. Wikipedia infobox gives the end as 20 October 1899 (Sold, 24 March 1923). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [SS Mongolia](https://www.wikidata.org/wiki/Q965225): 1902. Wikipedia infobox gives the end as September 1919 (Scrapped 1946 (Shanghai, China)). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Absecon](https://www.wikidata.org/wiki/Q7866986): 1917. Wikipedia infobox gives the end as 5 November 1918 (Scrapped 1962). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Fairfax](https://www.wikidata.org/wiki/Q4052215): 1917. Wikipedia infobox gives the end as 8 January 1941 (Transferred to United Kingdom, 26&nbsp;November&nbsp;1940). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS O-9](https://www.wikidata.org/wiki/Q7872370): 1917. Wikipedia infobox gives the end as 23 October 1941 (Foundered, 20 June 1941). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Herbert](https://www.wikidata.org/wiki/Q6462807): 1918. Wikipedia infobox gives the end as 24 October 1945 (Sold for scrapping 23&nbsp;May&nbsp;1946). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Palmer](https://www.wikidata.org/wiki/Q7872624): 1918. Wikipedia infobox gives the end as 31 May 1922 (Sunk in battle, 7 January 1945). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Ward](https://www.wikidata.org/wiki/Q623576): 1918. Wikipedia infobox gives the end as 21 July 1921 (Sunk by ''kamikaze''). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Munargo](https://www.wikidata.org/wiki/Q7872006): 1920. Wikipedia infobox gives the end as March 1946 (Scrapped in 1957). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Fierce](https://www.wikidata.org/wiki/Q7869366): 1941. Wikipedia infobox gives the end as December 1945 (Transferred to the Maritime Commission, 15 June 1948). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Governor](https://www.wikidata.org/wiki/Q7869787): 1941. Wikipedia infobox gives the end as 11 April 1947 (Sold to a private purchaser). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Pilot](https://www.wikidata.org/wiki/Q7872890): 1941. Wikipedia infobox gives the end as 1 July 1972 (Sold to Mexico, 19 July 1972). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Pompon](https://www.wikidata.org/wiki/Q6142436): 1941. Wikipedia infobox gives the end as 1 April 1960 (Sold for scrap, 22 December 1960). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS St. Augustine](https://www.wikidata.org/wiki/Q7874327): 1941. Wikipedia infobox gives the end as 22 January 1944 (Sold in 1938). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-111](https://www.wikidata.org/wiki/Q7571766): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union, 25 June 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-112](https://www.wikidata.org/wiki/Q7571762): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union|USSR, 10 July 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-113](https://www.wikidata.org/wiki/Q11697456): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union|USSR, 5 August 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-114](https://www.wikidata.org/wiki/Q7571769): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union|USSR, 11 August 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-115](https://www.wikidata.org/wiki/Q7571768): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union, 17 August 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-116](https://www.wikidata.org/wiki/Q4448773): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union, 26 August 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-117](https://www.wikidata.org/wiki/Q7571770): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union, 6 September 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-118](https://www.wikidata.org/wiki/Q7571771): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union|USSR, 16 September 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-119](https://www.wikidata.org/wiki/Q7571772): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union, 29 September 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [Soviet minesweeper T-120](https://www.wikidata.org/wiki/Q7571773): 1942. Wikipedia infobox gives the end as 1 January 1983 (Transferred to the Soviet Union|USSR, 5 October 1943). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Admiral W. S. Benson](https://www.wikidata.org/wiki/Q7867054): 1942. Wikipedia infobox gives the end as 7 November 1968 (Scrapped in Taiwan, 1987). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Algol](https://www.wikidata.org/wiki/Q7867198): 1942. Wikipedia infobox gives the end as 1 January 1977 (Sunk as part of the Shark River (New Jersey)|New Jersey Shar). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Angler](https://www.wikidata.org/wiki/Q6142945): 1942. Wikipedia infobox gives the end as 15 December 1971 (Sold for scrap, 1 February 1974). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Cardinal](https://www.wikidata.org/wiki/Q7868078): 1942. Wikipedia infobox gives the end as 1 November 1959 (Transferred to Brazil, 15 August 1960). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Condor](https://www.wikidata.org/wiki/Q7868507): 1942. Wikipedia infobox gives the end as 31 March 1967 (Transferred to Japan, March 1955). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Hawk](https://www.wikidata.org/wiki/Q7870061): 1942. Wikipedia infobox gives the end as 17 October 1957 (Sold; ultimate fate unknown). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Hornbill](https://www.wikidata.org/wiki/Q7870252): 1942. Wikipedia infobox gives the end as 1 November 1959 (Sold, 30 June 1960; Later sank at Santa Cruz Island). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Kankakee](https://www.wikidata.org/wiki/Q7870679): 1942. Wikipedia infobox gives the end as 1 January 1973 (Scrapped May 1976). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Mattaponi](https://www.wikidata.org/wiki/Q7871605): 1942. Wikipedia infobox gives the end as 1 February 1959 (*Transferred to the Maritime Administration for disposal, 22). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Paddle](https://www.wikidata.org/wiki/Q6141277): 1942. Wikipedia infobox gives the end as 30 June 1968 (Transferred to Brazil unmodified, 18 January 1957). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Shelikof](https://www.wikidata.org/wiki/Q7874096): 1942. Wikipedia infobox gives the end as 1 May 1960 (Sold 20 December 1960). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Twining](https://www.wikidata.org/wiki/Q7874936): 1942. Wikipedia infobox gives the end as 1 July 1971 (Sold to Taiwan, 16 August 1971). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [French frigate Oise](https://www.wikidata.org/wiki/Q5502212): 1943. Wikipedia infobox gives the end as 14 May 1952 (Transferred to France, 23 January 1944). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USAT Sea Marlin](https://www.wikidata.org/wiki/Q7865775): 1943. Wikipedia infobox gives the end as 2 May 1946 (6 March 1956 Isthmian was sold to States Marine Lines.). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS ATA-214](https://www.wikidata.org/wiki/Q7866957): 1943. Wikipedia infobox gives the end as September 1945 (Wrecked off Syria, 9 September 1953). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Admiral R. E. Coontz](https://www.wikidata.org/wiki/Q7867051): 1943. Wikipedia infobox gives the end as 20 August 1990 (Sold for scrapping, 4 June 2001, to Esco Marine Inc., Browns). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Cayuga County](https://www.wikidata.org/wiki/Q7868168): 1943. Wikipedia infobox gives the end as 7 June 1946 (Transferred to the Republic of Vietnam, 17 December 1963). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Cheboygan County](https://www.wikidata.org/wiki/Q7868265): 1943. Wikipedia infobox gives the end as 15 September 1974 (Sold for scrapping, 1 December 1975). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Clarke County](https://www.wikidata.org/wiki/Q7868388): 1943. Wikipedia infobox gives the end as 23 November 1955 (Sold to Indonesian Navy, c. 1979). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Clearwater County](https://www.wikidata.org/wiki/Q7868392): 1943. Wikipedia infobox gives the end as 1 May 1972 (Transferred to United States Air Force 1957). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Coconino County](https://www.wikidata.org/wiki/Q7868424): 1943. Wikipedia infobox gives the end as 12 May 1955 (Transferred to South Vietnam, 4 April 1969). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Corundum](https://www.wikidata.org/wiki/Q7868588): 1943. Wikipedia infobox gives the end as 8 August 1946 (Returned to the War Shipping Administration|WSA). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Egeria](https://www.wikidata.org/wiki/Q7869075): 1943. Wikipedia infobox gives the end as January 1947 (Scrapped, 1980). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS George Eastman](https://www.wikidata.org/wiki/Q7869687): 1943. Wikipedia infobox gives the end as 21 October 1957 (Sold for scrapping, 15 June 1976). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Hidatsa](https://www.wikidata.org/wiki/Q110933618): 1943. Wikipedia infobox gives the end as 5 May 1948 (Sold to Colombia, 1979). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Lindenwald](https://www.wikidata.org/wiki/Q7871281): 1943. Wikipedia infobox gives the end as 1 December 1967 (Sold for scrap, 25 September 1968). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS PGM-18](https://www.wikidata.org/wiki/Q11706028): 1943. Wikipedia infobox gives the end as October 1944 (Sunk by mine (naval)|mine, 8 April 1945). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Princeton](https://www.wikidata.org/wiki/Q583051): 1943. Wikipedia infobox gives the end as 30 January 1970 (Ship breaking|Scrapped, September 1972). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Wachapreague](https://www.wikidata.org/wiki/Q7875185): 1943. Wikipedia infobox gives the end as 5 June 1946 (Transferred to United States Coast Guard 27 May 1946). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS White Sands](https://www.wikidata.org/wiki/Q7875483): 1943. Wikipedia infobox gives the end as September 1974 (Struck from US Navy Register 1974). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [RV Albatross III](https://www.wikidata.org/wiki/Q16970632): 1944. Wikipedia infobox gives the end as March 1959 (Sold to United States Government|U.S. Government 1939). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Admiral H. T. Mayo](https://www.wikidata.org/wiki/Q7867049): 1944. Wikipedia infobox gives the end as January 1959 (Scrapped in 2005). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Admiral W. S. Sims](https://www.wikidata.org/wiki/Q7867055): 1944. Wikipedia infobox gives the end as 26 October 1993 (Sold for scrapping). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Alamogordo](https://www.wikidata.org/wiki/Q7867136): 1944. Wikipedia infobox gives the end as 23 November 1993 (Transferred to Ecuador, 18 December 2000). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Avery Island](https://www.wikidata.org/wiki/Q7867522): 1944. Wikipedia infobox gives the end as 24 December 1944 (transferred to the U.S. Maritime Administration, 4 January 1). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Chesterfield County](https://www.wikidata.org/wiki/Q7868289): 1944. Wikipedia infobox gives the end as 1 June 1970 (Sold for scrapping, February 1971). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Churchill County](https://www.wikidata.org/wiki/Q7868360): 1944. Wikipedia infobox gives the end as 15 September 1974 (Sold, 1 August 1975). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Daviess County](https://www.wikidata.org/wiki/Q7868756): 1944. Wikipedia infobox gives the end as 1 June 1964 (Transferred to the Philippines, 13 September 1976). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS DeKalb County](https://www.wikidata.org/wiki/Q7868770): 1944. Wikipedia infobox gives the end as 29 September 1947 (Transferred to the Transportation Corps (United States Army)). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Dukes County](https://www.wikidata.org/wiki/Q5236953): 1944. Wikipedia infobox gives the end as 1 November 1974 (Transferred to the Republic of China, May 1957). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Ford County](https://www.wikidata.org/wiki/Q7869440): 1944. Wikipedia infobox gives the end as 19 March 1958 (Sunk as a target ship, 19 March 1958). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Hickman County](https://www.wikidata.org/wiki/Q7870175): 1944. Wikipedia infobox gives the end as 15 September 1979 (Transferred to the Philippines, 26 November 1969). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Mahnomen County](https://www.wikidata.org/wiki/Q7871446): 1944. Wikipedia infobox gives the end as 31 July 1967 (ran aground, 30 December 1966 and demolished). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Pulaski County](https://www.wikidata.org/wiki/Q7873154): 1944. Wikipedia infobox gives the end as 1 November 1973 (Sold for scrapping, 1 January 1975, to Abdul Sattar Chbib, o). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Stentor](https://www.wikidata.org/wiki/Q7874378): 1944. Wikipedia infobox gives the end as 1 July 1960 (Sold for scrap, 23 January 1961). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Stickleback](https://www.wikidata.org/wiki/Q1515243): 1944. Wikipedia infobox gives the end as 26 June 1946 (Sunk in collision with  off Oahu 29 May 1958). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Winston](https://www.wikidata.org/wiki/Q7875612): 1944. Wikipedia infobox gives the end as 1 September 1976 (Sold for scrap, 15 November 1979). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Park County](https://www.wikidata.org/wiki/Q7872656): 1945. Wikipedia infobox gives the end as 15 April 1978 (Sold to Mexico, 1 July 1978). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Summit County](https://www.wikidata.org/wiki/Q7874453): 1945. Wikipedia infobox gives the end as 1 November 1976 (* Sold to Ecuador,). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [USS Sweetwater County](https://www.wikidata.org/wiki/Q108207913): 1945. Wikipedia infobox gives the end as 6 February 1959 (Transferred to the Republic of China (1912–1949)|Republic of). The US Navy statement is ended on that date, citing the article revision. Fix in `next_sourced_quickstatements.txt`.
- [NOAAS Nancy Foster](https://www.wikidata.org/wiki/Q6954827): 1990. US Navy statement ends at the 2001 transfer, and a NOAA statement starts the same year. Fix in `next_nancy_foster_quickstatements.txt`.
