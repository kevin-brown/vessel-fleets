# HMM container fleet review, 24 December 2026

## Ships that would benefit from an Equasis data pull

**First, if you can:** open [HMM's vessel fleet page](https://www.hmm21.com/cms/company/engn/container/vessel/index.jsp) and paste the list. The site does not answer automated requests, and that one list could settle most of priorities 2 to 5.

For each ship, a screenshot of the name, flag and company history. Highest priority first; priority 1 is enough for one sitting.

| Priority | IMO | Ship | What it settles |
|--:|---|---|---|
| 1 | 9637222 | HMM Dream | Wikidata flag Marshall Islands, Coast Guard says South Korea. Dates of the change |
| 1 | 9637246 | HMM Drive | Same flag conflict |
| 1 | 9637260 | HMM Pride | Same flag conflict |
| 1 | 9385013 | HMM Oakland | Flag: United Kingdom against South Korea |
| 1 | 9323508 | HMM Colombo | Flag: Panama against South Korea |
| 1 | 9869162 | HMM Nuri | Flag: Liberia against South Korea |
| 1 | 9869215 | HMM Raon | Flag: Liberia against South Korea |
| 2 | 9944493 | HMM Emerald | Operator. Only a US record of an HMM name so far (2024) |
| 2 | 9944508 | HMM Pearl | Same (2024) |
| 2 | 9955246 | HMM Ruby | Same (2024) |
| 2 | 9955260 | HMM Sapphire | Same (2024) |
| 2 | 9955272 | HMM Opal | Same (2024) |
| 2 | 9955284 | HMM Topaz | Same (2024) |
| 2 | 9955296 | HMM Turquoise | Same (2024) |
| 2 | 9463085 | HMM Vancouver | Same (2025) |
| 2 | 9637258 | HMM Victory | Same (2024), and a flag conflict |
| 3 | 9725110 | Hyundai Earth | Whether the charter from Zodiac is current |
| 3 | 9725122 | Hyundai Mars | Same |
| 3 | 9725134 | Hyundai Jupiter | Same |
| 3 | 9725146 | Hyundai Saturn | Same |
| 3 | 9725158 | Hyundai Neptune | Same |
| 3 | 9725160 | Hyundai Pluto | Same |
| 3 | 9305647 | Hyundai Shanghai | Whether the charter (Navios managed) is current |
| 3 | 9305673 | Hyundai Tokyo | Same |
| 3 | 9305685 | Hyundai Singapore | Same |
| 4 | 9976587 | HMM Ocean | Operator: managed by G-Marine Service |
| 4 | 9976599 | HMM Sky | Same |
| 4 | 9625530 | HMM Premium | US record has no certificate date |
| 4 | 9742170 | HMM Blessing | Newest US certificate is 2023 |
| 5 | 9625528 | Hyundai Prestige | In EU data for part of 2024 only |
| 5 | 9625542 | Hyundai Paramount | Same |
| 5 | 9625554 | Hyundai Privilege | EU record ends 10 January 2025 |
| 5 | 9305659 | Hyundai Busan | In EU data for 2024, not 2025 |
| 5 | 9305661 | Hyundai Hongkong | Same. A [sale by Navios](https://www.marinelink.com/news/navios-maritime-partners-sells-hyundai-438608) is reported (headline only seen) |
| 6 | 9347607, 9347619, 9469895, 9330707 | Hyundai Goodwill, Supreme, Ulsan, Forward | US certificates from 2024 or 2025, no EU record in 2025 |

Not worth a pull yet: older Hyundai names with US certificates of 2023 or earlier.

## What the batch does

`next_quickstatements.txt` covers 29 ships: 17 existing items and 12 new ones. After you run it, the HMM list should go from 12 ships to 41.

- **Operator:** all 29 get HMM, from the EU 2025 emissions report, where an HMM company is listed for each.
- **Renames:** Hyundai Colombo, Tacoma, Oakland, Dream, Drive, Hope, Pride and Platinum, and the unnamed items for Jakarta and Amethyst.
- **Flags:** added only where a US record exists and Wikidata had none (and on new items that have one). HMM Forest, Green and Leaf get no flag.

Judgement calls to check before running:

- **Operator from the EU company field.** That field names the ship's manager, which is not always the operator. I accepted it only for HMM's own companies on HMM or Hyundai named ships.
- **Old official names** are ended with an unknown date, sourced to the 2025 report that shows the new name.
- **No start dates** on new operator, flag or name statements.
- **Translated labels** (Chinese, Persian, Hindi) still show the old names.

## Current state

| Group | Ships |
|---|--:|
| Already in `data/wikidata/hmm.csv` | 12 |
| Added by this batch | 29 |
| Probably in the fleet, held back (priorities 2 to 4) | 22 |

**Left the HMM name**, with nothing to end on Wikidata: 9323510 (Bangkok), 9312418 (AS Paola), 9473731 (Kota Peony, ex Hyundai Honour), 9475703 (Ambition), 9475698 (Speed, managed by Danaos in the EU reports), 9571313 (ex HMM Mombasa, reported sold in 2026).

**Not settled:** Hyundai Respect (9475674) and Smart (9475686) are probably gone too, like their sisters. HMM Clover, HMM Lime and other new ships have no IMO number yet.

**Unchecked:** the 12 Algeciras-class flags (Panama, mostly unreferenced) could not be confirmed or contradicted.
