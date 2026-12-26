# ONE fleet review (25 December 2026 UTC)

## Where the fleet stands
- Batch [92024](https://qs-dev.toolforge.org/batch/92024/) ran: 101 lines correcting capitals in 23 ship names, all found on Wikidata.
- Batch [92015](https://qs-dev.toolforge.org/batch/92015/) ran: 1,507 lines, no errors, all found on Wikidata.
- Batch [91460](https://qs-dev.toolforge.org/batch/91460/) ran: 2,423 lines, no errors, all found on Wikidata.
- Batch [91691](https://qs-dev.toolforge.org/batch/91691/) ran: 504 lines on 102 ships, no errors, all found on Wikidata.
- ONE's [fleet list](https://www.one-line.com/en/fleet-list) has 288 ships. This review covers 184; 96 others still need a charter source (listed at the end).
- `one.csv` on `main` (re-pulled after batch 92271) has 282 ships.

## Older names left as they are
MOL Charisma and Courage have dated names in mixed case ("Mol Charisma", "Apl France", "Mol Comfort", "Apl Poland") that this review did not write.

## Batch 5: operators added (ran)
226 lines on 105 ships ran as batch [92271](https://qs-dev.toolforge.org/batch/92271/), and all are on Wikidata.

13 ships have a charter source:

| Source | Ships |
|---|---|
| [Seaspan operating fleet](https://www.seaspancorp.com/operating-fleet/) | Seaspan Adonis, Beacon, Belief, Benefactor, Beyond, Kyoto, Osaka, Tokyo |
| [Costamare fleet list](https://www.costamare.com/fleet/containership-fleet-list) | Aries, Gialova |
| [MPC Q2 2026 earnings call](https://www.mpc-container.com/files/mfn/4e46548e-f5fe-474f-9cfc-d84a4aaf7ff2/mpcc-q2-2026-earnings-call.pdf) | AS Susanna |
| [Global Ship Lease Q3 2026 results](https://finance.yahoo.com/markets/stocks/articles/global-ship-lease-reports-results-130000370.html) | GSL Mercer, GSL Chloe |

Only the operator is added. Flags, names and other details on the newly added ships are not checked yet.

- **HMM keeps six Seaspan ships** (Beauty, Bellwether, Bravo, Breeze, Brightness, Brilliance). HMM's fleet page lists them, and [trade press](https://hansa.news/hmm-fleet-reaches-1-million-teu/) reports that ONE passed the charter on to HMM. Seaspan's list still names ONE (MOL for Bravo) as its charterer.
- **Argus (9262716) is not changed.** Costamare names ONE as charterer until May 2029, but Yang Ming's fleet page lists Argus as its own operation.
- **GSL Mercer** will also keep Zeaborn Ship Management, a ship manager, as an operator. It has no reference.

**Listed by ONE, no charter source yet (92).** At your direction, ONE is added as operator from its fleet list (last updated 24 December 2026), with that date as point in time, until something more specific turns up.
- 81 existing items get the operator statement.
- 11 ships had no item and are created: ACX Pearl, Bright Fuji, Bright Sakura, Erasmus Future, Greenhouse, Irenes Rally, Ithaca, Phoebe, Sinar Sumatera, Wan Hai 331 and Xiamen.
- RDO Ace and Zenith, Zephyr and Zeus Lumos already name ONE, so nothing is added.

These also keep another current operator, so they appear in two fleets or name a ship manager too:
- Another line: Argus (Yang Ming), Cape Ferrol (MSC), and HMM Goodwill, HMM Integral, Lorraine, Marina One and Seabreeze (HMM).
- A ship manager or other company: BF Giant (Ahrenkiel), Conti Contessa, Cortesia and Crystal (CPO), Daphne and Rita (Döhle), HSL Nike (Zeaborn).

## Batch 6: names, labels and flags (ran)
45 lines on five ships ran as batch [92329](https://qs-dev.toolforge.org/batch/92329/), and all are on Wikidata. Sources are ONE's fleet list and VesselFinder (MMSI and call sign).

| Ship | Flag | Name or label |
|---|---|---|
| Ningsih (9273959) | Indonesia to Liberia | from Spil Ningshi / Cap Melville |
| Conti Cortesia (9293753) | Portugal to Malta | from Lt Cortesia / Cinti Cortesia |
| Esperance (9491484) | Netherlands to Portugal | label from Alsterdijk |
| Marielyst (9448669) | Madeira to Portugal (same register) | label from "IMO 9448669" |
| Navios Domino (9478494) | Marshall Islands ended, Liberia kept | official name added |

The dates of these changes are not known, so ended statements are marked with an unknown end date.

## Batch 7 (`next_quickstatements.txt`)
46 lines giving six ships their current name, flag, MMSI and call sign, from ONE's fleet list and VesselFinder. It passes lint and preview. Old names become aliases and ended official names.

| Ship | Was labelled | Flag |
|---|---|---|
| Addison (9337250) | Frisia Goteborg | Liberia |
| Corneille (9409170) | CMA CGM Corneille | Liberia |
| Songa Success (9472581) | Mol Success | Panama to Marshall Islands |
| Wide Hotel (9694593) | Maersk Lome | Marshall Islands |
| Sinar Bukittinggi (9942299) | IMO 9942299 | Singapore |
| Langeness (9944778) | IMO 9944778 | Antigua and Barbuda |

## Judgement calls
- ABS: registered (ITC) tonnages and the active-freeboard deadweight are used. Draught is left out, since ABS gives design (13.5 m) and scantling (16.9 m) figures and no summer draught. ABS's design TEU differs from ONE's and is not used. An unsourced 399.99 m length on ONE Inspiration is removed for ABS's 399.95 m.
- ClassNK replaces gross tonnage on ONE Munchen, ONE Helsinki and ONE Mackinac, and draught on ONE Helsinki (14.5 to 14.038 m). The old values are ended.
- Four values are removed, not ended: rounded lengths and a draught on ONE Munchen and MOL Endowment, and NYK Isabel's 200.3 m length. That 200.3 came from batch 1: US Coast Guard labels it "overall", but it matches ClassNK's shorter Lf figure. ClassNK gives 210 m.
- Also replaced from ClassNK: gross tonnage on ONE Matrix, Minato (154,000 to 152,208) and Magnificence; draught on ONE Matrix (12.7 to 14.232 m); deadweight on ONE Owl and Los Andes Bridge. A rounded length is removed on Los Andes Bridge.
- Also replaced: gross tonnage on ONE Maneuver (78,316 to 78,449); deadweight on Arica Bridge and Callao Bridge. NYK Fuji's 266 m length becomes 266.65 m.
- ClassNK's TEU also differs on ONE Owl (14,026) and Los Andes, Arica and Callao Bridge (2,450 against 2,527).
- TEU is left as ONE lists it. ClassNK differs slightly on ONE Munchen (13,894), MOL Endowment (4,803) and ONE Helsinki (8,930).
- Call signs and MMSIs are ended on the strength of their number range. The reference attached shows the current flag, not the old number's end.
- Kept Panama or left alone despite ONE's list (`one_flag_differences.csv`): ONE Treasure (9773222) has a Panama certificate. ONE Cosmos (9388340) has a Singapore certificate of October 2025, but US Coast Guard shows Hong Kong in January 2026.
- Some certificates behind the changes are old: NYK Daedalus 2021, ONE Theseus (undated scan, numbered 2021), ONE Triton 2021, ONE Columba 2022, NYK Silvia 2022.
- Ship managers recorded as operator (Anglo-Eastern, Columbia) are left on 6 ships. Say if you want them ended.

## Open questions: Equasis screenshots

On [Equasis](https://www.equasis.org), search by IMO and open the ship history (names, flags, companies).

| IMO | Ship | What it settles |
|---|---|---|
| 9388340 | ONE Cosmos | Flag: Singapore or Hong Kong |
| 9937311 | ONE Orinoco | Current flag (none on Wikidata) |
| 9937335 | ONE Parana | Current flag (none on Wikidata) |

## Needs a manual look
These are existing Wikidata values that a batch line cannot cleanly fix, or that need a choice between sources.

- ONE Theseus (Q83566151): two TEU figures (6480, 5704); ClassNK gives 6,661.

## Not covered
- ITU blocked automated requests twice, the second time at one every 10 seconds (HTTP 429). 25 of 184 ships were searched; it was not retried.
- ClassNK, which classes most of the fleet, refused scripted searches, so it comes from your screenshots.
- Six Seaspan B-class ships (9685322, 9685334, 9685346, 9685358, 9713349, 9713363): on ONE's list, but Wikidata shows HMM from the HMM fleet list. Left as is.
- Owners were not reviewed.

The counts and tables below include both batches.

## Screenshots needed, by class register

55 ships need more information. Start at the top of a table: ships with the most missing fields come first. Any number per message is fine, as long as each screenshot shows the IMO number.

Capture the general particulars, dimensions, tonnage and builder details. ClassNK shows all of them on one page. I have not checked the other registers. **Missing** has no value on Wikidata; **Confirm** has a value with no source.

MMSI is left out of these tables; batch 3 covers it.

### Lloyd's Register (31)

ONE Continuity and Cosmos are listed as ClassNK by ONE but are not on ClassNK; Lloyd's Register issued their 2025 safety certificates.

[Lloyd's Register](https://www.lr.org) ship search, search by IMO.

| Ship | IMO | Missing | Confirm |
|---|---|---|---|
| One Cosmos | 9388340 |  | flag, call sign, port, length, width/beam, deadweight, builder, yard no., TEU |
| ONE Continuity | 9388352 | width/beam | builder, yard no. |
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

## Ships still needing a charter source (96)

ONE lists these. Most now name ONE as operator from that list; a charter disclosure naming ONE would be a better source for each. Splash247 or company releases may report fixtures.

**HMM and Hyundai** (8). HMM's fleet page: Hmm Goodwill (9347607), Hmm Integral (9347592), Hyundai Earth (9725110), Hyundai Jupiter (9725134), Hyundai Mars (9725122), Hyundai Neptune (9725158), Hyundai Pluto (9725160), Hyundai Saturn (9725146).

**Navios** (5). The [Navios fleet page](https://www.navios-mlp.com/fleet/) gives expiry dates but no charterer: Navios Chrysalis (9345960), Navios Cyan (1072684), Navios Domino (9478494), Navios Lapis (9431680), Navios Verde (9324863).

**Other lines' names** (10). That line's fleet page: Ren Jian 10 (9326744), Ren Jian 20 (9464699), Sinar Bukittinggi (9942299), Sinar Sumatera (1015375), Spil Kartini (9353266), Svendborg (9454230), Wan Hai 331 (9951355), X-Press Elbe (9483669), X-Press Kailash (9348912), Zhong Gu Shan Dong (9333060).

**All others** (73). Owner or manager fleet list (Costamare, Global Ship Lease, Danaos, MPC, Schulte and so on); Equasis for the manager: Acx Crystal (9360611), Acx Pearl (9360623), Addison (9337250), Admiral Moon (9437220), Admiral Sun (9437244), Argus (9262716), Asiatic Pride (9404730), Ballata (9327578), Bf Giant (9442172), Bf Hamburg (9332860), Bright Fuji (9989833), Bright Sakura (9989807), Brighton (9332846), Cap Andreas (9629445), Cape Ferrol (9359325), Carl Schulte (9665683), Charlotte Schulte (9665657), Chattanooga (9611034), Conti Contessa (9293806), Conti Cortesia (9293753), Conti Crystal (9293820), Corneille (9409170), Dalian (9391268), Daphne (9298648), Delphinus C (9337652), Emerald Tower (9618288), Emmanuel P (9290127), Erasmus Future (1032464), Erasmus Ninja (9339583), Esperance (9491484), Essence (9491496), Greenhouse (9926245), Hans Schulte (9531909), Hansa Asia (9459400), Hedwig Schulte (9535149), Hsl Nike (9301457), Irenes Rally (9964156), Ithaca (9968449), Kalamazoo (9611058), Kingston (9389693), Langeness (9944778), Lorraine (9311763), Maria C (9406764), Marielyst (9448669), Marina One (9360269), Martinique (9314985), Mh Green (9817353), Mito (9319571), Nagoya Tower (9233844), Ningsih (9273959), Nobility (9459101), Pelican (9626560), Phoebe (9926233), Rdo Ace (9779771), Rdo Endeavour (9302102), Rita (9301988), Ruby Tower (9618276), San Francisco (9225615), Sapphire Tower (9618290), Sc Houston (9445904), Seabreeze (9472579), Smooth Wind (9550383), Songa Success (9472581), Spirit Of Dubai (9366512), Tallahassee (9611046), Vivaldi (9429326), Wide Alpha (9694529), Wide Hotel (9694593), Xiamen (9318151), Zeal Lumos (9864241), Zenith Lumos (9864215), Zephyr Lumos (9864227), Zeus Lumos (9864239).
