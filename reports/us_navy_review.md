# US Navy fleet review (27 December 2026)

Scope: ships operated by the United States Navy (Q11220). Military Sealift Command and the Coast Guard are separate fleets. Source: the Naval Vessel Register (NVR).

## Batch: `next_quickstatements.txt` (439 lines)

- **62 operator statements ended**, each at the later of the NVR decommissioning and out-of-service dates. Matched on both hull number and name.
- **148 more ended at the NVR struck date**, where it gives no decommissioning or out-of-service date. These mean "no later than": the ship may have left service years earlier.
- **169 ended from Shipscribe's SP & ID tables** (the First World War acquisitions: patrol boats, auxiliaries, harbour craft), matched on both SP/ID number and name. The date is the table's disposal date (sold, returned to owner, lost or transferred), which can be later than the day the ship left commission. The tables are a secondary compilation by Stephen S. Roberts; the small combatants page is the copy you pasted.
- **2 ended from Ships' Data, July 1929:** Hancock (AP-3, sold) and Sylph (PY-5, struck), matched on hull number and name.
- Of the 381 ended items, 362 then have no current operator, 18 keep a foreign navy and 1 keeps a shipping company.
- **7 commissioned ships added** to the fleet: Wichita, Billings, Cooperstown, Savannah, Hershel "Woody" Williams, Miguel Keith, John L. Canley.
- **34 flags added.** The NVR does not state a flag; US is inferred from the ship being in commission.
- **Rename:** USS Chancellorsville to USS Robert Smalls, with no start date because the NVR gives none.

Lint: 0 errors, 0 warnings. Preview: 0 failing lines. None of the NVR end dates were on Wikidata when this was built, so the whole file is still to be run, once.

## Current fleet

The NVR lists 237 ships in commission, and all have a Wikidata item. USS Pueblo keeps its North Korean flag on Wikidata; it is still held there.

## Not settled

- **SP/ID items left out:** 32 had no single row matching on number and name, 6 had no full disposal date, and 8 rows were unclear (unaccounted for, questionable Navy status, reacquired, or reclassed as a small boat).
- **Other Ships' Data entries** (1920, 1924, 1929, 1931, 1938): the lists mostly give a name without a number that Wikidata shares, and Navy names are reused too often to match on name alone.

- **The list is still far from clean.** `us_navy.csv` has 4,031 rows; this batch ends 381 and adds 7.
- **17 struck or disposed ships** matched the NVR but it gives no decommissioning, out-of-service or struck date.
- **Older ships** mostly are not in the NVR, which says ships disposed of before 1987 are largely missing. DANFS is the likely source.
- `us_navy_stale_candidates.csv`: 1,634 rows still to check, made before the batch, so some are now covered. They are candidates, not confirmed errors.
- MARAD's Vessel History Database (vesselhistory.marad.dot.gov) may date some auxiliaries. DANFS did not answer from this environment.
- Service craft and MSC ships in the fleet list were not checked against a current roster.
