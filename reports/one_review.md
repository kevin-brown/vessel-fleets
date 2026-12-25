# ONE fleet review, batch 1 (25 December 2026 UTC)

## Where the fleet stands
- ONE's [fleet list](https://www.one-line.com/en/fleet-list) (updated 24 December 2026) has 288 ships. `one.csv` has 36.
- IMO numbers came from the certificates linked on that list, or from the registries by name.
- 249 of the 288 already have a Wikidata item. Most lack only the operator.

## What the batch does (`next_quickstatements.txt`)
2,368 lines on 184 ships: the ones in `one.csv` plus those on ONE's list named ONE, NYK or MOL, or ending in "Bridge". Run it once.

- Adds ONE as operator to 120 existing items and creates 28.
- Relabels 64 items, adds 62 official names and ends 19 (end date unknown).
- Replaces the current flag on 34 existing items where ONE's list and a registry both contradict it (old flag ends, date unknown), and adds one to 17 that had none.
- Fills in tonnages, TEU capacity, build date, call sign, port of registry, dimensions, deadweight, builder and yard number.
- Adds references to existing unreferenced statements where a source gives the same value.
- Every statement has a reference. Labels, aliases and descriptions cannot carry one on Wikidata.

## Coverage after the batch (of 184)
Gross tonnage 184, build year 184, flag 182, build date (P571) 182, net tonnage and TEU 181, port 174, call sign 172, length 171, deadweight 135, builder 120, width or beam 84, yard number 75, MMSI 56.

## Judgement calls
- Sources: ONE's fleet list and certificates, the DNV register (DNV-classed ships only), US Coast Guard PSIX (records dated 2024 or later for names, flags and call signs) and EU MRV.
- ClassNK, which classes most of the fleet, refused scripted searches. The ITU list, the official source for MMSI, returned no results to scripted searches. MMSI was not taken from ship trackers.
- A flag change rests on ONE's list plus DNV, MRV 2025 or PSIX. No start dates are known.
- Old call signs and ports are ended where the flag changed. Old MMSIs may now be stale.
- Ship managers recorded as operator (Anglo-Eastern, Columbia and others) are left in place, as are NYK and K Line statements.
- ONE's certificate for NYK Rigel carries NYK Remus's IMO, and the one for Seaspan Bravo carries Seaspan Beyond's. The registry numbers were used.
- Seaspan Benefactor's old "People's Republic of China" flag is preferred rank. It is ended but plain queries will still return it until the rank is lowered.
- Owners were added only where DNV names ONE.

## Not in this batch
- **115 ships with other names** (`one_unconfirmed.csv`). ONE's list includes other lines' ships, probably shared services or slot charters. Each needs a charter check. 11 are in HMM's fleet and 1 in MSC's.
- **Six Seaspan B-class ships** (9685322, 9685334, 9685346, 9685358, 9713349, 9713363): ONE's list still has them, but Wikidata shows HMM from the HMM fleet list. Left as is.
- **21 flag differences** (`one_flag_differences.csv`): no second source backs ONE's list.
- **Seaspan Osprey, Falcon, Harrier** (9786736, 9793909, 9793923): in `one.csv` but not on ONE's list. Falcon reported to EU MRV in 2025 as Parana Express. Left as is.
- Owners were not reviewed beyond that.
