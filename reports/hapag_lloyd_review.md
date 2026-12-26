# Hapag-Lloyd fleet review (container line), 2026-12-26

Batches 91461, 91688 and 92298 ran and verified. `data/wikidata/hapag_lloyd.csv` has 279 ships: every ship on the company's fleet pages that has a known IMO number, and no others.

The company says it had 301 container ships on 30 September 2026. Its pages name 282.

## Judgement calls

- **Charter ships:** all 151 names are included, with IMO numbers taken from the certificate links.
- **Names:** where VesselFinder differs from the company page, VesselFinder wins: Alula is now Athens Express, Tayma is Zurich Express, Unayzah is Malmo Express, and Al Qibla is Al Qibla Express.
- **Flags** of ships without a DNV record come from VesselFinder.
- **FOS Express:** one Germany statement was removed and recreated with an end, keeping its reference.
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
- **Two ships have no MMSI:** Matadi Express and Yokohama Express.
- **Old date problems on Wikidata**, not from these batches: two start dates on a former name of ESL Mundra (Q52349107) and API Bhum (Q52354676), and a former builder name on Prague Express (Q52379241) that ends before it starts.
