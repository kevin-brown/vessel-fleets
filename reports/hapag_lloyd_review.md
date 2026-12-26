# Hapag-Lloyd fleet review (container line), 2026-12-25

Batches 91461 and 91688 ran and verified. `data/wikidata/hapag_lloyd.csv` has 97 ships.

The company's fleet pages (as of 30 September 2026) say 301 container ships. The names on them: 131 on its own list and 151 with charter certificates.

## Next batch: `next_quickstatements.txt` (1,954 lines)

This replaces the 1,156-line file, which had not run.

- Adds Hapag-Lloyd as operator to 183 more ships from the fleet pages, creating 25 items.
- Adds the company page as a source to the operator statement of the ships already listed.
- Fills in names, flags, MMSI, call signs, owner and register particulars for the added ships.
- Ends other current operators on 26 chartered ships: Peter Döhle, ARKAS, Anglo-Eastern, Wilhelmsen Ahrenkiel, Maersk, CPO and others.
- Ends Hapag-Lloyd's operator statement on Tonsberg (not on either list, and renamed).

After it runs, the list should have about 279 ships.

## Judgement calls

- **Charter ships:** all 151 names are included, with IMO numbers taken from the certificate links.
- **Names:** where VesselFinder differs from the company page, VesselFinder wins: Alula is now Athens Express, Tayma is Zurich Express, Unayzah is Malmo Express, and Al Qibla is Al Qibla Express.
- **Flags** of ships without a DNV record come from VesselFinder.
- **FOS Express:** one Germany statement is removed and recreated with an end, keeping its reference.
- **Green Hope:** the ended Panama flag keeps its preferred rank, so plain queries will still return it. Ranks are unchanged.

## Questions

### 1. Three own ships with no IMO number

Humboldt Express, Iquique Express and Düsseldorf Express. Open each ship's page from https://www.hapag-lloyd.com/en/services-information/cargo-fleet/vessels/vessel.html and paste the IMO number.

### 2. Equasis (optional)

Name and flag history (https://www.equasis.org) would date the renames and reflaggings.

## Gaps

- **The fleet pages name 282 of the 301 ships.**
- **The fleet pages lag renames.** They still show Al Dahna, Al Nefud, Al Murabba, Linah, Afif and Tihama.
- **Most added ships have no full DNV record**, so no builder or dimensions.
- **Container capacity and operator start dates** are not filled.
