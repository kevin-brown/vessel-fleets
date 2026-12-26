# CMA CGM fleet review, 25 December 2026 (first batch)

Scope is the spider's: CMA CGM, APL and Mercosul Line.

## The batch: `next_quickstatements.txt`

3374 commands:

- **131 existing ships** get CMA CGM as operator.
- **32 new items** are created for ships with no Wikidata item found by IMO number or name.
- **Ship details** are filled in where an item lacked them and a citable source had them (see below).
- **362 statements are removed** where a sourced fact disagrees with an unsourced one: 57 ports of registry, 99 flags, 121 call signs, 44 MMSI numbers, 12 operators, 10 lengths, 10 gross tonnages, 4 official names, 4 draughts, 1 yard numbers. One of the flags is "Nazism" on CMA CGM Jacques Saadé (Q103459981).
- **Labels** replace "IMO 1234567" placeholders and old names, and the old names are kept as aliases.
- **No ranks** are set. No preferred statement on these items was in the way, so none is changed.

The preview changes the current flag of 138 existing ships and gives 36 ships a first one.

**Sources:** 2386 lines carry a reference. The rest create items, set labels, aliases and descriptions, or remove statements.

Lint passes with no errors. The preview shows no failing lines. It does report ten items with two flags and no end date, which is expected from the rule below. It ran against item copies taken on 25 and 26 December.

## How disagreements are handled

- **Sourced** means a reference with a URL or "stated in". "Imported from Wikipedia" alone counts as unsourced.
- **One side unsourced:** the unsourced statement is removed and the sourced value kept or added.
- **Both sourced:** both stay, each with its source. See the table below.
- **ITU dates:** ITU references carry the record's update date as publication date. Only a record from 2024 or later replaces an unsourced value. The detail-page references you sent have no date.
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
| 9434917 | Q83626683 | CMA CGM Manaus | call sign | VREX7 (older source) | ATDR2 (ITU) |
| 9434905 | Q83627197 | CMA CGM Vitoria | flag | Hong Kong (older source) | India (ITU) |
| 9434929 | Q83632381 | CMA CGM Vila Do Conde | call sign | VRFE9 (older source) | ATHJ2 (ITU) |
| 9780653 | Q57313767 | CMA CGM Shakespeare | flag | Hong Kong (older source) | United Kingdom (ITU) |
| 9374442 | Q15794504 | CMA CGM Pemba | flag | Marshall Islands (older source) | Malta (ITU) |
| 9400069 | Q86059392 | CMA CGM Xiamen | flag | USA (older source) | Malta (ITU) |
| 9299812 | Q83601791 | CMA CGM Norma | call sign | FMHQ (older source) | 9HA5346 (ITU) |
| 9450600 | Q83631861 | CMA CGM Figaro | flag | France (older source) | Malta (ITU) |
| 9331165 | Q83632276 | CMA CGM Verdi | flag | Liberia (older source) | Malta (ITU) |
| 9331165 | Q83632276 | CMA CGM Verdi | call sign | D5JQ7 (older source) | 9HA5692 (ITU) |
| 9694543 | Q83639128 | CMA CGM Kribi | call sign | V7GM4 (older source) | 9HA5373 (ITU) |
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

Sources are the DNV Vessel Register, US Coast Guard PSIX, EU MRV, ITU MARS, and the ABS and Indian Register records you sent. This covers 208 existing and new ships. The new ships get the same details; the middle column counts existing items only.

| Detail | Added to existing items | Still missing |
|---|---|---|
| Date built | 123 | 96 |
| Beam | 120 | 67 |
| Official name | 106 | 11 |
| Owner (only where it is CMA CGM) | 59 | 134 |
| Port of registry | 45 | 8 |
| Yard number | 56 | 58 |
| Call sign | 51 | 6 |
| Length | 16 | 23 |
| Draught | 23 | not counted |
| Gross tonnage | 10 | 27 |
| Builder | 11 | 51 |
| MMSI | 136 | 6 |

- **MMSI:** 136 from the ITU register (MARS). It refused further requests (HTTP 403) several times, so the rest are in [Ships to look up on ITU](#ships-to-look-up-on-itu). A US record from 2022 for APL Saipan is left out, and so are UK records from 2018 where a Malta one exists: those numbers are probably obsolete.
- **Container capacity (TEU)** was not found in these sources and is not filled.
- **Owner:** single-ship and leasing companies are not added.
- **Bureau Veritas** was not used: its search needs a key from its own web page. Its ships rely on the Coast Guard and EU records.
- **Builder:** yards without a clear Wikidata item are left out.

## Added from the ITU lookup

I searched Wikidata by IMO number for the unmatched ITU ships, and by name where that found nothing. 109 existing items now get flag, call sign, MMSI and name from ITU, 46 of them with new labels.

- **Operator:** added for 6 that EU MRV 2025 lists under a CMA company (CMA CGM Spirit, CMA CGM Quest, CMA CGM Agatha, CMA CGM Shakespeare, CMA CGM Green, CMA CGM Argentina). A CMA CGM name on ITU does not show who operates a ship, so the rest get no operator.
- **Not filled in:** build date, size, yard and tonnage for these ships. The counts under Ship details and Gaps do not include them.
- **CMA CGM Mexico** (Q104379728) is matched by name and EU MRV, as ITU gives no IMO number.

## Judgement calls

- **ABS timeline dates:** flag changes are dated from the ABS vessel timeline. Where it shows a ship's only flag, or an entry dated before the ship was built, I added no date, since that looks like the date the record was made.
- **CMA CGM Voltaire** (9635652, was Maersk Langkloof): ABS shows Liberia and then Malta, but gives both on 23 November 2016 along with three names, so I added Malta undated and still remove the unsourced Liberia statement. An Equasis history would let the Liberia period go back in.
- **Gross tonnage** is ABS's registered (ITC) figure, 109,699 for the APL ships, not its estimate of 109,712. Where Wikidata's 109,712 has a source, both are kept.
- **Coast Guard lengths are not used.** PSIX gives registered length, which is shorter than overall length (CMA CGM Amazon: 288.2 m against 299.99 m from ABS). I had treated the two as the same; those lines and the removals that rested on them are out.
- **Which ships.** Those the EU MRV 2025 report lists under a CMA CGM company (CMA CGM SA, CMA Ships, CMA CGM International Shipping, CMA CGM Asia Shipping) and that carry a CMA CGM or APL name. That company is the ship manager in the ISM sense. I took it, together with the name, as enough for operator.
- **Age of the evidence.** The report covers 2025. A tracker was used to check current names, but a ship could have left since.
- **APL ships** in this batch get CMA CGM as operator, because that is the company the source names.
- **No start dates** on the new operator statements: the source gives none.
- **Flags added** come from ITU, the EU MRV port of registry, class registers or the US Coast Guard.
- **Coast Guard records** are used only where the newest certificate is from 2020 or later.
- **Left out:** Mont Ventoux (9129586) and Aknoul (8917883), which are under CMA companies but carry other names. 
- **Stena Forecaster** stays as CMA CGM's: The Ferry Site and Stena RoRo's fleet page both say so.

## Not covered yet

This is not the whole fleet. CMA CGM runs about 700 ships.

- **Chartered ships.** These need the tonnage providers' fleet lists. Well over 100 Wikidata items with CMA CGM-type names still have no operator, some of them long sold or renamed.
- **Ships that did not call in Europe** in 2025 under a CMA company, and recent deliveries.
- **Mercosul Line and most APL ships** outside the EU report.
- **Out-of-date flags:** see the last section.

**Seen on ITU with no Wikidata item** (99 records; neither the IMO number nor the name found this ship). They need a source for the operator before an item is made for CMA CGM:

| Ship | IMO | Call sign | MMSI | Flag | ITU updated |
|---|---|---|---|---|---|
| CMA CGM Adventure | 9951575 | 9HA6168 | 249210000 | Malta | 2 June 2025 |
| CMA CGM Alceste | 9997036 | 9HA6647 | 248469000 | Malta | 1 October 2026 |
| CMA CGM Alhambra | 9961336 | 9HA6101 | 249082000 | Malta | 2 December 2024 |
| CMA CGM Almaviva | 9450648 | 9HA6068 | 249021000 | Malta | 3 January 2025 |
| CMA CGM Amazonia | 9938298 | 9HA6024 | 256910000 | Malta | 2 April 2025 |
| CMA CGM Antigone | 9996989 | 9HA6384 | 249787000 | Malta | 6 January 2026 |
| CMA CGM Arctic | 9867841 | 9HA5601 | 229778000 | Malta | 2 October 2025 |
| CMA CGM Atlantic | 1093468 | 9HA6256 | 249420000 | Malta | 1 October 2026 |
| CMA CGM Austral | 1093494 | 9HA6610 | 248361000 | Malta | 2 November 2026 |
| CMA CGM Baalbeck | 9977713 | FNYJ | 228478900 | France | 12 June 2025 |
| CMA CGM Bahia | 9938248 | 9HA5899 | 256598000 | Malta | 3 June 2024 |
| CMA CGM Baikal | 9926207 | 9HA5991 | 256835000 | Malta | 2 July 2024 |
| CMA CGM Bali | 9867827 | 9HA5482 | 229393000 | Malta | 1 October 2026 |
| CMA CGM Belem | 9938286 | 9HA6023 | 256909000 | Malta | 1 October 2024 |
| CMA CGM Bellini | – | C6TH5 | 311632000 | Bahamas | 10 February 2017 |
| CMA CGM Berenice | 9997024 | 9HA6565 | 248231000 | Malta | 3 August 2026 |
| CMA CGM Berlioz | – | C6CP5 | 311000536 | Bahamas | 6 May 2019 |
| CMA CGM Better Ways | 9950557 | 9HA5893 | 256587000 | Malta | 4 May 2026 |
| CMA CGM Boldness | 9948243 | 9HA5956 | 256744000 | Malta | 4 May 2026 |
| CMA CGM Buzios | 9938250 | 9HA5926 | 256658000 | Malta | 2 July 2024 |
| CMA CGM Byblos | 9977725 | FNYK | 228479600 | France | 15 December 2026 |
| CMA CGM Carmen | 9997000 | 9HA6486 | 248039000 | Malta | 1 June 2026 |
| CMA CGM Chile | – | 9V3041 | 563288300 | Singapore | 20 October 2026 |
| CMA CGM Copper | 9996771 | 9HA6527 | 248137000 | Malta | 1 July 2026 |
| CMA CGM Cyrano | 1021087 | 9HA6537 | 248161000 | Malta | 3 August 2026 |
| CMA CGM D'Artagnan | 1021075 | 9HA6489 | 248046000 | Malta | 3 August 2026 |
| CMA CGM Daytona | 9976654 | 9HA5940 | 256707000 | Malta | 4 May 2026 |
| CMA CGM Dignity | 9897779 | 9HA5502 | 229463000 | Malta | 1 October 2026 |
| CMA CGM Dolomites | 9926221 | ONLY | 205239000 | Belgium | 5 November 2026 |
| CMA CGM Escurial | 9961374 | 9HA6186 | 249237000 | Malta | 2 April 2025 |
| CMA CGM Esmeralda | 9997012 | 9HA6512 | 248097000 | Malta | 1 June 2026 |
| CMA CGM Estoril | 9964297 | 9HA6650 | 248484000 | Malta | 2 November 2026 |
| CMA CGM Etosha | 9926219 | CQ2137 | 255915679 | Portugal (Madeira) | 28 October 2026 |
| CMA CGM Excellence | 9948217 | 9HA5857 | 256482000 | Malta | 4 May 2026 |
| CMA CGM Exemplarity | 9948229 | 9HA5858 | 256485000 | Malta | 4 May 2026 |
| CMA CGM Fiordland | 9969106 | 5LNO9 | 636023410 | Liberia | 4 December 2026 |
| CMA CGM Fort Diamant | – | FNAE | 228469700 | France | 12 June 2025 |
| CMA CGM Gold | 9996783 | 9HA6593 | 248340000 | Malta | 2 November 2026 |
| CMA CGM Grand Palais | – | 9V6664 | 563318300 | Singapore | 20 October 2026 |
| CMA CGM Guarani | – | S6HU6 | 563193300 | Singapore | 20 October 2026 |
| CMA CGM Harmony | 9952828 | 9HA5997 | 256849000 | Malta | 4 May 2026 |
| CMA CGM Hope | 9897755 | 9HA5466 | 229326000 | Malta | 6 January 2026 |
| CMA CGM Hydra | – | C6EK6 | 311000921 | Bahamas | 28 March 2025 |
| CMA CGM Iguacu | 9859131 | 9HA5398 | 215966000 | Malta | 6 January 2026 |
| CMA CGM Imagination | 9948231 | 9HA5955 | 256745000 | Malta | 4 May 2026 |
| CMA CGM Indian | 1093470 | 9HA6609 | 248363000 | Malta | 1 October 2026 |
| CMA CGM Indianapolis | 9953717 | 9HA5878 | 256542000 | Malta | 4 May 2026 |
| CMA CGM Integrity | 9897781 | 9HA5503 | 229464000 | Malta | 1 September 2022 |
| CMA CGM J. Adams | 9780885 | 9HA4999 | 215181000 | Malta | 4 August 2021 |
| CMA CGM Jakarta | 9265574 | CQAJ9 | 255806195 | Portugal (Madeira) | 28 October 2026 |
| CMA CGM Kauri | 9938391 | 9HA6153 | 249186000 | Malta | 1 October 2026 |
| CMA CGM Kruger | 9969091 | 5LNA8 | 636023303 | Liberia | 4 December 2026 |
| CMA CGM Laguna | 9938171 | FMYQ | 228459700 | France | 15 December 2026 |
| CMA CGM Le Mans | 9994125 | 9HA6681 | 248560000 | Malta | 1 December 2026 |
| CMA CGM Legacy | 9951537 | 9HA5933 | 256676000 | Malta | 3 June 2024 |
| CMA CGM Liberty | 9897793 | 9HA5504 | 229465000 | Malta | 3 October 2022 |
| CMA CGM Litani | 9705055 | 9HA3793 | 256033000 | Malta | 4 April 2022 |
| CMA CGM Lorenzaccio | 1021104 | 9HA6635 | 248441000 | Malta | 2 November 2026 |
| CMA CGM Lotus | – | 6AJJ | 622112801 | Egypt | 17 March 2025 |
| CMA CGM Masai Mara | – | ONAA | 205178000 | Belgium | 7 October 2026 |
| CMA CGM Mercantour | 9969089 | 5LMZ6 | 636023293 | Liberia | 4 December 2026 |
| CMA CGM Mercury | 9996719 | 9HA6347 | 249682000 | Malta | 3 November 2025 |
| CMA CGM Monaco | 9946075 | 9HA5941 | 256700000 | Malta | 4 May 2026 |
| CMA CGM Monte Cristo | 1021051 | 9HA6402 | 249840000 | Malta | 2 March 2026 |
| CMA CGM Monza | 9953808 | 9HA6117 | 249121000 | Malta | 4 May 2026 |
| CMA CGM Musca | – | C6EK7 | 311000922 | Bahamas | 7 May 2025 |
| CMA CGM Nantong | 9349629 | 9HA5635 | 229916000 | Malta | 2 April 2024 |
| CMA CGM Osmium | 9996757 | 9HA6475 | 248002000 | Malta | 1 April 2026 |
| CMA CGM Ouvea | 9938406 | 9HA6200 | 249261000 | Malta | 1 October 2026 |
| CMA CGM Pacific | 1093482 | 9HA6255 | 249419000 | Malta | 1 December 2026 |
| CMA CGM Palmyre | 9977737 | FNYL | 228479700 | France | 15 December 2026 |
| CMA CGM Pantheon | 1028047 | FPBO | 228499800 | France | 15 December 2026 |
| CMA CGM Paraty | 9938262 | 9HA5980 | 256807000 | Malta | 3 February 2025 |
| CMA CGM Passion | 9951563 | 9HA6098 | 249076000 | Malta | 3 January 2025 |
| CMA CGM Patagonia | 9894961 | FMPQ | 228409800 | France | 12 July 2022 |
| CMA CGM Petra | 9977701 | FNXX | 228477600 | France | 15 December 2026 |
| CMA CGM Phoenix | – | KCPM | 338485000 | United States | 3 June 2025 |
| CMA CGM Pointe Du Piton | 9975234 | 9HA6035 | 256950000 | Malta | 1 October 2024 |
| CMA CGM Pointe Percee | 9975258 | 9HA6036 | 256951000 | Malta | 2 October 2025 |
| CMA CGM Pointe-Noire | 9975246 | 9HA6034 | 256948000 | Malta | 2 April 2025 |
| CMA CGM Pride | 9924429 | 9HA5650 | 229997000 | Malta | 6 January 2026 |
| CMA CGM Puerto Antioquia | – | C6GD7 | 311001218 | Bahamas | 20 February 2025 |
| CMA CGM Rhone | 9674543 | 9HA3778 | 229989000 | Malta | 2 March 2023 |
| CMA CGM Roi Arthur | 1021099 | 9HA6597 | 248346000 | Malta | 1 September 2026 |
| CMA CGM Sainte Anne | – | FNAD | 228469600 | France | 12 June 2025 |
| CMA CGM Santos | – | PU7596 | 710033540 | Brazil | 19 June 2025 |
| CMA CGM Sao Paulo | 9938274 | 9HA5981 | 256808000 | Malta | 3 February 2025 |
| CMA CGM Scandola | 9859129 | 9HA5325 | 215839000 | Malta | 6 January 2026 |
| CMA CGM Silver | 9996769 | 9HA6492 | 248051000 | Malta | 4 May 2026 |
| CMA CGM Silverstone | 9953793 | 9HA5998 | 256854000 | Malta | 4 May 2026 |
| CMA CGM Symi | 9867839 | 9HA5600 | 229779000 | Malta | 6 January 2026 |
| CMA CGM Syracuse | 9977751 | FNYM | 228479800 | France | 15 December 2026 |
| CMA CGM Taormina | 9977749 | FNYN | 228479900 | France | 15 December 2026 |
| CMA CGM Thorium | 9996745 | 9HA6420 | 249880000 | Malta | 2 March 2026 |
| CMA CGM Unity | 9897767 | 9HA5479 | 229389000 | Malta | 6 January 2026 |
| CMA CGM Visby | 9961324 | 9HA6072 | 249030000 | Malta | 2 September 2024 |
| CMA CGM Volga | 9705081 | 9HA3846 | 256169000 | Malta | 3 April 2023 |
| CMA CGM Wisdom | 9952830 | 9HA5999 | 256852000 | Malta | 3 January 2025 |
| CMA CGM Zingaro | 9926192 | CQ2153 | 255915695 | Portugal (Madeira) | 28 October 2026 |

A sensible next batch is the chartered ships, starting with Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas.

## Gaps ship by ship

154 of the 208 ships are missing something, rest on a weak single source, or both.

### Where to look

| Gap | Ships missing it | Possible sources | Access |
|---|---|---|---|
| MMSI | 6 | [Equasis](https://www.equasis.org), [IMO GISIS](https://gisis.imo.org), [ITU MARS](https://www.itu.int/mmsapp/ShipStation/list) | Equasis and GISIS need your login. Search MARS in your browser, by call sign |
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
| APL Boston | 9597496 | Q117046834 | owner | operator | USCG |
| APL Columbus | 9597525 | Q117046837 | owner | operator | USCG |
| APL DETROIT | 9632208 | Q112161591 | owner, official name | – | USCG |
| APL Dublin | 9601314 | Q84262774 | owner | – | DNV |
| APL Miami | 9597549 | Q83641591 | owner | operator | USCG |
| APL New York | 9597484 | Q107071875 | owner | operator | USCG |
| APL Paris | 9601302 | Q83631877 | owner | – | DNV |
| APL Pheonix | 9597501 | Q116980528 | owner, tonnage, home port | operator | neither |
| APL Saipan | 9239850 | new | MMSI, owner | operator | USCG |
| APL Savannah | 9597513 | Q83651781 | owner | operator | USCG |
| APL Southampton | 9462017 | Q83638404 | owner | – | DNV |
| APL Vancouver | 9597472 | Q117046832 | owner | operator | USCG |
| Akadimos | 9706308 | Q104034827 | owner | operator | USCG |
| CC CHAMPS ELYSEES | 9839131 | Q104379689 | owner, builder | operator | neither |
| CMA CGM Adonis | 9882528 | new | owner, beam, yard no., builder, tonnage, length | operator, flag, size or build year | USCG |
| CMA CGM Africa Three | 9451939 | Q52379277 | – | operator | USCG |
| CMA CGM Africa Two | 9451927 | Q83632235 | owner, beam | operator | neither |
| CMA CGM Altamira | 9961350 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Ambition | 9951551 | new | owner | – | DNV |
| CMA CGM Andromeda | 9410727 | Q2388024 | owner | operator | USCG |
| CMA CGM Antoine de Saint Exupery | 9776418 | Q50016014 | owner, yard no. | operator | neither |
| CMA CGM Apollon | 9882516 | new | owner, builder | operator | USCG |
| CMA CGM Aquila | 9410741 | Q83631926 | owner, beam, yard no. | operator | USCG |
| CMA CGM Argon | 9996692 | new | owner | – | DNV |
| CMA CGM Barracuda | 9322475 | Q105764487 | owner | operator | USCG |
| CMA CGM Benjamin Franklin | 9706891 | Q22248113 | beam, builder | – | USCG |
| CMA CGM Big Sur | 9938169 | new | owner, builder | operator | neither |
| CMA CGM Blue Whale | 9317963 | Q83641264 | owner, yard no., length | operator, size or build year | USCG |
| CMA CGM Callisto | 9410753 | Q83638403 | owner | operator | USCG |
| CMA CGM Cape Cod | 9938133 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Carl Antoine | 9729087 | Q84264160 | owner | – | DNV |
| CMA CGM Cayenne | 9709192 | Q104034959 | owner, beam | operator | USCG |
| CMA CGM Cedrus | 9938121 | new | owner, yard no., builder, tonnage, length | operator, size or build year | USCG |
| CMA CGM Cendrillon | 9449819 | Q83638589 | – | operator | USCG |
| CMA CGM Centaurus | 9410777 | Q83631982 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Chopin | 9280603 | Q83630920 | – | operator | neither |
| CMA CGM Cobalt | 9996680 | new | owner | – | DNV |
| CMA CGM Columba | 9410789 | Q83631369 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Columbia | 9722663 | Q104035593 | owner, beam | operator | USCG |
| CMA CGM Concorde | 9839208 | Q140701241 | owner, beam, yard no., builder | – | neither |
| CMA CGM Constanza | 9471202 | Q126202898 | owner, beam, yard no. | operator | USCG |
| CMA CGM Corte Real | 9454400 | Q1593454 | – | size or build year | USCG |
| CMA CGM Eiffel | 9248112 | Q106319806 | owner, beam, length | operator | USCG |
| CMA CGM Elbe | 9674529 | Q141437618 | owner, yard no., tonnage | size or build year | USCG |
| CMA CGM Endurance | 9951549 | new | owner | – | DNV |
| CMA CGM Ermitage | 9961295 | Q130361050 | owner, beam, yard no. | operator | neither |
| CMA CGM Estelle | 9729116 | Q84264171 | owner | – | DNV |
| CMA CGM Everglade | 9894985 | new | owner, build date, beam, yard no., builder, tonnage, length, home port | operator | neither |
| CMA CGM Fort Bourbon | 9966752 | new | owner | – | DNV |
| CMA CGM Fort De France | 9809825 | Q104378566 | owner, beam, builder | operator | USCG |
| CMA CGM Fort Fleur Depee | 9809851 | Q104378569 | owner, beam, builder | – | USCG |
| CMA CGM Fort James | 9966764 | new | owner | – | DNV |
| CMA CGM Fort Royal | 9809837 | Q104378567 | owner, beam, builder | operator | neither |
| CMA CGM Fort Saint Charles | 9809849 | Q104378568 | owner, beam, builder | – | neither |
| CMA CGM Fort St Pierre | 9261891 | Q2931718 | owner, beam | operator | USCG |
| CMA CGM Fort Ste Marie | 9261906 | Q22248256 | owner, beam, yard no. | operator | USCG |
| CMA CGM Galapagos | 9894997 | new | owner, yard no., builder, tonnage, home port, length | operator, size or build year | USCG |
| CMA CGM Ganges | 9718117 | new | owner | operator | USCG |
| CMA CGM Gemini | 9410791 | Q83597654 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Georg Forster | 9702144 | Q21512813 | beam | – | neither |
| CMA CGM Goya | 9365972 | Q52377771 | owner, beam | operator | neither |
| CMA CGM Grace Bay | 9938145 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Greenland | 9895006 | Q138027004 | owner, beam, yard no. | – | neither |
| CMA CGM Gulf Express | 9239874 | new | owner | operator | USCG |
| CMA CGM Helium | 9996721 | new | owner | – | DNV |
| CMA CGM Hermes | 9882499 | Q141255687 | owner, build date, yard no., builder, tonnage, length | operator, size or build year | USCG |
| CMA CGM Iron | 9996678 | new | owner | – | DNV |
| CMA CGM Jacques Cartier | 9454450 | Q5012848 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Jacques Joseph | 9729104 | Q84264166 | owner, beam, yard no. | – | DNV |
| CMA CGM Jacques Saadé | 9839179 | Q103459981 | owner, beam, builder | operator | neither |
| CMA CGM Jean Gabriel | 9729128 | Q84264173 | owner | – | DNV |
| CMA CGM Jean Mermoz | 9776420 | Q83493152 | owner, beam | operator | neither |
| CMA CGM Kailas | 9339545 | Q84261011 | owner, beam | operator | USCG |
| CMA CGM Khao Sok | 9925837 | Q136745427 | owner, beam, yard no., builder | – | neither |
| CMA CGM Kimberley | 9894973 | new | owner, beam, yard no., builder, tonnage, length, home port | operator, size or build year | USCG |
| CMA CGM Kou Rou | 9845659 | Q101934185 | owner, beam, tonnage, length | operator | neither |
| CMA CGM La Traviata | 9299795 | Q2116458 | – | operator, size or build year | USCG |
| CMA CGM Lamartine | 9409194 | Q83637668 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Laperouse | 9454412 | Q5012850 | – | size or build year | USCG |
| CMA CGM Lisa Marie | 9729099 | Q84264165 | owner | – | DNV |
| CMA CGM Loire | 9674531 | Q102159323 | owner, tonnage, length | operator, size or build year | USCG |
| CMA CGM Louga | 9745550 | Q83651955 | owner, builder | – | DNV |
| CMA CGM Louis Bleriot | 9776432 | Q106322080 | owner, beam | operator | neither |
| CMA CGM Louvre | 9839143 | Q104379690 | owner, beam | operator | neither |
| CMA CGM Marseille | 9709207 | Q104034960 | owner, beam, yard no. | – | USCG |
| CMA CGM Maui | 9938157 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Mermaid | 9961283 | Q125946647 | owner, yard no. | – | neither |
| CMA CGM Mombasa | 9367815 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Montmartre | 9839155 | Q104379692 | owner, beam | operator | neither |
| CMA CGM Mozart | 9280615 | Q52354029 | owner, beam | operator, size or build year | USCG |
| CMA CGM Murcia | 9461594 | Q52379356 | owner | operator | neither |
| CMA CGM Nabucco | 9299630 | Q52355062 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Nador | 9396696 | Q83490730 | owner, beam | operator | neither |
| CMA CGM Neva | 9745548 | Q84264223 | owner, builder | – | DNV |
| CMA CGM Niagara | 9722675 | Q83492904 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM ORSAY | 1028059 | Q142289146 | owner, beam, yard no. | – | USCG |
| CMA CGM Osiris | 9882504 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | USCG |
| CMA CGM Palais Royal | 9839181 | Q104379694 | owner, beam, builder | operator | neither |
| CMA CGM Platinum | 9996707 | new | owner | – | DNV |
| CMA CGM Pregolia | 9745500 | Q84264220 | owner, builder | – | DNV |
| CMA CGM Puget | 9248124 | Q83631968 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Red | 9690107 | Q108377129 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Rivoli | 9839193 | Q104379696 | owner, beam, builder | operator | neither |
| CMA CGM Rodolphe | 9729075 | Q84264158 | owner, builder | – | DNV |
| CMA CGM Rundale | 9961300 | Q131183110 | owner, beam, yard no. | operator | neither |
| CMA CGM Saint Germain | 9987201 | Q136205526 | owner, beam | operator | neither |
| CMA CGM Saint Laurent | 9709219 | Q83642092 | owner, beam, yard no. | operator | USCG |
| CMA CGM Salamanque | 9961348 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Samson | 9436379 | Q83638082 | owner, builder | – | DNV |
| CMA CGM Seine | 9987196 | Q134822879 | owner, beam | operator | neither |
| CMA CGM Sinnamary | 9845673 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Sintra | 9961362 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Sorbonne | 9839210 | Q110471341 | owner, beam, yard no., builder, tonnage, home port | operator | neither |
| CMA CGM Sydney | 9315953 | Q84264489 | owner, beam | operator | USCG |
| CMA CGM Tage | 9674555 | Q124067568 | owner, yard no., builder, tonnage, length | operator, size or build year | USCG |
| CMA CGM Tiga | 9938418 | Q136745445 | owner, beam, yard no., builder | – | neither |
| CMA CGM Titan | 9399222 | Q83638036 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Tivoli | 9961312 | Q134561444 | owner, beam, yard no., tonnage | – | neither |
| CMA CGM Tokyo | 9629380 | Q83642608 | owner, beam | operator | DNV |
| CMA CGM Trocadero | 9839167 | Q109061900 | owner, beam, tonnage | operator | neither |
| CMA CGM Ural | 9705079 | Q101922824 | owner, builder, tonnage, length | operator, size or build year | USCG |
| CMA CGM Vasco de Gama | 9706889 | Q21168542 | beam, builder | – | neither |
| CMA CGM Vendome | 9987213 | new | owner, build date, beam, yard no., builder, tonnage, length | operator | neither |
| CMA CGM Zephyr | 9882487 | new | owner, yard no., builder, tonnage, home port, length | operator, size or build year | USCG |
| CMA CGM Zheng He | 9706906 | Q21657725 | beam | – | neither |
| CMA Cgm Pegasus | 9399210 | Q85980835 | owner, yard no. | operator, size or build year | USCG |
| CPO Jacksonville | 9445576 | Q84262071 | owner, beam | operator | DNV |
| Cartagena Trader | 9436422 | Q83652490 | builder | – | DNV |
| Cma Cgm Africa Four | 9451965 | Q105767961 | – | operator | USCG |
| Cma Cgm Africa One | 9451915 | Q105767960 | – | operator | neither |
| Cma Cgm Dalila | 9450624 | Q105767912 | – | operator | USCG |
| Cma Cgm Titus | 9450636 | Q105767913 | owner, beam, yard no., builder | operator | USCG |
| Cosco Osaka | 9400291 | Q85981109 | owner, beam, yard no. | operator | DNV |
| Cosco Shipping Panama | 9732606 | Q104036003 | owner | operator, size or build year | USCG |
| Edison | 9463011 | Q83641537 | MMSI, owner, yard no., home port | size or build year | USCG |
| Irenes Rainbow | 9303780 | Q105303571 | owner, beam, yard no. | operator, size or build year | USCG |
| Irenes Rose | 9363417 | Q105765964 | builder | – | DNV |
| Ital Laguna | 9322463 | Q105764485 | owner, beam | operator | USCG |
| Ital Lirica | 9322487 | Q83631953 | owner | operator | USCG |
| Ital Lunare | 9322499 | Q52375687 | owner | operator | USCG |
| Kuo Lin | 9796511 | Q84264270 | MMSI, builder | – | DNV |
| Kuo Long | 9796509 | Q84264267 | MMSI, builder | – | DNV |
| Lilly Schulte | 9449106 | Q84262061 | MMSI, builder | – | DNV |
| MCC Kyoto | 9357547 | Q84260098 | owner, beam, builder | operator | neither |
| Maersk Langkloof | 9635652 | Q83638031 | owner | operator | USCG |
| Marion Dufresne | 7208388 | Q15833995 | MMSI, owner, yard no., official name, tonnage, home port | – | neither |
| Melbourne Strait | 9362736 | Q84261635 | builder | – | DNV |
| NYK Themis | 9356696 | Q52377431 | owner, beam, yard no. | – | DNV |
| Nefeli | 9491628 | Q105769553 | owner | operator, size or build year | USCG |
| Nicolas Delmas | 9220861 | Q52350310 | owner, beam, yard no. | operator | USCG |
| Nordmarsh | 9802499 | Q104378299 | yard no., builder | – | DNV |
| Seatrade Orange | 9690092 | Q108769779 | owner, yard no., builder | operator, size or build year | USCG |
| Seatrade White | 9756092 | Q107073206 | owner, yard no., builder | operator, size or build year | USCG |
| Zim Tarragona | 9471214 | Q84262120 | owner, beam | operator | USCG |

## Open questions

Equasis screenshots of the name, flag and company history (https://www.equasis.org, search by IMO number):

| IMO | Ship | What it settles |
|---|---|---|
| 9265586 | CMA CGM Agadir (Q85214874) | Records disagree. The US Coast Guard and a tracker show NOAH, Antigua and Barbuda. ITU (28 October 2026) shows CMA CGM Bangkok, Madeira, call sign CQAF9, MMSI 255806163. Which is current? It is still in the CSV |
| 8616283 | President Truman (Q52332709) | US Coast Guard says scrapped. The APL operator statement has no end date |
| 9632038 | MOL Quintet (Q83490519) | Now APL Esplanade (ITU agrees). Date of the rename |
| 9454436 | CMA CGM Marco Polo (Q761593) | The batch replaces United Kingdom with Bahamas on a Coast Guard record. Flag periods |

ITU records that are too old, or contradicted, to settle a flag or name:

| IMO | Ship | Question |
|---|---|---|
| 9295969 | CMA CGM Sambhar (Q83632047) | ITU last showed Malta on 2022-03-01, and Wikidata has another flag. Nothing added. Which is current? |
| 9295971 | CMA CGM America (Q52354830) | ITU last showed Malta on 2021-03-03, and Wikidata has another flag. Nothing added. Which is current? |
| 9302956 | CMA CGM Beira (Q105303504) | ITU last showed Malta on 2022-05-04, and Wikidata has another flag. Nothing added. Which is current? |
| 9318101 | CMA CGM Don Pascuale (Q84264500) | ITU last showed Malta on 2023-05-03, and Wikidata has another flag. Nothing added. Which is current? |
| 9334820 | CMA CGM Aqaba (Q84261038) | ITU last showed Malta on 2023-10-02, and Wikidata has another flag. Nothing added. Which is current? |
| 9351139 | CMA CGM Virginia (Q52377260) | ITU last showed Malta on 2023-08-01, and Wikidata has another flag. Nothing added. Which is current? |
| 9367827 | CMA CGM Zanzibar (Q105766162) | ITU last showed Malta on 2023-04-03, and Wikidata has another flag. Nothing added. Which is current? |
| 9453559 | CMA CGM Christophe Colomb (Q1023858) | ITU last showed Malta on 2022-05-04, and Wikidata has another flag. Nothing added. Which is current? |
| 9469572 | CMA CGM Alaska (Q83487965) | ITU last showed Malta on 2023-08-01, and Wikidata has another flag. Nothing added. Which is current? |
| 9477787 | CMA CGM Perth (Q105769051) | ITU last showed Malta on 2022-12-01, and Wikidata has another flag. Nothing added. Which is current? |
| 9635640 | CMA CGM Rimbaud (Q83652564) | ITU last showed Malta on 2023-11-01, and Wikidata has another flag. Nothing added. Which is current? |
| 9718105 | CMA CGM Mekong (Q104035392) | ITU last showed Malta on 2023-02-01, and Wikidata has another flag. Nothing added. Which is current? |
| 9294185 | Irenes Respect (Q83632170) | ITU showed CMA CGM Valparaiso on 1 November 2023. Is it still that ship's name? |
| 9674567 | Dalian No.2 C9200 6 (Q52380702) | ITU showed CMA CGM Thames on 2 June 2022. Is it still that ship's name? |
| 9261918 | CMA CGM Fort St Georges (Q18611010) | ITU has Malta (2023) and a newer Brazil record (19 June 2025) with no IMO number. No flag added |
| 9418377 | CMA CGM Veracruz (Q52378797) | ITU has Malta (2024) and a newer Brazil record (19 June 2025) with no IMO number. No flag added |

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

98 ships could gain something from their class register. The class comes from the [IACS vessels-in-class file](https://iacs.org.uk/membership/vessels-in-class) of 17 December 2026. Search each register by IMO number.

- **What a register can settle:** build date, size, tonnage, yard, call sign, name, home port and flag. Not the operator, and do not count on MMSI.
- **Left out:** 11 DNV-classed ships whose DNV record I have already used, 30 ships covered by ABS, Indian Register and Bureau Veritas records, and 17 ships missing nothing a register holds.
- **"Also listed with"** means IACS shows a second current entry. Try the first society first.

| Class society | Ships | Where to search |
|---|---|---|
| Bureau Veritas | 84 | [BV fleet search](https://marine-offshore.bureauveritas.com/bv-fleet) |
| China Classification Society | 12 | [CCS](https://www.ccs.org.cn) |
| Lloyd's Register | 1 | [Lloyd's Register](https://www.lr.org) |
| Not listed by IACS | 1 | Equasis names the class |

### Bureau Veritas (84)

I retrieved 12 ships from BV's fleet search before it returned server errors four times in a row. These are the rest; I can retry later.

In priority order: flag first, then call sign, then the number of facts missing. Stop wherever you like.

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| CMA CGM Adonis | 9882528 | beam, yard no., builder, tonnage, length, second source: flag, second source: size or build year | – |
| CMA CGM Everglade | 9894985 | build date, beam, yard no., builder, tonnage, length, home port | – |
| CMA CGM Kimberley | 9894973 | beam, yard no., builder, tonnage, length, home port, second source: size or build year | – |
| CMA CGM Altamira | 9961350 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Cape Cod | 9938133 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Galapagos | 9894997 | yard no., builder, tonnage, home port, length, second source: size or build year | – |
| CMA CGM Grace Bay | 9938145 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Hermes | 9882499 | build date, yard no., builder, tonnage, length, second source: size or build year | – |
| CMA CGM Maui | 9938157 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Mombasa | 9367815 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Osiris | 9882504 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Salamanque | 9961348 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Sinnamary | 9845673 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Sintra | 9961362 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Vendome | 9987213 | build date, beam, yard no., builder, tonnage, length | – |
| CMA CGM Zephyr | 9882487 | yard no., builder, tonnage, home port, length, second source: size or build year | – |
| CMA CGM Cedrus | 9938121 | yard no., builder, tonnage, length, second source: size or build year | – |
| CMA CGM Tage | 9674555 | yard no., builder, tonnage, length, second source: size or build year | – |
| CMA CGM Ural | 9705079 | builder, tonnage, length, second source: size or build year | – |
| CMA CGM Blue Whale | 9317963 | yard no., length, second source: size or build year | – |
| CMA CGM Elbe | 9674529 | yard no., tonnage, second source: size or build year | – |
| CMA CGM Khao Sok | 9925837 | beam, yard no., builder | – |
| CMA CGM Kou Rou | 9845659 | beam, tonnage, length | – |
| CMA CGM Loire | 9674531 | tonnage, length, second source: size or build year | – |
| CMA CGM Tiga | 9938418 | beam, yard no., builder | – |
| Cma Cgm Titus | 9450636 | beam, yard no., builder | – |
| CMA CGM Tivoli | 9961312 | beam, yard no., tonnage | – |
| Irenes Rainbow | 9303780 | beam, yard no., second source: size or build year | – |
| Seatrade Orange | 9690092 | yard no., builder, second source: size or build year | – |
| Seatrade White | 9756092 | yard no., builder, second source: size or build year | – |
| CMA CGM Aquila | 9410741 | beam, yard no. | – |
| CMA CGM Benjamin Franklin | 9706891 | beam, builder | – |
| CMA CGM Centaurus | 9410777 | yard no., second source: size or build year | – |
| CMA CGM Columba | 9410789 | yard no., second source: size or build year | – |
| CMA CGM Constanza | 9471202 | beam, yard no. | – |
| CMA CGM Eiffel | 9248112 | beam, length | – |
| CMA CGM Ermitage | 9961295 | beam, yard no. | – |
| CMA CGM Fort De France | 9809825 | beam, builder | – |
| CMA CGM Fort Fleur Depee | 9809851 | beam, builder | – |
| CMA CGM Fort Royal | 9809837 | beam, builder | – |
| CMA CGM Fort Saint Charles | 9809849 | beam, builder | – |
| CMA CGM Fort Ste Marie | 9261906 | beam, yard no. | – |
| CMA CGM Gemini | 9410791 | yard no., second source: size or build year | – |
| CMA CGM Greenland | 9895006 | beam, yard no. | – |
| CMA CGM Jacques Cartier | 9454450 | yard no., second source: size or build year | – |
| CMA CGM Lamartine | 9409194 | yard no., second source: size or build year | – |
| CMA CGM Marseille | 9709207 | beam, yard no. | – |
| CMA CGM Mozart | 9280615 | beam, second source: size or build year | – |
| CMA CGM Nabucco | 9299630 | yard no., second source: size or build year | – |
| CMA CGM ORSAY | 1028059 | beam, yard no. | – |
| CMA Cgm Pegasus | 9399210 | yard no., second source: size or build year | – |
| CMA CGM Puget | 9248124 | yard no., second source: size or build year | – |
| CMA CGM Red | 9690107 | yard no., second source: size or build year | – |
| CMA CGM Rundale | 9961300 | beam, yard no. | – |
| CMA CGM Saint Laurent | 9709219 | beam, yard no. | – |
| CMA CGM Titan | 9399222 | yard no., second source: size or build year | – |
| CMA CGM Vasco de Gama | 9706889 | beam, builder | – |
| Cosco Osaka | 9400291 | beam, yard no. | – |
| MCC Kyoto | 9357547 | beam, builder | – |
| Nicolas Delmas | 9220861 | beam, yard no. | – |
| CMA CGM Africa Two | 9451927 | beam | – |
| CMA CGM Antoine de Saint Exupery | 9776418 | yard no. | – |
| CMA CGM Cayenne | 9709192 | beam | – |
| CMA CGM Corte Real | 9454400 | second source: size or build year | – |
| CMA CGM Fort St Pierre | 9261891 | beam | – |
| CMA CGM Georg Forster | 9702144 | beam | – |
| CMA CGM Goya | 9365972 | beam | – |
| CMA CGM Jean Mermoz | 9776420 | beam | – |
| CMA CGM Kailas | 9339545 | beam | – |
| CMA CGM La Traviata | 9299795 | second source: size or build year | – |
| CMA CGM Laperouse | 9454412 | second source: size or build year | – |
| CMA CGM Louis Bleriot | 9776432 | beam | – |
| CMA CGM Mermaid | 9961283 | yard no. | – |
| CMA CGM Nador | 9396696 | beam | – |
| CMA CGM Saint Germain | 9987201 | beam | – |
| CMA CGM Seine | 9987196 | beam | – |
| CMA CGM Sydney | 9315953 | beam | – |
| CMA CGM Tokyo | 9629380 | beam | – |
| CMA CGM Zheng He | 9706906 | beam | – |
| Cosco Shipping Panama | 9732606 | second source: size or build year | – |
| CPO Jacksonville | 9445576 | beam | – |
| Ital Laguna | 9322463 | beam | – |
| Nefeli | 9491628 | second source: size or build year | – |
| Zim Tarragona | 9471214 | beam | – |

### China Classification Society (12)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| CMA CGM Columbia | 9722663 | beam | Bureau Veritas |
| CMA CGM Concorde | 9839208 | beam, yard no., builder | Bureau Veritas |
| CMA CGM Jacques Joseph | 9729104 | beam, yard no. | DNV |
| CMA CGM Jacques Saadé | 9839179 | beam, builder | Bureau Veritas |
| CMA CGM Louvre | 9839143 | beam | Bureau Veritas |
| CMA CGM Montmartre | 9839155 | beam | Bureau Veritas |
| CMA CGM Niagara | 9722675 | yard no., second source: size or build year | Bureau Veritas |
| CMA CGM Palais Royal | 9839181 | beam, builder | Bureau Veritas |
| CMA CGM Rivoli | 9839193 | beam, builder | Bureau Veritas |
| CMA CGM Rodolphe | 9729075 | builder | DNV |
| CMA CGM Sorbonne | 9839210 | beam, yard no., builder, tonnage, home port | Bureau Veritas |
| CMA CGM Trocadero | 9839167 | beam, tonnage | Bureau Veritas |

### Lloyd's Register (1)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| Edison | 9463011 | yard no., home port, second source: size or build year | – |

### Not listed by IACS (1)

| Ship | IMO | To get | Also listed with |
|---|---|---|---|
| Marion Dufresne | 7208388 | yard no., official name, tonnage, home port | – |

## Ships to look up on ITU

6 ships would gain something from the ITU register (MARS). Each link opens the search page. A ship's own page has an address (`mmsapp.itu.int/mmsapp/shipstation/one/…`), but its number is ITU's own and I cannot work it out, so send that address with any screenshot and it becomes the reference. Paste the call sign there. Where two are shown, the sources differ, so try both. If none is shown or nothing is found, search by the name, then the old name.

- **Quicker:** search the ship name `CMA CGM`, which matches partial names: 461 records on 31 pages, all of which are done. Then try `APL`. Copied text or saved pages work as well as screenshots.
- **Check the match:** the name or IMO number should agree. The "ship ID" column is often a national number, not the IMO number.
- **Check the date:** an old record can carry an earlier flag and MMSI.
- **Already checked, so not listed:** 131 ships. This includes some whose flag or name is still unsettled above, where ITU alone will not decide it, and APL Saipan, whose ITU record is old.

| Ship | IMO | Call sign | What it would settle | ITU |
|---|---|---|---|---|
| CMA CGM MENDELSSOHN (was Lilly Schulte) | 9449106 | ATEQ2, A8XS2 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Edison | 9463011 | 2DXY2 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Kuo Lin | 9796511 | 9HA6212, C6DB5 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Kuo Long | 9796509 | 9HA6211, VRQF2 | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| Marion Dufresne | 7208388 | FRES | MMSI | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
| NOAH (was CMA CGM Agadir) | 9265586 | – | current name and flag | [MARS search](https://www.itu.int/mmsapp/ShipStation/list) |
