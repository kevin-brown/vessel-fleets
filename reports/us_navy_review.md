# US Navy fleet review (27-28 December 2026)

Scope: ships operated by the United States Navy (Q11220). Military Sealift Command and the Coast Guard are separate fleets.

## Batch: `next_quickstatements.txt` (6,429 lines on 1,865 items)

Lint: 0 errors, 0 warnings. Preview: 0 failing lines. Run the whole file, once.

### 1,531 Navy operator statements ended

| Source | Items | What the date means |
|---|---|---|
| Naval Vessel Register (online) | 62 | Later of decommissioning and out of service |
| Naval Vessel Register (online) | 148 | Struck date, so "no later than" |
| Shipscribe SP & ID tables | 169 | Sold, returned, lost or transferred; can be after leaving commission |
| Naval Vessel Register, 1 January 1949 | 234 | Month of loss or disposal |
| NavSource ship pages (T-AGOS) | 10 | Struck or placed out of service |
| NavSource ship pages (fleet oilers) | 25 | First date it was struck, transferred, returned, sold or lost |
| NavSource ship pages (LCI) | 7 | Struck, transferred or sold |
| Ships' Data, July 1929 | 2 | Sold (Hancock) and struck (Sylph) |
| NavSource ship pages (other amphibious ships) | 14 | Struck, transferred or sold |
| NavSource ship pages (destroyers) | 69 | Struck, transferred, sold or lost |
| NavSource ship pages (Old Navy steam and sail) | 94 | Sold, struck or lost |
| NavSource ship pages (mine warfare) | 82 | Struck, transferred, sold or lost |
| NavSource ship pages (patrol vessels) | 67 | Struck, transferred, sold, returned or lost |
| NavSource ship pages (auxiliaries, escorts and frigates) | 73 | Struck, transferred, sold or lost |
| NavSource ship pages (submarines) | 23 | Sold, struck, transferred or lost |
| NavSource ship pages (cruisers and battleships) | 9 | Sold, struck or lost |
| NavSource ship pages (LSTs) | 443 | First date it was struck, transferred, sold or lost |

### Other statements

- **1,292 start dates** on the Navy operator statement: acquisition (tables, yacht list) or commissioning (register, NavSource).
- **1,113 service entry dates** and **588 retirement dates**.
- **566 launch dates** and **460 keel dates**, as significant events. Launch years from the tables do not fill the spider's `year_built`.
- **182 losses**, as "shipwrecking" events.
- **27 later operators** (Coast Guard, Army, Coast and Geodetic Survey and others), with an unknown end date. That they have ended is my inference.
- **107 home ports** (current ships) and **441 builders**.
- **Former names** added as aliases.
- **7 commissioned ships added** to the fleet and **34 US flags** (inferred from the ship being in commission).
- **Rename:** USS Chancellorsville to USS Robert Smalls, with no start date.

## NavSource

4,464 lines on 1,159 items cite NavSource, a volunteer-run archive, not an official record. Drop lines containing `navsource.net` if you want official sources only.

### Covered

Amphibious ships (LSTs and the rest), fleet oilers, T-AGOS, destroyers, Old Navy steam and sail, mine warfare, patrol vessels, auxiliaries, destroyer escorts, frigates, submarines, cruisers, battleships and carriers. `data/navsource/us_navy_ships.csv` keeps the facts from 17,164 entries, 1,722 of them matched to a Wikidata item. Unmatched rows can be matched later or used for new items.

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

About 2,415 ships: the 2,408 below plus the 7 added. This is worked out from the current `us_navy.csv` minus the batch, so re-run the spider to confirm it.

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

- **Still on the list:** `us_navy.csv` has 3,919 rows; this batch ends 1,511 of them and adds 7. A further 20 ended items have already left the list, in the re-pull that dropped shipwrecks.
- **17 struck or disposed ships** in the online register have no usable date.
- **SP/ID items left out:** 32 had no single matching row, 6 no full date, 8 were unclear.
- **Ships' Data 1920 to 1938:** most entries have no number to match, and Navy names are reused too often to match on name alone.
- `us_navy_stale_candidates.csv`: made before this batch, so some are now covered.
- Service craft and MSC ships were not checked against a current roster.

## Sources that added nothing

- `Army_Hulls_ocr.pdf`: Army hull and design numbers only.
- Shipscribe's "Auxiliary Vessel Types, 1946-1980": a menu of links.
