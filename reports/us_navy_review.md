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
