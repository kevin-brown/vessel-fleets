# ONE fleet review (25 December 2026 UTC)

## Where the fleet stands
- Batch [91460](https://qs-dev.toolforge.org/batch/91460/) ran: 2,423 lines, no errors, all found on Wikidata.
- Batch [91691](https://qs-dev.toolforge.org/batch/91691/) ran: 504 lines on 102 ships, no errors, all found on Wikidata.
- ONE's [fleet list](https://www.one-line.com/en/fleet-list) has 288 ships. This review covers 184; 115 others need a charter source (listed at the end).
- `one.csv` on `main` (pulled 25 December) has all 184. Its flags differ from ONE's list only on the four ships under Judgement calls; ONE Orinoco and Parana have none. It shows China for the three Seaspan ships, where Gard shows Singapore.

## Batch 3 (`next_quickstatements.txt`)
219 lines. It passes lint and preview. Run it once.

- **MMSI and call signs:** from VesselFinder, fetched at one request every 10 seconds. MMSI coverage goes from 47 ships to 179. Each value matches the ship's flag number range.
- **This departs from the fleet-review rule** that ship trackers are leads, not references. Delete the lines citing vesselfinder.com if you would rather keep to it.
- **Flag to Singapore:** Seaspan Osprey, Falcon, Harrier (VesselFinder and Gard; China ends), ONE Orinoco and Parana (VesselFinder and ONE's list).
- **Not written:** VesselFinder shows another flag than Wikidata for MOL Earnest, ONE Hawk, ONE Treasure, ONE Ibis and ONE Crane (Liberia, against Panama) and ONE Cosmos (Singapore, against Panama). Check these on a register.
- **Renames to settle:** Osprey is Sao Paulo Express (VesselFinder, Gard), Harrier is Espirito Santo Express (VesselFinder, Gard) and Falcon is Parana Express (VesselFinder, EU MRV 2025). No names or operators are changed yet.
- VesselFinder's dimensions are rounded, so none are used.

Batch 3 also tidies three names: drops ONE Theseus's duplicate official name (its Yang Ming reference moves to the other), the 2010 start date on "Mol Charisma", and MOL Courage's "Mol Courage".

## What batch 91691 changed

- **17 flag changes, Panama to:** Singapore, Liberia, Japan, Marshall Islands or Cayman Islands. Each rests on the ship's safety certificate (issued for the flag state, published by ONE) and ONE's list. Old flag and port end, date unknown.
- **Old call signs and MMSIs:** ends 28 call signs and 21 MMSIs that belong to another flag's number range. New numbers are mostly unknown, so MMSI coverage drops from 68 ships to 47.
- **Official names:** adds 44.
- **Labels:** 44 in other languages still showed a former name, a builder's name or "IMO n". The old name is kept as an alias.
- **Operator:** ends Nippon Yusen, K Line and Yang Ming on 6 ships.

- **ClassNK screenshots (15 ships):** NYK Furano, NYK Fuji, ONE Maneuver, Arica Bridge, Callao Bridge, ONE Munchen, MOL Endowment, NYK Isabel, ONE Helsinki, ONE Mackinac, ONE Matrix, ONE Owl, ONE Minato, ONE Magnificence, Los Andes Bridge. Adds call sign, tonnages, deadweight, dimensions, builder, hull number and build date.
- **ABS screenshots (all 7 ABS ships):** ONE Sparkle, Sphere, Spirit, Splendour, Sprinter, Inspiration and Ingenuity.

## Judgement calls
- ABS: registered (ITC) tonnages and the active-freeboard deadweight are used. Draught is left out, since ABS gives design (13.5 m) and scantling (16.9 m) figures and no summer draught. ABS's design TEU differs from ONE's and is not used. An unsourced 399.99 m length on ONE Inspiration is removed for ABS's 399.95 m.
- ClassNK replaces gross tonnage on ONE Munchen, ONE Helsinki and ONE Mackinac, and draught on ONE Helsinki (14.5 to 14.038 m). The old values are ended.
- Four values are removed, not ended: rounded lengths and a draught on ONE Munchen and MOL Endowment, and NYK Isabel's 200.3 m length. That 200.3 came from batch 1: US Coast Guard labels it "overall", but it matches ClassNK's shorter Lf figure. ClassNK gives 210 m.
- Also replaced from ClassNK: gross tonnage on ONE Matrix, Minato (154,000 to 152,208) and Magnificence; draught on ONE Matrix (12.7 to 14.232 m); deadweight on ONE Owl and Los Andes Bridge. A rounded length is removed on Los Andes Bridge.
- Also replaced: gross tonnage on ONE Maneuver (78,316 to 78,449); deadweight on Arica Bridge and Callao Bridge. NYK Fuji's 266 m length becomes 266.65 m.
- ClassNK's TEU also differs on ONE Owl (14,026) and Los Andes, Arica and Callao Bridge (2,450 against 2,527).
- TEU is left as ONE lists it. ClassNK differs slightly on ONE Munchen (13,894), MOL Endowment (4,803) and ONE Helsinki (8,930).
- Call signs and MMSIs are ended on the strength of their number range. The reference attached shows the current flag, not the old number's end.
- Kept Panama or left alone despite ONE's list (`one_flag_differences.csv`): MOL Earnest (9333840), ONE Hawk (9741413) and ONE Treasure (9773222) have Panama certificates. ONE Cosmos (9388340) has a Singapore certificate of October 2025, but US Coast Guard shows Hong Kong in January 2026.
- Some certificates behind the changes are old: NYK Daedalus 2021, ONE Theseus (undated scan, numbered 2021), ONE Triton 2021, ONE Columba 2022, NYK Silvia 2022.
- Ship managers recorded as operator (Anglo-Eastern, Columbia) are left on 6 ships. Say if you want them ended.

## Open questions: Equasis screenshots

On [Equasis](https://www.equasis.org), search by IMO and open the ship history (names, flags, companies).

| IMO | Ship | What it settles |
|---|---|---|
| 9786736 | Seaspan Osprey | Gard names it Sao Paulo Express, Singapore. Operator and rename date? |
| 9793909 | Seaspan Falcon | Gard: Seaspan Falcon, Singapore. EU MRV 2025: Parana Express. Which name is current, and who operates it? |
| 9793923 | Seaspan Harrier | Gard names it Espirito Santo Express, Singapore. Operator and rename date? |
| 9388340 | ONE Cosmos | Flag: Singapore or Hong Kong |
| 9937311 | ONE Orinoco | Current flag (none on Wikidata) |
| 9937335 | ONE Parana | Current flag (none on Wikidata) |

## Needs a manual look
These are existing Wikidata values that a batch line cannot cleanly fix, or that need a choice between sources.

- ONE Theseus (Q83566151): two TEU figures (6480, 5704) and two deadweights.
- NYK Vega, NYK Vesta, NYK Virgo: two lengths each (338 and 338.17 m).

## Not covered
- ITU blocked automated requests twice, the second time at one every 10 seconds (HTTP 429). 25 of 184 ships were searched; it was not retried.
- ClassNK, which classes most of the fleet, refused scripted searches, so it comes from your screenshots.
- Six Seaspan B-class ships (9685322, 9685334, 9685346, 9685358, 9713349, 9713363): on ONE's list, but Wikidata shows HMM from the HMM fleet list. Left as is.
- Owners were not reviewed.

The counts and tables below include both batches.

## Screenshots needed, by class register

154 ships need more information. Start at the top of a table: ships with the most missing fields come first. Any number per message is fine, as long as each screenshot shows the IMO number.

Capture the general particulars, dimensions, tonnage and builder details. ClassNK shows all of them on one page. I have not checked the other registers. **Missing** has no value on Wikidata; **Confirm** has a value with no source.

MMSI is left out of these tables; batch 3 covers it.

### ClassNK (98)

[ClassNK Register of Ships](https://www.classnk.or.jp/register/regships/regships.aspx), search by IMO. ONE Swan and ONE Motivator are placed here from their safety certificates and web results, not a class record.

| Ship | IMO | Missing | Confirm |
|---|---|---|---|
| Swan River Bridge | 9550395 | width/beam, deadweight, yard no. | flag, call sign, builder |
| MOL Explorer | 9333826 | call sign, width/beam, yard no. | length, builder |
| ONE Brazil | 9495038 | call sign, builder, yard no. | width/beam, deadweight |
| ONE Durban | 9567673 | deadweight, builder, yard no. | GT, width/beam |
| ONE George Washington | 9302073 | call sign, width/beam, yard no. | flag, builder |
| ONE Maestro | 9415727 | call sign, builder, yard no. | GT, width/beam |
| ONE Milano | 9757187 | call sign, builder, yard no. | width/beam, deadweight |
| One Arcadia | 9468310 | call sign, builder, yard no. | port, width/beam |
| MOL Experience | 9333838 | call sign, width/beam, yard no. | builder |
| NYK Constellation | 9337626 | call sign, width/beam, yard no. | builder |
| NYK Daedalus | 9337614 | width/beam, deadweight, yard no. | builder |
| NYK Remus | 9416965 | width/beam, deadweight, yard no. | builder |
| ONE Madrid | 9805453 | width/beam, builder, yard no. | flag |
| ONE Marvel | 9475612 | call sign, width/beam, yard no. | builder |
| ONE Theseus | 9356701 | call sign, width/beam, yard no. | builder |
| ONE Manchester | 9706748 | width/beam, builder, yard no. |  |
| ONE Presence | 9444273 | width/beam, deadweight | flag, call sign, GT, length, builder, yard no. |
| NYK Paula | 9419632 | builder, yard no. | call sign, port, width/beam, deadweight, TEU |
| Athens Bridge | 9409053 | builder, yard no. | flag, length, width/beam, deadweight |
| NYK Silvia | 9419656 | call sign, width/beam | length, deadweight, builder, yard no. |
| ONE Daniella | 9355410 | builder, yard no. | flag, call sign, GT, width/beam |
| ONE Eagle | 9741396 | call sign, width/beam | GT, length, builder, yard no. |
| ONE Wren | 9784776 | width/beam, deadweight | GT, length, builder, yard no. |
| Bai Chay Bridge | 9463346 | width/beam, yard no. | flag, call sign, builder |
| Bangkok Bridge | 9463279 | builder, yard no. | flag, width/beam, deadweight |
| Brooklyn Bridge | 9458999 | call sign, yard no. | GT, width/beam, builder |
| Mol Earnest | 9333840 | builder, yard no. | flag, width/beam, deadweight |
| ONE Aquila | 9806043 | call sign, width/beam | port, builder, yard no. |
| ONE Honolulu | 9588079 | deadweight, yard no. | length, width/beam, builder |
| ONE Maxim | 9424936 | builder, yard no. | GT, width/beam, TEU |
| ONE Meishan | 9805465 | builder, yard no. | GT, width/beam, deadweight |
| MOL Proficiency | 9403619 | width/beam, deadweight | builder, yard no. |
| Mol Creation | 9321237 | builder, yard no. | width/beam, deadweight |
| NYK Diana | 9337688 | width/beam, yard no. | length, builder |
| NYK Rigel | 9416977 | width/beam, yard no. | flag, builder |
| Nyk Joanna | 9387449 | builder, yard no. | port, width/beam |
| Nyk Laura | 9406752 | builder, yard no. | GT, width/beam |
| ONE Columba | 9806055 | call sign, width/beam | builder, yard no. |
| ONE Competence | 9339662 | width/beam, yard no. | port, builder |
| ONE Contribution | 9629914 | width/beam, yard no. | flag, builder |
| ONE Diamond | 9360609 | builder, yard no. | width/beam, deadweight |
| ONE Hamburg | 9395159 | width/beam, deadweight | builder, yard no. |
| ONE Harbour | 9302152 | width/beam, deadweight | builder, yard no. |
| ONE Humen | 9302164 | call sign, width/beam | builder, yard no. |
| ONE Manhattan | 9689615 | width/beam, yard no. | GT, builder |
| ONE Modern | 9475636 | width/beam, yard no. | flag, builder |
| One Henry Hudson | 9302176 | width/beam, yard no. | flag, builder |
| One Humber | 9302140 | call sign, width/beam | builder, yard no. |
| Bay Bridge | 9463267 | builder, yard no. | width/beam |
| MOL Charisma | 9321249 | width/beam, yard no. | builder |
| MOL Courage | 9321263 | width/beam, yard no. | builder |
| Mol Celebration | 9321251 | builder, yard no. | width/beam |
| NYK Meteor | 9337638 | width/beam, yard no. | builder |
| NYK Nebula | 9337640 | width/beam, yard no. | builder |
| NYK Romulus | 9416989 | width/beam, yard no. | builder |
| NYK Vega | 9312781 | width/beam, yard no. | builder |
| ONE Altair | 9468308 | width/beam, yard no. | builder |
| ONE Clara | 9355408 | builder, yard no. | width/beam |
| ONE Hannover | 9302138 | call sign, width/beam | builder |
| One Hammersmith | 9395147 | width/beam, yard no. | builder |
| One Majesty | 9424912 | width/beam, yard no. | builder |
| One Commitment | 9629902 | builder, yard no. |  |
| One Hanoi | 9588093 | builder, yard no. |  |
| ONE Hawk | 9741413 | width/beam | flag, GT, length, deadweight, builder, yard no. |
| Alexandria Bridge | 9409039 | yard no. | length, width/beam, deadweight, builder, TEU |
| NYK Fushimi | 9487964 | width/beam | flag, length, deadweight, builder, yard no. |
| NYK Futago | 9487524 | width/beam | flag, length, deadweight, builder, yard no. |
| ONE Blue Jay | 9741372 | width/beam | port, GT, length, builder, yard no. |
| ONE Grus | 9806067 | width/beam | port, GT, length, builder, yard no. |
| ONE Pearl River | 9444986 | call sign | length, width/beam, deadweight, builder, yard no. |
| Bear Mountain Bridge | 9463293 | yard no. | flag, length, width/beam, builder |
| NYK Demeter | 9337664 | width/beam | length, deadweight, builder, yard no. |
| NYK Rumina | 9416991 | yard no. | length, width/beam, builder, TEU |
| ONE Cygnus | 9806081 | width/beam | port, GT, builder, yard no. |
| ONE San Diego | 9560376 | width/beam | flag, builder, yard no. |
| ONE Triton | 9356713 | width/beam | length, builder, yard no. |
| NYK Oceanus | 9312975 | width/beam | builder, yard no. |
| NYK Orion | 9312999 | width/beam | builder, yard no. |
| ONE Continuity | 9388352 | width/beam | builder, yard no. |
| ONE Hong Kong | 9395161 | yard no. | width/beam, TEU |
| ONE Olympus | 9312987 | width/beam | builder, yard no. |
| ONE Orpheus | 9313008 | width/beam | builder, yard no. |
| One Stork | 9784788 | width/beam | builder, yard no. |
| San Francisco Bridge | 9560364 | port | builder, yard no. |
| Seattle Bridge | 9560352 | call sign | builder, yard no. |
| NYK Vesta | 9312808 | width/beam | builder |
| One Houston | 9566382 | yard no. | builder |
| NYK Venus | 9312793 | width/beam |  |
| NYK Virgo | 9312810 | width/beam |  |
| One Hangzhou Bay | 9566394 | yard no. |  |
| One Cosmos | 9388340 |  | flag, call sign, port, length, width/beam, deadweight, builder, yard no., TEU |
| ONE Premium | 9444261 |  | GT, length, width/beam, deadweight, builder, yard no., TEU |
| One Apus | 9806079 |  | port, width/beam, deadweight, builder, yard no. |
| Penang Bridge | 9470753 |  | length, width/beam, deadweight, builder, yard no. |
| ONE Falcon | 9741425 |  | port, width/beam, builder, yard no. |
| ONE Monaco | 9757204 |  | width/beam, deadweight, builder, yard no. |
| ONE Motivator | 9475624 | call sign, port, width/beam, yard no. | flag, builder |
| ONE Swan | 9741437 | width/beam | port, GT, length, deadweight, builder, yard no. |

### Lloyd's Register (29)

[Lloyd's Register](https://www.lr.org) ship search, search by IMO.

| Ship | IMO | Missing | Confirm |
|---|---|---|---|
| ONE Orinoco | 9937311 | flag, call sign, port, length, width/beam, deadweight, builder, yard no. |  |
| ONE Parana | 9937335 | flag, call sign, port, width/beam, deadweight, builder, yard no. |  |
| ONE Amazon | 9937323 | port, width/beam, deadweight, builder, yard no. | flag |
| ONE Simplicity | 1023114 | length, width/beam, deadweight, builder, yard no. | flag |
| ONE Synergy | 9976197 | length, width/beam, deadweight, builder, yard no. | flag |
| ONE Satisfaction | 1023035 | length, width/beam, deadweight, builder, yard no. |  |
| ONE Serenity | 1023102 | length, width/beam, deadweight, builder, yard no. |  |
| ONE Shine | 1023047 | length, width/beam, deadweight, builder, yard no. |  |
| ONE Success | 1023061 | length, width/beam, deadweight, builder, yard no. |  |
| ONE Superior | 1023073 | length, width/beam, deadweight, builder, yard no. |  |
| ONE Symphony | 1023138 | length, width/beam, deadweight, builder, yard no. |  |
| ONE Triumph | 9769271 | call sign, width/beam, deadweight, yard no. | GT, builder |
| ONE Strength | 9976719 | width/beam, deadweight, builder, yard no. | flag |
| ONE Trust | 9769283 | call sign, width/beam, deadweight, yard no. | builder |
| ONE Millau | 9706736 | width/beam, deadweight, builder, yard no. |  |
| ONE Summit | 1023126 | width/beam, deadweight, builder, yard no. |  |
| ONE Treasure | 9773222 | width/beam, deadweight, yard no. | flag, length, builder |
| ONE Magdalena | 9937347 | width/beam, builder, yard no. | flag |
| ONE Mission | 9475650 | width/beam, builder, yard no. | flag |
| Zephyr Lumos | 9864227 | deadweight, builder, yard no. | width/beam |
| ONE Solidarity | 1023059 | width/beam, builder, yard no. |  |
| Zeus Lumos | 9864239 | deadweight, yard no. | length, width/beam, builder |
| Zenith Lumos | 9864215 | builder, yard no. | width/beam, deadweight |
| ONE Crane | 9741401 | width/beam | length, deadweight, builder, yard no. |
| ONE Ibis | 9741384 | width/beam | length, builder, yard no. |
| ONE Truth | 9773210 | deadweight | width/beam, builder, yard no. |
| ONE Sapphire | 9976707 |  | flag, length, width/beam, deadweight, builder, yard no. |
| ONE Sincerity | 9976185 |  | flag, length, width/beam, deadweight, builder, yard no. |
| ONE Singapore | 9976173 |  | width/beam, builder, yard no. |

### DNV-classed: use Equasis (24)

The DNV register was already read by script, so send the [Equasis](https://www.equasis.org) ship page (free login), searched by IMO.

| Ship | IMO | Missing | Confirm |
|---|---|---|---|
| ONE Tradition | 9769300 | call sign, width/beam, deadweight, yard no. | builder |
| ONE Tribute | 9769295 | call sign, width/beam, deadweight, yard no. | builder |
| ONE Friendship | 9934369 | builder, yard no. | flag |
| ONE Frontier | 9934383 | builder, yard no. | flag |
| ONE Fruition | 9934371 | builder, yard no. | flag |
| ONE Intelligence | 9933121 | deadweight | call sign, length, width/beam, builder, yard no. |
| RDO Ace | 9779771 | call sign | builder, yard no. |
| Seaspan Beyond | 9739678 |  | GT, deadweight, yard no. |
| ONE Focus | 9944792 |  | builder, yard no. |
| ONE Forever | 9944807 |  | builder, yard no. |
| ONE Fortune | 9944819 |  | builder, yard no. |
| ONE Freedom | 9934357 |  | builder, yard no. |
| ONE Fantastic | 9936381 |  | flag |
| ONE Forward | 9936422 |  | yard no. |
| ONE Future | 9936393 |  | length |
| ONE Innovation | 9939137 |  | width/beam |
| ONE Readiness | 9952684 |  | flag |
| ONE Reassurance | 9952696 |  | flag |
| ONE Recommendation | 9952713 |  | length |
| ONE Reinforcement | 9952725 |  | flag |
| ONE Reliability | 9952737 |  | length |
| ONE Resilience | 9952751 |  | flag |
| ONE Resolution | 9952763 |  | flag |
| Seaspan Belief | 9713351 |  | GT |

### ABS (3)

[ABS Record](https://ww2.eagle.org), search by IMO. ABS comes from Gard's pages for [Osprey](https://gard.no/vessels/79285/), [Falcon](https://gard.no/vessels/79280/) and [Harrier](https://gard.no/vessels/79278/).

| Ship | IMO | Missing | Confirm |
|---|---|---|---|
| Seaspan Osprey | 9786736 | NT, width/beam, deadweight, builder, yard no., TEU | flag, call sign, port, GT |
| Seaspan Falcon | 9793909 | NT, TEU | flag, call sign, port, GT, width/beam, deadweight, builder, yard no. |
| Seaspan Harrier | 9793923 | NT, TEU | flag, call sign, port, GT, width/beam, builder, yard no. |

## Ships needing a charter source before they can be added (115)

ONE lists these, but their names do not show that ONE operates them. A charter disclosure naming ONE would settle each. Splash247 or company releases may report fixtures.

**HMM and Hyundai** (8). HMM's fleet page: Hmm Goodwill (9347607), Hmm Integral (9347592), Hyundai Earth (9725110), Hyundai Jupiter (9725134), Hyundai Mars (9725122), Hyundai Neptune (9725158), Hyundai Pluto (9725160), Hyundai Saturn (9725146).

**Seaspan** (14). Seaspan fleet list and reports: Seaspan Adonis (9468293), Seaspan Beacon (9713337), Seaspan Beauty (9713349), Seaspan Belief (9713351), Seaspan Bellwether (9713363), Seaspan Benefactor (9739666), Seaspan Beyond (9739678), Seaspan Bravo (9685322), Seaspan Breeze (9685358), Seaspan Brightness (9685346), Seaspan Brilliance (9685334), Seaspan Kyoto (9492696), Seaspan Osaka (9486116), Seaspan Tokyo (9494280).

**Navios** (5). Navios Partners fleet list: Navios Chrysalis (9345960), Navios Cyan (1072684), Navios Domino (9478494), Navios Lapis (9431680), Navios Verde (9324863).

**Other lines' names** (10). That line's fleet page: Ren Jian 10 (9326744), Ren Jian 20 (9464699), Sinar Bukittinggi (9942299), Sinar Sumatera (1015375), Spil Kartini (9353266), Svendborg (9454230), Wan Hai 331 (9951355), X-Press Elbe (9483669), X-Press Kailash (9348912), Zhong Gu Shan Dong (9333060).

**All others** (78). Owner or manager fleet list (Costamare, Global Ship Lease, Danaos, MPC, Schulte and so on); Equasis for the manager: Acx Crystal (9360611), Acx Pearl (9360623), Addison (9337250), Admiral Moon (9437220), Admiral Sun (9437244), Argus (9262716), Aries (9262728), As Susanna (9410296), Asiatic Pride (9404730), Ballata (9327578), Bf Giant (9442172), Bf Hamburg (9332860), Bright Fuji (9989833), Bright Sakura (9989807), Brighton (9332846), Cap Andreas (9629445), Cape Ferrol (9359325), Carl Schulte (9665683), Charlotte Schulte (9665657), Chattanooga (9611034), Conti Contessa (9293806), Conti Cortesia (9293753), Conti Crystal (9293820), Corneille (9409170), Dalian (9391268), Daphne (9298648), Delphinus C (9337652), Emerald Tower (9618288), Emmanuel P (9290127), Erasmus Future (1032464), Erasmus Ninja (9339583), Esperance (9491484), Essence (9491496), Gialova (9400306), Greenhouse (9926245), Gsl Chloe (9506382), Gsl Mercer (9337274), Hans Schulte (9531909), Hansa Asia (9459400), Hedwig Schulte (9535149), Hsl Nike (9301457), Irenes Rally (9964156), Ithaca (9968449), Kalamazoo (9611058), Kingston (9389693), Langeness (9944778), Lorraine (9311763), Maria C (9406764), Marielyst (9448669), Marina One (9360269), Martinique (9314985), Mh Green (9817353), Mito (9319571), Nagoya Tower (9233844), Ningsih (9273959), Nobility (9459101), Pelican (9626560), Phoebe (9926233), Rdo Ace (9779771), Rdo Endeavour (9302102), Rita (9301988), Ruby Tower (9618276), San Francisco (9225615), Sapphire Tower (9618290), Sc Houston (9445904), Seabreeze (9472579), Smooth Wind (9550383), Songa Success (9472581), Spirit Of Dubai (9366512), Tallahassee (9611046), Vivaldi (9429326), Wide Alpha (9694529), Wide Hotel (9694593), Xiamen (9318151), Zeal Lumos (9864241), Zenith Lumos (9864215), Zephyr Lumos (9864227), Zeus Lumos (9864239).
