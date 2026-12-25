# US Coast Guard fleet review, 2026-12-25 (partial)

## The batch: next_quickstatements.txt

**Run it once only**: a second run would create the new items again.
Hull numbers (P879) are set on all new items and on 78 existing cutters (3 already had one):
full form for cutters (WLM-551), number only for boats.

| Part | Count | Source |
|---|---|---|
| Coast Guard added as operator, existing cutters | 81 | PSIX 22; Coast Guard history office cutter list 59 |
| New cutter items | 40 | Cutter list |
| New boat items | 496 | VesselFinder 402 (you approved it as a reference); PSIX 94 |

- The cutter list mixes retired and serving ships without marking which. Current service rests
  on Wikipedia and on no retirement being recorded.
- VesselFinder records carry an MMSI, added as well (also to 42 of the PSIX boats).
  Two boats have two MMSIs, so neither was added.
- PSIX never clears old records: the PSIX-only boats are not confirmed in service.
- Boats: about 496 of 1,400. VesselFinder shows at most 10 pages per search.

## Found but not fixed

**Possible duplicate items** (same name, please check and merge):

| Cutter | Items |
|---|---|
| Jacob Poroo | Q124329028, Q124362798 |
| Terrell Horne | Q124329079, Q124408770 |
| Benjamin Bottoms | Q124329108, Q124416102 |
| William Hart | Q124329156, Q130288130 |
| Oliver Henry | Q124329574, Q130366386 |
| Robert Goldman | Q124329611, Q130547023 |
| Clarence Sutphin Jr. | Q124331424, Q142378350 |
| Melvin Bell | Q124336688, Q135415217 |

**More cutters still missing the Coast Guard operator**, with no usable source yet:
most of the 210-ft Reliance class, four 270-ft Famous class (Northland Q7866163,
Escanaba Q7866077, Thetis Q7866273, Mohawk Q7866153), several National Security
Cutters, several Bay, Juniper and Marine Protector cutters, and the small tenders and tugs.

**No Wikidata item found** by name (not searched by hull number, so check before creating):
Thunder Bay, most 75-ft and 65-ft tenders, and most 65-ft tugs.

**Listed but probably wrong:**
- Mustang (Q7866161) and Liberty (Q16202112): search results report both retired in 2025.
- The list also holds historic ships, museum ships, a boat type (LCM) and
  P191 Starobilsk, which is Ukrainian.

## Not checked

Flags, owners, names and history. Decommissioned 210-ft and 87-ft cutters were not sorted
from active ones.

## Retired or not

Ships of unknown status are included, at your request, and will show as current.
`coast_guard_status_to_check.csv` lists the 115 to verify: the classes with known or
likely retirements, the PSIX-only boats, and Mustang and Liberty.

Still left out: cutter classes that are long retired (for example the Hamilton and Island
classes), and boats with no record in PSIX or on VesselFinder.

## Scraper

No change needed: it already accepts boats. Do not turn on `exclude_decommissioned` for the
Coast Guard yet: it would drop Eagle, whose item records a 1939 decommissioning and no
later commissioning.

## Questions for you

1. A current Coast Guard list, or screenshots of its unit pages, would settle the statuses
   in coast_guard_status_to_check.csv.
