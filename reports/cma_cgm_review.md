# CMA CGM fleet review, 26 December 2026

Covers CMA CGM, APL and Mercosul Line ships. The batch is `next_quickstatements.txt`. It has not changed anything until you run it.

## What the batch does

6005 commands on 402 ships: 285 existing items and 117 new ones.

- **Operator:** 237 existing ships and all 117 new ones get CMA CGM.
- **Flags:** 103 existing ships change current flag and 36 get their first.
- **Names:** 103 existing items get a new label. Old names stay as aliases.
- **Details:** flag, call sign, MMSI, build date, size, tonnage, yard and owner, where a source had them.
- **Removals:** 469 unsourced statements that a sourced fact contradicts (101 flags, 124 call signs, 84 ports of registry, 44 MMSI numbers, 12 operators, 23 gross tonnages, 15 lengths, 5 official names, 14 draughts, 2 yard numbers).
- **Ranks:** none are set or changed.

Lint passes and the offline preview shows no failing lines.

## Check before running

- **Operator rests on EU MRV**, which names the ship manager in 2025, plus the CMA CGM or APL name. A ship could have left since.
- **12 other operators are removed** (CPO, Reederei Nord, Columbia, Seatrade, Zeaborn and others). None had a source.
- **10 items end up with two current flags**, because both are sourced. Queries may keep returning the old one.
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
| 9265586 | NOAH, was CMA CGM Agadir (Q85214874) | Renamed by the batch on ITU (25 November 2026). Wikidata still has CMA CGM as operator, unsourced, and a Moroccan home port. ITU gives a German owner. Has it left the fleet? |
| 7208388 | Marion Dufresne (Q15833995) | This is the 1973 ship. The Marion Dufresne ITU lists is IMO 9050814 (Q2258618, operator not CMA CGM). Should the old ship still have CMA CGM as operator? |
| 9050814 | Marion Dufresne 2 | Two items, Q2258618 and Q83565091. They look like duplicates to merge |
| 8616283 | President Truman (Q52332709) | US Coast Guard says scrapped. The APL operator statement has no end date |
| 9632038 | MOL Quintet (Q83490519) | Now APL Esplanade (ITU agrees). Date of the rename |
| 9454436 | CMA CGM Marco Polo (Q761593) | The batch replaces United Kingdom with Bahamas on a Coast Guard record. Flag periods |
| 9261918 | CMA CGM Fort St Georges (Q18611010) | ITU has Malta (2023) and a newer Brazil record (19 June 2025) with no IMO number. No flag added |
| 9635652 | CMA CGM Voltaire (Q83638031) | ABS gives the Liberia flag, the Malta flag and three names the same date (23 November 2016). When did Liberia end? The batch removes the unsourced Liberia statement |

**Older ITU records.** For these ships ITU last showed Malta (2021 to 2023) and Wikidata has another flag, so nothing was added. Which is current?

CMA CGM Sambhar (9295969), CMA CGM America (9295971), CMA CGM Beira (9302956), CMA CGM Don Pascuale (9318101), CMA CGM Aqaba (9334820), CMA CGM Virginia (9351139), CMA CGM Zanzibar (9367827), CMA CGM Christophe Colomb (9453559), CMA CGM Alaska (9469572), CMA CGM Perth (9477787), CMA CGM Rimbaud (9635640), CMA CGM Mekong (9718105).

## What is still missing

316 of the 402 ships are missing something or rest on a single weak source.

| Missing | Ships | Where to look |
|---|---|---|
| Operator | 2 | CMA CGM releases and [fleet pages](https://www.cma-cgm.com); Equasis company history; charter lists from Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas |
| Build date | 157 | Class register (see the lists below); Equasis |
| Beam | 48 | Class register |
| Length | 36 | Class register |
| Gross tonnage | 39 | Class register; Equasis |
| Yard number | 183 | Class register; shipbuilder releases |
| Builder | 109 | Class register; shipbuilder releases |
| Home port | 100 | Class register; EU MRV |
| Official name | 2 | Equasis; class register |
| MMSI | 78 | Equasis; [IMO GISIS](https://gisis.imo.org) |
| Owner (not listed per ship) | 269 | Equasis registered owner. Most of these ships are chartered, and leasing companies are not added |

**Needs a second source:** operator for 143 ships (EU MRV only), flag for 1 (EU MRV or Coast Guard only), size and build year for 32 (Coast Guard only). The same places apply.

### Ships to look up in a class register

224 ships, grouped by the society in the [IACS vessels-in-class file](https://iacs.org.uk/membership/vessels-in-class) of 17 December 2026. Each group is in priority order: flag, then call sign, then the number of facts missing. Search by IMO number. A register will not settle operator or MMSI.

#### Bureau Veritas (158)

[BV fleet search](https://marine-offshore.bureauveritas.com/bv-fleet). The lookup failed after 12 ships, and the site was then down for maintenance

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Adonis | 9882528 | beam, length, tonnage, yard no., builder | operator, flag, size and build year | – |
| CMA CGM Cyrano | 1021087 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM D'Artagnan | 1021075 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Everglade | 9894985 | build date, beam, length, tonnage, yard no., builder, home port | operator | – |
| CMA CGM Lorenzaccio | 1021104 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Notre Dame | 1028035 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Pantheon | 1028047 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Roi Arthur | 1021099 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Altamira | 9961350 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Blue | 9756107 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Cape Cod | 9938133 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Grace Bay | 9938145 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Kimberley | 9894973 | beam, length, tonnage, yard no., builder, home port | operator, size and build year | – |
| CMA CGM Maui | 9938157 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Mombasa | 9367815 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Osiris | 9882504 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Salamanque | 9961348 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Sinnamary | 9845673 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Sintra | 9961362 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Vendome | 9987213 | build date, beam, length, tonnage, yard no., builder | operator | – |
| CMA CGM Amazonia | 9938298 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Bahia | 9938248 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Baikal | 9926207 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Belem | 9938286 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Buzios | 9938250 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Galapagos | 9894997 | length, tonnage, yard no., builder, home port | operator, size and build year | – |
| CMA CGM Hermes | 9882499 | build date, length, tonnage, yard no., builder | operator, size and build year | – |
| CMA CGM Kauri | 9938391 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Ouvea | 9938406 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Paraty | 9938262 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Sao Paulo | 9938274 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Zephyr | 9882487 | length, tonnage, yard no., builder, home port | operator, size and build year | – |
| Mont Ventoux | 9129586 | official name, MMSI, yard no., builder, home port | – | – |
| CMA CGM Alceste | 9997036 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Alhambra | 9961336 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Antigone | 9996989 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Baalbeck | 9977713 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Berenice | 9997024 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Byblos | 9977725 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Carmen | 9997000 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Cedrus | 9938121 | length, tonnage, yard no., builder | operator, size and build year | – |
| CMA CGM Escurial | 9961374 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Esmeralda | 9997012 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Fort St Louis | 9261889 | build date, beam, length, tonnage | – | – |
| CMA CGM Kou Rou | 9845659 | build date, beam, length, tonnage | operator | – |
| CMA CGM Laguna | 9938171 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Litani | 9705055 | MMSI, yard no., builder, home port | – | – |
| CMA CGM Monte Cristo | 1021051 | build date, yard no., builder, home port | – | – |
| CMA CGM Palmyre | 9977737 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Patagonia | 9894961 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Petra | 9977701 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Pointe du Piton | 9975234 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Pointe Percee | 9975258 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Pointe-Noire | 9975246 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Syracuse | 9977751 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Tage | 9674555 | length, tonnage, yard no., builder | operator, size and build year | – |
| CMA CGM Taormina | 9977749 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Tivoli | 9961312 | build date, beam, tonnage, yard no. | – | – |
| CMA CGM Visby | 9961324 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Volga | 9705081 | MMSI, yard no., builder, home port | – | – |
| CMA CGM Almaviva | 9450648 | MMSI, yard no., home port | – | – |
| CMA CGM Aquila | 9410741 | build date, beam, yard no. | operator | – |
| CMA CGM Constanza | 9471202 | build date, beam, yard no. | operator | – |
| CMA CGM Eiffel | 9248112 | build date, beam, length | – | – |
| CMA CGM Ermitage | 9961295 | build date, beam, yard no. | operator | – |
| CMA CGM Eugenie | 9996991 | build date, yard no., home port | – | – |
| CMA CGM Fort St Georges | 9261918 | build date, beam, yard no. | – | – |
| CMA CGM Fort Ste Marie | 9261906 | build date, beam, yard no. | – | – |
| CMA CGM J. Adams | 9780885 | MMSI, yard no., home port | – | – |
| CMA CGM Khao Sok | 9925837 | build date, yard no., builder | – | – |
| CMA CGM Loire | 9674531 | build date, length, tonnage | operator, size and build year | – |
| CMA CGM Nador | 9396696 | build date, beam, home port | operator | – |
| CMA CGM Nantong | 9349629 | MMSI, yard no., home port | – | – |
| CMA CGM Orange | 9690092 | build date, yard no., builder | operator, size and build year | – |
| CMA CGM Puccini | 9280627 | build date, beam, yard no. | – | – |
| CMA CGM Rhone | 9674543 | MMSI, yard no., home port | – | – |
| CMA CGM Rossini | 9280639 | build date, beam, yard no. | – | – |
| CMA CGM Sahara | 9220861 | build date, beam, yard no. | – | – |
| CMA CGM Saint Laurent | 9709219 | build date, beam, yard no. | operator | – |
| CMA CGM Tiga | 9938418 | build date, yard no., builder | – | – |
| Cma Cgm Titus | 9450636 | build date, yard no., builder | operator | – |
| CMA CGM Ural | 9705079 | length, tonnage, builder | operator, size and build year | – |
| Aknoul | 8917883 | official name, home port | – | – |
| CMA CGM Africa Two | 9451927 | build date, beam | operator | – |
| CMA CGM Antoine de Saint Exupery | 9776418 | build date, yard no. | operator | – |
| CMA CGM Benjamin Franklin | 9706891 | build date, builder | – | – |
| CMA CGM Blue Whale | 9317963 | length, yard no. | operator, size and build year | – |
| CMA CGM Centaurus | 9410777 | build date, yard no. | operator, size and build year | – |
| CMA CGM Elbe | 9674529 | tonnage, yard no. | size and build year | – |
| CMA CGM Fort De France | 9809825 | build date, builder | operator | – |
| CMA CGM Fort Fleur d'Epee | 9809851 | build date, builder | – | – |
| CMA CGM Fort Royal | 9809837 | build date, builder | operator | – |
| CMA CGM Fort Saint Charles | 9809849 | build date, builder | – | – |
| CMA CGM Fort St Pierre | 9261891 | build date, beam | – | – |
| CMA CGM Goya | 9365972 | build date, beam | operator | – |
| CMA CGM Green | 9810915 | build date, builder | operator | – |
| CMA CGM Greenland | 9895006 | build date, yard no. | – | – |
| CMA CGM Jean Mermoz | 9776420 | build date, beam | operator | – |
| CMA Cgm Lapis | 9386495 | operator, build date | – | – |
| CMA CGM Louis Bleriot | 9776432 | build date, beam | operator | – |
| CMA CGM Marseille | 9709207 | build date, yard no. | – | – |
| CMA CGM Mermaid | 9961283 | build date, yard no. | – | – |
| CMA CGM Orsay | 1028059 | build date, yard no. | – | – |
| CMA Cgm Pegasus | 9399210 | build date, yard no. | operator, size and build year | – |
| CMA CGM Quest | 9734159 | build date, beam | operator | – |
| CMA CGM Rundale | 9961300 | build date, yard no. | operator | – |
| CMA CGM Saigon | 9357547 | build date, builder | operator | – |
| CMA CGM Vasco de Gama | 9706889 | build date, builder | – | – |
| CMA CGM White | 9756092 | yard no., builder | operator, size and build year | – |
| CMA CGM Alcazar | 9335197 | yard no. | – | – |
| CMA CGM Alexander von Humboldt | 9454448 | build date | – | – |
| CMA CGM Amber | 9350381 | yard no. | – | – |
| CMA CGM Cassiopeia | 9410765 | yard no. | – | – |
| CMA CGM Cayenne | 9709192 | build date | operator | – |
| CMA CGM Columba | 9410789 | yard no. | operator, size and build year | – |
| CMA CGM Dakhla | 9461594 | build date | operator | – |
| CMA CGM Figaro | 9450600 | yard no. | – | – |
| CMA CGM Florida | 9348704 | yard no. | – | – |
| CMA CGM Gemini | 9410791 | yard no. | operator, size and build year | – |
| CMA CGM Georg Forster | 9702144 | build date | – | – |
| Cma Cgm Georgia | 9351127 | yard no. | – | – |
| CMA CGM Goal | 9626558 | home port | – | – |
| CMA CGM Jacques Cartier | 9454450 | yard no. | operator, size and build year | – |
| CMA CGM Kailas | 9339545 | build date | operator | – |
| CMA CGM Kerguelen | 9702132 | build date | – | – |
| Cma Cgm La Scala | 9450612 | yard no. | – | – |
| CMA CGM Lamartine | 9409194 | yard no. | operator, size and build year | – |
| CMA CGM Magellan | 9454424 | build date | – | – |
| CMA CGM Marco Polo | 9454436 | build date | – | – |
| CMA CGM Marlin | 9322463 | build date | operator | – |
| CMA CGM Nabucco | 9299630 | yard no. | size and build year | – |
| CMA CGM Navegantes | 9303780 | yard no. | operator, size and build year | – |
| Cma Cgm New Jersey | 9351141 | yard no. | – | – |
| CMA CGM Nile | 9732589 | yard no. | – | – |
| CMA CGM Otello | 9299628 | yard no. | – | – |
| CMA CGM Puget | 9248124 | yard no. | size and build year | – |
| CMA CGM Quelimane | 9367839 | yard no. | – | – |
| CMA CGM Red | 9690107 | yard no. | operator, size and build year | – |
| CMA CGM Saint Germain | 9987201 | build date | operator | – |
| CMA CGM Seine | 9987196 | build date | operator | – |
| CMA CGM Spirit | 9372860 | build date | operator | – |
| Cma Cgm Swordfish | 9331000 | yard no. | – | – |
| CMA CGM Sydney | 9315953 | build date | operator | – |
| CMA CGM T Roosevelt | 9780873 | yard no. | – | – |
| CMA CGM Tarpon | 9331012 | yard no. | – | – |
| CMA CGM Tarragona | 9471214 | build date | operator | – |
| CMA CGM Thames | 9674567 | yard no. | – | – |
| CMA CGM Tigris | 9705067 | builder | – | – |
| CMA CGM Titan | 9399222 | yard no. | operator, size and build year | – |
| CMA CGM Tosca | 9299783 | yard no. | – | – |
| CMA CGM White Shark | 9317975 | yard no. | – | – |
| CMA CGM Yukon | 9732606 | build date | operator, size and build year | – |
| CMA CGM Zheng He | 9706906 | build date | – | – |
| CMA CGM Corte Real | 9454400 | – | size and build year | – |
| CMA CGM La Traviata | 9299795 | – | operator, size and build year | – |
| CMA CGM Laperouse | 9454412 | – | size and build year | – |
| CMA CGM Maputo | 9491628 | – | operator, size and build year | – |
| CMA CGM Mozart | 9280615 | – | size and build year | – |

#### DNV (20)

[DNV Vessel Register](https://vesselregister.dnv.com)

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Atlantic | 1093468 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Pacific | 1093482 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Indianapolis | 9953717 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Monaco | 9946075 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Adventure | 9951575 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Copper | 9996771 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Gold | 9996783 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Legacy | 9951537 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Mercury | 9996719 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Osmium | 9996757 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Passion | 9951563 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Silver | 9996769 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Thorium | 9996745 | MMSI, build date, yard no., home port | – | – |
| CMA CGM Arctic | 9867841 | MMSI, yard no., home port | – | – |
| CMA CGM Bali | 9867827 | MMSI, yard no., home port | – | – |
| CMA CGM Dignity | 9897779 | MMSI, yard no., home port | – | – |
| CMA CGM Integrity | 9897781 | MMSI, yard no., home port | – | – |
| CMA CGM Liberty | 9897793 | MMSI, yard no., home port | – | – |
| CMA CGM Pride | 9924429 | MMSI, yard no., home port | – | – |
| CMA CGM Symi | 9867839 | MMSI, yard no., home port | – | – |

#### Lloyd's Register (16)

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
| CMA CGM Hope | 9897755 | MMSI, yard no., home port | – | – |
| CMA CGM Iguacu | 9859131 | MMSI, yard no., home port | – | DNV |
| CMA CGM Scandola | 9859129 | MMSI, yard no., home port | – | DNV |
| CMA CGM Unity | 9897767 | MMSI, yard no., home port | – | – |
| Edison | 9463011 | build date, yard no., home port | size and build year | – |
| CMA CGM Valencia | 9322358 | yard no., home port | – | – |
| CMA CGM Argentina | 9839909 | build date | operator | – |
| CMA CGM Longoni | 9673654 | builder | – | – |

#### China Classification Society (15)

[CCS](https://www.ccs.org.cn). The site was failing to load

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Sorbonne | 9839210 | build date, beam, tonnage, yard no., builder, home port | operator | Bureau Veritas |
| CMA CGM Concorde | 9839208 | build date, yard no., builder | – | Bureau Veritas |
| CMA CGM Trocadero | 9839167 | build date, beam, tonnage | operator | Bureau Veritas |
| CMA CGM Jacques Junior | 9722716 | yard no., home port | – | Bureau Veritas |
| CMA CGM Jacques Saadé | 9839179 | build date, builder | operator | Bureau Veritas |
| CMA CGM Niagara | 9722675 | build date, yard no. | operator, size and build year | Bureau Veritas |
| CMA CGM Palais Royal | 9839181 | build date, builder | operator | Bureau Veritas |
| CMA CGM Rivoli | 9839193 | build date, builder | operator | Bureau Veritas |
| CMA CGM Arkansas | 9722651 | yard no. | – | Bureau Veritas |
| CMA CGM Columbia | 9722663 | build date | operator | Bureau Veritas |
| CMA CGM Leo | 9399208 | yard no. | – | – |
| CMA CGM Libra | 9399193 | yard no. | – | – |
| CMA CGM Louvre | 9839143 | build date | operator | Bureau Veritas |
| CMA CGM Montmartre | 9839155 | build date | operator | Bureau Veritas |
| CMA CGM Tanya | 9722704 | yard no. | – | Bureau Veritas |

#### American Bureau of Shipping (12)

[ABS Record](https://absrecord.eagle.org)

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Austral | 1093494 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Indian | 1093470 | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Better Ways | 9950557 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Boldness | 9948243 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Excellence | 9948217 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Exemplarity | 9948229 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Fiordland | 9969106 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Harmony | 9952828 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Imagination | 9948231 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Kruger | 9969091 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Mercantour | 9969089 | MMSI, build date, yard no., builder, home port | – | – |
| CMA CGM Wisdom | 9952830 | MMSI, build date, yard no., builder, home port | – | – |

#### Not listed by IACS (3)

Equasis names the class

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Puerto Antioquia | – | build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Tanger | 9259836 | operator, build date, yard no., builder | – | – |
| CMA CGM Lyra | 9410806 | yard no. | – | – |

### Ships that need another source

92 ships where only the operator or MMSI is open, or whose class record is already used.

| Ship | IMO | Missing | Second source for |
|---|---|---|---|
| APL Saipan | 9239850 | MMSI | operator |
| CMA CGM Abu Dhabi | 9802499 | yard no., builder | operator |
| CMA CGM Ambarli | 9436422 | builder | operator |
| CMA CGM Apollon | 9882516 | builder | operator |
| CMA CGM Arica | 9395094 | builder | – |
| CMA CGM Aristote | 9360154 | yard no. | – |
| CMA CGM Attila | 9433793 | builder | – |
| CMA CGM Bianca | 9436367 | builder | – |
| CMA CGM Big Sur | 9938169 | builder | operator |
| CMA CGM Callao | 9395068 | builder | – |
| CMA CGM Cebu | 9362736 | builder | operator |
| CMA CGM Champs Elysees | 9839131 | builder | operator |
| CMA CGM Dakar | 9448827 | builder | – |
| CMA CGM Debussy | 9445576 | build date | operator |
| CMA CGM Diamond | 9405033 | yard no., builder | – |
| CMA CGM Francoise Sagan | 9356696 | yard no. | operator |
| CMA CGM Kribi | 9694543 | yard no. | – |
| CMA CGM Krypton | 9996733 | builder | – |
| CMA CGM Lekki | 9694555 | yard no. | – |
| CMA CGM Louga | 9745550 | builder | operator |
| CMA CGM Manaus | 9434917 | yard no. | – |
| CMA CGM Melisande | 9473028 | builder | – |
| CMA CGM Mendelssohn | 9449106 | MMSI, builder | operator |
| CMA CGM Montreal | 9363417 | builder | operator |
| CMA CGM Neva | 9745548 | builder | operator |
| CMA CGM Norma | 9299812 | yard no. | – |
| CMA CGM Osaka | 9400291 | build date, yard no. | operator |
| CMA CGM Phoenix | 9597501 | tonnage, home port | operator |
| CMA CGM Platon | 9362437 | yard no. | – |
| CMA CGM Pregolia | 9745500 | builder | operator |
| CMA CGM Rodolphe | 9729075 | builder | operator |
| CMA CGM Samson | 9436379 | builder | – |
| CMA CGM Tancredi | 9436355 | builder | – |
| CMA CGM Tokyo | 9629380 | build date, beam | operator |
| CMA CGM Veracruz | 9418377 | MMSI | – |
| CMA CGM Vila Do Conde | 9434929 | yard no. | – |
| CMA CGM Vitoria | 9434905 | yard no. | – |
| CMA CGM Xiamen | 9400069 | yard no. | – |
| Kuo Lin | 9796511 | builder | – |
| Kuo Long | 9796509 | builder | – |
| APL Boston | 9597496 | – | operator |
| APL Columbus | 9597525 | – | operator |
| APL Miami | 9597549 | – | operator |
| APL New York | 9597484 | – | operator |
| APL Savannah | 9597513 | – | operator |
| APL Singapura | 9632002 | – | operator |
| APL Vancouver | 9597472 | – | operator |
| CMA CGM Abidjan | 9323481 | – | operator |
| Cma Cgm Africa Four | 9451965 | – | operator |
| Cma Cgm Africa One | 9451915 | – | operator |
| CMA CGM Africa Three | 9451939 | – | operator |
| CMA CGM Aliaga | 9323039 | – | operator |
| CMA CGM Amazon | 9706308 | – | operator |
| CMA CGM Ambition | 9951551 | – | operator |
| CMA CGM Andromeda | 9410727 | – | operator |
| CMA CGM Argon | 9996692 | – | operator |
| CMA CGM Balboa | 9344655 | – | operator |
| CMA CGM Barracuda | 9322475 | – | operator |
| CMA CGM Butterfly | 9365790 | – | operator |
| CMA CGM Callisto | 9410753 | – | operator |
| CMA CGM Cendrillon | 9449819 | – | operator |
| CMA CGM Cobalt | 9996680 | – | operator |
| CMA CGM Congo | 9679892 | – | operator |
| Cma Cgm Dalila | 9450624 | – | operator |
| CMA CGM Davao | 9347293 | – | operator |
| CMA CGM Dolphin | 9322487 | – | operator |
| CMA CGM Endurance | 9951549 | – | operator |
| CMA CGM Fort Bourbon | 9966752 | – | operator |
| CMA CGM Fort James | 9966764 | – | operator |
| CMA CGM Fuzhou | 9596313 | – | operator |
| CMA CGM Ganges | 9718117 | – | operator |
| CMA CGM Gulf Express | 9239874 | – | operator |
| CMA CGM Helium | 9996721 | – | operator |
| CMA CGM Innovation | 9951525 | – | operator |
| CMA CGM Iron | 9996678 | – | operator |
| CMA CGM Iskenderun | 9321902 | – | operator |
| CMA CGM Ivanhoe | 9365805 | – | operator |
| CMA CGM Lebu | 9443463 | – | operator |
| CMA CGM Lisa Marie | 9729099 | – | operator |
| CMA CGM Malta | 9301433 | – | operator |
| CMA CGM Manta Ray | 9322499 | – | operator |
| CMA CGM Montoir | 9348443 | – | operator |
| CMA CGM Nacala | 9550307 | – | operator |
| CMA CGM Nevada | 9471408 | – | operator |
| CMA CGM Nouadhibou | 9376892 | – | operator |
| CMA CGM Pelleas | 9365788 | – | operator |
| CMA CGM Platinum | 9996707 | – | operator |
| CMA CGM Savannah | 9348431 | – | operator |
| CMA CGM Semarang | 9377133 | – | operator |
| CMA CGM Suez | 9312652 | – | operator |
| CMA CGM Surabaya | 9412830 | – | operator |
| CMA CGM Voltaire | 9635652 | – | operator |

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
| 9410765 | Q83631844 | CMA CGM Cassiopeia | length | 363 | 363.61 |
| 9399193 | Q83631983 | CMA CGM Libra | length | 363 | 363.61 |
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
| 9526502 | Q52380024 | CMA CGM Cleveland | draught | 14.5 | 14.848 |
| 9299642 | Q2931717 | CMA CGM Fidelio | draught | 14.5 | 15 |
| 9365805 | Q83578120 | CMA CGM Ivanhoe | draught | 15 | 16.4 |
| 9399193 | Q83631983 | CMA CGM Libra | draught | 15 | 15.64 |
| 9410806 | Q83632178 | CMA CGM Lyra | draught | 15 | 15.64 |
| 9538658 | Q83649719 | CMA CGM Nansha | draught | 14.5 | 14.848 |
| 9406623 | Q83652324 | CMA CGM Nerval | draught | 14.5 | 15 |
| 9471408 | Q52379498 | CMA CGM Nevada | draught | 15.5 | 16 |
| 9365788 | Q83601901 | CMA CGM Pelleas | draught | 15 | 16.4 |
| 9436379 | Q83638082 | CMA CGM Samson | draught | 14.65 | 14.95 |
| 9674567 | Q52380702 | CMA CGM Thames | draught | 14.8 | 15.24 |
| 9322358 | Q105764480 | CMA CGM Valencia | draught | 11 | 12.6 |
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
| 9454395 | Q2931715 | CMA CGM Amerigo Vespucci | gross tonnage | 107000 | 151446 |
| 9722651 | Q83638278 | CMA CGM Arkansas | gross tonnage | 94440 | 95680 |
| 9410753 | Q83638403 | CMA CGM Callisto | gross tonnage | 135000 | 131332 |
| 9356696 | Q52377431 | CMA CGM Francoise Sagan | gross tonnage | 76928 | 76826 |
| 9410806 | Q83632178 | CMA CGM Lyra | gross tonnage | 135000 | 131332 |
| 9839923 | Q101933876 | CMA CGM Panama | gross tonnage | 145000 | 149314 |
| 9722704 | Q83641554 | CMA CGM Tanya | gross tonnage | 94440 | 95680 |
| 9674567 | Q52380702 | CMA CGM Thames | gross tonnage | 95263 | 96253 |
| 9129586 | Q83632048 | Mont Ventoux | gross tonnage | 18469 | 18438 |

## Not covered

CMA CGM runs about 700 ships, so this is not the whole fleet. Missing are many chartered ships, recent deliveries and ships that did not call in Europe in 2025. The chartered ships are a sensible next batch, from the charter lists above.

### On ITU, with no Wikidata item

1 records found by neither IMO number nor name. They need a source for the operator before items are made.

| Ship | IMO | Call sign | MMSI | Flag | ITU updated |
|---|---|---|---|---|---|
| CMA CGM Jakarta | 9265574 | CQAJ9 | 255806195 | Portugal (Madeira) | 28 October 2026 |

## CMA CGM pages that would answer more

196 ships whose pages you have not sent. A page can give operator, flag, call sign, name, size, tonnage, builder and delivery date, but not MMSI, yard number or home port. "Built" is often blank, so a build date may stay open. Some links will return "not found", as CMA CGM Tanger (9259836), Lapis (9386495) and Jakarta (9265574) did.

### Would help with an open question (13)

| Ship | IMO | Question | Page |
|---|---|---|---|
| APL Esplanade | 9632038 | open question | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9632038/apl-esplanade) |
| CMA CGM Abidjan | 9323481 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9323481/cma-cgm-abidjan) |
| CMA CGM Fort St Georges | 9261918 | open question | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9261918/cma-cgm-fort-st-georges) |
| CMA CGM Ivanhoe | 9365805 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9365805/cma-cgm-ivanhoe) |
| CMA CGM Marco Polo | 9454436 | open question | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9454436/cma-cgm-marco-polo) |
| CMA CGM Osaka | 9400291 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9400291/cma-cgm-osaka) |
| CMA CGM Shakespeare | 9780653 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9780653/cma-cgm-shakespeare) |
| CMA CGM Surabaya | 9412830 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9412830/cma-cgm-surabaya) |
| CMA CGM Verdi | 9331165 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9331165/cma-cgm-verdi) |
| CMA CGM Vitoria | 9434905 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9434905/cma-cgm-vitoria) |
| CMA CGM Voltaire | 9635652 | open question | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9635652/cma-cgm-voltaire) |
| CMA CGM Xiamen | 9400069 | which flag is current | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9400069/cma-cgm-xiamen) |
| Noah | 9265586 | open question | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9265586/noah) |

### Would fill a gap (124)

Most gaps first. Each also gives a second source for the operator where that is needed.

| Ship | IMO | Could fill | Page |
|---|---|---|---|
| CMA CGM Altamira | 9961350 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961350/cma-cgm-altamira) |
| CMA CGM Atlantic | 1093468 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093468/cma-cgm-atlantic) |
| CMA CGM Austral | 1093494 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093494/cma-cgm-austral) |
| CMA CGM Blue | 9756107 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9756107/cma-cgm-blue) |
| CMA CGM Cape Cod | 9938133 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938133/cma-cgm-cape-cod) |
| CMA CGM Cyrano | 1021087 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021087/cma-cgm-cyrano) |
| CMA CGM D'Artagnan | 1021075 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021075/cma-cgm-d-artagnan) |
| CMA CGM Everglade | 9894985 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9894985/cma-cgm-everglade) |
| CMA CGM Grace Bay | 9938145 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938145/cma-cgm-grace-bay) |
| CMA CGM Indian | 1093470 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093470/cma-cgm-indian) |
| CMA CGM Lorenzaccio | 1021104 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021104/cma-cgm-lorenzaccio) |
| CMA CGM Maui | 9938157 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938157/cma-cgm-maui) |
| CMA CGM Mombasa | 9367815 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9367815/cma-cgm-mombasa) |
| CMA CGM Notre Dame | 1028035 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1028035/cma-cgm-notre-dame) |
| CMA CGM Osiris | 9882504 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9882504/cma-cgm-osiris) |
| CMA CGM Pacific | 1093482 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093482/cma-cgm-pacific) |
| CMA CGM Pantheon | 1028047 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1028047/cma-cgm-pantheon) |
| CMA CGM Puerto Antioquia | – | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-puerto-antioquia) |
| CMA CGM Roi Arthur | 1021099 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021099/cma-cgm-roi-arthur) |
| CMA CGM Salamanque | 9961348 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961348/cma-cgm-salamanque) |
| CMA CGM Sinnamary | 9845673 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9845673/cma-cgm-sinnamary) |
| CMA CGM Sintra | 9961362 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961362/cma-cgm-sintra) |
| CMA CGM Vendome | 9987213 | build date, builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9987213/cma-cgm-vendome) |
| CMA CGM Adonis | 9882528 | builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9882528/cma-cgm-adonis) |
| CMA CGM Fort St Louis | 9261889 | build date, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9261889/cma-cgm-fort-st-louis) |
| CMA CGM Hermes | 9882499 | build date, builder, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9882499/cma-cgm-hermes) |
| CMA CGM Kimberley | 9894973 | builder, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9894973/cma-cgm-kimberley) |
| CMA CGM Kou Rou | 9845659 | build date, beam, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9845659/cma-cgm-kou-rou) |
| CMA CGM Sorbonne | 9839210 | build date, builder, beam, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839210/cma-cgm-sorbonne) |
| CMA CGM Cedrus | 9938121 | builder, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938121/cma-cgm-cedrus) |
| CMA CGM Eiffel | 9248112 | build date, beam, length | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9248112/cma-cgm-eiffel) |
| CMA CGM Galapagos | 9894997 | builder, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9894997/cma-cgm-galapagos) |
| CMA CGM Loire | 9674531 | build date, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9674531/cma-cgm-loire) |
| CMA CGM Tage | 9674555 | builder, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9674555/cma-cgm-tage) |
| CMA CGM Tivoli | 9961312 | build date, beam, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961312/cma-cgm-tivoli) |
| CMA CGM Trocadero | 9839167 | build date, beam, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839167/cma-cgm-trocadero) |
| CMA CGM Ural | 9705079 | builder, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9705079/cma-cgm-ural) |
| CMA CGM Zephyr | 9882487 | builder, length, tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9882487/cma-cgm-zephyr) |
| CMA CGM Africa Two | 9451927 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9451927/cma-cgm-africa-two) |
| CMA CGM Aquila | 9410741 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410741/cma-cgm-aquila) |
| CMA CGM Benjamin Franklin | 9706891 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9706891/cma-cgm-benjamin-franklin) |
| CMA CGM Concorde | 9839208 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839208/cma-cgm-concorde) |
| CMA CGM Constanza | 9471202 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9471202/cma-cgm-constanza) |
| CMA CGM Ermitage | 9961295 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961295/cma-cgm-ermitage) |
| CMA CGM Fort De France | 9809825 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9809825/cma-cgm-fort-de-france) |
| CMA CGM Fort Fleur d'Epee | 9809851 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9809851/cma-cgm-fort-fleur-d-epee) |
| CMA CGM Fort Royal | 9809837 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9809837/cma-cgm-fort-royal) |
| CMA CGM Fort Saint Charles | 9809849 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9809849/cma-cgm-fort-saint-charles) |
| CMA CGM Fort St Pierre | 9261891 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9261891/cma-cgm-fort-st-pierre) |
| CMA CGM Fort Ste Marie | 9261906 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9261906/cma-cgm-fort-ste-marie) |
| CMA CGM Goya | 9365972 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9365972/cma-cgm-goya) |
| CMA CGM Green | 9810915 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9810915/cma-cgm-green) |
| CMA CGM Jacques Saadé | 9839179 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839179/cma-cgm-jacques-saad) |
| CMA CGM Jean Mermoz | 9776420 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9776420/cma-cgm-jean-mermoz) |
| CMA CGM Khao Sok | 9925837 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9925837/cma-cgm-khao-sok) |
| CMA CGM Louis Bleriot | 9776432 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9776432/cma-cgm-louis-bleriot) |
| CMA CGM Nador | 9396696 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9396696/cma-cgm-nador) |
| CMA CGM Orange | 9690092 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9690092/cma-cgm-orange) |
| CMA CGM Palais Royal | 9839181 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839181/cma-cgm-palais-royal) |
| CMA CGM Puccini | 9280627 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9280627/cma-cgm-puccini) |
| CMA CGM Quest | 9734159 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9734159/cma-cgm-quest) |
| CMA CGM Rivoli | 9839193 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839193/cma-cgm-rivoli) |
| CMA CGM Rossini | 9280639 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9280639/cma-cgm-rossini) |
| CMA CGM Sahara | 9220861 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9220861/cma-cgm-sahara) |
| CMA CGM Saigon | 9357547 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9357547/cma-cgm-saigon) |
| CMA CGM Saint Laurent | 9709219 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9709219/cma-cgm-saint-laurent) |
| CMA CGM Tiga | 9938418 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938418/cma-cgm-tiga) |
| Cma Cgm Titus | 9450636 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9450636/cma-cgm-titus) |
| CMA CGM Tokyo | 9629380 | build date, beam | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9629380/cma-cgm-tokyo) |
| CMA CGM Vasco de Gama | 9706889 | build date, builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9706889/cma-cgm-vasco-de-gama) |
| CMA CGM Abu Dhabi | 9802499 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9802499/cma-cgm-abu-dhabi) |
| CMA CGM Alexander von Humboldt | 9454448 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9454448/cma-cgm-alexander-von-humboldt) |
| CMA CGM Ambarli | 9436422 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9436422/cma-cgm-ambarli) |
| CMA CGM Antoine de Saint Exupery | 9776418 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9776418/cma-cgm-antoine-de-saint-exupery) |
| CMA CGM Apollon | 9882516 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9882516/cma-cgm-apollon) |
| CMA CGM Argentina | 9839909 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839909/cma-cgm-argentina) |
| CMA CGM Arica | 9395094 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9395094/cma-cgm-arica) |
| CMA CGM Big Sur | 9938169 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938169/cma-cgm-big-sur) |
| CMA CGM Blue Whale | 9317963 | length | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9317963/cma-cgm-blue-whale) |
| CMA CGM Callao | 9395068 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9395068/cma-cgm-callao) |
| CMA CGM Cayenne | 9709192 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9709192/cma-cgm-cayenne) |
| CMA CGM Cebu | 9362736 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9362736/cma-cgm-cebu) |
| CMA CGM Centaurus | 9410777 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410777/cma-cgm-centaurus) |
| CMA CGM Champs Elysees | 9839131 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839131/cma-cgm-champs-elysees) |
| CMA CGM Columbia | 9722663 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9722663/cma-cgm-columbia) |
| CMA CGM Dakar | 9448827 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9448827/cma-cgm-dakar) |
| CMA CGM Dakhla | 9461594 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9461594/cma-cgm-dakhla) |
| CMA CGM Debussy | 9445576 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9445576/cma-cgm-debussy) |
| CMA CGM Diamond | 9405033 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9405033/cma-cgm-diamond) |
| CMA CGM Elbe | 9674529 | tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9674529/cma-cgm-elbe) |
| CMA CGM Georg Forster | 9702144 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9702144/cma-cgm-georg-forster) |
| CMA CGM Greenland | 9895006 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9895006/cma-cgm-greenland) |
| CMA CGM Kailas | 9339545 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9339545/cma-cgm-kailas) |
| CMA CGM Kerguelen | 9702132 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9702132/cma-cgm-kerguelen) |
| CMA CGM Krypton | 9996733 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996733/cma-cgm-krypton) |
| CMA CGM Louga | 9745550 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9745550/cma-cgm-louga) |
| CMA CGM Louvre | 9839143 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839143/cma-cgm-louvre) |
| CMA CGM Magellan | 9454424 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9454424/cma-cgm-magellan) |
| CMA CGM Marlin | 9322463 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322463/cma-cgm-marlin) |
| CMA CGM Marseille | 9709207 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9709207/cma-cgm-marseille) |
| CMA CGM Mendelssohn | 9449106 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9449106/cma-cgm-mendelssohn) |
| CMA CGM Mermaid | 9961283 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961283/cma-cgm-mermaid) |
| CMA CGM Montmartre | 9839155 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839155/cma-cgm-montmartre) |
| CMA CGM Montreal | 9363417 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9363417/cma-cgm-montreal) |
| CMA CGM Neva | 9745548 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9745548/cma-cgm-neva) |
| CMA CGM Niagara | 9722675 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9722675/cma-cgm-niagara) |
| CMA CGM Orsay | 1028059 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1028059/cma-cgm-orsay) |
| CMA Cgm Pegasus | 9399210 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9399210/cma-cgm-pegasus) |
| CMA CGM Phoenix | 9597501 | tonnage | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9597501/cma-cgm-phoenix) |
| CMA CGM Pregolia | 9745500 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9745500/cma-cgm-pregolia) |
| CMA CGM Rodolphe | 9729075 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9729075/cma-cgm-rodolphe) |
| CMA CGM Rundale | 9961300 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961300/cma-cgm-rundale) |
| CMA CGM Saint Germain | 9987201 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9987201/cma-cgm-saint-germain) |
| CMA CGM Samson | 9436379 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9436379/cma-cgm-samson) |
| CMA CGM Seine | 9987196 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9987196/cma-cgm-seine) |
| CMA CGM Spirit | 9372860 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9372860/cma-cgm-spirit) |
| CMA CGM Sydney | 9315953 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9315953/cma-cgm-sydney) |
| CMA CGM Tarragona | 9471214 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9471214/cma-cgm-tarragona) |
| CMA CGM White | 9756092 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9756092/cma-cgm-white) |
| CMA CGM Yukon | 9732606 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9732606/cma-cgm-yukon) |
| CMA CGM Zheng He | 9706906 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9706906/cma-cgm-zheng-he) |
| Edison | 9463011 | build date | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9463011/edison) |
| Kuo Lin | 9796511 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9796511/kuo-lin) |
| Kuo Long | 9796509 | builder | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9796509/kuo-long) |

### Second source for the operator only (59)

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
| CMA CGM Argon | 9996692 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996692/cma-cgm-argon) |
| CMA CGM Balboa | 9344655 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9344655/cma-cgm-balboa) |
| CMA CGM Barracuda | 9322475 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322475/cma-cgm-barracuda) |
| CMA CGM Butterfly | 9365790 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9365790/cma-cgm-butterfly) |
| CMA CGM Callisto | 9410753 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410753/cma-cgm-callisto) |
| CMA CGM Cendrillon | 9449819 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9449819/cma-cgm-cendrillon) |
| CMA CGM Cobalt | 9996680 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996680/cma-cgm-cobalt) |
| CMA CGM Columba | 9410789 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410789/cma-cgm-columba) |
| CMA CGM Congo | 9679892 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9679892/cma-cgm-congo) |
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
| CMA CGM La Traviata | 9299795 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9299795/cma-cgm-la-traviata) |
| CMA CGM Lamartine | 9409194 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9409194/cma-cgm-lamartine) |
| CMA CGM Lebu | 9443463 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9443463/cma-cgm-lebu) |
| CMA CGM Lisa Marie | 9729099 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9729099/cma-cgm-lisa-marie) |
| CMA CGM Malta | 9301433 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9301433/cma-cgm-malta) |
| CMA CGM Manta Ray | 9322499 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322499/cma-cgm-manta-ray) |
| CMA CGM Maputo | 9491628 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9491628/cma-cgm-maputo) |
| CMA CGM Montoir | 9348443 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9348443/cma-cgm-montoir) |
| CMA CGM Nacala | 9550307 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9550307/cma-cgm-nacala) |
| CMA CGM Navegantes | 9303780 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9303780/cma-cgm-navegantes) |
| CMA CGM Nevada | 9471408 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9471408/cma-cgm-nevada) |
| CMA CGM Nouadhibou | 9376892 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9376892/cma-cgm-nouadhibou) |
| CMA CGM Pelleas | 9365788 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9365788/cma-cgm-pelleas) |
| CMA CGM Platinum | 9996707 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996707/cma-cgm-platinum) |
| CMA CGM Red | 9690107 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9690107/cma-cgm-red) |
| CMA CGM Savannah | 9348431 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9348431/cma-cgm-savannah) |
| CMA CGM Semarang | 9377133 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9377133/cma-cgm-semarang) |
| CMA CGM Suez | 9312652 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9312652/cma-cgm-suez) |
| CMA CGM Titan | 9399222 | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9399222/cma-cgm-titan) |
