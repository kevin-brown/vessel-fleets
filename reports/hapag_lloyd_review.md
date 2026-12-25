# Hapag-Lloyd fleet review (container line), 2026-12-25

`data/wikidata/hapag_lloyd.csv` now has 97 ships (22 before batch 91461). The company reported [301 ships at end-2025](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_Investor_Report_FY_2025.pdf) (135 owned, 166 chartered).

Batch 91461 ran and verified (809 of 809 lines).

## Follow-up batch: `next_quickstatements.txt` (175 lines)

- Replaces call signs and ports of registry left over from before a reflagging.
- Ends 19 MMSI numbers whose country prefix does not match the current flag.
- Adds register values for tonnage and deadweight that differ by more than 1%, and removes one unsourced deadweight that was a container count.
- Moves 11 labels in Hindi, German, Norwegian and Papiamento off old names.
- Adds Germany as the flag of Buenos Aires Express.

## Judgement calls

- **Ended MMSIs** are an inference from the prefix and the DNV flag. No source states the ship lost the number.
- **Call signs and ports** end with an unknown date.
- **Buenos Aires Express:** MRV 2025 (Hamburg) supports Germany. An undated Coast Guard record says Marshall Islands.
- **Old measurements** with a reference are kept. The spider picks the newer source.
- **Operator** is inferred from Hapag-Lloyd managing or owning the ship.

## Questions

### 1. Hapag-Lloyd's fleet list

Open https://www.hapag-lloyd.com in your browser, find the vessel fleet list (owned and chartered), and save or paste it here with IMO numbers.

### 2. Equasis (optional): dates and MMSI

Name and flag history (https://www.equasis.org) would date the renames and reflaggings. Start with 9461051, 9229855, 9708813, 9332858, 9732345.

## Gaps left after this batch

- **MMSI: 80 of 97 ships have none.** No source used here gives it. An ITU ship station search by call sign would: https://www.itu.int/mmsapp/shipstation/list
- **MMSIs ended by this batch:** Barzan 9708851 (229930000), London Express 9143568 (211262630), Tokyo Express 9193290 (211327410), Kiel Express 9229855 (211387390), Toronto Express 9253727 (235666000), Montreal Express 9253741 (235707000), Prague Express 9450399 (218361000), Vienna Express 9450416 (218355000), Frankfurt Express 9450442 (218364000), Dortmund Express 9461051 (218774000), Shanghai Express 9501368 (218427000), Essen Express 9501370 (218474000), Salahuddin 9708796 (538005840), Bonn Express 9708813 (229926000), Al Dahna Express 9708825 (229927000), Rijeka Express 9708849 (538005842), Al Muraykh 9708863 (229928000), Al Jmeliyah 9732357 (538005848), Sofia Express 9450404 (218366000).
- **No flag:** Rio Barrow 9216999. The only record is a Coast Guard one last certified in 2018.
- **No build year:** Rio de Janeiro Express 9508902, Montevideo Express 9520041, Buenos Aires Express 9932476.
- **No gross tonnage or length:** Rio de Janeiro Express 9508902, Montevideo Express 9520041, Buenos Aires Express 9932476.
- **No deadweight:** Hudson Express 9349564, Rio de Janeiro Express 9508902, Montevideo Express 9520041, Singapore Express 9543093, Buenos Aires Express 9932476.
- **Container capacity:** not filled for any ship.
- **Start dates:** no operator statement has one.
- **Draught and beam** differ slightly from DNV on some ships. These may be different measures, so they are unchanged.
- **Prague Express** has an old builder name that ends (2009) before it starts (2010).
- **Chartered ships under other names** are not identified.
- **Rio Barrow, Cautin, Cochrane** are not in MRV 2025. Nothing shows they left.

## Held ships (IMO)

Algeciras Express 9227015, Cma Cgm Gulf Express 9239874, Antibes Express 9243186, Ontario Express 9290816, Quebec Express 9294836, Rio Grande Express 9301823, Chiquita Express 9304758, Chennai Express 9306158, Samskip Express 9323479, Atlantic Express 9330850, Canarias Express 9331191, Andalucia Express 9331206, Fos Express 9348699, Colorado Express 9349502, Delaware Express 9349514, Missouri Express 9349552, Kalahari Express 9400095, Nhava Sheva Express 9406738, Altamira Express 9407146, Mundra Express 9408865, Caucedo Express 9434931, Puerto Limon Express 9434943, Santa Marta Express 9446104, Rome Express 9447861, Manzanillo Express 9520039, Itajai Express 9520053, Livorno Express 9610157, Detroit Express 9610169, Mediterranean Express 9622019, Genoa Express 9626041, Barcelona Express 9626053, Yokohama Express 9630418, Colombia Express 9635664, Nicaragua Express 9635676, Panama Express 9641223, Los Angeles Express 9665633, Charleston Express 9665645, Houston Express 9667150, Atlanta Express 9667162, Mexico Express 9686900, Jamaica Express 9686912, Bremerhaven Express 9723253, Istanbul Express 9723277, Mersin Express 9740653, Izmit Express 9740665, Gemlik Express 9751107, Vung Tau Express 9767998, Laem Chabang Express 9768007, Haiphong Express 9778129, Buenaventura Express 9932488, Paris Express 9447902, Ain Snan Express 9525869, Alula Express 9525883, Tayma Express 9525895, Al Qibla Express 9525924, Xiamen Express 9630420, Norfolk Express 9665592, Baltimore Express 9665621, Vancouver Express 9667186, Nansha Express 9778131, Parana Express 9793909, Santa Catarina Express 9793911, Aliaga Express 9751092
