# Hapag-Lloyd fleet review (container line), 2026-12-25

Batches 91461 and 91688 ran and verified. `data/wikidata/hapag_lloyd.csv` has 97 ships.

The company's fleet pages (as of 30 September 2026) say 301 container ships. The names on them: 131 on its own list and 151 with charter certificates.

## Next batch: `next_quickstatements.txt` (1156 lines)

- Adds Hapag-Lloyd as operator to 95 more ships from the fleet pages, creating 6 items.
- Adds the company page as a source to the operator statement of the ships already listed.
- Fills in names, flags, MMSI, call signs, owner and register particulars for the added ships.
- Ends other current operators on 11 chartered ships, and ends Hapag-Lloyd's on Tonsberg (not on either list, and renamed).

After it runs, the list should have about 191 ships.

## Judgement calls

- **Names:** where VesselFinder differs from the company page, VesselFinder wins: Alula is now Athens Express, Tayma is Zurich Express, Unayzah is Malmo Express, and Al Qibla is Al Qibla Express.
- **IMO numbers** were matched by name through EU MRV, DNV, Wikidata and the Coast Guard, then checked against VesselFinder.
- **Charter ships:** only those with "Express" names are included.
- **Flags** of ships without a DNV record come from VesselFinder.
- **FOS Express:** one Germany statement is removed and recreated with an end, keeping its reference.

## Questions

### 1. Charter certificate links

On https://www.hapag-lloyd.com/en/services-information/cargo-fleet/vessels/charter-vessels.html, open the browser console and run this, then paste the result here. Each link holds the IMO number.

```
copy([...document.querySelectorAll('a[href*="vessel_certificates"]')].map(a=>a.href).join('\n'))
```

### 2. Three own ships with no IMO number

Humboldt Express, Iquique Express and Düsseldorf Express. Open each ship's page from the fleet list and paste the IMO number.

### 3. Equasis (optional)

Name and flag history (https://www.equasis.org) would date the renames and reflaggings.

## Gaps

- **68 charter ships held** until question 1 (likely IMO in brackets): Acastos (9973004), Amalthea (9397913), Api Bhum (9292149), As Carelia (9309409), As Claudia (9330549), As Cypria (9315812), As Penelope (9294537), Cali (9631101), Cape Altius (9848730), Cape Bruno (9950076), Cape Byron (9950090), Cape Corfu (9857432), Cape Pioneer (9719874), Cape Sable (9950131), Cape Scott (9950117), Cape Skagen (9969857), Cape Spencer (9950129), Czech (9723241), Dimitra C (9250995), Durande (1025540), Elbmaster (1127582), Elbmoon (9359258), Elbocean (9387425), Esl Khor Fakkan (9406738), Esl Mundra (9200706), Euphrates (9694567), Express Argentina (9443011), Gh Foehn (9377559), Green Bay (9983437), Green Hope (9629160), Ionikos (9397614), Ipios (9359117), Irenes Remedy (9315850), Irenes Reward (9964168), Irenes Rule (9953561), Irenes Wisdom (9953391), Little Athina (9980368), Little Emma (9980356), Lori (9631125), Maliakos (9464247), Matilde A (9292448), Merkur Fjord (9620607), Navios Constellation (9408877), Navios Unison (9408853), Nordia (9423035), Osaka (9670834), Page (9215660), Santa Vanessa (9295361), Santa Viola (9295373), Seaspan Amazon (9630391), Seaspan Emissary (9407158), Seaspan Empire (9407160), Seaspan Ganges (9630365), Seaspan Lumaco (9443487), Seaspan Thames (9630377), Seaspan Yangtze (9630389), Seaspan Zambezi (9630406), Spectrum N (9429314), Spica J (9355460), Stadt Dresden (9320049), Stephanie C (9694531), Venetia (9400203), W Kampala (9215311), W Klaipeda (9211482), W Kyrenia (9211494), Wide India (9698252), Wide Juliet (9698264), Wieland (9654464).
- **23 names with no IMO number:** Cape Town Express, Cusco Express, Dammam Express, Düsseldorf Express, Espirito Santo Express, Humboldt Express, Iquique Express, Kartika, Little Concert, Little Grace, Marti Link, Nordatlantic, Nordbaltic, Nordseraphina, Salvador Express, Sao Paulo Express, Savannah, Seaspan Rio De Janeiro, Subic Bay Express, Tss Amber, Tw Poorna, Ulanga, Velika.
- **The fleet pages lag renames.** They still show Al Dahna, Al Nefud, Al Murabba, Linah, Afif and Tihama.
- **Added ships without a full DNV record**, so without builder or dimensions: Ain Snan Express 9525869, Alula 9525883, Al Qibla 9525924, Al Riffa 9525912, Jebel Ali 9525936, Tayma 9525895, Tangier Express 9525900, Umm Salal 9525857, Unayzah 9525871, Maipo 9400083, Mehuin 9400100, Kalahari Express 9400095, Al Manamah 9349538, Al Safat 9349497, Jazan 9349540, Missouri Express 9349552, Delaware Express 9349514, Colorado Express 9349502, Quebec Express 9294836, Ontario Express 9290816, Chacabuco 9295957, Cabinda Express 9578347, Algeciras Express 9227015, Antibes Express 9243186, Brisbane Express 1071977, Buenaventura Express 9932488, Cat Lai Express 9555230, Chennai Express 9306158, Colombia Express 9635664, Costa Rica Express 9641235, Fos Express 9348699, Hazira Express 9301809, Itajai Express 9520053, Long Beach Express 9348675, Manzanillo Express 9520039, Mirador Express 9243174, Mundra Express 9408865, Nicaragua Express 9635676, Panama Express 9641223, Parana Express 9793909, Port Kelang Express 9294874, Puerto Limon Express 9434943, Rio Grande Express 9301823, Santa Catarina Express 9793911, Santa Marta Express 9446104, Seattle Express 9348687.
- **Container capacity and operator start dates** are not filled.
