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

- **Operator statements, batch ready:** `reports/next_quickstatements.txt` (100 lines) replaces the Royal Navy operator statement on 50 current ships. Each new statement cites the official Royal Navy or MoD page the ship's Wikipedia article uses. Those pages are listed in `reports/royal_navy_operator_sources.csv`.
- **Start dates:** the new statements keep each ship's existing start date. Many cited pages are news items, which show the ship is Royal Navy but not always her commissioning date. Those dates still need a date source.
- **Removing the Wikipedia import:** QuickStatements can't remove one reference from a statement. The batch does it by removing each statement and adding a new one, so the statement IDs change. I checked the QuickStatements help page but couldn't load it. The only removal syntax the skill documents is `-STATEMENT`, and I found no documented way to delete a single reference.
- **Not yet sourced:** Ambush, Astute, Blazer, Daring, Dauntless, Duncan, Scott, Vanguard and Victory have no live official page. Protector and Stirling Castle have no Wikipedia article.
- **Historic ships:** the other operator statements on the ships in this report have not been started.
