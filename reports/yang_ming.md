# Yang Ming fleet review, 25 December 2026

## Done
Batch 91463 ran with no errors, and all 975 lines are verified on Wikidata. Wikidata's query service now shows 102 ships with Yang Ming as operator, up from 2. The CSV on main was pulled before that reached the query service, so it still has 2. Re-run `wikidata_yang_ming` to update it.

## Next batch (next_quickstatements.txt, 156 lines)
- Adds the current value: 20 flags, 22 call signs, 12 ports of registry, 3 MMSI numbers.
- Marks 57 older values as ended on an unknown date.
- Fixes 42 German, Norwegian and Papiamento labels showing "Ym" or an IMO number.

Every statement line has a reference. Run it once.

## Judgement calls
- Old values are ended with an unknown date, because no source gives the change date. Equasis flag histories would give exact dates.
- YM Horizon (9301263) is unchanged. The fleet page says Liberia, while Wikidata and VesselFinder say Taiwan.
- The fleet page's reference URL is https://www.yangming.com/service/service_network/fleet_information.aspx. You supplied the page as pasted text.
- Cape Felton keeps its Columbia Shipmanagement operator statement alongside Yang Ming.

## Gaps
| Field (of 102 ships) | Have it | Field | Have it |
|---|---|---|---|
| Call sign | 102 | Gross tonnage | 93 |
| Flag | 102 | Port of registry | 92 |
| Official name | 102 | MMSI | 73 |
| Deadweight | 101 | Builder | 61 |
| Capacity (TEU) | 101 | Width | 56 |
| Build date | 101 | Yard number | 42 |
| Length | 96 | Owner | 20 |

- **MMSI from a previous flag (12):** YM WELLBEING (9820908), YM WINDOW (9708435), YM WREATH (9708473), YM WARRANTY (9757228), YM CAPACITY (9864540), YM HORIZON (9301263), YM WORLD (9684653), YM WIDTH (9708447), YM WITNESS (9704609), YM WISH (9684641), YM WHOLESOME (9704611), YM WARMTH (9704647). I found no citable current number.
- **No MMSI (29):** YM CONTINUITY, YM WAVERIDER, YM WEIGHT, YM WAYFINDER, YM WORTHINESS, YM MANDATE, YM WELCOME, YM HAWK, YM WIND, ANBIEN BAY, YM ESSENCE, ONE THESEUS, MTT LABUAN, YM TOPMOST, YM WELLHEAD, YM WONDROUS, YM WINNER, YM WELLNESS, YM WORTH, YM PLUM, YM UNIFORMITY, YM INCREMENT, YM MUTUALITY, YM UBIQUITY, YM TRAVEL, YM TROPHY, YM TRUST, YM UNICORN, YM CELEBRITY.
- **Builder, width, yard number:** DNV's register covers only part of the fleet. Other class societies were not searched.
- **Owner:** added only for Seaspan and Costamare ships.
- **Measurements:** where an item already had a figure, I did not compare or replace it.

## Left out
- ACACIA (9078464): VesselFinder shows it as JI YU under Sierra Leone.
- H CYGNUS (9946233): VesselFinder shows it as LITTLE CYGNUS under Liberia.
- YM CONSTANCY (9864576): trading under that name, but not on the fleet page.
- Bulk carriers (Kuang Ming) are a separate fleet.
