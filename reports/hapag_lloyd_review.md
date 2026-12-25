# Hapag-Lloyd fleet review (container line), 2026-12-25

The company reported [301 ships at end-2025](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_Investor_Report_FY_2025.pdf) (135 owned, 166 chartered). The CSV had 22 before this batch.

## Batch 91461 (run and verified: 809 of 809 lines on Wikidata)

Covers 97 ships: those Hapag-Lloyd manages or owns, plus the ones already in the CSV. It creates 7 new items and adds or updates operator, owner, names, flags, DNV vessel ID, call sign, port of registry, builder, yard number, tonnage and dimensions.

Every statement has a reference (DNV Vessel Register, US Coast Guard PSIX or EU MRV). Labels, aliases and descriptions cannot carry one.

## Judgement calls

- **Operator** is inferred from Hapag-Lloyd being the manager (MRV) or owner (DNV), not from a commercial fleet list.
- **Owner** is added only where DNV names Hapag-Lloyd or a subsidiary; leasing companies are left out.
- **Renames and reflaggings** end the old statement with an unknown end date, because no source gives the date.
- **Names** follow DNV where it has a full record. It is newer than MRV: Al Nefud is now Bonn Express, Al Murabba is Koper Express.
- **Existing values are not overwritten.** Properties an item already has are left alone, apart from names and flags.
- **DNV build date** is used for inception (P571).

## Questions

### 1. Hapag-Lloyd's fleet list

Open https://www.hapag-lloyd.com in your browser, find the vessel fleet list (owned and chartered), and save or paste it here with names and IMO numbers. This settles most of the held and unidentified ships.

### 2. Equasis (optional): dates

The batch records renames and reflaggings without dates. A screenshot of the name and flag history (https://www.equasis.org) would let me add them. Start with:

| IMO | Ship |
|---|---|
| 9461051 | Dortmund Express (was Hamburg Express) |
| 9229855 | Kiel Express (was Berlin Express) |
| 9708813 | Bonn Express (was Al Nefud) |
| 9332858 | Suape Express (was Rotterdam) |
| 9732345 | Milan Express (was Afif) |

## Renames (17)

- Thuringia Express → Tema Express (9238765)
- Al Nefud → Bonn Express (9708813)
- Rotterdam → Suape Express (9332858)
- Morobe Chief → San Vicente Express (9766047)
- Sag Good Timing → Douala Express (9403463)
- Afif → Milan Express (9732345)
- Indian Express → Matadi Express (9405112)
- Linah → Warsaw Express (9708801)
- RHL Constantia → Arica Express (9495765)
- RHL Concordia → Jakarta Express (9539688)
- RHL Calliditas → Mombasa Express (9495777)
- Berlin Express → Kiel Express (9229855)
- Al Murabba → Koper Express (9708837)
- Tihama → Aalborg Express (9736107)
- Hamburg Express → Dortmund Express (9461051)
- Al Dahna → Al Dahna Express (9708825)
- Al Nasriyah → Rijeka Express (9708849)

## Existing values that look wrong (not changed)

More than 5% from the register. 9543093 has what looks like container capacity as deadweight; 9501356 has net tonnage as gross tonnage.

| IMO | Item | Property | Wikidata | Register |
|---|---|---|---|---|
| 9543093 | Q137856497 | P4519 | 23664 | 229348 |
| 9229843 | Q52350799 | P2262 | 14.52 | 16.399 |
| 9732345 | Q84254557 | P4519 | 149360 | 157375 |
| 9732307 | Q84254551 | P4519 | 149360 | 157375 |
| 9732333 | Q84254554 | P4519 | 149360 | 157375 |
| 9501356 | Q22293753 | P1093 | 60481 | 143262 |

## Not filled or not done

- **MMSI and container capacity:** none of the sources used gives them.
- **Some builders:** yards without a confirmed Wikidata item are left out.
- **Chartered ships trading under other names** are not identified.
- **63 "Express" ships** where neither management nor ownership points to Hapag-Lloyd (list below).
- **Rio Barrow, Cautin, Cochrane** are in the CSV but not in MRV 2025. Nothing shows they left.
- hapag-lloyd.com refuses automated requests (HTTP 403), so its fleet list was not read.

## Held ships (IMO)

Algeciras Express 9227015, Cma Cgm Gulf Express 9239874, Antibes Express 9243186, Ontario Express 9290816, Quebec Express 9294836, Rio Grande Express 9301823, Chiquita Express 9304758, Chennai Express 9306158, Samskip Express 9323479, Atlantic Express 9330850, Canarias Express 9331191, Andalucia Express 9331206, Fos Express 9348699, Colorado Express 9349502, Delaware Express 9349514, Missouri Express 9349552, Kalahari Express 9400095, Nhava Sheva Express 9406738, Altamira Express 9407146, Mundra Express 9408865, Caucedo Express 9434931, Puerto Limon Express 9434943, Santa Marta Express 9446104, Rome Express 9447861, Manzanillo Express 9520039, Itajai Express 9520053, Livorno Express 9610157, Detroit Express 9610169, Mediterranean Express 9622019, Genoa Express 9626041, Barcelona Express 9626053, Yokohama Express 9630418, Colombia Express 9635664, Nicaragua Express 9635676, Panama Express 9641223, Los Angeles Express 9665633, Charleston Express 9665645, Houston Express 9667150, Atlanta Express 9667162, Mexico Express 9686900, Jamaica Express 9686912, Bremerhaven Express 9723253, Istanbul Express 9723277, Mersin Express 9740653, Izmit Express 9740665, Gemlik Express 9751107, Vung Tau Express 9767998, Laem Chabang Express 9768007, Haiphong Express 9778129, Buenaventura Express 9932488, Paris Express 9447902, Ain Snan Express 9525869, Alula Express 9525883, Tayma Express 9525895, Al Qibla Express 9525924, Xiamen Express 9630420, Norfolk Express 9665592, Baltimore Express 9665621, Vancouver Express 9667186, Nansha Express 9778131, Parana Express 9793909, Santa Catarina Express 9793911, Aliaga Express 9751092
