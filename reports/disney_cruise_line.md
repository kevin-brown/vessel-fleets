# Disney Cruise Line fleet review, 26 December 2026

## Do this first
Merge Q83565106 into Q198957 (Disney Wonder). Both carry IMO 9126819. Then run `next_quickstatements.txt`.

## Result
- All 8 delivered ships are on Wikidata and in the CSV, with Disney Cruise Line as operator and the Bahamas as flag. None is missing.
- The CSV also lists Disney Believe (Q138717409), which is still under construction. It shows as "IMO 1081544". The batch takes it off.

## What the batch does (59 lines, 9 items)
- References the flag (US Coast Guard) and operator statements of the 8 delivered ships.
- Adds the operator start (delivery date) for Dream, Fantasy, Wish, Treasure, Destiny and Adventure.
- Adds official names to 7 ships, and Adventure's service entry (10 March 2026).
- Gives Believe its IMO number and name.
- Removes Believe's operator statement (it had no references). Add it back, with a delivery date, once the ship is delivered.

- References existing IMO numbers, and call signs, gross tonnages, yard numbers and ports of registry where the US Coast Guard or EU MRV record agrees.
- Adds Disney Adventure's call sign (C6EM2) and Disney Wonder's yard number (5990).

- Replaces Disney Dream's service entry of 2010 (cited to a ship tracker) with 26 January 2011. The CSV's year_built for Dream will change to 2011.

- References the MMSI numbers of the 8 delivered ships to VesselFinder, a ship tracker. All 8 matched.

## Found but not changed
- Gross tonnage: Wikidata has 144,000 for Wish and Destiny; the Coast Guard records 144,256.
- Disney Adventure's yard number: Wikidata has NB-125; the Coast Guard records 215.
- Magic, Wonder, Fantasy and Dream have only a year for service entry.
- No ship class on Magic, Wonder, Dream, Fantasy and Adventure. No passenger capacity on Fantasy and Adventure.
- Magic has no port of registry, and no source was found.

## Not settled
- No operator start for Magic (1998) or Wonder (1999): no usable source found for the delivery dates.
- No flag start dates. Equasis history would give them; the current flag does not depend on it.
- Owner is left as it is: "Disney Cruise Line" on four ships, "The Walt Disney Company" on the rest.
- Disney Imagination (the Japan ship, due 2029) is to be operated by Oriental Land, so it is not in this fleet.
