# US Coast Guard fleet review, 2026-12-25 (partial)

## The batch: next_quickstatements.txt (22 lines)

Adds "operator: United States Coast Guard" to 22 cutters that exist on Wikidata
but are not in the Coast Guard list. Preview: 0 lines would fail.

- 14 of them list only the US Navy as operator; 8 list no Coast Guard or Navy operator.
- Navy statements are left in place. The Navy spider skips ships that also name the Coast Guard.
- Source: US Coast Guard PSIX vessel records. **They are old** (certificates 1995-2005;
  Katmai Bay and Sturgeon Bay show none). They show these are Coast Guard cutters,
  not that they are still in service today. I took current service from Wikipedia's
  equipment list (a lead only) and from no retirement date on Wikidata.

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

## Boats (under 65 ft)

Not covered by the batch. Wikipedia's equipment list (a lead only) gives about 1,400 boats.

- I searched Wikidata and found boat **classes** (47-ft and 52-ft Motor Lifeboat, Response
  Boat - Medium and others) but no item for an individual boat in current service.
  CG 36500 is an individual boat, a preserved one.
- The four 52-ft lifeboats (Victory, Invincible, Triumph, Intrepid) were individually named.
  Search results say they were retired in 2021; Wikipedia's equipment list still counts them.
- The list includes a class item as if it were a vessel: "USCG wooden-hulled 52-foot Motor
  Lifeboat" (Q141429178). Its class should be a boat class, not a motor lifeboat.
- The spider already accepts any watercraft, so boats would appear once they have items.

## Questions for you

The Coast Guard websites refuse automated requests, even with network access allowed.
Could you open these and paste the text or screenshots?

1. Mustang retirement release:
   https://www.news.uscg.mil/Press-Releases/Article/4154295/
2. Liberty retirement release:
   https://www.news.uscg.mil/Press-Releases/Article/4170932/
3. Atlantic Area cutter list: https://www.atlanticarea.uscg.mil/AtlanticAreaCutters/
   (and the Pacific Area equivalent), which would source most of the rest.

4. Boats: should the fleet have one item per hull number (about 1,400, each needing a
   source), only named or notable boats, or classes left as they are?
