# ONE fleet review, batch 1 (25 December 2026 UTC)

## Where the fleet stands
- ONE's [fleet list](https://www.one-line.com/en/fleet-list) (updated 24 December 2026) has 288 ships. `one.csv` has 36.
- IMO numbers came from the certificates linked on that list, or from the registries by name.
- 249 of the 288 already have a Wikidata item. Most lack only the operator.

## What the batch does (`next_quickstatements.txt`)
Covers ships named ONE, NYK or MOL, or ending in "Bridge".

- Adds ONE as operator to 120 existing items.
- Creates 28 items.
- Relabels 64 items to the current name, keeping old names as aliases.
- Adds 62 official names and ends 19. No rename dates are known, so ends are "unknown value".
- Adds a flag to 14 items that have none.
- Ends OOCL as operator of ONE Durban (ex OOCL Durban).

## Judgement calls
- Ship managers recorded as operator (Anglo-Eastern, Columbia and others) are left in place. NYK and K Line statements too.
- ONE's certificate for NYK Rigel carries NYK Remus's IMO, and the one for Seaspan Bravo carries Seaspan Beyond's. The registry numbers were used.
- No flag for new items ONE Orinoco, Parana, Reputation and Responsibility: the only certificates show Hong Kong, the list says Singapore.
- Other new flags rest on ONE's list, which sometimes differs from EU MRV for existing ships.

## Not in this batch
- **115 ships with other names** (`one_unconfirmed.csv`). ONE's list includes other lines' ships, probably shared services or slot charters. Each needs a charter check. 11 are in HMM's fleet and 1 in MSC's.
- **Six Seaspan B-class ships** (9685322, 9685334, 9685346, 9685358, 9713349, 9713363): ONE's list still has them, but Wikidata shows HMM from the HMM fleet list. Left as is.
- **52 flag differences** (`one_flag_differences.csv`). Changing them needs dated histories.
- **Seaspan Osprey, Falcon, Harrier** (9786736, 9793909, 9793923): in `one.csv` but not on ONE's list. Falcon reported to EU MRV in 2025 as Parana Express. Left as is.
- Uncited "People's Republic of China" flags on several existing items.
- Owners were not reviewed.
