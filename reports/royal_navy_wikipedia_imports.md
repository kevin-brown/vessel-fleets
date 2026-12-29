# Royal Navy items: unsourced statements

28 December 2026 · from Wikidata, Royal Navy items with statements imported from English Wikipedia

## Scope

This report covers ten properties. Structural properties and identifiers (different from, instance of, image, Freebase, Commons, Dreadnought and Three Decks IDs) are left out.

| Property | Unsourced statements |
|---|---|
| significant event (P793) | 16,299 |
| operator (P137) | 8,332 |
| name (P2561) | 8,304 |
| vessel class (P289) | 6,516 |
| country of origin (P495) | 5,308 |
| service entry (P729) | 4,603 |
| manufacturer (P176) | 4,378 |
| participated in conflict (P607) | 2,225 |
| pennant number (P879) | 2,096 |
| country of registry (P8047) | 1,129 |

Total: **59,190 unsourced statements** across **7,808 ships**. A statement counts as unsourced if it has no reference, or only an import reference (P143, P4656, P813).

## Royal Navy operator statements

The operator statements are the most urgent, since the end and start dates depend on them.

- Operator statements on these ships: 9,600
- Imported from Wikipedia only: 6,677
- No reference: 1,564
- Imported from another wiki only: 91
- With a specific source: 1,268

## Where to look

These are suggestions from general knowledge. None has been checked against the source yet.

**Royal Navy ships and dates (operator, service entry, significant events, pennant numbers, flags)**
- Naval-history.net: Royal Navy ship lists and convoy and operation records, good for WWI and WWII.
- The National Archives (ADM ship records) and the Navy Lists in the National Library of Scotland digital archive.
- Royal Navy and Ministry of Defence news releases and fleet pages, for current ships.
- Equasis and EU MRV, for flags.

**Vessel class and conflicts**
- Navypedia, for class lists and pennant numbers.
- Naval-history.net, for operations and battles.
- Wikipedia class and battle articles, which can be cited directly.

**Country of origin and manufacturer**
- Builder histories: Clyde-built, Tyne Built Ships and Sunderland-built registers.
- Miramar Ship Index, which is paid.
- Lloyd's Register, for historic ships.

**Names**
- The same sources as the ship's dates, which usually give the name at each period.

**Blocked for automated access:** the Dreadnought Project, Three Decks and uboat.net refuse crawlers. Ask the user to open these pages and share screenshots or text.

## Sourcing progress

- **Operator statements, batch ready:** `reports/next_quickstatements.txt` (114 lines) replaces the Royal Navy operator statement on 57 current ships and adds 9 flag lines for Stirling Castle and Protector. Each new statement cites the official Royal Navy or MoD page the ship's Wikipedia article uses. Those pages are listed in `reports/royal_navy_operator_sources.csv`.
- **Start dates:** the new statements keep each ship's existing start date. Many cited pages are news items, which show the ship is Royal Navy but not always her commissioning date. Those dates still need a date source.
- **Removing the Wikipedia import:** QuickStatements can't remove one reference from a statement. The batch does it by removing each statement and adding a new one, so the statement IDs change. I checked the QuickStatements help page but couldn't load it. The only removal syntax the skill documents is `-STATEMENT`, and I found no documented way to delete a single reference.
- **Current ships:** the batch covers 57 of the 61 current ships. Ambush, Astute, Blazer, Daring, Dauntless, Duncan and Vanguard are in it with their official pages. Scott and Victory still have no usable page: Scott's status is unclear, and the RN pages give Victory's launch date (1765), not the 1778 start on Wikidata. Protector and Stirling Castle have no Wikipedia article.
- **Historic ships:** the other operator statements have not been started. The sourcing work below is for them.

### Ship-only re-run

The earlier count of 7,183 ships included items that are not ships. Limiting the query to items that are instances of ship (P31 → subclass of ship, Q11446) gives:

- Ship items with a Royal Navy operator statement: **6,538**
- Ships with at least one unsourced Royal Navy operator statement: **5,255**. Ships are unsourced when a statement has no reference with a URL (P854). Import references count as unsourced.
- Compared with the earlier list, 5,147 ships are in both. 2,036 earlier items drop out, and 108 are new. Neither group has been checked by hand yet.

The list is in `unsourced_ops_ships_filtered.json` in the scratchpad, outside the repository.

### Dates from historical sources

Four sources are being used for entry and exit dates. None of them is cited in Wikidata yet.

- **Navy Lists (archive.org).** Volumes for 1913 to 1921 and 1939 to 1945 are downloaded. The 1914 volume gives 74 ship entries with class and tonnage. Of those, 48 match one Wikidata item by name and class, 8 are ambiguous, 12 are class mismatches and 6 have no item. The 1939 volume gives 52 entries, with 11 class matches. The 1940 to 1945 volumes list officers rather than ships, so they can't be matched by class. Tonnage has not been checked yet.
- **naval-history.net chronology pages.** 106 of 1,004 pages have been saved. The fetch was interrupted and is being resumed in chunks.
- **Wikipedia dump.** The full English Wikipedia dump is being downloaded to find the citations each article uses. It was 16.6 GB of 27.1 GB at the last check.
- **Name reuse.** Names were often reused, so a match on name alone is not enough. Each match needs its class and tonnage to agree with the source.
