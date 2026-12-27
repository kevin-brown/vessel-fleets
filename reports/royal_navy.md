# Royal Navy fleet review, 27 December 2026

**Run so far:** `next_quickstatements.txt` ran as [batch 92874](https://qs-dev.toolforge.org/batch/92874/), 1,412 of 1,412 done, and the Wikipedia file as [batch 92890](https://qs-dev.toolforge.org/batch/92890/), 3,650 of 3,650 done. Both files were then deleted. The sections below describe what they did. Still to run: a new `royal_navy_ends_wikipedia.txt` (986 lines, name pages and class articles), then the unknown (1,226) and dated (36) files. Line counts further down are from before the runs.

Scope: ships and submarines commissioned in the Royal Navy. The Royal Fleet Auxiliary and uncommissioned XV craft are left out.

## Result

- Every ship on the current roster has a Royal Navy operator statement on Wikidata. The roster is Wikipedia's list of active ships, a lead only; the Royal Navy's class pages were used as a partial check.
- `data/wikidata/royal_navy.csv` has 6,345 rows, mostly historical ships that Wikidata has never closed off.
- `next_quickstatements.txt` ends the Royal Navy operator statement on 26 ships that have left or were lost, and has 40 lines fixing leftover ships and ships still being built (below). Lint passes.

## Judgement calls in the batch

- **Lancaster:** end month is her last arrival in Bahrain (December 2025), not a stated decommissioning date.
- **Argyll, Westminster:** year 2025. They were still being decommissioned in April 2025 and Westminster was towed for disposal in September.
- **Iron Duke, Richmond:** year 2026. Both are reported as former ships by October 2026.
- **Albion, Bulwark:** year 2025, from the November 2024 announcement ("by the end of March 2025") and Albion awaiting disposal in August 2026.
- **Penzance:** year 2024, her farewell from the Clyde; formal decommissioning followed elsewhere.
- **Sales:** where only a sale date is known, the sale month is the end date (your call). Cochrane, Lynch and Bijoy have no sale month and stay "unknown value". London keeps 1999, her decommissioning.
- **Ocean, Montrose, Sheffield D80, Antelope, Coventry:** day precision, as sourced.

## Not changed

- **Kingfisher, Tiger Bay, Navigator, Manxman:** still listed; no usable source checked.
- **Flags:** many current ships have none. I found no per-ship source.

## Historical ships

The remaining Royal Navy statements are ended by the sourced lines now in `next_quickstatements.txt` (1,287 ships) and three more files. No ship is ended twice.

| File | Lines | End date | Reference |
|---|---|---|---|
| `royal_navy_ends_wikipedia.txt` | 3,650 | From the ship's own Wikipedia article | "Imported from English Wikipedia", with a permanent link |
| `royal_navy_ends_dated.txt` | 53 | From an event on the item | None: the event has none |
| `royal_navy_ends_unknown.txt` | 2,195 | Unknown value | None |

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

- **GlobalSecurity disposals 1982–2010 (22 ships):** dated to the sale month. Rows left blank on the page share the date of the row above.
- **Sold before being lost (24 ships):** dated to the sale given in the Loss List notes.
- **Monmouth** 30 June 2021 and **Walney** 2010, from Forces News.
- **Bristol:** left unknown. Forces News says decommissioned in 1991 in one article and about 2020 in another.

## From Wikipedia

- **How it was read:** the Royal Navy career box in each ship's article: decommissioning date from 1945 on, otherwise the dated fate (sold, broken up, lost and so on).
- **Accuracy:** against 317 ships already dated from other sources, the year agrees for 288 and the date as precisely as both give it for 243. The articles are read by script, not by eye; a random sample of 20 matched its article text.
- **Several references:** where sources agree, the line carries each, and takes the most precise date among them.
- **Held back:** another operator started earlier (43), the year does not fit the ship (10), the item mentions a later year (5), or it disagrees with an event on the item (29).

## Sources that disagree (kept the non-Wikipedia date)

Check these before running; some may be the wrong ship.

| Ship | Used | Wikipedia says |
|---|---|---|
| Bagshot (Q5631486) | lost 1951-09 | sold 1947, mined later: probably the better end date |
| Cornflower (Q105393895) | lost 1941-12 | sold 1940 |
| Britomart (Q1564454) | lost 1809-10 | sold 1819 |
| Hermes (Q85765269) | lost 1797-01 | sold 1802 |
| Camilla (Q5631767) | 1825 | sold 1831 |
| Ethalion (Q5632335) | 1835-05 | broken up 1877 |
| Claudia (Q5631891) | 1807-08 | wrecked January 1809 |
| Jersey (Q5632928) | 1694-05 | captured 1691 |

- **Sold before being handed over (your call):** Apollo, Amazon, Arrow, Alacrity, Avenger, Broadsword, Battleaxe, Brazen, Brilliant and Peacock take the later decommissioning date. Only Wikipedia gives it, so they are in the Wikipedia file.
- **Andromeda, Sheffield F96, Cottesmore:** Wikipedia has the ship decommissioned before the sale month used.

## Leftover ships (also in `next_quickstatements.txt`)

- **Never completed, statement removed (16):** Aztec, Balm, Gloriosa, Harebell, Hemlock, Ivy, Ling, Conqueror, Temeraire, Lion, Thunderer, Hollesley Bay, R5, R6, Zealous and L32. Wikidata types most as "abandoned entity"; Wikipedia lists L32 as broken up after being started.
- **Replicas, statement removed (2):** Beagle (Q110615751) and K1 Britannia.
- **Pictou:** the undated duplicate statement is removed; the other ends with the sale of 13 August 1818.
- **Growler:** two separate spells, 1813, and from May 1814 with an unknown end. Both statements are removed and added again.
- **Chiddingfold:** ends July 2026, from Wikipedia.
- **Not yet delivered, statement removed (15):** the eight Type 26 frigates, five Type 31 frigates, Achilles and Dreadnought. Add each statement back, with a start date, when the ship commissions.
- **Left alone:** XV Patrick Blackett.

## Owners (also in `next_quickstatements.txt`)

- **59 serving ships** get the Ministry of Defence as owner. None had an owner statement.
- **Source:** the Defence Maritime Regulator notice DMR/RN/2025/09, which gives the Ministry of Defence as owner of all MOD ships that need IMO registration. It does not name ships, and not every warship has an IMO number.
- **HMS Victory** is left out: her care passed from the Ministry to a trust under the National Museum of the Royal Navy in 2012, and I have not settled who holds title.
- **HMS Protector** already has the Ministry as owner.
- Ships that have left, and ships not yet delivered, get no owner.

## From the "HMS name" list pages

- **833 more ships** get an end date from the entry for them on the Wikipedia page listing ships of that name, mostly a year only.
- **Matching:** the entry's link to the ship's article, or else its launch year and ship type.
- **Test:** on ships dated from other sources, the year agreed for 238 of 247.
- **Left out:** entries with more than one end year, or where it is unclear whether a capture was how the ship was acquired or lost.
- **Source copy:** some pages came from the live site, the rest from Wikimedia's database dump of early December 2026. Each reference links the revision read.

## From the class articles

- **153 more ships** get an end date from the table or list in their class's Wikipedia article.
- **Matching:** within the ship's own class, by article link, or else name and launch year.
- **Test:** on ships dated from other sources, the year agreed for 101 of 104.
- **Left out:** rows where the ship went to another navy or owner before its final date.

## Question for you

- **Duplicate to merge:** HMS Dagger Q115804600 and Q110140958. The Cutlass class has only two boats, Cutlass and Dagger.
