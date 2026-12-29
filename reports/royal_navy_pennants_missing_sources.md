# Royal Navy pennants still missing sources

Source files: `reports/royal_navy_pennant_numbers.csv` (rows with `needs_source = yes`) compared with `reports/royal_navy_sourced_pennants.csv` (uboat.net sourced list). Comparison rules: a pennant counts as matched when one of its values, after splitting on `;` or `/`, equals a uboat.net pennant. Ships are matched by Wikidata item, then by normalised name, then by pennant alone.

Scope: 1,427 pennants on Wikidata are marked as needing a source. The 49 already marked sourced and the 5,054 ships with no pennant on Wikidata are not included.

## Summary

| Category | Ships | What is needed |
|---|---|---|
| A. uboat.net pennant agrees (matched by item or name) | 662 | Add the uboat.net ship page as the reference on the Wikidata pennant. |
| B. uboat.net pennant agrees (matched by pennant only) | 204 | Check the ship name against the uboat.net page first. Pennants are reused, so a match can be the wrong ship. |
| C. uboat.net pennant differs | 128 | Decide which pennant is right before adding any reference. |
| D. Ship not in the sourced CSV | 428 | No uboat.net source yet. Needs another source or a new uboat.net page. |
| E. Sourced row with no uboat.net pennant | 5 | Needs a source other than uboat.net. |

## A. uboat.net pennant agrees, matched by item or name (662)

| Ship | Wikidata item | Pennant on Wikidata | uboat.net pennant | uboat.net page | Class | Match basis |
|---|---|---|---|---|---|---|
| HMCS Arrowhead | Q16161783 | K145 | K 145 | [4805.html](https://uboat.net/allies/warships/ship/4805.html) | Flower | item or name |
| HMCS Bittersweet | Q5630724 | K182 | K 182 | [7900.html](https://uboat.net/allies/warships/ship/7900.html) | Flower | item or name |
| HMCS Eyebright | Q5630792 | K150 | K 150 | [7895.html](https://uboat.net/allies/warships/ship/7895.html) | Flower | item or name |
| HMCS Fennel | Q16223019 | K194 | K 194 | [7902.html](https://uboat.net/allies/warships/ship/7902.html) | Flower | item or name |
| HMCS Hepatica | Q16223025 | K159 | K 159 | [7897.html](https://uboat.net/allies/warships/ship/7897.html) | Flower | item or name |
| HMCS Loch Morlich | Q5633173 | K517; F517 | K 517 | [13369.html](https://uboat.net/allies/warships/ship/13369.html) | Loch | item or name |
| HMCS Mayflower | Q5630848 | K191 | K 191 | [7901.html](https://uboat.net/allies/warships/ship/7901.html) | Flower | item or name |
| HMCS Snowberry | Q5630921 | K166 | K 166 | [7898.html](https://uboat.net/allies/warships/ship/7898.html) | Flower | item or name |
| HMCS Spikenard | Q15222439 | K198 | K 198 | [7903.html](https://uboat.net/allies/warships/ship/7903.html) | Flower | item or name |
| HMCS Trillium | Q5630951 | K172 | K 172 | [7899.html](https://uboat.net/allies/warships/ship/7899.html) | Flower | item or name |
| HMCS Windflower | Q5630967 | K155 | K 155 | [7896.html](https://uboat.net/allies/warships/ship/7896.html) | Flower | item or name |
| HMS Abelia | Q723335 | K184 | K 184 | [4704.html](https://uboat.net/allies/warships/ship/4704.html) | Flower | item or name |
| HMS Aberdeen | Q305470 | U97; L97 | L 97 / U 97 | [3904.html](https://uboat.net/allies/warships/ship/3904.html) | Grimsby | item or name |
| HMS Acanthus | Q60760179 | K01 | K 01 | [4705.html](https://uboat.net/allies/warships/ship/4705.html) | Flower | item or name |
| HMS Ace | Q4355325 | P414 | P 414 | [3603.html](https://uboat.net/allies/warships/ship/3603.html) | A | item or name |
| HMS Achates | Q5631190 | P433 | P 433 | [3604.html](https://uboat.net/allies/warships/ship/3604.html) | A | item or name |
| HMS Acheron | Q5631195 | P411 | P 411 | [3605.html](https://uboat.net/allies/warships/ship/3605.html) | A | item or name |
| HMS Adventure | Q28053 | M23 | M 23 | [7296.html](https://uboat.net/allies/warships/ship/7296.html) | No specific class (Repair Ship) | item or name |
| HMS Aeneas | Q4355293 | P427 | P 427 | [3609.html](https://uboat.net/allies/warships/ship/3609.html) | A | item or name |
| HMS Affray | Q11045199 | P421 | P 421 | [3610.html](https://uboat.net/allies/warships/ship/3610.html) | A | item or name |
| HMS Afridi | Q2625160 | F07 | F 07 | [4422.html](https://uboat.net/allies/warships/ship/4422.html) | Tribal | item or name |
| HMS Aire | Q11860908 | K262 | K 262 | [128.html](https://uboat.net/allies/warships/ship/128.html) | River | item or name |
| HMS Airedale | Q11860912 | L07 | L 07 | [4667.html](https://uboat.net/allies/warships/ship/4667.html) | Hunt (Type III) | item or name |
| HMS Alaric | Q5631250 | P441 | P 441 | [3615.html](https://uboat.net/allies/warships/ship/3615.html) | A | item or name |
| HMS Albrighton | Q2133269 | L12; F217 | L 12 | [4668.html](https://uboat.net/allies/warships/ship/4668.html) | Hunt (Type III) | item or name |
| HMS Alcide | Q5631267 | P415 | P 415 | [3617.html](https://uboat.net/allies/warships/ship/3617.html) | A | item or name |
| HMS Aldenham | Q5410667 | L22 | L 22 | [4669.html](https://uboat.net/allies/warships/ship/4669.html) | Hunt (Type III) | item or name |
| HMS Alderney | Q5631273 | P416 | P 416 | [3618.html](https://uboat.net/allies/warships/ship/3618.html) | A | item or name |
| HMS Alisma | Q85765212 | K185 | K 185 | [4706.html](https://uboat.net/allies/warships/ship/4706.html) | Flower | item or name |
| HMS Alliance | Q2321810 | P417; P147 | P 417 | [3619.html](https://uboat.net/allies/warships/ship/3619.html) | A | item or name |
| HMS Allington Castle | Q5631286 | K689 | K 689 | [70.html](https://uboat.net/allies/warships/ship/70.html) | Castle | item or name |
| HMS Alnwick Castle | Q5411544 | K405 | K 405 | [74.html](https://uboat.net/allies/warships/ship/74.html) | Castle | item or name |
| HMS Amaranthus | Q18752706 | K17 | K 17 | [4708.html](https://uboat.net/allies/warships/ship/4708.html) | Flower | item or name |
| HMS Amberley Castle | Q5631296 | K386 | K 386 | [64.html](https://uboat.net/allies/warships/ship/64.html) | Castle | item or name |
| HMS Ambush | Q5631303 | P418 | P 418 | [3620.html](https://uboat.net/allies/warships/ship/3620.html) | A | item or name |
| HMS Ameer | Q4346542 | D01 | D 01 | [3275.html](https://uboat.net/allies/warships/ship/3275.html) | Ameer | item or name |
| HMS Amphion | Q5631320 | P439 | P 439 | [3622.html](https://uboat.net/allies/warships/ship/3622.html) | A | item or name |
| HMS Anchorite | Q5631325 | P422 | P 422 | [3621.html](https://uboat.net/allies/warships/ship/3621.html) | A | item or name |
| HMS Anchusa | Q5631327 | K186 | K 186 | [4709.html](https://uboat.net/allies/warships/ship/4709.html) | Flower | item or name |
| HMS Andrew | Q5631329 | P423 | P 423 | [3623.html](https://uboat.net/allies/warships/ship/3623.html) | A | item or name |
| HMS Anemone | Q11860916 | K48; M48 | K 48 | [4806.html](https://uboat.net/allies/warships/ship/4806.html) | Flower | item or name |
| HMS Anguilla | Q6089961 | K500 | K 500 | [274.html](https://uboat.net/allies/warships/ship/274.html) | Colony | item or name |
| HMS Annan | Q16970859 | F 339; K404 | K 404 | [153.html](https://uboat.net/allies/warships/ship/153.html) | River | item or name |
| HMS Antigua | Q11712923 | K501 | K 501 | [275.html](https://uboat.net/allies/warships/ship/275.html) | Colony | item or name |
| HMS Arabis | Q5631381 | PG-65; K73 | K 73 | [5521.html](https://uboat.net/allies/warships/ship/5521.html) | Flower | item or name |
| HMS Arbiter | Q4346548 | D31 | D 31 | [3291.html](https://uboat.net/allies/warships/ship/3291.html) | Ameer | item or name |
| HMS Arbutus | Q11677355 | K86 | K 86 | [4710.html](https://uboat.net/allies/warships/ship/4710.html) | Flower | item or name |
| HMS Argonaut | Q2625505 | 61 | 61 | [4020.html](https://uboat.net/allies/warships/ship/4020.html) | Dido | item or name |
| HMS Armeria | Q21029018 | K187 | K 187 | [4711.html](https://uboat.net/allies/warships/ship/4711.html) | Flower | item or name |
| HMS Artemis | Q5631421 | P449 | P 449 | [3634.html](https://uboat.net/allies/warships/ship/3634.html) | A | item or name |
| HMS Artful | Q5631422 | P456 | P 456 | [3635.html](https://uboat.net/allies/warships/ship/3635.html) | A | item or name |
| HMS Artifex | Q5631424 | F28 | F 28 | [7292.html](https://uboat.net/allies/warships/ship/7292.html) | No specific class (Repair Ship) | item or name |
| HMS Ascension | Q5631426 | K502 | K 502 | [276.html](https://uboat.net/allies/warships/ship/276.html) | Colony | item or name |
| HMS Ashanti | Q763285 | F51; G51; L51 | F 51 | [4230.html](https://uboat.net/allies/warships/ship/4230.html) | Tribal | item or name |
| HMS Asphodel | Q11860920 | K56 | K 56 | [4712.html](https://uboat.net/allies/warships/ship/4712.html) | Flower | item or name |
| HMS Aster | Q21029015 | K188 | K 188 | [4713.html](https://uboat.net/allies/warships/ship/4713.html) | Flower | item or name |
| HMS Astute | Q4351689 | P447 | P 447 | [3640.html](https://uboat.net/allies/warships/ship/3640.html) | A | item or name |
| HMS Atheling | Q5631448 | AVG-33; D51 | D 51 | [3273.html](https://uboat.net/allies/warships/ship/3273.html) | Ameer | item or name |
| HMS Atherstone | Q15941103 | L05 | L 05 | [4612.html](https://uboat.net/allies/warships/ship/4612.html) | Hunt (Type I) | item or name |
| HMS Attacker | Q74858 | D02 | D 02 | [3264.html](https://uboat.net/allies/warships/ship/3264.html) | Attacker | item or name |
| HMS Audacity | Q1564348 | D10 | D 10 | [3246.html](https://uboat.net/allies/warships/ship/3246.html) | Audacity | item or name |
| HMS Auricula | Q21036762 | K12 | K 12 | [4715.html](https://uboat.net/allies/warships/ship/4715.html) | Flower | item or name |
| HMS Auriga | Q5631461 | P419 | P 419 | [3642.html](https://uboat.net/allies/warships/ship/3642.html) | A | item or name |
| HMS Aurochs | Q5631462 | P246; P426 | P 426 | [3643.html](https://uboat.net/allies/warships/ship/3643.html) | A | item or name |
| HMS Avenger | Q2573043 | D14 | D 14 | [3247.html](https://uboat.net/allies/warships/ship/3247.html) | Avenger / Charger | item or name |
| HMS Avon | Q15631920 | F 332; K97 | K 97 | [138.html](https://uboat.net/allies/warships/ship/138.html) | River | item or name |
| HMS Avon Vale | Q5631473 | L06; J1569 | L 06 | [4632.html](https://uboat.net/allies/warships/ship/4632.html) | Hunt (Type II) | item or name |
| HMS Awe | Q11860925 | K526; F 331 | K 526 | [152.html](https://uboat.net/allies/warships/ship/152.html) | River | item or name |
| HMS Aylmer | Q5631474 | K463 | K 463 | [5640.html](https://uboat.net/allies/warships/ship/5640.html) | Captain | item or name |
| HMS Azalea | Q5631472 | K25 | K 25 | [4716.html](https://uboat.net/allies/warships/ship/4716.html) | Flower | item or name |
| HMS Badsworth | Q3377814 | L03 | L 03 | [4633.html](https://uboat.net/allies/warships/ship/4633.html) | Hunt (Type II) | item or name |
| HMS Bahamas | Q11712973 | K503 | K 503 | [277.html](https://uboat.net/allies/warships/ship/277.html) | Colony | item or name |
| HMS Balfour | Q5631488 | K464 | K 464 | [5644.html](https://uboat.net/allies/warships/ship/5644.html) | Captain | item or name |
| HMS Ballinderry | Q95965972 | K255 | K 255 | [115.html](https://uboat.net/allies/warships/ship/115.html) | River | item or name |
| HMS Balsam | Q21056509 | K72 | K 72 | [4717.html](https://uboat.net/allies/warships/ship/4717.html) | Flower | item or name |
| HMS Bamborough Castle | Q5631493 | K412 | K 412 | [67.html](https://uboat.net/allies/warships/ship/67.html) | Castle | item or name |
| HMS Barbados | Q11712987 | K504 | K 504 | [278.html](https://uboat.net/allies/warships/ship/278.html) | Colony | item or name |
| HMS Barle | Q18913258 | K298 | K 298 | [106.html](https://uboat.net/allies/warships/ship/106.html) | River | item or name |
| HMS Battler | Q4346607 | D18 | D 18 | [3265.html](https://uboat.net/allies/warships/ship/3265.html) | Attacker | item or name |
| HMS Bayntun | Q5631512 | DE-1; K310 | K 310 | [5642.html](https://uboat.net/allies/warships/ship/5642.html) | Captain | item or name |
| HMS Bazely | Q5631510 | K311 | K 311 | [5643.html](https://uboat.net/allies/warships/ship/5643.html) | Captain | item or name |
| HMS Beaufort | Q3375672 | F312; L14 | L 14 | [4634.html](https://uboat.net/allies/warships/ship/4634.html) | Hunt (Type II) | item or name |
| HMS Bedouin | Q1548472 | F67 | F 67 | [4196.html](https://uboat.net/allies/warships/ship/4196.html) | Tribal | item or name |
| HMS Begonia | Q5631528 | K66 | K 66 | [4718.html](https://uboat.net/allies/warships/ship/4718.html) | Flower | item or name |
| HMS Begum | Q5631533 | D38; ACV-36; AVG-36; CVE-36 | D 38 | [3276.html](https://uboat.net/allies/warships/ship/3276.html) | Ameer | item or name |
| HMS Bellwort | Q5631541 | K114; 03 | K 114 | [4719.html](https://uboat.net/allies/warships/ship/4719.html) | Flower | item or name |
| HMS Belvoir | Q11860927 | L32 | L 32 | [4670.html](https://uboat.net/allies/warships/ship/4670.html) | Hunt (Type III) | item or name |
| HMS Bentinck | Q5631548 | K314 | K 314 | [5634.html](https://uboat.net/allies/warships/ship/5634.html) | Captain | item or name |
| HMS Bentley | Q5631550 | K465 | K 465 | [5645.html](https://uboat.net/allies/warships/ship/5645.html) | Captain | item or name |
| HMS Bergamot | Q5631554 | K189 | K 189 | [4720.html](https://uboat.net/allies/warships/ship/4720.html) | Flower | item or name |
| HMS Berkeley Castle | Q5631559 | K387 | K 387 | [57.html](https://uboat.net/allies/warships/ship/57.html) | Castle | item or name |
| HMS Bermuda | Q2402934 | C52; 52 | 52 | [4035.html](https://uboat.net/allies/warships/ship/4035.html) | Fiji | item or name |
| HMS Berry | Q5631558 | K312 | K 312 | [5632.html](https://uboat.net/allies/warships/ship/5632.html) | Captain | item or name |
| HMS Bicester | Q5399772 | J4210; L34 | L 34 | [4636.html](https://uboat.net/allies/warships/ship/4636.html) | Hunt (Type II) | item or name |
| HMS Bickerton | Q5631565 | K466 | K 466 | [5484.html](https://uboat.net/allies/warships/ship/5484.html) | Captain | item or name |
| HMS Bigbury Bay | Q5631571 | K606; F 337 | K 606 | [263.html](https://uboat.net/allies/warships/ship/263.html) | Bay | item or name |
| HMS Bittern | Q5631573 | L07 | L 07 | [3908.html](https://uboat.net/allies/warships/ship/3908.html) | Bittern | item or name |
| HMS Black Swan | Q5631581 | F57; L57 | L 57 / U 57 | [3872.html](https://uboat.net/allies/warships/ship/3872.html) | Black Swan | item or name |
| HMS Blackmore | Q5631589 | L43; F341 | L 43 | [4637.html](https://uboat.net/allies/warships/ship/4637.html) | Hunt (Type II) | item or name |
| HMS Blackwood | Q1564407 | K313 | K 313 | [5483.html](https://uboat.net/allies/warships/ship/5483.html) | Captain | item or name |
| HMS Blankney | Q1564414 | L30 | L 30 | [4638.html](https://uboat.net/allies/warships/ship/4638.html) | Hunt (Type II) | item or name |
| HMS Blean | Q5631600 | L47 | L 47 | [4671.html](https://uboat.net/allies/warships/ship/4671.html) | Hunt (Type III) | item or name |
| HMS Bleasdale | Q18762689 | L50 | L 50 | [4672.html](https://uboat.net/allies/warships/ship/4672.html) | Hunt (Type III) | item or name |
| HMS Blencathra | Q5399756 | L24 | L 24 | [4639.html](https://uboat.net/allies/warships/ship/4639.html) | Hunt (Type II) | item or name |
| HMS Bligh | Q5631601 | K467 | K 467 | [5646.html](https://uboat.net/allies/warships/ship/5646.html) | Captain | item or name |
| HMS Bluebell | Q2357491 | K80 | K 80 | [4721.html](https://uboat.net/allies/warships/ship/4721.html) | Flower | item or name |
| HMS Bonaventure | Q1564434 | 31 | 31 | [4015.html](https://uboat.net/allies/warships/ship/4015.html) | Dido | item or name |
| HMS Borage | Q16224242 | K120 | K 120 | [4722.html](https://uboat.net/allies/warships/ship/4722.html) | Flower | item or name |
| HMS Braithwaite | Q5631652 | K468 | K 468 | [5647.html](https://uboat.net/allies/warships/ship/5647.html) | Captain | item or name |
| HMS Bramham | Q5631657 | L51 | L 51 | [4640.html](https://uboat.net/allies/warships/ship/4640.html) | Hunt (Type II) | item or name |
| HMS Brecon | Q5631663 | L76 | L 76 | [4694.html](https://uboat.net/allies/warships/ship/4694.html) | Hunt (Type IV) | item or name |
| HMS Brocklesby | Q11860932 | L42 | L 42 | [4642.html](https://uboat.net/allies/warships/ship/4642.html) | Hunt (Type II) | item or name |
| HMS Bryony | Q4040030 | K192 | K 192 | [4724.html](https://uboat.net/allies/warships/ship/4724.html) | Flower | item or name |
| HMS Buddleia | Q19933948 | K402 | K 402 | [5583.html](https://uboat.net/allies/warships/ship/5583.html) | Flower (rev.) | item or name |
| HMS Bullen | Q1564461 | K469 | K 469 | [5482.html](https://uboat.net/allies/warships/ship/5482.html) | Captain | item or name |
| HMS Burdock | Q21045171 | K126 | K 126 | [4725.html](https://uboat.net/allies/warships/ship/4725.html) | Flower | item or name |
| HMS Burges | Q5631713 | K347 | K 347 | [5633.html](https://uboat.net/allies/warships/ship/5633.html) | Captain | item or name |
| HMS Burghead Bay | Q5631714 | F622; K622; F 336 | K 622 | [270.html](https://uboat.net/allies/warships/ship/270.html) | Bay | item or name |
| HMS Buttercup | Q11868628 | F309; K193 | K 193 | [4726.html](https://uboat.net/allies/warships/ship/4726.html) | Flower | item or name |
| HMS Byard | Q5631724 | K315 | K 315 | [5635.html](https://uboat.net/allies/warships/ship/5635.html) | Captain | item or name |
| HMS Byron | Q5631725 | K508 | K 508 | [5650.html](https://uboat.net/allies/warships/ship/5650.html) | Captain | item or name |
| HMS Caicos | Q11706972 | P-34; K505 | K 505 | [279.html](https://uboat.net/allies/warships/ship/279.html) | Colony | item or name |
| HMS Cairo | Q2397126 | D87 | D 87 | [1194.html](https://uboat.net/allies/warships/ship/1194.html) | Carlisle | item or name |
| HMS Caistor Castle | Q5631735 | K690 | K 690 | [73.html](https://uboat.net/allies/warships/ship/73.html) | Castle | item or name |
| HMS Calcutta | Q430662 | D82 | D 82 | [1195.html](https://uboat.net/allies/warships/ship/1195.html) | Carlisle | item or name |
| HMS Calder | Q5631740 | K349 | K 349 | [5636.html](https://uboat.net/allies/warships/ship/5636.html) | Captain | item or name |
| HMS Calendula | Q16222773 | K28; PG-67 | K 28 | [4727.html](https://uboat.net/allies/warships/ship/4727.html) | Flower | item or name |
| HMS Calpe | Q5631755 | L71; F342 | L 71 | [4643.html](https://uboat.net/allies/warships/ship/4643.html) | Hunt (Type II) | item or name |
| HMS Calypso | Q1564466 | D61 | D 61 | [1196.html](https://uboat.net/allies/warships/ship/1196.html) | Caledon | item or name |
| HMS Camellia | Q5631765 | K31 | K 31 | [4728.html](https://uboat.net/allies/warships/ship/4728.html) | Flower | item or name |
| HMS Campanula | Q11138631 | K18 | K 18 | [4729.html](https://uboat.net/allies/warships/ship/4729.html) | Flower | item or name |
| HMS Campbell | Q11860941 | D60 | D 60 | [4282.html](https://uboat.net/allies/warships/ship/4282.html) | Admiralty Leader | item or name |
| HMS Campbeltown | Q1859617 | I42 | I 42 | [4291.html](https://uboat.net/allies/warships/ship/4291.html) | Town | item or name |
| HMS Campion | Q21045101 | K108 | K 108 | [4730.html](https://uboat.net/allies/warships/ship/4730.html) | Flower | item or name |
| HMS Candytuft | Q12804976 | K09; PG-71 | K 09 | [4731.html](https://uboat.net/allies/warships/ship/4731.html) | Flower | item or name |
| HMS Capel | Q5631776 | K470 | K 470 | [5474.html](https://uboat.net/allies/warships/ship/5474.html) | Captain | item or name |
| HMS Cardigan Bay | Q5631784 | F630; K630 | K 630 | [266.html](https://uboat.net/allies/warships/ship/266.html) | Bay | item or name |
| HMS Carisbrooke Castle | Q5631782 | K379 | K 379 | [54.html](https://uboat.net/allies/warships/ship/54.html) | Castle | item or name |
| HMS Carnation | Q4450109 | K00 | K 00 | [4732.html](https://uboat.net/allies/warships/ship/4732.html) | Flower | item or name |
| HMS Cawsand Bay | Q5631809 | K644 | K 644 | [269.html](https://uboat.net/allies/warships/ship/269.html) | Bay | item or name |
| HMS Cayman | Q11712993 | K506; PF-78; PG-186 | K 506 | [280.html](https://uboat.net/allies/warships/ship/280.html) | Colony | item or name |
| HMS Celandine | Q123852091 | K75 | K 75 | [4807.html](https://uboat.net/allies/warships/ship/4807.html) | Flower | item or name |
| HMS Ceylon | Q2428322 | 30 | 30 | [4031.html](https://uboat.net/allies/warships/ship/4031.html) | Fiji | item or name |
| HMS Chanticleer | Q18762712 | U05 | U 05 | [3927.html](https://uboat.net/allies/warships/ship/3927.html) | Modified Black Swan | item or name |
| HMS Charlock | Q12790639 | K395 | K 395 | [5603.html](https://uboat.net/allies/warships/ship/5603.html) | Flower (rev.) | item or name |
| HMS Charybdis | Q2467318 | 88 | 88 | [4017.html](https://uboat.net/allies/warships/ship/4017.html) | Dido | item or name |
| HMS Chaser | Q286454 | D32 | D 32 | [3269.html](https://uboat.net/allies/warships/ship/3269.html) | Attacker | item or name |
| HMS Chrysanthemum | Q10335145 | A 524; K195 | K 195 | [4733.html](https://uboat.net/allies/warships/ship/4733.html) | Flower | item or name |
| HMS Clarkia | Q21029040 | K88 | K 88 | [4734.html](https://uboat.net/allies/warships/ship/4734.html) | Flower | item or name |
| HMS Clematis | Q22681258 | M36; K36 | K 36 | [4735.html](https://uboat.net/allies/warships/ship/4735.html) | Flower | item or name |
| HMS Cleopatra | Q2602194 | 33 | 33 | [4018.html](https://uboat.net/allies/warships/ship/4018.html) | Dido | item or name |
| HMS Cleveland | Q11860947 | L46 | L 46 | [4615.html](https://uboat.net/allies/warships/ship/4615.html) | Hunt (Type I) | item or name |
| HMS Clover | Q123852095 | K134 | K 134 | [4736.html](https://uboat.net/allies/warships/ship/4736.html) | Flower | item or name |
| HMS Coltsfoot | Q21032927 | K140 | K 140 | [4737.html](https://uboat.net/allies/warships/ship/4737.html) | Flower | item or name |
| HMS Columbine | Q123852097 | K94 | K 94 | [4738.html](https://uboat.net/allies/warships/ship/4738.html) | Flower | item or name |
| HMS Conn | Q5631939 | K509 | K 509 | [5651.html](https://uboat.net/allies/warships/ship/5651.html) | Captain | item or name |
| HMS Convolvulus | Q5631955 | K45 | K 45 | [4739.html](https://uboat.net/allies/warships/ship/4739.html) | Flower | item or name |
| HMS Cooke | Q11713589 | K471 | K 471 | [5473.html](https://uboat.net/allies/warships/ship/5473.html) | Captain | item or name |
| HMS Coreopsis | Q24716 | K32 | K 32 | [4740.html](https://uboat.net/allies/warships/ship/4740.html) | Flower | item or name |
| HMS Cosby | Q5631978 | K559 | K 559 | [5665.html](https://uboat.net/allies/warships/ship/5665.html) | Captain | item or name |
| HMS Cossack | Q258537 | G03; F03 | F 03 | [4423.html](https://uboat.net/allies/warships/ship/4423.html) | Tribal | item or name |
| HMS Cotton | Q5631987 | K510 | K 510 | [5652.html](https://uboat.net/allies/warships/ship/5652.html) | Captain | item or name |
| HMS Coventry | Q1747910 | D43 | D 43 | [1198.html](https://uboat.net/allies/warships/ship/1198.html) | Ceres | item or name |
| HMS Cowslip | Q21044951 | K196 | K 196 | [4741.html](https://uboat.net/allies/warships/ship/4741.html) | Flower | item or name |
| HMS Cranstoun | Q5631999 | K511 | K 511 | [5653.html](https://uboat.net/allies/warships/ship/5653.html) | Captain | item or name |
| HMS Crocus | Q123852099 | K49 | K 49 | [4742.html](https://uboat.net/allies/warships/ship/4742.html) | Flower | item or name |
| HMS Croome | Q5403395 | L62 | L 62 | [4646.html](https://uboat.net/allies/warships/ship/4646.html) | Hunt (Type II) | item or name |
| HMS Cubitt | Q5632024 | K512 | K 512 | [5654.html](https://uboat.net/allies/warships/ship/5654.html) | Captain | item or name |
| HMS Curacoa | Q2623493 | D41 | D 41 | [1199.html](https://uboat.net/allies/warships/ship/1199.html) | Ceres | item or name |
| HMS Curlew | Q1649696 | D42; D 42 | D 42 | [1200.html](https://uboat.net/allies/warships/ship/1200.html) | Ceres | item or name |
| HMS Curzon | Q5632041 | K513 | K 513 | [5655.html](https://uboat.net/allies/warships/ship/5655.html) | Captain | item or name |
| HMS Cyclamen | Q22681266 | K83; M82 | K 83 | [4748.html](https://uboat.net/allies/warships/ship/4748.html) | Flower | item or name |
| HMS Dacres | Q5632052 | K472 | K 472 | [5472.html](https://uboat.net/allies/warships/ship/5472.html) | Captain | item or name |
| HMS Dahlia | Q11178297 | M59; K59 | K 59 | [4750.html](https://uboat.net/allies/warships/ship/4750.html) | Flower | item or name |
| HMS Dakins | Q11713284 | K550 | K 550 | [5656.html](https://uboat.net/allies/warships/ship/5656.html) | Captain | item or name |
| HMS Deane | Q5632087 | K551 | K 551 | [5657.html](https://uboat.net/allies/warships/ship/5657.html) | Captain | item or name |
| HMS Delphinium | Q60707820 | K77 | K 77 | [4751.html](https://uboat.net/allies/warships/ship/4751.html) | Flower | item or name |
| HMS Denbigh Castle | Q5632110 | K696 | K 696 | [76.html](https://uboat.net/allies/warships/ship/76.html) | Castle | item or name |
| HMS Derwent | Q5632112 | L83 | L 83 | [4676.html](https://uboat.net/allies/warships/ship/4676.html) | Hunt (Type III) | item or name |
| HMS Dianella | Q85765240 | K07 | K 07 | [4749.html](https://uboat.net/allies/warships/ship/4749.html) | Flower | item or name |
| HMS Dianthus | Q11707806 | K95 | K 95 | [4752.html](https://uboat.net/allies/warships/ship/4752.html) | Flower | item or name |
| HMS Dido | Q1548116 | 37 | 37 | [4010.html](https://uboat.net/allies/warships/ship/4010.html) | Dido | item or name |
| HMS Dittany | Q5632157 | K279 | K 279 | [5591.html](https://uboat.net/allies/warships/ship/5591.html) | Flower (rev.) | item or name |
| HMS Domett | Q11713595 | DE-269; K473 | K 473 | [5471.html](https://uboat.net/allies/warships/ship/5471.html) | Captain | item or name |
| HMS Dominica | Q5632163 | K507 | K 507 | [281.html](https://uboat.net/allies/warships/ship/281.html) | Colony | item or name |
| HMS Drury | Q5632201 | K316 | K 316 | [5480.html](https://uboat.net/allies/warships/ship/5480.html) | Captain | item or name |
| HMS Duckworth | Q5632212 | K351 | K 351 | [5641.html](https://uboat.net/allies/warships/ship/5641.html) | Captain | item or name |
| HMS Duff | Q11713295 | K352 | K 352 | [5637.html](https://uboat.net/allies/warships/ship/5637.html) | Captain | item or name |
| HMS Dulverton | Q5632221 | L63 | L 63 | [4647.html](https://uboat.net/allies/warships/ship/4647.html) | Hunt (Type II) | item or name |
| HMS Dumbarton Castle | Q5632219 | K388 | K 388 | [59.html](https://uboat.net/allies/warships/ship/59.html) | Castle | item or name |
| HMS Dundee | Q5632230 | L84 | L 84 | [3889.html](https://uboat.net/allies/warships/ship/3889.html) | Falmouth | item or name |
| HMS Dunedin | Q1164760 | D93 | D 93 | [1206.html](https://uboat.net/allies/warships/ship/1206.html) | D | item or name |
| HMS Edinburgh | Q702335 | 16 | 16 | [1237.html](https://uboat.net/allies/warships/ship/1237.html) | Belfast | item or name |
| HMS Egret | Q5632273 | L75 | L 75 / U 75 | [3909.html](https://uboat.net/allies/warships/ship/3909.html) | Egret | item or name |
| HMS Ekins | Q11713321 | K552 | K 552 | [5658.html](https://uboat.net/allies/warships/ship/5658.html) | Captain | item or name |
| HMS Emperor | Q4346558 | D98; ACV-34; AVG-34; CVE-34 | D 98 | [3274.html](https://uboat.net/allies/warships/ship/3274.html) | Ameer | item or name |
| HMS Empress | Q5632301 | D42 | D 42 | [3278.html](https://uboat.net/allies/warships/ship/3278.html) | Ameer | item or name |
| HMS Enard Bay | Q5632299 | K435 | K 435 | [260.html](https://uboat.net/allies/warships/ship/260.html) | Bay | item or name |
| HMS Erica | Q21029038 | K50 | K 50 | [4754.html](https://uboat.net/allies/warships/ship/4754.html) | Flower | item or name |
| HMS Eridge | Q1564666 | L68 | L 68 | [4648.html](https://uboat.net/allies/warships/ship/4648.html) | Hunt (Type II) | item or name |
| HMS Erne | Q5632317 | U03 | U 03 | [3913.html](https://uboat.net/allies/warships/ship/3913.html) | Black Swan | item or name |
| HMS Eskimo | Q947296 | F75; G75 | F 75 | [4430.html](https://uboat.net/allies/warships/ship/4430.html) | Tribal | item or name |
| HMS Essington | Q11713340 | K353 | K 353 | [5638.html](https://uboat.net/allies/warships/ship/5638.html) | Captain | item or name |
| HMS Ettrick | Q18160133 | K254 | K 254 | [121.html](https://uboat.net/allies/warships/ship/121.html) | River | item or name |
| HMS Euryalus | Q209434 | 42 | 42 | [4011.html](https://uboat.net/allies/warships/ship/4011.html) | Dido | item or name |
| HMS Exmoor | Q1564691 | L61 | L 61 | [4619.html](https://uboat.net/allies/warships/ship/4619.html) | Hunt (Type I) | item or name |
| HMS Exmoor | Q1564688 | L08 | L 08 | [4641.html](https://uboat.net/allies/warships/ship/4641.html) | Hunt (Type II) | item or name |
| HMS Farndale | Q15223892 | L70 | L 70 | [4649.html](https://uboat.net/allies/warships/ship/4649.html) | Hunt (Type II) | item or name |
| HMS Farnham Castle | Q5632396 | K413 | K 413 | [72.html](https://uboat.net/allies/warships/ship/72.html) | Castle | item or name |
| HMS Fencer | Q74860 | AVG-14; D64 | D 64 | [3268.html](https://uboat.net/allies/warships/ship/3268.html) | Attacker | item or name |
| HMS Fiji | Q1281259 | 58 | 58 | [4026.html](https://uboat.net/allies/warships/ship/4026.html) | Fiji | item or name |
| HMS Fitzroy | Q11713346 | K553 | K 553 | [5659.html](https://uboat.net/allies/warships/ship/5659.html) | Captain | item or name |
| HMS Flamingo | Q18786340 | L18 | L 18 / U 18 | [3912.html](https://uboat.net/allies/warships/ship/3912.html) | Black Swan | item or name |
| HMS Fleur de Lys | Q12790643 | K122 | K 122 | [4809.html](https://uboat.net/allies/warships/ship/4809.html) | Flower | item or name |
| HMS Flint Castle | Q5632441 | K383 | K 383 | [58.html](https://uboat.net/allies/warships/ship/58.html) | Castle | item or name |
| HMS Foley | Q11713634 | K474; DE-270 | K 474 | [5470.html](https://uboat.net/allies/warships/ship/5470.html) | Captain | item or name |
| HMS Freesia | Q19933951 | K43 | K 43 | [4755.html](https://uboat.net/allies/warships/ship/4755.html) | Flower | item or name |
| HMS Fritillary | Q12790646 | K199 | K 199 | [4756.html](https://uboat.net/allies/warships/ship/4756.html) | Flower | item or name |
| HMS Galatea | Q2735915 | 71 | 71 | [4006.html](https://uboat.net/allies/warships/ship/4006.html) | Arethusa | item or name |
| HMS Gambia | Q898346 | C48; 48 | 48 | [4032.html](https://uboat.net/allies/warships/ship/4032.html) | Fiji | item or name |
| HMS Gardenia | Q12790654 | K99 | K 99 | [4757.html](https://uboat.net/allies/warships/ship/4757.html) | Flower | item or name |
| HMS Gardiner | Q11713652 | K478 | K 478 | [5466.html](https://uboat.net/allies/warships/ship/5466.html) | Captain | item or name |
| HMS Garlies | Q11713658 | K475 | K 475 | [5469.html](https://uboat.net/allies/warships/ship/5469.html) | Captain | item or name |
| HMS Genista | Q19933952 | K200 | K 200 | [4758.html](https://uboat.net/allies/warships/ship/4758.html) | Flower | item or name |
| HMS Gentian | Q5632560 | K90 | K 90 | [4759.html](https://uboat.net/allies/warships/ship/4759.html) | Flower | item or name |
| HMS Geranium | Q12790650 | K16; F340 | K 16 | [4760.html](https://uboat.net/allies/warships/ship/4760.html) | Flower | item or name |
| HMS Gladiolus | Q5632569 | K34 | K 34 | [4761.html](https://uboat.net/allies/warships/ship/4761.html) | Flower | item or name |
| HMS Gloucester | Q1564757 | 62 | 62 | [1233.html](https://uboat.net/allies/warships/ship/1233.html) | Gloucester | item or name |
| HMS Gloxinia | Q12790652 | K22 | K 22 | [4763.html](https://uboat.net/allies/warships/ship/4763.html) | Flower | item or name |
| HMS Goathland | Q11860982 | L27 | L 27 | [4681.html](https://uboat.net/allies/warships/ship/4681.html) | Hunt (Type III) | item or name |
| HMS Godetia | Q5632591 | K226 | K 226 | [4765.html](https://uboat.net/allies/warships/ship/4765.html) | Flower | item or name |
| HMS Godetia | Q12790647 | M72; K72 | K 72 | [4764.html](https://uboat.net/allies/warships/ship/4764.html) | Flower | item or name |
| HMS Goodall | Q11713664 | K479 | K 479 | [5481.html](https://uboat.net/allies/warships/ship/5481.html) | Captain | item or name |
| HMS Goodson | Q5632595 | K480 | K 480 | [5467.html](https://uboat.net/allies/warships/ship/5467.html) | Captain | item or name |
| HMS Gore | Q11713671 | K481 | K 481 | [5468.html](https://uboat.net/allies/warships/ship/5468.html) | Captain | item or name |
| HMS Gould | Q11713677 | K476 | K 476 | [5464.html](https://uboat.net/allies/warships/ship/5464.html) | Captain | item or name |
| HMS Grindall | Q11713697 | K477 | K 477 | [5465.html](https://uboat.net/allies/warships/ship/5465.html) | Captain | item or name |
| HMS Grove | Q5632649 | L77 | L 77 | [4650.html](https://uboat.net/allies/warships/ship/4650.html) | Hunt (Type II) | item or name |
| HMS Gurkha | Q1546764 | F20 | F 20 | [4424.html](https://uboat.net/allies/warships/ship/4424.html) | Tribal | item or name |
| HMS Hadleigh Castle | Q5632668 | K355 | K 355 | [51.html](https://uboat.net/allies/warships/ship/51.html) | Castle | item or name |
| HMS Hambledon | Q11713870 | L37 | L 37 | [4622.html](https://uboat.net/allies/warships/ship/4622.html) | Hunt (Type I) | item or name |
| HMS Hargood | Q11713222 | K582 | K 582 | [5688.html](https://uboat.net/allies/warships/ship/5688.html) | Captain | item or name |
| HMS Hart | Q2232304 | U58 | U 58 | [3930.html](https://uboat.net/allies/warships/ship/3930.html) | Modified Black Swan | item or name |
| HMS Haydon | Q18762828 | L75 | L 75 | [5923.html](https://uboat.net/allies/warships/ship/5923.html) | Hunt (Type III) | item or name |
| HMS Heather | Q5632739 | K69 | K 69 | [4767.html](https://uboat.net/allies/warships/ship/4767.html) | Flower | item or name |
| HMS Hector | Q5632746 | F45 | F 45 | [3324.html](https://uboat.net/allies/warships/ship/3324.html) | No specific class (Armed Merchant Cruiser) | item or name |
| HMS Hedingham Castle | Q5632749 | K529 | K 529 | [77.html](https://uboat.net/allies/warships/ship/77.html) | Castle | item or name |
| HMS Heliotrope | Q12790655 | K03 | K 03 | [4768.html](https://uboat.net/allies/warships/ship/4768.html) | Flower | item or name |
| HMS Hemlock | Q123852109 | K203 | K 203 | [4769.html](https://uboat.net/allies/warships/ship/4769.html) | Flower | item or name |
| HMS Hermione | Q2625811 | 74 | 74 | [4016.html](https://uboat.net/allies/warships/ship/4016.html) | Dido | item or name |
| HMS Hever Castle | Q22115593 | K495; K521 | K 495 | [7936.html](https://uboat.net/allies/warships/ship/7936.html) | Castle | item or name |
| HMS Heythrop | Q11860990 | L85 | L 85 | [4651.html](https://uboat.net/allies/warships/ship/4651.html) | Hunt (Type II) | item or name |
| HMS Hibiscus | Q12790651 | K24 | K 24 | [4770.html](https://uboat.net/allies/warships/ship/4770.html) | Flower | item or name |
| HMS Hollyhock | Q5632816 | K64 | K 64 | [4771.html](https://uboat.net/allies/warships/ship/4771.html) | Flower | item or name |
| HMS Holmes | Q11713256 | K581 | K 581 | [5686.html](https://uboat.net/allies/warships/ship/5686.html) | Captain | item or name |
| HMS Honesty | Q5632813 | K285 | K 285 | [5607.html](https://uboat.net/allies/warships/ship/5607.html) | Flower (rev.) | item or name |
| HMS Honeysuckle | Q19933955 | K27 | K 27 | [4772.html](https://uboat.net/allies/warships/ship/4772.html) | Flower | item or name |
| HMS Hoste | Q11713154 | K566 | K 566 | [5673.html](https://uboat.net/allies/warships/ship/5673.html) | Captain | item or name |
| HMS Hotham | Q11713262 | K583 | K 583 | [5689.html](https://uboat.net/allies/warships/ship/5689.html) | Captain | item or name |
| HMS Hunter | Q278149 | D80 | D 80 | [3267.html](https://uboat.net/allies/warships/ship/3267.html) | Attacker | item or name |
| HMS Hursley | Q5391246 | L84 | L 84 | [4652.html](https://uboat.net/allies/warships/ship/4652.html) | Hunt (Type II) | item or name |
| HMS Hurworth | Q11860992 | L28 | L 28 | [4653.html](https://uboat.net/allies/warships/ship/4653.html) | Hunt (Type II) | item or name |
| HMS Hyacinth | Q2037383 | K84 | K 84 | [4773.html](https://uboat.net/allies/warships/ship/4773.html) | Flower | item or name |
| HMS Hyderabad | Q19933956 | K212 | K 212 | [5570.html](https://uboat.net/allies/warships/ship/5570.html) | Flower | item or name |
| HMS Hydrangea | Q12790657 | K39 | K 39 | [4774.html](https://uboat.net/allies/warships/ship/4774.html) | Flower | item or name |
| HMS Ibis | Q5632850 | U99 | U 99 | [3914.html](https://uboat.net/allies/warships/ship/3914.html) | Black Swan | item or name |
| HMS Inman | Q11713714 | K571 | K 571 | [5479.html](https://uboat.net/allies/warships/ship/5479.html) | Captain | item or name |
| HMS Jamaica | Q1304056 | 44 | 44 | [4033.html](https://uboat.net/allies/warships/ship/4033.html) | Fiji | item or name |
| HMS Jasmine | Q19933958 | K23 | K 23 | [4777.html](https://uboat.net/allies/warships/ship/4777.html) | Flower | item or name |
| HMS Jed | Q126120080 | K235 | K 235 | [101.html](https://uboat.net/allies/warships/ship/101.html) | River | item or name |
| HMS Jonquil | Q5632937 | K69; K68 | K 68 | [4778.html](https://uboat.net/allies/warships/ship/4778.html) | Flower | item or name |
| HMS Keats | Q11713707 | K482 | K 482 | [5475.html](https://uboat.net/allies/warships/ship/5475.html) | Captain | item or name |
| HMS Kempthorne | Q5632979 | K483 | K 483 | [5476.html](https://uboat.net/allies/warships/ship/5476.html) | Captain | item or name |
| HMS Kenilworth Castle | Q5632978 | K420 | K 420 | [56.html](https://uboat.net/allies/warships/ship/56.html) | Castle | item or name |
| HMS Kenya | Q2627543 | 14 | 14 | [4027.html](https://uboat.net/allies/warships/ship/4027.html) | Fiji | item or name |
| HMS Khedive | Q5632991 | D62 | D 62 | [3279.html](https://uboat.net/allies/warships/ship/3279.html) | Ameer | item or name |
| HMS Kingcup | Q19933959 | K33 | K 33 | [4779.html](https://uboat.net/allies/warships/ship/4779.html) | Flower | item or name |
| HMS Kingsmill | Q11713723 | K484 | K 484 | [5667.html](https://uboat.net/allies/warships/ship/5667.html) | Captain | item or name |
| HMS Kite | Q919124 | U87 | U 87 | [3932.html](https://uboat.net/allies/warships/ship/3932.html) | Modified Black Swan | item or name |
| HMS Knaresborough Castle | Q5633001 | K389 | K 389 | [60.html](https://uboat.net/allies/warships/ship/60.html) | Castle | item or name |
| HMS La Malouine | Q5633044 | K46 | K 46 | [4810.html](https://uboat.net/allies/warships/ship/4810.html) | Flower | item or name |
| HMS Labuan | Q11713016 | K584 | K 584 | [282.html](https://uboat.net/allies/warships/ship/282.html) | Colony | item or name |
| HMS Lagos | Q5633052 | R44; D44 | R 44 | [4579.html](https://uboat.net/allies/warships/ship/4579.html) | Battle | item or name |
| HMS Lamerton | Q2656574 | D93; L88 | L 88 | [4654.html](https://uboat.net/allies/warships/ship/4654.html) | Hunt (Type II) | item or name |
| HMS Lancaster Castle | Q5633053 | K691 | K 691 | [71.html](https://uboat.net/allies/warships/ship/71.html) | Castle | item or name |
| HMS Largo Bay | Q5633062 | K423 | K 423 | [258.html](https://uboat.net/allies/warships/ship/258.html) | Bay | item or name |
| HMS Larkspur | Q12790656 | K82 | K 82 | [4780.html](https://uboat.net/allies/warships/ship/4780.html) | Flower | item or name |
| HMS Larne | Q21074840 | F560; J274 | J 274 | [3792.html](https://uboat.net/allies/warships/ship/3792.html) | Algerine | item or name |
| HMS Launceston Castle | Q5633071 | K397 | K 397 | [63.html](https://uboat.net/allies/warships/ship/63.html) | Castle | item or name |
| HMS Lavender | Q19933960 | K60 | K 60 | [4781.html](https://uboat.net/allies/warships/ship/4781.html) | Flower | item or name |
| HMS Lawford | Q5633079 | K514 | K 514 | [5668.html](https://uboat.net/allies/warships/ship/5668.html) | Captain | item or name |
| HMS Lawson | Q11713732 | K516 | K 516 | [5670.html](https://uboat.net/allies/warships/ship/5670.html) | Captain | item or name |
| HMS Ledbury | Q5633091 | L90 | L 90 | [4656.html](https://uboat.net/allies/warships/ship/4656.html) | Hunt (Type II) | item or name |
| HMS Leeds Castle | Q5633094 | K384 | K 384 | [61.html](https://uboat.net/allies/warships/ship/61.html) | Castle | item or name |
| HMS Leith | Q5633103 | U36 | L 36 / U 36 | [3894.html](https://uboat.net/allies/warships/ship/3894.html) | Grimsby | item or name |
| HMS Liddesdale | Q18762896 | L100 | L 100 | [4657.html](https://uboat.net/allies/warships/ship/4657.html) | Hunt (Type II) | item or name |
| HMS Linaria | Q5633133 | K282 | K 282 | [5609.html](https://uboat.net/allies/warships/ship/5609.html) | Flower (rev.) | item or name |
| HMS Ling | Q12790666 | K205 | K 205 | [4782.html](https://uboat.net/allies/warships/ship/4782.html) | Flower | item or name |
| HMS Loch Achray | Q5633156 | K426; F426 | K 426 | [244.html](https://uboat.net/allies/warships/ship/244.html) | Loch | item or name |
| HMS Loch Alvie | Q5633159 | K428 | K 428 | [13368.html](https://uboat.net/allies/warships/ship/13368.html) | Loch | item or name |
| HMS Loch Arkaig | Q5633160 | K603 | K 603 | [7818.html](https://uboat.net/allies/warships/ship/7818.html) | Loch | item or name |
| HMS Loch Dunvegan | Q5633161 | K425 | K 425 | [234.html](https://uboat.net/allies/warships/ship/234.html) | Loch | item or name |
| HMS Loch Fada | Q5633163 | K390 | K 390 | [230.html](https://uboat.net/allies/warships/ship/230.html) | Loch | item or name |
| HMS Loch Fyne | Q5633164 | P421; F429; K429 | K 429 | [239.html](https://uboat.net/allies/warships/ship/239.html) | Loch | item or name |
| HMS Loch Glendhu | Q5633165 | K619 | K 619 | [249.html](https://uboat.net/allies/warships/ship/249.html) | Loch | item or name |
| HMS Loch Insh | Q5633170 | F 443; K433 | K 433 | [237.html](https://uboat.net/allies/warships/ship/237.html) | Loch | item or name |
| HMS Loch Katrine | Q5633166 | K625 | K 625 | [245.html](https://uboat.net/allies/warships/ship/245.html) | Loch | item or name |
| HMS Loch Killin | Q5633167 | K391 | K 391 | [229.html](https://uboat.net/allies/warships/ship/229.html) | Loch | item or name |
| HMS Loch Killisport | Q5633168 | F628; K628 | K 628 | [243.html](https://uboat.net/allies/warships/ship/243.html) | Loch | item or name |
| HMS Loch Lomond | Q5633171 | K437 | K 437 | [242.html](https://uboat.net/allies/warships/ship/242.html) | Loch | item or name |
| HMS Loch More | Q5633172 | K639 | K 639 | [248.html](https://uboat.net/allies/warships/ship/248.html) | Loch | item or name |
| HMS Londonderry | Q55613216 | U76 | L 76 / U 76 | [3898.html](https://uboat.net/allies/warships/ship/3898.html) | Grimsby | item or name |
| HMS Loosestrife | Q12790661 | K105 | K 105 | [4784.html](https://uboat.net/allies/warships/ship/4784.html) | Flower | item or name |
| HMS Loring | Q11713738 | K565 | K 565 | [5672.html](https://uboat.net/allies/warships/ship/5672.html) | Captain | item or name |
| HMS Lossie | Q5633190 | K303 | K 303 | [130.html](https://uboat.net/allies/warships/ship/130.html) | River | item or name |
| HMS Lotus | Q5633197 | K130 | K 130 | [5573.html](https://uboat.net/allies/warships/ship/5573.html) | Flower | item or name |
| HMS Louis | Q11713744 | K515 | K 515 | [5669.html](https://uboat.net/allies/warships/ship/5669.html) | Captain | item or name |
| HMS Mallow | Q1259951 | K81 | K 81 | [4786.html](https://uboat.net/allies/warships/ship/4786.html) | Flower | item or name |
| HMS Manchester | Q1303953 | 15 | 15 | [1234.html](https://uboat.net/allies/warships/ship/1234.html) | Gloucester | item or name |
| HMS Manners | Q11713751 | K568 | K 568 | [5675.html](https://uboat.net/allies/warships/ship/5675.html) | Captain | item or name |
| HMS Maori | Q495405 | F24; G24 | F 24 | [4425.html](https://uboat.net/allies/warships/ship/4425.html) | Tribal | item or name |
| HMS Marguerite | Q12790662 | K54 | K 54 | [4787.html](https://uboat.net/allies/warships/ship/4787.html) | Flower | item or name |
| HMS Marigold | Q5633297 | K87 | K 87 | [4788.html](https://uboat.net/allies/warships/ship/4788.html) | Flower | item or name |
| HMS Mashona | Q954416 | F59 | F 59 | [4431.html](https://uboat.net/allies/warships/ship/4431.html) | Tribal | item or name |
| HMS Matabele | Q1565067 | F26 | F 26 | [4432.html](https://uboat.net/allies/warships/ship/4432.html) | Tribal | item or name |
| HMS Meadowsweet | Q18752715 | K144 | K 144 | [4790.html](https://uboat.net/allies/warships/ship/4790.html) | Flower | item or name |
| HMS Mendip | Q2635768 | L60 | L 60 | [4624.html](https://uboat.net/allies/warships/ship/4624.html) | Hunt (Type I) | item or name |
| HMS Meon | Q18161798 | K269 | K 269 | [140.html](https://uboat.net/allies/warships/ship/140.html) | River | item or name |
| HMS Mermaid | Q5633370 | U30; F30 | U 30 | [3936.html](https://uboat.net/allies/warships/ship/3936.html) | Modified Black Swan | item or name |
| HMS Middleton | Q5633382 | L74 | L 74 | [4658.html](https://uboat.net/allies/warships/ship/4658.html) | Hunt (Type II) | item or name |
| HMS Mignonette | Q12790658 | K38 | K 38 | [4791.html](https://uboat.net/allies/warships/ship/4791.html) | Flower | item or name |
| HMS Milfoil | Q5633391 | K288 | K 288 | [5614.html](https://uboat.net/allies/warships/ship/5614.html) | Flower (rev.) | item or name |
| HMS Mimosa | Q12790667 | K11 | K 11 | [4792.html](https://uboat.net/allies/warships/ship/4792.html) | Flower | item or name |
| HMS Mohawk | Q1565081 | F31; G31 | F 31 | [4426.html](https://uboat.net/allies/warships/ship/4426.html) | Tribal | item or name |
| HMS Monkshood | Q12790665 | K207 | K 207 | [4793.html](https://uboat.net/allies/warships/ship/4793.html) | Flower | item or name |
| HMS Monnow | Q18347843 | K441; F338 | K 441 | [151.html](https://uboat.net/allies/warships/ship/151.html) | River | item or name |
| HMS Montclare | Q5633428 | F85 | F 85 | [3362.html](https://uboat.net/allies/warships/ship/3362.html) | No specific class (Armed Merchant Cruiser) | item or name |
| HMS Montrose | Q5477823 | D01 | D 01 | [4286.html](https://uboat.net/allies/warships/ship/4286.html) | Admiralty Leader | item or name |
| HMS Montserrat | Q11713033 | K586 | K 586 | [284.html](https://uboat.net/allies/warships/ship/284.html) | Colony | item or name |
| HMS Moonstone | Q16998071 | T90 | T 90 | [6421.html](https://uboat.net/allies/warships/ship/6421.html) | No specific class (ASW Trawler) | item or name |
| HMS Moorsom | Q11713757 | K567 | K 567 | [5674.html](https://uboat.net/allies/warships/ship/5674.html) | Captain | item or name |
| HMS Morecambe Bay | Q5633437 | F 749; K624 | K 624 | [261.html](https://uboat.net/allies/warships/ship/261.html) | Bay | item or name |
| HMS Mounsey | Q11713763 | K569 | K 569 | [5676.html](https://uboat.net/allies/warships/ship/5676.html) | Captain | item or name |
| HMS Mounts Bay | Q5633448 | F 478; K627 | K 627 | [6242.html](https://uboat.net/allies/warships/ship/6242.html) | Bay | item or name |
| HMS Myosotis | Q12790670 | K65 | K 65 | [4795.html](https://uboat.net/allies/warships/ship/4795.html) | Flower | item or name |
| HMS Nabob | Q5226460 | D77 | D 77 | [3281.html](https://uboat.net/allies/warships/ship/3281.html) | Ameer | item or name |
| HMS Nadder | Q5633470 | K392 | K 392 | [144.html](https://uboat.net/allies/warships/ship/144.html) | River | item or name |
| HMS Naiad | Q1565103 | 93 | 93 | [4012.html](https://uboat.net/allies/warships/ship/4012.html) | Dido | item or name |
| HMS Narborough | Q11713363 | K578 | K 578 | [5683.html](https://uboat.net/allies/warships/ship/5683.html) | Captain | item or name |
| HMS Narcissus | Q5633484 | K74 | K 74 | [4796.html](https://uboat.net/allies/warships/ship/4796.html) | Flower | item or name |
| HMS Nasturtium | Q12790673 | K107 | K 107 | [4811.html](https://uboat.net/allies/warships/ship/4811.html) | Flower | item or name |
| HMS Neptune | Q941405 | 20 | 20 | [4004.html](https://uboat.net/allies/warships/ship/4004.html) | Leander | item or name |
| HMS Newfoundland | Q2636359 | 59 | 59 | [4036.html](https://uboat.net/allies/warships/ship/4036.html) | Fiji | item or name |
| HMS Nigella | Q12790678 | K19 | K 19 | [4798.html](https://uboat.net/allies/warships/ship/4798.html) | Flower | item or name |
| HMS Nith | Q25171667 | K215 | K 215 | [105.html](https://uboat.net/allies/warships/ship/105.html) | River | item or name |
| HMS Nubian | Q1126666 | F46; F36 | F 36 | [4427.html](https://uboat.net/allies/warships/ship/4427.html) | Tribal | item or name |
| HMS Nyasaland | Q11713053 | K587 | K 587 | [285.html](https://uboat.net/allies/warships/ship/285.html) | Colony | item or name |
| HMS Odzani | Q5633569 | K356 | K 356 | [132.html](https://uboat.net/allies/warships/ship/132.html) | River | item or name |
| HMS Opossum | Q11861019 | U33 | U 33 | [3941.html](https://uboat.net/allies/warships/ship/3941.html) | Modified Black Swan | item or name |
| HMS Orchis | Q5633603 | K76 | K 76 | [4799.html](https://uboat.net/allies/warships/ship/4799.html) | Flower | item or name |
| HMS Ormonde | Q131523293 | FY 782 | FY 782 | [7092.html](https://uboat.net/allies/warships/ship/7092.html) | No specific class (MS Trawler) | item or name |
| HMS Oxford Castle | Q5633653 | K692 | K 692 | [65.html](https://uboat.net/allies/warships/ship/65.html) | Castle | item or name |
| HMS Oxlip | Q12790675 | K123 | K 123 | [4800.html](https://uboat.net/allies/warships/ship/4800.html) | Flower | item or name |
| HMS Padstow Bay | Q5633670 | K608 | K 608 | [6241.html](https://uboat.net/allies/warships/ship/6241.html) | Bay | item or name |
| HMS Papua | Q11713059 | K588; K587 | K 588 | [286.html](https://uboat.net/allies/warships/ship/286.html) | Colony | item or name |
| HMS Pasley | Q11713270 | K564 | K 564 | [5671.html](https://uboat.net/allies/warships/ship/5671.html) | Captain | item or name |
| HMS Patroller | Q5232215 | D07 | D 07 | [3284.html](https://uboat.net/allies/warships/ship/3284.html) | Ameer | item or name |
| HMS Penelope | Q2537211 | 97 | 97 | [4007.html](https://uboat.net/allies/warships/ship/4007.html) | Arethusa | item or name |
| HMS Pennywort | Q12790677 | K111 | K 111 | [4802.html](https://uboat.net/allies/warships/ship/4802.html) | Flower | item or name |
| HMS Pentstemon | Q12790676 | K61 | K 61 | [4804.html](https://uboat.net/allies/warships/ship/4804.html) | Flower | item or name |
| HMS Penylan | Q5633740 | L89 | L 89 | [4688.html](https://uboat.net/allies/warships/ship/4688.html) | Hunt (Type III) | item or name |
| HMS Penzance | Q4351544 | L28 | L 28 | [3882.html](https://uboat.net/allies/warships/ship/3882.html) | Folkestone | item or name |
| HMS Peony | Q3566900 | K40 | K 40 | [4803.html](https://uboat.net/allies/warships/ship/4803.html) | Flower | item or name |
| HMS Perim | Q11713072 | K593 | K 593 | [291.html](https://uboat.net/allies/warships/ship/291.html) | Colony | item or name |
| HMS Periwinkle | Q12790674 | K55; PG-66 | K 55 | [5522.html](https://uboat.net/allies/warships/ship/5522.html) | Flower | item or name |
| HMS Petunia | Q19933961 | K79 | K 79 | [5574.html](https://uboat.net/allies/warships/ship/5574.html) | Flower | item or name |
| HMS Pevensey Castle | Q5633761 | K449 | K 449 | [68.html](https://uboat.net/allies/warships/ship/68.html) | Castle | item or name |
| HMS Pheasant | Q11700575 | U49; F49 | U 49 | [3944.html](https://uboat.net/allies/warships/ship/3944.html) | Modified Black Swan | item or name |
| HMS Phoebe | Q1112470 | 43 | 43 | [4013.html](https://uboat.net/allies/warships/ship/4013.html) | Dido | item or name |
| HMS Picotee | Q4351680 | K63 | K 63 | [834.html](https://uboat.net/allies/warships/ship/834.html) | Flower | item or name |
| HMS Pimpernel | Q12790681 | K71 | K 71 | [5572.html](https://uboat.net/allies/warships/ship/5572.html) | Flower | item or name |
| HMS Pink | Q12790679 | K137 | K 137 | [5571.html](https://uboat.net/allies/warships/ship/5571.html) | Flower | item or name |
| HMS Pitcairn | Q11713104 | K589 | K 589 | [287.html](https://uboat.net/allies/warships/ship/287.html) | Colony | item or name |
| HMS Plym | Q5633806 | K271 | K 271 | [120.html](https://uboat.net/allies/warships/ship/120.html) | River | item or name |
| HMS Polyanthus | Q5633813 | K47 | K 47 | [5489.html](https://uboat.net/allies/warships/ship/5489.html) | Flower | item or name |
| HMS Poppy | Q12790682 | K213 | K 213 | [5543.html](https://uboat.net/allies/warships/ship/5543.html) | Flower | item or name |
| HMS Porlock Bay | Q4357877 | F650; K650 | K 650 | [6243.html](https://uboat.net/allies/warships/ship/6243.html) | Bay | item or name |
| HMS Portchester Castle | Q5633839 | K362 | K 362 | [52.html](https://uboat.net/allies/warships/ship/52.html) | Castle | item or name |
| HMS Potentilla | Q12790680 | K214 | K 214 | [5536.html](https://uboat.net/allies/warships/ship/5536.html) | Flower | item or name |
| HMS Premier | Q5229900 | D23 | D 23 | [3282.html](https://uboat.net/allies/warships/ship/3282.html) | Ameer | item or name |
| HMS Pretoria Castle | Q4408609 | F61 | F 61 | [3365.html](https://uboat.net/allies/warships/ship/3365.html) | No specific class (Armed Merchant Cruiser) | item or name |
| HMS Primrose | Q19933963 | K91 | K 91 | [5542.html](https://uboat.net/allies/warships/ship/5542.html) | Flower | item or name |
| HMS Primula | Q12790684 | K14 | K 14 | [5544.html](https://uboat.net/allies/warships/ship/5544.html) | Flower | item or name |
| HMS Puncher | Q5633926 | D79 | D 79 | [3293.html](https://uboat.net/allies/warships/ship/3293.html) | Ameer | item or name |
| HMS Punjabi | Q4346333 | F21 | F 21 | [4433.html](https://uboat.net/allies/warships/ship/4433.html) | Tribal | item or name |
| HMS Pursuer | Q4346505 | D73; CVE-17 | D 73 | [3271.html](https://uboat.net/allies/warships/ship/3271.html) | Attacker | item or name |
| HMS Queen | Q5633941 | D19 | D 19 | [3289.html](https://uboat.net/allies/warships/ship/3289.html) | Ameer | item or name |
| HMS Quorn | Q5633944 | L66 | L 66 | [4628.html](https://uboat.net/allies/warships/ship/4628.html) | Hunt (Type I) | item or name |
| HMS Rajah | Q5234785 | D10 | D 10 | [3285.html](https://uboat.net/allies/warships/ship/3285.html) | Ameer | item or name |
| HMS Ranee | Q5633990 | D03 | D 03 | [3286.html](https://uboat.net/allies/warships/ship/3286.html) | Ameer | item or name |
| HMS Ranonculus | Q19933964 | K117 | K 117 | [5545.html](https://uboat.net/allies/warships/ship/5545.html) | Flower | item or name |
| HMS Ravager | Q5634003 | D70 | D 70 | [3261.html](https://uboat.net/allies/warships/ship/3261.html) | Attacker | item or name |
| HMS Reaper | Q2571365 | D82; CVE-54 | D 82 | [3294.html](https://uboat.net/allies/warships/ship/3294.html) | Ameer | item or name |
| HMS Redmill | Q11713382 | K554 | K 554 | [5660.html](https://uboat.net/allies/warships/ship/5660.html) | Captain | item or name |
| HMS Resource | Q5634039 | F79 | F 79 | [7289.html](https://uboat.net/allies/warships/ship/7289.html) | No specific class (Repair Ship) | item or name |
| HMS Retalick | Q11713400 | K555 | K 555 | [5661.html](https://uboat.net/allies/warships/ship/5661.html) | Captain | item or name |
| HMS Rhododendron | Q19933965 | K78 | K 78 | [5560.html](https://uboat.net/allies/warships/ship/5560.html) | Flower | item or name |
| HMS Riou | Q11713406 | K557 | K 557 | [5663.html](https://uboat.net/allies/warships/ship/5663.html) | Captain | item or name |
| HMS Rockrose | Q19933967 | K51 | K 51 | [5547.html](https://uboat.net/allies/warships/ship/5547.html) | Flower | item or name |
| HMS Rose | Q12790685 | K102 | K 102 | [5540.html](https://uboat.net/allies/warships/ship/5540.html) | Flower | item or name |
| HMS Rosebay | Q5634104 | K286 | K 286 | [5587.html](https://uboat.net/allies/warships/ship/5587.html) | Flower (rev.) | item or name |
| HMS Rowley | Q11713413 | K560 | K 560 | [5666.html](https://uboat.net/allies/warships/ship/5666.html) | Captain | item or name |
| HMS Ruler | Q5634146 | D72 | D 72 | [3290.html](https://uboat.net/allies/warships/ship/3290.html) | Ameer | item or name |
| HMS Rupert | Q11713421 | K557; K561 | K 561 | [5687.html](https://uboat.net/allies/warships/ship/5687.html) | Captain | item or name |
| HMS Rushen Castle | Q5634149 | K372 | K 372 | [53.html](https://uboat.net/allies/warships/ship/53.html) | Castle | item or name |
| HMS Rutherford | Q11713427 | K558 | K 558 | [5664.html](https://uboat.net/allies/warships/ship/5664.html) | Captain | item or name |
| HMS Sabre | Q5634163 | H18 | H 18 | [4234.html](https://uboat.net/allies/warships/ship/4234.html) | Admiralty S | item or name |
| HMS Safari | Q1565301 | P211 | P 211 | [3430.html](https://uboat.net/allies/warships/ship/3430.html) | S | item or name |
| HMS Saga | Q1565302 | S 161; P257 | P 257 | [3471.html](https://uboat.net/allies/warships/ship/3471.html) | S | item or name |
| HMS Sahib | Q1565304 | P212 | P 212 | [3431.html](https://uboat.net/allies/warships/ship/3431.html) | S | item or name |
| HMS Salmon | Q1565307 | N65 | N 65 | [3424.html](https://uboat.net/allies/warships/ship/3424.html) | S | item or name |
| HMS Salvia | Q12014270 | U5488; K97 | K 97 | [5488.html](https://uboat.net/allies/warships/ship/5488.html) | Flower | item or name |
| HMS Samphire | Q5634191 | K128 | K 128 | [5538.html](https://uboat.net/allies/warships/ship/5538.html) | Flower | item or name |
| HMS Saracen | Q1565312 | P247 | P 247 | [3432.html](https://uboat.net/allies/warships/ship/3432.html) | S | item or name |
| HMS Sarawak | Q11713086 | K591 | K 591 | [289.html](https://uboat.net/allies/warships/ship/289.html) | Colony | item or name |
| HMS Satyr | Q1565316 | P214 | P 214 | [3433.html](https://uboat.net/allies/warships/ship/3433.html) | S | item or name |
| HMS Saxifrage | Q12790686 | K04 | K 04 | [5539.html](https://uboat.net/allies/warships/ship/5539.html) | Flower | item or name |
| HMS Sceptre | Q1565319 | P215 | P 215 | [3434.html](https://uboat.net/allies/warships/ship/3434.html) | S | item or name |
| HMS Scotsman | Q1565324 | P243 | P 243 | [3459.html](https://uboat.net/allies/warships/ship/3459.html) | S | item or name |
| HMS Scylla | Q1565330 | 98 | 98 | [4019.html](https://uboat.net/allies/warships/ship/4019.html) | Dido | item or name |
| HMS Sea Devil | Q266616 | P244 | P 244 | [3460.html](https://uboat.net/allies/warships/ship/3460.html) | S | item or name |
| HMS Sea Nymph | Q1565336 | P223 | P 223 | [3441.html](https://uboat.net/allies/warships/ship/3441.html) | S | item or name |
| HMS Searcher | Q4347478 | D40 | D 40 | [3263.html](https://uboat.net/allies/warships/ship/3263.html) | Attacker | item or name |
| HMS Sentinel | Q1145593 | P256 | P 256 | [3470.html](https://uboat.net/allies/warships/ship/3470.html) | S | item or name |
| HMS Seraph | Q749790 | P219 | P 219 | [3438.html](https://uboat.net/allies/warships/ship/3438.html) | S | item or name |
| HMS Seychelles | Q11713093 | K592 | K 592 | [290.html](https://uboat.net/allies/warships/ship/290.html) | Colony | item or name |
| HMS Seymour | Q11713433 | K563 | K 563 | [5649.html](https://uboat.net/allies/warships/ship/5649.html) | Captain | item or name |
| HMS Shah | Q5231181 | D21 | D 21 | [3283.html](https://uboat.net/allies/warships/ship/3283.html) | Ameer | item or name |
| HMS Shakespeare | Q614056 | P221 | P 221 | [3439.html](https://uboat.net/allies/warships/ship/3439.html) | S | item or name |
| HMS Shikari | Q5634321 | D85 | D 85 | [4239.html](https://uboat.net/allies/warships/ship/4239.html) | Admiralty S | item or name |
| HMS Sibyl | Q1565359 | P217 | P 217 | [3436.html](https://uboat.net/allies/warships/ship/3436.html) | S | item or name |
| HMS Sidon | Q921628 | P259 | P 259 | [3473.html](https://uboat.net/allies/warships/ship/3473.html) | S | item or name |
| HMS Sikh | Q1517225 | G82; F82 | F 82 | [4434.html](https://uboat.net/allies/warships/ship/4434.html) | Tribal | item or name |
| HMS Simoom | Q788204 | P225 | P 225 | [3443.html](https://uboat.net/allies/warships/ship/3443.html) | S | item or name |
| HMS Sirdar | Q1359490 | P226 | P 226 | [3444.html](https://uboat.net/allies/warships/ship/3444.html) | S | item or name |
| HMS Sirius | Q2605507 | 82 | 82 | [4014.html](https://uboat.net/allies/warships/ship/4014.html) | Dido | item or name |
| HMS Slinger | Q5634358 | D26 | D 26 | [3272.html](https://uboat.net/allies/warships/ship/3272.html) | Ameer | item or name |
| HMS Smilax | Q5275846 | K280 | K 280 | [5586.html](https://uboat.net/allies/warships/ship/5586.html) | Flower (rev.) | item or name |
| HMS Smiter | Q5634365 | D55 | D 55 | [3292.html](https://uboat.net/allies/warships/ship/3292.html) | Ameer | item or name |
| HMS Snapdragon | Q18433509 | K10 | K 10 | [5559.html](https://uboat.net/allies/warships/ship/5559.html) | Flower | item or name |
| HMS Snowdrop | Q5634371 | K67 | K 67 | [5549.html](https://uboat.net/allies/warships/ship/5549.html) | Flower | item or name |
| HMS Snowflake | Q12790687 | K211 | K 211 | [5568.html](https://uboat.net/allies/warships/ship/5568.html) | Flower | item or name |
| HMS Solent | Q1565372 | P262 | P 262 | [3475.html](https://uboat.net/allies/warships/ship/3475.html) | S | item or name |
| HMS Somali | Q954470 | F33; G33 | F 33 | [4435.html](https://uboat.net/allies/warships/ship/4435.html) | Tribal | item or name |
| HMS Somaliland | Q11713112 | K594 | K 594 | [292.html](https://uboat.net/allies/warships/ship/292.html) | Colony | item or name |
| HMS Southdown | Q11861042 | L25 | L 25 | [4629.html](https://uboat.net/allies/warships/ship/4629.html) | Hunt (Type I) | item or name |
| HMS Southwold | Q11861041 | L10 | L 10 | [5496.html](https://uboat.net/allies/warships/ship/5496.html) | Hunt (Type II) | item or name |
| HMS Spark | Q1565384 | P236 | P 236 | [3453.html](https://uboat.net/allies/warships/ship/3453.html) | S | item or name |
| HMS Spartan | Q779312 | 95 | 95 | [4025.html](https://uboat.net/allies/warships/ship/4025.html) | Bellona | item or name |
| HMS Speaker | Q5225024 | D90 | D 90 | [3280.html](https://uboat.net/allies/warships/ship/3280.html) | Ameer | item or name |
| HMS Spearhead | Q1565386 | S 162; P263 | P 263 | [3476.html](https://uboat.net/allies/warships/ship/3476.html) | S | item or name |
| HMS Spey | Q98078187 | K246 | K 246 | [91.html](https://uboat.net/allies/warships/ship/91.html) | River | item or name |
| HMS Spiraea | Q5634409 | K08 | K 08 | [5550.html](https://uboat.net/allies/warships/ship/5550.html) | Flower | item or name |
| HMS Spiteful | Q1565392 | P227 | P 227 | [3445.html](https://uboat.net/allies/warships/ship/3445.html) | S | item or name |
| HMS Splendid | Q1565394 | P228 | P 228 | [3446.html](https://uboat.net/allies/warships/ship/3446.html) | S | item or name |
| HMS Spragge | Q11713439 | K572 | K 572 | [5677.html](https://uboat.net/allies/warships/ship/5677.html) | Captain | item or name |
| HMS Spur | Q535817 | P265; S 160 | P 265 | [3478.html](https://uboat.net/allies/warships/ship/3478.html) | S | item or name |
| HMS St Austell Bay | Q5634431 | K634 | K 634 | [264.html](https://uboat.net/allies/warships/ship/264.html) | Bay | item or name |
| HMS St Brides Bay | Q5634432 | K600 | K 600 | [267.html](https://uboat.net/allies/warships/ship/267.html) | Bay | item or name |
| HMS St. Helena | Q11713078 | K590 | K 590 | [288.html](https://uboat.net/allies/warships/ship/288.html) | Colony | item or name |
| HMS Stalker | Q74751 | D91 | D 91 | [3266.html](https://uboat.net/allies/warships/ship/3266.html) | Attacker | item or name |
| HMS Starling | Q1565416 | U66 | U 66 | [3948.html](https://uboat.net/allies/warships/ship/3948.html) | Modified Black Swan | item or name |
| HMS Start Bay | Q5634469 | F604; K604 | K 604 | [268.html](https://uboat.net/allies/warships/ship/268.html) | Bay | item or name |
| HMS Starwort | Q12790692 | K20 | K 20 | [5551.html](https://uboat.net/allies/warships/ship/5551.html) | Flower | item or name |
| HMS Statice | Q5634477 | K281; PG-99 | K 281 | [5585.html](https://uboat.net/allies/warships/ship/5585.html) | Flower (rev.) | item or name |
| HMS Stayner | Q11713487 | K573 | K 573 | [5678.html](https://uboat.net/allies/warships/ship/5678.html) | Captain | item or name |
| HMS Stevenstone | Q5634478 | L16 | L 16 | [4690.html](https://uboat.net/allies/warships/ship/4690.html) | Hunt (Type III) | item or name |
| HMS Stockham | Q11713526 | K562 | K 562 | [5648.html](https://uboat.net/allies/warships/ship/5648.html) | Captain | item or name |
| HMS Stonecrop | Q12790696 | K142 | K 142 | [5552.html](https://uboat.net/allies/warships/ship/5552.html) | Flower | item or name |
| HMS Stonehenge | Q1565425 | P232 | P 232 | [3449.html](https://uboat.net/allies/warships/ship/3449.html) | S | item or name |
| HMS Stratagem | Q1551211 | P234 | P 234 | [3451.html](https://uboat.net/allies/warships/ship/3451.html) | S | item or name |
| HMS Striker | Q5634495 | D12 | D 12 | [3270.html](https://uboat.net/allies/warships/ship/3270.html) | Attacker | item or name |
| HMS Strongbow | Q1484727 | P235 | P 235 | [3452.html](https://uboat.net/allies/warships/ship/3452.html) | S | item or name |
| HMS Sturdy | Q1565434 | P248 | P 248 | [3463.html](https://uboat.net/allies/warships/ship/3463.html) | S | item or name |
| HMS Stygian | Q1565439 | P249 | P 249 | [3464.html](https://uboat.net/allies/warships/ship/3464.html) | S | item or name |
| HMS Subtle | Q1565441 | P251 | P 251 | [3465.html](https://uboat.net/allies/warships/ship/3465.html) | S | item or name |
| HMS Sunflower | Q12790695 | K41 | K 41 | [5555.html](https://uboat.net/allies/warships/ship/5555.html) | Flower | item or name |
| HMS Swale | Q5634532 | K217 | K 217 | [92.html](https://uboat.net/allies/warships/ship/92.html) | River | item or name |
| HMS Sweetbriar | Q12790694 | K209 | K 209 | [5556.html](https://uboat.net/allies/warships/ship/5556.html) | Flower | item or name |
| HMS Sword Dance | Q136747294 | T132 | T 132 | [6259.html](https://uboat.net/allies/warships/ship/6259.html) | Dance | item or name |
| HMS Syrtis | Q1304106 | P241 | P 241 | [3457.html](https://uboat.net/allies/warships/ship/3457.html) | S | item or name |
| HMS Tabard | Q1317392 | P342 | P 342 | [3528.html](https://uboat.net/allies/warships/ship/3528.html) | T | item or name |
| HMS Taciturn | Q1565472 | P334 | P 334 | [3529.html](https://uboat.net/allies/warships/ship/3529.html) | T | item or name |
| HMS Tactician | Q1565476 | P314 | P 314 | [3507.html](https://uboat.net/allies/warships/ship/3507.html) | T | item or name |
| HMS Taku | Q1565482 | N38 | N 38 | [3489.html](https://uboat.net/allies/warships/ship/3489.html) | T | item or name |
| HMS Talisman | Q1565488 | N78 | N 78 | [3496.html](https://uboat.net/allies/warships/ship/3496.html) | T | item or name |
| HMS Tamarisk | Q24717 | K216 | K 216 | [5557.html](https://uboat.net/allies/warships/ship/5557.html) | Flower | item or name |
| HMS Tanatside | Q3565750 | L69; D06 | L 69 | [4692.html](https://uboat.net/allies/warships/ship/4692.html) | Hunt (Type III) | item or name |
| HMS Tantalus | Q1565493 | P318 | P 318 | [3517.html](https://uboat.net/allies/warships/ship/3517.html) | T | item or name |
| HMS Tantivy | Q5634570 | P319 | P 319 | [3518.html](https://uboat.net/allies/warships/ship/3518.html) | T | item or name |
| HMS Tapir | Q2518758 | P335 | P 335 | [3531.html](https://uboat.net/allies/warships/ship/3531.html) | T | item or name |
| HMS Tarpon | Q1565497 | N17 | N 17 | [3490.html](https://uboat.net/allies/warships/ship/3490.html) | T | item or name |
| HMS Tartar | Q1354348 | F43 | F 43 | [4229.html](https://uboat.net/allies/warships/ship/4229.html) | Tribal | item or name |
| HMS Taurus | Q1853078 | P339 | P 339 | [3508.html](https://uboat.net/allies/warships/ship/3508.html) | T | item or name |
| HMS Tay | Q5634577 | K232 | K 232 | [93.html](https://uboat.net/allies/warships/ship/93.html) | River | item or name |
| HMS Telemachus | Q1565501 | P321 | P 321 | [3519.html](https://uboat.net/allies/warships/ship/3519.html) | T | item or name |
| HMS Teme | Q25171791 | K458 | K 458 | [149.html](https://uboat.net/allies/warships/ship/149.html) | River | item or name |
| HMS Tempest | Q1565512 | N86 | N 86 | [3499.html](https://uboat.net/allies/warships/ship/3499.html) | T | item or name |
| HMS Templar | Q5634589 | P316 | P 316 | [3509.html](https://uboat.net/allies/warships/ship/3509.html) | T | item or name |
| HMS Tenedos | Q5634595 | H04 | H 04 | [4242.html](https://uboat.net/allies/warships/ship/4242.html) | Admiralty S | item or name |
| HMS Teredo | Q5634596 | P338 | P 338 | [3377.html](https://uboat.net/allies/warships/ship/3377.html) | T | item or name |
| HMS Terrapin | Q1565518 | P323 | P 323 | [3520.html](https://uboat.net/allies/warships/ship/3520.html) | T | item or name |
| HMS Tetcott | Q5634605 | L99 | L 99 | [4662.html](https://uboat.net/allies/warships/ship/4662.html) | Hunt (Type II) | item or name |
| HMS Tetrarch | Q1454380 | N77 | N 77 | [3497.html](https://uboat.net/allies/warships/ship/3497.html) | T | item or name |
| HMS Thanet | Q4353812 | H29 | H 29 | [4243.html](https://uboat.net/allies/warships/ship/4243.html) | Admiralty S | item or name |
| HMS Thermopylae | Q5634617 | P355 | P 355 | [3379.html](https://uboat.net/allies/warships/ship/3379.html) | T | item or name |
| HMS Thistle | Q970043 | N24 | N 24 | [3375.html](https://uboat.net/allies/warships/ship/3375.html) | T | item or name |
| HMS Thorn | Q1565536 | N11 | N 11 | [3500.html](https://uboat.net/allies/warships/ship/3500.html) | T | item or name |
| HMS Thornborough | Q11713538 | K574; K572 | K 574 | [5679.html](https://uboat.net/allies/warships/ship/5679.html) | Captain | item or name |
| HMS Thorough | Q9284755 | P324 | P 324 | [3521.html](https://uboat.net/allies/warships/ship/3521.html) | T | item or name |
| HMS Thracian | Q5634628 | D86 | D 86 | [4244.html](https://uboat.net/allies/warships/ship/4244.html) | Admiralty S | item or name |
| HMS Thrasher | Q1565538 | N37 | N 37 | [3501.html](https://uboat.net/allies/warships/ship/3501.html) | T | item or name |
| HMS Thule | Q5634632 | P325 | P 325 | [3510.html](https://uboat.net/allies/warships/ship/3510.html) | T | item or name |
| HMS Thyme | Q12790691 | K210 | K 210 | [5561.html](https://uboat.net/allies/warships/ship/5561.html) | Flower | item or name |
| HMS Tiara | Q5634634 | P351 | P 351 | [3382.html](https://uboat.net/allies/warships/ship/3382.html) | T | item or name |
| HMS Tigris | Q1565549 | N63 | N 63 | [3492.html](https://uboat.net/allies/warships/ship/3492.html) | T | item or name |
| HMS Tiptoe | Q5634646 | P332; F101 | P 332 | [3522.html](https://uboat.net/allies/warships/ship/3522.html) | T | item or name |
| HMS Tireless | Q5634648 | P327 | P 327 | [3511.html](https://uboat.net/allies/warships/ship/3511.html) | T | item or name |
| HMS Tobago | Q11713043 | K585 | K 585 | [283.html](https://uboat.net/allies/warships/ship/283.html) | Colony | item or name |
| HMS Token | Q9284760 | P328 | P 328 | [3512.html](https://uboat.net/allies/warships/ship/3512.html) | T | item or name |
| HMS Torbay | Q1322740 | N79 | N 79 | [3498.html](https://uboat.net/allies/warships/ship/3498.html) | T | item or name |
| HMS Torrington | Q11713544 | K562; K577 | K 577 | [5682.html](https://uboat.net/allies/warships/ship/5682.html) | Captain | item or name |
| HMS Tortola | Q11713100 | K595 | K 595 | [293.html](https://uboat.net/allies/warships/ship/293.html) | Colony | item or name |
| HMS Totem | Q5634663 | P352 | P 352 | [3523.html](https://uboat.net/allies/warships/ship/3523.html) | T | item or name |
| HMS Tracker | Q5634672 | D24 | D 24 | [3262.html](https://uboat.net/allies/warships/ship/3262.html) | Attacker | item or name |
| HMS Tradewind | Q514035 | P329 | P 329 | [3524.html](https://uboat.net/allies/warships/ship/3524.html) | T | item or name |
| HMS Traveller | Q1565556 | N48 | N 48 | [3502.html](https://uboat.net/allies/warships/ship/3502.html) | T | item or name |
| HMS Tremadoc Bay | Q5634676 | K605 | K 605 | [272.html](https://uboat.net/allies/warships/ship/272.html) | Bay | item or name |
| HMS Trenchant | Q5634680 | P331 | P 331 | [3525.html](https://uboat.net/allies/warships/ship/3525.html) | T | item or name |
| HMS Trespasser | Q5634686 | P312 | P 312 | [3513.html](https://uboat.net/allies/warships/ship/3513.html) | T | item or name |
| HMS Triad | Q1565559 | N53 | N 53 | [3493.html](https://uboat.net/allies/warships/ship/3493.html) | T | item or name |
| HMS Tribune | Q1565564 | N76 | N 76 | [3486.html](https://uboat.net/allies/warships/ship/3486.html) | T | item or name |
| HMS Trident | Q501364 | N52 | N 52 | [3487.html](https://uboat.net/allies/warships/ship/3487.html) | T | item or name |
| HMS Trinidad | Q1565575 | 46 | 46 | [4030.html](https://uboat.net/allies/warships/ship/4030.html) | Fiji | item or name |
| HMS Triumph | Q1565582 | N18 | N 18 | [3488.html](https://uboat.net/allies/warships/ship/3488.html) | T | item or name |
| HMS Trollope | Q11713556 | K575 | K 575 | [5680.html](https://uboat.net/allies/warships/ship/5680.html) | Captain | item or name |
| HMS Trooper | Q338894 | N91 | N 91 | [3503.html](https://uboat.net/allies/warships/ship/3503.html) | T | item or name |
| HMS Trouncer | Q5634700 | D85 | D 85 | [3287.html](https://uboat.net/allies/warships/ship/3287.html) | Ameer | item or name |
| HMS Truant | Q1565587 | N68 | N 68 | [3494.html](https://uboat.net/allies/warships/ship/3494.html) | T | item or name |
| HMS Truculent | Q5634698 | P315 | P 315 | [3514.html](https://uboat.net/allies/warships/ship/3514.html) | T | item or name |
| HMS Trump | Q5634699 | P333 | P 333 | [3526.html](https://uboat.net/allies/warships/ship/3526.html) | T | item or name |
| HMS Trumpeter | Q5634706 | D09 | D 09 | [3277.html](https://uboat.net/allies/warships/ship/3277.html) | Ameer | item or name |
| HMS Truncheon | Q5634704 | P353 | P 353 | [3527.html](https://uboat.net/allies/warships/ship/3527.html) | T | item or name |
| HMS Trusty | Q1261379 | N45 | N 45 | [3504.html](https://uboat.net/allies/warships/ship/3504.html) | T | item or name |
| HMS Tudor | Q5634709 | P326 | P 326 | [3515.html](https://uboat.net/allies/warships/ship/3515.html) | T | item or name |
| HMS Tulip | Q5634710 | K29 | K 29 | [5562.html](https://uboat.net/allies/warships/ship/5562.html) | Flower | item or name |
| HMS Tuna | Q1565589 | N94 | N 94 | [3495.html](https://uboat.net/allies/warships/ship/3495.html) | T | item or name |
| HMS Turbulent | Q1565597 | N98 | N 98 | [3505.html](https://uboat.net/allies/warships/ship/3505.html) | T | item or name |
| HMS Turpin | Q5634720 | P354 | P 354 | [3383.html](https://uboat.net/allies/warships/ship/3383.html) | T | item or name |
| HMS Tyler | Q11713560 | K576 | K 576 | [5681.html](https://uboat.net/allies/warships/ship/5681.html) | Captain | item or name |
| HMS Tynedale | Q3022548 | L96 | L 96 | [4630.html](https://uboat.net/allies/warships/ship/4630.html) | Hunt (Type I) | item or name |
| HMS Uganda | Q1565602 | C66; 66 | 66 | [4034.html](https://uboat.net/allies/warships/ship/4034.html) | Fiji | item or name |
| HMS Umpire | Q1565604 | N82 | N 82 | [3387.html](https://uboat.net/allies/warships/ship/3387.html) | U | item or name |
| HMS Undaunted | Q5634737 | N55 | N 55 | [4222.html](https://uboat.net/allies/warships/ship/4222.html) | U | item or name |
| HMS Undine | Q5634741 | N48 | N 48 | [3384.html](https://uboat.net/allies/warships/ship/3384.html) | U | item or name |
| HMS Union | Q5634750 | N56 | N 56 | [3533.html](https://uboat.net/allies/warships/ship/3533.html) | U | item or name |
| HMS Unique | Q5634754 | N95 | N 95 | [3534.html](https://uboat.net/allies/warships/ship/3534.html) | U | item or name |
| HMS Unison | Q5634755 | P43 | P 43 | [3551.html](https://uboat.net/allies/warships/ship/3551.html) | U | item or name |
| HMS Unity | Q5634759 | N66 | N 66 | [3385.html](https://uboat.net/allies/warships/ship/3385.html) | U | item or name |
| HMS Unruffled | Q5634763 | P46 | P 46 | [3554.html](https://uboat.net/allies/warships/ship/3554.html) | U | item or name |
| HMS Unruly | Q5634764 | P49 | P 49 | [3556.html](https://uboat.net/allies/warships/ship/3556.html) | U | item or name |
| HMS Unseen | Q5634766 | P51 | P 51 | [3557.html](https://uboat.net/allies/warships/ship/3557.html) | U | item or name |
| HMS Unswerving | Q5634769 | P63 | P 63 | [3567.html](https://uboat.net/allies/warships/ship/3567.html) | U | item or name |
| HMS Untamed | Q1565616 | P58 | P 58 | [3563.html](https://uboat.net/allies/warships/ship/3563.html) | U | item or name |
| HMS Untiring | Q5634770 | Y-10; P59 | P 59 | [3564.html](https://uboat.net/allies/warships/ship/3564.html) | U | item or name |
| HMS Upshot | Q11713369 | P82 | P 82 | [3575.html](https://uboat.net/allies/warships/ship/3575.html) | V | item or name |
| HMS Ursula | Q5634783 | N59 | N 59 | [3386.html](https://uboat.net/allies/warships/ship/3386.html) | U | item or name |
| HMS Usk | Q5634785 | N65 | N 65 | [3539.html](https://uboat.net/allies/warships/ship/3539.html) | U | item or name |
| HMS Usk | Q118124675 | K295 | K 295 | [127.html](https://uboat.net/allies/warships/ship/127.html) | River | item or name |
| HMS Uther | Q5634789 | P62 | P 62 | [3566.html](https://uboat.net/allies/warships/ship/3566.html) | U | item or name |
| HMS Valentine | Q4957903 | D54; L69 | L 69 | [4255.html](https://uboat.net/allies/warships/ship/4255.html) | Admiralty V & W | item or name |
| HMS Valorous | Q11713963 | L00 | L 00 | [4256.html](https://uboat.net/allies/warships/ship/4256.html) | Admiralty V & W | item or name |
| HMS Vampire | Q5634798 | P72 | P 72 | [3580.html](https://uboat.net/allies/warships/ship/3580.html) | V | item or name |
| HMS Vanessa | Q11861051 | D29 | D 29 | [5455.html](https://uboat.net/allies/warships/ship/5455.html) | Admiralty V & W | item or name |
| HMS Vanity | Q11861052 | L38; D28 | L 38 | [4257.html](https://uboat.net/allies/warships/ship/4257.html) | Admiralty V & W | item or name |
| HMS Vanoc | Q655995 | H33 | H 33 | [5456.html](https://uboat.net/allies/warships/ship/5456.html) | Admiralty V & W | item or name |
| HMS Vanquisher | Q16222755 | D54 | D 54 | [5457.html](https://uboat.net/allies/warships/ship/5457.html) | Admiralty V & W | item or name |
| HMS Vansittart | Q5481395 | D64; I64 | D 64 | [4272.html](https://uboat.net/allies/warships/ship/4272.html) | Admiralty Modified W | item or name |
| HMS Varangian | Q5634807 | P61 | P 61 | [3565.html](https://uboat.net/allies/warships/ship/3565.html) | U | item or name |
| HMS Vega | Q5412056 | L41; W1 | L 41 | [4258.html](https://uboat.net/allies/warships/ship/4258.html) | Admiralty V & W | item or name |
| HMS Velox | Q5634811 | D34 | D 34 | [4260.html](https://uboat.net/allies/warships/ship/4260.html) | Admiralty V & W | item or name |
| HMS Venomous | Q11861054 | D75; G98 | D 75 | [4273.html](https://uboat.net/allies/warships/ship/4273.html) | Admiralty Modified W | item or name |
| HMS Venturer | Q763350 | P68 | P 68 | [3585.html](https://uboat.net/allies/warships/ship/3585.html) | V | item or name |
| HMS Verbena | Q11712916 | K85 | K 85 | [5563.html](https://uboat.net/allies/warships/ship/5563.html) | Flower | item or name |
| HMS Verdun | Q5634823 | L93 | L 93 | [4259.html](https://uboat.net/allies/warships/ship/4259.html) | Admiralty V & W | item or name |
| HMS Verity | Q5634826 | D63 | D 63 | [4274.html](https://uboat.net/allies/warships/ship/4274.html) | Admiralty Modified W | item or name |
| HMS Veronica | Q12790702 | PG-62; K37 | K 37 | [4812.html](https://uboat.net/allies/warships/ship/4812.html) | Flower | item or name |
| HMS Versatile | Q16222786 | D32; I32 | D 32 | [4262.html](https://uboat.net/allies/warships/ship/4262.html) | Admiralty V & W | item or name |
| HMS Vervain | Q5634835 | K190 | K 190 | [5490.html](https://uboat.net/allies/warships/ship/5490.html) | Flower | item or name |
| HMS Veryan Bay | Q5634832 | K651 | K 651 | [262.html](https://uboat.net/allies/warships/ship/262.html) | Bay | item or name |
| HMS Vesper | Q11713952 | D55 | D 55 | [4261.html](https://uboat.net/allies/warships/ship/4261.html) | Admiralty V & W | item or name |
| HMS Vetch | Q3951464 | K132 | K 132 | [5564.html](https://uboat.net/allies/warships/ship/5564.html) | Flower | item or name |
| HMS Veteran | Q5634846 | D72; I72 | D 72 | [5440.html](https://uboat.net/allies/warships/ship/5440.html) | Admiralty Modified W | item or name |
| HMS Viceroy | Q16222896 | D91; L21 | L 21 | [5443.html](https://uboat.net/allies/warships/ship/5443.html) | Admiralty V & W | item or name |
| HMS Vidette | Q5634855 | D48 | D 48 | [4263.html](https://uboat.net/allies/warships/ship/4263.html) | Admiralty V & W | item or name |
| HMS Vimiera | Q5480176 | L29 | L 29 | [5439.html](https://uboat.net/allies/warships/ship/5439.html) | Admiralty V & W | item or name |
| HMS Violet | Q12790700 | K35 | K 35 | [5565.html](https://uboat.net/allies/warships/ship/5565.html) | Flower | item or name |
| HMS Virulent | Q5634868 | P95 | P 95 | [3592.html](https://uboat.net/allies/warships/ship/3592.html) | V | item or name |
| HMS Viscount | Q14514926 | D92; I92; L05 | D 92 | [4265.html](https://uboat.net/allies/warships/ship/4265.html) | Admiralty V & W | item or name |
| HMS Vivacious | Q11713958 | D36 | D 36 | [4264.html](https://uboat.net/allies/warships/ship/4264.html) | Admiralty V & W | item or name |
| HMS Vivid | Q16224144 | P77 | P 77 | [3595.html](https://uboat.net/allies/warships/ship/3595.html) | V | item or name |
| HMS Vivien | Q16222792 | L33 | L 33 | [5442.html](https://uboat.net/allies/warships/ship/5442.html) | Admiralty V & W | item or name |
| HMS Volatile | Q109038904 | P96 | P 96 | [3596.html](https://uboat.net/allies/warships/ship/3596.html) | V | item or name |
| HMS Volunteer | Q15222471 | D71; F75 | D 71 | [4275.html](https://uboat.net/allies/warships/ship/4275.html) | Admiralty Modified W | item or name |
| HMS Vortigern | Q1565684 | D37 | D 37 | [4701.html](https://uboat.net/allies/warships/ship/4701.html) | Admiralty V & W | item or name |
| HMS Wakeful | Q1299220 | H88 | H 88 | [4249.html](https://uboat.net/allies/warships/ship/4249.html) | Admiralty V & W | item or name |
| HMS Waldegrave | Q11713565 | K579 | K 579 | [5684.html](https://uboat.net/allies/warships/ship/5684.html) | Captain | item or name |
| HMS Walker | Q1565686 | D27; H88 | D 27 | [4266.html](https://uboat.net/allies/warships/ship/4266.html) | Admiralty V & W | item or name |
| HMS Wallflower | Q5475866 | K44 | K 44 | [5566.html](https://uboat.net/allies/warships/ship/5566.html) | Flower | item or name |
| HMS Walpole | Q5634897 | D41 | D 41 | [4700.html](https://uboat.net/allies/warships/ship/4700.html) | Admiralty V & W | item or name |
| HMS Wanderer | Q5634903 | I74; D74 | D 74 | [4276.html](https://uboat.net/allies/warships/ship/4276.html) | Admiralty Modified W | item or name |
| HMS Warwick | Q1565691 | D25 | D 25 | [4267.html](https://uboat.net/allies/warships/ship/4267.html) | Admiralty V & W | item or name |
| HMS Watchman | Q16222875 | A31; D26 | D 26 | [4268.html](https://uboat.net/allies/warships/ship/4268.html) | Admiralty V & W | item or name |
| HMS Waveney | Q15631919 | K248 | K 248 | [95.html](https://uboat.net/allies/warships/ship/95.html) | River | item or name |
| HMS Wensleydale | Q5634929 | L86 | L 86 | [4693.html](https://uboat.net/allies/warships/ship/4693.html) | Hunt (Type III) | item or name |
| HMS Wessex | Q16222803 | D43 | D 43 | [4251.html](https://uboat.net/allies/warships/ship/4251.html) | Admiralty V & W | item or name |
| HMS Westcott | Q5634932 | D47 | D 47 / I 47 | [4269.html](https://uboat.net/allies/warships/ship/4269.html) | Admiralty V & W | item or name |
| HMS Westminster | Q5634935 | L40; D45 | L 40 | [5444.html](https://uboat.net/allies/warships/ship/5444.html) | Admiralty V & W | item or name |
| HMS Whaddon | Q5634946 | L45 | L 45 | [4631.html](https://uboat.net/allies/warships/ship/4631.html) | Hunt (Type I) | item or name |
| HMS Whimbrel | Q5634945 | U29 | U 29 | [3917.html](https://uboat.net/allies/warships/ship/3917.html) | Modified Black Swan | item or name |
| HMS Whirlwind | Q5634954 | D30 | D 30 | [4252.html](https://uboat.net/allies/warships/ship/4252.html) | Admiralty V & W | item or name |
| HMS Whitaker | Q11713571 | K580 | K 580 | [5685.html](https://uboat.net/allies/warships/ship/5685.html) | Captain | item or name |
| HMS Whitehall | Q16222937 | D94 | D 94 | [4277.html](https://uboat.net/allies/warships/ship/4277.html) | Admiralty Modified W | item or name |
| HMS Whitesand Bay | Q5634953 | K633 | K 633 | [265.html](https://uboat.net/allies/warships/ship/265.html) | Bay | item or name |
| HMS Whitley | Q11713926 | L23 | L 23 | [5438.html](https://uboat.net/allies/warships/ship/5438.html) | Admiralty V & W | item or name |
| HMS Whitshed | Q5634967 | D67; D77; I77 | D 77 | [4698.html](https://uboat.net/allies/warships/ship/4698.html) | Admiralty Modified W | item or name |
| HMS Widemouth Bay | Q11680090 | K615 | K 615 | [259.html](https://uboat.net/allies/warships/ship/259.html) | Bay | item or name |
| HMS Wigtown Bay | Q5634968 | K616 | K 616 | [273.html](https://uboat.net/allies/warships/ship/273.html) | Bay | item or name |
| HMS Wild Goose | Q1565694 | U45; F45 | U 45 | [3918.html](https://uboat.net/allies/warships/ship/3918.html) | Modified Black Swan | item or name |
| HMS Wild Swan | Q5634974 | D62; I62 | D 62 | [4699.html](https://uboat.net/allies/warships/ship/4699.html) | Admiralty Modified W | item or name |
| HMS Willowherb | Q5634976 | K283 | K 283 | [5584.html](https://uboat.net/allies/warships/ship/5584.html) | Flower (rev.) | item or name |
| HMS Winchelsea | Q5634981 | D46 | D 46 | [4270.html](https://uboat.net/allies/warships/ship/4270.html) | Admiralty V & W | item or name |
| HMS Winchester | Q11654641 | L55 | L 55 | [5445.html](https://uboat.net/allies/warships/ship/5445.html) | Admiralty V & W | item or name |
| HMS Windsor | Q11861064 | D42; D55 | D 42 | [5449.html](https://uboat.net/allies/warships/ship/5449.html) | Admiralty V & W | item or name |
| HMS Wishart | Q15080911 | D67 | D 67 | [5452.html](https://uboat.net/allies/warships/ship/5452.html) | Admiralty Modified W | item or name |
| HMS Witch | Q16222738 | D89 | D 89 | [5453.html](https://uboat.net/allies/warships/ship/5453.html) | Admiralty Modified W | item or name |
| HMS Witherington | Q5634992 | D76 | D 76 | [5450.html](https://uboat.net/allies/warships/ship/5450.html) | Admiralty Modified W | item or name |
| HMS Wivern | Q5411173 | D66; D62 | D 66 | [5451.html](https://uboat.net/allies/warships/ship/5451.html) | Admiralty Modified W | item or name |
| HMS Wolverine | Q162072 | I78; I72; D78 | D 78 | [5441.html](https://uboat.net/allies/warships/ship/5441.html) | Admiralty Modified W | item or name |
| HMS Woodpecker | Q1565697 | U08 | U 08 | [3920.html](https://uboat.net/allies/warships/ship/3920.html) | Modified Black Swan | item or name |
| HMS Woodruff | Q12790704 | K53 | K 53 | [5567.html](https://uboat.net/allies/warships/ship/5567.html) | Flower | item or name |
| HMS Worcester | Q16222963 | D96 | D 96 | [4254.html](https://uboat.net/allies/warships/ship/4254.html) | Admiralty Modified W | item or name |
| HMS Wren | Q5635022 | D88 | D 88 | [4253.html](https://uboat.net/allies/warships/ship/4253.html) | Admiralty Modified W | item or name |
| HMS Wrestler | Q5635024 | D35 | D 35 | [4271.html](https://uboat.net/allies/warships/ship/4271.html) | Admiralty V & W | item or name |
| HMS Wryneck | Q5635026 | D21; L04 | L 04 | [5437.html](https://uboat.net/allies/warships/ship/5437.html) | Admiralty V & W | item or name |
| HMS Zanzibar | Q5635032 | K596 | K 596 | [294.html](https://uboat.net/allies/warships/ship/294.html) | Colony | item or name |
| HMS Zetland | Q5635048 | L59; F311 | L 59 | [4666.html](https://uboat.net/allies/warships/ship/4666.html) | Hunt (Type II) | item or name |
| HMS Zinnia | Q4053594 | K98 | K 98 | [5486.html](https://uboat.net/allies/warships/ship/5486.html) | Flower | item or name |
| HMS Zulu | Q475323 | F18 | F 18 | [4428.html](https://uboat.net/allies/warships/ship/4428.html) | Tribal | item or name |
| HNoMS Eglantine | Q1448240 | K197 | K 197 | [4753.html](https://uboat.net/allies/warships/ship/4753.html) | Flower | item or name |
| HNoMS Montbretia | Q11868625 | K208 | K 208 | [4794.html](https://uboat.net/allies/warships/ship/4794.html) | Flower | item or name |
| Lobelia | Q12790659 | K05 | K 05 | [4783.html](https://uboat.net/allies/warships/ship/4783.html) | Flower | item or name |

## B. uboat.net pennant agrees, matched by pennant only (204)

| Ship | Wikidata item | Pennant on Wikidata | uboat.net pennant | uboat.net page | Class | Match basis |
|---|---|---|---|---|---|---|
| ARA Independencia | Q1800912 | R31 | R 31 | [4586.html](https://uboat.net/allies/warships/ship/4586.html) | Battle | pennant only |
| Arromanches | Q2420611 | R15; R95; 15 | 15 | [1234.html](https://uboat.net/allies/warships/ship/1234.html) | Gloucester | pennant only |
| Commandant d'Estienne d'Orves | Q12790660 | K93 | K 93 | [4785.html](https://uboat.net/allies/warships/ship/4785.html) | Flower | pennant only |
| HMAS Hobart | Q1031968 | D63 | D 63 | [4274.html](https://uboat.net/allies/warships/ship/4274.html) | Admiralty Modified W | pennant only |
| HMAS Nepal | Q4353238 | D14 | D 14 | [3247.html](https://uboat.net/allies/warships/ship/3247.html) | Avenger / Charger | pennant only |
| HMAS Perth | Q661264 | D29; I29 | D 29 | [5455.html](https://uboat.net/allies/warships/ship/5455.html) | Admiralty V & W | pennant only |
| HMAS Queenborough | Q5630545 | D19 | D 19 | [4285.html](https://uboat.net/allies/warships/ship/4285.html) | Admiralty Leader | pennant only |
| HMAS Voyager | Q1564130 | G16; D31; G36 | D 31 | [3291.html](https://uboat.net/allies/warships/ship/3291.html) | Ameer | pennant only |
| HMNZS Taupo | Q5631137 | K421; F421 | K 421 | [232.html](https://uboat.net/allies/warships/ship/232.html) | Loch | pennant only |
| HMS Achilles | Q4353101 | PFG-08; F12 | F 12 | [3337.html](https://uboat.net/allies/warships/ship/3337.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Activity | Q3268201 | R301; D94 | D 94 | [4277.html](https://uboat.net/allies/warships/ship/4277.html) | Admiralty Modified W | pennant only |
| HMS Agincourt | Q5631237 | D86 | D 86 | [4244.html](https://uboat.net/allies/warships/ship/4244.html) | Admiralty S | pennant only |
| HMS Alert | Q5631271 | K647 | K 647 | [7876.html](https://uboat.net/allies/warships/ship/7876.html) | Bay | pennant only |
| HMS Ambuscade | Q1564288 | H65; D38 | D 38 | [3276.html](https://uboat.net/allies/warships/ship/3276.html) | Ameer | pennant only |
| HMS Antrim | Q1564309 | D18 | D 18 | [3265.html](https://uboat.net/allies/warships/ship/3265.html) | Attacker | pennant only |
| HMS Archer | Q2706386 | D78 | D 78 | [5441.html](https://uboat.net/allies/warships/ship/5441.html) | Admiralty Modified W | pennant only |
| HMS Ark Royal | Q210680 | R09 | R 09 | [4573.html](https://uboat.net/allies/warships/ship/4573.html) | Battle | pennant only |
| HMS Arrow | Q4352867 | F173 | F 173 | [7297.html](https://uboat.net/allies/warships/ship/7297.html) | Assistance | pennant only |
| HMS Aubrietia | Q60708146 | K96 | K 96 | [4714.html](https://uboat.net/allies/warships/ship/4714.html) | Flower | pennant only |
| HMS Battleaxe | Q2357197 | F49; F89 | F 49 | [3321.html](https://uboat.net/allies/warships/ship/3321.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Beaver | Q5631524 | F93 | F 93 | [3371.html](https://uboat.net/allies/warships/ship/3371.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Bideford | Q5631568 | U43; L43 | L 43 | [4637.html](https://uboat.net/allies/warships/ship/4637.html) | Hunt (Type II) | pennant only |
| HMS Birmingham | Q3377848 | D86 | D 86 | [4244.html](https://uboat.net/allies/warships/ship/4244.html) | Admiralty S | pennant only |
| HMS Boxer | Q4353304 | F92 | F 92 | [7288.html](https://uboat.net/allies/warships/ship/7288.html) | No specific class (Repair Ship) | pennant only |
| HMS Brazen | Q2355388 | F91 | F 91 | [3351.html](https://uboat.net/allies/warships/ship/3351.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Bristol | Q1564445 | D23 | D 23 | [3282.html](https://uboat.net/allies/warships/ship/3282.html) | Ameer | pennant only |
| HMS Broadsword | Q666380 | F88; F46 | F 46 | [7321.html](https://uboat.net/allies/warships/ship/7321.html) | Beachy Head | pennant only |
| HMS Broadsword | Q5631688 | D31 | D 31 | [3291.html](https://uboat.net/allies/warships/ship/3291.html) | Ameer | pennant only |
| HMS Broke | Q5631696 | D83 | D 83 | [3288.html](https://uboat.net/allies/warships/ship/3288.html) | Ameer | pennant only |
| HMS Caesar | Q11860939 | D07; R07 | D 07 | [3284.html](https://uboat.net/allies/warships/ship/3284.html) | Ameer | pennant only |
| HMS Caledon | Q4355076 | D53 | D 53 | [4247.html](https://uboat.net/allies/warships/ship/4247.html) | Admiralty V & W | pennant only |
| HMS Campania | Q5631769 | D48 | D 48 | [4263.html](https://uboat.net/allies/warships/ship/4263.html) | Admiralty V & W | pennant only |
| HMS Capetown | Q3267825 | D88 | D 88 | [4253.html](https://uboat.net/allies/warships/ship/4253.html) | Admiralty Modified W | pennant only |
| HMS Caprice | Q18736956 | D01 | D 01 | [4286.html](https://uboat.net/allies/warships/ship/4286.html) | Admiralty Leader | pennant only |
| HMS Caradoc | Q1649710 | D60 | D 60 | [4282.html](https://uboat.net/allies/warships/ship/4282.html) | Admiralty Leader | pennant only |
| HMS Carlisle | Q4355065 | D67 | D 67 | [5452.html](https://uboat.net/allies/warships/ship/5452.html) | Admiralty Modified W | pennant only |
| HMS Carron | Q16825745 | D30; R30 | D 30 | [4252.html](https://uboat.net/allies/warships/ship/4252.html) | Admiralty V & W | pennant only |
| HMS Carysfort | Q5631803 | R25; D25 | D 25 | [4267.html](https://uboat.net/allies/warships/ship/4267.html) | Admiralty V & W | pennant only |
| HMS Cassandra | Q5631805 | D10; R62 | D 10 | [3285.html](https://uboat.net/allies/warships/ship/3285.html) | Ameer | pennant only |
| HMS Cavalier | Q5631813 | R73; D73 | D 73 | [3271.html](https://uboat.net/allies/warships/ship/3271.html) | Attacker | pennant only |
| HMS Cheviot | Q18736958 | R90; D90 | D 90 | [4284.html](https://uboat.net/allies/warships/ship/4284.html) | Admiralty Leader | pennant only |
| HMS Chevron | Q11860945 | J325; R51; D51 | J 325 | [3813.html](https://uboat.net/allies/warships/ship/3813.html) | Algerine | pennant only |
| HMS Chichester | Q5631871 | F59 | F 59 | [4431.html](https://uboat.net/allies/warships/ship/4431.html) | Tribal | pennant only |
| HMS Chieftain | Q5403322 | D36; R36 | D 36 | [4264.html](https://uboat.net/allies/warships/ship/4264.html) | Admiralty V & W | pennant only |
| HMS Childers | Q18736959 | D91; R91 | D 91 | [3266.html](https://uboat.net/allies/warships/ship/3266.html) | Attacker | pennant only |
| HMS Chivalrous | Q18750200 | D21 | D 21 | [3283.html](https://uboat.net/allies/warships/ship/3283.html) | Ameer | pennant only |
| HMS Colombo | Q4355101 | D89 | D 89 | [5453.html](https://uboat.net/allies/warships/ship/5453.html) | Admiralty Modified W | pennant only |
| HMS Concord | Q5631931 | R63; D03 | D 03 | [3286.html](https://uboat.net/allies/warships/ship/3286.html) | Ameer | pennant only |
| HMS Constance | Q5631953 | D71; C71; R71 | D 71 | [4275.html](https://uboat.net/allies/warships/ship/4275.html) | Admiralty Modified W | pennant only |
| HMS Contest | Q18762733 | D48; R12 | D 48 | [4263.html](https://uboat.net/allies/warships/ship/4263.html) | Admiralty V & W | pennant only |
| HMS Cook | Q5631961 | K638 | K 638 | [7879.html](https://uboat.net/allies/warships/ship/7879.html) | Bay | pennant only |
| HMS Cornwall | Q656920 | F99 | F 99 | [3346.html](https://uboat.net/allies/warships/ship/3346.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Creole | Q18750209 | 160; D82; R82 | D 82 | [1195.html](https://uboat.net/allies/warships/ship/1195.html) | Carlisle | pennant only |
| HMS Crossbow | Q5632020 | D96; G96 | D 96 | [4254.html](https://uboat.net/allies/warships/ship/4254.html) | Admiralty Modified W | pennant only |
| HMS Cumberland | Q1558665 | F85 | F 85 | [3362.html](https://uboat.net/allies/warships/ship/3362.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Cyclops | Q17513133 | F31 | F 31 | [4426.html](https://uboat.net/allies/warships/ship/4426.html) | Tribal | pennant only |
| HMS Dalrymple | Q5632061 | K427; A 526 | K 427 | [7878.html](https://uboat.net/allies/warships/ship/7878.html) | Bay | pennant only |
| HMS Dampier | Q5632062 | A303; K611 | K 611 | [7877.html](https://uboat.net/allies/warships/ship/7877.html) | Bay | pennant only |
| HMS Danae | Q5632070 | F47; FM 02 | F 47 | [3333.html](https://uboat.net/allies/warships/ship/3333.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Delhi | Q4346569 | D47 | D 47 / I 47 | [4269.html](https://uboat.net/allies/warships/ship/4269.html) | Admiralty V & W | pennant only |
| HMS Despatch | Q4355085 | D30 | D 30 | [4252.html](https://uboat.net/allies/warships/ship/4252.html) | Admiralty V & W | pennant only |
| HMS Devonshire | Q5632128 | D02 | D 02 | [3264.html](https://uboat.net/allies/warships/ship/3264.html) | Attacker | pennant only |
| HMS Diamond | Q5632133 | D35 | D 35 | [4271.html](https://uboat.net/allies/warships/ship/4271.html) | Admiralty V & W | pennant only |
| HMS Diomede | Q5632153 | F16 | F 16 | [3358.html](https://uboat.net/allies/warships/ship/3358.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Diomede | Q4355068 | D92 | D 92 | [4265.html](https://uboat.net/allies/warships/ship/4265.html) | Admiralty V & W | pennant only |
| HMS Dragon | Q187781 | D46 | D 46 | [4270.html](https://uboat.net/allies/warships/ship/4270.html) | Admiralty V & W | pennant only |
| HMS Duchess | Q1466686 | H64 | H 64 | [4319.html](https://uboat.net/allies/warships/ship/4319.html) | Town | pennant only |
| HMS Duncan | Q528336 | D99 | D 99 | [1207.html](https://uboat.net/allies/warships/ship/1207.html) | D | pennant only |
| HMS Dunkirk | Q5632235 | D09 | D 09 | [3277.html](https://uboat.net/allies/warships/ship/3277.html) | Ameer | pennant only |
| HMS Effingham | Q1308278 | D98 | D 98 | [3274.html](https://uboat.net/allies/warships/ship/3274.html) | Ameer | pennant only |
| HMS Emerald | Q951609 | D66 | D 66 | [5451.html](https://uboat.net/allies/warships/ship/5451.html) | Admiralty Modified W | pennant only |
| HMS Exeter | Q1235454 | D89 | D 89 | [5453.html](https://uboat.net/allies/warships/ship/5453.html) | Admiralty Modified W | pennant only |
| HMS Exmouth | Q5632355 | F84 | F 84 | [7327.html](https://uboat.net/allies/warships/ship/7327.html) | Beachy Head | pennant only |
| HMS Fame | Q16222947 | D26 | D 26 | [4268.html](https://uboat.net/allies/warships/ship/4268.html) | Admiralty V & W | pennant only |
| HMS Fearless | Q2646619 | L10 | L 10 | [5496.html](https://uboat.net/allies/warships/ship/5496.html) | Hunt (Type II) | pennant only |
| HMS Folkestone | Q5632465 | L22; U22 | L 22 | [4669.html](https://uboat.net/allies/warships/ship/4669.html) | Hunt (Type III) | pennant only |
| HMS Fowey | Q5632487 | L12; L15; U15 | L 12 | [4668.html](https://uboat.net/allies/warships/ship/4668.html) | Hunt (Type III) | pennant only |
| HMS Glamorgan | Q369640 | D19 | D 19 | [4285.html](https://uboat.net/allies/warships/ship/4285.html) | Admiralty Leader | pennant only |
| HMS Glasgow | Q1640754 | D88 | D 88 | [4253.html](https://uboat.net/allies/warships/ship/4253.html) | Admiralty Modified W | pennant only |
| HMS Grafton | Q5632605 | F51 | F 51 | [4230.html](https://uboat.net/allies/warships/ship/4230.html) | Tribal | pennant only |
| HMS Grampus | Q5632611 | N56 | N 56 | [3533.html](https://uboat.net/allies/warships/ship/3533.html) | U | pennant only |
| HMS Guillemot | Q97366368 | L89 | L 89 | [4688.html](https://uboat.net/allies/warships/ship/4688.html) | Hunt (Type III) | pennant only |
| HMS Halsted | Q11713183 | K556 | K 556 | [5662.html](https://uboat.net/allies/warships/ship/5662.html) | Captain | pennant only |
| HMS Hardy | Q5632694 | F54 | F 54 | [3350.html](https://uboat.net/allies/warships/ship/3350.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Hardy | Q16224223 | H88 | H 88 | [4249.html](https://uboat.net/allies/warships/ship/4249.html) | Admiralty V & W | pennant only |
| HMS Hastings | Q5632715 | L27; U27 | L 27 | [4681.html](https://uboat.net/allies/warships/ship/4681.html) | Hunt (Type III) | pennant only |
| HMS Havelock | Q1564795 | H88 | H 88 | [4249.html](https://uboat.net/allies/warships/ship/4249.html) | Admiralty V & W | pennant only |
| HMS Hawkins | Q3487841 | D86 | D 86 | [4244.html](https://uboat.net/allies/warships/ship/4244.html) | Admiralty S | pennant only |
| HMS Hermes | Q2044455 | R12; R22; 61 | 61 | [4020.html](https://uboat.net/allies/warships/ship/4020.html) | Dido | pennant only |
| HMS Hermes | Q596282 | 95 | 95 | [4025.html](https://uboat.net/allies/warships/ship/4025.html) | Bellona | pennant only |
| HMS Icarus | Q627876 | D03 | D 03 | [3286.html](https://uboat.net/allies/warships/ship/3286.html) | Ameer | pennant only |
| HMS Ilex | Q383857 | D61 | D 61 | [1196.html](https://uboat.net/allies/warships/ship/1196.html) | Caledon | pennant only |
| HMS Imperial | Q624018 | D09; I09 | D 09 | [3277.html](https://uboat.net/allies/warships/ship/3277.html) | Ameer | pennant only |
| HMS Inglefield | Q3022185 | D02 | D 02 | [3264.html](https://uboat.net/allies/warships/ship/3264.html) | Attacker | pennant only |
| HMS Intrepid | Q1472796 | D10 | D 10 | [3285.html](https://uboat.net/allies/warships/ship/3285.html) | Ameer | pennant only |
| HMS Isis | Q1564931 | D87; I87 | D 87 | [1194.html](https://uboat.net/allies/warships/ship/1194.html) | Carlisle | pennant only |
| HMS Jaguar | Q5632915 | F37 | F 37 | [3373.html](https://uboat.net/allies/warships/ship/3373.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Jaguar | Q1550356 | F34 | F 34 | [3354.html](https://uboat.net/allies/warships/ship/3354.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Janus | Q1550379 | F53 | F 53 | [3344.html](https://uboat.net/allies/warships/ship/3344.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Javelin | Q1131410 | F61 | F 61 | [3365.html](https://uboat.net/allies/warships/ship/3365.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Juno | Q1564957 | F46 | F 46 | [7321.html](https://uboat.net/allies/warships/ship/7321.html) | Beachy Head | pennant only |
| HMS Jupiter | Q5632947 | F60 | F 60 | [13691.html](https://uboat.net/allies/warships/ship/13691.html) | No specific class (Armed Yacht) | pennant only |
| HMS Jupiter | Q1564961 | F85 | F 85 | [3362.html](https://uboat.net/allies/warships/ship/3362.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Jutland | Q5632954 | D62 | D 62 | [4699.html](https://uboat.net/allies/warships/ship/4699.html) | Admiralty Modified W | pennant only |
| HMS Kandahar | Q1550343 | F28 | F 28 | [3339.html](https://uboat.net/allies/warships/ship/3339.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Kashmir | Q1126589 | F12 | F 12 | [3337.html](https://uboat.net/allies/warships/ship/3337.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Kelvin | Q1564971 | F37 | F 37 | [3373.html](https://uboat.net/allies/warships/ship/3373.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Kent | Q5632983 | D12 | D 12 | [3270.html](https://uboat.net/allies/warships/ship/3270.html) | Attacker | pennant only |
| HMS Keppel | Q5632984 | F85 | F 85 | [3362.html](https://uboat.net/allies/warships/ship/3362.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Khartoum | Q1564984 | G45; F45 | F 45 | [3324.html](https://uboat.net/allies/warships/ship/3324.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Kingfisher | Q5632994 | L70 | L 70 | [4649.html](https://uboat.net/allies/warships/ship/4649.html) | Hunt (Type II) | pennant only |
| HMS Kipling | Q179834 | F91 | F 91 | [3351.html](https://uboat.net/allies/warships/ship/3351.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Kittiwake | Q87991647 | L30 | L 30 | [4638.html](https://uboat.net/allies/warships/ship/4638.html) | Hunt (Type II) | pennant only |
| HMS Liverpool | Q3377525 | D92 | D 92 | [4265.html](https://uboat.net/allies/warships/ship/4265.html) | Admiralty V & W | pennant only |
| HMS Llandaff | Q5633155 | F61 | F 61 | [3365.html](https://uboat.net/allies/warships/ship/3365.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Lofoten | Q5633178 | K07 | K 07 | [4749.html](https://uboat.net/allies/warships/ship/4749.html) | Flower | pennant only |
| HMS Matapan | Q5633321 | D43 | D 43 | [4251.html](https://uboat.net/allies/warships/ship/4251.html) | Admiralty V & W | pennant only |
| HMS Medway | Q4040154 | 25; F25 | F 25 | [3345.html](https://uboat.net/allies/warships/ship/3345.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Minerva | Q5633400 | F45 | F 45 | [3324.html](https://uboat.net/allies/warships/ship/3324.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Murray | Q5633453 | F91 | F 91 | [3351.html](https://uboat.net/allies/warships/ship/3351.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Narwhal | Q5633483 | N45 | N 45 | [3504.html](https://uboat.net/allies/warships/ship/3504.html) | T | pennant only |
| HMS Newcastle | Q3377502 | D87 | D 87 | [1194.html](https://uboat.net/allies/warships/ship/1194.html) | Carlisle | pennant only |
| HMS Norfolk | Q5490929 | D21 | D 21 | [3283.html](https://uboat.net/allies/warships/ship/3283.html) | Ameer | pennant only |
| HMS Nottingham | Q3009021 | D91 | D 91 | [3266.html](https://uboat.net/allies/warships/ship/3266.html) | Attacker | pennant only |
| HMS Ocean | Q1201247 | L12; A140 | L 12 | [4668.html](https://uboat.net/allies/warships/ship/4668.html) | Hunt (Type III) | pennant only |
| HMS Owen | Q5633641 | K640 | K 640 | [7880.html](https://uboat.net/allies/warships/ship/7880.html) | Bay | pennant only |
| HMS P222 | Q1565159 | P222 | P 222 | [3440.html](https://uboat.net/allies/warships/ship/3440.html) | S | pennant only |
| HMS Palliser | Q5633675 | F94 | F 94 | [3330.html](https://uboat.net/allies/warships/ship/3330.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Pelican | Q20203107 | L86 | L 86 | [4693.html](https://uboat.net/allies/warships/ship/4693.html) | Hunt (Type III) | pennant only |
| HMS Pellew | Q5633718 | F62 | F 62 | [7303.html](https://uboat.net/allies/warships/ship/7303.html) | Moray Firth | pennant only |
| HMS Petard | Q493389 | F56; F26; G56 | F 26 | [4432.html](https://uboat.net/allies/warships/ship/4432.html) | Tribal | pennant only |
| HMS Puffin | Q5633915 | L52 | L 52 | [4645.html](https://uboat.net/allies/warships/ship/4645.html) | Hunt (Type II) | pennant only |
| HMS Relentless | Q5634024 | H85; F185 | F 185 | [7304.html](https://uboat.net/allies/warships/ship/7304.html) | Moray Firth | pennant only |
| HMS Roberts | Q2700149 | F40 | F 40 | [3326.html](https://uboat.net/allies/warships/ship/3326.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Russell | Q5634152 | F97 | F 97 | [3343.html](https://uboat.net/allies/warships/ship/3343.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Sandwich | Q11861028 | L12 | L 12 | [4668.html](https://uboat.net/allies/warships/ship/4668.html) | Hunt (Type III) | pennant only |
| HMS Scarborough | Q4351370 | U22; L25 | L 25 | [4629.html](https://uboat.net/allies/warships/ship/4629.html) | Hunt (Type I) | pennant only |
| HMS Scorpion | Q5634253 | D64 | D 64 | [4272.html](https://uboat.net/allies/warships/ship/4272.html) | Admiralty Modified W | pennant only |
| HMS Seal | Q545534 | N37 | N 37 | [3501.html](https://uboat.net/allies/warships/ship/3501.html) | T | pennant only |
| HMS Shearwater | Q5634313 | L39; K39 | L 39 | [4689.html](https://uboat.net/allies/warships/ship/4689.html) | Hunt (Type III) | pennant only |
| HMS Sheffield | Q4352656 | F96 | F 96 | [7330.html](https://uboat.net/allies/warships/ship/7330.html) | Beachy Head | pennant only |
| HMS Sheffield | Q547824 | D80 | D 80 | [3267.html](https://uboat.net/allies/warships/ship/3267.html) | Attacker | pennant only |
| HMS Sheldrake | Q88213626 | L06 | L 06 | [4632.html](https://uboat.net/allies/warships/ship/4632.html) | Hunt (Type II) | pennant only |
| HMS Shoreham | Q11308104 | L32 | L 32 | [4670.html](https://uboat.net/allies/warships/ship/4670.html) | Hunt (Type III) | pennant only |
| HMS Sir Galahad | Q5634336 | T226; D37 | D 37 | [4701.html](https://uboat.net/allies/warships/ship/4701.html) | Admiralty V & W | pennant only |
| HMS Stork | Q5634483 | L81; U81 | L 81 | [4675.html](https://uboat.net/allies/warships/ship/4675.html) | Hunt (Type III) | pennant only |
| HMS Thetis | Q1514366 | N25 | N 25 | [3485.html](https://uboat.net/allies/warships/ship/3485.html) | T | pennant only |
| HMS Torquay | Q5634661 | F43 | F 43 | [4229.html](https://uboat.net/allies/warships/ship/4229.html) | Tribal | pennant only |
| HMS Tower | Q5634666 | F24 | F 24 | [4425.html](https://uboat.net/allies/warships/ship/4425.html) | Tribal | pennant only |
| HMS Tyrian | Q5634725 | F67; R6; R67 | F 67 | [4196.html](https://uboat.net/allies/warships/ship/4196.html) | Tribal | pennant only |
| HMS Ulysses | Q261460 | R69; F17 | F 17 | [3334.html](https://uboat.net/allies/warships/ship/3334.html) | No specific class (Armed Merchant Cruiser) | pennant only |
| HMS Valkyrie | Q5398667 | D61 | D 61 | [1196.html](https://uboat.net/allies/warships/ship/1196.html) | Caledon | pennant only |
| HMS Vectis | Q11510435 | D51 | D 51 | [3273.html](https://uboat.net/allies/warships/ship/3273.html) | Ameer | pennant only |
| HMS Venturous | Q16222766 | F21; D87 | F 21 | [4433.html](https://uboat.net/allies/warships/ship/4433.html) | Tribal | pennant only |
| HMS Walrus | Q16222784 | D24 | D 24 | [3262.html](https://uboat.net/allies/warships/ship/3262.html) | Attacker | pennant only |
| HMS Whitby | Q5634951 | F36 | F 36 | [4427.html](https://uboat.net/allies/warships/ship/4427.html) | Tribal | pennant only |
| HMS Widgeon | Q88215110 | L62 | L 62 | [4646.html](https://uboat.net/allies/warships/ship/4646.html) | Hunt (Type II) | pennant only |
| HMS York | Q2357717 | D98 | D 98 | [3274.html](https://uboat.net/allies/warships/ship/3274.html) | Ameer | pennant only |
| HMS Zambesi | Q18713133 | D66; R66 | D 66 | [5451.html](https://uboat.net/allies/warships/ship/5451.html) | Admiralty Modified W | pennant only |
| HMS Zodiac | Q11513882 | D54 | D 54 | [5457.html](https://uboat.net/allies/warships/ship/5457.html) | Admiralty V & W | pennant only |
| HMSAS Protea | Q19933970 | K51 | K 51 | [5547.html](https://uboat.net/allies/warships/ship/5547.html) | Flower | pennant only |
| HMT Cambridgeshire | Q5635060 | FY142 | FY 142 | [6320.html](https://uboat.net/allies/warships/ship/6320.html) | No specific class (ASW Trawler) | pennant only |
| HMT Haarlem | Q5635068 | FY306 | FY 306 | [6348.html](https://uboat.net/allies/warships/ship/6348.html) | No specific class (ASW Trawler) | pennant only |
| HMT Lord Hailsham | Q5635070 | FY109 | FY 109 | [6405.html](https://uboat.net/allies/warships/ship/6405.html) | No specific class (ASW Trawler) | pennant only |
| HMT Vizalma | Q5635075 | FY286 | FY 286 | [6498.html](https://uboat.net/allies/warships/ship/6498.html) | No specific class (ASW Trawler) | pennant only |
| La Combattante | Q3609397 | L19 | L 19 | [4682.html](https://uboat.net/allies/warships/ship/4682.html) | Hunt (Type III) | pennant only |
| ORP Krakowiak | Q1460227 | L115 | L 115 | [7810.html](https://uboat.net/allies/warships/ship/7810.html) | Hunt (Type II) | pennant only |
| ORP Kujawiak | Q1777793 | L72 | L 72 | [7811.html](https://uboat.net/allies/warships/ship/7811.html) | Hunt (Type II) | pennant only |
| ORP Ślązak | Q4353666 | L26 | L 26 | [4635.html](https://uboat.net/allies/warships/ship/4635.html) | Hunt (Type II) | pennant only |
| PNS Zulfiqar | Q7119888 | K265 | K 265 | [108.html](https://uboat.net/allies/warships/ship/108.html) | River | pennant only |
| UBS Mayu | Q7863884 | K266 | K 266 | [112.html](https://uboat.net/allies/warships/ship/112.html) | River | pennant only |
| USS Aaron Ward | Q3374362 | I23; DD-132 | I 23 | [4293.html](https://uboat.net/allies/warships/ship/4293.html) | Town | pennant only |
| USS Abbot | Q4355334 | I21; DD-184 | I 21 | [4306.html](https://uboat.net/allies/warships/ship/4306.html) | Town | pennant only |
| USS Aulick | Q11669369 | DD-258; H82 | H 82 | [4232.html](https://uboat.net/allies/warships/ship/4232.html) | Town | pennant only |
| USS Bailey | Q7867547 | G71; DD-269 | G 71 | [4330.html](https://uboat.net/allies/warships/ship/4330.html) | Town | pennant only |
| USS Branch | Q7867826 | H64; DD-197 | H 64 | [4319.html](https://uboat.net/allies/warships/ship/4319.html) | Town | pennant only |
| USS Charger | Q648964 | D27; CVE-30 | D 27 | [4266.html](https://uboat.net/allies/warships/ship/4266.html) | Admiralty V & W | pennant only |
| USS Claxton | Q4552389 | DD-140; I52 | I 52 | [4301.html](https://uboat.net/allies/warships/ship/4301.html) | Town | pennant only |
| USS Courage | Q5632737 | PG-70; K15 | K 15 | [4801.html](https://uboat.net/allies/warships/ship/4801.html) | Flower | pennant only |
| USS Cowell | Q4052203 | I08; DD-167 | I 08 | [4305.html](https://uboat.net/allies/warships/ship/4305.html) | Town | pennant only |
| USS Craven | Q3544541 | G68; DD-70 | G 68 | [4288.html](https://uboat.net/allies/warships/ship/4288.html) | Town | pennant only |
| USS Crowninshield | Q2336226 | DD-134; I35 | I 35 | [4173.html](https://uboat.net/allies/warships/ship/4173.html) | Town | pennant only |
| USS Edwards | Q7869066 | H96; DD-265 | H 96 | [4324.html](https://uboat.net/allies/warships/ship/4324.html) | Town | pennant only |
| USS Fairfax | Q4052215 | DD-93; G88 | G 88 | [4300.html](https://uboat.net/allies/warships/ship/4300.html) | Town | pennant only |
| USS Foote | Q4552152 | I07; DD-169 | I 07 | [4314.html](https://uboat.net/allies/warships/ship/4314.html) | Town | pennant only |
| USS Hale | Q4501988 | DD-133; I20 | I 20 | [4292.html](https://uboat.net/allies/warships/ship/4292.html) | Town | pennant only |
| USS Herndon | Q7870143 | I45; DD-198 | I 45 | [4327.html](https://uboat.net/allies/warships/ship/4327.html) | Town | pennant only |
| USS Hopewell | Q3377463 | DD–181; I17 | I 17 | [5888.html](https://uboat.net/allies/warships/ship/5888.html) | Town | pennant only |
| USS Hunt | Q7870295 | H90; DD-194; CG-18 | H 90 | [4322.html](https://uboat.net/allies/warships/ship/4322.html) | Town | pennant only |
| USS Laub | Q11669505 | H94; DD-263 | H 94 | [4323.html](https://uboat.net/allies/warships/ship/4323.html) | Town | pennant only |
| USS Maddox | Q4052245 | DD-168; I40 | I 40 | [4308.html](https://uboat.net/allies/warships/ship/4308.html) | Town | pennant only |
| USS Mason | Q6960357 | H81; DD-191 | H 81 | [4321.html](https://uboat.net/allies/warships/ship/4321.html) | Town | pennant only |
| USS McCalla | Q7871636 | I73; DD-253 | I 73 | [4336.html](https://uboat.net/allies/warships/ship/4336.html) | Town | pennant only |
| USS McLanahan | Q7871667 | H72; DD-264 | H 72 | [4320.html](https://uboat.net/allies/warships/ship/4320.html) | Town | pennant only |
| USS Meade | Q7871676 | DD-274; G60 | G 60 | [4329.html](https://uboat.net/allies/warships/ship/4329.html) | Town | pennant only |
| USS Rodgers | Q7873536 | I80; DD-294 | I 80 | [4335.html](https://uboat.net/allies/warships/ship/4335.html) | Town | pennant only |
| USS Shubrick | Q7874128 | G79; DD-268 | G 79 | [4331.html](https://uboat.net/allies/warships/ship/4331.html) | Town | pennant only |
| USS Stockton | Q4301106 | DD-73; G57 | G 57 | [4290.html](https://uboat.net/allies/warships/ship/4290.html) | Town | pennant only |
| USS Swasey | Q7874526 | G58; DD-273 | G 58 | [4332.html](https://uboat.net/allies/warships/ship/4332.html) | Town | pennant only |
| USS Tillman | Q4501961 | DD-135; I95 | I 95 | [4302.html](https://uboat.net/allies/warships/ship/4302.html) | Town | pennant only |
| USS Welborn C. Wood | Q7875392 | DD-195; I28 | I 28 | [4326.html](https://uboat.net/allies/warships/ship/4326.html) | Town | pennant only |
| USS Welles | Q7875397 | DD-257; I05 | I 05 | [4325.html](https://uboat.net/allies/warships/ship/4325.html) | Town | pennant only |
| USS Wickes | Q4358483 | DD-75; G95 | G 95 | [4299.html](https://uboat.net/allies/warships/ship/4299.html) | Town | pennant only |
| USS Yarnall | Q3360031 | G42; DD-143 | G 42 | [5894.html](https://uboat.net/allies/warships/ship/5894.html) | Town | pennant only |

## C. uboat.net pennant differs (128)

| Ship | Wikidata item | Pennant on Wikidata | uboat.net pennant | uboat.net page | Class | Match basis |
|---|---|---|---|---|---|---|
| HMAS Anzac | Q5630243 | G70; F61; G90; G60; G50 | P 431 | [3628.html](https://uboat.net/allies/warships/ship/3628.html) | A | item or name |
| HMAS Labuan | Q5630415 | LST-3501 | K 584 | [282.html](https://uboat.net/allies/warships/ship/282.html) | Colony | item or name |
| HMAS Vampire | Q834608 | I68 | P 72 | [3580.html](https://uboat.net/allies/warships/ship/3580.html) | V | item or name |
| HMAS Waterhen | Q1337179 | G28; D22; I22 | U 05 | [3949.html](https://uboat.net/allies/warships/ship/3949.html) | Modified Black Swan | item or name |
| HMCS Fort York | Q10335143 | J19; F 470; A 527 | J 119 | [3202.html](https://uboat.net/allies/warships/ship/3202.html) | Bangor | item or name |
| HMS Acasta | Q1031995 | H09 | P 452 | [3602.html](https://uboat.net/allies/warships/ship/3602.html) | A | item or name |
| HMS Acasta | Q11860909 | W1 | P 452 | [3602.html](https://uboat.net/allies/warships/ship/3602.html) | A | item or name |
| HMS Achates | Q1564219 | H12 | P 433 | [3604.html](https://uboat.net/allies/warships/ship/3604.html) | A | item or name |
| HMS Acheron | Q970599 | H45 | P 411 | [3605.html](https://uboat.net/allies/warships/ship/3605.html) | A | item or name |
| HMS Affleck | Q5631224 | DE 71; K462 | K 362 | [5885.html](https://uboat.net/allies/warships/ship/5885.html) | Captain | item or name |
| HMS Alacrity | Q4352868 | F174 | U 60 | [3925.html](https://uboat.net/allies/warships/ship/3925.html) | Modified Black Swan | item or name |
| HMS Amethyst | Q2702749 | F116 | T 12 | [6295.html](https://uboat.net/allies/warships/ship/6295.html) | No specific class (ASW Trawler) | item or name |
| HMS Ardent | Q464078 | F184 | P 437 | [3632.html](https://uboat.net/allies/warships/ship/3632.html) | A | item or name |
| HMS Ardent | Q1285139 | H41 | P 437 | [3632.html](https://uboat.net/allies/warships/ship/3632.html) | A | item or name |
| HMS Argonaut | Q1564327 | F56 | 61 | [4020.html](https://uboat.net/allies/warships/ship/4020.html) | Dido | item or name |
| HMS Armada | Q5413663 | D14 | R 14 | [4571.html](https://uboat.net/allies/warships/ship/4571.html) | Battle | item or name |
| HMS Ashanti | Q5631427 | F117 | F 51 | [4230.html](https://uboat.net/allies/warships/ship/4230.html) | Tribal | item or name |
| HMS Avenger | Q2273238 | F185; D185 | D 14 | [3247.html](https://uboat.net/allies/warships/ship/3247.html) | Avenger / Charger | item or name |
| HMS Avon | Q5631471 | F332 | K 97 | [138.html](https://uboat.net/allies/warships/ship/138.html) | River | item or name |
| HMS Barfleur | Q5631502 | D80 | R 80 | [4572.html](https://uboat.net/allies/warships/ship/4572.html) | Battle | item or name |
| HMS Blackpool | Q5631587 | F77 | J 27 | [3167.html](https://uboat.net/allies/warships/ship/3167.html) | Bangor | item or name |
| HMS Blackwood | Q5631590 | F78 | K 313 | [5483.html](https://uboat.net/allies/warships/ship/5483.html) | Captain | item or name |
| HMS Bonaventure | Q5631623 | F139 | 31 | [4015.html](https://uboat.net/allies/warships/ship/4015.html) | Dido | item or name |
| HMS Brave | Q5631660 | F94 | J 305 | [3752.html](https://uboat.net/allies/warships/ship/3752.html) | Algerine | item or name |
| HMS Brighton | Q5631674 | F106 | I 08 | [4305.html](https://uboat.net/allies/warships/ship/4305.html) | Town | item or name |
| HMS Cadiz | Q11659877 | D79 | R 09 | [4573.html](https://uboat.net/allies/warships/ship/4573.html) | Battle | item or name |
| HMS Campbeltown | Q2887653 | F86 | I 42 | [4291.html](https://uboat.net/allies/warships/ship/4291.html) | Town | item or name |
| HMS Camperdown | Q5631771 | D32 | R 32 | [4574.html](https://uboat.net/allies/warships/ship/4574.html) | Battle | item or name |
| HMS Carnarvon Bay | Q5631788 | K630 | K 636 | [271.html](https://uboat.net/allies/warships/ship/271.html) | Bay | item or name |
| HMS Charybdis | Q5631850 | F75 | 88 | [4017.html](https://uboat.net/allies/warships/ship/4017.html) | Dido | item or name |
| HMS Cheerful | Q5631855 | D49 | J 388 | [3755.html](https://uboat.net/allies/warships/ship/3755.html) | Algerine | item or name |
| HMS Churchill | Q3296205 | S46 | I 45 | [4327.html](https://uboat.net/allies/warships/ship/4327.html) | Town | item or name |
| HMS Cleopatra | Q5631901 | F28 | 33 | [4018.html](https://uboat.net/allies/warships/ship/4018.html) | Dido | item or name |
| HMS Conqueror | Q1542168 | S48 | FY 006 / F 33 | [13670.html](https://uboat.net/allies/warships/ship/13670.html) | No specific class (Armed Yacht) | item or name |
| HMS Cossack | Q5631984 | R57 | F 03 | [4423.html](https://uboat.net/allies/warships/ship/4423.html) | Tribal | item or name |
| HMS Coventry | Q2143484 | D118 | D 43 | [1198.html](https://uboat.net/allies/warships/ship/1198.html) | Ceres | item or name |
| HMS Cygnet | Q1564180 | H83 | U 38 | [3929.html](https://uboat.net/allies/warships/ship/3929.html) | Modified Black Swan | item or name |
| HMS Dido | Q5632149 | F104 | 37 | [4010.html](https://uboat.net/allies/warships/ship/4010.html) | Dido | item or name |
| HMS Eastbourne | Q5632249 | F73 | J 127 | [3183.html](https://uboat.net/allies/warships/ship/3183.html) | Bangor | item or name |
| HMS Edinburgh | Q119617 | D97 | 16 | [1237.html](https://uboat.net/allies/warships/ship/1237.html) | Belfast | item or name |
| HMS Eskimo | Q5632320 | F119 | F 75 | [4430.html](https://uboat.net/allies/warships/ship/4430.html) | Tribal | item or name |
| HMS Euryalus | Q5632347 | F15 | 42 | [4011.html](https://uboat.net/allies/warships/ship/4011.html) | Dido | item or name |
| HMS Finisterre | Q5491631 | D55 | R 55 | [4575.html](https://uboat.net/allies/warships/ship/4575.html) | Battle | item or name |
| HMS Gabbard | Q5632527 | D47 | R 47 | [4576.html](https://uboat.net/allies/warships/ship/4576.html) | Battle | item or name |
| HMS Galatea | Q5632541 | F18 | 71 | [4006.html](https://uboat.net/allies/warships/ship/4006.html) | Arethusa | item or name |
| HMS Gladiolus | Q65233672 | T50; T38 | K 34 | [4761.html](https://uboat.net/allies/warships/ship/4761.html) | Flower | item or name |
| HMS Gloucester | Q930140 | D96 | 62 | [1233.html](https://uboat.net/allies/warships/ship/1233.html) | Gloucester | item or name |
| HMS Gravelines | Q5632620 | D24 | R 24 | [4577.html](https://uboat.net/allies/warships/ship/4577.html) | Battle | item or name |
| HMS Gurkha | Q5632656 | F122 | F 20 | [4424.html](https://uboat.net/allies/warships/ship/4424.html) | Tribal | item or name |
| HMS Gurkha | Q13581185 | G63 | F 20 | [4424.html](https://uboat.net/allies/warships/ship/4424.html) | Tribal | item or name |
| HMS Hampshire | Q5632685 | D06 | FY 173 | [6350.html](https://uboat.net/allies/warships/ship/6350.html) | No specific class (ASW Trawler) | item or name |
| HMS Hecla | Q5632748 | A133 | F 175 | [7299.html](https://uboat.net/allies/warships/ship/7299.html) | Assistance | item or name |
| HMS Hermione | Q5632763 | F58 | 74 | [4016.html](https://uboat.net/allies/warships/ship/4016.html) | Dido | item or name |
| HMS Hogue | Q5632803 | D74 | R 74 | [4578.html](https://uboat.net/allies/warships/ship/4578.html) | Battle | item or name |
| HMS Hunter | Q1564846 | H35 | D 80 | [3267.html](https://uboat.net/allies/warships/ship/3267.html) | Attacker | item or name |
| HMS Hydra | Q4262090 | 932; A144 | J 275 | [3790.html](https://uboat.net/allies/warships/ship/3790.html) | Algerine | item or name |
| HMS Inglis | Q5632881 | K566 | K 570 | [5478.html](https://uboat.net/allies/warships/ship/5478.html) | Captain | item or name |
| HMS Jonquil | Q65233678 | M-46; T-20; T-48 | K 68 | [4778.html](https://uboat.net/allies/warships/ship/4778.html) | Flower | item or name |
| HMS Lapwing | Q84957577 | U82 | U 62 | [3933.html](https://uboat.net/allies/warships/ship/3933.html) | Modified Black Swan | item or name |
| HMS Lincoln | Q5633135 | F99 | G 42 | [5894.html](https://uboat.net/allies/warships/ship/5894.html) | Town | item or name |
| HMS Londonderry | Q5633184 | F108 | L 76 / U 76 | [3898.html](https://uboat.net/allies/warships/ship/3898.html) | Grimsby | item or name |
| HMS Lowestoft | Q5633199 | F103; S48 | L 59 / U 59 | [3895.html](https://uboat.net/allies/warships/ship/3895.html) | Grimsby | item or name |
| HMS Malcolm | Q5633272 | F88 | D 19 | [4285.html](https://uboat.net/allies/warships/ship/4285.html) | Admiralty Leader | item or name |
| HMS Manchester | Q4352885 | D95 | 15 | [1234.html](https://uboat.net/allies/warships/ship/1234.html) | Gloucester | item or name |
| HMS Mauritius | Q2627556 | C80 | 80 | [4028.html](https://uboat.net/allies/warships/ship/4028.html) | Fiji | item or name |
| HMS Mohawk | Q5633415 | F125 | F 31 | [4426.html](https://uboat.net/allies/warships/ship/4426.html) | Tribal | item or name |
| HMS Naiad | Q5633474 | F39 | 93 | [4012.html](https://uboat.net/allies/warships/ship/4012.html) | Dido | item or name |
| HMS Nigeria | Q2608867 | C60 | 60 | [4029.html](https://uboat.net/allies/warships/ship/4029.html) | Fiji | item or name |
| HMS Nonpareil | Q1565125 | G16 | J 459 | [3843.html](https://uboat.net/allies/warships/ship/3843.html) | Algerine | item or name |
| HMS Nubian | Q5633549 | F131 | F 36 | [4427.html](https://uboat.net/allies/warships/ship/4427.html) | Tribal | item or name |
| HMS Odin | Q5633568 | N84 | J 460 | [3846.html](https://uboat.net/allies/warships/ship/3846.html) | Algerine | item or name |
| HMS Odin | Q5633571 | S10 | J 460 | [3846.html](https://uboat.net/allies/warships/ship/3846.html) | Algerine | item or name |
| HMS Onyx | Q5633588 | S21 | J 221 | [3768.html](https://uboat.net/allies/warships/ship/3768.html) | Algerine | item or name |
| HMS Opossum | Q5486520 | S19 | U 33 | [3941.html](https://uboat.net/allies/warships/ship/3941.html) | Modified Black Swan | item or name |
| HMS Oracle | Q5633597 | S16 | FY 020 | [13661.html](https://uboat.net/allies/warships/ship/13661.html) | No specific class (Armed Yacht) | item or name |
| HMS Orpheus | Q5633624 | S11 | FY 1780 | [7093.html](https://uboat.net/allies/warships/ship/7093.html) | No specific class (MS Trawler) | item or name |
| HMS Penelope | Q1565178 | F127 | 97 | [4007.html](https://uboat.net/allies/warships/ship/4007.html) | Arethusa | item or name |
| HMS Phoebe | Q5633770 | F42 | 43 | [4013.html](https://uboat.net/allies/warships/ship/4013.html) | Dido | item or name |
| HMS Regulus | Q5634014 | N88 | J 327 | [3826.html](https://uboat.net/allies/warships/ship/3826.html) | Algerine | item or name |
| HMS Rhyl | Q5634047 | F129 | J 36 | [3188.html](https://uboat.net/allies/warships/ship/3188.html) | Bangor | item or name |
| HMS Rifleman | Q5634057 | H82 | J 299 | [3775.html](https://uboat.net/allies/warships/ship/3775.html) | Algerine | item or name |
| HMS Rothesay | Q5634107 | F107 | J 19 | [3226.html](https://uboat.net/allies/warships/ship/3226.html) | Bangor | item or name |
| HMS Saintes | Q5478533 | D84 | R 84 | [4582.html](https://uboat.net/allies/warships/ship/4582.html) | Battle | item or name |
| HMS Salisbury | Q5634178 | F32 | I 52 | [4301.html](https://uboat.net/allies/warships/ship/4301.html) | Town | item or name |
| HMS Sceptre | Q5634242 | S104 | P 215 | [3434.html](https://uboat.net/allies/warships/ship/3434.html) | S | item or name |
| HMS Scylla | Q5634261 | F71 | 98 | [4019.html](https://uboat.net/allies/warships/ship/4019.html) | Dido | item or name |
| HMS Seahorse | Q1221692 | 98 | 98 S | [3420.html](https://uboat.net/allies/warships/ship/3420.html) | S | item or name |
| HMS Sealion | Q5634273 | S07 | N 72 | [3422.html](https://uboat.net/allies/warships/ship/3422.html) | S | item or name |
| HMS Sirius | Q5394427 | F40 | 82 | [4014.html](https://uboat.net/allies/warships/ship/4014.html) | Dido | item or name |
| HMS Sluys | Q5634356 | D60 | R 60 | [4583.html](https://uboat.net/allies/warships/ship/4583.html) | Battle | item or name |
| HMS Solebay | Q5634372 | D70 | R 70 | [4584.html](https://uboat.net/allies/warships/ship/4584.html) | Battle | item or name |
| HMS Southampton | Q659894 | C83 | 83 | [1235.html](https://uboat.net/allies/warships/ship/1235.html) | Southampton | item or name |
| HMS Southampton | Q1565383 | D90 | 83 | [1235.html](https://uboat.net/allies/warships/ship/1235.html) | Southampton | item or name |
| HMS Spartan | Q4352269 | S105 | 95 | [4025.html](https://uboat.net/allies/warships/ship/4025.html) | Bellona | item or name |
| HMS Splendid | Q4352296 | S106 | P 228 | [3446.html](https://uboat.net/allies/warships/ship/3446.html) | S | item or name |
| HMS St. James | Q5634422 | D65 | R 65 | [4580.html](https://uboat.net/allies/warships/ship/4580.html) | Battle | item or name |
| HMS St. Kitts | Q5634425 | D18 | R 18 | [4581.html](https://uboat.net/allies/warships/ship/4581.html) | Battle | item or name |
| HMS Stalker | Q5634458 | L3515 | D 91 | [3266.html](https://uboat.net/allies/warships/ship/3266.html) | Attacker | item or name |
| HMS Strongbow | Q18330979 | N5 | P 235 | [3452.html](https://uboat.net/allies/warships/ship/3452.html) | S | item or name |
| HMS Sturgeon | Q1565436 | 73S | N 73 | [3418.html](https://uboat.net/allies/warships/ship/3418.html) | S | item or name |
| HMS Swordfish | Q1565469 | 61S | N 61 | [3419.html](https://uboat.net/allies/warships/ship/3419.html) | S | item or name |
| HMS Tactician | Q108864802 | G54 | P 314 | [3507.html](https://uboat.net/allies/warships/ship/3507.html) | T | item or name |
| HMS Talent | Q3022584 | S92 | P 322 | [3376.html](https://uboat.net/allies/warships/ship/3376.html) | T | item or name |
| HMS Tartar | Q5634574 | F133; 333 | F 43 | [4229.html](https://uboat.net/allies/warships/ship/4229.html) | Tribal | item or name |
| HMS Tenby | Q5634591 | F65 | J 34 | [3229.html](https://uboat.net/allies/warships/ship/3229.html) | Bangor | item or name |
| HMS Thane | Q5634618 | D48 | D 83 | [3288.html](https://uboat.net/allies/warships/ship/3288.html) | Ameer | item or name |
| HMS Tireless | Q1327349 | S88 | P 327 | [3511.html](https://uboat.net/allies/warships/ship/3511.html) | T | item or name |
| HMS Torbay | Q3024654 | S90 | N 79 | [3498.html](https://uboat.net/allies/warships/ship/3498.html) | T | item or name |
| HMS Trafalgar | Q5634675 | D77 | R 77 | [4585.html](https://uboat.net/allies/warships/ship/4585.html) | Battle | item or name |
| HMS Trafalgar | Q842541 | S107 | R 77 | [4585.html](https://uboat.net/allies/warships/ship/4585.html) | Battle | item or name |
| HMS Trenchant | Q543117 | S91 | P 331 | [3525.html](https://uboat.net/allies/warships/ship/3525.html) | T | item or name |
| HMS Turbulent | Q3060988 | S87 | N 98 | [3505.html](https://uboat.net/allies/warships/ship/3505.html) | T | item or name |
| HMS Undaunted | Q3820182 | R53; D25 | N 55 | [4222.html](https://uboat.net/allies/warships/ship/4222.html) | U | item or name |
| HMS Undine | Q5634745 | F141; R42 | N 48 | [3384.html](https://uboat.net/allies/warships/ship/3384.html) | U | item or name |
| HMS Upholder | Q1748965 | P37 | N 99 | [3535.html](https://uboat.net/allies/warships/ship/3535.html) | U | item or name |
| HMS Urchin | Q5634781 | R99; D28 | N 97 | [3537.html](https://uboat.net/allies/warships/ship/3537.html) | U | item or name |
| HMS Vehement | Q5493041 | H2 | P 25 | [3583.html](https://uboat.net/allies/warships/ship/3583.html) | V | item or name |
| HMS Venetia | Q16222774 | W1 | D 53 | [4247.html](https://uboat.net/allies/warships/ship/4247.html) | Admiralty V & W | item or name |
| HMS Veronica | Q5634829 | T67 | K 37 | [4812.html](https://uboat.net/allies/warships/ship/4812.html) | Flower | item or name |
| HMS Vigo | Q279291 | D31 | R 31 | [4586.html](https://uboat.net/allies/warships/ship/4586.html) | Battle | item or name |
| HMS Wakeful | Q5634896 | M01; R00 | H 88 | [4249.html](https://uboat.net/allies/warships/ship/4249.html) | Admiralty V & W | item or name |
| HMS Wessex | Q371534 | R78 | D 43 | [4251.html](https://uboat.net/allies/warships/ship/4251.html) | Admiralty V & W | item or name |
| HMS Whirlwind | Q5634952 | R87; F187 | D 30 | [4252.html](https://uboat.net/allies/warships/ship/4252.html) | Admiralty V & W | item or name |
| HMS Wolfhound | Q5635005 | L56 | I 56 | [5446.html](https://uboat.net/allies/warships/ship/5446.html) | Admiralty V & W | item or name |
| HMS Wolsey | Q11861066 | D46; D98 | L 02 | [5447.html](https://uboat.net/allies/warships/ship/5447.html) | Admiralty V & W | item or name |
| HMS Woolston | Q5635013 | W2 | L 49 | [5448.html](https://uboat.net/allies/warships/ship/5448.html) | Admiralty V & W | item or name |
| HMS Zulu | Q5635049 | F124 | F 18 | [4428.html](https://uboat.net/allies/warships/ship/4428.html) | Tribal | item or name |
| Montrose | Q5632474 | F30 | D 01 | [4286.html](https://uboat.net/allies/warships/ship/4286.html) | Admiralty Leader | item or name |

## D. Ship not in the sourced CSV (428)

| Ship | Wikidata item | Pennant on Wikidata |
|---|---|---|
|  | Q2471647 | R16; A108 |
| ARA Veinticinco de Mayo | Q46164 | V-2 |
| Chilean frigate Almirante Cochrane | Q4350520 | F230 |
| Chilean frigate Almirante Lynch | Q4346690 | FF-07; F80 |
| HMAS Australia | Q1564046 | C6 |
| HMAS Lae | Q5630423 | L-3035 |
| HMAS LST 3008 | Q5630409 | LST-3008 |
| HMAS LST 3014 | Q5630412 | LST-3014 |
| HMAS LST 3022 | Q5630417 | LST-3022 |
| HMAS Quadrant | Q5630543 | D17; G11; F01; G67; D11 |
| HMAS Tarakan | Q5630606 | L3017 |
| HMAS Vendetta | Q1564123 | D69 |
| HMAS Westralia | Q11673760 | O 195 |
| HMCS Algonquin | Q5630699 | R17 |
| HMCS Crescent | Q5630778 | R16 |
| HMCS Crusader | Q5630779 | R20 |
| HMCS Magnificent | Q2591384 | CVL 21 |
| HMCS Sioux | Q5630918 | R64 |
| HMNZS Achilles | Q785096 | 70 |
| HMNZS Hawea | Q5631095 | F422 |
| HMNZS Leander | Q519544 | 75 |
| HMNZS Pukaki | Q5631124 | F424 |
| HMNZS Rotoiti | Q5631129 | F625 |
| HMS Abercrombie | Q2269597 | F109 |
| HMS Active | Q4352612 | F171 |
| HMS Active | Q1469320 | H14 |
| HMS Adamant | Q5631204 | A164 |
| HMS Agamemnon | Q5631230 | S124 |
| HMS Aisne | Q5631240 | D22 |
| HMS Ajax | Q1564265 | F114 |
| HMS Ajax | Q1032005 | 22 |
| HMS Alamein | Q5631249 | D17 |
| HMS Albion | Q4353793 | R07 |
| HMS Amazon | Q4352844 | F169 |
| HMS Ambrose | Q5631297 | W1 |
| HMS Ambuscade | Q4352875 | F172 |
| HMS Anson | Q660657 | 79 |
| HMS Antelope | Q441144 | F170 |
| HMS Antelope | Q1459836 | H36 |
| HMS Anthony | Q1466092 | H40 |
| HMS Apollo | Q5631372 | F70; F262 |
| HMS Arethusa | Q5631397 | F38 |
| HMS Arethusa | Q2555665 | 26 |
| HMS Argus | Q656745 | I49 |
| HMS Ariadne | Q5631407 | F72 |
| HMS Ark Royal | Q847672 | R07 |
| HMS Ark Royal | Q1333909 | 91 |
| HMS Arno | Q5631418 | 6A |
| HMS Arrow | Q178534 | H42 |
| HMS Aurora | Q705231 | 12 |
| HMS Aurora | Q5631465 | F10 |
| HMS Bacchante | Q5631481 | F69 |
| HMS Bachaquero | Q21717746 | F 110 |
| HMS Barham | Q598079 | 04 |
| HMS Barrosa | Q4351664 | D68 |
| HMS Basilisk | Q1469140 | H11 |
| HMS Battleaxe | Q4351674 | D118 |
| HMS Beagle | Q1564369 | H30 |
| HMS Beagle | Q5631515 | A319 |
| HMS Belfast | Q757178 | C35 |
| HMS Bellona | Q4346473 | 63 |
| HMS Berwick | Q1564388 | F115 |
| HMS Berwick | Q2602289 | 65 |
| HMS Birmingham | Q1304110 | C19 |
| HMS Biter | Q1333110 | D97 |
| HMS Black Prince | Q4346518 | 81 |
| HMS Blake | Q4355091 | C99 |
| HMS Blanche | Q1468267 | H47 |
| HMS Boadicea | Q1468894 | H65 |
| HMS Boreas | Q1471664 | H77 |
| HMS Boxer | Q5631645 | F 121; F121; F 127 |
| HMS Brazen | Q502757 | H80 |
| HMS Bridgewater | Q5631675 | L01 |
| HMS Brilliant | Q1564440 | F90 |
| HMS Brilliant | Q502761 | H84 |
| HMS Bulldog | Q1564459 | H91 |
| HMS Bulwark | Q3782071 | R08 |
| HMS Cachalot | Q5631727 | N83 |
| HMS Cachalot | Q5631733 | S06 |
| HMS Cambrian | Q11860938 | R85 |
| HMS Cardiff | Q1649718 | D58 |
| HMS Cardiff | Q2353084 | D108 |
| HMS Cavendish | Q16826037 | D15; R15 |
| HMS Centaur | Q1564483 | R06 |
| HMS Ceres | Q4355088 | D59 |
| HMS Chaplet | Q5547680 | D52 |
| HMS Charity | Q5631838 | R29 |
| HMS Chatham | Q4352491 | F87 |
| HMS Chequers | Q18736957 | R61 |
| HMS Cicero | Q5631881 | F170 |
| HMS Clyde | Q1636865 | N12 |
| HMS Cockade | Q5631904 | R34 |
| HMS Codrington | Q767546 | D65 |
| HMS Comus | Q5393452 | R43; D20 |
| HMS Consort | Q5631945 | R76 |
| HMS Cornwall | Q1265295 | 56 |
| HMS Corunna | Q5631981 | D97 |
| HMS Courageous | Q1476031 | 50 |
| HMS Courageous | Q3296193 | S50 |
| HMS Crescent | Q500474 | H48 |
| HMS Crispin | Q5481049 | 162; R68; D168 |
| HMS Crusader | Q1564166 | H60 |
| HMS Cumberland | Q2549360 | 57 |
| HMS Dainty | Q1404225 | H53 |
| HMS Dainty | Q5632064 | D108 |
| HMS Danae | Q1564568 | D44 |
| HMS Daring | Q1468235 | H16 |
| HMS Daring | Q5632074 | D05 |
| HMS Dauntless | Q4141158 | D45 |
| HMS Decoy | Q652746 | H75 |
| HMS Defender | Q499365 | H07 |
| HMS Defender | Q5402442 | D114 |
| HMS Delight | Q499216 | H38 |
| HMS Delight | Q5632107 | D119 |
| HMS Devonshire | Q2555195 | 39 |
| HMS Diadem | Q1544418 | 84 |
| HMS Diamond | Q500039 | H22 |
| HMS Diana | Q499205 | H49 |
| HMS Diana | Q5632138 | DM-73; D126 |
| HMS Dorsetshire | Q967341 | 40 |
| HMS Dreadnought | Q1348281 | S101 |
| HMS Duke of York | Q904353 | 17 |
| HMS Duncan | Q5632226 | F80 |
| HMS Dundas | Q5632228 | F48 |
| HMS E11 | Q4040074 | E11 |
| HMS Eagle | Q9568 | 94 |
| HMS Eagle | Q210651 | R05 |
| HMS Echo | Q1564633 | H23 |
| HMS Eclipse | Q1494511 | H08 |
| HMS Electra | Q1564643 | H27 |
| HMS Empire Battleaxe | Q5632291 | F161 |
| HMS Empire Spearhead | Q5632293 | F172 |
| HMS Encounter | Q1564647 | H10 |
| HMS Enterprise | Q1645144 | D52 |
| HMS Erebus | Q137256 | I02 |
| HMS Escapade | Q910245 | H17 |
| HMS Escort | Q495408 | H66 |
| HMS Esk | Q495401 | H15 |
| HMS Exeter | Q428315 | 68 |
| HMS Exmouth | Q1466257 | H02 |
| HMS Express | Q615525 | H61 |
| HMS Falmouth | Q5632386 | F113 |
| HMS Fame | Q1564699 | H78 |
| HMS Faulknor | Q497586 | H62 |
| HMS Fearless | Q496044 | H67 |
| HMS Fife | Q5632421 | D20 |
| HMS Firedrake | Q1564709 | H79 |
| HMS Foresight | Q496014 | H68 |
| HMS Forester | Q497581 | H74 |
| HMS Formidable | Q2203656 | 67 |
| HMS Forth | Q5632478 | A187 |
| HMS Fortune | Q1564715 | H70 |
| HMS Foxhound | Q1408520 | H69 |
| HMS Frobisher | Q3269356 | D81 |
| HMS Furious | Q1515294 | 47 |
| HMS Fury | Q1564726 | H76 |
| HMS Gallant | Q1564738 | H59 |
| HMS Garland | Q1469371 | H37 |
| HMS Gipsy | Q1469403 | H63 |
| HMS Glasgow | Q1301596 | C21 |
| HMS Glorious | Q927741 | 77 |
| HMS Glory | Q2632996 | R62 |
| HMS Glowworm | Q710732 | H92 |
| HMS Grafton | Q1564771 | H89 |
| HMS Grampus | Q5632615 | S04 |
| HMS Graph | Q339032 | P715 |
| HMS Grenade | Q1469958 | H86 |
| HMS Grenville | Q1564777 | H03 |
| HMS Grenville | Q5409439 | R97; F197 |
| HMS Greyhound | Q503398 | H05 |
| HMS Griffin | Q503867 | H31 |
| HMS Hardy | Q1564791 | H24; H87 |
| HMS Hardy | Q5632698 | R08 |
| HMS Harvester | Q1471513 | H19 |
| HMS Hasty | Q1470462 | H24 |
| HMS Havant | Q1471525 | H32 |
| HMS Havock | Q1029198 | H43 |
| HMS Herald | Q5474655 | H138; A138 |
| HMS Hereward | Q1564805 | H93 |
| HMS Hero | Q1029315 | H99 |
| HMS Hesperus | Q1118412 | H57 |
| HMS Highlander | Q1564818 | H44 |
| HMS Hood | Q220239 | 51 |
| HMS Hope | Q18762845 | H48; H41; H68 |
| HMS Hostile | Q1564835 | H55 |
| HMS Hotspur | Q1564840 | H01; D101 |
| HMS Howe | Q177344 | 32 |
| HMS Hurricane | Q1564849 | H06 |
| HMS Hyperion | Q1564854 | H97 |
| HMS Illustrious | Q1141754 | R06 |
| HMS Illustrious | Q1140782 | 87 |
| HMS Imogen | Q1472830 | D44 |
| HMS Implacable | Q1032037 | R86 |
| HMS Impulsive | Q1564877 | D11 |
| HMS Inconstant | Q5632876 | H49 |
| HMS Indefatigable | Q1032045 | R10 |
| HMS Indomitable | Q2442155 | 92 |
| HMS Invincible | Q280710 | R05 |
| HMS Ithuriel | Q1952405 | H05 |
| HMS Ivanhoe | Q1471780 | D16 |
| HMS J1 | Q5632905 | J1 |
| HMS J2 | Q5632906 | J2 |
| HMS J3 | Q5632907 | J3 |
| HMS J4 | Q5632908 | J4 |
| HMS J5 | Q5632909 | J5 |
| HMS J6 | Q5632910 | J6 |
| HMS J7 | Q5632911 | J7 |
| HMS Jackal | Q1564934 | F22 |
| HMS Jersey | Q1564943 | F72 |
| HMS Jervis | Q2457787 | F00; G00 |
| HMS Juno | Q5632943 | F52 |
| HMS Keith | Q502558 | D06 |
| HMS Kelly | Q746389 | F01 |
| HMS Kempenfelt | Q4347089 | I18 |
| HMS Kempenfelt | Q5632980 | R-21; R03; D103 |
| HMS Kent | Q2606550 | 54 |
| HMS Keppel | Q19840294 | D84 |
| HMS Kimberley | Q1138225 | F64; F50 |
| HMS King George V | Q1139653 | 41 |
| HMS Kingston | Q4347117 | G64; F64 |
| HMS Laburnum | Q5633042 | T48 |
| HMS Laforey | Q5554979 | G99 |
| HMS Lance | Q1126608 | G87 |
| HMS Leander | Q5633086 | F109 |
| HMS Legion | Q477526 | G74 |
| HMS Leopard | Q5633115 | F14 |
| HMS Leviathan | Q4355608 | R97 |
| HMS Lightning | Q5633129 | W1 |
| HMS Lightning | Q5633131 | G55 |
| HMS Lion | Q4354991 | C34 |
| HMS Lively | Q4353691 | G40 |
| HMS Liverpool | Q1122802 | C11 |
| HMS London | Q1637905 | F222; F95 |
| HMS London | Q2553660 | C69 |
| HMS London | Q5633185 | D16 |
| HMS Lookout | Q116605 | G32 |
| HMS Loyal | Q5633202 | G15 |
| HMS LST 3002 | Q5633041 | LST-3002 |
| HMS LST-413 | Q5635119 | LST-413 |
| HMS Lynx | Q5404452 | F27; H2 |
| HMS M22 | Q5633228 | M22 |
| HMS Mahratta | Q5633263 | G23 |
| HMS Malaya | Q1300547 | 01 |
| HMS Marlborough | Q4350507 | FF-06; F233 |
| HMS Marne | Q1565059 | G35 |
| HMS Martin | Q3782113 | G44 |
| HMS Matchless | Q5633319 | G52 |
| HMS Melton | Q5633349 | J30 |
| HMS Menestheus | Q15781836 | M93 |
| HMS Meteor | Q5633377 | G73 |
| HMS Milne | Q5633393 | G14 |
| HMS Misoa | Q5633408 | F117 |
| HMS Monmouth | Q5633425 | F235 |
| HMS Musketeer | Q5633454 | G86 |
| HMS Myngs | Q1565087 | R06; D06 |
| HMS Nairana | Q46195 | D05 |
| HMS Narwhal | Q5633485 | S03 |
| HMS Nelson | Q1032062 | 28 |
| HMS Newcastle | Q1304093 | C76 |
| HMS Norfolk | Q238986 | 78 |
| HMS Obdurate | Q5633555 | G39 |
| HMS Obedient | Q18762947 | G48; D248 |
| HMS Oberon | Q19840197 | P21 |
| HMS Oberon | Q4351305 | S09 |
| HMS Ocean | Q1565144 | R68 |
| HMS Oceanway | Q5633562 | F143 |
| HMS Ocelot | Q5633565 | S17 |
| HMS Offa | Q5633575 | G29 |
| HMS Olympus | Q5633578 | N35 |
| HMS Olympus | Q5633579 | S12 |
| HMS Onslaught | Q11861016 | D04; G04; F204 |
| HMS Onslaught | Q5633582 | S14 |
| HMS Onslow | Q4354790 | G17 |
| HMS Opportune | Q5633594 | G80 |
| HMS Opportune | Q5633596 | S20 |
| HMS Orion | Q969687 | 85 |
| HMS Orwell | Q4354783 | G98 |
| HMS Osiris | Q15146383 | N67 |
| HMS Osiris | Q5633628 | S13 |
| HMS Otter | Q5633644 | S15 |
| HMS Otus | Q15222457 | N92 |
| HMS Otus | Q880101 | S18 |
| HMS P556 | Q5633663 | S1 |
| HMS Pakenham | Q16896358 | G06 |
| HMS Paladin | Q5633674 | G69; F169 |
| HMS Pandora | Q5633679 | N42 |
| HMS Parthian | Q5633694 | N75 |
| HMS Pathfinder | Q4353794 | G10 |
| HMS Penn | Q5633741 | G77 |
| HMS Perseus | Q4040174 | N36 |
| HMS Perseus | Q3268197 | R51 |
| HMS Phoenix | Q5633774 | N96 |
| HMS Pioneer | Q2629087 | R76 |
| HMS Plymouth | Q1129811 | F126 |
| HMS Porpoise | Q5633829 | N14 |
| HMS Porpoise | Q5392840 | S01 |
| HMS Poseidon | Q5633843 | P99 |
| HMS Prince of Wales | Q724919 | 53 |
| HMS Proteus | Q5633907 | N29 |
| HMS Quail | Q5633937 | G45 |
| HMS Quality | Q5633936 | G62 |
| HMS Queen Elizabeth | Q1565225 | 00 |
| HMS Quentin | Q4353237 | G78 |
| HMS Quilliam | Q5633943 | D801; G09 |
| HMS Racehorse | Q5633964 | H11 |
| HMS Raider | Q5633972 | H15; D115 |
| HMS Rainbow | Q5633971 | N16 |
| HMS Ramillies | Q1565236 | 07 |
| HMS Rapid | Q4353112 | F138; H32 |
| HMS Redoubt | Q5634010 | D209; H41 |
| HMS Regent | Q5634013 | N41 |
| HMS Renown | Q1324124 | 72 |
| HMS Renown | Q3267178 | S26 |
| HMS Repulse | Q1131630 | 34 |
| HMS Repulse | Q4352283 | S23 |
| HMS Resolution | Q4040217 | S22 |
| HMS Resolution | Q1565269 | 09 |
| HMS Revenge | Q4352437 | S27 |
| HMS Revenge | Q1565276 | 06 |
| HMS Rocket | Q4353251 | F193; F191; H92 |
| HMS Rocksand | Q5634080 | F184 |
| HMS Rodney | Q855635 | 29 |
| HMS Roebuck | Q5438767 | H95; F195 |
| HMS Rorqual | Q5634096 | N74 |
| HMS Rorqual | Q5634100 | S02 |
| HMS Rotherham | Q5634108 | H09 |
| HMS Rover | Q5634111 | N62 |
| HMS Royal Oak | Q620472 | 08 |
| HMS Royal Sovereign | Q1565293 | 05 |
| HMS Royalist | Q4346520 | 89 |
| HMS Sainfoin | Q5634166 | F183 |
| HMS Sansovino | Q5634207 | F162 |
| HMS Saumarez | Q5634232 | G12 |
| HMS Savage | Q18762982 | G20 |
| HMS Scarborough | Q5634235 | F63 |
| HMS Scorpion | Q18125653 | G72 |
| HMS Scourge | Q5634257 | G01 |
| HMS Serapis | Q11861034 | G94 |
| HMS Severn | Q5634297 | N57 |
| HMS Sheffield | Q512406 | C24 |
| HMS Shropshire | Q930632 | 73 |
| HMS Skate | Q5634349 | D39; H39 |
| HMS Sovereign | Q4352531 | S108 |
| HMS St George | Q3501716 | T08111901 |
| HMS Strenuous | Q108830752 | G64 |
| HMS Suffolk | Q518329 | 55 |
| HMS Superb | Q4352286 | S109 |
| HMS Superb | Q4354999 | 25 |
| HMS Surly | Q5634525 | P.30; D.81; D.3A |
| HMS Surprise | Q5634521 | K346 |
| HMS Sussex | Q2736908 | 96 |
| HMS Swiftsure | Q4352441 | S126 |
| HMS Swiftsure | Q1649724 | 08 |
| HMS Tasajera | Q107410597 | F125 |
| HMS Teazer | Q5634584 | R23 |
| HMS Tenacious | Q5634592 | R45; C3 |
| HMS Termagant | Q5634599 | R89; R86 |
| HMS Terpsichore | Q5634602 | R33 |
| HMS Terror | Q48882 | I03 |
| HMS Theseus | Q4347481 | R64 |
| HMS Thruster | Q21717779 | F 131 |
| HMS Thruster | Q107410476 | F131 |
| HMS Tiger | Q4355074 | C20 |
| HMS Titania | Q55062609 | F32 |
| HMS Troubridge | Q5634696 | F09; R00 |
| HMS Tumult | Q5634712 | R11 |
| HMS Tuscan | Q4353268 | F156; R56 |
| HMS Ulster | Q5495837 | F83; R83 |
| HMS Unicorn | Q1565614 | I72 |
| HMS Urania | Q5634777 | R05 |
| HMS Ursa | Q5634786 | R22; R05 |
| HMS Valhalla | Q5634794 | D44 |
| HMS Valiant | Q524324 | 02 |
| HMS Valiant | Q1565629 | S102 |
| HMS Vanguard | Q1360660 | 23 |
| HMS Venerable | Q13415967 | R63 |
| HMS Vengeance | Q3267611 | R71 |
| HMS Venus | Q5634822 | F50; R50 |
| HMS Verulam | Q5634834 | R28 |
| HMS Victorious | Q1565666 | R38 |
| HMS Vigilant | Q5634858 | R93 |
| HMS Vindex | Q2712972 | D15 |
| HMS Violent | Q14950165 | D57 |
| HMS Virago | Q5634871 | R75 |
| HMS Volage | Q5634880 | R41 |
| HMS Wager | Q18736977 | R98; D298; R22 |
| HMS Wallace | Q96380149 | D20 |
| HMS Walrus | Q5634904 | S08 |
| HMS Warspite | Q1318636 | 03 |
| HMS Warspite | Q2448491 | S103 |
| HMS Whelp | Q5634948 | R37 |
| HMS Wizard | Q5634996 | R72 |
| HMS Woolwich | Q5635015 | F80 |
| HMS Wrangler | Q5635020 | R48 |
| HMS Yarmouth | Q967251 | F101 |
| HMS York | Q2631516 | 90 |
| HMS Zealous | Q1032114 | R39 |
| HMS Zebra | Q1032111 | R81 |
| HMS Zenith | Q11513460 | 921; R95 |
| HMS Zephyr | Q11861070 | R19 |
| HMS Zest | Q5635047 | R02; F102 |
| HNLMS Van Galen | Q4352942 | D803; G84 |
| HNoMS Oslo | Q11979806 | D303 |
| HNoMS Stavanger | Q11979813 | D306; R38 |
| HNoMS Svenner | Q3381131 | G03 |
| HNoMS Trondheim | Q11979815 | D305; R20 |
| HNoMS Uredd | Q5635413 | P41 |
| INS Viraat | Q1058351 | R22 |
| KD Hang Tuah | Q3489626 | F76 |
| ORP Orkan | Q1760614 | G90 |
| RV Sir Lancelot | Q55630998 | T228 |
| Southern Prince | Q15942311 | M47 |
| USS Abel P. Upshur | Q5977740 | 193 |
| USS Bagley | Q4669799 | DD-185 |
| USS Conner | Q3544545 | DD-72 |
| USS Evans | Q580616 | DD-78 |
| USS Kalk | Q4552346 | DD-170 |
| USS LST-2 | Q10386388 | LST-2 |
| USS LST-3 | Q10386469 | LST-3 |
| USS LST-4 | Q10386556 | LST-4 |
| USS Philip | Q2681874 | DD-76 |
| USS R-19 | Q7873214 | SS-96 |
| USS Ringgold | Q4358477 | DD-89 |
| USS Robinson | Q4358584 | DD-88 |
| USS Satterlee | Q14095757 | DD-190 |
| USS Sigourney | Q3360038 | DD-81 |
| USS Thomas | Q1185743 | I 82 |
| USS Twiggs | Q4353747 | DD-127 |

## E. Sourced row with no uboat.net pennant (5)

| Ship | Wikidata item | Pennant on Wikidata | uboat.net pennant | uboat.net page | Class | Match basis |
|---|---|---|---|---|---|---|
| HMS Andromeda | Q5631339 | F46; F57; 57 |  | [7545.html](https://uboat.net/allies/warships/ship/7545.html) | No specific class (Tug) | item or name |
| HMS Comet | Q1552451 | H00 |  | [6844.html](https://uboat.net/allies/warships/ship/6844.html) | No specific class (MS Trawler) | item or name |
| HMS Comet | Q18762728 | D26; R26 |  | [6844.html](https://uboat.net/allies/warships/ship/6844.html) | No specific class (MS Trawler) | item or name |
| HMS Partridge | Q3782118 | G30 |  | [3942.html](https://uboat.net/allies/warships/ship/3942.html) | Modified Black Swan | item or name |
| HMS Thames | Q5634616 | N71 |  | [7477.html](https://uboat.net/allies/warships/ship/7477.html) | No specific class (Rescue Tug) | item or name |
