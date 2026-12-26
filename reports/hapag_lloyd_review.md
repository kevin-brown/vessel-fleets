# Hapag-Lloyd fleet review (container line), 2026-12-26

Batches 91461, 91688 and 92298 ran and verified. `data/wikidata/hapag_lloyd.csv` has 279 ships: every ship on the company's fleet pages that has a known IMO number, and no others.

The company says it had 301 container ships on 30 September 2026. Its pages name 282.

## Next batch: `next_quickstatements.txt` (399 lines)

- Creates Humboldt Express (IMO 9938444) and Iquique Express (9938456).
- Adds Hapag-Lloyd as operator of Düsseldorf Express (9143556), with its new MMSI and owner.
- Adds DNV register particulars to DNV-classed ships that lacked them.
- Adds RINA register particulars (your screenshots and links) to Little Concert, Marti Link, Colombia Express, Costa Rica Express, Nicaragua Express, Panama Express and Czech, and replaces the old home ports of Marti Link and Czech.
- Adds Korean Register particulars (your screenshots) to Long Beach, Santa Marta and Puerto Limon Express, and replaces their old home ports. Long Beach Express cites the register's search page, as its own page address is not known.
- Adds ClassNK particulars (your screenshots) to 7 ships and Bureau Veritas particulars to 7, including Humboldt and Iquique Express. These cite each register's search page.
- Adds ABS Record particulars (your screenshots) to Acastos, Cat Lai Express, Green Bay, Irenes Rule and Irenes Wisdom, with dated reflaggings for Cat Lai Express (Singapore to Liberia, 23 August 2024) and Irenes Wisdom (Marshall Islands to Cyprus, 7 February 2026).
- Adds ABS Record particulars to Itajai, Montevideo, Rio de Janeiro and Buenos Aires Express, Little Emma and Little Grace, with Little Grace reflagged from Singapore to Liberia on 10 April 2025.
- Adds Equasis name and flag histories, gross tonnage, deadweight and build year to 9 ships (your screenshots). Flag changes recorded: Subic Bay Express (Singapore, Hong Kong, Singapore) and Quebec Express (Liberia, Germany, Bermuda). Former names added: Kota Layang, Kota Lambang, Longavi.

After it runs, the list should have 282 ships: every name on the fleet pages.

## Judgement calls

- **German flags on Equasis** that were replaced in the same month (Brisbane Express, Ulanga, Nordatlantic, Nordbaltic, Nordseraphina) are not added. ESL Singapore, replaced the same month as Brisbane Express was named, is an alias only.
- **Charter ships:** all 151 names are included, with IMO numbers taken from the certificate links.
- **Names:** where VesselFinder differs from the company page, VesselFinder wins: Alula is now Athens Express, Tayma is Zurich Express, Unayzah is Malmo Express, and Al Qibla is Al Qibla Express.
- **Flags** of ships without a DNV record come from VesselFinder.
- **FOS Express:** one Germany statement was removed and recreated with an end, keeping its reference.
- **Green Hope:** the ended Panama flag keeps its preferred rank, so plain queries will still return it. Ranks are unchanged.

## Questions

### Equasis (optional)

Name and flag history (https://www.equasis.org) would date the renames and reflaggings.

## Register data pulls

Class societies come from the IACS "Vessels in Class" file of 17 December 2026 (https://iacs.org.uk/membership/vessels-in-class), which covers all 282 ships. "Missing" means not yet on Wikidata. Each table is in priority order: most fields missing first, with builder, deadweight and gross tonnage ahead of beam.

**66 ships need a pull from a register other than DNV.** The IACS search links each society's register.

### Lloyd's Register (44)

| Ship | IMO | Missing |
|---|---|---|
| Brisbane Express | 1071977 | builder, length, beam |
| Nordatlantic | 1025526 | builder, length, beam |
| Nordbaltic | 1025538 | builder, length, beam |
| Nordseraphina | 1025552 | builder, length, beam |
| Subic Bay Express | 9439759 | builder, length, beam |
| Ulanga | 9690080 | builder, length, beam |
| Durande | 1025540 | builder, length, beam |
| Dammam Express | 9351036 | builder, beam |
| Quebec Express | 9294836 | beam |
| Al Manamah | 9349538 | DWT, beam |
| Al Qibla Express | 9525924 | DWT, beam |
| Al Riffa | 9525912 | DWT, beam |
| Al Safat | 9349497 | DWT, beam |
| Athens Express | 9525883 | DWT, beam |
| Cabinda Express | 9578347 | builder, beam |
| Colorado Express | 9349502 | DWT, beam |
| Delaware Express | 9349514 | DWT, beam |
| Jazan | 9349540 | DWT, beam |
| Jebel Ali | 9525936 | DWT, beam |
| Malmo Express | 9525871 | builder, beam |
| Missouri Express | 9349552 | DWT, beam |
| Mundra Express | 9408865 | DWT, beam |
| Tangier Express | 9525900 | builder, beam |
| Umm Salal | 9525857 | DWT, beam |
| Venetia | 9400203 | DWT, beam |
| Zurich Express | 9525895 | builder, beam |
| Cape Altius | 9848730 | DWT |
| Cape Corfu | 9857432 | DWT |
| Hudson Express | 9349564 | DWT |
| Ain Snan Express | 9525869 | beam |
| Amalthea | 9397913 | beam |
| Chacabuco | 9295957 | beam |
| Copiapo | 9687526 | beam |
| ESL Khor Fakkan | 9406738 | beam |
| Kalahari Express | 9400095 | beam |
| Kartika | 9353254 | beam |
| Le Havre Express | 9332872 | beam |
| Lori | 9631125 | beam |
| Maipo | 9400083 | beam |
| Matadi Express | 9405112 | beam |
| Mehuin | 9400100 | beam |
| Ontario Express | 9290816 | beam |
| Potomac Express | 9349526 | beam |
| Tema Express | 9238765 | beam |

### ABS (21)

| Ship | IMO | Missing |
|---|---|---|
| Velika | 9243162 | GT, DWT, beam |
| AS Cypria | 9315812 | DWT, beam |
| Antibes Express | 9243186 | DWT, beam |
| Cali | 9631101 | DWT, beam |
| Cape Town Express | 9301811 | DWT, beam |
| Cusco Express | 9267651 | DWT, beam |
| Hazira Express | 9301809 | DWT, beam |
| Little Athina | 9980368 | DWT, beam |
| Mirador Express | 9243174 | DWT, beam |
| Rio Grande Express | 9301823 | builder, beam |
| Seaspan Rio de Janeiro | 9301847 | DWT, beam |
| Stadt Dresden | 9320049 | DWT, beam |
| TSS Amber | 9241918 | DWT, beam |
| W Klaipeda | 9211482 | DWT, beam |
| W Kyrenia | 9211494 | DWT, beam |
| Sao Paulo Express | 9786736 | DWT |
| Matilde A | 9292448 | beam |
| Salvador Express | 9793894 | beam |
| Santa Catarina Express | 9793911 | beam |
| TW Poorna | 9391672 | beam |
| W Kampala | 9215311 | beam |

### Bureau Veritas (1)

| Ship | IMO | Missing |
|---|---|---|
| Chennai Express | 9306158 | DWT, beam |

### DNV

The DNV data is in the next batch. Still unfilled:

- Douala Express (9403463): builder and beam. No record was returned.
- Builder, where the yard has no clear Wikidata match or DNV names none: Ipios (CSC Jiangdong Shipyard), Arica Express (Shanghai Jiangnan Changxing Heavy Industry Co., Ltd.), Mombasa Express (Shanghai Jiangnan Changxing Heavy Industry Co., Ltd.), Dachan Bay Express (Shanghai Shipyard Co., Ltd.), Jakarta Express (no yard given), Merkur Fjord (Shanghai Shipyard Co., Ltd.).

## Gaps

- **Little Grace** (9555228): ABS history suggests an earlier name, A Goryu, but the entry is undated beyond 2015 and EU MRV has no record, so it is not added.
- **Cat Lai Express** (9555230): registered gross tonnage was hidden in the ABS screenshot.

- **Chennai Express** (9306158): IACS lists it as Bureau Veritas class, but you found no Bureau Veritas record.
- **Humboldt Express deadweight:** the batch keeps the company page's 140,994 t; Bureau Veritas has 139,550 t.

- **RINA draughts are not used:** several look wrong (24.8 m for Czech). Marti Link has no builder, as RINA calls the yard unknown.

- **The fleet pages name 282 of the 301 ships.**
- **The fleet pages lag renames.** They still show Al Dahna, Al Nefud, Al Murabba, Linah, Afif and Tihama.
- **Espirito Santo Express** (9793923): IACS shows its ABS class as suspended because of a casualty. Its operator statement is unchanged.
- **Container capacity and operator start dates** are not filled.
- **Two ships have no MMSI:** Matadi Express and Yokohama Express.
- **Old date problems on Wikidata**, not from these batches: two start dates on a former name of ESL Mundra (Q52349107) and API Bhum (Q52354676), and a former builder name on Prague Express (Q52379241) that ends before it starts.
