# CMA CGM fleet review, 26 December 2026

Covers CMA CGM, APL and Mercosul Line ships. Batches 92018, 92019 and 92023 have run and were checked against Wikidata. Still to run: `next_quickstatements.txt`, the Bureau Veritas data.

## What batches 92018, 92019 and 92023 did

7705 commands on 409 ships: 289 existing items and 120 new ones.

- **Operator:** 249 existing ships and all 120 new ones get CMA CGM (Santos gets Mercosul Line).
- **Flags:** 0 existing ships change current flag and 0 get their first.
- **Names:** 106 existing items get a new label. Old names stay as aliases.
- **Details:** flag, call sign, MMSI, build date, size, tonnage, yard and owner, where a source had them.
- **Removals:** 539 unsourced statements that a sourced fact contradicts (104 flags, 126 call signs, 85 ports of registry, 44 MMSI numbers, 12 operators, 29 gross tonnages, 15 lengths, 5 official names, 15 draughts, 2 yard numbers).
- **Ranks:** none are set or changed.

The new Bureau Veritas batch has 1171 commands for 119 ships, including 31 removals of unsourced values. It passes lint, but was not previewed because the Wikidata API is rate limiting.

## Check before running

- **Operator rests on EU MRV**, which names the ship manager in 2025, plus the CMA CGM or APL name. A ship could have left since.
- **12 other operators are removed** (CPO, Reederei Nord, Columbia, Seatrade, Zeaborn and others). None had a source.
- **0 items end up with two current flags**, because both are sourced. Queries may keep returning the old one.
- **Some new flags come from US Coast Guard records**, which can lag.
- **CMA CGM Agadir becomes NOAH** (IMO 9265586) but keeps CMA CGM as operator. See the open questions.

## Rules applied

- A source is a URL or "stated in". "Imported from Wikipedia" alone does not count.
- Sourced beats unsourced. Where both sides are sourced, both stay.
- ITU records from before 2024 never replace a value.
- Differences under 0.5 m in length or 0.2 m in beam or draught, or only in a yard number's prefix, are not disagreements.
- Coast Guard "length" is registered length, so it is not used.
- The CMA CGM fleet list counts as a source for operator and owner, matched by ship name. Its figures are not used.
- Container capacity comes only from CMA CGM ship pages and the ABS record for CMA CGM Spring.
- Not added: single-ship and leasing owners, builders with no clear Wikidata item.
- Left alone: CMA CGM Fort Saint Charles's Marseille home port, and Stena Forecaster's length and beam, which carry a measurement qualifier.

## Open questions

Equasis (name, flag and company history, searched by IMO number) answers most of these. A CMA CGM page shows only the current flag and name; [the ships worth opening](#cma-cgm-pages-that-would-answer-more) are listed at the end.

| IMO | Ship | Question |
|---|---|---|
| 9265586 | NOAH, was CMA CGM Agadir (Q85214874) | Renamed by the batch on ITU (25 November 2026). Wikidata still has CMA CGM as operator, unsourced, and a Moroccan home port. ITU gives a German owner. CMA CGM has no page for it ("not found"), as for a few other ships. Has it left the fleet? |
| 7208388 | Marion Dufresne (Q15833995) | This is the 1973 ship. The Marion Dufresne ITU lists is IMO 9050814 (Q2258618, operator not CMA CGM). Should the old ship still have CMA CGM as operator? |
| 9050814 | Marion Dufresne 2 | Two items, Q2258618 and Q83565091. They look like duplicates to merge |
| 8616283 | President Truman (Q52332709) | US Coast Guard says scrapped. The APL operator statement has no end date |
| 9632038 | MOL Quintet (Q83490519) | Now APL Esplanade (ITU agrees). Date of the rename |
| 9454436 | CMA CGM Marco Polo (Q761593) | The batch replaces United Kingdom with Bahamas on a Coast Guard record. Flag periods |
| 9261918 | CMA CGM Fort St Georges (Q18611010) | CMA CGM's page gives Malta, but ITU has a Brazil record with this IMO number (19 June 2025). The batch adds both, with no end date. Which is current? |
| 9635652 | CMA CGM Voltaire (Q83638031) | ABS gives the Liberia flag, the Malta flag and three names the same date (23 November 2016). When did Liberia end? The batch removes the unsourced Liberia statement |
| – | CMA CGM Puerto Antioquia (no item) | The fleet list gives no IMO number, its page is "not found", and ITU gives 7001511, which fails the IMO check digit. No item is created. What is its IMO number? ITU has call sign C6GD7, MMSI 311001218, Bahamas (20 February 2025). |

**Older ITU records.** For these ships ITU last showed Malta (2021 to 2023) and Wikidata has another flag, so nothing was added. Which is current?

CMA CGM Sambhar (9295969), CMA CGM America (9295971), CMA CGM Beira (9302956), CMA CGM Don Pascuale (9318101), CMA CGM Aqaba (9334820), CMA CGM Virginia (9351139), CMA CGM Zanzibar (9367827), CMA CGM Christophe Colomb (9453559), CMA CGM Alaska (9469572), CMA CGM Perth (9477787), CMA CGM Rimbaud (9635640), CMA CGM Mekong (9718105).

## What is still missing

234 of the 409 ships are missing something or rest on a single weak source.

| Missing | Ships | Where to look |
|---|---|---|
| Operator | 2 | CMA CGM releases and [fleet pages](https://www.cma-cgm.com); Equasis company history; charter lists from Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas |
| Build date | 25 | Class register (see the lists below); Equasis |
| Beam | 1 | Class register |
| Gross tonnage | 1 | Class register; Equasis |
| Yard number | 55 | Class register; shipbuilder releases |
| Builder | 60 | Class register; shipbuilder releases |
| Home port | 28 | Class register; EU MRV |
| Official name | 2 | Equasis; class register |
| MMSI | 78 | Equasis; [IMO GISIS](https://gisis.imo.org) |
| Owner (not listed per ship) | 234 | Equasis registered owner. Most of these ships are chartered, and leasing companies are not added |

**Needs a second source:** operator for 91 ships (EU MRV only), flag for 0 (EU MRV or Coast Guard only), size and build year for 5 (Coast Guard only). The same places apply.

### Ships to look up in a class register

38 ships, grouped by the society in the [IACS vessels-in-class file](https://iacs.org.uk/membership/vessels-in-class) of 17 December 2026. Each group is in priority order: flag, then call sign, then the number of facts missing. Search by IMO number. A register will not settle operator or MMSI.

#### Bureau Veritas (18)

[BV fleet search](https://marine-offshore.bureauveritas.com/bv-fleet). These are ships the lookup has not reached yet, mostly because BV returned server errors

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Baalbeck | 9977713 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Buzios | 9938250 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Lorenzaccio | 1021104 | build date, yard no., builder, home port | – | – |
| CMA CGM Pointe du Piton | 9975234 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Grand Palais | 9987225 | build date, yard no., home port | – | – |
| CMA CGM Hermes | 9882499 | build date, yard no. | – | – |
| CMA Cgm Lapis | 9386495 | operator, build date | – | – |
| CMA Cgm Pegasus | 9399210 | build date, yard no. | operator, size and build year | – |
| CMA CGM Cedrus | 9938121 | yard no. | – | – |
| Cma Cgm La Scala | 9450612 | yard no. | – | – |
| CMA CGM Otello | 9299628 | yard no. | – | – |
| CMA CGM Sahara | 9220861 | yard no. | – | – |
| CMA CGM Spirit | 9372860 | build date | operator | – |
| CMA CGM Sydney | 9315953 | build date | operator | – |
| CMA CGM Tarragona | 9471214 | build date | operator | – |
| CMA CGM Titan | 9399222 | yard no. | operator, size and build year | – |
| CMA CGM Tosca | 9299783 | yard no. | – | – |
| CMA CGM Laperouse | 9454412 | – | size and build year | – |

#### Lloyd's Register (18)

[Lloyd's Register](https://www.lr.org)

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Daytona | 9976654 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Dolomites | 9926221 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Estoril | 9964297 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Etosha | 9926219 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Le Mans | 9994125 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Monza | 9953808 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Silverstone | 9953793 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Zingaro | 9926192 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Masai Mara | 9925825 | build date, yard no., builder, home port | – | – |
| CMA CGM Hope | 9897755 | MMSI, yard no., home port | – | – |
| CMA CGM Iguacu | 9859131 | MMSI, yard no., home port | – | DNV |
| CMA CGM Scandola | 9859129 | MMSI, yard no., home port | – | DNV |
| CMA CGM Unity | 9897767 | MMSI, yard no., home port | – | – |
| Edison | 9463011 | build date, yard no., home port | size and build year | – |
| CMA CGM Chile | 9839935 | yard no., home port | – | – |
| CMA CGM Valencia | 9322358 | yard no., home port | – | – |
| CMA CGM Argentina | 9839909 | build date | operator | – |
| CMA CGM Longoni | 9673654 | builder | – | – |

#### Not listed by IACS (2)

Equasis names the class

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Tanger | 9259836 | operator, build date, yard no., builder | – | – |
| CMA CGM Lyra | 9410806 | yard no. | – | – |

### Ships that need another source

196 ships where only the operator or MMSI is open, or whose class record is already used.

| Ship | IMO | Missing | Second source for |
|---|---|---|---|
| Aknoul | 8917883 | official name | – |
| APL Saipan | 9239850 | MMSI | operator |
| CMA CGM Abu Dhabi | 9802499 | yard no., builder | operator |
| CMA CGM Adventure | 9951575 | MMSI | – |
| CMA CGM Alceste | 9997036 | MMSI | – |
| CMA CGM Alhambra | 9961336 | MMSI, home port | – |
| CMA CGM Almaviva | 9450648 | MMSI | – |
| CMA CGM Amazonia | 9938298 | MMSI | – |
| CMA CGM Ambarli | 9436422 | builder | operator |
| CMA CGM Antigone | 9996989 | MMSI | – |
| CMA CGM Apollon | 9882516 | builder | operator |
| CMA CGM Arctic | 9867841 | MMSI | – |
| CMA CGM Arica | 9395094 | builder | – |
| CMA CGM Aristote | 9360154 | yard no. | – |
| CMA CGM Arkansas | 9722651 | yard no. | – |
| CMA CGM Attila | 9433793 | builder | – |
| CMA CGM Bahia | 9938248 | MMSI | – |
| CMA CGM Baikal | 9926207 | MMSI, builder | – |
| CMA CGM Bali | 9867827 | MMSI | – |
| CMA CGM Belem | 9938286 | MMSI | – |
| CMA CGM Benjamin Franklin | 9706891 | builder | – |
| CMA CGM Berenice | 9997024 | MMSI | – |
| CMA CGM Better Ways | 9950557 | MMSI | – |
| CMA CGM Bianca | 9436367 | builder | – |
| CMA CGM Big Sur | 9938169 | builder | operator |
| CMA CGM Blue | 9756107 | builder | – |
| CMA CGM Boldness | 9948243 | MMSI | – |
| CMA CGM Byblos | 9977725 | MMSI | – |
| CMA CGM Callao | 9395068 | builder | – |
| CMA CGM Carmen | 9997000 | MMSI | – |
| CMA CGM Cebu | 9362736 | builder | operator |
| CMA CGM Champs Elysees | 9839131 | builder | operator |
| CMA CGM Concorde | 9839208 | yard no. | – |
| CMA CGM Copper | 9996771 | MMSI | – |
| CMA CGM Dakar | 9448827 | builder | – |
| CMA CGM Debussy | 9445576 | build date | operator |
| CMA CGM Diamond | 9405033 | yard no., builder | – |
| CMA CGM Dignity | 9897779 | MMSI | – |
| CMA CGM Escurial | 9961374 | MMSI, home port | – |
| CMA CGM Esmeralda | 9997012 | MMSI | – |
| CMA CGM Excellence | 9948217 | MMSI | – |
| CMA CGM Exemplarity | 9948229 | MMSI | – |
| CMA CGM Fiordland | 9969106 | MMSI | – |
| CMA CGM Fort De France | 9809825 | builder | – |
| CMA CGM Fort Fleur d'Epee | 9809851 | builder | – |
| CMA CGM Fort Royal | 9809837 | builder | – |
| CMA CGM Fort Saint Charles | 9809849 | builder | – |
| CMA CGM Francoise Sagan | 9356696 | yard no. | operator |
| CMA CGM Gold | 9996783 | MMSI | – |
| CMA CGM Green | 9810915 | builder | – |
| CMA CGM Harmony | 9952828 | MMSI | – |
| CMA CGM Imagination | 9948231 | MMSI | – |
| CMA CGM Indianapolis | 9953717 | MMSI, builder | – |
| CMA CGM Integrity | 9897781 | MMSI | – |
| CMA CGM J. Adams | 9780885 | MMSI | – |
| CMA CGM Jacques Junior | 9722716 | yard no. | – |
| CMA CGM Kauri | 9938391 | MMSI, builder | – |
| CMA CGM Khao Sok | 9925837 | builder | – |
| CMA CGM Kribi | 9694543 | yard no. | – |
| CMA CGM Kruger | 9969091 | MMSI | – |
| CMA CGM Krypton | 9996733 | builder | – |
| CMA CGM Laguna | 9938171 | MMSI, home port | – |
| CMA CGM Legacy | 9951537 | MMSI | – |
| CMA CGM Lekki | 9694555 | yard no. | – |
| CMA CGM Leo | 9399208 | yard no. | – |
| CMA CGM Liberty | 9897793 | MMSI | – |
| CMA CGM Libra | 9399193 | yard no. | – |
| CMA CGM Litani | 9705055 | MMSI | – |
| CMA CGM Louga | 9745550 | builder | operator |
| CMA CGM Manaus | 9434917 | yard no. | – |
| CMA CGM Melisande | 9473028 | builder | – |
| CMA CGM Mendelssohn | 9449106 | MMSI, builder | operator |
| CMA CGM Mercantour | 9969089 | MMSI | – |
| CMA CGM Mercury | 9996719 | MMSI | – |
| CMA CGM Mombasa | 9367815 | builder | – |
| CMA CGM Monaco | 9946075 | MMSI, builder | – |
| CMA CGM Montreal | 9363417 | builder | operator |
| CMA CGM Nador | 9396696 | home port | – |
| CMA CGM Nantong | 9349629 | MMSI | – |
| CMA CGM Neva | 9745548 | builder | operator |
| CMA CGM Niagara | 9722675 | yard no. | – |
| CMA CGM Norma | 9299812 | yard no. | – |
| CMA CGM Notre Dame | 1028035 | builder | – |
| CMA CGM Orange | 9690092 | builder | – |
| CMA CGM Osaka | 9400291 | yard no. | – |
| CMA CGM Osmium | 9996757 | MMSI | – |
| CMA CGM Ouvea | 9938406 | MMSI, builder | – |
| CMA CGM Palmyre | 9977737 | MMSI | – |
| CMA CGM Pantheon | 1028047 | builder | – |
| CMA CGM Paraty | 9938262 | MMSI | – |
| CMA CGM Passion | 9951563 | MMSI | – |
| CMA CGM Patagonia | 9894961 | MMSI | – |
| CMA CGM Petra | 9977701 | MMSI, home port | – |
| CMA CGM Phoenix | 9597501 | tonnage, home port | operator |
| CMA CGM Platon | 9362437 | yard no. | – |
| CMA CGM Pointe Percee | 9975258 | MMSI | – |
| CMA CGM Pointe-Noire | 9975246 | MMSI | – |
| CMA CGM Pregolia | 9745500 | builder | operator |
| CMA CGM Pride | 9924429 | MMSI | – |
| CMA CGM Puget | 9248124 | yard no. | size and build year |
| CMA CGM Rhone | 9674543 | MMSI | – |
| CMA CGM Rodolphe | 9729075 | builder | operator |
| CMA CGM Saigon | 9357547 | builder | – |
| CMA CGM Samson | 9436379 | builder | – |
| CMA CGM Santos | 9649835 | yard no., builder | – |
| CMA CGM Sao Paulo | 9938274 | MMSI | – |
| CMA CGM Silver | 9996769 | MMSI | – |
| CMA CGM Sinnamary | 9845673 | builder | – |
| CMA CGM Sorbonne | 9839210 | yard no. | – |
| CMA CGM Symi | 9867839 | MMSI | – |
| CMA CGM Syracuse | 9977751 | MMSI | – |
| CMA CGM Tancredi | 9436355 | builder | – |
| CMA CGM Tanya | 9722704 | yard no. | – |
| CMA CGM Taormina | 9977749 | MMSI | – |
| CMA CGM Thorium | 9996745 | MMSI | – |
| CMA CGM Tiga | 9938418 | builder | – |
| CMA CGM Tokyo | 9629380 | build date, beam | operator |
| CMA CGM Vasco de Gama | 9706889 | builder | – |
| CMA CGM Veracruz | 9418377 | MMSI | – |
| CMA CGM Vila Do Conde | 9434929 | yard no. | – |
| CMA CGM Visby | 9961324 | MMSI, home port | – |
| CMA CGM Vitoria | 9434905 | yard no. | – |
| CMA CGM Volga | 9705081 | MMSI | – |
| CMA CGM White | 9756092 | builder | operator |
| CMA CGM Wisdom | 9952830 | MMSI | – |
| CMA CGM Xiamen | 9400069 | yard no. | – |
| Kuo Lin | 9796511 | builder | – |
| Kuo Long | 9796509 | builder | – |
| Mont Ventoux | 9129586 | official name, MMSI, yard no., builder | – |
| APL Boston | 9597496 | – | operator |
| APL Columbus | 9597525 | – | operator |
| APL Miami | 9597549 | – | operator |
| APL New York | 9597484 | – | operator |
| APL Savannah | 9597513 | – | operator |
| APL Singapura | 9632002 | – | operator |
| APL Vancouver | 9597472 | – | operator |
| Cma Cgm Africa Four | 9451965 | – | operator |
| Cma Cgm Africa One | 9451915 | – | operator |
| CMA CGM Africa Three | 9451939 | – | operator |
| CMA CGM Aliaga | 9323039 | – | operator |
| CMA CGM Amazon | 9706308 | – | operator |
| CMA CGM Ambition | 9951551 | – | operator |
| CMA CGM Andromeda | 9410727 | – | operator |
| CMA CGM Antoine de Saint Exupery | 9776418 | – | operator |
| CMA CGM Argon | 9996692 | – | operator |
| CMA CGM Balboa | 9344655 | – | operator |
| CMA CGM Barracuda | 9322475 | – | operator |
| CMA CGM Blue Whale | 9317963 | – | operator |
| CMA CGM Butterfly | 9365790 | – | operator |
| CMA CGM Callisto | 9410753 | – | operator |
| CMA CGM Cayenne | 9709192 | – | operator |
| CMA CGM Cendrillon | 9449819 | – | operator |
| CMA CGM Centaurus | 9410777 | – | operator |
| CMA CGM Cobalt | 9996680 | – | operator |
| CMA CGM Columba | 9410789 | – | operator |
| CMA CGM Congo | 9679892 | – | operator |
| CMA CGM Dakhla | 9461594 | – | operator |
| Cma Cgm Dalila | 9450624 | – | operator |
| CMA CGM Davao | 9347293 | – | operator |
| CMA CGM Dolphin | 9322487 | – | operator |
| CMA CGM Endurance | 9951549 | – | operator |
| CMA CGM Fort Bourbon | 9966752 | – | operator |
| CMA CGM Fort James | 9966764 | – | operator |
| CMA CGM Fuzhou | 9596313 | – | operator |
| CMA CGM Ganges | 9718117 | – | operator |
| CMA CGM Gemini | 9410791 | – | operator |
| CMA CGM Gulf Express | 9239874 | – | operator |
| CMA CGM Helium | 9996721 | – | operator |
| CMA CGM Innovation | 9951525 | – | operator |
| CMA CGM Iron | 9996678 | – | operator |
| CMA CGM Iskenderun | 9321902 | – | operator |
| CMA CGM Jacques Cartier | 9454450 | – | operator |
| CMA CGM Kailas | 9339545 | – | operator |
| CMA CGM La Traviata | 9299795 | – | operator |
| CMA CGM Lamartine | 9409194 | – | operator |
| CMA CGM Lebu | 9443463 | – | operator |
| CMA CGM Lisa Marie | 9729099 | – | operator |
| CMA CGM Malta | 9301433 | – | operator |
| CMA CGM Manta Ray | 9322499 | – | operator |
| CMA CGM Maputo | 9491628 | – | operator |
| CMA CGM Marlin | 9322463 | – | operator |
| CMA CGM Montoir | 9348443 | – | operator |
| CMA CGM Nacala | 9550307 | – | operator |
| CMA CGM Navegantes | 9303780 | – | operator |
| CMA CGM Nevada | 9471408 | – | operator |
| CMA CGM Nouadhibou | 9376892 | – | operator |
| CMA CGM Pelleas | 9365788 | – | operator |
| CMA CGM Platinum | 9996707 | – | operator |
| CMA CGM Red | 9690107 | – | operator |
| CMA CGM Rundale | 9961300 | – | operator |
| CMA CGM Saint Germain | 9987201 | – | operator |
| CMA CGM Savannah | 9348431 | – | operator |
| CMA CGM Seine | 9987196 | – | operator |
| CMA CGM Semarang | 9377133 | – | operator |
| CMA CGM Suez | 9312652 | – | operator |
| CMA CGM Yukon | 9732606 | – | operator |

## Values sourced on both sides

Both stay. Without dates or ranks the spider cannot tell which flag or name is current. A dated history would let the old one be ended.

| IMO | Item | Ship | Detail | Already there | Added |
|---|---|---|---|---|---|
| 9323481 | Q83638316 | CMA CGM Abidjan | flag | Liberia | Malta |
| 9450600 | Q83631861 | CMA CGM Figaro | flag | France | Malta |
| 9365805 | Q83578120 | CMA CGM Ivanhoe | flag | Germany | Malta |
| 9400291 | Q85981109 | CMA CGM Osaka | flag | Panama | Malta |
| 9374442 | Q15794504 | CMA CGM Pemba | flag | Marshall Islands | Malta |
| 9780653 | Q57313767 | CMA CGM Shakespeare | flag | Hong Kong | United Kingdom |
| 9412830 | Q86059980 | CMA CGM Surabaya | flag | Panama | Malta |
| 9331165 | Q83632276 | CMA CGM Verdi | flag | Liberia | Malta |
| 9434905 | Q83627197 | CMA CGM Vitoria | flag | Hong Kong | India |
| 9400069 | Q86059392 | CMA CGM Xiamen | flag | USA | Malta |
| 9323039 | Q83631960 | CMA CGM Aliaga | call sign | CQAF3 | 9HA5518 |
| 9694543 | Q83639128 | CMA CGM Kribi | call sign | V7GM4 | 9HA5373 |
| 9434917 | Q83626683 | CMA CGM Manaus | call sign | VREX7 | ATDR2 |
| 9299812 | Q83601791 | CMA CGM Norma | call sign | FMHQ | 9HA5346 |
| 9376892 | Q83641655 | CMA CGM Nouadhibou | call sign | D5PJ2 | 9HA5451 |
| 9294185 | Q83632170 | CMA CGM Valparaiso | call sign | V7LP2 | 9HA5559 |
| 9331165 | Q83632276 | CMA CGM Verdi | call sign | D5JQ7 | 9HA5692 |
| 9434929 | Q83632381 | CMA CGM Vila Do Conde | call sign | VRFE9 | ATHJ2 |
| 9632038 | Q83490519 | APL Esplanade | official name | MOL Quintet | APL Esplanade |
| 9323481 | Q83638316 | CMA CGM Abidjan | official name | Hansa Limburg | CMA CGM Abidjan |
| 9763722 | Q83649417 | CMA CGM Agatha | official name | Delphis Finland | CMA CGM Agatha |
| 9365790 | Q5012847 | CMA CGM Butterfly | official name | Butterfly | CMA CGM Butterfly |
| 9526502 | Q52380024 | CMA CGM Cleveland | official name | President Cleveland | CMA CGM Cleveland |
| 9461594 | Q52379356 | CMA CGM Dakhla | official name | Stefan Sibum | CMA CGM Dakhla |
| 9261918 | Q18611010 | CMA CGM Fort St Georges | official name | CMA CGM Fort St Georg | CMA CGM Fort St Georges |
| 9261906 | Q22248256 | CMA CGM Fort Ste Marie | official name | CMA CGM Fort St Marie | CMA CGM Fort Ste Marie |
| 9356696 | Q52377431 | CMA CGM Francoise Sagan | official name | NYK Themis | CMA CGM Francoise Sagan |
| 9434917 | Q83626683 | CMA CGM Manaus | official name | Maersk Niamey | CMA CGM Manaus |
| 9220861 | Q52350310 | CMA CGM Sahara | official name | Nicolas Delmas | CMA CGM Sahara |
| 9372860 | Q83639072 | CMA CGM Spirit | official name | CSAV Rungue | CMA CGM Spirit |
| 9294185 | Q83632170 | CMA CGM Valparaiso | official name | Irenes Respect | CMA CGM Valparaiso |
| 9331165 | Q83632276 | CMA CGM Verdi | official name | Irenes Wave | CMA CGM Verdi |
| 9434929 | Q83632381 | CMA CGM Vila Do Conde | official name | Maersk Nijmegen | CMA CGM Vila Do Conde |
| 9434905 | Q83627197 | CMA CGM Vitoria | official name | Maersk Niagara | CMA CGM Vitoria |
| 9632014 | Q52380536 | APL Merlion | length | 368.5 | 397.6 |
| 9462017 | Q83638404 | APL Southampton | length | 349 | 347.05 |
| 9261918 | Q18611010 | CMA CGM Fort St Georges | length | 197.7 | 197.2 |
| 9261906 | Q22248256 | CMA CGM Fort Ste Marie | length | 197.7 | 197.2 |
| 9454450 | Q5012848 | CMA CGM Jacques Cartier | length | 394.4 | 396 |
| 9409194 | Q83637668 | CMA CGM Lamartine | length | 299 | 300 |
| 9399193 | Q83631983 | CMA CGM Libra | length | 363 | 363.61 |
| 9776432 | Q106322080 | CMA CGM Louis Bleriot | length | 399 | 400 |
| 9410806 | Q83632178 | CMA CGM Lyra | length | 363 | 363.61 |
| 9550307 | Q117026164 | CMA CGM Nacala | length | 171 | 171.99 |
| 9299628 | Q2931719 | CMA CGM Otello | length | 344 | 334.07 |
| 9454400 | Q1593454 | CMA CGM Corte Real | beam | 52 | 51.2 |
| 9632038 | Q83490519 | APL Esplanade | draught | 15.5 | 15.764 |
| 9632026 | Q83490438 | APL Fullerton | draught | 15.5 | 16 |
| 9632014 | Q52380536 | APL Merlion | draught | 15.5 | 16 |
| 9601302 | Q83631877 | APL Paris | draught | 15.5 | 15.81 |
| 9631979 | Q29378806 | APL Raffles | draught | 15.5 | 16 |
| 9632002 | Q52380532 | APL Singapura | draught | 15.5 | 16 |
| 9462017 | Q83638404 | APL Southampton | draught | 14.5 | 15.81 |
| 9631993 | Q83489266 | APL Vanda | draught | 15.5 | 16 |
| 9722651 | Q83638278 | CMA CGM Arkansas | draught | 14 | 14.5 |
| 9365790 | Q5012847 | CMA CGM Butterfly | draught | 15 | 16.4 |
| 9410765 | Q83631844 | CMA CGM Cassiopeia | draught | 15 | 15.64 |
| 9410777 | Q83631982 | CMA CGM Centaurus | draught | 15 | 15.64 |
| 9526502 | Q52380024 | CMA CGM Cleveland | draught | 14.5 | 14.848 |
| 9410789 | Q83631369 | CMA CGM Columba | draught | 15 | 15.64 |
| 9454400 | Q1593454 | CMA CGM Corte Real | draught | 15.5 | 16 |
| 9299642 | Q2931717 | CMA CGM Fidelio | draught | 14.5 | 15 |
| 9410791 | Q83597654 | CMA CGM Gemini | draught | 15 | 15.64 |
| 9702144 | Q21512813 | CMA CGM Georg Forster | draught | 16 | 16.48 |
| 9365805 | Q83578120 | CMA CGM Ivanhoe | draught | 15 | 16.4, 15.65 |
| 9776420 | Q83493152 | CMA CGM Jean Mermoz | draught | 17 | 15.8 |
| 9702132 | Q19922161 | CMA CGM Kerguelen | draught | 16 | 16.48 |
| 9399193 | Q83631983 | CMA CGM Libra | draught | 15 | 15.64, 13 |
| 9776432 | Q106322080 | CMA CGM Louis Bleriot | draught | 17 | 15.8 |
| 9839143 | Q104379690 | CMA CGM Louvre | draught | 16 | 14.5 |
| 9410806 | Q83632178 | CMA CGM Lyra | draught | 15 | 15.64 |
| 9454424 | Q5012849 | CMA CGM Magellan | draught | 15.5 | 16 |
| 9839155 | Q104379692 | CMA CGM Montmartre | draught | 16 | 14.5 |
| 9538658 | Q83649719 | CMA CGM Nansha | draught | 14.5 | 14.848 |
| 9406623 | Q83652324 | CMA CGM Nerval | draught | 14.5 | 15 |
| 9471408 | Q52379498 | CMA CGM Nevada | draught | 15.5 | 16 |
| 9722675 | Q83492904 | CMA CGM Niagara | draught | 14 | 12.5 |
| 9365788 | Q83601901 | CMA CGM Pelleas | draught | 15 | 16.4 |
| 9436379 | Q83638082 | CMA CGM Samson | draught | 14.65 | 14.95 |
| 9322358 | Q105764480 | CMA CGM Valencia | draught | 11 | 12.6 |
| 9756092 | Q107073206 | CMA CGM White | draught | 8.3 | 9 |
| 9400069 | Q86059392 | CMA CGM Xiamen | draught | 11.1 | 14.23 |
| 9632038 | Q83490519 | APL Esplanade | gross tonnage | 151963 | 152350 |
| 9632026 | Q83490438 | APL Fullerton | gross tonnage | 151963 | 168423 |
| 9597549 | Q83641591 | APL Miami | gross tonnage | 109712 | 109699 |
| 9631979 | Q29378806 | APL Raffles | gross tonnage | 151963 | 169423 |
| 9597513 | Q83651781 | APL Savannah | gross tonnage | 109712 | 109699 |
| 9632002 | Q52380532 | APL Singapura | gross tonnage | 151963 | 169423 |
| 9631955 | Q83493216 | APL Temasek | gross tonnage | 166253 | 169423 |
| 9597472 | Q117046832 | APL Vancouver | gross tonnage | 109712 | 109699 |
| 9631993 | Q83489266 | APL Vanda | gross tonnage | 151963 | 169423 |
| 9454448 | Q5012846 | CMA CGM Alexander von Humboldt | gross tonnage | 175343 | 176546 |
| 9454395 | Q2931715 | CMA CGM Amerigo Vespucci | gross tonnage | 107000 | 151446 |
| 9722651 | Q83638278 | CMA CGM Arkansas | gross tonnage | 94440 | 95680 |
| 9706891 | Q22248113 | CMA CGM Benjamin Franklin | gross tonnage | 178228 | 179922 |
| 9410753 | Q83638403 | CMA CGM Callisto | gross tonnage | 135000 | 131332 |
| 9356696 | Q52377431 | CMA CGM Francoise Sagan | gross tonnage | 76928 | 76826 |
| 9410791 | Q83597654 | CMA CGM Gemini | gross tonnage | 135000 | 131332 |
| 9702144 | Q21512813 | CMA CGM Georg Forster | gross tonnage | 175688 | 177381 |
| 9776420 | Q83493152 | CMA CGM Jean Mermoz | gross tonnage | 199000 | 219277 |
| 9776432 | Q106322080 | CMA CGM Louis Bleriot | gross tonnage | 217673 | 219277 |
| 9410806 | Q83632178 | CMA CGM Lyra | gross tonnage | 135000 | 131332 |
| 9454436 | Q761593 | CMA CGM Marco Polo | gross tonnage | 175343 | 176546 |
| 9280615 | Q52354029 | CMA CGM Mozart | gross tonnage | 65730 | 65247 |
| 9722675 | Q83492904 | CMA CGM Niagara | gross tonnage | 94440 | 95680 |
| 9839923 | Q101933876 | CMA CGM Panama | gross tonnage | 145000 | 149314 |
| 9280627 | Q83632188 | CMA CGM Puccini | gross tonnage | 65247 | 65730 |
| 9690107 | Q108377129 | CMA CGM Red | gross tonnage | 9208 | 24901 |
| 9280639 | Q52354045 | CMA CGM Rossini | gross tonnage | 65730 | 65247 |
| 9722704 | Q83641554 | CMA CGM Tanya | gross tonnage | 94440 | 95680 |
| 9674567 | Q52380702 | CMA CGM Thames | gross tonnage | 95263 | 96253 |
| 9706906 | Q21657725 | CMA CGM Zheng He | gross tonnage | 178228 | 179922 |
| 9129586 | Q83632048 | Mont Ventoux | gross tonnage | 18469 | 18438 |

## Not covered

CMA CGM runs about 700 ships, so this is not the whole fleet. Missing are many chartered ships, recent deliveries and ships that did not call in Europe in 2025. The chartered ships are a sensible next batch, from the charter lists above.

### On ITU, with no Wikidata item

5 records found by neither IMO number nor name. They need a source for the operator before items are made.

| Ship | IMO | Call sign | MMSI | Flag | ITU updated |
|---|---|---|---|---|---|
| CMA CGM Bellini | – | C6TH5 | 311632000 | Bahamas | 10 February 2017 |
| CMA CGM Berlioz | – | C6CP5 | 311000536 | Bahamas | 6 May 2019 |
| CMA CGM Jakarta | 9265574 | CQAJ9 | 255806195 | Portugal (Madeira) | 28 October 2026 |
| CMA CGM Lotus | – | 6AJJ | 622112801 | Egypt | 17 March 2025 |
| CMA CGM Puerto Antioquia | – | C6GD7 | 311001218 | Bahamas | 20 February 2025 |

## CMA CGM pages that would answer more

99 ships whose pages you have not sent. A page can give operator, flag, call sign, name, size, tonnage, builder and delivery date, but not MMSI, yard number or home port. "Built" is often blank, so a build date may stay open. Some links will return "not found", as CMA CGM Tanger (9259836), Lapis (9386495), Jakarta (9265574) and NOAH (9265586) did.

### Would help with an open question (0)

| Ship | IMO | Question | Page |
|---|---|---|---|

### Would fill a gap (29)

Most gaps first. Each also gives a second source for the operator where that is needed.

| Ship | IMO | Could fill | Page |
|---|---|---|---|
| CMA CGM Abu Dhabi | 9802499 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9802499/cma-cgm-abu-dhabi) |
| CMA CGM Ambarli | 9436422 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9436422/cma-cgm-ambarli) |
| CMA CGM Apollon | 9882516 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9882516/cma-cgm-apollon) |
| CMA CGM Argentina | 9839909 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839909/cma-cgm-argentina) |
| CMA CGM Arica | 9395094 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9395094/cma-cgm-arica) |
| CMA CGM Big Sur | 9938169 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938169/cma-cgm-big-sur) |
| CMA CGM Callao | 9395068 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9395068/cma-cgm-callao) |
| CMA CGM Cebu | 9362736 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9362736/cma-cgm-cebu) |
| CMA CGM Champs Elysees | 9839131 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839131/cma-cgm-champs-elysees) |
| CMA CGM Dakar | 9448827 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9448827/cma-cgm-dakar) |
| CMA CGM Debussy | 9445576 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9445576/cma-cgm-debussy) |
| CMA CGM Diamond | 9405033 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9405033/cma-cgm-diamond) |
| CMA CGM Krypton | 9996733 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996733/cma-cgm-krypton) |
| CMA CGM Louga | 9745550 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9745550/cma-cgm-louga) |
| CMA CGM Mendelssohn | 9449106 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9449106/cma-cgm-mendelssohn) |
| CMA CGM Montreal | 9363417 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9363417/cma-cgm-montreal) |
| CMA CGM Neva | 9745548 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9745548/cma-cgm-neva) |
| CMA Cgm Pegasus | 9399210 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9399210/cma-cgm-pegasus) |
| CMA CGM Phoenix | 9597501 | tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597501/cma-cgm-phoenix) |
| CMA CGM Pregolia | 9745500 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9745500/cma-cgm-pregolia) |
| CMA CGM Rodolphe | 9729075 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9729075/cma-cgm-rodolphe) |
| CMA CGM Samson | 9436379 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9436379/cma-cgm-samson) |
| CMA CGM Spirit | 9372860 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9372860/cma-cgm-spirit) |
| CMA CGM Sydney | 9315953 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9315953/cma-cgm-sydney) |
| CMA CGM Tarragona | 9471214 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9471214/cma-cgm-tarragona) |
| CMA CGM White | 9756092 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9756092/cma-cgm-white) |
| Edison | 9463011 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9463011/edison) |
| Kuo Lin | 9796511 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9796511/kuo-lin) |
| Kuo Long | 9796509 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9796509/kuo-long) |

### Second source for the operator only (70)

| Ship | IMO | Page |
|---|---|---|
| APL Boston | 9597496 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597496/apl-boston) |
| APL Columbus | 9597525 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597525/apl-columbus) |
| APL Miami | 9597549 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597549/apl-miami) |
| APL New York | 9597484 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597484/apl-new-york) |
| APL Saipan | 9239850 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9239850/apl-saipan) |
| APL Savannah | 9597513 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597513/apl-savannah) |
| APL Singapura | 9632002 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9632002/apl-singapura) |
| APL Vancouver | 9597472 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597472/apl-vancouver) |
| Cma Cgm Africa Four | 9451965 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9451965/cma-cgm-africa-four) |
| Cma Cgm Africa One | 9451915 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9451915/cma-cgm-africa-one) |
| CMA CGM Africa Three | 9451939 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9451939/cma-cgm-africa-three) |
| CMA CGM Aliaga | 9323039 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9323039/cma-cgm-aliaga) |
| CMA CGM Amazon | 9706308 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9706308/cma-cgm-amazon) |
| CMA CGM Ambition | 9951551 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9951551/cma-cgm-ambition) |
| CMA CGM Andromeda | 9410727 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410727/cma-cgm-andromeda) |
| CMA CGM Antoine de Saint Exupery | 9776418 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9776418/cma-cgm-antoine-de-saint-exupery) |
| CMA CGM Argon | 9996692 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996692/cma-cgm-argon) |
| CMA CGM Balboa | 9344655 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9344655/cma-cgm-balboa) |
| CMA CGM Barracuda | 9322475 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322475/cma-cgm-barracuda) |
| CMA CGM Blue Whale | 9317963 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9317963/cma-cgm-blue-whale) |
| CMA CGM Butterfly | 9365790 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9365790/cma-cgm-butterfly) |
| CMA CGM Callisto | 9410753 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410753/cma-cgm-callisto) |
| CMA CGM Cayenne | 9709192 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9709192/cma-cgm-cayenne) |
| CMA CGM Cendrillon | 9449819 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9449819/cma-cgm-cendrillon) |
| CMA CGM Centaurus | 9410777 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410777/cma-cgm-centaurus) |
| CMA CGM Cobalt | 9996680 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996680/cma-cgm-cobalt) |
| CMA CGM Columba | 9410789 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410789/cma-cgm-columba) |
| CMA CGM Congo | 9679892 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9679892/cma-cgm-congo) |
| CMA CGM Dakhla | 9461594 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9461594/cma-cgm-dakhla) |
| Cma Cgm Dalila | 9450624 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9450624/cma-cgm-dalila) |
| CMA CGM Davao | 9347293 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9347293/cma-cgm-davao) |
| CMA CGM Dolphin | 9322487 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322487/cma-cgm-dolphin) |
| CMA CGM Endurance | 9951549 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9951549/cma-cgm-endurance) |
| CMA CGM Fort Bourbon | 9966752 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9966752/cma-cgm-fort-bourbon) |
| CMA CGM Fort James | 9966764 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9966764/cma-cgm-fort-james) |
| CMA CGM Francoise Sagan | 9356696 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9356696/cma-cgm-francoise-sagan) |
| CMA CGM Fuzhou | 9596313 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9596313/cma-cgm-fuzhou) |
| CMA CGM Ganges | 9718117 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9718117/cma-cgm-ganges) |
| CMA CGM Gemini | 9410791 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410791/cma-cgm-gemini) |
| CMA CGM Gulf Express | 9239874 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9239874/cma-cgm-gulf-express) |
| CMA CGM Helium | 9996721 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996721/cma-cgm-helium) |
| CMA CGM Innovation | 9951525 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9951525/cma-cgm-innovation) |
| CMA CGM Iron | 9996678 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996678/cma-cgm-iron) |
| CMA CGM Iskenderun | 9321902 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9321902/cma-cgm-iskenderun) |
| CMA CGM Jacques Cartier | 9454450 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9454450/cma-cgm-jacques-cartier) |
| CMA CGM Kailas | 9339545 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9339545/cma-cgm-kailas) |
| CMA CGM La Traviata | 9299795 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9299795/cma-cgm-la-traviata) |
| CMA CGM Lamartine | 9409194 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9409194/cma-cgm-lamartine) |
| CMA CGM Lebu | 9443463 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9443463/cma-cgm-lebu) |
| CMA CGM Lisa Marie | 9729099 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9729099/cma-cgm-lisa-marie) |
| CMA CGM Malta | 9301433 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9301433/cma-cgm-malta) |
| CMA CGM Manta Ray | 9322499 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322499/cma-cgm-manta-ray) |
| CMA CGM Maputo | 9491628 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9491628/cma-cgm-maputo) |
| CMA CGM Marlin | 9322463 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322463/cma-cgm-marlin) |
| CMA CGM Montoir | 9348443 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9348443/cma-cgm-montoir) |
| CMA CGM Nacala | 9550307 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9550307/cma-cgm-nacala) |
| CMA CGM Navegantes | 9303780 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9303780/cma-cgm-navegantes) |
| CMA CGM Nevada | 9471408 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9471408/cma-cgm-nevada) |
| CMA CGM Nouadhibou | 9376892 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9376892/cma-cgm-nouadhibou) |
| CMA CGM Pelleas | 9365788 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9365788/cma-cgm-pelleas) |
| CMA CGM Platinum | 9996707 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996707/cma-cgm-platinum) |
| CMA CGM Red | 9690107 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9690107/cma-cgm-red) |
| CMA CGM Rundale | 9961300 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961300/cma-cgm-rundale) |
| CMA CGM Saint Germain | 9987201 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9987201/cma-cgm-saint-germain) |
| CMA CGM Savannah | 9348431 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9348431/cma-cgm-savannah) |
| CMA CGM Seine | 9987196 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9987196/cma-cgm-seine) |
| CMA CGM Semarang | 9377133 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9377133/cma-cgm-semarang) |
| CMA CGM Suez | 9312652 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9312652/cma-cgm-suez) |
| CMA CGM Titan | 9399222 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9399222/cma-cgm-titan) |
| CMA CGM Yukon | 9732606 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9732606/cma-cgm-yukon) |
