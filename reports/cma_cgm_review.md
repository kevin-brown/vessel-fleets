# CMA CGM fleet review, 26 December 2026

Covers CMA CGM, APL and Mercosul Line ships. The batch is `next_quickstatements.txt`. It has not changed anything until you run it.

## What the batch does

3496 commands on 316 ships: 283 existing items and 33 new ones.

- **Operator:** 133 existing ships and all 33 new ones get CMA CGM.
- **Flags:** 103 existing ships change current flag and 36 get their first.
- **Names:** 101 existing items get a new label. Old names stay as aliases.
- **Details:** flag, call sign, MMSI, build date, size, tonnage, yard and owner, where a source had them.
- **Removals:** 369 unsourced statements that a sourced fact contradicts (100 flags, 121 call signs, 62 ports of registry, 44 MMSI numbers, 12 operators, 11 gross tonnages, 10 lengths, 4 official names, 4 draughts, 1 yard numbers).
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
- Container capacity is added only for CMA CGM Monte Cristo and CMA CGM Spring, from records you sent.
- Not added: single-ship and leasing owners, builders with no clear Wikidata item.
- Left alone: CMA CGM Fort Saint Charles's Marseille home port, and Stena Forecaster's length and beam, which carry a measurement qualifier.

## Open questions

Equasis (name, flag and company history, searched by IMO number) answers most of these.

| IMO | Ship | Question |
|---|---|---|
| 9265586 | NOAH, was CMA CGM Agadir (Q85214874) | Renamed by the batch on ITU (25 November 2026). Wikidata still has CMA CGM as operator, unsourced, and a Moroccan home port. ITU gives a German owner. Has it left the fleet? |
| 7208388 | Marion Dufresne (Q15833995) | This is the 1973 ship. The Marion Dufresne ITU lists is IMO 9050814 (Q2258618, operator not CMA CGM). Should the old ship still have CMA CGM as operator? |
| 9050814 | Marion Dufresne 2 | Two items, Q2258618 and Q83565091. They look like duplicates to merge |
| 8616283 | President Truman (Q52332709) | US Coast Guard says scrapped. The APL operator statement has no end date |
| 9632038 | MOL Quintet (Q83490519) | Now APL Esplanade (ITU agrees). Date of the rename |
| 9454436 | CMA CGM Marco Polo (Q761593) | The batch replaces United Kingdom with Bahamas on a Coast Guard record. Flag periods |
| 9294185 | Irenes Respect (Q83632170) | ITU showed CMA CGM Valparaiso on 1 November 2023. Is it still that ship's name? |
| 9674567 | Dalian No.2 C9200 6 (Q52380702) | ITU showed CMA CGM Thames on 2 June 2022. Is it still that ship's name? |
| 9261918 | CMA CGM Fort St Georges (Q18611010) | ITU has Malta (2023) and a newer Brazil record (19 June 2025) with no IMO number. No flag added |
| 9418377 | CMA CGM Veracruz (Q52378797) | ITU has Malta (2024) and a newer Brazil record (19 June 2025) with no IMO number. No flag added |
| 9635652 | CMA CGM Voltaire (Q83638031) | ABS gives the Liberia flag, the Malta flag and three names the same date (23 November 2016). When did Liberia end? The batch removes the unsourced Liberia statement |

**Older ITU records.** For these ships ITU last showed Malta (2021 to 2023) and Wikidata has another flag, so nothing was added. Which is current?

CMA CGM Sambhar (9295969), CMA CGM America (9295971), CMA CGM Beira (9302956), CMA CGM Don Pascuale (9318101), CMA CGM Aqaba (9334820), CMA CGM Virginia (9351139), CMA CGM Zanzibar (9367827), CMA CGM Christophe Colomb (9453559), CMA CGM Alaska (9469572), CMA CGM Perth (9477787), CMA CGM Rimbaud (9635640), CMA CGM Mekong (9718105).

## What is still missing

291 of the 316 ships are missing something or rest on a single weak source.

| Missing | Ships | Where to look |
|---|---|---|
| Operator | 101 | CMA CGM releases and [fleet pages](https://www.cma-cgm.com); Equasis company history; charter lists from Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas |
| Build date | 180 | Class register (see the lists below); Equasis |
| Beam | 77 | Class register |
| Length | 30 | Class register |
| Gross tonnage | 31 | Class register; Equasis |
| Yard number | 117 | Class register; shipbuilder releases |
| Builder | 74 | Class register; shipbuilder releases |
| Home port | 20 | Class register; EU MRV |
| MMSI | 2 | Equasis; [IMO GISIS](https://gisis.imo.org) |
| Owner (not listed per ship) | 238 | Equasis registered owner. Most of these ships are chartered, and leasing companies are not added |

**Needs a second source:** operator for 159 ships (EU MRV only), flag for 1 (EU MRV or Coast Guard only), size and build year for 32 (Coast Guard only). The same places apply.

### Ships to look up in a class register

201 ships, grouped by the society in the [IACS vessels-in-class file](https://iacs.org.uk/membership/vessels-in-class) of 17 December 2026. Each group is in priority order: flag, then call sign, then the number of facts missing. Search by IMO number. A register will not settle operator or MMSI.

#### Bureau Veritas (129)

[BV fleet search](https://marine-offshore.bureauveritas.com/bv-fleet). The lookup failed after 12 ships, and the site was then down for maintenance

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Adonis | 9882528 | beam, length, tonnage, yard no., builder | operator, flag, size and build year | – |
| CMA CGM Eugenie | 9996991 | operator, build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Notre Dame | 1028035 | operator, build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Everglade | 9894985 | build date, beam, length, tonnage, yard no., builder, home port | operator | – |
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
| CMA CGM Amber | 9350381 | operator, build date, beam, length, yard no. | – | – |
| CMA CGM Fort St Louis | 9261889 | operator, build date, beam, length, tonnage | – | – |
| CMA CGM Galapagos | 9894997 | length, tonnage, yard no., builder, home port | operator, size and build year | – |
| CMA CGM Hermes | 9882499 | build date, length, tonnage, yard no., builder | operator, size and build year | – |
| CMA CGM T Roosevelt | 9780873 | operator, build date, beam, length, yard no. | – | – |
| CMA CGM Zephyr | 9882487 | length, tonnage, yard no., builder, home port | operator, size and build year | – |
| CMA CGM Alcazar | 9335197 | operator, build date, beam, yard no. | – | – |
| CMA CGM Cassiopeia | 9410765 | operator, build date, beam, yard no. | – | – |
| CMA CGM Cedrus | 9938121 | length, tonnage, yard no., builder | operator, size and build year | – |
| CMA CGM Figaro | 9450600 | operator, build date, beam, yard no. | – | – |
| CMA CGM Florida | 9348704 | operator, build date, beam, yard no. | – | – |
| CMA CGM Fort St Georges | 9261918 | operator, build date, beam, yard no. | – | – |
| Cma Cgm Georgia | 9351127 | operator, build date, yard no., builder | – | – |
| CMA CGM Kou Rou | 9845659 | build date, beam, length, tonnage | operator | – |
| Cma Cgm La Scala | 9450612 | operator, build date, yard no., builder | – | – |
| CMA CGM Monte Cristo | 1021051 | build date, yard no., builder, home port | – | – |
| Cma Cgm New Jersey | 9351141 | operator, build date, yard no., builder | – | – |
| CMA CGM Nile | 9732589 | operator, build date, beam, yard no. | – | – |
| CMA CGM Otello | 9299628 | operator, build date, beam, yard no. | – | – |
| CMA CGM Puccini | 9280627 | operator, build date, beam, yard no. | – | – |
| CMA CGM Quelimane | 9367839 | operator, build date, beam, yard no. | – | – |
| CMA CGM Rossini | 9280639 | operator, build date, beam, yard no. | – | – |
| Cma Cgm Swordfish | 9331000 | operator, build date, yard no., builder | – | – |
| CMA CGM Tage | 9674555 | length, tonnage, yard no., builder | operator, size and build year | – |
| CMA CGM Tarpon | 9331012 | operator, build date, beam, yard no. | – | – |
| CMA CGM Tivoli | 9961312 | build date, beam, tonnage, yard no. | – | – |
| CMA CGM Tosca | 9299783 | operator, build date, beam, yard no. | – | – |
| CMA CGM White Shark | 9317975 | operator, build date, beam, yard no. | – | – |
| Dalian No.2 C9200 6 | 9674567 | operator, build date, beam, yard no. | – | – |
| CMA CGM Aquila | 9410741 | build date, beam, yard no. | operator | – |
| CMA CGM Constanza | 9471202 | build date, beam, yard no. | operator | – |
| CMA CGM Da Nang | 9357523 | operator, build date, builder | – | DNV |
| CMA CGM Eiffel | 9248112 | build date, beam, length | operator | – |
| CMA CGM Ermitage | 9961295 | build date, beam, yard no. | operator | – |
| CMA CGM Fort Ste Marie | 9261906 | build date, beam, yard no. | operator | – |
| CMA CGM Goal | 9626558 | operator, build date, home port | – | – |
| CMA CGM Khao Sok | 9925837 | build date, yard no., builder | – | – |
| CMA CGM Loire | 9674531 | build date, length, tonnage | operator, size and build year | – |
| CMA CGM Nador | 9396696 | build date, beam, home port | operator | – |
| CMA CGM Orange | 9690092 | build date, yard no., builder | operator, size and build year | – |
| CMA CGM Sahara | 9220861 | build date, beam, yard no. | operator | – |
| CMA CGM Saint Laurent | 9709219 | build date, beam, yard no. | operator | – |
| CMA CGM Tiga | 9938418 | build date, yard no., builder | – | – |
| CMA CGM Tigris | 9705067 | operator, build date, builder | – | – |
| Cma Cgm Titus | 9450636 | build date, yard no., builder | operator | – |
| CMA CGM Ural | 9705079 | length, tonnage, builder | operator, size and build year | – |
| CMA CGM A. Lincoln | 9780859 | operator, build date | – | – |
| CMA CGM Africa Two | 9451927 | build date, beam | operator | – |
| CMA CGM Amelia | 9724958 | operator, build date | – | ClassNK |
| CMA CGM Antoine de Saint Exupery | 9776418 | build date, yard no. | operator | – |
| CMA CGM Benjamin Franklin | 9706891 | build date, builder | – | – |
| CMA CGM Blue Whale | 9317963 | length, yard no. | operator, size and build year | – |
| CMA CGM Centaurus | 9410777 | build date, yard no. | operator, size and build year | – |
| CMA CGM Coral | 9350393 | operator, build date | – | – |
| CMA CGM Elbe | 9674529 | tonnage, yard no. | size and build year | – |
| CMA CGM Fort De France | 9809825 | build date, builder | operator | – |
| CMA CGM Fort Fleur d'Epee | 9809851 | build date, builder | – | – |
| CMA CGM Fort Royal | 9809837 | build date, builder | operator | – |
| CMA CGM Fort Saint Charles | 9809849 | build date, builder | – | – |
| CMA CGM Fort St Pierre | 9261891 | build date, beam | operator | – |
| CMA CGM Fuji | 9696084 | operator, build date | – | DNV |
| CMA CGM G. Washington | 9780847 | operator, build date | – | – |
| CMA CGM Goya | 9365972 | build date, beam | operator | – |
| CMA CGM Green | 9810915 | build date, builder | operator | – |
| CMA CGM Greenland | 9895006 | build date, yard no. | – | – |
| CMA CGM J. Madison | 9780897 | operator, build date | – | – |
| CMA CGM Jean Mermoz | 9776420 | build date, beam | operator | – |
| CMA CGM Kinabalu | 9696072 | operator, build date | – | DNV |
| CMA Cgm Lapis | 9386495 | operator, build date | – | – |
| CMA CGM Louis Bleriot | 9776432 | build date, beam | operator | – |
| CMA CGM Marseille | 9709207 | build date, yard no. | – | – |
| CMA CGM Maupassant | 9409209 | operator, build date | – | – |
| CMA CGM Mermaid | 9961283 | build date, yard no. | – | – |
| CMA CGM Orsay | 1028059 | build date, yard no. | – | – |
| CMA Cgm Pegasus | 9399210 | build date, yard no. | operator, size and build year | – |
| CMA CGM Pemba | 9374442 | operator, build date | – | – |
| CMA CGM Quest | 9734159 | build date, beam | operator | – |
| CMA CGM Rundale | 9961300 | build date, yard no. | operator | – |
| CMA CGM Saigon | 9357547 | build date, builder | operator | – |
| CMA CGM T. Jefferson | 9780861 | operator, build date | – | – |
| CMA CGM Vasco de Gama | 9706889 | build date, builder | – | – |
| CMA CGM Vela | 9354923 | operator, build date | – | – |
| CMA CGM White | 9756092 | yard no., builder | operator, size and build year | – |
| CMA CGM Alexander von Humboldt | 9454448 | build date | – | – |
| CMA CGM Cayenne | 9709192 | build date | operator | – |
| CMA CGM Columba | 9410789 | yard no. | operator, size and build year | – |
| CMA CGM Dakhla | 9461594 | build date | operator | – |
| CMA CGM Gemini | 9410791 | yard no. | operator, size and build year | – |
| CMA CGM Georg Forster | 9702144 | build date | – | – |
| CMA CGM Jacques Cartier | 9454450 | yard no. | operator, size and build year | – |
| CMA CGM Kailas | 9339545 | build date | operator | – |
| CMA CGM Kerguelen | 9702132 | build date | – | – |
| CMA CGM Lamartine | 9409194 | yard no. | operator, size and build year | – |
| CMA CGM Magellan | 9454424 | build date | – | – |
| CMA CGM Marco Polo | 9454436 | build date | – | – |
| CMA CGM Marlin | 9322463 | build date | operator | – |
| CMA CGM Nabucco | 9299630 | yard no. | operator, size and build year | – |
| CMA CGM Navegantes | 9303780 | yard no. | operator, size and build year | – |
| CMA CGM Puget | 9248124 | yard no. | operator, size and build year | – |
| CMA CGM Red | 9690107 | yard no. | operator, size and build year | – |
| CMA CGM Saint Germain | 9987201 | build date | operator | – |
| CMA CGM Seine | 9987196 | build date | operator | – |
| CMA CGM Spirit | 9372860 | build date | operator | – |
| CMA CGM Sydney | 9315953 | build date | operator | – |
| CMA CGM Tarragona | 9471214 | build date | operator | – |
| CMA CGM Titan | 9399222 | yard no. | operator, size and build year | – |
| CMA CGM Yukon | 9732606 | build date | operator, size and build year | – |
| CMA CGM Zheng He | 9706906 | build date | – | – |
| CMA CGM Corte Real | 9454400 | – | size and build year | – |
| CMA CGM La Traviata | 9299795 | – | operator, size and build year | – |
| CMA CGM Laperouse | 9454412 | – | size and build year | – |
| CMA CGM Maputo | 9491628 | – | operator, size and build year | – |
| CMA CGM Mozart | 9280615 | – | operator, size and build year | – |

#### DNV (46)

[DNV Vessel Register](https://vesselregister.dnv.com)

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Krypton | 9996733 | operator, build date, beam, length, tonnage, yard no., builder, home port | – | – |
| CMA CGM Attila | 9433793 | operator, build date, beam, yard no., builder | – | – |
| CMA CGM Nansha | 9538658 | operator, build date, beam, yard no., home port | – | – |
| CMA CGM Seattle | 9290098 | operator, build date, yard no., builder, home port | – | – |
| CMA CGM Verdi | 9331165 | operator, build date, beam, yard no., home port | – | – |
| CMA CGM Bianca | 9436367 | operator, build date, yard no., builder | – | – |
| CMA CGM Dakar | 9448827 | operator, build date, yard no., builder | – | – |
| CMA CGM Hong Kong | 9218686 | operator, build date, beam, yard no. | – | – |
| CMA CGM Jamaica | 9326770 | operator, build date, beam, yard no. | – | – |
| CMA CGM Kribi | 9694543 | operator, build date, beam, yard no. | – | – |
| CMA CGM Melisande | 9473028 | operator, build date, yard no., builder | – | – |
| CMA CGM Nerval | 9406623 | operator, build date, beam, yard no. | – | – |
| CMA CGM Norma | 9299812 | operator, build date, beam, yard no. | – | – |
| CMA CGM Tancredi | 9436355 | operator, build date, yard no., builder | – | – |
| CMA CGM Xiamen | 9400069 | operator, build date, yard no., home port | – | American Bureau of Shipping |
| Irenes Respect | 9294185 | operator, build date, beam, yard no. | – | – |
| CMA CGM Agatha | 9763722 | build date, beam, yard no. | operator | – |
| CMA CGM Alexandria | 9306483 | operator, build date, beam | – | – |
| CMA CGM Arica | 9395094 | operator, build date, builder | – | – |
| CMA CGM Aristote | 9360154 | operator, build date, yard no. | – | – |
| CMA CGM Callao | 9395068 | operator, build date, builder | – | – |
| CMA CGM Canarias | 9331191 | operator, build date, yard no. | – | – |
| CMA CGM Cleveland | 9526502 | operator, build date, beam | – | – |
| CMA CGM Flora | 9389394 | operator, build date, beam | – | – |
| CMA CGM Guild | 9348467 | operator, build date, yard no. | – | – |
| CMA CGM Lekki | 9694555 | operator, build date, yard no. | – | – |
| CMA CGM Medea | 9299800 | operator, build date, beam | – | – |
| CMA CGM Moliere | 9401099 | operator, build date, yard no. | – | – |
| CMA CGM Musset | 9406611 | operator, build date, yard no. | – | – |
| CMA CGM Platon | 9362437 | operator, build date, yard no. | – | – |
| CMA CGM Rabelais | 9406635 | operator, build date, yard no. | – | – |
| CMA CGM Shanghai | 9295220 | operator, build date, beam | – | – |
| CMA CGM Tenere | 9859117 | operator, build date, home port | – | Lloyd's Register |
| CMA CGM Veracruz | 9418377 | operator, build date, beam | – | – |
| CMA CGM Asini | 9224518 | operator, build date | – | – |
| CMA CGM Caimep | 9431757 | operator, build date | – | – |
| CMA CGM Dutch Harbor | 9389409 | operator, build date | – | – |
| CMA CGM George Sand | 9332884 | operator, build date | – | – |
| CMA CGM Lisbon | 9431800 | operator, build date | – | – |
| CMA CGM Mississippi | 9679907 | operator, build date | – | – |
| CMA CGM Missouri | 9679919 | operator, build date | – | – |
| CMA CGM Orfeo | 9364992 | operator, build date | – | – |
| CMA CGM Rigoletto | 9299654 | operator, build date | – | – |
| CMA CGM Ventania | 9376907 | operator, build date | – | – |
| Noah | 9265586 | build date, beam | – | – |
| CMA CGM Shakespeare | 9780653 | build date | operator | – |

#### China Classification Society (17)

[CCS](https://www.ccs.org.cn). The site was failing to load

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Sorbonne | 9839210 | build date, beam, tonnage, yard no., builder, home port | operator | Bureau Veritas |
| CMA CGM Jacques Junior | 9722716 | operator, build date, beam, yard no., home port | – | Bureau Veritas |
| CMA CGM Arkansas | 9722651 | operator, build date, beam, yard no. | – | Bureau Veritas |
| CMA CGM Leo | 9399208 | operator, build date, beam, yard no. | – | – |
| CMA CGM Libra | 9399193 | operator, build date, beam, yard no. | – | – |
| CMA CGM Tanya | 9722704 | operator, build date, beam, yard no. | – | Bureau Veritas |
| CMA CGM Concorde | 9839208 | build date, yard no., builder | – | Bureau Veritas |
| CMA CGM Trocadero | 9839167 | build date, beam, tonnage | operator | Bureau Veritas |
| CMA CGM Jacques Saadé | 9839179 | build date, builder | operator | Bureau Veritas |
| CMA CGM Niagara | 9722675 | build date, yard no. | operator, size and build year | Bureau Veritas |
| CMA CGM Ohio | 9722687 | operator, build date | – | Bureau Veritas |
| CMA CGM Palais Royal | 9839181 | build date, builder | operator | Bureau Veritas |
| CMA CGM Rio Grande | 9722699 | operator, build date | – | Bureau Veritas |
| CMA CGM Rivoli | 9839193 | build date, builder | operator | Bureau Veritas |
| CMA CGM Columbia | 9722663 | build date | operator | Bureau Veritas |
| CMA CGM Louvre | 9839143 | build date | operator | Bureau Veritas |
| CMA CGM Montmartre | 9839155 | build date | operator | Bureau Veritas |

#### Lloyd's Register (7)

[Lloyd's Register](https://www.lr.org)

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Valencia | 9322358 | operator, build date, yard no., home port | – | – |
| CMA CGM Longoni | 9673654 | operator, build date, builder | – | – |
| CMA CGM Panama | 9839923 | operator, build date, beam | – | – |
| Edison | 9463011 | build date, yard no., home port | size and build year | – |
| CMA CGM Brazil | 9860245 | operator, build date | – | – |
| CMA CGM Mexico | 9839911 | operator, build date | – | – |
| CMA CGM Argentina | 9839909 | build date | operator | – |

#### Not listed by IACS (2)

Equasis names the class

| Ship | IMO | Missing | Second source for | Also classed with |
|---|---|---|---|---|
| CMA CGM Lyra | 9410806 | operator, build date, beam, yard no. | – | – |
| CMA CGM Tanger | 9259836 | operator, build date, yard no., builder | – | – |

### Ships that need another source

90 ships where only the operator or MMSI is open, or whose class record is already used.

| Ship | IMO | Missing | Second source for |
|---|---|---|---|
| APL Barcelona | 9462043 | operator | – |
| APL Detroit | 9632208 | operator | – |
| APL Gwangyang | 9461879 | operator | – |
| APL Lion City | 9631967 | operator | – |
| APL Saipan | 9239850 | MMSI | operator |
| CMA CGM Abu Dhabi | 9802499 | yard no., builder | operator |
| CMA CGM Ambarli | 9436422 | builder | operator |
| CMA CGM Apollon | 9882516 | builder | operator |
| CMA CGM Big Sur | 9938169 | builder | operator |
| CMA CGM Cebu | 9362736 | builder | operator |
| CMA CGM Champs Elysees | 9839131 | builder | operator |
| CMA CGM Debussy | 9445576 | build date | operator |
| CMA CGM Diamond | 9405033 | yard no., builder | – |
| CMA CGM Francoise Sagan | 9356696 | yard no. | operator |
| CMA CGM Louga | 9745550 | builder | operator |
| CMA CGM Manaus | 9434917 | yard no. | – |
| CMA CGM Mendelssohn | 9449106 | MMSI, builder | operator |
| CMA CGM Montreal | 9363417 | builder | operator |
| CMA CGM Neva | 9745548 | builder | operator |
| CMA CGM Osaka | 9400291 | build date, yard no. | operator |
| CMA CGM Phoenix | 9597501 | tonnage, home port | operator |
| CMA CGM Pregolia | 9745500 | builder | operator |
| CMA CGM Rodolphe | 9729075 | builder | operator |
| CMA CGM Samson | 9436379 | builder | – |
| CMA CGM Spring | 9308027 | operator | – |
| CMA CGM Thalassa | 9356294 | operator | – |
| CMA CGM Tokyo | 9629380 | build date, beam | operator |
| CMA CGM Vila Do Conde | 9434929 | yard no. | – |
| CMA CGM Vitoria | 9434905 | yard no. | – |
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
| CMA CGM Chiwan | 9224312 | – | operator |
| CMA CGM Chopin | 9280603 | – | operator |
| CMA CGM Cobalt | 9996680 | – | operator |
| CMA CGM Congo | 9679892 | – | operator |
| Cma Cgm Dalila | 9450624 | – | operator |
| CMA CGM Davao | 9347293 | – | operator |
| CMA CGM Dolphin | 9322487 | – | operator |
| CMA CGM Endurance | 9951549 | – | operator |
| CMA CGM Fidelio | 9299642 | – | operator |
| CMA CGM Fort Bourbon | 9966752 | – | operator |
| CMA CGM Fort James | 9966764 | – | operator |
| CMA CGM Fuzhou | 9596313 | – | operator |
| CMA CGM Ganges | 9718117 | – | operator |
| CMA CGM Guarani | 9234135 | – | operator |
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
| CMA CGM Ningbo | 9295218 | – | operator |
| CMA CGM Nouadhibou | 9376892 | – | operator |
| CMA CGM Paranagua | 9246683 | – | operator |
| CMA CGM Pelleas | 9365788 | – | operator |
| CMA CGM Platinum | 9996707 | – | operator |
| CMA CGM San Antonio | 9294173 | – | operator |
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
| 9331165 | Q83632276 | CMA CGM Verdi | official name | Irenes Wave | CMA CGM Verdi |
| 9434929 | Q83632381 | CMA CGM Vila Do Conde | official name | Maersk Nijmegen | CMA CGM Vila Do Conde |
| 9434905 | Q83627197 | CMA CGM Vitoria | official name | Maersk Niagara | CMA CGM Vitoria |
| 9632014 | Q52380536 | APL Merlion | length | 368.5 | 397.6 |
| 9462017 | Q83638404 | APL Southampton | length | 349 | 347.05 |
| 9550307 | Q117026164 | CMA CGM Nacala | length | 171 | 171.99 |
| 9454400 | Q1593454 | CMA CGM Corte Real | beam | 52 | 51.2 |
| 9632038 | Q83490519 | APL Esplanade | draught | 15.5 | 15.764 |
| 9632026 | Q83490438 | APL Fullerton | draught | 15.5 | 16 |
| 9632014 | Q52380536 | APL Merlion | draught | 15.5 | 16 |
| 9601302 | Q83631877 | APL Paris | draught | 15.5 | 15.81 |
| 9631979 | Q29378806 | APL Raffles | draught | 15.5 | 16 |
| 9632002 | Q52380532 | APL Singapura | draught | 15.5 | 16 |
| 9462017 | Q83638404 | APL Southampton | draught | 14.5 | 15.81 |
| 9631993 | Q83489266 | APL Vanda | draught | 15.5 | 16 |
| 9365790 | Q5012847 | CMA CGM Butterfly | draught | 15 | 16.4 |
| 9299642 | Q2931717 | CMA CGM Fidelio | draught | 14.5 | 15 |
| 9365805 | Q83578120 | CMA CGM Ivanhoe | draught | 15 | 16.4 |
| 9471408 | Q52379498 | CMA CGM Nevada | draught | 15.5 | 16 |
| 9365788 | Q83601901 | CMA CGM Pelleas | draught | 15 | 16.4 |
| 9436379 | Q83638082 | CMA CGM Samson | draught | 14.65 | 14.95 |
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
| 9410753 | Q83638403 | CMA CGM Callisto | gross tonnage | 135000 | 131332 |
| 9356696 | Q52377431 | CMA CGM Francoise Sagan | gross tonnage | 76928 | 76826 |

## Not covered

CMA CGM runs about 700 ships, so this is not the whole fleet. Missing are many chartered ships, recent deliveries and ships that did not call in Europe in 2025. The chartered ships are a sensible next batch, from the charter lists above. Mont Ventoux (9129586) and Aknoul (8917883) are under CMA companies but carry other names, so they are left out.

### On ITU, with no Wikidata item

98 records found by neither IMO number nor name. They need a source for the operator before items are made.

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

## CMA CGM fleet pages to open

A ship's page gives its operator, flag, call sign, capacity, size, tonnage, builder and delivery date, as for Monte Cristo. The links follow the pattern of the Monte Cristo one. That is a guess for the others, and the fleet list does not have every ship, so some will not open. "New item" means Wikidata has no item yet.

### On the list you sent (12)

| Ship | IMO | Gets | Page |
|---|---|---|---|
| Aknoul | 8917883 | is it in the fleet | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/8917883/aknoul) |
| CMA CGM Atlantic | 1093468 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093468/cma-cgm-atlantic) |
| CMA CGM Austral | 1093494 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093494/cma-cgm-austral) |
| CMA CGM Cyrano | 1021087 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021087/cma-cgm-cyrano) |
| CMA CGM D'Artagnan | 1021075 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021075/cma-cgm-d-artagnan) |
| CMA CGM Indian | 1093470 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093470/cma-cgm-indian) |
| CMA CGM Lorenzaccio | 1021104 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021104/cma-cgm-lorenzaccio) |
| CMA CGM Notre Dame | 1028035 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1028035/cma-cgm-notre-dame) |
| CMA CGM Pacific | 1093482 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1093482/cma-cgm-pacific) |
| CMA CGM Pantheon | 1028047 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1028047/cma-cgm-pantheon) |
| CMA CGM Roi Arthur | 1021099 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/1021099/cma-cgm-roi-arthur) |
| Mont Ventoux | 9129586 | is it in the fleet | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9129586/mont-ventoux) |

### Other ships with no Wikidata item (89)

| Ship | IMO | Gets | Page |
|---|---|---|---|
| CMA CGM Adventure | 9951575 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9951575/cma-cgm-adventure) |
| CMA CGM Alceste | 9997036 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9997036/cma-cgm-alceste) |
| CMA CGM Alhambra | 9961336 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961336/cma-cgm-alhambra) |
| CMA CGM Almaviva | 9450648 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9450648/cma-cgm-almaviva) |
| CMA CGM Amazonia | 9938298 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938298/cma-cgm-amazonia) |
| CMA CGM Antigone | 9996989 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996989/cma-cgm-antigone) |
| CMA CGM Arctic | 9867841 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9867841/cma-cgm-arctic) |
| CMA CGM Baalbeck | 9977713 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9977713/cma-cgm-baalbeck) |
| CMA CGM Bahia | 9938248 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938248/cma-cgm-bahia) |
| CMA CGM Baikal | 9926207 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9926207/cma-cgm-baikal) |
| CMA CGM Bali | 9867827 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9867827/cma-cgm-bali) |
| CMA CGM Belem | 9938286 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938286/cma-cgm-belem) |
| CMA CGM Bellini | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-bellini) |
| CMA CGM Berenice | 9997024 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9997024/cma-cgm-berenice) |
| CMA CGM Berlioz | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-berlioz) |
| CMA CGM Better Ways | 9950557 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9950557/cma-cgm-better-ways) |
| CMA CGM Boldness | 9948243 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9948243/cma-cgm-boldness) |
| CMA CGM Buzios | 9938250 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938250/cma-cgm-buzios) |
| CMA CGM Byblos | 9977725 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9977725/cma-cgm-byblos) |
| CMA CGM Carmen | 9997000 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9997000/cma-cgm-carmen) |
| CMA CGM Chile | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-chile) |
| CMA CGM Copper | 9996771 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996771/cma-cgm-copper) |
| CMA CGM Daytona | 9976654 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9976654/cma-cgm-daytona) |
| CMA CGM Dignity | 9897779 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9897779/cma-cgm-dignity) |
| CMA CGM Dolomites | 9926221 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9926221/cma-cgm-dolomites) |
| CMA CGM Escurial | 9961374 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961374/cma-cgm-escurial) |
| CMA CGM Esmeralda | 9997012 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9997012/cma-cgm-esmeralda) |
| CMA CGM Estoril | 9964297 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9964297/cma-cgm-estoril) |
| CMA CGM Etosha | 9926219 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9926219/cma-cgm-etosha) |
| CMA CGM Excellence | 9948217 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9948217/cma-cgm-excellence) |
| CMA CGM Exemplarity | 9948229 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9948229/cma-cgm-exemplarity) |
| CMA CGM Fiordland | 9969106 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9969106/cma-cgm-fiordland) |
| CMA CGM Fort Diamant | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-fort-diamant) |
| CMA CGM Gold | 9996783 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996783/cma-cgm-gold) |
| CMA CGM Grand Palais | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-grand-palais) |
| CMA CGM Guarani | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-guarani) |
| CMA CGM Harmony | 9952828 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9952828/cma-cgm-harmony) |
| CMA CGM Hope | 9897755 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9897755/cma-cgm-hope) |
| CMA CGM Hydra | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-hydra) |
| CMA CGM Iguacu | 9859131 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9859131/cma-cgm-iguacu) |
| CMA CGM Imagination | 9948231 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9948231/cma-cgm-imagination) |
| CMA CGM Indianapolis | 9953717 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9953717/cma-cgm-indianapolis) |
| CMA CGM Integrity | 9897781 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9897781/cma-cgm-integrity) |
| CMA CGM J. Adams | 9780885 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9780885/cma-cgm-j-adams) |
| CMA CGM Jakarta | 9265574 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9265574/cma-cgm-jakarta) |
| CMA CGM Kauri | 9938391 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938391/cma-cgm-kauri) |
| CMA CGM Kruger | 9969091 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9969091/cma-cgm-kruger) |
| CMA CGM Laguna | 9938171 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938171/cma-cgm-laguna) |
| CMA CGM Le Mans | 9994125 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9994125/cma-cgm-le-mans) |
| CMA CGM Legacy | 9951537 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9951537/cma-cgm-legacy) |
| CMA CGM Liberty | 9897793 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9897793/cma-cgm-liberty) |
| CMA CGM Litani | 9705055 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9705055/cma-cgm-litani) |
| CMA CGM Lotus | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-lotus) |
| CMA CGM Masai Mara | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-masai-mara) |
| CMA CGM Mercantour | 9969089 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9969089/cma-cgm-mercantour) |
| CMA CGM Mercury | 9996719 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996719/cma-cgm-mercury) |
| CMA CGM Monaco | 9946075 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9946075/cma-cgm-monaco) |
| CMA CGM Monza | 9953808 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9953808/cma-cgm-monza) |
| CMA CGM Musca | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-musca) |
| CMA CGM Nantong | 9349629 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9349629/cma-cgm-nantong) |
| CMA CGM Osmium | 9996757 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996757/cma-cgm-osmium) |
| CMA CGM Ouvea | 9938406 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938406/cma-cgm-ouvea) |
| CMA CGM Palmyre | 9977737 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9977737/cma-cgm-palmyre) |
| CMA CGM Paraty | 9938262 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938262/cma-cgm-paraty) |
| CMA CGM Passion | 9951563 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9951563/cma-cgm-passion) |
| CMA CGM Patagonia | 9894961 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9894961/cma-cgm-patagonia) |
| CMA CGM Petra | 9977701 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9977701/cma-cgm-petra) |
| CMA CGM Phoenix | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-phoenix) |
| CMA CGM Pointe Du Piton | 9975234 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9975234/cma-cgm-pointe-du-piton) |
| CMA CGM Pointe Percee | 9975258 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9975258/cma-cgm-pointe-percee) |
| CMA CGM Pointe-Noire | 9975246 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9975246/cma-cgm-pointe-noire) |
| CMA CGM Pride | 9924429 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9924429/cma-cgm-pride) |
| CMA CGM Puerto Antioquia | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-puerto-antioquia) |
| CMA CGM Rhone | 9674543 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9674543/cma-cgm-rhone) |
| CMA CGM Sainte Anne | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-sainte-anne) |
| CMA CGM Santos | – | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/–/cma-cgm-santos) |
| CMA CGM Sao Paulo | 9938274 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9938274/cma-cgm-sao-paulo) |
| CMA CGM Scandola | 9859129 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9859129/cma-cgm-scandola) |
| CMA CGM Silver | 9996769 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996769/cma-cgm-silver) |
| CMA CGM Silverstone | 9953793 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9953793/cma-cgm-silverstone) |
| CMA CGM Symi | 9867839 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9867839/cma-cgm-symi) |
| CMA CGM Syracuse | 9977751 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9977751/cma-cgm-syracuse) |
| CMA CGM Taormina | 9977749 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9977749/cma-cgm-taormina) |
| CMA CGM Thorium | 9996745 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996745/cma-cgm-thorium) |
| CMA CGM Unity | 9897767 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9897767/cma-cgm-unity) |
| CMA CGM Visby | 9961324 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9961324/cma-cgm-visby) |
| CMA CGM Volga | 9705081 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9705081/cma-cgm-volga) |
| CMA CGM Wisdom | 9952830 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9952830/cma-cgm-wisdom) |
| CMA CGM Zingaro | 9926192 | new item | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9926192/cma-cgm-zingaro) |

### Other ships missing an operator (100)

| Ship | IMO | Gets | Page |
|---|---|---|---|
| APL Barcelona | 9462043 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9462043/apl-barcelona) |
| APL Detroit | 9632208 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9632208/apl-detroit) |
| APL Gwangyang | 9461879 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9461879/apl-gwangyang) |
| APL Lion City | 9631967 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9631967/apl-lion-city) |
| CMA CGM A. Lincoln | 9780859 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9780859/cma-cgm-a-lincoln) |
| CMA CGM Alcazar | 9335197 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9335197/cma-cgm-alcazar) |
| CMA CGM Alexandria | 9306483 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9306483/cma-cgm-alexandria) |
| CMA CGM Amber | 9350381 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9350381/cma-cgm-amber) |
| CMA CGM Amelia | 9724958 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9724958/cma-cgm-amelia) |
| CMA CGM Arica | 9395094 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9395094/cma-cgm-arica) |
| CMA CGM Aristote | 9360154 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9360154/cma-cgm-aristote) |
| CMA CGM Arkansas | 9722651 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9722651/cma-cgm-arkansas) |
| CMA CGM Asini | 9224518 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9224518/cma-cgm-asini) |
| CMA CGM Attila | 9433793 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9433793/cma-cgm-attila) |
| CMA CGM Bianca | 9436367 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9436367/cma-cgm-bianca) |
| CMA CGM Brazil | 9860245 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9860245/cma-cgm-brazil) |
| CMA CGM Caimep | 9431757 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9431757/cma-cgm-caimep) |
| CMA CGM Callao | 9395068 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9395068/cma-cgm-callao) |
| CMA CGM Canarias | 9331191 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9331191/cma-cgm-canarias) |
| CMA CGM Cassiopeia | 9410765 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410765/cma-cgm-cassiopeia) |
| CMA CGM Cleveland | 9526502 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9526502/cma-cgm-cleveland) |
| CMA CGM Coral | 9350393 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9350393/cma-cgm-coral) |
| CMA CGM Da Nang | 9357523 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9357523/cma-cgm-da-nang) |
| CMA CGM Dakar | 9448827 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9448827/cma-cgm-dakar) |
| CMA CGM Dutch Harbor | 9389409 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9389409/cma-cgm-dutch-harbor) |
| CMA CGM Eugenie | 9996991 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996991/cma-cgm-eugenie) |
| CMA CGM Figaro | 9450600 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9450600/cma-cgm-figaro) |
| CMA CGM Flora | 9389394 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9389394/cma-cgm-flora) |
| CMA CGM Florida | 9348704 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9348704/cma-cgm-florida) |
| CMA CGM Fort St Georges | 9261918 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9261918/cma-cgm-fort-st-georges) |
| CMA CGM Fort St Louis | 9261889 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9261889/cma-cgm-fort-st-louis) |
| CMA CGM Fuji | 9696084 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9696084/cma-cgm-fuji) |
| CMA CGM G. Washington | 9780847 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9780847/cma-cgm-g-washington) |
| CMA CGM George Sand | 9332884 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9332884/cma-cgm-george-sand) |
| Cma Cgm Georgia | 9351127 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9351127/cma-cgm-georgia) |
| CMA CGM Goal | 9626558 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9626558/cma-cgm-goal) |
| CMA CGM Guild | 9348467 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9348467/cma-cgm-guild) |
| CMA CGM Hong Kong | 9218686 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9218686/cma-cgm-hong-kong) |
| CMA CGM J. Madison | 9780897 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9780897/cma-cgm-j-madison) |
| CMA CGM Jacques Junior | 9722716 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9722716/cma-cgm-jacques-junior) |
| CMA CGM Jamaica | 9326770 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9326770/cma-cgm-jamaica) |
| CMA CGM Kinabalu | 9696072 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9696072/cma-cgm-kinabalu) |
| CMA CGM Kribi | 9694543 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9694543/cma-cgm-kribi) |
| CMA CGM Krypton | 9996733 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9996733/cma-cgm-krypton) |
| Cma Cgm La Scala | 9450612 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9450612/cma-cgm-la-scala) |
| CMA Cgm Lapis | 9386495 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9386495/cma-cgm-lapis) |
| CMA CGM Lekki | 9694555 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9694555/cma-cgm-lekki) |
| CMA CGM Leo | 9399208 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9399208/cma-cgm-leo) |
| CMA CGM Libra | 9399193 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9399193/cma-cgm-libra) |
| CMA CGM Lisbon | 9431800 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9431800/cma-cgm-lisbon) |
| CMA CGM Longoni | 9673654 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9673654/cma-cgm-longoni) |
| CMA CGM Lyra | 9410806 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9410806/cma-cgm-lyra) |
| CMA CGM Maupassant | 9409209 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9409209/cma-cgm-maupassant) |
| CMA CGM Medea | 9299800 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9299800/cma-cgm-medea) |
| CMA CGM Melisande | 9473028 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9473028/cma-cgm-melisande) |
| CMA CGM Mexico | 9839911 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839911/cma-cgm-mexico) |
| CMA CGM Mississippi | 9679907 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9679907/cma-cgm-mississippi) |
| CMA CGM Missouri | 9679919 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9679919/cma-cgm-missouri) |
| CMA CGM Moliere | 9401099 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9401099/cma-cgm-moliere) |
| CMA CGM Musset | 9406611 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9406611/cma-cgm-musset) |
| CMA CGM Nansha | 9538658 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9538658/cma-cgm-nansha) |
| CMA CGM Nerval | 9406623 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9406623/cma-cgm-nerval) |
| Cma Cgm New Jersey | 9351141 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9351141/cma-cgm-new-jersey) |
| CMA CGM Nile | 9732589 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9732589/cma-cgm-nile) |
| CMA CGM Norma | 9299812 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9299812/cma-cgm-norma) |
| CMA CGM Ohio | 9722687 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9722687/cma-cgm-ohio) |
| CMA CGM Orfeo | 9364992 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9364992/cma-cgm-orfeo) |
| CMA CGM Otello | 9299628 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9299628/cma-cgm-otello) |
| CMA CGM Panama | 9839923 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9839923/cma-cgm-panama) |
| CMA CGM Pemba | 9374442 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9374442/cma-cgm-pemba) |
| CMA CGM Platon | 9362437 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9362437/cma-cgm-platon) |
| CMA CGM Puccini | 9280627 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9280627/cma-cgm-puccini) |
| CMA CGM Quelimane | 9367839 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9367839/cma-cgm-quelimane) |
| CMA CGM Rabelais | 9406635 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9406635/cma-cgm-rabelais) |
| CMA CGM Rigoletto | 9299654 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9299654/cma-cgm-rigoletto) |
| CMA CGM Rio Grande | 9722699 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9722699/cma-cgm-rio-grande) |
| CMA CGM Rossini | 9280639 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9280639/cma-cgm-rossini) |
| CMA CGM Seattle | 9290098 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9290098/cma-cgm-seattle) |
| CMA CGM Shanghai | 9295220 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9295220/cma-cgm-shanghai) |
| CMA CGM Spring | 9308027 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9308027/cma-cgm-spring) |
| Cma Cgm Swordfish | 9331000 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9331000/cma-cgm-swordfish) |
| CMA CGM T Roosevelt | 9780873 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9780873/cma-cgm-t-roosevelt) |
| CMA CGM T. Jefferson | 9780861 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9780861/cma-cgm-t-jefferson) |
| CMA CGM Tancredi | 9436355 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9436355/cma-cgm-tancredi) |
| CMA CGM Tanger | 9259836 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9259836/cma-cgm-tanger) |
| CMA CGM Tanya | 9722704 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9722704/cma-cgm-tanya) |
| CMA CGM Tarpon | 9331012 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9331012/cma-cgm-tarpon) |
| CMA CGM Tenere | 9859117 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9859117/cma-cgm-tenere) |
| CMA CGM Thalassa | 9356294 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9356294/cma-cgm-thalassa) |
| CMA CGM Tigris | 9705067 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9705067/cma-cgm-tigris) |
| CMA CGM Tosca | 9299783 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9299783/cma-cgm-tosca) |
| CMA CGM Valencia | 9322358 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9322358/cma-cgm-valencia) |
| CMA CGM Vela | 9354923 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9354923/cma-cgm-vela) |
| CMA CGM Ventania | 9376907 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9376907/cma-cgm-ventania) |
| CMA CGM Veracruz | 9418377 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9418377/cma-cgm-veracruz) |
| CMA CGM Verdi | 9331165 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9331165/cma-cgm-verdi) |
| CMA CGM White Shark | 9317975 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9317975/cma-cgm-white-shark) |
| CMA CGM Xiamen | 9400069 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9400069/cma-cgm-xiamen) |
| Dalian No.2 C9200 6 | 9674567 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9674567/dalian-no-2-c9200-6) |
| Irenes Respect | 9294185 | operator | [open](https://www.cmacgm-group.com/en/group/at-a-glance/fleet/ships/9294185/irenes-respect) |
