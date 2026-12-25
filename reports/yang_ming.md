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
- The fleet page's reference URL is https://www.yangming.com/service/service_network/fleet_information.aspx. You supplied the page as pasted text.

## Where to fill gaps

I have not checked that each source below holds a particular ship's data.

| Missing | Where to look | Access |
|---|---|---|
| MMSI | [Equasis](https://www.equasis.org) ship folder; [ITU MARS](https://mmsapp.itu.int/mmsapp/ShipStation/list), searching by call sign | Equasis needs your login. ITU refused some of my lookups, so open it in a browser |
| Builder, yard number | Equasis (names the class society), then that society's register: [ABS](https://ww2.eagle.org), [Lloyd's Register](https://www.lr.org), [ClassNK](https://www.classnk.or.jp), Bureau Veritas, CR Classification Society (Taiwan). Also shipbuilders' delivery releases | Bureau Veritas and CR are not on the allowed network list |
| Width, length | The same class registers; [USCG PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) for ships that call at US ports | Public |
| Gross tonnage, deadweight, TEU, build date | Equasis; class registers; Yang Ming's [annual reports](https://esg.yangming.com/en/investors/) | Equasis needs your login |
| Port of registry | Class registers; [EU MRV](https://mrv.emsa.europa.eu/#public/emission-report) for ships that call in Europe | Public |
| Owner | Equasis registered owner; Yang Ming annual reports; tonnage providers' fleet lists and releases (Shoei Kisen for its charters) | Single-ship companies are not added |
| Operator, second source | Yang Ming press releases and annual reports; charter lists from owners; EU MRV company column | Public |
| Flag change dates | Equasis flag history; [Paris MoU](https://parismou.org/inspection-search) and [Tokyo MoU](https://apcis.tmou.org/public/) inspections bracket a change | Equasis needs your login |

## Ships missing information (83 of 102)

Owner is left out of this table: 82 ships lack it, which is every ship outside the Seaspan and Costamare charters. "DNV" shows whether DNV's register has the ship. Where it says no, try another class society.

| Ship | IMO | Missing | DNV |
|---|---|---|---|
| Anbien Bay | 9444950 | MMSI | no |
| Annalisa P | 9437141 | builder | yes |
| Argus | 9262716 | width | yes |
| Horai Bridge | 9515620 | port | no |
| MTT Labuan | 9984986 | MMSI, builder, yard no., width, length, GT, port, DWT, TEU, build date | no |
| ONE Theseus | 9356701 | MMSI, yard no., width | no |
| Taichung | 9194505 | port | no |
| YM Celebrity | 9864502 | MMSI, builder, yard no., width, length, GT | yes |
| YM Certainty | 9864552 | builder, yard no., width, length, GT | yes |
| YM Continent | 9864514 | builder, yard no. | yes |
| YM Continuity | 9864590 | MMSI, builder, yard no., width, length, GT | yes |
| YM Credibility | 9864564 | yard no., width, GT | yes |
| YM Efficiency | 9353280 | yard no. | yes |
| YM Enlightenment | 9496604 | yard no., width | yes |
| YM Essence | 9496599 | MMSI, builder, yard no., width | no |
| YM Eternity | 9353292 | width | yes |
| YM Evolution | 9496460 | yard no. | no |
| YM Excellence | 9496616 | width | yes |
| YM Fountain | 9278090 | yard no., width | no |
| YM Harmony | 9299329 | builder, yard no. | yes |
| YM Hawk | 9299317 | MMSI, builder, yard no., width | no |
| YM Heights | 9301275 | builder, yard no. | no |
| YM Horizon | 9301263 | builder, yard no. | yes |
| YM Ideals | 9319129 | builder, yard no. | no |
| YM Image | 9319088 | yard no. | yes |
| YM Immense | 9319131 | builder, yard no. | no |
| YM Improvement | 9334014 | builder, yard no., width | yes |
| YM Inauguration | 9334002 | builder, yard no. | no |
| YM Increment | 9319143 | MMSI | yes |
| YM Initiative | 9319090 | yard no. | yes |
| YM Instruction | 9331086 | builder, yard no. | yes |
| YM Intelligent | 9319117 | builder, yard no. | no |
| YM Interaction | 9333993 | builder, yard no., width | yes |
| YM Inventive | 9319105 | yard no. | yes |
| YM Mandate | 9438523 | MMSI | yes |
| YM Masculinity | 9485007 | width | yes |
| YM Milestone | 9484998 | yard no., width | yes |
| YM Mobility | 9457737 | width | yes |
| YM Moderation | 9664897 | yard no. | no |
| YM Modesty | 9664885 | yard no. | no |
| YM Movement | 9660011 | yard no., width | no |
| YM Mutuality | 9455870 | MMSI, width | yes |
| YM Orchid | 9198276 | yard no., width | no |
| YM Plum | 9198264 | MMSI, yard no., width | yes |
| YM Success | 9294800 | builder, yard no., width | yes |
| YM Target | 9860934 | port | yes |
| YM Throne | 9792694 | builder, yard no., width, GT, port | no |
| YM Together | 9789984 | builder, yard no., width, port | yes |
| YM Topmost | 9878515 | MMSI, builder, yard no., width | no |
| YM Totality | 9860922 | port | yes |
| YM Tranquility | 9792682 | builder, yard no., width, port | no |
| YM Travel | 9878503 | MMSI, builder, yard no., width | no |
| YM Trillion | 9792709 | builder, yard no., width | no |
| YM Trophy | 9789996 | MMSI, builder, yard no., width | yes |
| YM Trust | 9789972 | MMSI, builder, yard no., width | no |
| YM Tutorial | 9792618 | builder, yard no., width, port | no |
| YM Ubiquity | 9462706 | MMSI, builder, yard no., width | no |
| YM Unanimity | 9462718 | yard no., width | no |
| YM Unicorn | 9462732 | MMSI, builder, yard no., width | no |
| YM Uniform | 9337482 | yard no., width | yes |
| YM Uniformity | 9462691 | MMSI, builder, yard no., width | no |
| YM Upsurgence | 9462720 | builder, yard no. | no |
| YM Upward | 9337468 | yard no., width | yes |
| YM Utility | 9337470 | yard no., width | yes |
| YM Warranty | 9757228 | builder, yard no. | no |
| YM Waverider | 1019826 | MMSI, builder, yard no., width, length, GT | no |
| YM Wayfinder | 1019802 | MMSI | yes |
| YM Wealth | 9278088 | builder, yard no., width | yes |
| YM Weight | 1019814 | MMSI, builder, yard no., width, length, GT | yes |
| YM Welcome | 9708459 | MMSI | yes |
| YM Wellbeing | 9820908 | builder, yard no. | no |
| YM Wellhead | 9684665 | MMSI | yes |
| YM Wellness | 9704623 | MMSI | yes |
| YM Wellspring | 9757230 | builder, yard no., width | no |
| YM Willpower | 1019785 | builder, yard no., width, GT | no |
| YM Wind | 9708461 | MMSI | yes |
| YM Winner | 9684689 | MMSI | yes |
| YM Wisdom | 9757216 | yard no. | yes |
| YM Wish | 9684641 | port | yes |
| YM Wonderland | 9820910 | builder, yard no., width | yes |
| YM Wondrous | 9684677 | MMSI | yes |
| YM Worth | 9704635 | MMSI | yes |
| YM Worthiness | 1019797 | MMSI, builder, yard no., width | no |

## Ships that need another source

### Conflicting or doubtful

| Ship | Problem | Where to settle it |
|---|---|---|
| YM Horizon (9301263) | Fleet page says Liberia; Wikidata and VesselFinder say Taiwan | Equasis |
| Acacia (9078464) | On the fleet page, but VesselFinder shows JI YU, Sierra Leone. Left out | Equasis name history |
| H Cygnus (9946233) | On the fleet page, but VesselFinder shows LITTLE CYGNUS, Liberia. Left out | Equasis name history |
| YM Constancy (9864576) | Trading under that name, but not on the fleet page. Left out | Equasis; Yang Ming annual report |
| Cape Felton (9379375) | Still has Columbia Shipmanagement as operator, probably the ship manager | Equasis company history |

### MMSI from a previous flag

YM Wellbeing (9820908), YM Window (9708435), YM Wreath (9708473), YM Warranty (9757228), YM Capacity (9864540), YM Horizon (9301263), YM World (9684653), YM Width (9708447), YM Witness (9704609), YM Wish (9684641), YM Wholesome (9704611), YM Warmth (9704647). Look them up in Equasis or ITU MARS.

### Operator or flag resting only on the fleet page

**Operator (68 ships),** with no charter list or EU MRV record behind it: Anbien Bay, Annalisa P, Argus, Cape Felton, Horai Bridge, MTT Labuan, ONE Theseus, Taichung, YM Capacity, YM Celebrity, YM Centennial, YM Certainty, YM Continent, YM Cooperation, YM Cosmos, YM Credential, YM Efficiency, YM Enlightenment, YM Essence, YM Eternity, YM Excellence, YM Express, YM Harmony, YM Hawk, YM Heights, YM Horizon, YM Ideals, YM Image, YM Immense, YM Improvement, YM Inauguration, YM Inception, YM Increment, YM Initiative, YM Instruction, YM Intelligent, YM Interaction, YM Mandate, YM Masculinity, YM Maturity, YM Milestone, YM Mobility, YM Moderation, YM Modesty, YM Movement, YM Mutuality, YM Orchid, YM Plum, YM Success, YM Throne, YM Tranquility, YM Trillion, YM Trust, YM Tutorial, YM Ubiquity, YM Unanimity, YM Unicorn, YM Uniform, YM Uniformity, YM Upsurgence, YM Upward, YM Utility, YM Waverider, YM Wayfinder, YM Wealth, YM Weight, YM Willpower, YM Worthiness.

**Current flag (68 ships),** with no matching 2025 EU MRV record: Anbien Bay, Annalisa P, Argus, Cape Felton, Horai Bridge, MTT Labuan, ONE Theseus, Taichung, YM Capacity, YM Celebrity, YM Centennial, YM Certainty, YM Continent, YM Cooperation, YM Cosmos, YM Credential, YM Efficiency, YM Enlightenment, YM Essence, YM Eternity, YM Excellence, YM Express, YM Harmony, YM Hawk, YM Heights, YM Horizon, YM Ideals, YM Image, YM Immense, YM Improvement, YM Inauguration, YM Inception, YM Increment, YM Initiative, YM Instruction, YM Intelligent, YM Interaction, YM Mandate, YM Masculinity, YM Maturity, YM Milestone, YM Mobility, YM Moderation, YM Modesty, YM Movement, YM Mutuality, YM Orchid, YM Plum, YM Success, YM Throne, YM Tranquility, YM Trillion, YM Trust, YM Tutorial, YM Ubiquity, YM Unanimity, YM Unicorn, YM Uniform, YM Uniformity, YM Upsurgence, YM Upward, YM Utility, YM Waverider, YM Wayfinder, YM Wealth, YM Weight, YM Willpower, YM Worthiness.

- Bulk carriers (Kuang Ming) are a separate fleet and were not reviewed.
