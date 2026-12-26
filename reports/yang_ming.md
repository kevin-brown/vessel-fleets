# Yang Ming fleet review, 25 December 2026

## Done
Batch 91463 ran with no errors, and all 975 lines are verified on Wikidata. Wikidata's query service now shows 102 ships with Yang Ming as operator, up from 2. The CSV on main was pulled before that reached the query service, so it still has 2. Re-run `wikidata_yang_ming` to update it.

## Next batch (next_quickstatements.txt, 200 lines)
- Adds the current value: 20 flags, 22 call signs, 12 ports of registry, 37 MMSI numbers.
- Marks 67 older values as ended on an unknown date.
- Fixes 42 German, Norwegian and Papiamento labels showing "Ym" or an IMO number.

Every statement line has a reference. Run it once.

## Judgement calls
- Old values are ended with an unknown date, because no source gives the change date. Equasis flag histories would give exact dates.
- The fleet page's reference URL is https://www.yangming.com/service/service_network/fleet_information.aspx. You supplied the page as pasted text.
- ITU holds no call sign for YM WORTHINESS, YM WAYFINDER, ANBIEN BAY, so their MMSI numbers are matched by name. Each number's country code agrees with the flag.

## Where to fill gaps

I have not checked that each source below holds a particular ship's data.

| Missing | Where to look | Access |
|---|---|---|
| MMSI | [Equasis](https://www.equasis.org) ship folder. [ITU MARS](https://mmsapp.itu.int/mmsapp/ShipStation/list) was checked on 25 and 26 December 2026, by IMO number and call sign, and by name for ships still unmatched | Equasis needs your login |
| Builder, yard number | The ship's class register (see Register lookups); shipbuilders' delivery releases | See below |
| Width, length | The ship's class register; [USCG PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) for ships that call at US ports | Public |
| Gross tonnage, deadweight, TEU, build date | Equasis; class registers; Yang Ming's [annual reports](https://esg.yangming.com/en/investors/) | Equasis needs your login |
| Port of registry | Class registers; [EU MRV](https://mrv.emsa.europa.eu/#public/emission-report) for ships that call in Europe | Public |
| Owner | Equasis registered owner; Yang Ming annual reports; tonnage providers' fleet lists and releases (Shoei Kisen for its charters) | Single-ship companies are not added |
| Operator, second source | Yang Ming press releases and annual reports; charter lists from owners; EU MRV company column | Public |
| Flag change dates | Equasis flag history; [Paris MoU](https://parismou.org/inspection-search) and [Tokyo MoU](https://apcis.tmou.org/public/) inspections bracket a change | Equasis needs your login |

## Register lookups

Class societies come from IACS's [Vessels in Class](https://iacs.org.uk/membership/vessels-in-class) file of 17 December 2026. It covers 100 of the 102 ships.
Owner is left out: most ships lack it, and class registers generally do not settle it.


### American Bureau of Shipping (42 ships)

[ABS Record](https://absrecord.eagle.org/). Searches by IMO number, but requires agreeing to its terms of use first, so I have not searched it.

| Ship | IMO | Missing |
|---|---|---|
| YM Celebrity | 9864502 | builder, yard no., width, length, GT |
| YM Certainty | 9864552 | builder, yard no., width, length, GT |
| YM Continent | 9864514 | builder, yard no. |
| YM Continuity | 9864590 | builder, yard no., width, length, GT |
| YM Credibility | 9864564 | yard no., width, GT |
| YM Efficiency | 9353280 | yard no. |
| YM Enlightenment | 9496604 | yard no., width |
| YM Essence | 9496599 | builder, yard no., width, MMSI |
| YM Eternity | 9353292 | width |
| YM Evolution | 9496460 | yard no. |
| YM Fountain | 9278090 | yard no., width |
| YM Harmony | 9299329 | builder, yard no. |
| YM Hawk | 9299317 | builder, yard no., width, MMSI |
| YM Heights | 9301275 | builder, yard no. |
| YM Horizon | 9301263 | builder, yard no. |
| YM Image | 9319088 | yard no. |
| YM Initiative | 9319090 | yard no. |
| YM Instruction | 9331086 | builder, yard no. |
| YM Intelligent | 9319117 | builder, yard no. |
| YM Interaction | 9333993 | builder, yard no., width |
| YM Inventive | 9319105 | yard no. |
| YM Masculinity | 9485007 | width |
| YM Milestone | 9484998 | yard no., width |
| YM Mobility | 9457737 | width |
| YM Mutuality | 9455870 | width |
| YM Orchid | 9198276 | yard no., width |
| YM Plum | 9198264 | yard no., width |
| YM Success | 9294800 | builder, yard no., width |
| YM Topmost | 9878515 | builder, yard no., width |
| YM Travel | 9878503 | builder, yard no., width |
| YM Tutorial | 9792618 | builder, yard no., width, port |
| YM Ubiquity | 9462706 | builder, yard no., width, MMSI |
| YM Unanimity | 9462718 | yard no., width |
| YM Unicorn | 9462732 | builder, yard no., width, MMSI |
| YM Uniform | 9337482 | yard no., width |
| YM Uniformity | 9462691 | builder, yard no., width, MMSI |
| YM Upsurgence | 9462720 | builder, yard no. |
| YM Utility | 9337470 | yard no., width |
| YM Wealth | 9278088 | builder, yard no., width |
| YM Wellbeing | 9820908 | builder, yard no. |
| YM Wisdom | 9757216 | yard no. |
| YM Wonderland | 9820910 | builder, yard no., width |

### Lloyd's Register (13 ships)

[LR ships in class](https://www.lr.org/en/about-us/who-we-are/lr-ships-in-class/). The search form calls reCAPTCHA, so treat it as a manual lookup.

| Ship | IMO | Missing |
|---|---|---|
| YM Improvement | 9334014 | builder, yard no., width |
| YM Inauguration | 9334002 | builder, yard no. |
| YM Modesty | 9664885 | yard no. |
| YM Throne | 9792694 | builder, yard no., width, GT, port |
| YM Together | 9789984 | builder, yard no., width, port |
| YM Tranquility | 9792682 | builder, yard no., width, port |
| YM Trillion | 9792709 | builder, yard no., width |
| YM Trophy | 9789996 | builder, yard no., width |
| YM Trust | 9789972 | builder, yard no., width |
| YM Upward | 9337468 | yard no., width |
| YM Warranty | 9757228 | builder, yard no. |
| YM Wellspring | 9757230 | builder, yard no., width |
| YM Worthiness | 1019797 | builder, yard no., width |

### ClassNK (6 ships)

[ClassNK register](https://www.classnk.or.jp/register/regships/regships.aspx). Refused my automated request, so open it in a browser.

| Ship | IMO | Missing |
|---|---|---|
| Argus | 9262716 | width |
| Horai Bridge | 9515620 | port |
| ONE Theseus | 9356701 | width |
| Taichung | 9194505 | port |
| YM Moderation | 9664897 | yard no. |
| YM Movement | 9660011 | yard no., width |

### DNV (4 ships)

[DNV vessel register](https://vesselregister.dnv.com/vesselregister). Automatic; already searched, so what is left is not in what I retrieved.

| Ship | IMO | Missing |
|---|---|---|
| Annalisa P | 9437141 | builder |
| YM Target | 9860934 | port |
| YM Totality | 9860922 | port |
| YM Wish | 9684641 | port |

### Bureau Veritas (4 ships)

[BV Fleet](https://marine-offshore.bureauveritas.com/bv-fleet). Automatic; a test search by IMO number worked. Ship details not yet collected.

| Ship | IMO | Missing |
|---|---|---|
| YM Excellence | 9496616 | width |
| YM Ideals | 9319129 | builder, yard no. |
| YM Immense | 9319131 | builder, yard no. |
| YM Willpower | 1019785 | builder, yard no., width, GT |

### RINA (1 ships)

[Leonardo Info](https://leonardoinfo.rina.org/). Not on the allowed network list, so not tested.

| Ship | IMO | Missing |
|---|---|---|
| MTT Labuan | 9984986 | builder, yard no., width, length, GT, port, DWT, TEU, build date |

### Not in the IACS file (2 ships)

Possibly [CR Classification Society](https://www.crclass.org/), which is not an IACS member. Not on the allowed network list, so not tested.

| Ship | IMO | Missing |
|---|---|---|
| YM Waverider | 1019826 | builder, yard no., width, length, GT, MMSI |
| YM Weight | 1019814 | builder, yard no., width, length, GT |

## Ships that need another source

### Conflicting or doubtful

| Ship | Problem | Where to settle it |
|---|---|---|
| YM Horizon (9301263) | Fleet page says Liberia; Wikidata and VesselFinder say Taiwan | Equasis |
| Acacia (9078464) | On the fleet page, but VesselFinder shows JI YU, Sierra Leone, and IACS shows Dong Fang Shun, withdrawn from ClassNK for a non-IACS society. Left out | Equasis name history |
| H Cygnus (9946233) | On the fleet page, but VesselFinder shows LITTLE CYGNUS, Liberia. Left out | Equasis name history |
| YM Constancy (9864576) | Trading under that name, but not on the fleet page. Left out | Equasis; Yang Ming annual report |
| Cape Felton (9379375) | Still has Columbia Shipmanagement as operator, probably the ship manager | Equasis company history |

### MMSI from a previous flag

YM Horizon (9301263). ITU returned no current record. Look in Equasis.

### Operator or flag resting only on the fleet page

**Operator (68 ships),** with no charter list or EU MRV record behind it: Anbien Bay, Annalisa P, Argus, Cape Felton, Horai Bridge, MTT Labuan, ONE Theseus, Taichung, YM Capacity, YM Celebrity, YM Centennial, YM Certainty, YM Continent, YM Cooperation, YM Cosmos, YM Credential, YM Efficiency, YM Enlightenment, YM Essence, YM Eternity, YM Excellence, YM Express, YM Harmony, YM Hawk, YM Heights, YM Horizon, YM Ideals, YM Image, YM Immense, YM Improvement, YM Inauguration, YM Inception, YM Increment, YM Initiative, YM Instruction, YM Intelligent, YM Interaction, YM Mandate, YM Masculinity, YM Maturity, YM Milestone, YM Mobility, YM Moderation, YM Modesty, YM Movement, YM Mutuality, YM Orchid, YM Plum, YM Success, YM Throne, YM Tranquility, YM Trillion, YM Trust, YM Tutorial, YM Ubiquity, YM Unanimity, YM Unicorn, YM Uniform, YM Uniformity, YM Upsurgence, YM Upward, YM Utility, YM Waverider, YM Wayfinder, YM Wealth, YM Weight, YM Willpower, YM Worthiness.

**Current flag (55 ships),** with no matching 2025 EU MRV or ITU record: Annalisa P, Argus, Cape Felton, Horai Bridge, Taichung, YM Centennial, YM Certainty, YM Continent, YM Cooperation, YM Cosmos, YM Credential, YM Efficiency, YM Enlightenment, YM Essence, YM Eternity, YM Excellence, YM Express, YM Harmony, YM Hawk, YM Heights, YM Horizon, YM Ideals, YM Image, YM Immense, YM Improvement, YM Inauguration, YM Inception, YM Initiative, YM Instruction, YM Intelligent, YM Interaction, YM Masculinity, YM Maturity, YM Milestone, YM Mobility, YM Moderation, YM Modesty, YM Movement, YM Orchid, YM Success, YM Throne, YM Tranquility, YM Trillion, YM Tutorial, YM Ubiquity, YM Unanimity, YM Unicorn, YM Uniform, YM Uniformity, YM Upsurgence, YM Upward, YM Utility, YM Waverider, YM Wealth, YM Willpower.

- Bulk carriers (Kuang Ming) are a separate fleet and were not reviewed.
