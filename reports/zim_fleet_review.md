# ZIM fleet review, 25 December 2026

## Where things stand

[Batch 91466](https://qs-dev.toolforge.org/batch/91466/) ran in full. All 738 commands are on Wikidata, with no doubled dates or other problems flagged: 27 new items, and ZIM as operator on 17 existing ones.

`data/wikidata/zim.csv`, merged from `main`, lists 46 ships: 45 ZIM ships and Four Star.

On all 45, the English label, official name, current flag and ZIM operator statement agree with each other and with the sources.

## Follow-up batch

`reports/next_quickstatements.txt` has 124 commands for what the audit found:

- **Old names in other languages:** Norwegian, German and Papiamento labels still showed former names.
- **Home ports:** ZIM Australia, ZIM New Zealand and ZIM Asia still showed Singapore or Majuro, and ZIM Virginia had none. Sources for Monrovia are also added to Tianjin, Antwerp, Ningbo and San Diego. All from EU MRV.
- **Ranks:** eight preferred statements on Four Star, ZIM China and ZIM America go back to normal. Nothing in the batch is set to preferred. The overall lengths of ZIM China and ZIM America also get a dated DNV reference, so the fleet CSV still picks them.
- **Conflicting figures:** sourced figures that differ from Wikidata's, listed below.
- **Korean Register:** particulars, build dates and yard numbers for Antwerp and San Diego, from your screenshots.
- **Coast Guard particulars:** length, beam, tonnage, build year and some references the earlier batch missed.

## Missing information

As Wikidata will stand after the follow-up batch. "No reference" means Wikidata has a value that I could not match to a source.

| Ship | IMO | Missing | No reference |
|---|---|---|---|
| ZIM New Zealand | 9366471 | draught, yard number, builder | deadweight |
| ZIM USA | 9945473 | draught, yard number, builder, home port | – |
| ZIM Canada | 9945485 | beam, draught, deadweight, yard number, builder, home port | – |
| ZIM Virginia | 9231808 | draught, deadweight, yard number | MMSI, builder |
| ZIM Atlantic | 9440801 | – | builder |
| ZIM Vietnam | 9244922 | – | builder |
| Tianjin | 9398462 | deadweight, yard number | builder |
| ZIM Australia | 9366445 | draught, deadweight, yard number, builder | – |
| Vulpecula | 9430789 | builder | – |
| ZIM Asia | 9464716 | – | draught, deadweight, yard number, builder |
| ZIM China | 9389382 | yard number | – |
| ZIM Iberia | 9431719 | – | builder |
| ZIM Pacific | 9440837 | – | builder |
| Vela | 9406180 | builder | – |
| Ningbo | 9398400 | yard number | draught, deadweight, builder |

The other 30 ships have every field below, with references.

The fields checked are flag, official name, call sign, MMSI, length, beam, draught, gross tonnage, deadweight, build year, yard number, builder and home port.

Also open:

- **Start dates:** only ZIM China and ZIM America have a dated current official name, and only ZIM China a date for when ZIM began operating it. Old flags and names are ended with an unknown date.
- **ZIM Virginia:** ITU returned no record by IMO, name or call sign, so its call sign and MMSI stay unconfirmed.
- **Hindi labels:** ZIM Asia, ZIM Pacific, Vela, Antwerp, Ningbo and San Diego still show former names in Hindi. They are unchanged, as I have no source for the Hindi spellings of the new names.
- **Owners:** left out on purpose, as the registers name single-ship or leasing companies.

### Figures that disagree

The follow-up batch adds each sourced figure with its reference. Nothing is removed.

Where Wikidata's figure has no reference, the sourced one is added beside it, both at normal rank:

| Ship | Field | Unsourced | Sourced | Source |
|---|---|---|---|---|
| Charleston | length (m) | 335.6 | 335.63 | Bureau Veritas |
| Charleston | deadweight | 102,376 | 102,517 | Bureau Veritas |
| ZIM Atlantic | length (m) | 262 | 262.06 | DNV |
| ZIM Vietnam | draught (m) | 14 | 16 | DNV |
| ZIM Vietnam | deadweight | 81,353 | 101,939 | DNV |
| Vela | draught (m) | 12.6 | 13.44 | DNV |
| Vela | deadweight | 50,420.12 | 56,535 | DNV |
| Vela | beam (m) | 32.31 | 32.25 | DNV |
| ZIM Iberia | beam (m) | 32.35 | 32.25 | DNV |
| ZIM Pacific | beam (m) | 32.25 | 32.2 and 32 | DNV, Coast Guard |
| ZIM New Zealand | length (m) | 148.5 | 149.6 | Coast Guard |
| ZIM Virginia | length (m) | 293 | 294.13 | Coast Guard |
| ZIM Australia | length (m) | 148.53 | 149.6 | Coast Guard |
| Ningbo | gross tonnage | 91,158 | 91,092 | Coast Guard |
| San Diego | gross tonnage | 91,158 | 91,092 | Coast Guard, Korean Register |
| San Diego | deadweight | 108,464 | 108,574 | Korean Register, Coast Guard |
| San Diego | length (m) | 334 | 333.97 | Korean Register |
| Antwerp | deadweight | 116,294.9 | 116,440 | Korean Register |
| Antwerp | draught (m) | 15 | 15.021 | Korean Register |
| Antwerp | gross tonnage | 114,044 (matches the Coast Guard) | 113,980 | Korean Register |

Where both figures have a reference, both stay at normal rank:

| Ship | Field | On Wikidata (its source) | Added (source) |
|---|---|---|---|
| Shenzhen | gross tonnage | 91,621 (Port of Hamburg) | 91,761 (Bureau Veritas) |
| Vulpecula | draught (m) | 12.6 (Port of Hamburg) | 13.44 (DNV) |
| ZIM China | deadweight | 51,773 (DNV) | 51,733 (DNV) |
| ZIM America | draught (m) | 14 (DNV) | 16 (DNV) |
| ZIM America | deadweight | 81,142 (DNV) | 101,872 (DNV) |
| Tianjin | gross tonnage | 107,940 (already referenced) | 113,980 (Coast Guard) |

- **Two DNV figures for one field:** on ZIM China and ZIM America the older statement cites the same DNV page that now shows a different figure. You may want to deprecate the older one.
- **Lengths:** ZIM China and ZIM America already hold several sourced lengths, so no new figure is added.

### Coast Guard figures left out

The Coast Guard gives a *design* draught, and its deadweight often seems to be the figure at that draught, not the maximum. These are not in the batch. Wikidata's current value is in brackets. Say if you want any added.

| Ship | IMO | Design draught, m | Deadweight |
|---|---|---|---|
| ZIM New Zealand | 9366471 | 7.8 (blank) | 12595 (12900) |
| ZIM USA | 9945473 | 16 (blank) | – |
| ZIM Virginia | 9231808 | 12.01 (blank) | 54570 (blank) |
| Tianjin | 9398462 | – | 91000 (blank) |
| ZIM Australia | 9366445 | 7.8 (blank) | 12477 (blank) |
| ZIM Asia | 9464716 | 11 (12.6) | 52360 (54308) |
| Antwerp | 9398448 | 13.01 (15) | 90269 (116295) |
| Ningbo | 9398400 | 13.01 (15) | 84500 (108427) |

Also left out, as they look wrong or measure a different length: a 13.05 m beam on ZIM Emerald, and a 266.82 m length on ZIM Coral and ZIM Diamond.

EU MRV has no dimensions, and does not list ZIM USA or ZIM Canada, so their home ports stay blank.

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
| [ABS Record](https://absrecord.eagle.org) | Needs a CAPTCHA, so open it in a browser | Tianjin, ZIM Virginia, ZIM Australia, ZIM New Zealand |
| [Lloyd's Register](https://www.lr.org/en/about-us/who-we-are/lr-ships-in-class/) | The page loads a CAPTCHA, so I did not search it | ZIM USA, ZIM Canada, ZIM Asia |
| [Korean Register](https://www.krs.co.kr/eng/) | Used: your screenshots for Antwerp and San Diego | Ningbo |
| [RINA](https://www.rina.org) | You found none of Tianjin, Ningbo or ZIM Asia | – |
| [ClassNK](https://www.classnk.or.jp/register/regships/regships.aspx) | Inconclusive: my searches returned no results even as a test | – |

## Open question

An Equasis screenshot of the name, flag and company history would settle this one.

- **Four Star (IMO 9280835, ex ZIM Barcelona):** Wikidata still lists ZIM as operator although the ship was broken up. When did ZIM stop operating it?

## Class register lookups

Antwerp and San Diego are done, from your Korean Register screenshots.

The grouping follows who issued each ship's class and load line certificates (US Coast Guard records). I had Tianjin, Ningbo and ZIM Asia under RINA before, which was wrong: RINA only issued their safety management certificates, and you found none of them in its register.

### Korean Register

[Korean Register](https://www.krs.co.kr/eng/). Ningbo's class certificate is from January 2025.

| Ship | IMO | To fill | To confirm |
|---|---|---|---|
| Ningbo | 9398400 | yard number | draught, deadweight, builder |

### ABS Record

[ABS](https://absrecord.eagle.org). The page asks for a CAPTCHA. Tianjin moved from the Korean Register to ABS (class certificate September 2026). ZIM Australia's and ZIM New Zealand's ABS certificates are from 2007 and have expired, so ABS may no longer class them.

| Ship | IMO | To fill | To confirm |
|---|---|---|---|
| Tianjin | 9398462 | deadweight, yard number | builder |
| ZIM Virginia | 9231808 | draught, deadweight, yard number | MMSI, builder |
| ZIM Australia | 9366445 | draught, deadweight, yard number, builder | – |
| ZIM New Zealand | 9366471 | draught, yard number, builder | deadweight |

### Lloyd's Register

ZIM Asia's load line and safety construction certificates are from Lloyd's (May 2025), so it has most likely moved there. An Equasis screenshot of its classification history would confirm it.

| Ship | IMO | To fill | To confirm |
|---|---|---|---|
| ZIM Asia | 9464716 | – | draught, deadweight, yard number, builder |

A screenshot of the whole particulars page is enough, as long as it shows the ship's name and IMO number. Include the page address and the date if the screenshot does not show them.

Not listed:

- **ZIM USA (9945473) and ZIM Canada (9945485):** Lloyd's classes them.
- **Ships in DNV or Bureau Veritas:** I can already read those registers.

## Facts that need a second source

Most statements in the batch have a single source, so these are the ones to strengthen. Shenzhen and Charleston now have Bureau Veritas as a second source for several details.

### Operator

| Ships | Only source now | Where to confirm |
|---|---|---|
| 13 self-managed: ZIM New Zealand (9366471), Charleston (9461506), ZIM Virginia (9231808), ZIM Atlantic (9440801), Shenzhen (9461491), Tianjin (9398462), ZIM Australia (9366445), ZIM Asia (9464716), ZIM Iberia (9431719), ZIM Pacific (9440837), Antwerp (9398448), Ningbo (9398400), San Diego (9398412) | EU MRV, which shows the managing company, not the operator | ZIM's 20-F fleet and charter notes on sec.gov (open it in a browser); Equasis company history |
| 27 Seaspan ships (added as new items) | Seaspan's fleet page | Seaspan's annual report and charter releases; ZIM's releases; Equasis |
| ZIM Vietnam (9244922), Vulpecula (9430789), ZIM America (9244934), Vela (9406180) | Costamare's fleet list | Costamare's 20-F and quarterly reports; Equasis |

The Korean Register also shows ZIM as manager of Antwerp and San Diego. Like EU MRV, that shows management, not operation.

### Other facts

| Fact | Weakness | Where to confirm |
|---|---|---|
| Vela (9406180) and Vulpecula (9430789) being Costamare's ships | Matched by name, build year and former JPO name; the list has no IMO numbers | Equasis company history; Costamare's 20-F |
| Old flags and names ended with an unknown date (ZIM Australia, ZIM New Zealand, ZIM Iberia, ZIM Asia, Shenzhen, Charleston, Vela and the other renames) | The dates of the changes are not known, nor are all earlier flag periods | Equasis flag and name history; [Paris MoU](https://parismou.org/inspection-search) and [Tokyo MoU](https://apcis.tmou.org/public/) inspections to narrow a date |
| Hong Kong flag on ZIM Amber, ZIM Ruby, Moonstone and Jade I | One year's MRV port of registry, no dates | Equasis flag history |
| ZIM USA and ZIM Canada: Marshall Islands flag, call sign, MMSI | ITU only; US Coast Guard still shows older Hong Kong or other call signs | Equasis; the classification society |

## Not covered

This is a first batch. ZIM reported about 112 container ships and 13 car carriers in its Q3 2026 results; Wikidata now has 45, plus Four Star, which is listed in error.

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
