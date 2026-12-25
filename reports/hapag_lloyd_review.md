# Hapag-Lloyd fleet review (container line), 2026-12-25

The company reported [301 ships at end-2025](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_Investor_Report_FY_2025.pdf) (135 owned, 166 chartered). The CSV has 22.

## The batch: `next_quickstatements.txt`

Covers ships that EU MRV 2025 lists under Hapag-Lloyd AG or HL Crewmanagement.

- Adds Hapag-Lloyd as operator to 57 existing items.
- Creates 7 ships: Rio de Janeiro, Montevideo, Damietta, Gdansk, Rotterdam, Genova and Wilhelmshaven Express.
- Adds a flag (Germany) to 6 existing items that had none.
- Fixes 8 "IMO 9..." labels and adds missing official names.

The CSV should reach about 86 ships after a spider run.

## Judgement calls

- **Operator from the manager.** MRV names the company responsible for the ship, not the commercial operator. I accepted it only for Hapag-Lloyd's own management companies.
- **No start dates** on operator or flag statements: MRV does not give them.
- **Flags** rest on the 2025 port of registry.

## Not done

- **30 flags** where the sources differ from Wikidata or each other, or where a change has no date. 12 Express ships show Germany on Wikidata but Monrovia in MRV 2025. Many former UASC ships show Marshall Islands or Malta.
- **11 renames** (10 labels, 1 official name), which need dates. Until then the CSV shows the old names.
- **80 other "Express" ships** managed by third parties. A name alone does not show a current charter. Six are already in the CSV.
- **Chartered ships trading under other names** are not identified at all.
- **Rio Barrow, Cautin, Cochrane** are in the CSV but not in MRV 2025. USCG shows each under the same name and Liberian flag; nothing shows they left.
- hapag-lloyd.com refuses automated requests (HTTP 403), so I could not read its fleet list. The investor report figures come from a search result.

## The 80 held ships (IMO)

Ain Snan Express 9525869, Al Qibla Express 9525924, Algeciras Express 9227015, Aliaga Express 9751092, Altamira Express 9407146, Alula Express 9525883, Andalucia Express 9331206, Antibes Express 9243186, Atlanta Express 9667162, Atlantic Express 9330850, Baltimore Express 9665621, Barcelona Express 9626053, Bremerhaven Express 9723253, Buenaventura Express 9932488, Canarias Express 9331191, Caucedo Express 9434931, Charleston Express 9665645, Chennai Express 9306158, Chiquita Express 9304758, Cma Cgm Gulf Express 9239874, Colombia Express 9635664, Colorado Express 9349502, Delaware Express 9349514, Detroit Express 9610169, Dublin Express 9232577, Fos Express 9348699, Gemlik Express 9751107, Genoa Express 9626041, Glasgow Express 9232589, Haiphong Express 9778129, Houston Express 9667150, Hudson Express 9349564, Istanbul Express 9723277, Itajai Express 9520053, Izmit Express 9740665, Jamaica Express 9686912, Kalahari Express 9400095, Kiel Express 9229855, Kobe Express 9143544, Laem Chabang Express 9768007, Liverpool Express 9232565, Livorno Express 9610157, London Express 9143568, Los Angeles Express 9665633, Manzanillo Express 9520039, Mediterranean Express 9622019, Mersin Express 9740653, Mexico Express 9686900, Missouri Express 9349552, Montreal Express 9253741, Mundra Express 9408865, Nansha Express 9778131, Nhava Sheva Express 9406738, Nicaragua Express 9635676, Ningbo Express 9229843, Norfolk Express 9665592, Oakland Express 9667174, Ontario Express 9290816, Panama Express 9641223, Parana Express 9793909, Paris Express 9447902, Potomac Express 9349526, Puerto Limon Express 9434943, Quebec Express 9294836, Rio Grande Express 9301823, Rome Express 9447861, Samskip Express 9323479, Santa Catarina Express 9793911, Santa Marta Express 9446104, Savannah Express 9665607, Seoul Express 9193305, Tayma Express 9525895, Tokyo Express 9193290, Toronto Express 9253727, Valencia Express 9108130, Vancouver Express 9667186, Vung Tau Express 9767998, Xiamen Express 9630420, Yantian Express 9229831, Yokohama Express 9630418
