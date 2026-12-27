# Royal Navy fleet review, 27 December 2026

Scope: ships and submarines commissioned in the Royal Navy. The Royal Fleet Auxiliary and uncommissioned XV craft are left out.

## Result

- Every ship on the current roster has a Royal Navy operator statement on Wikidata. The roster is Wikipedia's list of active ships, a lead only; the Royal Navy's class pages were used as a partial check.
- `data/wikidata/royal_navy.csv` has 6,345 rows, mostly historical ships that Wikidata has never closed off.
- `next_quickstatements.txt` ends the Royal Navy operator statement on 26 ships that have left or were lost. Lint and preview pass.

## Judgement calls in the batch

- **Lancaster:** end month is her last arrival in Bahrain (December 2025), not a stated decommissioning date.
- **Argyll, Westminster:** year 2025. They were still being decommissioned in April 2025 and Westminster was towed for disposal in September.
- **Iron Duke, Richmond:** year 2026. Both are reported as former ships by October 2026.
- **Albion, Bulwark:** year 2025, from the November 2024 announcement ("by the end of March 2025") and Albion awaiting disposal in August 2026.
- **Penzance:** year 2024, her farewell from the Clyde; formal decommissioning followed elsewhere.
- **Sales:** where only a sale date is known, the sale month is the end date (your call). Cochrane, Lynch and Bijoy have no sale month and stay "unknown value". London keeps 1999, her decommissioning.
- **Ocean, Montrose, Sheffield D80, Antelope, Coventry:** day precision, as sourced.

## Not changed

- **Chiddingfold:** retirement announced on 13 July 2026, but I found nothing saying it is complete.
- **Kingfisher, Tiger Bay, Navigator, Manxman:** still listed; no usable source checked.
- **HMS Beagle (Q110615751):** a proposed replica with a Royal Navy operator statement. It looks wrong.
- **Flags:** many current ships have none. I found no per-ship source.

## Historical ships

Three more files end the remaining Royal Navy statements. No ship is in two files, or in the first batch.

| File | Lines | End date | Reference |
|---|---|---|---|
| `royal_navy_ends_sourced.txt` | 1,238 | 24 sales from Loss List notes, 39 more from the Loss List (related ship types), 32 from GlobalSecurity, 5 from Forces News, 3 from Navy General Board, 3 from a Portsmouth News list, 22 from uboat.net, 1,084 from the Royal Navy Loss List, 20 from Parkes (1922), 6 from events on the item | Loss List, Parkes with page number, or the event's own reference (not re-read) |
| `royal_navy_ends_dated.txt` | 90 | From the same kind of event | None: the event has none |
| `royal_navy_ends_unknown.txt` | 5,857 | Unknown value | None |

- The last two break the project rule that every line has a reference, so `fleet.py lint` will reject them.
- "Unknown" rests on age (nothing on the item later than 1979), or, for later and undated items, on my reading that they are not on the active list.
- Held back: cancelled, planned or replica ships (30), items with two or more Royal Navy statements (3), and ships that may still be in use or are not yet built (Brecon, Cromer, the Type 26s, Patrick Blackett, Chiddingfold and one blank item).
- Better sources exist but refuse Claude's crawler: Three Decks, uboat.net and the Dreadnought Project. Three Decks IDs are on about 2,000 items, if you want to check ships by hand.

## From Parkes, *Ships of the Royal Navy* (1922)

- **Invincible:** year 1916. The book says "sunk at Jutland" without giving the year.
- **J-class submarines:** unknown value. The book says they were presented to Australia in 1918; I believe it was 1919.
- **Chatham (Q729875):** left unknown and unsourced. The book has her going to New Zealand in 1920, but I recall that she later returned to the Royal Navy.

## From the Royal Navy Loss List

- **Matching:** same name and a launch year within one of the item's. 12 without a launch year were matched on name and ship type, the only candidate either way.
- **End date:** the date of loss. 01/01 dates and those flagged "year only" are written as the year.
- **Held back (99):** the notes show service ended on another date, or may have (sold or paid off first, lent, written off and scrapped later, sunk as a target).
- **Also not used:** losses whose notes mention salvage or recovery, ships matching several losses, and dates that disagree with an event on the item.
- **Reference:** the list page, with the ship's name as given there. The list has no per-ship link that I know of.

## From uboat.net (your saved page)

It gives a date of loss and a page for each ship. Of the ships already dated from the Loss List, 140 agree with it exactly and 25 do not. I kept the Loss List date; these differ by more than two days:

| Ship | Loss List (used) | uboat.net |
|---|---|---|
| HMS Salmon (Q1565307) | 1940-07-09 | 1940-07-16 |
| HMS Thames (Q5634616) | 1940-07-23 | 1940-08-03 |
| HMS P33 (Q5633656) | 1941-08-20 | 1941-08-00 |
| HMS Triumph (Q1565582) | 1942-01-20 | 1942-01-09 |
| HMS Thorn (Q1565536) | 1942-08-11 | 1942-08-07 |
| HMS Tigris (Q1565549) | 1943-02-27 | 1943-03-10 |
| HMS Saracen (Q1565312) | 1943-08-18 | 1943-08-14 |
| HMS Usurper (Q5634787) | 1943-10-04 | 1943-10-00 |
| HMS Inglefield (Q3022185) | 1944-02-18 | 1944-02-25 |
| HMS Syrtis (Q1304106) | 1944-03-28 | 1944-03-00 |
| HMS Sickle (Q1565360) | 1944-06-18 | 1944-06-00 |

## From GlobalSecurity and Forces News

- **GlobalSecurity disposals 1982–2010 (32 ships):** dated to the sale month. Rows left blank on the page share the date of the row above.
- **Sold before being lost (24 ships):** dated to the sale given in the Loss List notes.
- **Monmouth** 30 June 2021 and **Walney** 2010, from Forces News.
- **Bristol:** left unknown. Forces News says decommissioned in 1991 in one article and about 2020 in another.

## Question for you

- **Possible duplicate:** is HMS Dagger Q115804600 the same boat as Q110140958? Both are described as 2022 Cutlass-class boats. If so, please merge them.
