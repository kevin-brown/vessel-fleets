# Royal Navy ships on Wikidata with no pennant: matches by name and class

Source files: `reports/royal_navy_pennant_numbers.csv` (the 5,054 rows marked `no pennant number on Wikidata`) and `reports/royal_navy_sourced_pennants.csv` (uboat.net rows, 4,866).

A match needs both: the Wikidata item's class label contains the uboat.net class name followed by "class" (for example "Hunt-class destroyer" for uboat.net class Hunt), and its type word agrees with the uboat.net type. Labels for pre-1900 classes (ship of the line, establishment groups, ironclads, post ships, rated frigates) are treated as different ships, so they are not matched.

**Nothing has been written to Wikidata.** These are candidates only, to be checked before any pennant is added.

## Caveats

- Class labels come from a cache made in an earlier run, because the Wikidata API was rate limited during this run. 2,063 of the 5,054 items have no cached class label and cannot match on class. Re-run once the limit lifts.
- Names are matched after removing the navy prefix. The same name can be a different ship in another navy (for example HMS Fury against USS Fury), so check each row.
- Several Wikidata items often exist for one ship. The flags show shared uboat.net rows and shared names.
- An earlier version matched on type alone (for example "destroyer" matching "B-class destroyer" for HMS Lively). That was wrong and has been removed. Type-only overlaps are kept in the CSV as weak, not as matches.

## Summary

| Category | Items | Meaning |
|---|---|---|
| Name and class match | 130 | Candidates. Need checking before any pennant is added. |
| Pre-1900 class with the same name | 8 | Probably a different ship. CSV only. |
| Class matches, type differs | 17 | Probably a different ship. CSV only. |
| Type only (weak) | 72 | Only the generic type word agrees. Not a match. CSV only. |
| Name only, no class label cached | 482 | Needs a class label before it can be matched. CSV only. |
| Class conflicts | 668 | Probably a different ship. CSV only. |
| No uboat.net name match | 3677 | CSV only. |
| **Total** | **5054** | |

The full list for all 5,054 items is in `reports/royal_navy_no_pennant_class_matches.csv`.

## Name and class match (130)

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
| Q18762924 | HMS Melbreak | Hunt-class destroyer | [4686.html](https://uboat.net/allies/warships/ship/4686.html) | Hunt (Type III) | Escort destroyer | L 73 | already linked to this item in the sourced CSV |
| Q11723171 | HMS Meynell | Hunt-class destroyer | [4625.html](https://uboat.net/allies/warships/ship/4625.html) | Hunt (Type I) | Escort destroyer | L 82 | already linked to this item in the sourced CSV |
| Q5633417 | HMS Mohawk | Tribal-class destroyer | [4426.html](https://uboat.net/allies/warships/ship/4426.html) | Tribal | Destroyer | F 31 | uboat row also claimed by 1 other item(s); 3 no-pennant items share this name |
| Q104790999 | HMS Morpeth Castle | Castle-class corvette | [62.html](https://uboat.net/allies/warships/ship/62.html) | Castle | Corvette | K 693 | already linked to this item in the sourced CSV |
| Q130583239 | HMS Moyola | River-class frigate | [103.html](https://uboat.net/allies/warships/ship/103.html) | River | Frigate | K 260 | already linked to this item in the sourced CSV |
| Q118875956 | HMS Mull of Galloway | Beachy Head-class repair ship | [7316.html](https://uboat.net/allies/warships/ship/7316.html) | Beachy Head | Repair Ship | F 26 | already linked to this item in the sourced CSV |
| Q118875759 | HMS Mull Of Kintyre | Beachy Head-class repair ship | [7328.html](https://uboat.net/allies/warships/ship/7328.html) | Beachy Head | Repair Ship | F 86 | already linked to this item in the sourced CSV |
| Q130583122 | HMS Ness | River-class frigate | [102.html](https://uboat.net/allies/warships/ship/102.html) | River | Frigate | K 219 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
| Q5483719 | HMS Nubian | Tribal-class destroyer; Tribal-class destroyer (1905) | [4427.html](https://uboat.net/allies/warships/ship/4427.html) | Tribal | Destroyer | F 36 |  |
| Q22115614 | HMS Oakham Castle | Castle-class corvette | [75.html](https://uboat.net/allies/warships/ship/75.html) | Castle | Corvette | K 530 | already linked to this item in the sourced CSV |
| Q5633661 | HMS P39 | British U-class submarine | [3549.html](https://uboat.net/allies/warships/ship/3549.html) | U | Submarine | P 39 | uboat row linked to a different item (Q123739283) |
| Q4354260 | HMS Penelope | Arethusa-class light cruiser | [4007.html](https://uboat.net/allies/warships/ship/4007.html) | Arethusa | Light cruiser | 97 | uboat row also claimed by 2 other item(s); 6 no-pennant items share this name |
| Q375629 | HMS Porcupine | O and P-class destroyer | [4496.html](https://uboat.net/allies/warships/ship/4496.html) | P | Destroyer | G 93 | uboat row also claimed by 2 other item(s); 5 no-pennant items share this name |
| Q11861023 | HMS Pytchley | Hunt-class destroyer | [4626.html](https://uboat.net/allies/warships/ship/4626.html) | Hunt (Type I) | Escort destroyer | L 92 | already linked to this item in the sourced CSV |
| Q11861026 | HMS Quantock | Hunt-class destroyer | [4627.html](https://uboat.net/allies/warships/ship/4627.html) | Hunt (Type I) | Escort destroyer | L 58 | already linked to this item in the sourced CSV |
| Q11861031 | HMS Rockwood | Hunt-class destroyer | [4689.html](https://uboat.net/allies/warships/ship/4689.html) | Hunt (Type III) | Escort destroyer | L 39 | already linked to this item in the sourced CSV |
| Q130583134 | HMS Rother | River-class frigate | [90.html](https://uboat.net/allies/warships/ship/90.html) | River | Frigate | K 224 | uboat row also claimed by 1 other item(s); 2 no-pennant items share this name |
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

## Next steps

1. Check the rows flagged as already linked to the same item: confirm whether their earlier pennant batch was run.
2. Decide the duplicate Wikidata items and the uboat.net rows claimed by two items, before any pennant is added.
3. Re-run the class check for items with no cached label once the Wikidata rate limit lifts.

