# ZIM fleet review, 25 December 2026

## The batch

`reports/next_quickstatements.txt` covers 44 ships.

- **27 new items:** Seaspan ships that Seaspan's fleet page shows as chartered to ZIM.
- **17 existing items** get ZIM as operator: 13 that ZIM manages itself and 4 that Costamare charters to it.
- **Ship details:** IMO, call sign, MMSI, dimensions, tonnage, deadweight, build date, yard number and home port, where the DNV register or ITU database gives them. Every statement has a reference; labels, aliases and descriptions cannot carry one.
- **Old call signs, MMSIs and home ports** that differ from the current registry are ended with an unknown date.
- **Renames** (label and official name): Kaptan Ergun → ZIM Australia, Asiatic Liberty → ZIM New Zealand, ALS Juno → ZIM Iberia, ALS Ceres → ZIM Asia, Harpy Hunter → ZIM Pacific, Hanjin Hamburg → Shenzhen, Mediterranean Bridge → Charleston, JPO Vela → Vela, Jpo Vulpecula → Vulpecula, Zim Ningbo → Ningbo, Zim San Diego → San Diego, Zim Antwerp → Antwerp. ZIM Atlantic only gets its official name updated.
- **Current flag changes:** ZIM Australia, ZIM New Zealand and ZIM Iberia, Singapore → Liberia. Shenzhen, Charleston and ZIM Asia, Marshall Islands → Liberia. Vela, Germany → Liberia.
- The new Seaspan ship listed there as Zim Moonstone is created as Moonstone, its name in the DNV and ITU records.

## Judgement calls

- For the 13 self-managed ships, the operator reference is EU MRV, which names ZIM or a ZIM ship company as the managing company. ZIM's annual report on sec.gov refused automated access.
- Old flags and names are ended with an unknown date.
- ZIM USA and ZIM Canada are not in DNV. Their details come from US Coast Guard and ITU records, and both are given the Marshall Islands flag from ITU.
- Vela (IMO 9406180) and Vulpecula (IMO 9430789) are matched to Costamare's list by name, build year and former JPO name. The list gives no IMO numbers.

## Left as it was

Where Wikidata already has a figure that differs from DNV, no second value is added: deadweight (ZIM Vietnam, ZIM America, ZIM China, Vela), draught (ZIM Vietnam, ZIM America, Vela, Vulpecula), beam (ZIM Iberia, ZIM Pacific, Vela) and length (ZIM Atlantic, by 6 cm; Charleston, by 3 cm). Bureau Veritas also differs on gross tonnage for Shenzhen (91,761 against 91,621) and deadweight for Charleston (102,517 against 102,376 t). The big deadweight gaps (about 81,000 against 102,000 t for ZIM Vietnam and ZIM America) may mean the ships were modified.

Owners are not added: DNV names single-ship or leasing companies.

## Missing information

As Wikidata will stand after the batch. "No reference" means Wikidata has a value that I could not match to a source.

| Ship | IMO | Missing | No reference |
|---|---|---|---|
| ZIM New Zealand | 9366471 | draught, yard number, builder | length, beam, gross tonnage, deadweight, build year, home port |
| Charleston | 9461506 | – | length, deadweight, build year |
| ZIM Virginia | 9231808 | beam, draught, deadweight, yard number, home port | call sign, MMSI, length, gross tonnage, build year, builder |
| ZIM Atlantic | 9440801 | – | length, build year, builder |
| ZIM Vietnam | 9244922 | – | draught, deadweight, build year, builder |
| Shenzhen | 9461491 | – | build year |
| Tianjin | 9398462 | beam, deadweight, yard number | build year, builder, home port |
| ZIM Australia | 9366445 | beam, draught, deadweight, yard number, builder | length, gross tonnage, build year, home port |
| Vulpecula | 9430789 | builder | build year |
| ZIM Asia | 9464716 | beam | length, draught, gross tonnage, deadweight, build year, yard number, builder, home port |
| ZIM China | 9389382 | yard number | build year |
| ZIM America | 9244934 | – | build year |
| ZIM Iberia | 9431719 | – | beam, build year, builder |
| ZIM Pacific | 9440837 | – | beam, build year, builder |
| Vela | 9406180 | builder | beam, draught, deadweight, build year |
| Antwerp | 9398448 | yard number | length, beam, draught, gross tonnage, deadweight, build year, builder, home port |
| Ningbo | 9398400 | yard number | length, beam, draught, gross tonnage, deadweight, build year, builder, home port |
| San Diego | 9398412 | yard number | length, beam, draught, gross tonnage, deadweight, build year, builder, home port |
| ZIM USA | 9945473 | draught, yard number, builder, home port | – |
| ZIM Canada | 9945485 | beam, draught, deadweight, yard number, builder, home port | – |

The other 25 ships have every field below, with references: Jade I, Jasper, Sapphire, Aquamarine, ZIM Alexandrite, ZIM Amber, ZIM Coral, ZIM Emerald, ZIM Pearl, ZIM Opal, ZIM Ruby, ZIM Topaz, ZIM Spinel, ZIM Diamond, Moonstone, ZIM Sammy Ofer, ZIM Mount Everest, ZIM Mount Blanc, ZIM Mount Denali, ZIM Mount Rainier, ZIM Mount Kilimanjaro, ZIM Mount Olympus, ZIM Mount Fuji, ZIM Mount Elbrus, ZIM Mount Vinson.

The fields checked are flag, call sign, MMSI, length, beam, draught, gross tonnage, deadweight, build year, yard number, builder and home port.

No ship but ZIM China has a date for when ZIM began operating it. Owners are left out on purpose.

### Where to fill them

| Missing | Where to look |
|---|---|
| Call sign, MMSI | [ITU ship stations](https://mmsapp.itu.int/mmsapp/ShipStation/list), by name or call sign; Equasis |
| Length, beam, draught, tonnage, deadweight, build year | For ships not in DNV or Bureau Veritas: the registers below, in a browser; [US Coast Guard PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) for length, beam and tonnage |
| Builder, yard number | The ship's classification society; shipbuilder delivery releases; IMO GISIS (login) |
| Home port | [EU MRV](https://mrv.emsa.europa.eu/#public/emission-report) gives it by reporting year (Haifa for ZIM Virginia); the classification society |
| ZIM start date | ZIM releases on [investors.zim.com](https://investors.zim.com) and GlobeNewswire; Equasis company history; for chartered ships, the owner's quarterly reports |

### Class registers tried

The ships listed against a register have certificates issued by that society, according to the US Coast Guard. That does not prove the society classes them.

| Register | Result | Ships to look up |
|---|---|---|
| [Bureau Veritas](https://marine-offshore.bureauveritas.com/bv-fleet/) | Used: particulars and former names for Shenzhen and Charleston. The other ten non-DNV ships are not listed | – |
| [ABS Record](https://absrecord.eagle.org) | Needs a CAPTCHA, so open it in a browser | ZIM Virginia, ZIM Australia, ZIM New Zealand, Tianjin |
| [Lloyd's Register](https://www.lr.org/en/about-us/who-we-are/lr-ships-in-class/) | The page loads a CAPTCHA, so I did not search it | ZIM USA, ZIM Canada, ZIM Asia |
| [Korean Register](https://www.krs.co.kr/eng/) | The ship search asks for a member login | Antwerp, San Diego |
| [RINA](https://www.rina.org) | I found no public register | Ningbo, Antwerp, Tianjin, ZIM Asia |
| [ClassNK](https://www.classnk.or.jp/register/regships/regships.aspx) | Inconclusive: my searches returned no results even as a test | ZIM Virginia, Antwerp |

## Open question

An Equasis screenshot of the name, flag and company history would settle this one.

- **Four Star (IMO 9280835, ex ZIM Barcelona):** Wikidata still lists ZIM as operator although the ship was broken up. When did ZIM stop operating it?

## Register lookups to send back

Eight ships would benefit. Try the registers in the order given and stop at the first that lists the ship as classed. The order comes from which societies have issued the ship certificates (US Coast Guard records), so a ship may not be listed.

| Ship | IMO | Where to look | To fill | To confirm |
|---|---|---|---|---|
| Tianjin | 9398462 | [RINA](https://www.rina.org), then [ABS](https://absrecord.eagle.org), then [Korean Register](https://www.krs.co.kr/eng/) | beam, deadweight, yard number | build year, builder, home port |
| Ningbo | 9398400 | [RINA](https://www.rina.org), then [Korean Register](https://www.krs.co.kr/eng/), then [ClassNK](https://www.classnk.or.jp/register/regships/regships.aspx) | yard number | length, beam, draught, gross tonnage, deadweight, build year, builder, home port |
| Antwerp | 9398448 | [Korean Register](https://www.krs.co.kr/eng/), then [RINA](https://www.rina.org), then [ClassNK](https://www.classnk.or.jp/register/regships/regships.aspx) | yard number | length, beam, draught, gross tonnage, deadweight, build year, builder, home port |
| San Diego | 9398412 | [Korean Register](https://www.krs.co.kr/eng/) | yard number | length, beam, draught, gross tonnage, deadweight, build year, builder, home port |
| ZIM Virginia | 9231808 | [ABS](https://absrecord.eagle.org), then [ClassNK](https://www.classnk.or.jp/register/regships/regships.aspx) | beam, draught, deadweight, yard number, home port | call sign, MMSI, length, gross tonnage, build year, builder |
| ZIM Australia | 9366445 | [ABS](https://absrecord.eagle.org) | beam, draught, deadweight, yard number, builder | length, gross tonnage, build year, home port |
| ZIM New Zealand | 9366471 | [ABS](https://absrecord.eagle.org) | draught, yard number, builder | length, beam, gross tonnage, deadweight, build year, home port |
| ZIM Asia | 9464716 | [RINA](https://www.rina.org), then [ABS](https://absrecord.eagle.org) | beam | length, draught, gross tonnage, deadweight, build year, yard number, builder, home port |

For each ship found, a copy or screenshot of the whole particulars page is best, with the register's name, the page address and the date you looked. Former names, flag, call sign and port of registry are worth including.

Not in this list:

- **ZIM USA (9945473) and ZIM Canada (9945485):** their certificates point to Lloyd's Register.
- **Ships already found in DNV or Bureau Veritas:** another class register is unlikely to list them.

A register shows class particulars, not who operates a ship, so these lookups do not settle the operator questions.

## Facts that need a second source

Most statements in the batch have a single source, so these are the ones to strengthen. Shenzhen and Charleston now have Bureau Veritas as a second source for several details.

### Operator

| Ships | Only source now | Where to confirm |
|---|---|---|
| 13 self-managed: ZIM New Zealand (9366471), Charleston (9461506), ZIM Virginia (9231808), ZIM Atlantic (9440801), Shenzhen (9461491), Tianjin (9398462), ZIM Australia (9366445), ZIM Asia (9464716), ZIM Iberia (9431719), ZIM Pacific (9440837), Antwerp (9398448), Ningbo (9398400), San Diego (9398412) | EU MRV, which shows the managing company, not the operator | ZIM's 20-F fleet and charter notes on sec.gov (open it in a browser); Equasis company history |
| 27 Seaspan ships (the new items) | Seaspan's fleet page | Seaspan's annual report and charter releases; ZIM's releases; Equasis |
| ZIM Vietnam (9244922), Vulpecula (9430789), ZIM America (9244934), Vela (9406180) | Costamare's fleet list | Costamare's 20-F and quarterly reports; Equasis |

### Other facts

| Fact | Weakness | Where to confirm |
|---|---|---|
| Vela (9406180) and Vulpecula (9430789) being Costamare's ships | Matched by name, build year and former JPO name; the list has no IMO numbers | Equasis company history; Costamare's 20-F |
| Old flags and names ended with an unknown date (ZIM Australia, ZIM New Zealand, ZIM Iberia, ZIM Asia, Shenzhen, Charleston, Vela and the other renames) | The dates of the changes are not known, nor are all earlier flag periods | Equasis flag and name history; [Paris MoU](https://parismou.org/inspection-search) and [Tokyo MoU](https://apcis.tmou.org/public/) inspections to narrow a date |
| Hong Kong flag on ZIM Amber, ZIM Ruby, Moonstone and Jade I | One year's MRV port of registry, no dates | Equasis flag history |
| ZIM USA and ZIM Canada: Marshall Islands flag, call sign, MMSI | ITU only; US Coast Guard still shows older Hong Kong or other call signs | Equasis; the classification society |

## Not covered

This is a first batch. ZIM reported about 112 container ships and 13 car carriers in its Q3 2026 results; after the run Wikidata will have 45.

- **Navios:** Zim Baltimore (9395953), Zim Eagle (9960502), Zim Falcon (9960514) and Zim Albatross (9960540) are on Navios's list under those names, but it states no charterer.
- **Name only so far:** ZIM Shanghai (9305570), ZIM Yantian (9305582), ZIM Norfolk (9710220), ZIM Xiamen (9710232), ZIM Thailand (9936513), ZIM Yangtze (9954175).
- **The rest**, including all the car carriers, I have not identified.

### Where to identify them

| Ships | Where to look |
|---|---|
| The four Navios ships | Navios Partners' 20-F and 6-K charter tables on sec.gov (open in a browser); ZIM's 13-ship charter announcement of 2021; Equasis |
| The six with only a name | Equasis company history; the owner's fleet list; US Coast Guard PSIX for the latest name |
| Unidentified container ships | Fleet lists of Global Ship Lease, Danaos, MPC Container Ships, Euroseas and other tonnage providers (only Seaspan's, Costamare's and Navios's gave ZIM names so far); ZIM's charter releases |
| Car carriers | ZIM's releases and 20-F; car-carrier owners' fleet lists; EU MRV to check names |

Hapag-Lloyd's purchase of ZIM had not closed according to the latest report found (14 December 2026).
