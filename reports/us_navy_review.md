# US Navy fleet review (27 December 2026)

Scope: ships operated by the United States Navy (Q11220). Military Sealift Command and the Coast Guard are separate fleets.

## Batch: `next_quickstatements.txt` (1,937 lines on 869 items)

Lint: 0 errors, 0 warnings. Preview: 0 failing lines. Run the whole file, once.

### 615 Navy operator statements ended

| Source | Items | What the date means |
|---|---|---|
| Naval Vessel Register (online) | 62 | Later of decommissioning and out of service |
| Naval Vessel Register (online) | 148 | Struck date, so "no later than" |
| Shipscribe SP & ID tables | 169 | Sold, returned, lost or transferred; can be after leaving commission |
| Naval Vessel Register, 1 January 1949 | 234 | Month of loss or disposal |
| Ships' Data, July 1929 | 2 | Sold (Hancock) and struck (Sylph) |

### Other statements

- **483 start dates** on the Navy operator statement: acquisition (tables, yacht list) or commissioning (register).
- **295 service entry dates** and **61 retirement dates** from the online register.
- **140 launch dates** and **14 keel dates**, as significant events. Launch years from the tables do not fill the spider's `year_built`.
- **76 losses**, as "shipwrecking" events.
- **17 later operators** (Coast Guard, Army, Coast and Geodetic Survey and others), with an unknown end date. That they have ended is my inference.
- **107 home ports** (current ships) and **35 builders**.
- **Former names** added as aliases.
- **7 commissioned ships added** to the fleet and **34 US flags** (inferred from the ship being in commission).
- **Rename:** USS Chancellorsville to USS Robert Smalls, with no start date.

## How the scans were read

- The 1949 register has no text layer. I read it with OCR, matching each date digit against confidently read examples, and matched ships on hull number (and name, where the ship had one). All 23 dates checked against one page were right; the rest were not checked by eye, and only two OCR failure modes are guarded against (unreadable and disagreeing readings).
- Rows it could not read confidently were left out, so another pass could find more.
- A few ships disposed of by 1949 were later taken back. The date ends the service the register records, not any later one.
- The yacht list dates were read off the page images.

## Current fleet

The online register lists 237 ships in commission, and all have a Wikidata item. USS Pueblo keeps its North Korean flag on Wikidata; it is still held there.

## Not settled

- **Still on the list:** `us_navy.csv` has 4,031 rows; this batch ends 615 and adds 7.
- **17 struck or disposed ships** in the online register have no usable date.
- **SP/ID items left out:** 32 had no single matching row, 6 no full date, 8 were unclear.
- **Ships' Data 1920 to 1938:** most entries have no number to match, and Navy names are reused too often to match on name alone.
- `us_navy_stale_candidates.csv`: made before this batch, so some are now covered.
- Service craft and MSC ships were not checked against a current roster.

## Sources that added nothing

- `Army_Hulls_ocr.pdf`: Army hull and design numbers only.
- Shipscribe's "Auxiliary Vessel Types, 1946-1980": a menu of links.
