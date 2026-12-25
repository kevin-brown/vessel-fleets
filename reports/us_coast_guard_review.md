# US Coast Guard fleet review, 2026-12-25 (partial)

## The batch: next_quickstatements.txt

Two parts: 22 lines for existing cutters, then 94 new boat items. Preview: nothing fails.
**Run it once only**: a second run would create the boats again.

### 22 cutter lines

Adds "operator: United States Coast Guard" to 22 cutters that exist on Wikidata
but are not in the Coast Guard list. 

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

The batch creates **94** of about 1,400 boats (the Wikipedia figure):
Mostly 25, 29, 45 and 47-ft types.

- Source: US Coast Guard PSIX, searched by hull number. It never clears old records, so
  **none of these is confirmed to be still in service**. The 25-ft boats are the most
  doubtful, as that type is being replaced.
- Left out: types I believe are retired, records marked inactive or scrapped, and the
  64-ft and 65-ft records, none of which passed those filters.
- Each item gets a label, "boat" class, operator, US flag and name. No boat-type link
  (P289): the source does not state the type.
- For scale, a 2021 DHS report gives 117 47-ft lifeboats; PSIX yielded 18.
  https://www.dhs.gov/sites/default/files/publications/uscg_-_motor_lifeboat_assessment.pdf
- I found no list of the other boats. Coast Guard sites and DVIDS refuse automated requests.
- "USCG wooden-hulled 52-foot Motor Lifeboat" (Q141429178) is a type listed as a vessel.
  Its class on Wikidata should be a boat class.

## Other sources tried for the boats

- **45-ft Response Boats:** Wikipedia says they run from 45601 to 45774, with a partial
  station table. That is 174 numbers, matching the 174 boats in the DHS report. The report
  gives the count, not the numbers. https://en.wikipedia.org/wiki/Response_Boat_%E2%80%93_Medium
- **47-ft lifeboats:** search results show numbering starts at 47200; no end found.
- Refused my requests: media.defense.gov, apps.dtic.mil, radioreference.com,
  shipspotting.com, globalsecurity.org. The blog (mt-milcom) did not resolve.
- USASpending answers, but the contract entries I saw give no hull numbers.
- Not tested further: GSA Auctions (retired boats only), Wikimedia Commons (rate limited;
  dated photos could show single hulls, as leads).
- Not tried yet: a FOIA request to the Coast Guard for its boat list.

## Tracking site and the links you sent

- **VesselFinder** shows 413 boat hull numbers: 29-ft 201, 45-ft 114, 47-ft 95, 49-ft 2,
  33-ft 1. It shows only 10 pages per search, so there are more. With the database and the
  Wikipedia table that makes 485 numbers. The fleet-review rules treat tracking sites as
  leads, not references, so none are in the batch from it.
- **Duramax reference list:** a parts maker's list of cutters; no boat hull numbers.
- **Naval Cover Museum:** an index of designations for postal covers; I found no boat list.
- **Together We Served** and the **Coast Guard history page**: refused automated requests.

## Scraper

No change needed: it already accepts boats. Do not turn on `exclude_decommissioned` for the
Coast Guard yet: it would drop Eagle, whose item records a 1939 decommissioning and no
later commissioning.

## Questions for you

The Coast Guard websites refuse automated requests, even with network access allowed.
Could you open these and paste the text or screenshots?

1. Mustang retirement release:
   https://www.news.uscg.mil/Press-Releases/Article/4154295/
2. Liberty retirement release:
   https://www.news.uscg.mil/Press-Releases/Article/4170932/
3. Atlantic Area cutter list: https://www.atlanticarea.uscg.mil/AtlanticAreaCutters/
   (and the Pacific Area equivalent), which would source most of the rest.

4. Do you have, or can you request, a Coast Guard boat list by hull number? It is the
   only way I see to reach the other boats.
