# Yang Ming fleet review, 25 December 2026

## Before
The CSV has 2 ships. Yang Ming's fleet page ("Yang Ming Operation Vessels") lists 104.

## The batch (next_quickstatements.txt, 975 lines)
- 102 ships get Yang Ming as operator, 2 of which already had it. 21 of them are new items.
- Gaps in ship details are filled. Nothing an item already states is added again or overwritten.
- Anbien Bay (was Putnam), Argus (was NYK Argus) and ONE Theseus (was NYK Theseus) are renamed, with the old names kept as aliases.

Run it once. Afterwards the CSV should hold 102 ships.

## Sources
Every property statement has a reference: Yang Ming's fleet page, EU MRV, the Seaspan and Costamare fleet lists, the DNV Vessel Register, the ITU ship station database and US Coast Guard PSIX. Labels, descriptions and aliases cannot carry references on Wikidata.

## Coverage after the batch (of 102 ships)
| Field | Ships | Field | Ships |
|---|---|---|---|
| Call sign | 102 | Gross tonnage | 93 |
| Deadweight | 101 | Port of registry | 92 |
| Capacity (TEU) | 101 | MMSI | 73 |
| Build date | 101 | Builder | 61 |
| Length | 96 | Width | 56 |
| Yard number | 42 | Owner | 20 |

Why some are missing:
- DNV covers 66 of the 104 ships on the page, so builder, width and yard number are thin. Other class societies were not searched.
- MMSI is added only where the ITU record has the ship's current call sign. The ITU site refused 9 lookups.
- Owner is added only for Seaspan and Costamare ships. Registered single-ship companies are left out.

## Judgement calls
- The fleet page was supplied as pasted text. Its reference URL is https://www.yangming.com/service/service_network/fleet_information.aspx. If you copied it from a different address, change that URL in the batch before running it.
- Operator statements have no start date: the sources give none.
- Putnam's official name is ended with an unknown date. The fleet page shows only the new name.
- Cape Felton keeps its Columbia Shipmanagement operator statement alongside Yang Ming. Columbia looks like the ship manager, but I did not end it without a source.

## Left out
- ACACIA (9078464): on the fleet page, but VesselFinder shows it as JI YU under Sierra Leone.
- H CYGNUS (9946233): on the fleet page, but VesselFinder shows it as LITTLE CYGNUS under Liberia.
- YM CONSTANCY (9864576): trading under that name, but not on the fleet page.
- Bulk carriers (Kuang Ming) are a separate fleet.

## Open question: Equasis flag histories (first five of 21)

Wikidata shows one flag, Yang Ming's fleet page another. The batch leaves them alone, because neither source dates the change. Please screenshot the flag history for:

- IMO 9757228 YM Warranty: Wikidata Panama, Yang Ming Singapore
- IMO 9708459 YM Welcome: Wikidata Hong Kong, Yang Ming Singapore
- IMO 9820908 YM Wellbeing: Wikidata Panama, Yang Ming Singapore
- IMO 9704623 YM Wellness: Wikidata Hong Kong, Yang Ming Singapore
- IMO 9757230 YM Wellspring: Wikidata Panama, Yang Ming Liberia

Still to ask about after those: YM Wind (9708461), YM Window (9708435), YM Winner (9684689), YM Witness (9704609), YM Wondrous (9684677), YM World (9684653), YM Worth (9704635), YM Wreath (9708473), Argus (9262716), ONE Theseus (9356701), YM Moderation (9664897), YM Movement (9660011), Anbien Bay (9444950), Taichung (9194505), YM Capacity (9864540), YM Horizon (9301263)
