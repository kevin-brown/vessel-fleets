# Royal Navy pennants still missing sources

Source files: `reports/royal_navy_pennant_numbers.csv` (rows with `needs_source = yes`) compared with `reports/royal_navy_sourced_pennants.csv` (uboat.net sourced list). Comparison rules: a pennant counts as matched when one of its values, after splitting on `;` or `/`, equals a uboat.net pennant. Ships are matched by Wikidata item, then by normalised name, then by pennant alone.

Scope: ships where uboat.net agrees with the Wikidata pennant are left out, so this report lists 538 pennants that still need a source. The 49 already marked sourced and the 5,054 ships with no pennant on Wikidata are also not included.

Update: after the uboat.net search pages for HMS M, HMS L and HMS I were added to the sourced CSV, 35 pennants left section D (now agree with uboat.net, or match only on pennant) and 12 pennants were added to section C, including HMS Grafton (F51) and HMS Fury (H76). The rest of the report is unchanged.

## Summary

| Category | Ships | What is needed |
|---|---|---|
| C. uboat.net pennant differs | 140 | Decide which pennant is right before adding any reference. |
| D. Ship not in the sourced CSV | 393 | No uboat.net source yet. Needs another source or a new uboat.net page. |
| E. Sourced row with no uboat.net pennant | 5 | Needs a source other than uboat.net. |

## C. uboat.net pennant differs (140)

Name matching ignores the navy prefix, so a row can pair two different ships with the same name. Check each one before use. For example, HMS Fury H76 is matched to USS Fury (PG-69), and HMS Leander F109 to the cruiser HMS Leander (75).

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
| HMS Ardent | Q1285139 | H41 | P 437 | [3632.html](https://uboat.net/allies/warships/ship/3632.html) | A | item or name |
| HMS Ardent | Q464078 | F184 | P 437 | [3632.html](https://uboat.net/allies/warships/ship/3632.html) | A | item or name |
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
| HMS Eagle | Q210651 | R05 | 94 | [3255.html](https://uboat.net/allies/warships/ship/3255.html) | Eagle | item or name |
| HMS Eastbourne | Q5632249 | F73 | J 127 | [3183.html](https://uboat.net/allies/warships/ship/3183.html) | Bangor | item or name |
| HMS Edinburgh | Q119617 | D97 | 16 | [1237.html](https://uboat.net/allies/warships/ship/1237.html) | Belfast | item or name |
| HMS Eskimo | Q5632320 | F119 | F 75 | [4430.html](https://uboat.net/allies/warships/ship/4430.html) | Tribal | item or name |
| HMS Euryalus | Q5632347 | F15 | 42 | [4011.html](https://uboat.net/allies/warships/ship/4011.html) | Dido | item or name |
| HMS Finisterre | Q5491631 | D55 | R 55 | [4575.html](https://uboat.net/allies/warships/ship/4575.html) | Battle | item or name |
| HMS Fury | Q1564726 | H76 | PG-69 | [5519.html](https://uboat.net/allies/warships/ship/5519.html) | Flower | item or name |
| HMS Gabbard | Q5632527 | D47 | R 47 | [4576.html](https://uboat.net/allies/warships/ship/4576.html) | Battle | item or name |
| HMS Galatea | Q5632541 | F18 | 71 | [4006.html](https://uboat.net/allies/warships/ship/4006.html) | Arethusa | item or name |
| HMS Gladiolus | Q65233672 | T50; T38 | K 34 | [4761.html](https://uboat.net/allies/warships/ship/4761.html) | Flower | item or name |
| HMS Gloucester | Q930140 | D96 | 62 | [1233.html](https://uboat.net/allies/warships/ship/1233.html) | Gloucester | item or name |
| HMS Grafton | Q5632605 | F51 | H 89 | [4395.html](https://uboat.net/allies/warships/ship/4395.html) | G | item or name |
| HMS Gravelines | Q5632620 | D24 | R 24 | [4577.html](https://uboat.net/allies/warships/ship/4577.html) | Battle | item or name |
| HMS Gurkha | Q13581185 | G63 | F 20 | [4424.html](https://uboat.net/allies/warships/ship/4424.html) | Tribal | item or name |
| HMS Gurkha | Q5632656 | F122 | F 20 | [4424.html](https://uboat.net/allies/warships/ship/4424.html) | Tribal | item or name |
| HMS Hampshire | Q5632685 | D06 | FY 173 | [6350.html](https://uboat.net/allies/warships/ship/6350.html) | No specific class (ASW Trawler) | item or name |
| HMS Hecla | Q5632748 | A133 | F 175 | [7299.html](https://uboat.net/allies/warships/ship/7299.html) | Assistance | item or name |
| HMS Hermione | Q5632763 | F58 | 74 | [4016.html](https://uboat.net/allies/warships/ship/4016.html) | Dido | item or name |
| HMS Hogue | Q5632803 | D74 | R 74 | [4578.html](https://uboat.net/allies/warships/ship/4578.html) | Battle | item or name |
| HMS Hunter | Q1564846 | H35 | D 80 | [3267.html](https://uboat.net/allies/warships/ship/3267.html) | Attacker | item or name |
| HMS Hydra | Q4262090 | 932; A144 | J 275 | [3790.html](https://uboat.net/allies/warships/ship/3790.html) | Algerine | item or name |
| HMS Illustrious | Q1141754 | R06 | 87 | [3258.html](https://uboat.net/allies/warships/ship/3258.html) | Illustrious | item or name |
| HMS Inglis | Q5632881 | K566 | K 570 | [5478.html](https://uboat.net/allies/warships/ship/5478.html) | Captain | item or name |
| HMS Jonquil | Q65233678 | M-46; T-20; T-48 | K 68 | [4778.html](https://uboat.net/allies/warships/ship/4778.html) | Flower | item or name |
| HMS Lapwing | Q84957577 | U82 | U 62 | [3933.html](https://uboat.net/allies/warships/ship/3933.html) | Modified Black Swan | item or name |
| HMS Leander | Q5633086 | F109 | 75 | [7946.html](https://uboat.net/allies/warships/ship/7946.html) | Leander | item or name |
| HMS Lightning | Q5633129 | W1 | G 55 | [4466.html](https://uboat.net/allies/warships/ship/4466.html) | L | item or name |
| HMS Lincoln | Q5633135 | F99 | G 42 | [5894.html](https://uboat.net/allies/warships/ship/5894.html) | Town | item or name |
| HMS London | Q1637905 | F222; F95 | 69 | [1178.html](https://uboat.net/allies/warships/ship/1178.html) | London | item or name |
| HMS London | Q2553660 | C69 | 69 | [1178.html](https://uboat.net/allies/warships/ship/1178.html) | London | item or name |
| HMS London | Q5633185 | D16 | 69 | [1178.html](https://uboat.net/allies/warships/ship/1178.html) | London | item or name |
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
| HMS Pioneer | Q2629087 | R76 | D 76 | [3240.html](https://uboat.net/allies/warships/ship/3240.html) | Colossus | item or name |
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
| HMS Southampton | Q1565383 | D90 | 83 | [1235.html](https://uboat.net/allies/warships/ship/1235.html) | Southampton | item or name |
| HMS Southampton | Q659894 | C83 | 83 | [1235.html](https://uboat.net/allies/warships/ship/1235.html) | Southampton | item or name |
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
| HMS Venerable | Q13415967 | R63 | 04 | [3244.html](https://uboat.net/allies/warships/ship/3244.html) | Colossus | item or name |
| HMS Venetia | Q16222774 | W1 | D 53 | [4247.html](https://uboat.net/allies/warships/ship/4247.html) | Admiralty V & W | item or name |
| HMS Veronica | Q5634829 | T67 | K 37 | [4812.html](https://uboat.net/allies/warships/ship/4812.html) | Flower | item or name |
| HMS Victorious | Q1565666 | R38 | 38 | [3259.html](https://uboat.net/allies/warships/ship/3259.html) | Illustrious | item or name |
| HMS Vigo | Q279291 | D31 | R 31 | [4586.html](https://uboat.net/allies/warships/ship/4586.html) | Battle | item or name |
| HMS Wakeful | Q5634896 | M01; R00 | H 88 | [4249.html](https://uboat.net/allies/warships/ship/4249.html) | Admiralty V & W | item or name |
| HMS Wessex | Q371534 | R78 | D 43 | [4251.html](https://uboat.net/allies/warships/ship/4251.html) | Admiralty V & W | item or name |
| HMS Whirlwind | Q5634952 | R87; F187 | D 30 | [4252.html](https://uboat.net/allies/warships/ship/4252.html) | Admiralty V & W | item or name |
| HMS Wolfhound | Q5635005 | L56 | I 56 | [5446.html](https://uboat.net/allies/warships/ship/5446.html) | Admiralty V & W | item or name |
| HMS Wolsey | Q11861066 | D46; D98 | L 02 | [5447.html](https://uboat.net/allies/warships/ship/5447.html) | Admiralty V & W | item or name |
| HMS Woolston | Q5635013 | W2 | L 49 | [5448.html](https://uboat.net/allies/warships/ship/5448.html) | Admiralty V & W | item or name |
| HMS Zulu | Q5635049 | F124 | F 18 | [4428.html](https://uboat.net/allies/warships/ship/4428.html) | Tribal | item or name |
| Montrose | Q5632474 | F30 | D 01 | [4286.html](https://uboat.net/allies/warships/ship/4286.html) | Admiralty Leader | item or name |

## D. Ship not in the sourced CSV (393)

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
| HMNZS Pukaki | Q5631124 | F424 |
| HMNZS Rotoiti | Q5631129 | F625 |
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
| HMS Garland | Q1469371 | H37 |
| HMS Gipsy | Q1469403 | H63 |
| HMS Glasgow | Q1301596 | C21 |
| HMS Glorious | Q927741 | 77 |
| HMS Glory | Q2632996 | R62 |
| HMS Glowworm | Q710732 | H92 |
| HMS Grampus | Q5632615 | S04 |
| HMS Graph | Q339032 | P715 |
| HMS Grenade | Q1469958 | H86 |
| HMS Grenville | Q1564777 | H03 |
| HMS Grenville | Q5409439 | R97; F197 |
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
| HMS Implacable | Q1032037 | R86 |
| HMS Impulsive | Q1564877 | D11 |
| HMS Inconstant | Q5632876 | H49 |
| HMS Indefatigable | Q1032045 | R10 |
| HMS Indomitable | Q2442155 | 92 |
| HMS Invincible | Q280710 | R05 |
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
| HMS Legion | Q477526 | G74 |
| HMS Leopard | Q5633115 | F14 |
| HMS Leviathan | Q4355608 | R97 |
| HMS Lion | Q4354991 | C34 |
| HMS Liverpool | Q1122802 | C11 |
| HMS Lookout | Q116605 | G32 |
| HMS Loyal | Q5633202 | G15 |
| HMS LST 3002 | Q5633041 | LST-3002 |
| HMS LST-413 | Q5635119 | LST-413 |
| HMS Lynx | Q5404452 | F27; H2 |
| HMS M22 | Q5633228 | M22 |
| HMS Malaya | Q1300547 | 01 |
| HMS Marlborough | Q4350507 | FF-06; F233 |
| HMS Marne | Q1565059 | G35 |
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
| HMS Plymouth | Q1129811 | F126 |
| HMS Porpoise | Q5633829 | N14 |
| HMS Porpoise | Q5392840 | S01 |
| HMS Poseidon | Q5633843 | P99 |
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
| HMS Valiant | Q524324 | 02 |
| HMS Valiant | Q1565629 | S102 |
| HMS Vanguard | Q1360660 | 23 |
| HMS Vengeance | Q3267611 | R71 |
| HMS Venus | Q5634822 | F50; R50 |
| HMS Verulam | Q5634834 | R28 |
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
| HNLMS Van Galen | Q4352942 | D803; G84 |
| HNoMS Oslo | Q11979806 | D303 |
| HNoMS Stavanger | Q11979813 | D306; R38 |
| HNoMS Svenner | Q3381131 | G03 |
| HNoMS Trondheim | Q11979815 | D305; R20 |
| HNoMS Uredd | Q5635413 | P41 |
| INS Viraat | Q1058351 | R22 |
| KD Hang Tuah | Q3489626 | F76 |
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
