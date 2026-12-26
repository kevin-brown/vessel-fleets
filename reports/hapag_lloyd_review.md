# Hapag-Lloyd fleet review (container line), 2026-12-26

Batches 91461, 91688 and 92298 ran and verified. `data/wikidata/hapag_lloyd.csv` has 279 ships: every ship on the company's fleet pages that has a known IMO number, and no others.

The company says it had 301 container ships on 30 September 2026. Its pages name 282.

## Next batch: `next_quickstatements.txt` (41 lines)

- Creates Humboldt Express (IMO 9938444) and Iquique Express (9938456).
- Adds Hapag-Lloyd as operator of Düsseldorf Express (9143556), with its new MMSI, owner and register particulars.

Sources are the three company vessel pages (your screenshots), VesselFinder and DNV. After it runs, the list should have 282 ships: every name on the fleet pages.

## Judgement calls

- **Charter ships:** all 151 names are included, with IMO numbers taken from the certificate links.
- **Names:** where VesselFinder differs from the company page, VesselFinder wins: Alula is now Athens Express, Tayma is Zurich Express, Unayzah is Malmo Express, and Al Qibla is Al Qibla Express.
- **Flags** of ships without a DNV record come from VesselFinder.
- **FOS Express:** one Germany statement was removed and recreated with an end, keeping its reference.
- **Green Hope:** the ended Panama flag keeps its preferred rank, so plain queries will still return it. Ranks are unchanged.

## Questions

### Equasis (optional)

Name and flag history (https://www.equasis.org) would date the renames and reflaggings.

## Gaps

- **The fleet pages name 282 of the 301 ships.**
- **The fleet pages lag renames.** They still show Al Dahna, Al Nefud, Al Murabba, Linah, Afif and Tihama.
- **Most added ships have no full DNV record**, so no builder or dimensions.
- **Container capacity and operator start dates** are not filled.
- **Two ships have no MMSI:** Matadi Express and Yokohama Express.
- **Old date problems on Wikidata**, not from these batches: two start dates on a former name of ESL Mundra (Q52349107) and API Bhum (Q52354676), and a former builder name on Prague Express (Q52379241) that ends before it starts.
