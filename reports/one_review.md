# ONE fleet review (25 December 2026 UTC)

## Where the fleet stands
- Batch [91460](https://qs-dev.toolforge.org/batch/91460/) ran: 2,423 lines, no errors, all found on Wikidata.
- ONE's [fleet list](https://www.one-line.com/en/fleet-list) has 288 ships. This review covers 184; 115 others need a charter source (listed at the end).
- `one.csv` on `main` (re-pulled after the batch) has 156 of the 184. The 28 missing and 7 names still shown as "IMO n" look like the query service lagging behind the batch. Re-pull after batch 2.

## Batch 2 (`next_quickstatements.txt`)
228 lines on 89 ships. It passes lint and preview. Run it once.

- **17 flag changes, Panama to:** Singapore, Liberia, Japan, Marshall Islands or Cayman Islands. Each rests on the ship's safety certificate (issued for the flag state, published by ONE) and ONE's list. Old flag and port end, date unknown.
- **Old call signs and MMSIs:** ends 28 call signs and 21 MMSIs that belong to another flag's number range. New numbers are mostly unknown, so MMSI coverage drops from 68 ships to 47.
- **Official names:** adds 44.
- **Labels:** 44 in other languages still showed a former name, a builder's name or "IMO n". The old name is kept as an alias.
- **Operator:** ends Nippon Yusen, K Line and Yang Ming on 6 ships.

## Judgement calls
- Call signs and MMSIs are ended on the strength of their number range. The reference attached shows the current flag, not the old number's end.
- Kept Panama or left alone despite ONE's list (`one_flag_differences.csv`): MOL Earnest (9333840), ONE Hawk (9741413) and ONE Treasure (9773222) have Panama certificates. ONE Cosmos (9388340) has a Singapore certificate of October 2025, but US Coast Guard shows Hong Kong in January 2026.
- Some certificates behind the changes are old: NYK Daedalus 2021, ONE Theseus (undated scan, numbered 2021), ONE Triton 2021, ONE Columba 2022, NYK Silvia 2022.
- Ship managers recorded as operator (Anglo-Eastern, Columbia) are left on 6 ships. Say if you want them ended.

## Open questions: Equasis screenshots

On [Equasis](https://www.equasis.org), search by IMO and open the ship history (names, flags, companies).

| IMO | Ship | What it settles |
|---|---|---|
| 9786736 | Seaspan Osprey | Still with ONE? Not on ONE's list |
| 9793909 | Seaspan Falcon | Current name and operator |
| 9793923 | Seaspan Harrier | Still with ONE? Not on ONE's list |
| 9388340 | ONE Cosmos | Flag: Singapore or Hong Kong |
| 9937311 | ONE Orinoco | Current flag (none on Wikidata) |
| 9937335 | ONE Parana | Current flag (none on Wikidata) |

## Needs a manual look
These are existing Wikidata values that a batch line cannot cleanly fix, or that need a choice between sources.

- ONE Theseus (Q83566151): two TEU figures (6480, 5704), two deadweights and a duplicate official name.
- MOL Charisma (Q52375662): the "Mol Charisma" name has two start dates.
- MOL Courage (Q52375668): "Mol Courage" and "MOL Courage" are both official names.
- NYK Vega, NYK Vesta, NYK Virgo: two lengths each (338 and 338.17 m).

## Not covered
- ITU: 23 ships checked before it refused further requests; 161 not checked.
- ClassNK, which classes most of the fleet, refused scripted searches.
- Six Seaspan B-class ships (9685322, 9685334, 9685346, 9685358, 9713349, 9713363): on ONE's list, but Wikidata shows HMM from the HMM fleet list. Left as is.
- Owners were not reviewed.

The counts and tables below assume batch 2 has run.

## Where to fill the gaps

DNV, US Coast Guard PSIX and EU MRV were already queried by script, ClassNK refused scripted searches, and ITU was checked for 23 ships only. The other sources are untried. Each ship table below adds its class society's register.

| Missing or unsourced | Ships missing / unsourced | Where to look |
|---|---|---|
| flag | 2 / 24 | [Equasis](https://www.equasis.org) history; Paris or Tokyo MoU inspections |
| call sign | 35 / 13 | [ITU ship stations](https://www.itu.int/mmsapp/ShipStation/list), by name; Equasis |
| port | 7 / 15 | Class register; EU MRV; ONE certificate |
| MMSI | 137 / 31 | ITU ship stations, by name or call sign (not IMO), in a browser; Equasis |
| GT | 0 / 25 | Equasis; class register |
| NT | 3 / 0 | Class register |
| TEU | 3 / 7 | ONE fleet list; owner fleet list |
| length | 13 / 43 | Class register; US Coast Guard PSIX |
| width/beam | 100 / 50 | Class register; shipbuilder release |
| deadweight | 49 / 33 | Equasis; class register; PSIX |
| built | 0 / 0 | Class register; Equasis |
| builder | 64 / 95 | Class register; shipbuilder or owner delivery release |
| yard no. | 109 / 52 | Class register; shipbuilder release |

## Ships with gaps (183 of 184)

"No reference" is a value on Wikidata that no source was found to confirm. Service entry dates (P729) are not listed; most are unsourced, and class registers or delivery releases may give them.
Operator rests on ONE's own list for every ship added, and TEU and most net tonnages do too.

### ClassNK (111)

[ClassNK Register of Ships](https://www.classnk.or.jp/register/regships/regships.aspx), search by IMO in a browser.

| Ship | IMO | Missing | No reference | Needs second source |
|---|---|---|---|---|
| Alexandria Bridge | 9409039 | MMSI, yard no. | TEU, length, width/beam, deadweight, builder |  |
| Arica Bridge | 9451484 | call sign, MMSI, builder, yard no. | length, width/beam, deadweight |  |
| Athens Bridge | 9409053 | builder, yard no. | flag, MMSI, length, width/beam, deadweight |  |
| Bai Chay Bridge | 9463346 | MMSI, width/beam, yard no. | flag, call sign, builder |  |
| Bangkok Bridge | 9463279 | builder, yard no. | flag, MMSI, width/beam, deadweight |  |
| Bay Bridge | 9463267 | builder, yard no. | MMSI, width/beam |  |
| Bear Mountain Bridge | 9463293 | yard no. | flag, MMSI, length, width/beam, builder |  |
| Brooklyn Bridge | 9458999 | call sign, MMSI, yard no. | GT, width/beam, builder |  |
| Callao Bridge | 9451496 | call sign, MMSI, builder, yard no. | length, width/beam, deadweight |  |
| Los Andes Bridge | 9451472 | port, builder, yard no. | flag, call sign, MMSI, length, width/beam, deadweight |  |
| MOL Charisma | 9321249 | width/beam, yard no. | MMSI, builder |  |
| MOL Courage | 9321263 | MMSI, width/beam, yard no. | builder |  |
| MOL Endowment | 9333852 | call sign, MMSI, width/beam, deadweight, yard no. | length, builder |  |
| MOL Experience | 9333838 | call sign, MMSI, width/beam, yard no. | builder |  |
| MOL Explorer | 9333826 | call sign, MMSI, width/beam, yard no. | length, builder |  |
| MOL Proficiency | 9403619 | MMSI, width/beam, deadweight | builder, yard no. |  |
| Mol Celebration | 9321251 | builder, yard no. | MMSI, width/beam |  |
| Mol Creation | 9321237 | builder, yard no. | MMSI, width/beam, deadweight |  |
| Mol Earnest | 9333840 | builder, yard no. | flag, MMSI, width/beam, deadweight | flag: ONE says Liberia |
| NYK Constellation | 9337626 | call sign, MMSI, width/beam, yard no. | builder |  |
| NYK Daedalus | 9337614 | MMSI, width/beam, deadweight, yard no. | builder |  |
| NYK Demeter | 9337664 | MMSI, width/beam | length, deadweight, builder, yard no. |  |
| NYK Diana | 9337688 | width/beam, yard no. | MMSI, length, builder |  |
| NYK Fuji | 9482938 | width/beam, deadweight, yard no. | flag, call sign, MMSI, length, builder |  |
| NYK Fushimi | 9487964 | MMSI, width/beam | flag, length, deadweight, builder, yard no. |  |
| NYK Futago | 9487524 | MMSI, width/beam | flag, length, deadweight, builder, yard no. |  |
| NYK Isabel | 9387437 | MMSI, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| NYK Meteor | 9337638 | width/beam, yard no. | MMSI, builder |  |
| NYK Nebula | 9337640 | MMSI, width/beam, yard no. | builder |  |
| NYK Oceanus | 9312975 | width/beam | builder, yard no. |  |
| NYK Orion | 9312999 | width/beam | builder, yard no. |  |
| NYK Paula | 9419632 | MMSI, builder, yard no. | call sign, port, TEU, width/beam, deadweight |  |
| NYK Remus | 9416965 | MMSI, width/beam, deadweight, yard no. | builder |  |
| NYK Rigel | 9416977 | MMSI, width/beam, yard no. | builder | flag (ONE only) |
| NYK Romulus | 9416989 | MMSI, width/beam, yard no. | builder |  |
| NYK Rumina | 9416991 | MMSI, yard no. | TEU, length, width/beam, builder |  |
| NYK Silvia | 9419656 | call sign, MMSI, width/beam | length, deadweight, builder, yard no. |  |
| NYK Vega | 9312781 | width/beam, yard no. | builder |  |
| NYK Venus | 9312793 | width/beam |  |  |
| NYK Vesta | 9312808 | width/beam | MMSI, builder |  |
| NYK Virgo | 9312810 | width/beam |  |  |
| Nyk Furano | 9487952 | port, builder, yard no. | flag, call sign, MMSI, length, width/beam, deadweight |  |
| Nyk Joanna | 9387449 | builder, yard no. | port, MMSI, width/beam |  |
| Nyk Laura | 9406752 | MMSI, builder, yard no. | GT, width/beam |  |
| ONE Altair | 9468308 | MMSI, width/beam, yard no. | builder |  |
| ONE Aquila | 9806043 | call sign, MMSI, width/beam | port, builder, yard no. |  |
| ONE Blue Jay | 9741372 | MMSI, width/beam | port, GT, length, builder, yard no. |  |
| ONE Brazil | 9495038 | call sign, MMSI, builder, yard no. | width/beam, deadweight |  |
| ONE Clara | 9355408 | builder, yard no. | MMSI, width/beam |  |
| ONE Columba | 9806055 | call sign, MMSI, width/beam | builder, yard no. |  |
| ONE Competence | 9339662 | MMSI, width/beam, yard no. | port, builder |  |
| ONE Continuity | 9388352 | MMSI, width/beam | builder, yard no. |  |
| ONE Contribution | 9629914 | MMSI, width/beam, yard no. | builder | flag (ONE only) |
| ONE Cygnus | 9806081 | MMSI, width/beam | port, GT, builder, yard no. |  |
| ONE Daniella | 9355410 | builder, yard no. | flag, call sign, MMSI, GT, width/beam |  |
| ONE Diamond | 9360609 | builder, yard no. | MMSI, width/beam, deadweight |  |
| ONE Durban | 9567673 | MMSI, deadweight, builder, yard no. | GT, width/beam |  |
| ONE Eagle | 9741396 | call sign, MMSI, width/beam | GT, length, builder, yard no. |  |
| ONE Falcon | 9741425 |  | port, MMSI, width/beam, builder, yard no. |  |
| ONE George Washington | 9302073 | call sign, MMSI, width/beam, yard no. | builder | flag (ONE only) |
| ONE Grus | 9806067 | MMSI, width/beam | port, GT, length, builder, yard no. |  |
| ONE Hamburg | 9395159 | MMSI, width/beam, deadweight | builder, yard no. |  |
| ONE Hannover | 9302138 | call sign, MMSI, width/beam | builder |  |
| ONE Harbour | 9302152 | width/beam, deadweight | builder, yard no. |  |
| ONE Hawk | 9741413 | MMSI, width/beam | flag, GT, length, deadweight, builder, yard no. | flag: ONE says Liberia |
| ONE Helsinki | 9588081 | MMSI, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| ONE Hong Kong | 9395161 | MMSI, yard no. | TEU, width/beam |  |
| ONE Honolulu | 9588079 | MMSI, deadweight, yard no. | length, width/beam, builder |  |
| ONE Humen | 9302164 | call sign, MMSI, width/beam | builder, yard no. |  |
| ONE Mackinac | 9689603 | MMSI, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| ONE Madrid | 9805453 | MMSI, width/beam, builder, yard no. |  | flag (ONE only) |
| ONE Maestro | 9415727 | call sign, MMSI, builder, yard no. | GT, width/beam |  |
| ONE Magnificence | 9424900 | MMSI, width/beam, deadweight, builder, yard no. |  |  |
| ONE Manchester | 9706748 | MMSI, width/beam, builder, yard no. |  |  |
| ONE Maneuver | 9475648 | call sign, MMSI, builder, yard no. | GT, length, width/beam, deadweight |  |
| ONE Manhattan | 9689615 | MMSI, width/beam, yard no. | GT, builder |  |
| ONE Marvel | 9475612 | call sign, MMSI, width/beam, yard no. | builder |  |
| ONE Matrix | 9424924 | MMSI, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| ONE Maxim | 9424936 | MMSI, builder, yard no. | GT, TEU, width/beam |  |
| ONE Meishan | 9805465 | builder, yard no. | MMSI, GT, width/beam, deadweight |  |
| ONE Milano | 9757187 | call sign, MMSI, builder, yard no. | width/beam, deadweight |  |
| ONE Modern | 9475636 | MMSI, width/beam, yard no. | builder | flag (ONE only) |
| ONE Monaco | 9757204 |  | MMSI, width/beam, deadweight, builder, yard no. |  |
| ONE Munchen | 9706750 | call sign, MMSI, width/beam, deadweight, builder, yard no. | GT, length |  |
| ONE Olympus | 9312987 | width/beam | builder, yard no. |  |
| ONE Orpheus | 9313008 | MMSI, width/beam | builder, yard no. |  |
| ONE Owl | 9741449 | call sign, MMSI, width/beam, builder, yard no. |  | flag (ONE only) |
| ONE Pearl River | 9444986 | call sign, MMSI | length, width/beam, deadweight, builder, yard no. |  |
| ONE Premium | 9444261 | MMSI | GT, TEU, length, width/beam, deadweight, builder, yard no. |  |
| ONE Presence | 9444273 | width/beam, deadweight | flag, call sign, MMSI, GT, length, builder, yard no. |  |
| ONE San Diego | 9560376 | MMSI, width/beam | builder, yard no. | flag (ONE only) |
| ONE Theseus | 9356701 | call sign, MMSI, width/beam, yard no. | builder |  |
| ONE Triton | 9356713 | MMSI, width/beam | length, builder, yard no. |  |
| ONE Wren | 9784776 | MMSI, width/beam, deadweight | GT, length, builder, yard no. |  |
| One Apus | 9806079 |  | port, MMSI, width/beam, deadweight, builder, yard no. |  |
| One Arcadia | 9468310 | call sign, MMSI, builder, yard no. | port, width/beam |  |
| One Commitment | 9629902 | builder, yard no. | MMSI |  |
| One Cosmos | 9388340 | MMSI | call sign, port, TEU, length, width/beam, deadweight, builder, yard no. | flag: ONE says Singapore |
| One Hammersmith | 9395147 | MMSI, width/beam, yard no. | builder |  |
| One Hangzhou Bay | 9566394 | MMSI, yard no. |  |  |
| One Hanoi | 9588093 | MMSI, builder, yard no. |  |  |
| One Henry Hudson | 9302176 | MMSI, width/beam, yard no. | builder | flag (ONE only) |
| One Houston | 9566382 | MMSI, yard no. | builder |  |
| One Humber | 9302140 | call sign, MMSI, width/beam | builder, yard no. |  |
| One Majesty | 9424912 | MMSI, width/beam, yard no. | builder |  |
| One Minato | 9805477 | MMSI, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| One Stork | 9784788 | MMSI, width/beam | builder, yard no. |  |
| Penang Bridge | 9470753 |  | MMSI, length, width/beam, deadweight, builder, yard no. |  |
| San Francisco Bridge | 9560364 | port | MMSI, builder, yard no. |  |
| Seattle Bridge | 9560352 | call sign, MMSI | builder, yard no. |  |
| Swan River Bridge | 9550395 | MMSI, width/beam, deadweight, yard no. | flag, call sign, builder |  |

### Lloyd's Register (29)

[Lloyd's Register](https://www.lr.org) ship search, in a browser.

| Ship | IMO | Missing | No reference | Needs second source |
|---|---|---|---|---|
| ONE Amazon | 9937323 | port, MMSI, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| ONE Crane | 9741401 | MMSI, width/beam | length, deadweight, builder, yard no. |  |
| ONE Ibis | 9741384 | MMSI, width/beam | length, builder, yard no. |  |
| ONE Magdalena | 9937347 | MMSI, width/beam, builder, yard no. |  | flag (ONE only) |
| ONE Millau | 9706736 | MMSI, width/beam, deadweight, builder, yard no. |  |  |
| ONE Mission | 9475650 | MMSI, width/beam, builder, yard no. |  | flag (ONE only) |
| ONE Orinoco | 9937311 | flag, call sign, port, MMSI, length, width/beam, deadweight, builder, yard no. |  |  |
| ONE Parana | 9937335 | flag, call sign, port, MMSI, width/beam, deadweight, builder, yard no. |  |  |
| ONE Sapphire | 9976707 | MMSI | flag, length, width/beam, deadweight, builder, yard no. |  |
| ONE Satisfaction | 1023035 | length, width/beam, deadweight, builder, yard no. |  |  |
| ONE Serenity | 1023102 | length, width/beam, deadweight, builder, yard no. |  |  |
| ONE Shine | 1023047 | length, width/beam, deadweight, builder, yard no. |  |  |
| ONE Simplicity | 1023114 | MMSI, length, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| ONE Sincerity | 9976185 | MMSI | flag, length, width/beam, deadweight, builder, yard no. |  |
| ONE Singapore | 9976173 |  | MMSI, width/beam, builder, yard no. |  |
| ONE Solidarity | 1023059 | width/beam, builder, yard no. |  |  |
| ONE Strength | 9976719 | MMSI, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| ONE Success | 1023061 | length, width/beam, deadweight, builder, yard no. |  |  |
| ONE Summit | 1023126 | width/beam, deadweight, builder, yard no. |  |  |
| ONE Superior | 1023073 | length, width/beam, deadweight, builder, yard no. |  |  |
| ONE Symphony | 1023138 | length, width/beam, deadweight, builder, yard no. |  |  |
| ONE Synergy | 9976197 | MMSI, length, width/beam, deadweight, builder, yard no. |  | flag (ONE only) |
| ONE Treasure | 9773222 | MMSI, width/beam, deadweight, yard no. | flag, length, builder | flag: ONE says Liberia |
| ONE Triumph | 9769271 | call sign, MMSI, width/beam, deadweight, yard no. | GT, builder |  |
| ONE Trust | 9769283 | call sign, MMSI, width/beam, deadweight, yard no. | builder |  |
| ONE Truth | 9773210 | MMSI, deadweight | width/beam, builder, yard no. |  |
| Zenith Lumos | 9864215 | builder, yard no. | MMSI, width/beam, deadweight |  |
| Zephyr Lumos | 9864227 | MMSI, deadweight, builder, yard no. | width/beam |  |
| Zeus Lumos | 9864239 | MMSI, deadweight, yard no. | length, width/beam, builder |  |

### DNV (31)

[DNV Vessel Register](https://vesselregister.dnv.com). Already queried; try the shipbuilder or Equasis for the rest.

| Ship | IMO | Missing | No reference | Needs second source |
|---|---|---|---|---|
| ONE Fantastic | 9936381 | MMSI |  | flag (ONE only) |
| ONE Focus | 9944792 | MMSI | builder, yard no. |  |
| ONE Forever | 9944807 | MMSI | builder, yard no. |  |
| ONE Fortune | 9944819 | MMSI | builder, yard no. |  |
| ONE Forward | 9936422 | MMSI | yard no. |  |
| ONE Freedom | 9934357 | MMSI | builder, yard no. |  |
| ONE Friendship | 9934369 | MMSI, builder, yard no. |  | flag (ONE only) |
| ONE Frontier | 9934383 | MMSI, builder, yard no. |  | flag (ONE only) |
| ONE Fruition | 9934371 | MMSI, builder, yard no. |  | flag (ONE only) |
| ONE Future | 9936393 | MMSI | length |  |
| ONE Infinity | 9933004 | MMSI |  |  |
| ONE Innovation | 9939137 | MMSI | width/beam |  |
| ONE Integrity | 9933119 | MMSI |  |  |
| ONE Intelligence | 9933121 | deadweight | call sign, MMSI, length, width/beam, builder, yard no. |  |
| ONE Readiness | 9952684 | MMSI |  | flag (ONE only) |
| ONE Reassurance | 9952696 | MMSI |  | flag (ONE only) |
| ONE Recognition | 9952701 | MMSI |  |  |
| ONE Recommendation | 9952713 | MMSI | length |  |
| ONE Reinforcement | 9952725 | MMSI |  | flag (ONE only) |
| ONE Reliability | 9952737 | MMSI | length |  |
| ONE Reputation | 9952749 | MMSI |  |  |
| ONE Resilience | 9952751 | MMSI |  | flag (ONE only) |
| ONE Resolution | 9952763 | MMSI |  | flag (ONE only) |
| ONE Responsibility | 9952775 | MMSI |  |  |
| ONE Tradition | 9769300 | call sign, MMSI, width/beam, deadweight, yard no. | builder |  |
| ONE Tribute | 9769295 | call sign, MMSI, width/beam, deadweight, yard no. | builder |  |
| RDO Ace | 9779771 | call sign, MMSI | builder, yard no. |  |
| Seaspan Beacon | 9713337 | MMSI |  |  |
| Seaspan Belief | 9713351 | MMSI | GT |  |
| Seaspan Benefactor | 9739666 | MMSI |  |  |
| Seaspan Beyond | 9739678 | MMSI | GT, deadweight, yard no. |  |

### ABS (7)

[ABS Record](https://ww2.eagle.org), in a browser.

| Ship | IMO | Missing | No reference | Needs second source |
|---|---|---|---|---|
| ONE Ingenuity | 9933016 | MMSI, deadweight, yard no. | length, width/beam, builder |  |
| ONE Inspiration | 9939149 | call sign, MMSI, deadweight, yard no. | length, width/beam, builder |  |
| ONE Sparkle | 9975612 | MMSI, length, width/beam, deadweight, builder, yard no. | flag |  |
| ONE Sphere | 9975624 | MMSI, length, width/beam, deadweight, builder, yard no. | flag |  |
| ONE Spirit | 9975636 | MMSI, length, width/beam, deadweight, builder, yard no. | flag |  |
| ONE Splendour | 9975648 | MMSI, length, width/beam, deadweight, builder, yard no. | flag |  |
| ONE Sprinter | 9975650 | MMSI, width/beam, builder, yard no. |  |  |

### Class not given (5)

Equasis names the class society.

| Ship | IMO | Missing | No reference | Needs second source |
|---|---|---|---|---|
| ONE Motivator | 9475624 | call sign, port, MMSI, width/beam, yard no. | builder | flag (ONE only) |
| ONE Swan | 9741437 | MMSI, width/beam | port, GT, length, deadweight, builder, yard no. |  |
| Seaspan Falcon | 9793909 | NT, TEU | flag, call sign, port, MMSI, GT, width/beam, deadweight, builder, yard no. |  |
| Seaspan Harrier | 9793923 | NT, TEU | flag, call sign, port, MMSI, GT, width/beam, builder, yard no. |  |
| Seaspan Osprey | 9786736 | MMSI, NT, TEU, width/beam, deadweight, builder, yard no. | flag, call sign, port, GT |  |

No gaps (1): ONE Atlas.

## Ships needing a charter source before they can be added (115)

ONE lists these, but their names do not show that ONE operates them. A charter disclosure naming ONE would settle each. Splash247 or company releases may report fixtures.

**HMM and Hyundai** (8). HMM's fleet page: Hmm Goodwill (9347607), Hmm Integral (9347592), Hyundai Earth (9725110), Hyundai Jupiter (9725134), Hyundai Mars (9725122), Hyundai Neptune (9725158), Hyundai Pluto (9725160), Hyundai Saturn (9725146).

**Seaspan** (14). Seaspan fleet list and reports: Seaspan Adonis (9468293), Seaspan Beacon (9713337), Seaspan Beauty (9713349), Seaspan Belief (9713351), Seaspan Bellwether (9713363), Seaspan Benefactor (9739666), Seaspan Beyond (9739678), Seaspan Bravo (9685322), Seaspan Breeze (9685358), Seaspan Brightness (9685346), Seaspan Brilliance (9685334), Seaspan Kyoto (9492696), Seaspan Osaka (9486116), Seaspan Tokyo (9494280).

**Navios** (5). Navios Partners fleet list: Navios Chrysalis (9345960), Navios Cyan (1072684), Navios Domino (9478494), Navios Lapis (9431680), Navios Verde (9324863).

**Other lines' names** (10). That line's fleet page: Ren Jian 10 (9326744), Ren Jian 20 (9464699), Sinar Bukittinggi (9942299), Sinar Sumatera (1015375), Spil Kartini (9353266), Svendborg (9454230), Wan Hai 331 (9951355), X-Press Elbe (9483669), X-Press Kailash (9348912), Zhong Gu Shan Dong (9333060).

**All others** (78). Owner or manager fleet list (Costamare, Global Ship Lease, Danaos, MPC, Schulte and so on); Equasis for the manager: Acx Crystal (9360611), Acx Pearl (9360623), Addison (9337250), Admiral Moon (9437220), Admiral Sun (9437244), Argus (9262716), Aries (9262728), As Susanna (9410296), Asiatic Pride (9404730), Ballata (9327578), Bf Giant (9442172), Bf Hamburg (9332860), Bright Fuji (9989833), Bright Sakura (9989807), Brighton (9332846), Cap Andreas (9629445), Cape Ferrol (9359325), Carl Schulte (9665683), Charlotte Schulte (9665657), Chattanooga (9611034), Conti Contessa (9293806), Conti Cortesia (9293753), Conti Crystal (9293820), Corneille (9409170), Dalian (9391268), Daphne (9298648), Delphinus C (9337652), Emerald Tower (9618288), Emmanuel P (9290127), Erasmus Future (1032464), Erasmus Ninja (9339583), Esperance (9491484), Essence (9491496), Gialova (9400306), Greenhouse (9926245), Gsl Chloe (9506382), Gsl Mercer (9337274), Hans Schulte (9531909), Hansa Asia (9459400), Hedwig Schulte (9535149), Hsl Nike (9301457), Irenes Rally (9964156), Ithaca (9968449), Kalamazoo (9611058), Kingston (9389693), Langeness (9944778), Lorraine (9311763), Maria C (9406764), Marielyst (9448669), Marina One (9360269), Martinique (9314985), Mh Green (9817353), Mito (9319571), Nagoya Tower (9233844), Ningsih (9273959), Nobility (9459101), Pelican (9626560), Phoebe (9926233), Rdo Ace (9779771), Rdo Endeavour (9302102), Rita (9301988), Ruby Tower (9618276), San Francisco (9225615), Sapphire Tower (9618290), Sc Houston (9445904), Seabreeze (9472579), Smooth Wind (9550383), Songa Success (9472581), Spirit Of Dubai (9366512), Tallahassee (9611046), Vivaldi (9429326), Wide Alpha (9694529), Wide Hotel (9694593), Xiamen (9318151), Zeal Lumos (9864241), Zenith Lumos (9864215), Zephyr Lumos (9864227), Zeus Lumos (9864239).
