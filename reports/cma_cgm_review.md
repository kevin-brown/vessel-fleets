# CMA CGM fleet review, 25 December 2026 (first batch)

Scope is the spider's: CMA CGM, APL and Mercosul Line.

## The batch: `next_quickstatements.txt`

1647 commands:

- **123 existing ships** get CMA CGM as operator.
- **31 new items** are created for ships with no Wikidata item found by IMO number or name.
- **Ship details** are filled in where an item lacked them and a citable source had them (see below).
- **206 statements are removed** where a sourced fact disagrees with an unsourced one: 54 ports of registry, 50 flags, 53 call signs, 9 MMSI numbers, 12 operators, 12 lengths, 7 gross tonnages, 4 official names, 4 draughts, 1 yard number. One of the flags is "Nazism" on CMA CGM Jacques Saadé (Q103459981).
- **Labels** replace "IMO 1234567" placeholders and old names, and the old names are kept as aliases.
- **No ranks** are set. No preferred statement on these items was in the way, so none is changed.

The preview changes the current flag of 50 existing ships and gives 17 ships a first one.

**Sources:** 1225 lines carry a reference. The rest create items, set labels, aliases and descriptions, or remove statements.

Lint passes with no errors. The preview shows no failing lines. It does report four items with two flags and no end date, which is expected from the rule below. It ran against item copies taken earlier on 25 December; a query showed none of the cached items had changed since.

## How disagreements are handled

- **Sourced** means a reference with a URL or "stated in". "Imported from Wikipedia" alone counts as unsourced.
- **One side unsourced:** the unsourced statement is removed and the sourced value kept or added.
- **Both sourced:** both stay, each with its source. See the table below.
- **Small differences** are not disagreements: under 0.5 m in length, 0.2 m in beam or draught, or a yard number that differs only by a yard prefix or leading zeros.
- **Removed operators:** the 12 other operators (CPO, Reederei Nord, Columbia, Seatrade, Zeaborn) had no source. What replaces them rests on EU MRV, which names the ship manager. Check you are content with that.
- **Removed flags:** 16 of them are replaced on a US Coast Guard record, which can lag.
- **Also outdated, left alone:** CMA CGM Fort Saint Charles (Q104378568) still has Marseille as port of registry. ITU gives no port.
- **Not touched:** Stena Forecaster's length and beam (Q10573165) carry a "determination method" qualifier, so they may measure something else.

### Sourced on both sides

The spider cannot tell which is current without dates or ranks. **For the flags and names below it will go on reading the old value.** A dated history (Equasis) would let us end the old statement. Several of the old sources are a tracker or a 2020 harbour listing.

| IMO | Item | Ship | Detail | Already there | Added |
|---|---|---|---|---|---|
| 9410789 | Q83631369 | CMA CGM Columba | call sign | 2DBC9 (Coast Guard) | 9HA5028 (ITU) |
| 9323481 | Q83638316 | Hansa Limburg | flag | Liberia | Malta |
| 9365805 | Q83578120 | CMA CGM Ivanhoe | flag | Germany | Malta |
| 9400291 | Q85981109 | Cosco Osaka | flag | Panama | Malta |
| 9412830 | Q86059980 | Sunshine Bandama | flag | Panama | Malta |
| 9220861 | Q52350310 | Nicolas Delmas | official name | Nicolas Delmas | CMA CGM Sahara |
| 9261906 | Q22248256 | CMA CGM Fort Ste Marie | official name | CMA CGM Fort St Marie | CMA CGM Fort Ste Marie |
| 9323481 | Q83638316 | Hansa Limburg | official name | Hansa Limburg | CMA CGM Abidjan |
| 9365790 | Q5012847 | CMA CGM Butterfly | official name | Butterfly | CMA CGM Butterfly |
| 9461594 | Q52379356 | CMA CGM Murcia | official name | Stefan Sibum | CMA CGM Dakhla |
| 9632038 | Q83490519 | MOL Quintet | official name | MOL Quintet | APL Esplanade |
| 9323039 | Q83631960 | Nordautumn | call sign | CQAF3 | 9HA5518 |
| 9376892 | Q83641655 | Pocahontas | call sign | D5PJ2 | 9HA5451 |
| 9299642 | Q2931717 | CMA CGM Fidelio | draught | 14.5 | 15 |
| 9365788 | Q83601901 | CMA CGM Pelleas | draught | 15 | 16.4 |
| 9365790 | Q5012847 | CMA CGM Butterfly | draught | 15 | 16.4 |
| 9365805 | Q83578120 | CMA CGM Ivanhoe | draught | 15 | 16.4 |
| 9399222 | Q83638036 | CMA CGM Titan | length | 363 | 363.6 |
| 9409194 | Q83637668 | CMA CGM Lamartine | length | 299 | 300.0 |
| 9410727 | Q2388024 | CMA CGM Andromeda | length | 363 | 363.6 |
| 9410753 | Q83638403 | CMA CGM Callisto | length | 363 | 363.6 |
| 9410777 | Q83631982 | CMA CGM Centaurus | length | 363 | 363.6 |
| 9410789 | Q83631369 | CMA CGM Columba | length | 363 | 363.6 |
| 9410791 | Q83597654 | CMA CGM Gemini | length | 363 | 363.6 |
| 9436379 | Q83638082 | CMA CGM Samson | draught | 14.65 | 14.95 |
| 9454400 | Q1593454 | CMA CGM Corte Real | beam | 52 | 51.2 |
| 9454450 | Q5012848 | CMA CGM Jacques Cartier | length | 394.4 | 396.0 |
| 9462017 | Q83638404 | APL Southampton | length | 349 | 347.05 |
| 9462017 | Q83638404 | APL Southampton | draught | 14.5 | 15.81 |
| 9463011 | Q83641537 | Edison | length | 349 | 366.0 |
| 9471408 | Q52379498 | CMA CGM Nevada | draught | 15.5 | 16 |
| 9550307 | Q117026164 | Stellar Windsor | length | 171 | 171.99 |
| 9601302 | Q83631877 | APL Paris | draught | 15.5 | 15.81 |
| 9631955 | Q83493216 | APL Temasek | gross tonnage | 166253 | 169423 |
| 9631979 | Q29378806 | APL Raffles | draught | 15.5 | 16 |
| 9631979 | Q29378806 | APL Raffles | gross tonnage | 151963 | 169423 |
| 9631993 | Q83489266 | APL Vanda | draught | 15.5 | 16 |
| 9631993 | Q83489266 | APL Vanda | gross tonnage | 151963 | 169423 |
| 9632002 | Q52380532 | APL Singapura | draught | 15.5 | 16 |
| 9632002 | Q52380532 | APL Singapura | gross tonnage | 151963 | 169423 |
| 9632014 | Q52380536 | APL Merlion | length | 368.5 | 397.88 |
| 9632014 | Q52380536 | APL Merlion | draught | 15.5 | 16 |
| 9632026 | Q83490438 | APL Fullerton | draught | 15.5 | 16 |
| 9632026 | Q83490438 | APL Fullerton | gross tonnage | 151963 | 168423 |
| 9632038 | Q83490519 | MOL Quintet | draught | 15.5 | 15.764 |
| 9632038 | Q83490519 | MOL Quintet | gross tonnage | 151963 | 152350 |

## Ship details

Sources are the DNV Vessel Register (class society), US Coast Guard PSIX and EU MRV. This covers 208 existing and new ships. The new ships get the same details; the middle column counts existing items only.

| Detail | Added to existing items | Still missing |
|---|---|---|
| Date built | 107 | 100 |
| Beam | 108 | 82 |
| Official name | 73 | 44 |
| Owner (only where it is CMA CGM) | 53 | 140 |
| Port of registry | 44 | 9 |
| Yard number | 39 | 80 |
| Call sign | 34 | 32 |
| Length | 20 | 19 |
| Draught | 18 | not counted |
| Gross tonnage | 10 | 32 |
| Builder | 10 | 55 |
| MMSI | 50 | 92 |

- **MMSI:** 50 from the ITU register (MARS). It refused further requests (HTTP 403) several times, so the rest are in [Ships to look up on ITU](#ships-to-look-up-on-itu). A US record from 2022 for APL Saipan is left out, and so are UK records from 2018 where a Malta one exists: those numbers are probably obsolete.
- **Container capacity (TEU)** was not found in these sources and is not filled.
- **Owner:** single-ship and leasing companies are not added.
- **Bureau Veritas** was not used: its search needs a key from its own web page. Its ships rely on the Coast Guard and EU records.
- **Builder:** yards without a clear Wikidata item are left out.

## Judgement calls

- **Which ships.** Those the EU MRV 2025 report lists under a CMA CGM company (CMA CGM SA, CMA Ships, CMA CGM International Shipping, CMA CGM Asia Shipping) and that carry a CMA CGM or APL name. That company is the ship manager in the ISM sense. I took it, together with the name, as enough for operator.
- **Age of the evidence.** The report covers 2025. A tracker was used to check current names, but a ship could have left since.
- **APL ships** in this batch get CMA CGM as operator, because that is the company the source names.
- **No start dates** on the new operator statements: the source gives none.
- **Flags added** come from the EU MRV port of registry, DNV or the US Coast Guard.
- **Coast Guard records** are used only where the newest certificate is from 2020 or later.
- **Left out:** Mont Ventoux (9129586) and Aknoul (8917883), which are under CMA companies but carry other names. 
- **Stena Forecaster** stays as CMA CGM's: The Ferry Site and Stena RoRo's fleet page both say so.

## Not covered yet

This is not the whole fleet. CMA CGM runs about 700 ships.

- **Chartered ships.** These need the tonnage providers' fleet lists. Well over 100 Wikidata items with CMA CGM-type names still have no operator, some of them long sold or renamed.
- **Ships that did not call in Europe** in 2025 under a CMA company, and recent deliveries.
- **Mercosul Line and most APL ships** outside the EU report.
- **Out-of-date flags:** see the last section.
- **CMA CGM Orsay** (1028059, Q142289146) is still labelled "IMO 1028059". I had only a tracker for the name.

**Seen on ITU but not in this batch** (pages 1–8 of 31 of a `CMA CGM` name search; I found no matching item in the ones I hold, and have not searched Wikidata for them):

| Ship | IMO | Call sign | MMSI | Flag | ITU updated |
|---|---|---|---|---|---|
| CMA CGM A. Lincoln | 9780859 | 9HA4969 | 215125000 | Malta | 4 March 2024 |
| CMA CGM Adventure | 9951575 | 9HA6168 | 249210000 | Malta | 2 June 2025 |
| CMA CGM Agatha | 9763722 | MRUD2 | 232060070 | United Kingdom | 9 April 2025 |
| CMA CGM Alaska | 9469572 | 9HA5189 | 215577000 | Malta | 1 August 2023 |
| CMA CGM Alcazar | 9335197 | 3ENL3 | 357214000 | Panama | 18 March 2021 |
| CMA CGM Alceste | 9997036 | 9HA6647 | 248469000 | Malta | 1 October 2026 |
| CMA CGM Alexandria | 9306483 | 9HA3643 | 229824000 | Malta | 5 August 2024 |
| CMA CGM Alhambra | 9961336 | 9HA6101 | 249082000 | Malta | 2 December 2024 |
| CMA CGM Almaviva | 9450648 | 9HA6068 | 249021000 | Malta | 3 January 2025 |
| CMA CGM Amazonia | 9938298 | 9HA6024 | 256910000 | Malta | 2 April 2025 |
| CMA CGM Amber | 9350381 | 9HA4980 | 215148000 | Malta | 1 September 2026 |
| CMA CGM Amelia | 9724958 | 5BPQ4 | 212659000 | Cyprus | 16 November 2026 |
| CMA CGM America | 9295971 | 9HA5226 | 215651000 | Malta | 3 March 2021 |
| CMA CGM Amerigo Vespucci | 9454395 | 9HA5406 | 215992000 | Malta | 1 February 2023 |
| CMA CGM Antigone | 9996989 | 9HA6384 | 249787000 | Malta | 6 January 2026 |
| CMA CGM Aqaba | 9334820 | 9HA5713 | 256148000 | Malta | 2 October 2023 |
| CMA CGM Arctic | 9867841 | 9HA5601 | 229778000 | Malta | 2 October 2025 |
| CMA CGM Argentina | 9839909 | 9HA5066 | 215331000 | Malta | 1 April 2026 |
| CMA CGM Arica | 9395094 | 9HA5558 | 229680000 | Malta | 1 December 2026 |
| CMA CGM Aristote | 9360154 | 9HA4981 | 215146000 | Malta | 1 September 2026 |
| CMA CGM Aristote | – | PPAM | 710004792 | Brazil | 19 June 2025 |
| CMA CGM Arkansas | 9722651 | 9HA3973 | 256644000 | Malta | 1 August 2023 |
| CMA CGM Asini | 9224518 | MUAZ8 | 232069641 | United Kingdom | 3 December 2026 |
| CMA CGM Atlantic | 1093468 | 9HA6256 | 249420000 | Malta | 1 October 2026 |
| CMA CGM Attila | 9433793 | 9HA2742 | 215485000 | Malta | 1 July 2026 |
| CMA CGM Austral | 1093494 | 9HA6610 | 248361000 | Malta | 2 November 2026 |
| CMA CGM Baalbeck | 9977713 | FNYJ | 228478900 | France | 12 June 2025 |
| CMA CGM Bahia | 9938248 | 9HA5899 | 256598000 | Malta | 3 June 2024 |
| CMA CGM Baikal | 9926207 | 9HA5991 | 256835000 | Malta | 2 July 2024 |
| CMA CGM Bali | 9867827 | 9HA5482 | 229393000 | Malta | 1 October 2026 |
| CMA CGM Beira | 9302956 | 9HA2792 | 215891000 | Malta | 4 May 2022 |
| CMA CGM Belem | 9938286 | 9HA6023 | 256909000 | Malta | 1 October 2024 |
| CMA CGM Bellini | – | C6TH5 | 311632000 | Bahamas | 10 February 2017 |
| CMA CGM Benjamin Franklin | 9706891 | 9HA5008 | 215195000 | Malta | 7 January 2020 |
| CMA CGM Berenice | 9997024 | 9HA6565 | 248231000 | Malta | 3 August 2026 |
| CMA CGM Berlioz | – | C6CP5 | 311000536 | Bahamas | 6 May 2019 |
| CMA CGM Better Ways | 9950557 | 9HA5893 | 256587000 | Malta | 4 May 2026 |
| CMA CGM Bianca | 9436367 | 9HA2889 | 256604000 | Malta | 1 July 2026 |
| CMA CGM Blue | 9756107 | 9HA6165 | 249205000 | Malta | 2 June 2025 |
| CMA CGM Boldness | 9948243 | 9HA5956 | 256744000 | Malta | 4 May 2026 |
| CMA CGM Brazil | 9860245 | 9HA5075 | 215352000 | Malta | 15 February 2021 |
| CMA CGM Buzios | 9938250 | 9HA5926 | 256658000 | Malta | 2 July 2024 |
| CMA CGM Byblos | 9977725 | FNYK | 228479600 | France | 15 December 2026 |
| CMA CGM Caimep | 9431757 | 9HA5437 | 229075000 | Malta | 1 April 2026 |
| CMA CGM Callao | 9395068 | 9HA5541 | 229633000 | Malta | 2 September 2025 |
| CMA CGM Canarias | 9331191 | CQ2675 | 255916246 | Portugal (Madeira) | 28 October 2026 |
| CMA CGM Carmen | 9997000 | 9HA6486 | 248039000 | Malta | 1 June 2026 |
| CMA CGM Cassiopeia | 9410765 | 9HA5007 | 215196000 | Malta | 2 April 2025 |
| CMA CGM Chile | – | 9V3041 | 563288300 | Singapore | 20 October 2026 |
| CMA CGM Christophe Colomb | 9453559 | 9HA5397 | 215965000 | Malta | 4 May 2022 |
| CMA CGM Cleveland | 9526502 | 9HA6221 | 249316000 | Malta | 2 May 2025 |
| CMA CGM Copper | 9996771 | 9HA6527 | 248137000 | Malta | 1 July 2026 |
| CMA CGM Coral | 9350393 | 9HA4979 | 215141000 | Malta | 1 October 2026 |
| CMA CGM Cyrano | 1021087 | 9HA6537 | 248161000 | Malta | 3 August 2026 |
| CMA CGM D'Artagnan | 1021075 | 9HA6489 | 248046000 | Malta | 3 August 2026 |
| CMA CGM Da Nang | 9357523 | 9HA6371 | 249741000 | Malta | 1 December 2025 |
| CMA CGM Dakar | 9448827 | 9HA6562 | 248222000 | Malta | 1 October 2026 |

A sensible next batch is the chartered ships, starting with Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas.

## Gaps ship by ship

175 of the 208 ships are missing something, rest on a weak single source, or both.

### Where to look

| Gap | Ships missing it | Possible sources | Access |
|---|---|---|---|
| MMSI | 92 | [Equasis](https://www.equasis.org), [IMO GISIS](https://gisis.imo.org), [ITU MARS](https://www.itu.int/mmsapp/ShipStation/list) | Equasis and GISIS need your login. Search MARS in your browser, by call sign |
| Call sign | 32 | Equasis, ITU MARS, the ship's class register | As above |
| Owner | 140 | Equasis registered owner, CMA CGM releases | Login. Leave out single-ship and leasing companies |
| Build date, size, tonnage | 16 build date, 82 beam, 19 length, 32 tonnage | [Bureau Veritas](https://marine-offshore.bureauveritas.com/bv-fleet), [Lloyd's Register](https://www.lr.org), [ABS](https://ww2.eagle.org), [ClassNK](https://www.classnk.or.jp), [RINA](https://www.rina.org); Equasis names the class society | Mostly browser search |
| Builder, yard number | 55 builder, 80 yard number | Class register, shipbuilder delivery releases | Browser |
| Official name | 44 | Equasis name history, class register | Login or browser |
| Home port, flag | 9 port, 3 flag | EU MRV, class register, Equasis flag history | MRV is open |
| Container capacity (TEU) | all, not checked against existing items | [CMA CGM Group news](https://www.cmacgm-group.com/en/news-media), shipbuilder releases, class register | Open or browser |

### Where to find a second source

| Claim | Ships | What it rests on now | Second source |
|---|---|---|---|
| Operator | 106 | EU MRV company, which is the ship manager | CMA CGM releases and [fleet pages](https://www.cma-cgm.com) (browser only), Equasis company history, charter lists from Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas |
| Flag | 43 | MRV port of registry, or a Coast Guard record older than 2024 | Equasis flag history, class register, [Paris MoU](https://parismou.org/inspection-search) or [Tokyo MoU](https://apcis.tmou.org/public/) inspections |
| Size or build year | 45 | US Coast Guard record only | Class register, Equasis |

Ships where DNV names a CMA CGM company as owner or manager are not listed for operator. That DNV record is not yet cited on the operator statement.

### The list

"Register" is where I already found the ship: DNV, US Coast Guard (USCG), or neither. For "neither", start with Equasis. "Needs a second source" covers only statements this batch adds.

| Ship | IMO | Item | Missing | Needs a second source | Register |
|---|---|---|---|---|---|
| APL Boston | 9597496 | Q117046834 | owner, yard no. | operator, size or build year | USCG |
| APL Columbus | 9597525 | Q117046837 | owner, beam, yard no. | operator | USCG |
| APL DETROIT | 9632208 | Q112161591 | owner, beam, yard no., official name | – | USCG |
| APL Dublin | 9601314 | Q84262774 | owner | – | DNV |
| APL Miami | 9597549 | Q83641591 | owner, beam, yard no. | operator | USCG |
| APL New York | 9597484 | Q107071875 | owner, beam, yard no., length | operator | USCG |
| APL Paris | 9601302 | Q83631877 | owner | – | DNV |
| APL Pheonix | 9597501 | Q116980528 | MMSI, owner, beam, yard no., official name, call sign, tonnage, home port | operator, flag | neither |
| APL Saipan | 9239850 | new | MMSI, owner, build date, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| APL Savannah | 9597513 | Q83651781 | owner, beam, yard no. | operator | USCG |
| APL Southampton | 9462017 | Q83638404 | owner | – | DNV |
| APL Vancouver | 9597472 | Q117046832 | owner, yard no. | operator, size or build year | USCG |
| Akadimos | 9706308 | Q104034827 | owner | operator, size or build year | USCG |
| Anassa | 9312652 | Q84261029 | official name | – | DNV |
| Bomar Caen | 9301433 | Q84260816 | official name | – | DNV |
| CC CHAMPS ELYSEES | 9839131 | Q104379689 | owner, beam, builder | operator | neither |
| CMA CGM Adonis | 9882528 | new | owner, beam, yard no., builder, tonnage, length | operator, flag, size or build year | USCG |
| CMA CGM Africa Three | 9451939 | Q52379277 | owner, beam, yard no. | operator | USCG |
| CMA CGM Africa Two | 9451927 | Q83632235 | owner, beam | operator | neither |
| CMA CGM Altamira | 9961350 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Ambition | 9951551 | new | owner | – | DNV |
| CMA CGM Amerigo Vespucci | 9454395 | Q2931715 | home port | – | USCG |
| CMA CGM Andromeda | 9410727 | Q2388024 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Antoine de Saint Exupery | 9776418 | Q50016014 | owner, yard no. | operator | neither |
| CMA CGM Apollon | 9882516 | new | owner, beam, yard no., builder, tonnage, length | operator, size or build year | USCG |
| CMA CGM Aquila | 9410741 | Q83631926 | owner, beam, yard no. | operator | USCG |
| CMA CGM Argon | 9996692 | new | owner | – | DNV |
| CMA CGM Barracuda | 9322475 | Q105764487 | owner, beam | operator | USCG |
| CMA CGM Benjamin Franklin | 9706891 | Q22248113 | beam, builder | – | USCG |
| CMA CGM Big Sur | 9938169 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Blue Whale | 9317963 | Q83641264 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Callisto | 9410753 | Q83638403 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Cape Cod | 9938133 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Carl Antoine | 9729087 | Q84264160 | owner | – | DNV |
| CMA CGM Cayenne | 9709192 | Q104034959 | owner, beam | operator | USCG |
| CMA CGM Cedrus | 9938121 | new | owner, yard no., builder, tonnage | operator, size or build year | USCG |
| CMA CGM Cendrillon | 9449819 | Q83638589 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Centaurus | 9410777 | Q83631982 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Chopin | 9280603 | Q83630920 | owner, beam, yard no. | operator | neither |
| CMA CGM Cobalt | 9996680 | new | owner | – | DNV |
| CMA CGM Columba | 9410789 | Q83631369 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Columbia | 9722663 | Q104035593 | owner, beam | operator | USCG |
| CMA CGM Concorde | 9839208 | Q140701241 | owner, beam, yard no., builder | – | neither |
| CMA CGM Constanza | 9471202 | Q126202898 | owner, beam, yard no. | operator | USCG |
| CMA CGM Corte Real | 9454400 | Q1593454 | – | size or build year | USCG |
| CMA CGM Eiffel | 9248112 | Q106319806 | MMSI, owner, beam, call sign, length | operator | USCG |
| CMA CGM Elbe | 9674529 | Q141437618 | MMSI, owner, yard no., tonnage | size or build year | USCG |
| CMA CGM Endurance | 9951549 | new | MMSI, owner | flag | DNV |
| CMA CGM Ermitage | 9961295 | Q130361050 | MMSI, owner, beam, yard no., call sign | operator | neither |
| CMA CGM Estelle | 9729116 | Q84264171 | MMSI, owner | – | DNV |
| CMA CGM Everglade | 9894985 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length, home port, flag | operator | neither |
| CMA CGM Fort Bourbon | 9966752 | new | MMSI, owner | flag | DNV |
| CMA CGM Fort De France | 9809825 | Q104378566 | owner, beam, builder | operator | USCG |
| CMA CGM Fort Fleur Depee | 9809851 | Q104378569 | owner, beam, builder | – | USCG |
| CMA CGM Fort James | 9966764 | new | MMSI, owner | flag | DNV |
| CMA CGM Fort Royal | 9809837 | Q104378567 | owner, beam, builder | operator | neither |
| CMA CGM Fort Saint Charles | 9809849 | Q104378568 | owner, beam, builder | – | neither |
| CMA CGM Fort St Pierre | 9261891 | Q2931718 | owner, beam, call sign | operator | USCG |
| CMA CGM Fort Ste Marie | 9261906 | Q22248256 | owner, beam, yard no. | operator | USCG |
| CMA CGM Galapagos | 9894997 | new | MMSI, owner, yard no., builder, tonnage, home port | operator, size or build year | USCG |
| CMA CGM Ganges | 9718117 | new | MMSI, owner, build date, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| CMA CGM Gemini | 9410791 | Q83597654 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Georg Forster | 9702144 | Q21512813 | beam | – | neither |
| CMA CGM Goya | 9365972 | Q52377771 | owner, beam | operator | neither |
| CMA CGM Grace Bay | 9938145 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Greenland | 9895006 | Q138027004 | MMSI, owner, beam, yard no., call sign | – | neither |
| CMA CGM Gulf Express | 9239874 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | USCG |
| CMA CGM Hamlet | 9763710 | Q57313725 | MMSI | – | DNV |
| CMA CGM Helium | 9996721 | new | MMSI, owner | flag | DNV |
| CMA CGM Hermes | 9882499 | Q141255687 | MMSI, owner, build date, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| CMA CGM Innovation | 9951525 | new | MMSI | flag | DNV |
| CMA CGM Iron | 9996678 | new | MMSI, owner | flag | DNV |
| CMA CGM Ivanhoe | 9365805 | Q83578120 | MMSI | – | DNV |
| CMA CGM Jacques Cartier | 9454450 | Q5012848 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Jacques Joseph | 9729104 | Q84264166 | MMSI, owner, beam, yard no., official name | – | DNV |
| CMA CGM Jacques Saadé | 9839179 | Q103459981 | owner, beam, builder, official name | operator, flag | neither |
| CMA CGM Jean Gabriel | 9729128 | Q84264173 | MMSI, owner | – | DNV |
| CMA CGM Jean Mermoz | 9776420 | Q83493152 | MMSI, owner, beam | operator | neither |
| CMA CGM Kailas | 9339545 | Q84261011 | MMSI, owner, beam | operator | USCG |
| CMA CGM Khao Sok | 9925837 | Q136745427 | MMSI, owner, beam, yard no., builder, call sign | – | neither |
| CMA CGM Kimberley | 9894973 | new | MMSI, owner, beam, yard no., builder, tonnage, length, home port | operator, flag, size or build year | USCG |
| CMA CGM Kou Rou | 9845659 | Q101934185 | MMSI, owner, beam, tonnage, length | operator | neither |
| CMA CGM La Traviata | 9299795 | Q2116458 | – | operator, size or build year | USCG |
| CMA CGM Lamartine | 9409194 | Q83637668 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Laperouse | 9454412 | Q5012850 | – | size or build year | USCG |
| CMA CGM Lisa Marie | 9729099 | Q84264165 | MMSI, owner | – | DNV |
| CMA CGM Loire | 9674531 | Q102159323 | MMSI, owner, tonnage | operator, size or build year | USCG |
| CMA CGM Louga | 9745550 | Q83651955 | MMSI, owner, builder | flag | DNV |
| CMA CGM Louis Bleriot | 9776432 | Q106322080 | MMSI, owner, beam | operator | neither |
| CMA CGM Louvre | 9839143 | Q104379690 | owner, beam | operator | neither |
| CMA CGM Marseille | 9709207 | Q104034960 | MMSI, owner, beam, yard no., call sign | – | USCG |
| CMA CGM Maui | 9938157 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Mermaid | 9961283 | Q125946647 | MMSI, owner, yard no., call sign | – | neither |
| CMA CGM Mombasa | 9367815 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Montmartre | 9839155 | Q104379692 | owner, beam | operator | neither |
| CMA CGM Montoir | 9348443 | Q105765397 | MMSI | – | DNV |
| CMA CGM Mozart | 9280615 | Q52354029 | owner, beam | operator, size or build year | USCG |
| CMA CGM Murcia | 9461594 | Q52379356 | owner | operator | neither |
| CMA CGM Nabucco | 9299630 | Q52355062 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Nador | 9396696 | Q83490730 | owner, beam | operator | neither |
| CMA CGM Neva | 9745548 | Q84264223 | MMSI, owner, builder | – | DNV |
| CMA CGM Niagara | 9722675 | Q83492904 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM ORSAY | 1028059 | Q142289146 | MMSI, owner, beam, yard no., official name, call sign | – | USCG |
| CMA CGM Osiris | 9882504 | new | MMSI, owner, build date, beam, yard no., builder, tonnage, length | operator, flag | USCG |
| CMA CGM Palais Royal | 9839181 | Q104379694 | owner, beam, builder | operator | neither |
| CMA CGM Pelleas | 9365788 | Q83601901 | MMSI | flag | DNV |
| CMA CGM Platinum | 9996707 | new | MMSI, owner | flag | DNV |
| CMA CGM Pregolia | 9745500 | Q84264220 | MMSI, owner, builder | – | DNV |
| CMA CGM Puget | 9248124 | Q83631968 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Red | 9690107 | Q108377129 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Rivoli | 9839193 | Q104379696 | owner, beam, builder | operator | neither |
| CMA CGM Rodolphe | 9729075 | Q84264158 | MMSI, owner, builder | – | DNV |
| CMA CGM Rundale | 9961300 | Q131183110 | MMSI, owner, beam, yard no., call sign | operator | neither |
| CMA CGM Saint Germain | 9987201 | Q136205526 | MMSI, owner, beam, call sign | operator, flag | neither |
| CMA CGM Saint Laurent | 9709219 | Q83642092 | MMSI, owner, beam, yard no., official name, call sign | operator | USCG |
| CMA CGM Salamanque | 9961348 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Samson | 9436379 | Q83638082 | owner, builder | – | DNV |
| CMA CGM Seine | 9987196 | Q134822879 | MMSI, owner, beam, call sign | operator, flag | neither |
| CMA CGM Sinnamary | 9845673 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Sintra | 9961362 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Sorbonne | 9839210 | Q110471341 | MMSI, owner, beam, yard no., builder, call sign, tonnage, home port, flag | operator | neither |
| CMA CGM Sydney | 9315953 | Q84264489 | MMSI, owner, beam | operator | USCG |
| CMA CGM Tage | 9674555 | Q124067568 | MMSI, owner, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| CMA CGM Tiga | 9938418 | Q136745445 | MMSI, owner, beam, yard no., builder, call sign | – | neither |
| CMA CGM Titan | 9399222 | Q83638036 | MMSI, owner, yard no. | operator, flag, size or build year | USCG |
| CMA CGM Tivoli | 9961312 | Q134561444 | MMSI, owner, beam, yard no., call sign, tonnage | – | neither |
| CMA CGM Tokyo | 9629380 | Q83642608 | MMSI, owner, beam | operator | DNV |
| CMA CGM Trocadero | 9839167 | Q109061900 | MMSI, owner, beam, call sign, tonnage, flag | operator | neither |
| CMA CGM Ural | 9705079 | Q101922824 | MMSI, owner, builder, tonnage | operator, size or build year | USCG |
| CMA CGM Vasco de Gama | 9706889 | Q21168542 | beam, builder | – | neither |
| CMA CGM Vendome | 9987213 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Zephyr | 9882487 | new | MMSI, owner, yard no., builder, tonnage, home port | operator, flag, size or build year | USCG |
| CMA CGM Zheng He | 9706906 | Q21657725 | beam | – | neither |
| CMA Cgm Pegasus | 9399210 | Q85980835 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CPO Jacksonville | 9445576 | Q84262071 | MMSI, owner, beam, official name | operator | DNV |
| Cartagena Trader | 9436422 | Q83652490 | builder | – | DNV |
| Cma Cgm Africa Four | 9451965 | Q105767961 | owner | operator, size or build year | USCG |
| Cma Cgm Africa One | 9451915 | Q105767960 | owner, beam | operator | neither |
| Cma Cgm Dalila | 9450624 | Q105767912 | owner, yard no., builder | operator, size or build year | USCG |
| Cma Cgm Titus | 9450636 | Q105767913 | owner, beam, yard no., builder | operator | USCG |
| Cosco Osaka | 9400291 | Q85981109 | MMSI, owner, beam, yard no. | operator | DNV |
| Cosco Shipping Panama | 9732606 | Q104036003 | owner, official name | operator, size or build year | USCG |
| Edison | 9463011 | Q83641537 | MMSI, owner, yard no., home port | size or build year | USCG |
| Irenes Rainbow | 9303780 | Q105303571 | owner, beam, yard no., official name | operator, size or build year | USCG |
| Irenes Rose | 9363417 | Q105765964 | builder, official name | – | DNV |
| Ital Laguna | 9322463 | Q105764485 | owner, beam, official name | operator | USCG |
| Ital Lirica | 9322487 | Q83631953 | MMSI, owner, yard no., official name | operator, size or build year | USCG |
| Ital Lunare | 9322499 | Q52375687 | owner, yard no., official name | operator, size or build year | USCG |
| Kuo Lin | 9796511 | Q84264270 | MMSI, builder | – | DNV |
| Kuo Long | 9796509 | Q84264267 | MMSI, builder | – | DNV |
| Letavia | 9246683 | Q84260670 | MMSI, official name | – | DNV |
| Lilly Schulte | 9449106 | Q84262061 | MMSI, builder, official name | – | DNV |
| MCC Kyoto | 9357547 | Q84260098 | MMSI, owner, beam, builder, official name | operator | neither |
| Maersk Langkloof | 9635652 | Q83638031 | MMSI, owner, beam, yard no., official name | operator | USCG |
| Marion Dufresne | 7208388 | Q15833995 | MMSI, owner, yard no., official name, tonnage, home port | – | neither |
| Melbourne Strait | 9362736 | Q84261635 | builder | – | DNV |
| Mercosul Guarani | 9234135 | Q84266016 | MMSI, official name | – | DNV |
| Moen Island | 9294173 | Q84264432 | MMSI, official name | – | DNV |
| NYK Themis | 9356696 | Q52377431 | owner, beam, yard no. | – | DNV |
| Nefeli | 9491628 | Q105769553 | owner, official name | operator, size or build year | USCG |
| Nicolas Delmas | 9220861 | Q52350310 | owner, beam, yard no. | operator | USCG |
| Nordmarsh | 9802499 | Q104378299 | yard no., builder | – | DNV |
| Nordsummer | 9321902 | Q84264535 | MMSI, official name | – | DNV |
| Pocahontas | 9376892 | Q83641655 | MMSI, official name | – | DNV |
| President Kennedy | 9295218 | Q84264430 | MMSI, official name | – | DNV |
| SITC Semarang | 9377133 | Q84261344 | MMSI, official name | – | DNV |
| San Alessio | 9347293 | Q84261241 | MMSI, official name | – | DNV |
| Seaspan Lebu | 9443463 | Q84262116 | MMSI, official name | – | DNV |
| Seatrade Orange | 9690092 | Q108769779 | MMSI, owner, yard no., builder, official name | operator, size or build year | USCG |
| Seatrade White | 9756092 | Q107073206 | MMSI, owner, yard no., builder, official name | operator, size or build year | USCG |
| Stellar Windsor | 9550307 | Q117026164 | official name | – | DNV |
| Sunshine Bandama | 9412830 | Q86059980 | MMSI | – | DNV |
| Viking Merlin | 9596313 | Q84262771 | MMSI, official name | – | DNV |
| Zhong Gu Guang Dong | 9348431 | Q105765396 | official name | – | DNV |
| Zim Tarragona | 9471214 | Q84262120 | MMSI, owner, beam, official name | operator | USCG |

## Open questions

Equasis screenshots of the name, flag and company history (https://www.equasis.org, search by IMO number):

| IMO | Ship | What it settles |
|---|---|---|
| 9265586 | CMA CGM Agadir (Q85214874) | Records disagree. The US Coast Guard and a tracker show NOAH, Antigua and Barbuda. ITU (28 October 2026) shows CMA CGM Bangkok, Madeira, call sign CQAF9, MMSI 255806163. Which is current? It is still in the CSV |
| 8616283 | President Truman (Q52332709) | US Coast Guard says scrapped. The APL operator statement has no end date |
| 9632038 | MOL Quintet (Q83490519) | Now APL Esplanade (ITU agrees). Date of the rename |
| 9597501 | APL Phoenix (Q116980528) | A tracker shows CMA CGM Phoenix, US flag. Date of the rename and flag change |
| 9454436 | CMA CGM Marco Polo (Q761593) | The batch replaces United Kingdom with Bahamas on a Coast Guard record. Flag periods |

## Flags that look out of date

The batch brings 41 of the 57 flags that looked out of date into line. A tracker (VesselFinder, a lead only) still shows a different flag for these. Each needs a dated history (Equasis).

| IMO | Item | Current name | Wikidata flag after the batch | Tracker flag | EU MRV 2025 port |
|---|---|---|---|---|---|
| 9220861 | Q52350310 | CMA CGM SAHARA | The Bahamas | Morocco | TANGER |
| 9315953 | Q84264489 | CMA CGM SYDNEY | Panama | Malta | Valletta |
| 9322463 | Q105764485 | CMA CGM MARLIN | Italy | Malta | Valetta |
| 9323481 | Q83638316 | CMA CGM ABIDJAN | Liberia | Malta | – |
| 9356696 | Q52377431 | CMA CGM F.SAGAN | Panama | Malta | VALLETTA |
| 9357547 | Q84260098 | CMA CGM SAIGON | Liberia | Malta | VALLETTA |
| 9400291 | Q85981109 | CMA CGM OSAKA | Panama | Malta | Valetta |
| 9412830 | Q86059980 | CMA CGM SURABAYA | Panama | Malta | Valletta |
| 9450636 | Q105767913 | CMA CGM TITUS | France | Malta | VALLETTA |
| 9471214 | Q84262120 | CMA CGM TARRAGONA | Israel | Malta | Valletta |
| 9635652 | Q83638031 | CMA CGM VOLTAIRE | Liberia | Malta | – |
| 9809825 | Q104378566 | CMA CGM FORTDEFRANCE | France | Malta | VALLETTA |
| 9809837 | Q104378567 | CMA CGM FORT ROYAL | France | Malta | VALLETTA |
| 9845659 | Q101934185 | CMA CGM KOUROU | Cyprus | France | MARSEILLE |
| 9261906 | Q22248256 | CMACGM FORTSTE MARIE | France | Malta | VALLETTA |
| 9365805 | Q83578120 | CMA CGM IVANHOE | Germany | Malta | VALLETTA |

## Register lookups, by class society

128 ships could gain something from their class register. The class comes from the [IACS vessels-in-class file](https://iacs.org.uk/membership/vessels-in-class) of 17 December 2026. Search each register by IMO number.

- **What a register can settle:** build date, size, tonnage, yard, call sign, name, home port and flag. Not the operator, and do not count on MMSI.
- **Left out:** 32 DNV-classed ships whose DNV record I have already used, and 15 ships missing nothing a register holds.
- **"Also listed with"** means IACS shows a second current entry. Try the first society first.

| Class society | Ships | Where to search |
|---|---|---|
| Bureau Veritas | 96 | [BV fleet search](https://marine-offshore.bureauveritas.com/bv-fleet) |
| American Bureau of Shipping | 16 | [ABS](https://ww2.eagle.org) |
| China Classification Society | 12 | [CCS](https://www.ccs.org.cn) |
| Indian Register of Shipping | 2 | [IRS](https://www.irclass.org) |
| Lloyd's Register | 1 | [Lloyd's Register](https://www.lr.org) |
| Not listed by IACS | 1 | Equasis names the class |

### Bureau Veritas (96)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| CC CHAMPS ELYSEES | 9839131 | beam, builder | China Classification Society |
| CMA CGM Adonis | 9882528 | beam, yard no., builder, tonnage, length, second source: flag, second source: size or build year | – |
| Cma Cgm Africa Four | 9451965 | second source: size or build year | – |
| Cma Cgm Africa One | 9451915 | beam | – |
| CMA CGM Africa Three | 9451939 | beam, yard no. | – |
| CMA CGM Africa Two | 9451927 | beam | – |
| CMA CGM Altamira | 9961350 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Amerigo Vespucci | 9454395 | home port | – |
| CMA CGM Andromeda | 9410727 | yard no., second source: size or build year | – |
| CMA CGM Antoine de Saint Exupery | 9776418 | yard no. | – |
| CMA CGM Apollon | 9882516 | beam, yard no., builder, tonnage, length, second source: size or build year | – |
| CMA CGM Aquila | 9410741 | beam, yard no. | – |
| CMA CGM Benjamin Franklin | 9706891 | beam, builder | – |
| CMA CGM Big Sur | 9938169 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Blue Whale | 9317963 | yard no., second source: size or build year | – |
| CMA CGM Callisto | 9410753 | yard no., second source: size or build year | – |
| CMA CGM Cape Cod | 9938133 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Cayenne | 9709192 | beam | – |
| CMA CGM Cedrus | 9938121 | yard no., builder, tonnage, second source: size or build year | – |
| CMA CGM Cendrillon | 9449819 | yard no., second source: size or build year | – |
| CMA CGM Centaurus | 9410777 | yard no., second source: size or build year | – |
| CMA CGM Chopin | 9280603 | beam, yard no. | – |
| CMA CGM Columba | 9410789 | yard no., second source: size or build year | – |
| CMA CGM Constanza | 9471202 | beam, yard no. | – |
| CMA CGM Corte Real | 9454400 | second source: size or build year | – |
| Cma Cgm Dalila | 9450624 | yard no., builder, second source: size or build year | – |
| CMA CGM Eiffel | 9248112 | beam, call sign, length | – |
| CMA CGM Elbe | 9674529 | yard no., tonnage, second source: size or build year | – |
| CMA CGM Ermitage | 9961295 | beam, yard no., call sign | – |
| CMA CGM Everglade | 9894985 | build date, beam, yard no., builder, call sign, tonnage, length, home port, flag | – |
| CMA CGM Fort De France | 9809825 | beam, builder | – |
| CMA CGM Fort Fleur Depee | 9809851 | beam, builder | – |
| CMA CGM Fort Royal | 9809837 | beam, builder | – |
| CMA CGM Fort Saint Charles | 9809849 | beam, builder | – |
| CMA CGM Fort St Pierre | 9261891 | beam, call sign | – |
| CMA CGM Fort Ste Marie | 9261906 | beam, yard no. | – |
| CMA CGM Galapagos | 9894997 | yard no., builder, tonnage, home port, second source: size or build year | – |
| CMA CGM Gemini | 9410791 | yard no., second source: size or build year | – |
| CMA CGM Georg Forster | 9702144 | beam | – |
| CMA CGM Goya | 9365972 | beam | – |
| CMA CGM Grace Bay | 9938145 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| CMA CGM Greenland | 9895006 | beam, yard no., call sign | – |
| CMA CGM Hermes | 9882499 | build date, yard no., builder, tonnage, second source: flag, second source: size or build year | – |
| CMA CGM Jacques Cartier | 9454450 | yard no., second source: size or build year | – |
| CMA CGM Jean Mermoz | 9776420 | beam | – |
| CMA CGM Kailas | 9339545 | beam | – |
| CMA CGM Khao Sok | 9925837 | beam, yard no., builder, call sign | – |
| CMA CGM Kimberley | 9894973 | beam, yard no., builder, tonnage, length, home port, second source: flag, second source: size or build year | – |
| CMA CGM Kou Rou | 9845659 | beam, tonnage, length | – |
| CMA CGM La Traviata | 9299795 | second source: size or build year | – |
| CMA CGM Lamartine | 9409194 | yard no., second source: size or build year | – |
| CMA CGM Laperouse | 9454412 | second source: size or build year | – |
| CMA CGM Loire | 9674531 | tonnage, second source: size or build year | – |
| CMA CGM Louis Bleriot | 9776432 | beam | – |
| CMA CGM Marseille | 9709207 | beam, yard no., call sign | – |
| CMA CGM Maui | 9938157 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| CMA CGM Mermaid | 9961283 | yard no., call sign | – |
| CMA CGM Mombasa | 9367815 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| CMA CGM Mozart | 9280615 | beam, second source: size or build year | – |
| CMA CGM Nabucco | 9299630 | yard no., second source: size or build year | – |
| CMA CGM Nador | 9396696 | beam | – |
| CMA CGM ORSAY | 1028059 | beam, yard no., official name, call sign | – |
| CMA CGM Osiris | 9882504 | build date, beam, yard no., builder, tonnage, length, second source: flag | – |
| CMA Cgm Pegasus | 9399210 | yard no., second source: size or build year | – |
| CMA CGM Puget | 9248124 | yard no., second source: size or build year | – |
| CMA CGM Red | 9690107 | yard no., second source: size or build year | – |
| CMA CGM Rundale | 9961300 | beam, yard no., call sign | – |
| CMA CGM Saint Germain | 9987201 | beam, call sign, second source: flag | – |
| CMA CGM Saint Laurent | 9709219 | beam, yard no., official name, call sign | – |
| CMA CGM Salamanque | 9961348 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| CMA CGM Seine | 9987196 | beam, call sign, second source: flag | – |
| CMA CGM Sinnamary | 9845673 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| CMA CGM Sintra | 9961362 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| CMA CGM Sydney | 9315953 | beam | – |
| CMA CGM Tage | 9674555 | yard no., builder, tonnage, second source: flag, second source: size or build year | – |
| CMA CGM Tiga | 9938418 | beam, yard no., builder, call sign | – |
| CMA CGM Titan | 9399222 | yard no., second source: flag, second source: size or build year | – |
| Cma Cgm Titus | 9450636 | beam, yard no., builder | – |
| CMA CGM Tivoli | 9961312 | beam, yard no., call sign, tonnage | – |
| CMA CGM Tokyo | 9629380 | beam | – |
| CMA CGM Ural | 9705079 | builder, tonnage, second source: size or build year | – |
| CMA CGM Vasco de Gama | 9706889 | beam, builder | – |
| CMA CGM Vendome | 9987213 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| CMA CGM Zephyr | 9882487 | yard no., builder, tonnage, home port, second source: flag, second source: size or build year | – |
| CMA CGM Zheng He | 9706906 | beam | – |
| Cosco Osaka | 9400291 | beam, yard no. | – |
| Cosco Shipping Panama | 9732606 | official name, second source: size or build year | – |
| CPO Jacksonville | 9445576 | beam, official name | – |
| Irenes Rainbow | 9303780 | beam, yard no., official name, second source: size or build year | – |
| Ital Laguna | 9322463 | beam, official name | – |
| MCC Kyoto | 9357547 | beam, builder, official name | – |
| Nefeli | 9491628 | official name, second source: size or build year | – |
| Nicolas Delmas | 9220861 | beam, yard no. | – |
| Seatrade Orange | 9690092 | yard no., builder, official name, second source: size or build year | – |
| Seatrade White | 9756092 | yard no., builder, official name, second source: size or build year | – |
| Zim Tarragona | 9471214 | beam, official name | – |

### American Bureau of Shipping (16)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| Akadimos | 9706308 | second source: size or build year | Lloyd's Register |
| APL Boston | 9597496 | yard no., second source: size or build year | – |
| APL Columbus | 9597525 | beam, yard no. | – |
| APL DETROIT | 9632208 | beam, yard no., official name | – |
| APL Miami | 9597549 | beam, yard no. | – |
| APL New York | 9597484 | beam, yard no., length | – |
| APL Pheonix | 9597501 | beam, yard no., official name, call sign, tonnage, home port, second source: flag | – |
| APL Saipan | 9239850 | build date, yard no., builder, tonnage, second source: flag, second source: size or build year | – |
| APL Savannah | 9597513 | beam, yard no. | – |
| APL Vancouver | 9597472 | yard no., second source: size or build year | – |
| CMA CGM Barracuda | 9322475 | beam | – |
| CMA CGM Ganges | 9718117 | build date, yard no., builder, tonnage, second source: flag, second source: size or build year | – |
| CMA CGM Gulf Express | 9239874 | build date, beam, yard no., builder, call sign, tonnage, length, second source: flag | – |
| Ital Lirica | 9322487 | yard no., official name, second source: size or build year | – |
| Ital Lunare | 9322499 | yard no., official name, second source: size or build year | – |
| Maersk Langkloof | 9635652 | beam, yard no., official name | – |

### China Classification Society (12)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| CMA CGM Columbia | 9722663 | beam | Bureau Veritas |
| CMA CGM Concorde | 9839208 | beam, yard no., builder | Bureau Veritas |
| CMA CGM Jacques Joseph | 9729104 | beam, yard no., official name | DNV |
| CMA CGM Jacques Saadé | 9839179 | beam, builder, official name, second source: flag | Bureau Veritas |
| CMA CGM Louvre | 9839143 | beam | Bureau Veritas |
| CMA CGM Montmartre | 9839155 | beam | Bureau Veritas |
| CMA CGM Niagara | 9722675 | yard no., second source: size or build year | Bureau Veritas |
| CMA CGM Palais Royal | 9839181 | beam, builder | Bureau Veritas |
| CMA CGM Rivoli | 9839193 | beam, builder | Bureau Veritas |
| CMA CGM Rodolphe | 9729075 | builder | DNV |
| CMA CGM Sorbonne | 9839210 | beam, yard no., builder, call sign, tonnage, home port, flag | Bureau Veritas |
| CMA CGM Trocadero | 9839167 | beam, call sign, tonnage, flag | Bureau Veritas |

### Indian Register of Shipping (2)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| Lilly Schulte | 9449106 | builder, official name | DNV |
| SITC Semarang | 9377133 | official name | DNV |

### Lloyd's Register (1)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| Edison | 9463011 | yard no., home port, second source: size or build year | – |

### Not listed by IACS (1)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| Marion Dufresne | 7208388 | yard no., official name, tonnage, home port | – |

## Ships to look up on ITU

102 ships would gain something from the ITU register (MARS). Each link opens the search page. A ship's own page has an address (`mmsapp.itu.int/mmsapp/shipstation/one/…`), but its number is ITU's own and I cannot work it out, so send that address with any screenshot and it becomes the reference. Paste the call sign there. Where two are shown, the sources differ, so try both. If none is shown or nothing is found, search by the name, then the old name.

- **Quicker:** search the ship name `CMA CGM`, which matches partial names: 461 records on 31 pages, of which 1–8 are done. MARS blocked at page 9, so it seems to limit how many pages you can open in a sitting. Then try `APL`. Copied text or saved pages work as well as screenshots.
- **Check the match:** the name or IMO number should agree. The "ship ID" column is often a national number, not the IMO number.
- **Check the date:** an old record can carry an earlier flag and MMSI.
- **Already checked, so not listed:** 36 ships. This includes some whose flag or name is still unsettled above, where ITU alone will not decide it, and APL Saipan, whose ITU record is old.

| Ship | IMO | Call sign | What it would settle | ITU |
|---|---|---|---|---|
| CMA CGM DAVAO (was San Alessio) | 9347293 | 9HA5617, A8PG8 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM DEBUSSY (was CPO Jacksonville) | 9445576 | A8UL5 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM DOLPHIN (was Ital Lirica) | 9322487 | ICEI | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Eiffel | 9248112 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Elbe | 9674529 | 9HA3731 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Endurance | 9951549 | 9HA5974 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Ermitage | 9961295 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Estelle | 9729116 | 9HA4743 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Everglade | 9894985 | – | MMSI, call sign, flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM F.SAGAN | 9356696 | 3FVR2 | current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Fort Bourbon | 9966752 | FMZV | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Fort James | 9966764 | FNAC | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM FORT ROYAL | 9809837 | FLUY | current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM FORTDEFRANCE | 9809825 | FLDJ | current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM FUZHOU (was Viking Merlin) | 9596313 | 9HA5608, 9V5029 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Galapagos | 9894997 | FMPT | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Ganges | 9718117 | OXZO2 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Gemini | 9410791 | 9HA4974 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Grace Bay | 9938145 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Greenland | 9895006 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM GUARANI (was Mercosul Guarani) | 9234135 | S6HU6, PPXT | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Gulf Express | 9239874 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Hamlet | 9763710 | MSAV4 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Helium | 9996721 | 9HA6383 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Hermes | 9882499 | 9HA5498 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Innovation | 9951525 | 9HA5896 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Iron | 9996678 | 9HA6237 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM ISKENDERUN (was Nordsummer) | 9321902 | 9HA5480 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Ivanhoe | 9365805 | 9HA5951, A8NO9 | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM J JOSEPH (was CMA CGM Jacques Joseph) | 9729104 | 9HA4667 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Jean Gabriel | 9729128 | 9HA4767 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Jean Mermoz | 9776420 | 9HA4798 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Kailas | 9339545 | 3ECM4 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Khao Sok | 9925837 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Kimberley | 9894973 | FMPR | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM KOUROU (was CMA CGM Kou Rou) | 9845659 | VRRM8 | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Lamartine | 9409194 | 9HA5001 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM LEBU (was Seaspan Lebu) | 9443463 | 9HA5595, VRGT2 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Lisa Marie | 9729099 | 9HA4652 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Loire | 9674531 | 9HA3739 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Louga | 9745550 | 9HA4747 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Marco Polo | 9454436 | C6EK8, 2FYD5 | current name and flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM MARLIN | 9322463 | ICBF | current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Marseille | 9709207 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Maui | 9938157 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM MENDELSSOHN (was Lilly Schulte) | 9449106 | ATEQ2, A8XS2 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Mermaid | 9961283 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Mombasa | 9367815 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Montoir | 9348443 | 9HA5322 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Neva | 9745548 | 9HA4749 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Niagara | 9722675 | 9HA4133 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM NINGBO (was President Kennedy) | 9295218 | 9HA6171, WPKW | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM NOUADHIBOU (was Pocahontas) | 9376892 | 9HA5451, D5PJ2 | MMSI, current call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM ORANGE (was Seatrade Orange) | 9690092 | 9HA6162, D5LJ7 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM ORSAY | 1028059 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM OSAKA (was Cosco Osaka) | 9400291 | 3ETG9 | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Osiris | 9882504 | 9HA5531 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM PARANAGUA (was Letavia) | 9246683 | 9HA5542, A8GX4 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA Cgm Pegasus | 9399210 | 9HA2126 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Pelleas | 9365788 | 9HA3489, A8NO7 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM PHOENIX (was APL Pheonix) | 9597501 | – | MMSI, call sign, second source for flag, current name and flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Platinum | 9996707 | 9HA6318 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Pregolia | 9745500 | 9HA4748 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Puget | 9248124 | C6SR7, CQIZ8 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Red | 9690107 | 9HA6161, D5LR9 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Rodolphe | 9729075 | 9HA4412 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Rundale | 9961300 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM SAHARA | 9220861 | C6SF5 | current flag, current official name | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM SAIGON (was MCC Kyoto) | 9357547 | D5QC6 | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Salamanque | 9961348 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM SAN ANTONIO (was Moen Island) | 9294173 | 9HA5576, V7ES7 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Seine | 9987196 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM SEMARANG (was SITC Semarang) | 9377133 | ATIP2, HPFX | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Sinnamary | 9845673 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Sintra | 9961362 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Sorbonne | 9839210 | – | MMSI, call sign, flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM ST. LAURENT (was CMA CGM Saint Laurent) | 9709219 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM SURABAYA (was Sunshine Bandama) | 9412830 | 9HA5723, 9V6445 | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Sydney | 9315953 | 3ETJ4 | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Tage | 9674555 | 9HA3777 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM TARRAGONA (was Zim Tarragona) | 9471214 | 4XFA | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Tiga | 9938418 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Titan | 9399222 | 9HA2146 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM TITUS | 9450636 | FLVP | current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Tivoli | 9961312 | – | MMSI, call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Tokyo | 9629380 | D5EG8 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Trocadero | 9839167 | – | MMSI, call sign, flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Ural | 9705079 | 9HA3845 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Vendome | 9987213 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM VOLTAIRE (was Maersk Langkloof) | 9635652 | D5DF2 | MMSI, current flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM WHITE (was Seatrade White) | 9756092 | D5LS2, V7JB8 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMA CGM Zephyr | 9882487 | 9HA5465 | MMSI, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMACGM FORTSTE MARIE | 9261906 | FQXJ | current flag, current official name | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMACGM JACQUES SAADE (was CMA CGM Jacques Saadé) | 9839179 | FLZE | second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMACGM LOUIS BLERIOT (was CMA CGM Louis Bleriot) | 9776432 | 9HA4811 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMACGM SAINT GERMAIN (was CMA CGM Saint Germain) | 9987201 | – | MMSI, call sign, second source for flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| CMACGMFORT ST PIERR (was CMA CGM Fort St Pierre) | 9261891 | – | call sign | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Edison | 9463011 | 2DXY2 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Kuo Lin | 9796511 | 9HA6212, C6DB5 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Kuo Long | 9796509 | 9HA6211, VRQF2 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Marion Dufresne | 7208388 | FRES | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| NOAH (was CMA CGM Agadir) | 9265586 | – | current name and flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
