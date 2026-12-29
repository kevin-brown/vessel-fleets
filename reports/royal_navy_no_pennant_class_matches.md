# Royal Navy ships on Wikidata with no pennant: matches by name and class

Source files: `reports/royal_navy_pennant_numbers.csv` (the 5,054 rows marked `no pennant number on Wikidata`) and `reports/royal_navy_sourced_pennants.csv` (uboat.net rows, 4,866). Each Wikidata ship was compared with uboat.net rows of the same name, prefix removed (HMS, USS, and so on). The class was then checked: the Wikidata vessel class (for example "Flower-class corvette") against the uboat.net class name, and the Wikidata class against the uboat.net type (for example Corvette).

**Nothing has been written to Wikidata.** These are candidates only. A pennant from a matched row would be added later with the uboat.net ship page as its reference, but only after you say the collection is finished.

## Caveats

- Wikidata's query service and API returned HTTP 429 (rate limit) during this run, so class labels could not be refreshed. Labels come from a cache made in an earlier run. 2063 of the 5,054 items have no cached class label, so they can only match by name. Re-run the class check once the limit lifts.
- Names are matched after removing the navy prefix. Across navies the same name can be a different ship (for example HMS Fury against USS Fury), so check each row. Suffixes such as "(i)" and "(ii)" are not removed, so "HMS Cossack" will not match "Cossack (i)" and such pairs are missing from the matches.
- Several Wikidata items often exist for one ship (HMS Porpoise has four). Flags show when a uboat.net row or a name is shared, so duplicates can be merged before any pennant is added.

## Summary

| Category | Items | Meaning |
|---|---|---|
| Name and class match | 138 | Name and Wikidata class agree with a uboat.net class. Strongest candidates. |
| Name and class match, type differs | 21 | Class name agrees, but the uboat.net type does not match the Wikidata class type. Check. |
| Name and type match | 68 | Wikidata class type agrees with the uboat.net type, but the class name differs. |
| Name only, no class label cached | 482 | Name matches, but no class label is cached to compare. Not in the tables; see the CSV. |
| Name matches, class conflicts | 668 | Name matches, but the classes disagree. Probably a different ship. Not in the tables; see the CSV. |
| No uboat.net name match | 3677 | No uboat.net row with this name. |
| **Total** | **5054** | |

Of the 227 class or type matches, 107 are already linked to the same Wikidata item in the sourced CSV, so the earlier pennant work already identified their uboat.net pennant (status new_pennant or new_pennant_unverified_item). Check whether that batch has been run before counting them as new. 2 point to a uboat.net row that is already linked to a different Wikidata item and need a decision first. The rest (118) are new candidates.

The full list for all 5,054 items, with the category of each, is in `reports/royal_navy_no_pennant_class_matches.csv`.

## Name and class match (138)

| Wikidata item | Wikidata name | Wikidata class | uboat.net ship | uboat.net class | uboat.net type | uboat.net pennant | Flags |
|---|---|---|---|---|---|---|---|
| Q4346556 | HMCS Ontario | Minotaur-class light cruiser | [4038.html](https://uboat.net/allies/warships/ship/4038.html) | Minotaur | Light cruiser | 53 | uboat row also claimed by 1 other item(s) |
| Q12790642 | HMS Betony | Flower-class corvette | [5582.html](https://uboat.net/allies/warships/ship/5582.html) | Flower (rev.) | Corvette | K 274 | already linked to this item in the sourced CSV |
| Q131399901 | HMS Bittern | Bittern-class ship-sloop | [3908.html](https://uboat.net/allies/warships/ship/3908.html) | Bittern | Sloop | L 07 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name |
| Q130583186 | HMS Braid | River-class frigate | [150.html](https://uboat.net/allies/warships/ship/150.html) | River | Frigate | K 263 | already linked to this item in the sourced CSV |
| Q11860934 | HMS Brissenden | Hunt-class destroyer | [4695.html](https://uboat.net/allies/warships/ship/4695.html) | Hunt (Type IV) | Escort destroyer | L 79 | already linked to this item in the sourced CSV |
| Q12790640 | HMS Bugloss | Flower-class corvette | [5599.html](https://uboat.net/allies/warships/ship/5599.html) | Flower (rev.) | Corvette | K 306 | already linked to this item in the sourced CSV |
| Q12790637 | HMS Bullrush | Flower-class corvette | [5597.html](https://uboat.net/allies/warships/ship/5597.html) | Flower (rev.) | Corvette | K 307 | already linked to this item in the sourced CSV |
| Q12790641 | HMS Burnet | Flower-class corvette | [5601.html](https://uboat.net/allies/warships/ship/5601.html) | Flower (rev.) | Corvette | K 348 | already linked to this item in the sourced CSV |
| Q18762696 | HMS Cam | River-class frigate | [139.html](https://uboat.net/allies/warships/ship/139.html) | River | Frigate | K 264 | already linked to this item in the sourced CSV |
| Q11860942 | HMS Catterick | Hunt-class destroyer | [4675.html](https://uboat.net/allies/warships/ship/4675.html) | Hunt (Type III) | Escort destroyer | L 81 | already linked to this item in the sourced CSV |
| Q18762706 | HMS Cattistock | Hunt-class destroyer | [4614.html](https://uboat.net/allies/warships/ship/4614.html) | Hunt (Type I) | Escort destroyer | L 35 | already linked to this item in the sourced CSV |
| Q12790638 | HMS Ceanothos | Flower-class corvette | [5595.html](https://uboat.net/allies/warships/ship/5595.html) | Flower (rev.) | Corvette | K 486 | already linked to this item in the sourced CSV |
| Q96380107 | HMS Chelmer | River-class frigate | [125.html](https://uboat.net/allies/warships/ship/125.html) | River | Frigate | K 221 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q19933949 | HMS Comfrey | Flower-class corvette | [5593.html](https://uboat.net/allies/warships/ship/5593.html) | Flower (rev.) | Corvette | K 277 | already linked to this item in the sourced CSV |
| Q11178068 | HMS Cotswold | Hunt-class destroyer | [4616.html](https://uboat.net/allies/warships/ship/4616.html) | Hunt (Type I) | Escort destroyer | L 54 | already linked to this item in the sourced CSV |
| Q11860954 | HMS Cottesmore | Hunt-class destroyer | [4617.html](https://uboat.net/allies/warships/ship/4617.html) | Hunt (Type I) | Escort destroyer | L 78 | already linked to this item in the sourced CSV |
| Q11860955 | HMS Cowdray | Hunt-class destroyer | [4645.html](https://uboat.net/allies/warships/ship/4645.html) | Hunt (Type II) | Escort destroyer | L 52 | already linked to this item in the sourced CSV |
| Q96380108 | HMS Cuckmere | River-class frigate | [110.html](https://uboat.net/allies/warships/ship/110.html) | River | Frigate | K 299 | already linked to this item in the sourced CSV |
| Q85765237 | HMS Dart | River-class frigate | [107.html](https://uboat.net/allies/warships/ship/107.html) | River | Frigate | K 21 | uboat row also claimed by 1 other item(s); 4 no-pennant items share this name; 2 uboat rows with this name |
| Q1496831 | HMS Deptford | Grimsby-class sloop-of-war | [3897.html](https://uboat.net/allies/warships/ship/3897.html) | Grimsby | Sloop | L 53 / U 53 | 3 no-pennant items share this name |
| Q130583110 | HMS Derg | River-class frigate | [119.html](https://uboat.net/allies/warships/ship/119.html) | River | Frigate | K 257 | already linked to this item in the sourced CSV |
| Q130583192 | HMS Dovey | River-class frigate | [7893.html](https://uboat.net/allies/warships/ship/7893.html) | River | Frigate | K 523 | already linked to this item in the sourced CSV |
| Q11860963 | HMS Easton | Hunt-class destroyer | [4677.html](https://uboat.net/allies/warships/ship/4677.html) | Hunt (Type III) | Escort destroyer | L 09 | already linked to this item in the sourced CSV |
| Q926813 | HMS Eggesford | Hunt-class destroyer | [4678.html](https://uboat.net/allies/warships/ship/4678.html) | Hunt (Type III) | Escort destroyer | L 15 | already linked to this item in the sourced CSV |
| Q18762782 | HMS Eglinton | Hunt-class destroyer | [4618.html](https://uboat.net/allies/warships/ship/4618.html) | Hunt (Type I) | Escort destroyer | L 87 | already linked to this item in the sourced CSV |
| Q130587781 | HMS Evenlode | River-class frigate | [111.html](https://uboat.net/allies/warships/ship/111.html) | River | Frigate | K 300 | already linked to this item in the sourced CSV |
| Q130583113 | HMS Exe | River-class frigate | [94.html](https://uboat.net/allies/warships/ship/94.html) | River | Frigate | K 92 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q11860972 | HMS Fernie | Hunt-class destroyer | [4620.html](https://uboat.net/allies/warships/ship/4620.html) | Hunt (Type I) | Escort destroyer | L 11 | already linked to this item in the sourced CSV |
| Q130583197 | HMS Findhorn | River-class frigate | [114.html](https://uboat.net/allies/warships/ship/114.html) | River | Frigate | K 301 | already linked to this item in the sourced CSV |
| Q18762798 | HMS Fleetwood | Grimsby-class sloop-of-war | [3905.html](https://uboat.net/allies/warships/ship/3905.html) | Grimsby | Sloop | L 47 / U 47 | already linked to this item in the sourced CSV |
| Q4346356 | HMS Galatea | Arethusa-class light cruiser | [4006.html](https://uboat.net/allies/warships/ship/4006.html) | Arethusa | Light cruiser | 71 | uboat row also claimed by 2 other item(s); 6 no-pennant items share this name |
| Q11860976 | HMS Garth | Hunt-class destroyer | [4621.html](https://uboat.net/allies/warships/ship/4621.html) | Hunt (Type I) | Escort destroyer | L 20 | already linked to this item in the sourced CSV |
| Q42896539 | HMS Girdle Ness | Beachy Head-class repair ship | [7311.html](https://uboat.net/allies/warships/ship/7311.html) | Beachy Head | Repair Ship | F 04 | already linked to this item in the sourced CSV |
| Q130400961 | HMS Glenarm | River-class frigate | [124.html](https://uboat.net/allies/warships/ship/124.html) | River | Frigate | K 258 | already linked to this item in the sourced CSV |
| Q40890326 | HMS Grenadier | Military-class trawler | [6284.html](https://uboat.net/allies/warships/ship/6284.html) | Military | ASW Trawler | T 334 | already linked to this item in the sourced CSV |
| Q130583213 | HMS Halladale | River-class frigate | [154.html](https://uboat.net/allies/warships/ship/154.html) | River | Frigate | K 417 | already linked to this item in the sourced CSV |
| Q19933954 | HMS Heartsease | Flower-class corvette | [4801.html](https://uboat.net/allies/warships/ship/4801.html) | Flower | Corvette | K 15 | already linked to this item in the sourced CSV |
| Q130583223 | HMS Helford | River-class frigate | [122.html](https://uboat.net/allies/warships/ship/122.html) | River | Frigate | K 252 | already linked to this item in the sourced CSV |
| Q130583226 | HMS Helmsdale | River-class frigate | [136.html](https://uboat.net/allies/warships/ship/136.html) | River | Frigate | K 253 | already linked to this item in the sourced CSV |
| Q18762840 | HMS Holderness | Hunt-class destroyer | [4623.html](https://uboat.net/allies/warships/ship/4623.html) | Hunt (Type I) | Escort destroyer | L 48 | already linked to this item in the sourced CSV |
| Q130583230 | HMS Inver | River-class frigate | [117.html](https://uboat.net/allies/warships/ship/117.html) | River | Frigate | K 302 | already linked to this item in the sourced CSV |
| Q130583118 | HMS Kale | River-class frigate | [98.html](https://uboat.net/allies/warships/ship/98.html) | River | Frigate | K 241 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q96380118 | HMS Lagan | River-class frigate | [99.html](https://uboat.net/allies/warships/ship/99.html) | River | Frigate | K 259 | already linked to this item in the sourced CSV |
| Q11861000 | HMS Lauderdale | Hunt-class destroyer | [4655.html](https://uboat.net/allies/warships/ship/4655.html) | Hunt (Type II) | Escort destroyer | L 95 | already linked to this item in the sourced CSV |
| Q5633084 | HMS Leander | Leander-class protected cruiser | [7946.html](https://uboat.net/allies/warships/ship/7946.html) | Leander | Light cruiser | 75 | uboat row also claimed by 2 other item(s); 4 no-pennant items share this name |
| Q130596660 | HMS Loch Assynt | Loch-class frigate | [7820.html](https://uboat.net/allies/warships/ship/7820.html) | Loch | Frigate | K 438 | already linked to this item in the sourced CSV |
| Q130596667 | HMS Loch Craggie | Loch-class frigate | [238.html](https://uboat.net/allies/warships/ship/238.html) | Loch | Frigate | K 609 | already linked to this item in the sourced CSV |
| Q130596674 | HMS Loch Gorm | Loch-class frigate | [241.html](https://uboat.net/allies/warships/ship/241.html) | Loch | Frigate | K 620 | already linked to this item in the sourced CSV |
| Q130596688 | HMS Loch Quoich | Loch-class frigate | [246.html](https://uboat.net/allies/warships/ship/246.html) | Loch | Frigate | K 434 | already linked to this item in the sourced CSV |
| Q130596691 | HMS Loch Ruthven | Loch-class frigate | [240.html](https://uboat.net/allies/warships/ship/240.html) | Loch | Frigate | K 645 | already linked to this item in the sourced CSV |
| Q130596695 | HMS Loch Scavaig | Loch-class frigate | [247.html](https://uboat.net/allies/warships/ship/247.html) | Loch | Frigate | K 648 | already linked to this item in the sourced CSV |
| Q130596712 | HMS Loch Tarbert | Loch-class frigate | [250.html](https://uboat.net/allies/warships/ship/250.html) | Loch | Frigate | K 431 | already linked to this item in the sourced CSV |
| Q130596734 | HMS Loch Tralaig | Loch-class frigate | [251.html](https://uboat.net/allies/warships/ship/251.html) | Loch | Frigate | K 655 | already linked to this item in the sourced CSV |
| Q130596770 | HMS Loch Veyatie | Loch-class frigate | [7819.html](https://uboat.net/allies/warships/ship/7819.html) | Loch | Frigate | K 658 | already linked to this item in the sourced CSV |
| Q130583235 | HMS Lochy | River-class frigate | [147.html](https://uboat.net/allies/warships/ship/147.html) | River | Frigate | K 365 | already linked to this item in the sourced CSV |
| Q19874328 | HMS Lowestoft | Grimsby-class sloop-of-war | [3895.html](https://uboat.net/allies/warships/ship/3895.html) | Grimsby | Sloop | L 59 / U 59 | 2 no-pennant items share this name |
| Q104789884 | HMS Maiden Castle | Castle-class corvette | [7914.html](https://uboat.net/allies/warships/ship/7914.html) | Castle | Corvette | K 443 | already linked to this item in the sourced CSV |
| Q111942896 | HMS Maidstone | Maidstone Group | [7275.html](https://uboat.net/allies/warships/ship/7275.html) | Maidstone | Destroyer Depot Ship | F 44 | uboat row also claimed by 4 other item(s); 7 no-pennant items share this name |
| Q18762924 | HMS Melbreak | Hunt-class destroyer | [4686.html](https://uboat.net/allies/warships/ship/4686.html) | Hunt (Type III) | Escort destroyer | L 73 | already linked to this item in the sourced CSV |
| Q11723171 | HMS Meynell | Hunt-class destroyer | [4625.html](https://uboat.net/allies/warships/ship/4625.html) | Hunt (Type I) | Escort destroyer | L 82 | already linked to this item in the sourced CSV |
| Q2118602 | HMS Minotaur | Minotaur-class armored cruiser | [7950.html](https://uboat.net/allies/warships/ship/7950.html) | Minotaur | Light cruiser | 53 | uboat row also claimed by 2 other item(s); 4 no-pennant items share this name |
| Q5633417 | HMS Mohawk | Tribal-class destroyer | [4426.html](https://uboat.net/allies/warships/ship/4426.html) | Tribal | Destroyer | F 31 | uboat row also claimed by 1 other item(s); 3 no-pennant items share this name |
| Q104790999 | HMS Morpeth Castle | Castle-class corvette | [62.html](https://uboat.net/allies/warships/ship/62.html) | Castle | Corvette | K 693 | already linked to this item in the sourced CSV |
| Q130583239 | HMS Moyola | River-class frigate | [103.html](https://uboat.net/allies/warships/ship/103.html) | River | Frigate | K 260 | already linked to this item in the sourced CSV |
| Q118875956 | HMS Mull of Galloway | Beachy Head-class repair ship | [7316.html](https://uboat.net/allies/warships/ship/7316.html) | Beachy Head | Repair Ship | F 26 | already linked to this item in the sourced CSV |
| Q118875759 | HMS Mull Of Kintyre | Beachy Head-class repair ship | [7328.html](https://uboat.net/allies/warships/ship/7328.html) | Beachy Head | Repair Ship | F 86 | already linked to this item in the sourced CSV |
| Q130583122 | HMS Ness | River-class frigate | [102.html](https://uboat.net/allies/warships/ship/102.html) | River | Frigate | K 219 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q5483719 | HMS Nubian | Tribal-class destroyer; Tribal-class destroyer (1905) | [4427.html](https://uboat.net/allies/warships/ship/4427.html) | Tribal | Destroyer | F 36 |  |
| Q22115614 | HMS Oakham Castle | Castle-class corvette | [75.html](https://uboat.net/allies/warships/ship/75.html) | Castle | Corvette | K 530 | already linked to this item in the sourced CSV |
| Q5633607 | HMS Oribi | O and P-class destroyer | [4487.html](https://uboat.net/allies/warships/ship/4487.html) | O | Destroyer | G 66 |  |
| Q5633661 | HMS P39 | British U-class submarine | [3549.html](https://uboat.net/allies/warships/ship/3549.html) | U | Submarine | P 39 | uboat row linked to a different item (Q123739283) |
| Q4354260 | HMS Penelope | Arethusa-class light cruiser | [4007.html](https://uboat.net/allies/warships/ship/4007.html) | Arethusa | Light cruiser | 97 | uboat row also claimed by 2 other item(s); 6 no-pennant items share this name |
| Q375629 | HMS Porcupine | O and P-class destroyer | [4496.html](https://uboat.net/allies/warships/ship/4496.html) | P | Destroyer | G 93 | uboat row also claimed by 2 other item(s); 5 no-pennant items share this name |
| Q11861023 | HMS Pytchley | Hunt-class destroyer | [4626.html](https://uboat.net/allies/warships/ship/4626.html) | Hunt (Type I) | Escort destroyer | L 92 | already linked to this item in the sourced CSV |
| Q11861026 | HMS Quantock | Hunt-class destroyer | [4627.html](https://uboat.net/allies/warships/ship/4627.html) | Hunt (Type I) | Escort destroyer | L 58 | already linked to this item in the sourced CSV |
| Q11861031 | HMS Rockwood | Hunt-class destroyer | [4689.html](https://uboat.net/allies/warships/ship/4689.html) | Hunt (Type III) | Escort destroyer | L 39 | already linked to this item in the sourced CSV |
| Q130583134 | HMS Rother | River-class frigate | [90.html](https://uboat.net/allies/warships/ship/90.html) | River | Frigate | K 224 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q3782132 | HMS Royal Oak | Royal Sovereign-class pre-dreadnought battleship | [4063.html](https://uboat.net/allies/warships/ship/4063.html) | Royal Sovereign | Battleship | 08 | uboat row also claimed by 1 other item(s); 6 no-pennant items share this name |
| Q4351910 | HMS Royal Sovereign | Royal Sovereign-class pre-dreadnought battleship | [5402.html](https://uboat.net/allies/warships/ship/5402.html) | Royal Sovereign | Battleship |  | uboat row also claimed by 2 other item(s); 5 no-pennant items share this name; no pennant on uboat.net |
| Q948968 | HMS Sanguine | British S-class submarine (1931); S-class submarine | [3479.html](https://uboat.net/allies/warships/ship/3479.html) | S | Submarine | P 266 | already linked to this item in the sourced CSV |
| Q1565321 | HMS Scorcher | S-class submarine | [3472.html](https://uboat.net/allies/warships/ship/3472.html) | S | Submarine | P 258 | already linked to this item in the sourced CSV |
| Q1360471 | HMS Scythian | S-class submarine | [3454.html](https://uboat.net/allies/warships/ship/3454.html) | S | Submarine | P 237 | already linked to this item in the sourced CSV |
| Q1565339 | HMS Sea Rover | S-class submarine | [3437.html](https://uboat.net/allies/warships/ship/3437.html) | S | Submarine | P 218 | already linked to this item in the sourced CSV |
| Q1562030 | HMS Sea Scout | S-class submarine | [3467.html](https://uboat.net/allies/warships/ship/3467.html) | S | Submarine | P 253 | already linked to this item in the sourced CSV |
| Q1030246 | HMS Sealion | S-class submarine | [3422.html](https://uboat.net/allies/warships/ship/3422.html) | S | Submarine | N 72 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q1404657 | HMS Selene | S-class submarine | [3468.html](https://uboat.net/allies/warships/ship/3468.html) | S | Submarine | P 254 | already linked to this item in the sourced CSV |
| Q1565348 | HMS Seneschal | S-class submarine | [3469.html](https://uboat.net/allies/warships/ship/3469.html) | S | Submarine | P 255 | already linked to this item in the sourced CSV |
| Q1565351 | HMS Shalimar | S-class submarine | [3458.html](https://uboat.net/allies/warships/ship/3458.html) | S | Submarine | P 242 | already linked to this item in the sourced CSV |
| Q130583272 | HMS Shiel | River-class frigate | [134.html](https://uboat.net/allies/warships/ship/134.html) | River | Frigate | K 305 | already linked to this item in the sourced CSV |
| Q1391942 | HMS Sleuth | S-class submarine | [3474.html](https://uboat.net/allies/warships/ship/3474.html) | S | Submarine | P 261 | already linked to this item in the sourced CSV |
| Q1511276 | HMS Spirit | S-class submarine | [3461.html](https://uboat.net/allies/warships/ship/3461.html) | S | Submarine | P 245 | already linked to this item in the sourced CSV |
| Q1565399 | HMS Sportsman | S-class submarine | [3447.html](https://uboat.net/allies/warships/ship/3447.html) | S | Submarine | P 229 | already linked to this item in the sourced CSV |
| Q1565402 | HMS Springer | S-class submarine | [3477.html](https://uboat.net/allies/warships/ship/3477.html) | S | Submarine | P 264 | already linked to this item in the sourced CSV |
| Q18763004 | HMS St. Marys | Town-class destroyer | [4317.html](https://uboat.net/allies/warships/ship/4317.html) | Town | Destroyer | I 12 | already linked to this item in the sourced CSV |
| Q1451657 | HMS Statesman | S-class submarine | [3462.html](https://uboat.net/allies/warships/ship/3462.html) | S | Submarine | P 246 | already linked to this item in the sourced CSV |
| Q1337006 | HMS Stoic | S-class submarine | [3448.html](https://uboat.net/allies/warships/ship/3448.html) | S | Submarine | P 231 | already linked to this item in the sourced CSV |
| Q1565427 | HMS Storm | S-class submarine | [3450.html](https://uboat.net/allies/warships/ship/3450.html) | S | Submarine | P 233 | already linked to this item in the sourced CSV |
| Q1565446 | HMS Sunfish | S-class submarine | [3428.html](https://uboat.net/allies/warships/ship/3428.html) | S | Submarine | N 81 | 2 no-pennant items share this name |
| Q1536519 | HMS Supreme | S-class submarine | [3466.html](https://uboat.net/allies/warships/ship/3466.html) | S | Submarine | P 252 | already linked to this item in the sourced CSV |
| Q1565457 | HMS Surf | S-class submarine | [3456.html](https://uboat.net/allies/warships/ship/3456.html) | S | Submarine | P 239 | already linked to this item in the sourced CSV |
| Q130583279 | HMS Taff | River-class frigate | [143.html](https://uboat.net/allies/warships/ship/143.html) | River | Frigate | K 637 | already linked to this item in the sourced CSV |
| Q1565490 | HMS Tally-Ho | T-class submarine | [3516.html](https://uboat.net/allies/warships/ship/3516.html) | T | Submarine | P 317 | already linked to this item in the sourced CSV |
| Q11861048 | HMS Talybont | Hunt-class destroyer | [4691.html](https://uboat.net/allies/warships/ship/4691.html) | Hunt (Type III) | Escort destroyer | L 18 | already linked to this item in the sourced CSV |
| Q5634572 | HMS Tartar | Tribal-class destroyer | [4229.html](https://uboat.net/allies/warships/ship/4229.html) | Tribal | Destroyer | F 43 | uboat row also claimed by 3 other item(s); 7 no-pennant items share this name |
| Q130583285 | HMS Tavy | River-class frigate | [126.html](https://uboat.net/allies/warships/ship/126.html) | River | Frigate | K 272 | already linked to this item in the sourced CSV |
| Q130583289 | HMS Tees | River-class frigate | [133.html](https://uboat.net/allies/warships/ship/133.html) | River | Frigate | K 293 | 2 no-pennant items share this name |
| Q130583142 | HMS Test | River-class frigate | [96.html](https://uboat.net/allies/warships/ship/96.html) | River | Frigate | K 239 | 2 no-pennant items share this name |
| Q96380141 | HMS Teviot | River-class frigate | [109.html](https://uboat.net/allies/warships/ship/109.html) | River | Frigate | K 222 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q104791002 | HMS Tintagel Castle | Castle-class corvette | [66.html](https://uboat.net/allies/warships/ship/66.html) | Castle | Corvette | K 399 | already linked to this item in the sourced CSV |
| Q130583298 | HMS Torridge | River-class frigate | [141.html](https://uboat.net/allies/warships/ship/141.html) | River | Frigate | K 292 | already linked to this item in the sourced CSV |
| Q130583308 | HMS Towy | River-class frigate | [123.html](https://uboat.net/allies/warships/ship/123.html) | River | Frigate | K 294 | already linked to this item in the sourced CSV |
| Q130583149 | HMS Trent | River-class frigate | [145.html](https://uboat.net/allies/warships/ship/145.html) | River | Frigate | K 243 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name |
| Q5634729 | HMS Ultimatum | U-class submarine | [3544.html](https://uboat.net/allies/warships/ship/3544.html) | U | Submarine | P 34 | already linked to this item in the sourced CSV |
| Q5634726 | HMS Ultor | U-class submarine | [3558.html](https://uboat.net/allies/warships/ship/3558.html) | U | Submarine | P 53 | already linked to this item in the sourced CSV |
| Q5634728 | HMS Umbra | U-class submarine | [3545.html](https://uboat.net/allies/warships/ship/3545.html) | U | Submarine | P 35 | already linked to this item in the sourced CSV |
| Q5634731 | HMS Una | U-class submarine | [3388.html](https://uboat.net/allies/warships/ship/3388.html) | U | Submarine | N 87 | already linked to this item in the sourced CSV |
| Q5634733 | HMS Unbending | U-class submarine | [3547.html](https://uboat.net/allies/warships/ship/3547.html) | U | Submarine | P 37 | already linked to this item in the sourced CSV |
| Q5634732 | HMS Unbroken | U-class submarine | [3550.html](https://uboat.net/allies/warships/ship/3550.html) | U | Submarine | P 42 | already linked to this item in the sourced CSV |
| Q5634756 | HMS United | U-class submarine | [3552.html](https://uboat.net/allies/warships/ship/3552.html) | U | Submarine | P 44 | already linked to this item in the sourced CSV |
| Q5634761 | HMS Universal | U-class submarine | [3562.html](https://uboat.net/allies/warships/ship/3562.html) | U | Submarine | P 57 | already linked to this item in the sourced CSV |
| Q5634762 | HMS Unrivalled | U-class submarine | [3553.html](https://uboat.net/allies/warships/ship/3553.html) | U | Submarine | P 45 | already linked to this item in the sourced CSV |
| Q5634767 | HMS Unshaken | U-class submarine | [3559.html](https://uboat.net/allies/warships/ship/3559.html) | U | Submarine | P 54 | already linked to this item in the sourced CSV |
| Q5634768 | HMS Unsparing | U-class submarine | [3560.html](https://uboat.net/allies/warships/ship/3560.html) | U | Submarine | P 55 | already linked to this item in the sourced CSV |
| Q5634775 | HMS Upright | U-class submarine | [3536.html](https://uboat.net/allies/warships/ship/3536.html) | U | Submarine | N 89 | already linked to this item in the sourced CSV |
| Q5634772 | HMS Uproar | British U-class submarine; U-class submarine | [3541.html](https://uboat.net/allies/warships/ship/3541.html) | U | Submarine | P 31 | already linked to this item in the sourced CSV |
| Q5634771 | HMS Upstart | U-class submarine | [3569.html](https://uboat.net/allies/warships/ship/3569.html) | U | Submarine | P 65 | already linked to this item in the sourced CSV |
| Q25212081 | HMS Vengeful | V-class submarine | [7757.html](https://uboat.net/allies/warships/ship/7757.html) | V | Submarine | P 86 | already linked to this item in the sourced CSV |
| Q20870489 | HMS Vigorous | V-class submarine | [3588.html](https://uboat.net/allies/warships/ship/3588.html) | V | Submarine | P 74 | already linked to this item in the sourced CSV |
| Q85765365 | HMS Vox | V-class submarine | [3599.html](https://uboat.net/allies/warships/ship/3599.html) | V | Submarine | P 73 | already linked to this item in the sourced CSV |
| Q130583173 | HMS Wear | River-class frigate | [97.html](https://uboat.net/allies/warships/ship/97.html) | River | Frigate | K 230 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q5634925 | HMS Wellington | Grimsby-class sloop-of-war | [3896.html](https://uboat.net/allies/warships/ship/3896.html) | Grimsby | Sloop | L 65 / U 65 | already linked to this item in the sourced CSV |
| Q5634943 | HMS Wheatland | Hunt-class destroyer | [4664.html](https://uboat.net/allies/warships/ship/4664.html) | Hunt (Type II) | Escort destroyer | L 122 | already linked to this item in the sourced CSV |
| Q11861062 | HMS Wilton | Hunt-class destroyer | [4665.html](https://uboat.net/allies/warships/ship/4665.html) | Hunt (Type II) | Escort destroyer | L 128 | already linked to this item in the sourced CSV |
| Q130583320 | HMS Windrush | River-class frigate | [137.html](https://uboat.net/allies/warships/ship/137.html) | River | Frigate | K 370 | already linked to this item in the sourced CSV |
| Q5635052 | HMS Zulu | Tribal-class destroyer; Tribal-class destroyer (1905) | [4428.html](https://uboat.net/allies/warships/ship/4428.html) | Tribal | Destroyer | F 18 |  |
| Q1564208 | HMSAS Natal | Loch-class frigate | [252.html](https://uboat.net/allies/warships/ship/252.html) | Loch | Frigate | K 10 | uboat row also claimed by 1 other item(s) |
| Q19654984 | LCT 7074 | LCT Mark 3 | [18081.html](https://uboat.net/allies/warships/ship/18081.html) | LCT (Mk 3) | Landing Craft Tank |  | no pennant on uboat.net |
| Q10386379 | USS LST-178 | LST-1-class tank landing ship | [12224.html](https://uboat.net/allies/warships/ship/12224.html) | LST (Mk 2) | Tank landing ship | LST 178 |  |

## Name and type match (68)

| Wikidata item | Wikidata name | Wikidata class | uboat.net ship | uboat.net class | uboat.net type | uboat.net pennant | Flags |
|---|---|---|---|---|---|---|---|
| Q1619963 | HMS Actaeon | Black Swan-class sloop | [3924.html](https://uboat.net/allies/warships/ship/3924.html) | Modified Black Swan | Sloop | U 07 | uboat row also claimed by 2 other item(s); 5 no-pennant items share this name |
| Q130604259 | HMS Alacrity | Cherokee-class brig-sloop | [3925.html](https://uboat.net/allies/warships/ship/3925.html) | Modified Black Swan | Sloop | U 60 | uboat row also claimed by 4 other item(s); 6 no-pennant items share this name |
| Q18762640 | HMS Alacrity | Black Swan-class sloop | [3925.html](https://uboat.net/allies/warships/ship/3925.html) | Modified Black Swan | Sloop | U 60 | uboat row also claimed by 4 other item(s); 6 no-pennant items share this name |
| Q5631246 | HMS Alacrity | Cruizer-class brig-sloop | [3925.html](https://uboat.net/allies/warships/ship/3925.html) | Modified Black Swan | Sloop | U 60 | uboat row also claimed by 4 other item(s); 6 no-pennant items share this name |
| Q5631360 | HMS Antigua | Galathée-class frigate | [275.html](https://uboat.net/allies/warships/ship/275.html) | Colony | Frigate | K 501 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name |
| Q5631402 | HMS Argonaut | Diadem-class protected cruiser | [4020.html](https://uboat.net/allies/warships/ship/4020.html) | Dido | Light cruiser | 61 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q131401445 | HMS Bittern | Acorn-class brig-sloop | [3908.html](https://uboat.net/allies/warships/ship/3908.html) | Bittern | Sloop | L 07 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name |
| Q5631831 | HMS Chanticleer | Cherokee-class brig-sloop | [3927.html](https://uboat.net/allies/warships/ship/3927.html) | Modified Black Swan | Sloop | U 05 |  |
| Q130611807 | HMS Charybdis | Astraea-class cruiser | [4017.html](https://uboat.net/allies/warships/ship/4017.html) | Dido | Light cruiser | 88 | 4 no-pennant items share this name |
| Q4354983 | HMS Cleopatra | C-class light cruiser | [4018.html](https://uboat.net/allies/warships/ship/4018.html) | Dido | Light cruiser | 33 | 4 no-pennant items share this name |
| Q1564535 | HMS Cornwall | Monmouth-class armored cruiser | [1184.html](https://uboat.net/allies/warships/ship/1184.html) | Kent | Heavy cruiser | 56 | uboat row also claimed by 1 other item(s); 4 no-pennant items share this name |
| Q131401333 | HMS Crane | Alert-class brig-sloop | [3928.html](https://uboat.net/allies/warships/ship/3928.html) | Modified Black Swan | Sloop | U 23 | uboat row also claimed by 3 other item(s); 5 no-pennant items share this name |
| Q86724789 | HMS Crane | Black Swan-class sloop | [3928.html](https://uboat.net/allies/warships/ship/3928.html) | Modified Black Swan | Sloop | U 23 | uboat row also claimed by 3 other item(s); 5 no-pennant items share this name |
| Q130604266 | HMS Cygnet | Cherokee-class brig-sloop | [3929.html](https://uboat.net/allies/warships/ship/3929.html) | Modified Black Swan | Sloop | U 38 | uboat row also claimed by 4 other item(s); 6 no-pennant items share this name |
| Q5632047 | HMS Cygnet | Swan-class ship-sloop | [3929.html](https://uboat.net/allies/warships/ship/3929.html) | Modified Black Swan | Sloop | U 38 | uboat row also claimed by 4 other item(s); 6 no-pennant items share this name |
| Q86724822 | HMS Cygnet | Black Swan-class sloop | [3929.html](https://uboat.net/allies/warships/ship/3929.html) | Modified Black Swan | Sloop | U 38 | uboat row also claimed by 4 other item(s); 6 no-pennant items share this name |
| Q5632144 | HMS Dido | Eclipse-class cruiser | [4010.html](https://uboat.net/allies/warships/ship/4010.html) | Dido | Light cruiser | 37 | 4 no-pennant items share this name |
| Q1564684 | HMS Euryalus | Cressy-class armored cruiser | [4011.html](https://uboat.net/allies/warships/ship/4011.html) | Dido | Light cruiser | 42 | 4 no-pennant items share this name |
| Q5632481 | HMS Fortune | Acasta-class destroyer | [4227.html](https://uboat.net/allies/warships/ship/4227.html) | F | Destroyer | H 70 | uboat row also claimed by 2 other item(s); 4 no-pennant items share this name |
| Q5632539 | HMS Galatea | Orlando-class armored cruiser | [4006.html](https://uboat.net/allies/warships/ship/4006.html) | Arethusa | Light cruiser | 71 | uboat row also claimed by 2 other item(s); 6 no-pennant items share this name |
| Q901729 | HMS Gloucester | Bristol-class light cruiser | [1233.html](https://uboat.net/allies/warships/ship/1233.html) | Gloucester | Light cruiser | 62 | uboat row also claimed by 2 other item(s); 7 no-pennant items share this name |
| Q5632765 | HMS Hermione | Astraea-class cruiser | [4016.html](https://uboat.net/allies/warships/ship/4016.html) | Dido | Light cruiser | 74 | 2 no-pennant items share this name |
| Q18762833 | HMS Hind | Black Swan-class sloop | [3931.html](https://uboat.net/allies/warships/ship/3931.html) | Modified Black Swan | Sloop | U 39 | uboat row also claimed by 2 other item(s); 7 no-pennant items share this name |
| Q5632924 | HMS Janus | Janus-class destroyer | [4450.html](https://uboat.net/allies/warships/ship/4450.html) | J | Destroyer | F 53 | uboat row also claimed by 2 other item(s); 4 no-pennant items share this name |
| Q130621522 | HMS Kite | Fly-class brig-sloop | [3932.html](https://uboat.net/allies/warships/ship/3932.html) | Modified Black Swan | Sloop | U 87 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q131400547 | HMS Kite | Albatross-class brig-sloop | [3932.html](https://uboat.net/allies/warships/ship/3932.html) | Modified Black Swan | Sloop | U 87 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q5633054 | HMS Lance | Laforey-class destroyer; Laforey-class destroyer (1913) | [4463.html](https://uboat.net/allies/warships/ship/4463.html) | L | Destroyer | G 87 |  |
| Q130604295 | HMS Lapwing | Cherokee-class brig-sloop | [3933.html](https://uboat.net/allies/warships/ship/3933.html) | Modified Black Swan | Sloop | U 62 | 3 no-pennant items share this name |
| Q5633151 | HMS Lively | B-class destroyer | [4467.html](https://uboat.net/allies/warships/ship/4467.html) | L | Destroyer | G 40 | uboat row also claimed by 4 other item(s); 8 no-pennant items share this name |
| Q5633258 | HMS Magpie | Black Swan-class sloop | [3935.html](https://uboat.net/allies/warships/ship/3935.html) | Modified Black Swan | Sloop | U 82 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name |
| Q121297648 | HMS Mansfield | Hawthorn M-class destroyer | [5892.html](https://uboat.net/allies/warships/ship/5892.html) | Town | Destroyer | G 76 | already linked to this item in the sourced CSV |
| Q30348006 | HMS Martin | Acorn-class destroyer | [4473.html](https://uboat.net/allies/warships/ship/4473.html) | M | Destroyer | G 44 | uboat row also claimed by 4 other item(s); 7 no-pennant items share this name |
| Q18762931 | HMS Modeste | Black Swan-class sloop | [3937.html](https://uboat.net/allies/warships/ship/3937.html) | Modified Black Swan | Sloop | U 42 | uboat row also claimed by 2 other item(s); 5 no-pennant items share this name |
| Q30609916 | HMS Naiad | Apollo-class protected cruiser | [4012.html](https://uboat.net/allies/warships/ship/4012.html) | Dido | Light cruiser | 93 | 2 no-pennant items share this name |
| Q111951891 | HMS Napier | Admiralty M-class destroyer | [4478.html](https://uboat.net/allies/warships/ship/4478.html) | N | Destroyer | G 97 |  |
| Q18762941 | HMS Nereide | Black Swan-class sloop | [3938.html](https://uboat.net/allies/warships/ship/3938.html) | Modified Black Swan | Sloop | U 64 | 2 no-pennant items share this name |
| Q130569707 | HMS Nerissa | Yarrow M-class destroyer | [4479.html](https://uboat.net/allies/warships/ship/4479.html) | N | Destroyer | G 65 | 2 uboat rows with this name |
| Q123914170 | HMS Nizam | Admiralty M-class destroyer | [4476.html](https://uboat.net/allies/warships/ship/4476.html) | N | Destroyer | G 38 |  |
| Q130306909 | HMS Norman | Admiralty M-class destroyer | [5924.html](https://uboat.net/allies/warships/ship/5924.html) | N | Destroyer | G 49 | 2 uboat rows with this name |
| Q20055525 | HMS Nymphe | Nymphe-class screw sloop | [3940.html](https://uboat.net/allies/warships/ship/3940.html) | Modified Black Swan | Sloop | U 84 | uboat row also claimed by 1 other item(s); 5 no-pennant items share this name |
| Q5633550 | HMS Nymphe | Amazon-class screw sloop | [3940.html](https://uboat.net/allies/warships/ship/3940.html) | Modified Black Swan | Sloop | U 84 | uboat row also claimed by 1 other item(s); 5 no-pennant items share this name |
| Q112190568 | HMS Onslaught | Admiralty M-class destroyer | [4486.html](https://uboat.net/allies/warships/ship/4486.html) | O | Destroyer | G 04 |  |
| Q5633580 | HMS Onslow | Admiralty M-class destroyer | [4482.html](https://uboat.net/allies/warships/ship/4482.html) | O | Destroyer | G 17 |  |
| Q130604242 | HMS Opossum | Cherokee-class brig-sloop | [3941.html](https://uboat.net/allies/warships/ship/3941.html) | Modified Black Swan | Sloop | U 33 | uboat row also claimed by 1 other item(s); 3 no-pennant items share this name |
| Q130604281 | HMS Opossum | Cherokee-class brig-sloop | [3941.html](https://uboat.net/allies/warships/ship/3941.html) | Modified Black Swan | Sloop | U 33 | uboat row also claimed by 1 other item(s); 3 no-pennant items share this name |
| Q5633688 | HMS Panther | B-class destroyer; Earnest-class destroyer | [4491.html](https://uboat.net/allies/warships/ship/4491.html) | P | Destroyer | G 41 | uboat row also claimed by 2 other item(s); 6 no-pennant items share this name |
| Q20010467 | HMS Peacock | Black Swan-class sloop | [3943.html](https://uboat.net/allies/warships/ship/3943.html) | Modified Black Swan | Sloop | U 96 | uboat row also claimed by 1 other item(s); 3 no-pennant items share this name |
| Q5633755 | HMS Petard | Admiralty M-class destroyer | [4495.html](https://uboat.net/allies/warships/ship/4495.html) | P | Destroyer | G 56 |  |
| Q5633763 | HMS Pheasant | Merlin-class ship-sloop | [3944.html](https://uboat.net/allies/warships/ship/3944.html) | Modified Black Swan | Sloop | U 49 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q165748 | HMS Phoebe | Pearl-class cruiser | [4013.html](https://uboat.net/allies/warships/ship/4013.html) | Dido | Light cruiser | 43 | 3 no-pennant items share this name |
| Q5633827 | HMS Porcupine | Janus-class destroyer | [4496.html](https://uboat.net/allies/warships/ship/4496.html) | P | Destroyer | G 93 | uboat row also claimed by 2 other item(s); 5 no-pennant items share this name |
| Q86724880 | HMS Redpole | Black Swan-class sloop | [3945.html](https://uboat.net/allies/warships/ship/3945.html) | Modified Black Swan | Sloop | U 69 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q11861029 | HMS Saladin | S-class destroyer; S-class destroyer (1917) | [4235.html](https://uboat.net/allies/warships/ship/4235.html) | Admiralty S | Destroyer | H 54 | already linked to this item in the sourced CSV |
| Q11861032 | HMS Sardonyx | S-class destroyer; S-class destroyer (1917) | [4236.html](https://uboat.net/allies/warships/ship/4236.html) | Admiralty S | Destroyer | H 26 | already linked to this item in the sourced CSV |
| Q107354899 | HMS Scimitar | S-class destroyer | [4237.html](https://uboat.net/allies/warships/ship/4237.html) | Admiralty S | Destroyer | H 21 | 2 no-pennant items share this name |
| Q3065973 | HMS Scout | S-class destroyer | [4238.html](https://uboat.net/allies/warships/ship/4238.html) | Admiralty S | Destroyer | H 51 | uboat row also claimed by 2 other item(s); 6 no-pennant items share this name |
| Q123455501 | HMS Scylla | Apollo-class cruiser; Apollo-class protected cruiser | [4019.html](https://uboat.net/allies/warships/ship/4019.html) | Dido | Light cruiser | 98 | 3 no-pennant items share this name |
| Q130580667 | HMS Sikh | S-class destroyer | [4434.html](https://uboat.net/allies/warships/ship/4434.html) | Tribal | Destroyer | F 82 |  |
| Q5634351 | HMS Skate | Sturgeon-class destroyer | [4233.html](https://uboat.net/allies/warships/ship/4233.html) | Admiralty R | Destroyer | H 39 |  |
| Q18762999 | HMS Snipe | Black Swan-class sloop | [3946.html](https://uboat.net/allies/warships/ship/3946.html) | Modified Black Swan | Sloop | U 20 | 2 no-pennant items share this name |
| Q901580 | HMS Southampton | Chatham-class light cruiser | [1235.html](https://uboat.net/allies/warships/ship/1235.html) | Southampton | Light cruiser | 83 | uboat row also claimed by 3 other item(s); 4 no-pennant items share this name |
| Q130621525 | HMS Sparrow | Fly-class brig-sloop | [3947.html](https://uboat.net/allies/warships/ship/3947.html) | Modified Black Swan | Sloop | U 71 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q18763003 | HMS Sparrow | Black Swan-class sloop | [3947.html](https://uboat.net/allies/warships/ship/3947.html) | Modified Black Swan | Sloop | U 71 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q5634389 | HMS Spartan | Apollo-class protected cruiser | [4025.html](https://uboat.net/allies/warships/ship/4025.html) | Bellona | Light cruiser | 95 | 4 no-pennant items share this name |
| Q123631161 | HMS Trent | Amazon-class fifth-rate frigate | [145.html](https://uboat.net/allies/warships/ship/145.html) | River | Frigate | K 243 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name |
| Q5634679 | HMS Trent | Coventry-class sixth-rate frigate | [145.html](https://uboat.net/allies/warships/ship/145.html) | River | Frigate | K 243 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name |
| Q18763045 | HMS Vivien | V-class destroyer | [5442.html](https://uboat.net/allies/warships/ship/5442.html) | Admiralty V & W | Destroyer | L 33 |  |
| Q86724282 | HMS Woodcock | Black Swan-class sloop | [3919.html](https://uboat.net/allies/warships/ship/3919.html) | Modified Black Swan | Sloop | U 90 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |

## Name and class match, type differs (21)

| Wikidata item | Wikidata name | Wikidata class | uboat.net ship | uboat.net class | uboat.net type | uboat.net pennant | Flags |
|---|---|---|---|---|---|---|---|
| Q11860943 | HMS Chelmer | River-class destroyer | [125.html](https://uboat.net/allies/warships/ship/125.html) | River | Frigate | K 221 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q5483558 | HMS Ettrick | River-class destroyer | [121.html](https://uboat.net/allies/warships/ship/121.html) | River | Frigate | K 254 |  |
| Q11860971 | HMS Exe | River-class destroyer | [94.html](https://uboat.net/allies/warships/ship/94.html) | River | Frigate | K 92 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q131382083 | HMS Favourite | Favourite-class sloop-of-war | [7411.html](https://uboat.net/allies/warships/ship/7411.html) | Favourite | Rescue Tug | W 119 | 3 no-pennant items share this name |
| Q4040143 | HMS London | London-class second-rate ship of the line | [1178.html](https://uboat.net/allies/warships/ship/1178.html) | London | Heavy cruiser | 69 | uboat row also claimed by 3 other item(s); 5 no-pennant items share this name |
| Q689783 | HMS London | London-class pre-dreadnought battleship | [1178.html](https://uboat.net/allies/warships/ship/1178.html) | London | Heavy cruiser | 69 | uboat row also claimed by 3 other item(s); 5 no-pennant items share this name |
| Q5633406 | HMS Minotaur | Minotaur-class ironclad | [7950.html](https://uboat.net/allies/warships/ship/7950.html) | Minotaur | Light cruiser | 53 | uboat row also claimed by 2 other item(s); 4 no-pennant items share this name |
| Q16222928 | HMS Ness | River-class destroyer | [102.html](https://uboat.net/allies/warships/ship/102.html) | River | Frigate | K 219 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q16222929 | HMS Nith | River-class destroyer | [105.html](https://uboat.net/allies/warships/ship/105.html) | River | Frigate | K 215 |  |
| Q16222938 | HMS Rother | River-class destroyer | [90.html](https://uboat.net/allies/warships/ship/90.html) | River | Frigate | K 224 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q118436041 | HMS Scotsman | S-class destroyer; S-class destroyer (1917) | [3459.html](https://uboat.net/allies/warships/ship/3459.html) | S | Submarine | P 243 |  |
| Q121027567 | HMS Seawolf | S-class destroyer | [3426.html](https://uboat.net/allies/warships/ship/3426.html) | S | Submarine | N 47 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q109767682 | HMS Seraph | S-class destroyer | [3438.html](https://uboat.net/allies/warships/ship/3438.html) | S | Submarine | P 219 |  |
| Q65046059 | HMS Simoom | S-class destroyer | [3443.html](https://uboat.net/allies/warships/ship/3443.html) | S | Submarine | P 225 | uboat row also claimed by 2 other item(s); 3 no-pennant items share this name; uboat row linked to a different item (Q65068087) |
| Q124077925 | HMS Sirdar | S-class destroyer; S-class destroyer (1917) | [3444.html](https://uboat.net/allies/warships/ship/3444.html) | S | Submarine | P 226 |  |
| Q1452859 | HMS Southampton | Southampton-class fourth-rate frigate | [1235.html](https://uboat.net/allies/warships/ship/1235.html) | Southampton | Light cruiser | 83 | uboat row also claimed by 3 other item(s); 4 no-pennant items share this name |
| Q130580562 | HMS Splendid | S-class destroyer | [3446.html](https://uboat.net/allies/warships/ship/3446.html) | S | Submarine | P 228 |  |
| Q16222939 | HMS Swale | River-class destroyer | [92.html](https://uboat.net/allies/warships/ship/92.html) | River | Frigate | K 217 |  |
| Q5406083 | HMS Teviot | River-class destroyer | [109.html](https://uboat.net/allies/warships/ship/109.html) | River | Frigate | K 222 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q5634923 | HMS Waveney | River-class destroyer | [95.html](https://uboat.net/allies/warships/ship/95.html) | River | Frigate | K 248 |  |
| Q16222940 | HMS Wear | River-class destroyer | [97.html](https://uboat.net/allies/warships/ship/97.html) | River | Frigate | K 230 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |

## Next steps

1. Decide the duplicate Wikidata items (same ship, several items) and the uboat.net rows that point to two items, before any pennant is added to either.
2. Check the 107 rows already linked to the same item: confirm whether their earlier pennant batch was run.
3. Name-only and class-conflict rows are in the CSV only. Review them when the class labels can be refreshed.
4. Re-run the class check for the 2,063 items with no cached class label once the Wikidata rate limit lifts.

