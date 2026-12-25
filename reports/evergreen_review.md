# Evergreen fleet review, 2026-12-25

Batch: `next_quickstatements.txt` (442 lines, 55 existing items and 8 new ones). Not yet run.

- Adds 42 ships to the fleet (34 existing items, 8 new). The CSV now has 36.
- Names 8 items that only had "IMO ..." labels, and renames Ever Bonny to Ital Bonny
  and Thalassa Pistis to Ever Top.
- Adds missing flags, call signs, MMSI numbers, ports, names and tonnage.
- Adds references to existing statements where a source gives the same value.
- Every statement added has a reference. Labels, aliases and descriptions cannot carry one.
- Replaces Taurus's call sign (it repeated Talos's) with 9HA4372, per DNV and USCG.
- Spider: added Italia Marittima (Q1675041).

## Judgement calls
- Operator for most ships rests on EU MRV, where "company" is the safety (ISM) manager:
  Evergreen Marine or Italia Marittima. Uni-Phoenix is from the 2024 report.
- Six Costamare ships (Triton, Titan, Talos, Taurus, Theseus, Arkadia) rest on its fleet
  list of 2026-10-27. "Evergreen/(*)" is read as Evergreen now, then an undisclosed charterer.
- Arkadia's item was matched on name, build year and size; the list gives no IMO number.
- No operator start dates, as no source gives them.

## Sources for particulars
EU MRV, ITU MARS, US Coast Guard PSIX, the DNV register (six Costamare ships only)
and Costamare. USCG lengths are converted from feet to metres.

## Still blank (of 70 ships)
Deadweight 52, yard number 45, builder 26, MMSI 20, call sign 19, length 14,
gross tonnage 13, build year 10, port 9, official name 7, flag 1.
ABS refuses automated use; ClassNK, Tokyo MOU and Paris MoU could not be queried.

## Differences not changed
- Triton class: Wikidata gross tonnage 148,386 to 148,401, DNV 149,210.
- Theseus: Wikidata deadweight 131,600, DNV 165,318 (its sisters are about 165,000 on DNV's figures).
- Existing values with no matching source are still unreferenced.

## Left out
- Evergreen's four websites refuse Claude's agents in robots.txt. Their homepages were
  fetched once before that was read; nothing from them was used.
- Bulk carriers with Ever names (First Steamship and others) are not Evergreen Line ships.
- 9168867, formerly Ever Ursula, is now MSC Ursula VI.
- The roster is not complete. See `open_questions.md`.
