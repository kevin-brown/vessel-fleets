# ZIM fleet review, 25 December 2026

## Where things stand

[Batch 91466](https://qs-dev.toolforge.org/batch/91466/) ran in full. All 738 commands are on Wikidata, with no doubled dates or other problems flagged: 27 new items, and ZIM as operator on 17 existing ones.

`data/wikidata/zim.csv`, merged from `main`, lists 46 ships: 45 ZIM ships and Four Star.

On the 45 ships of the first review, the English label, official name, current flag and ZIM operator statement agree with each other and with the sources.

## Follow-up batch

[Batch 91690](https://qs-dev.toolforge.org/batch/91690/) ran in full. All 139 commands are on Wikidata, and no statement on a ZIM item is ranked preferred.

It corrected old names in Norwegian, German and Papiamento and four home ports, added Coast Guard and Korean Register particulars, reset eight preferred ranks, and removed 15 unsourced figures that disagreed with sourced ones.

## Missing information

As Wikidata stood after batch 91690; the ten ships of the second batch are not in this table. "No reference" means Wikidata has a value that I could not match to a source.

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

Where a figure with a source disagreed with one without, the unsourced one was removed:

| Ship | Field | Removed (no source) | Kept (source) |
|---|---|---|---|
| ZIM New Zealand | length (m) | 148.5 | 149.6 (Coast Guard) |
| Charleston | length (m) | 335.6 | 335.63 (Bureau Veritas) |
| Charleston | deadweight | 102,376 | 102,517 (Bureau Veritas) |
| ZIM Virginia | length (m) | 293 | 294.13 (Coast Guard) |
| ZIM Atlantic | length (m) | 262 | 262.06 (DNV) |
| ZIM Vietnam | deadweight | 81,353 | 101,939 (DNV) |
| ZIM Australia | length (m) | 148.53 | 149.6 (Coast Guard) |
| ZIM Iberia | beam (m) | 32.35 | 32.25 (DNV) |
| ZIM Pacific | beam (m) | 32.25 | 32.2 (DNV); 32 (Coast Guard) |
| Vela | beam (m) | 32.31 | 32.25 (DNV) |
| Antwerp | draught (m) | 15 | 15.021 (Korean Register) |
| Antwerp | deadweight | 116,294.9 | 116,440 (Korean Register) |
| Ningbo | gross tonnage | 91,158 | 91,092 (Coast Guard) |
| San Diego | gross tonnage | 91,158 | 91,092 (Coast Guard, Korean Register) |
| San Diego | deadweight | 108,464 | 108,574 (Korean Register) |

Where both figures have a source, both stay:

| Ship | Field | Figures (source) |
|---|---|---|
| ZIM Vietnam | draught (m) | 14 (Coast Guard); 16 (DNV) |
| Shenzhen | gross tonnage | 91,621 (Port of Hamburg); 91,761 (Bureau Veritas) |
| Tianjin | gross tonnage | 107,940 (Port of Hamburg); 113,980 (Coast Guard) |
| Vulpecula | draught (m) | 12.6 (Port of Hamburg); 13.44 (DNV) |
| ZIM China | deadweight | 51,773 (DNV); 51,733 (DNV) |
| ZIM America | draught (m) | 14 (DNV); 16 (DNV) |
| ZIM America | deadweight | 81,142 (DNV); 101,872 (DNV) |
| ZIM Pacific | beam (m) | 32.2 (DNV); 32 (Coast Guard) |
| Vela | draught (m) | 12.6 (Coast Guard); 13.44 (DNV) |
| Vela | deadweight | 50,420.12 (Coast Guard); 56,535 (DNV) |
| Antwerp | gross tonnage | 114,044 (Coast Guard); 113,980 (Korean Register) |
| San Diego | length (m) | 334 (Coast Guard); 333.97 (Korean Register) |

- **Two DNV figures for one field:** on ZIM China and ZIM America the older statement cites the same DNV page that now shows a different figure. Both are kept.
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
| Length, beam, draught, tonnage, deadweight, build year | The ship's class register (see Class register lookups); [US Coast Guard PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) for length, beam and tonnage |
| Builder, yard number | The ship's classification society; shipbuilder delivery releases; IMO GISIS (login) |
| Home port | [EU MRV](https://mrv.emsa.europa.eu/#public/emission-report) gives it by reporting year (Haifa for ZIM Virginia); the classification society |
| ZIM start date | ZIM releases on [investors.zim.com](https://investors.zim.com) and GlobeNewswire; Equasis company history; for chartered ships, the owner's quarterly reports |

## Open question

An Equasis screenshot of the name, flag and company history would settle this one.

- **Four Star (IMO 9280835, ex ZIM Barcelona):** Wikidata still lists ZIM as operator although the ship was broken up. When did ZIM stop operating it?

## Class register lookups

The class of each ship is taken from [IACS Vessels in Class](https://iacs.org.uk/membership/vessels-in-class), file of 17 December 2026. This replaces my earlier guesses from certificate issuers, several of which were wrong.

| Class society | Ships |
|---|---|
| DNV | The 27 Seaspan ships, Vela, Vulpecula, and the 30 ZIM-named ships confirmed in the DNV search (below) |
| Lloyd's Register | ZIM Asia, ZIM Australia, ZIM Canada, ZIM New Zealand, ZIM USA |
| ABS | Ningbo, Tianjin, ZIM Virginia |
| Bureau Veritas | Charleston, Shenzhen |
| Korean Register | Antwerp, San Diego |

Four Star is not listed.

### DNV register search for "ZIM"

The DNV register returned 32 results for "ZIM". Thirty are ZIM-named ships already on our list, each matched by IMO number, and all are in DNV class:

ZIM Albatross, Alexandrite, Amber, America, Atlantic, Baltimore, China, Coral, Diamond, Eagle, Emerald, Falcon, Iberia, Mount Blanc, Mount Denali, Mount Elbrus, Mount Everest, Mount Fuji, Mount Kilimanjaro, Mount Olympus, Mount Rainier, Mount Vinson, Opal, Pacific, Pearl, Ruby, Sammy Ofer, Spinel, Topaz, Vietnam.

The other two are false matches on "zim" in the name: KAZIMAH III (IMO 9329693, not in DNV class) and MINERAL ZIMBABWE (IMO 9882475, in DNV class). Neither is a ZIM ship.

The search matches names, IMO numbers or DNV ids, so it cannot find ships without "ZIM" in the name. These need an IMO search:

- Vela 9406180 and Vulpecula 9430789: the IACS list says DNV, but no IMO search has confirmed it yet.
- Danube 9954151, Ganges 9954163, Pelican I 9960526, Seagull 9960538, Condor 9960552, Hawk I 9960564, Sapphire 9968011, Jade I 9968059, Jasper 9968061, Moonstone 9968073, Aquamarine 9968097: no class is known yet.

The DNV results show no owner field, so they cannot confirm the ZIM-owned ships.

The DNV register now asks for a sign-in (maritime.dnv.com), and the search pages and API return only the sign-in shell without one. I haven't logged in, so these 13 IMO searches still need a DNV login. Results in the same form as the name search would settle them.

### ABS Record

[ABS](https://absrecord.eagle.org) returned these ZIM-named ships in a search for "ZIM". Each one matches the IMO number in our list or in the IACS list:

| Ship | IMO | ABS class number | Status here |
|---|---|---|---|
| ZIM Virginia | 9231808 | 02112186 | Confirmed as ABS-classed |
| ZIM Wilmington | 9699115 | 14271227 | Classed. Detail page read; no charter source yet |
| ZIM Scorpio | 9963231 | 24293567 | Not Classed. Detail page read; Kenon candidate |
| ZIM Gemini | 9963229 | 24293296 | Not Classed. Detail page read; Kenon candidate |
| ZIM Aries | 9963217 | 24292552 | Not Classed. Detail page read; Kenon candidate |

"Not Classed" means ABS does not class the ship, but the ship still has an ABS record. None of the four has a Wikidata item yet.

**What the detail pages show** (ABS's figures; the screenshots are the source):

| | Aries | Gemini | Scorpio | Wilmington |
|---|---|---|---|---|
| Builder, hull number | Hyundai Samho, 8158 | Hyundai Samho, hull not given | Hyundai Samho, 8160 | Hyundai Samho, S713 |
| Date built | 24 Jan 2024 | 21 Mar 2024 | 2 May 2024 | 31 Jul 2014 |
| Flag now (from) | Liberia (3 Jun 2024) | Liberia (5 Aug 2024) | Liberia (6 Sep 2024) | Singapore (8 Jul 2024) |
| Earlier names and flags | None shown | None shown | None shown | UASC UMM QASR and Marshall Islands (27 Jan 2017); SEAMAX NIANTIC (13 Aug 2020); ZIM WILMINGTON (5 Jun 2021) |
| Design deadweight | 86,950 t | 67,632 t | 86,950 t | 112,196 t |
| Gross tonnage | 74,763 | 74,763 | 74,763 | 94,784 |
| Length overall, breadth | 272 m, 42.8 m | not shown | not shown | 299.92 m, 48.2 m |
| Design TEU | 7,900 | not shown | not shown | 9,000 (label cut off in the screenshot) |
| Call sign, official number | 5LLF5, 22953 | blank, 22955 | 5LLF8, blank | 9V9990, 403722 |
| Previous class | Other | Other | Other | Det Norske Veritas (originally Germanischer Lloyd) |

Wilmington's 9,000 TEU size matches the four 9,000 TEU charters in the 20-F, but no source names it as one of them. Gemini's and Aries's design deadweight differ, though they have the same gross tonnage. Check both against the owner's data before using either figure.

**Still needed:** ABS's Owner tab for each of the four pages shows the registered owning company and the operating company. Those fields are the operator evidence the batch needs. Please send the Owner tab for Wilmington, Aries, Gemini and Scorpio.

Still to check: Ningbo (9398400) and Tianjin (9398462), both on the IACS list as ABS-classed. A search by IMO number would show them.

### Classed by Lloyd's Register

You can't look these up, so their gaps stay open unless another source turns up.

| Ship | IMO | To fill | To confirm |
|---|---|---|---|
| ZIM Asia | 9464716 | – | draught, deadweight, yard number, builder |
| ZIM Australia | 9366445 | draught, deadweight, yard number, builder | – |
| ZIM New Zealand | 9366471 | draught, yard number, builder | deadweight |
| ZIM USA | 9945473 | draught, yard number, builder, home port | – |
| ZIM Canada | 9945485 | beam, draught, deadweight, yard number, builder, home port | – |

## Facts that need a second source

Most statements in the batch have a single source, so these are the ones to strengthen. Shenzhen and Charleston now have Bureau Veritas as a second source for several details.

### Operator

| Ships | Only source now | Where to confirm |
|---|---|---|
| 13 self-managed: ZIM New Zealand (9366471), Charleston (9461506), ZIM Virginia (9231808), ZIM Atlantic (9440801), Shenzhen (9461491), Tianjin (9398462), ZIM Australia (9366445), ZIM Asia (9464716), ZIM Iberia (9431719), ZIM Pacific (9440837), Antwerp (9398448), Ningbo (9398400), San Diego (9398412) | EU MRV, which shows the managing company, not the operator | ZIM's 20-F fleet and charter notes on sec.gov (open it in a browser); Equasis company history |
| 27 Seaspan ships (added as new items) | Seaspan's fleet page | Seaspan's annual report and charter releases; ZIM's releases; Equasis |
| ZIM Vietnam (9244922), Vulpecula (9430789), ZIM America (9244934), Vela (9406180) | Costamare's 20-F charter table (PDF p. 47, as of 24 February 2026) names ZIM as charterer for all four. The batch adds it as a second reference on each operator statement | Equasis, for the IMO match on Vela and Vulpecula |

The Korean Register also shows ZIM as manager of Antwerp and San Diego. Like EU MRV, that shows management, not operation.

Costamare's older fleet table (PDF p. 93) also lists Yantian I, ex Zim Yantian (built 2006, 9,469 TEU), with no IMO number. It is not on ZIM's list. Check whether ZIM operated it and when that ended.

### Other facts

| Fact | Weakness | Where to confirm |
|---|---|---|
| Vela (9406180) and Vulpecula (9430789) being the Costamare ships in the 20-F | Matched by name, build year (2009 and 2010) and 4,258 TEU; the 20-F has no IMO numbers | Equasis company history for the IMO match |
| Old flags and names ended with an unknown date (ZIM Australia, ZIM New Zealand, ZIM Iberia, ZIM Asia, Shenzhen, Charleston, Vela and the other renames) | The dates of the changes are not known, nor are all earlier flag periods | Equasis flag and name history; [Paris MoU](https://parismou.org/inspection-search) and [Tokyo MoU](https://apcis.tmou.org/public/) inspections to narrow a date |
| Hong Kong flag on ZIM Amber, ZIM Ruby, Moonstone and Jade I | One year's MRV port of registry, no dates | Equasis flag history |
| ZIM USA and ZIM Canada: Marshall Islands flag, call sign, MMSI | ITU only; US Coast Guard still shows older Hong Kong or other call signs | Equasis; the classification society |

## Second batch: ten more ships

[Batch 92382](https://qs-dev.toolforge.org/batch/92382/) ran in full on 26 December: all 182 commands are on Wikidata. It added ZIM as operator of ten ships, with names, flags and particulars. Three are new items: ZIM Falcon (Q143128035), Danube (Q143128037) and Ganges (Q143128038).

| Ships | Evidence that ZIM charters them |
|---|---|
| ZIM Albatross, ZIM Eagle, ZIM Falcon, Condor, Hawk I, Pelican I, Seagull | ZIM's 2022 release (eight 5,300 TEU newbuilds from Navios) and Navios's fleet list of 26 October 2026 |
| ZIM Baltimore | The same release (five second-hand ships) and fleet list, charter to 2029 |
| Danube, Ganges | ZIM's 2022 release (up to six 5,500 TEU newbuilds from HJ Shipbuilding, seven years); DNV shows both built there in 2023 |

- **Matching is my inference:** neither Navios's list nor the ZIM releases name these ships as ZIM's. I matched them on size, yard, delivery date and the ZIM names they were delivered with.
- **Renamed ships:** Condor, Hawk I, Pelican I, Seagull, Danube and Ganges have dropped "ZIM" from their names. I treated the charters as still running.
- **Unsourced figures removed:** beam on ZIM Eagle, Condor and ZIM Baltimore.
- **Hindi:** ZIM Baltimore keeps its old Hindi label.

## The other sixteen of the 26

| Ships | Why not added | What would settle it |
|---|---|---|
| ZIM Norfolk (9710220), ZIM Xiamen (9710232) | Search results say Global Ship Lease extended both ZIM charters into 2032, but I could not open a source | Open the [Q1 2026 results](https://www.globalshiplease.com/node/15401/pdf) and send the fleet table |
| ZIM Aries (9963217), ZIM Gemini (9963229), ZIM Scorpio (9963231) | Probably the three ships ZIM chartered from a Kenon affiliate, but no source I read names them | Equasis, or a charter report that names them |
| ZIM Thailand (9936513), ZIM Bangkok (9936525), ZIM Wilmington (9699115) | No charter source found. Wilmington is on ABS under its ZIM name | Equasis; the owner's fleet list; ABS Owner tab for Wilmington |
| Sparrow (9960497) | Renamed, and Navios's listed charter ended in November 2026 | Navios's next fleet list |
| Nestos, ex ZIM Yangtze (9954175) | Changed owner, manager and flag | ZIM or the new owner |
| Jamaica ex ZIM Luanda (9403229), Panda 006 ex ZIM Alabama (9677026), Savannah (9250971), Shekou Star (9322322), Vancouver Star (9322334), Yokohama Star (9322346) | No longer ZIM names, and nothing shows a current charter | Probably returned to their owners |

## ZIM Virginia: ABS detail page

`reports/next_quickstatements.txt` has 12 commands. The first 8 come from the ABS detail page for ZIM Virginia (9231808), and the last 4 add a second reference to the operator statements (see Costamare below). The 8 Virginia commands add the following, each with an ABS reference:

- **Builder yard number:** 1388, as a qualifier on the existing Hyundai Heavy Industries builder statement.
- **Date built:** 30 August 2002. We had only the year.
- **Beam:** 32.2 m (moulded breadth).
- **Design draught:** 12 m. This matches the Coast Guard's design draught of 12.01 m.
- **Deadweight:** 66,685 t from ABS's freeboard assignment. The Coast Guard gives 54,570 t. Both are kept, each with its own source, under the rule for conflicting sourced figures.
- **Gross tonnage** (53,453) and **call sign** (4XFV): ABS reference added to values already on Wikidata.

**Flag history:** ABS's timeline shows Malta from 30 August 2002, the name ZIM VIRGINIA from the same day, and Israel from 15 January 2003. Wikidata has Israel only. The Malta period is not in the batch, because the existing Israel statement's dates need checking first.

**Not on this page:** the owning and operating company, which is on ABS's Owner tab, and the MMSI, which ABS doesn't show. Please send the Owner tab.

The "Missing information" table above predates this batch.

## ZIM ETA feed

The uploaded ETA file has 348 calls for 97 vessels. Every port is European (Valencia, Piraeus, Rotterdam, Koper, Hamburg, Fos, Constanta, Antwerp, Salerno, Varna and others), and the dates run from 4 July 2026 to 12 February 2027. It mixes ZIM's own ships with partners' ships, so a vessel in the file does not prove ZIM operates it.

- **ZIM-named ships in the file: three.**
  - ZIM Bangkok, IMO 9936525: not on our list and has no Wikidata item. It needs an item, with sourced operator and flag.
  - ZIM Norfolk (IMO 9710220) and ZIM Xiamen (IMO 9710232): not on our list. Both have Wikidata items, labelled UASC Al Khor and Maira XL, with no operator. These are the Global Ship Lease charters in the table above.
- **Carmel I (IMO 9395927)** calls at Valencia and Piraeus on the same service. It is not ZIM-named, and the file does not say whether it is ZIM's or a partner's. Wikidata item Q84264552, currently labelled Bermuda.
- **23 of the 55 ships on our list appear in the file.** The other 32 do not, including the Mount ships, ZIM Falcon, ZIM Albatross, Vela and Vulpecula. The file covers only European ports, so their absence does not show they are out of use. They may be on transpacific or Asia services.
- **Still needed:** the same export for the other trades, and the address the feed came from, so it can be cited.

## ZIM schedules: US and UK ports

Thirteen schedule dumps cover 11 US ports and 2 UK ports for the next 12 weeks. A vessel with no partner voyage is counted as ZIM-operated or chartered. Four names also have partner calls elsewhere (MSC Brunella, MSC Dorine V, MSC Floriana VI, Seaboard Ranger), so they are treated as partner ships. The dumps have no IMO numbers.

- **ZIM-named ships not on our list:** ZIM Aries, ZIM Gemini and ZIM Scorpio are on the Pacific service out of Charleston and Savannah. ABS gives their IMO numbers: 9963217, 9963229 and 9963231. ZIM Thailand is on the Boston and Charleston services and has no IMO yet.
- **Other ships in ZIM's network, not on our list:** Carmel I (IMO 9395927), Jamaica (9403229) and Mississippi (9954187), with IMO numbers from the ETA file. Agate, Box Endurance, Chiba C, Colorado, Contship Cup, Kobe C, Loncomilla, Marti Cloud, Melina, Navios Amarillo, Nestos, Oceana, Rotterdam, Seamaster, SL Falcon, Sparrow, Spyros V, St. John and Tzini have no IMO yet. Nestos may be the former ZIM Yangtze (9954175), which is still unverified.
- **On our list but not in any source:** ZIM Falcon, Vela and Condor. They may be out of service or on routes these files don't cover. Hawk I and ZIM Diamond appear in the later batches below.
- **Total:** 41 ZIM-named ships appear across the schedules and the ETA file. Seven of them are not on our list: ZIM Aries, Gemini, Scorpio, Thailand, Bangkok, Norfolk and Xiamen.

This is operator evidence for the three ABS ships, which had none before. The schedules name ZIM as the service operator, not the owner. Before anything is written, the schedule page address needs to be confirmed for the reference.

## ZIM schedules: 16 more ports

Sixteen more dumps cover Brazil (eight ports), Aruba, Barbados, Bermuda, Australia, Antwerp, Varna and Burgas, and Cotonou: 477 calls for 72 vessel names. The method is the same as the US and UK section. A call with no partner voyage is ZIM's, and a name with only partner calls is a partner ship. Eleven names have both kinds of call. Nine are listed below as undecided, and two (MSC Dorine V and MSC Floriana VI) are excluded, as in the US and UK section.

- **ZIM-named ships not on our list: two.** ZIM Norfolk runs on Falcon Service in Brazil (six ZIM calls). ZIM Wilmington runs on the same service, and ABS gives its IMO as 9699115. Norfolk was previously known only from the ETA file.
- **Ships on our list that appear here, all with ZIM-only calls:** Hawk I, Ningbo and Shenzhen (Falcon Service), and ZIM Vietnam and ZIM America (Antwerp, ZIM North Europe Israel). The Antwerp calls back up the operator evidence for those two.
- **Other ZIM-only ships, not on our list, with no IMO in the dumps (14):**
  - Australia, ZIM Australia Express: Seasmile, Synergy Oakland, Navios Indigo.
  - Bermuda, Caribbean Feeders: Oleander.
  - Brazil, Falcon Service: Garnet, Palena, Yantian Express.
  - Black Sea: Elbsailor, Admiral Mars.
  - Barbados, Guyana Soca Express: SL Hawk, CFS Horizon.
  - Aruba, Netherland Antilles Express: Crystal A, Contship Fox, SC Marigot.
- **Mixed, not on our list, and not decided (9):** EA Breeze, Nina A, Tiger Mate, Tiger Plata, Tiger Gaucho, Log In Endurance, Log In Experience, Ever Cozy and MSC Meline. Each has ZIM-only calls and partner calls, so they could be shared slots or chartered ships. Settle them before writing any of them as ZIM-operated.
- **Correction: no conflict.** Jamaica Express (OV3) and Nicaragua Express have a partner voyage on every call (709E and 708E, both on Falcon Service), so they stay excluded. The ETA file's Jamaica (vessel code ZLD, IMO 9403229) is a different ship. It is ZIM-only, as shown in the Halifax dump below.
- **Partner-only, not ZIM's, excluded:** Log-In Pantanal, NC Bravo, NC Breda, NC Brisa and NC Bruma, the MSC ships on the Brazil, Antwerp and Sydney services, and the Cotonou partner ships.
- **Placeholder:** "TO BE NAMED" at Cotonou (ZIM voyage 1). It has no name, so it is ignored.
- **Thailand:** the second batch table gives ZIM Thailand IMO 9936513, but the dumps have no IMO for it. That number is still unverified, and the schedule section above says so.

This brings the ZIM-named ships missing from our list to eight: Aries, Gemini, Scorpio, Thailand, Bangkok, Norfolk, Xiamen and Wilmington. The source address for these dumps is still needed before any of them can be cited.

## ZIM schedules: eight more dumps and the ships that need lookups

Eight more files cover Abidjan, Halifax, Belize City, Freeport, Vitoria, Vancouver, Prince Rupert and Santos. The Santos file is byte-identical to the Santos dump already analysed, so it adds nothing. The other seven hold 74 calls, and the same method applies: a call with no partner voyage is ZIM's.

ZIM vessel codes match across files. The Halifax code for Jamaica (ZLD) and Carmel I (UXH) also appears in the ETA file, which carries their IMO numbers. That is a useful check for other ships, but it is not a source for an item. Cite the ETA file, or a register, for the IMO.

- **ZIM-only, not on our list, IMO known from the ETA file:**
  - Jamaica (ZLD, IMO 9403229): ZIM Container Service Atlantic, Halifax (2 ZIM calls).
  - Carmel I (UXH, IMO 9395927): ZIM Container Service Atlantic, Halifax (2 ZIM calls). This is now ZIM-only in two files, which strengthens the earlier unverified status.
- **ZIM-only, not on our list, no IMO in any file (need a lookup):**

  | Ship (vessel code) | Port and service | ZIM calls | What's needed |
  |---|---|---|---|
  | Contship Cup (WBT) | Halifax, ZIM Colibri Express | 3 | IMO search by name, then owner and flag check |
  | St. John (SJ5) | Halifax, ZIM Colibri Express | 3 | Same |
  | Oceana (ON4) | Halifax, ZIM Colibri Express | 2 | Same |
  | Box Endurance (BX2) | Halifax, ZIM Colibri Express | 2 | Same |
  | Emilia (EM7) | Belize City, Belize Kingston Xpress | 10 | Same |

- **On our list and seen here, ZIM-only:** Sapphire (Freeport), ZIM Diamond (Abidjan), and ZIM Asia, ZIM Atlantic, ZIM China, ZIM Pacific, ZIM Iberia and ZIM Virginia (Halifax). Shenzhen, Ningbo and Hawk I also appear, on Falcon Service at Santos.
- **Partner-only, excluded:** Jamaica Express, Greenfield (Prince Rupert, ZIM North Pacific, partner voyage UK650R), YM Throne and HMM Vancouver (Swap Deals Line), MSC Togo, and the Abidjan partner ships.
- **Placeholder:** "TO BE NAMED" at Abidjan (2 calls, ZIM voyage 1). It is ignored until it has a name.
- **Undecided:** no new mixed ships in these files.

Four of the five ships in the table are needed before any new item can be made, because a new item needs an IMO and an operator source. The source address for these dumps is still needed too.

## ZIM schedules: ten more ports in China and Chile

Ten ports, 271 calls, in eleven files. Changzhou comes in two pages: one file has 100 of its 125 rows and the other has the remaining 25, and both are counted. The Abidjan, Halifax, Belize City, Vancouver and Prince Rupert files in this upload repeat the earlier eight-dump batch line for line (checked item by item), so they add nothing.

Ports: Fangcheng (GX), Fangcun, Doumen (GD), Beijiao (GD), Dalian (LN), Dafeng, Changzhou (JS), Changshu (JS), Lirquen (Chile) and San Antonio (Chile). The same method applies: a call with no partner voyage is ZIM's.

- **ZIM-only, not on our list, needing lookups:**

  | Ship (vessel code) | Ports and line | ZIM calls | IMO |
  |---|---|---|---|
  | Fengcheng Hong Kong Barge (FH7) | Beijiao, Doumen, Fangcheng, Fangcun; S. China including Pearl River Delta | 48 | None in any file. Not in the ETA feed |
  | Zhaoqing Hong Kong Barge (ZE9) | Beijiao, Fangcheng; same line | 18 | None in any file. Not in the ETA feed |

  Both are barges, not sea-going ships, and inland barges often have no IMO number. Look them up by name and call sign, and check the registry for another identifier, such as an official number or MMSI. A ship with no IMO fails the spider's `require_imo` filter, so decide how to handle barges before any batch is written.

- **Mixed, not decided (4):** Lakonia (XZ2; Lirquen and San Antonio, 2 ZIM and 8 partner calls), X-Press Mekong (XM4; Lirquen and San Antonio, 4 and 6), Yuandaweilai (OQG; Dalian, 4 and 3), and Shungang 2688 (NB4; Changzhou, 6 and 5).
- **Partner-only, excluded (29 Chinese ships, plus Myd Shenzhen at Chile):** every call has a partner voyage. These are the Yangtze and coastal feeders: Puruiyonghang, De Feng 201, Rong Mao 3, Cosco Fos, Yuandashidai, Xin Yuan He 9, Xin Yang Shan 1, Zhong Cheng 26 and 19, Zhong Yi Ji Tong, Zhong Yi Ze Tai, Zhong Yi Run Da, Zhong Yi Run Jiang, Qiankun02, De Jin 7, Puhai 213, Puhai 215, Da Xin 7, Jiang Yuan Ji 6, Shun Ze 1, Shi Lian Da Chang Jiang 1, Wu Xiang 76, Tian Yi Fa Zhan, Shunyun Zhixing, Yangshanji01, Fei Li Da 1, Fei Li Da 2, Jinyuanronghe and Heng Long 16.

## ZIM schedules: seven more dumps, and the lookup queue

Seven more files: Huai'an, Hefei, Haikou, Guigang, Gao Ming, and two pages of Fuzhou (100 rows and 10 rows, 110 in total, with no overlap). 213 calls.

**Pure ZIM, running totals (no IMO in any file):**
- **Fengcheng Hong Kong Barge (FH7):** 84 ZIM calls in total. This batch adds Haikou, Guigang and Gao Ming (36 calls). Total ports: Beijiao, Doumen, Fangcheng, Fangcun, Haikou, Guigang, Gao Ming.
- **Zhaoqing Hong Kong Barge (ZE9):** 36 ZIM calls in total. This batch adds Haikou and Gao Ming (18 calls).
- **Hengchun 1 (UH2):** 1 ZIM call at Fuzhou (Qingzhou container terminal), 4 January 2027, on the Fuzhou outside feeder. No IMO in any file, and not in the ETA feed.

**Partner-only, excluded:** Xiangyu 101 and Xiangyu 102 (Huai'an); Hong Hao 5, Jia Xing 18, De Jin 7, Wan Yuan Yang 1 and Jia Xing 68 (Hefei); Jiang Xin 12 (Fuzhou).

**Lookup queue: mixed ships.** Each has both ZIM and partner calls, so ZIM's status is not settled. These 24 ships are queued for lookup, with the ZIM and partner call counts from the dumps. None has an IMO in the dumps.

| Ship (vessel code) | Ports and line | ZIM / partner calls | Source batch |
|---|---|---|---|
| De Qi 6 (DI6) | Fuzhou outside feeder | 7 / 6 | Fuzhou |
| Xinglong 29 (XL2) | Fuzhou outside feeder | 10 / 11 | Fuzhou |
| Tuo Yuan (YTK) | Fuzhou outside feeder | 10 / 11 | Fuzhou |
| Huaxin 117 (HU7) | Fuzhou outside feeder | 6 / 5 | Fuzhou |
| Shengjiepingan (EJ1) | Fuzhou outside feeder | 6 / 5 | Fuzhou |
| Yinghai 28 (YG4) | Fuzhou outside feeder | 5 / 5 | Fuzhou |
| Xinou 15 (OX2) | Fuzhou outside feeder | 4 / 3 | Fuzhou |
| Xinmingzhou 80 (UX2) | Fuzhou outside feeder | 3 / 2 | Fuzhou |
| Haixiafangzhou (HX8) | Fuzhou outside feeder | 2 / 3 | Fuzhou |
| Huaxin 858 (UX6) | Fuzhou outside feeder | 1 / 1 | Fuzhou |
| Xinmingzhou 88 (XZ4) | Fuzhou outside feeder | 1 / 1 | Fuzhou |
| Lakonia (XZ2) | Lirquen and San Antonio, Chile Callao Express | 2 / 8 | Chile |
| X-Press Mekong (XM4) | Lirquen and San Antonio, Chile Callao Express | 4 / 6 | Chile |
| Yuandaweilai (OQG) | Dalian, Dalian to China Coast | 4 / 3 | Dalian |
| Shungang 2688 (NB4) | Changzhou, Jiangsu to Shanghai | 6 / 5 | Changzhou |

The nine mixed ships from the 16-port batch (EA Breeze, Nina A, Tiger Mate, Tiger Plata, Tiger Gaucho, Log In Endurance, Log In Experience, Ever Cozy and MSC Meline) are in the same queue. Their counts are in the section above.

Next step: look up each ship by name and by call sign, then check the owner and operator. The lookups have not been made yet.

## ZIM schedules: 33 more dumps, Pusan, Kingston and Hong Kong complete

Thirty-three files arrived this round: 16 in the first message, 16 in the second, and one more Kingston page in between. They cover 28 ports. Each file was checked against its own `totalItems`. Three ports have several pages, and all three are now complete:

| Port | Pages | Rows | Total | Status |
|---|---|---|---|---|
| Pusan | 3 | 211 | 211 | complete |
| Kingston | 3 | 253 | 253 | complete (page 1 arrived last) |
| Hong Kong | 2 | 186 | 186 | complete |

Every other port was a single page and complete. Calls were de-duplicated on port, vessel code, ZIM voyage, partner voyage, arrival and direction, so the 2,451 call records behind these counts each count once.

Whether a ship is pure ZIM, mixed or partner-only is decided by vessel code across every dump received so far, not by one batch. Across all dumps: 118 vessel codes have ZIM-only calls, 82 have both ZIM-only and partner calls, and 179 have partner calls only. The first Kingston page changed several counts; for example, Emilia now has 27 ZIM-only calls and Seaboard Sun is now mixed. Counts will move again as more pages arrive, so the queue below is a snapshot.

### Mixed ships to look up

These ships have both ZIM-only and partner calls, and are not named elsewhere in this report. The ships already in the lookup queue (the Fuzhou group, Lakonia, X-Press Mekong, Yuandaweilai, Shungang 2688 and the nine from the 16-port batch) are unchanged and still need lookups.

| Ship | Code | ZIM / partner calls | Ports |
|---|---|---|---|
| ATLANTIC SOUTH | AS6 | 1 / 1 | Pusan |
| CONTI CONQUEST | QO4 | 1 / 3 | Baltimore (MD), Port Everglades (FL), Pusan |
| DONGJIN VENUS | DN3 | 1 / 1 | Pusan, Tokyo |
| EA BARU | FIU | 5 / 11 | Kingston |
| ECO BORA | EB0 | 3 / 1 | Kingston |
| ECO PONENTE | EC0 | 3 / 11 | Barcelona, Casablanca |
| ECO UMANDE | EU7 | 1 / 3 | Kingston |
| ECO ZEPHYR | ZP4 | 3 / 14 | Barcelona, Casablanca |
| EGY FUTURE | EG5 | 22 / 11 | Alexandria, Port Said West |
| ELBTOWER | E2T | 2 / 2 | Kingston, Miami (FL) |
| EVER PRIDE | EFV | 5 / 2 | Thessaloniki |
| GREEN VIEW | BWX | 1 / 3 | Hong Kong |
| GSL EFFIE | LD2 | 1 / 2 | Baltimore (MD), Port Everglades (FL), Pusan |
| HANSUNG WEIHAI | HS9 | 1 / 1 | Pusan |
| HEUNG-A AKITA | QWA | 1 / 2 | Pusan |
| HONOR GLORY | VSA | 10 / 3 | Kobe, Osaka, Pusan |
| HONOR OCEAN | RBH | 13 / 5 | Kobe, Osaka, Pusan |
| ITX EHIME | IE3 | 5 / 5 | Naha, Pusan |
| ITX HIGO | UR4 | 4 / 4 | Pusan |
| JIA DE | ZFY | 1 / 1 | Pusan |
| JONA SOPHIE | HUV | 13 / 13 | Haifa |
| MAERSK NARVIK | MV9 | 1 / 8 | Hakata, Kobe, Moji +3 |
| MAERSK NORESUND | II6 | 1 / 11 | Hakata, Kobe, Moji +3 |
| MAERSK SONGKHLA | KO3 | 2 / 1 | Pusan |
| MAGELLAN STAR | DTQ | 11 / 6 | Kingston |
| MEDKON PERLA | WKE | 9 / 2 | Haifa, Salerno |
| MSC ALBANY | WCA | 1 / 7 | Barcelona, Navegantes (SC), Paranagua (PR) +2 |
| MSC AMALFI | MA3 | 1 / 9 | Barcelona, Navegantes (SC), Paranagua (PR) +2 |
| MSC LICIA X | M3S | 1 / 10 | Barcelona, Navegantes (SC), Paranagua (PR) +2 |
| MSC TORONTO VIII | M2T | 1 / 2 | Baltimore (MD), Port Everglades (FL), Pusan |
| NEW CAMELLIA | NW5 | 2 / 1 | Hakata, Pusan |
| NEWPORT CYPRESS 02 | QNX | 20 / 1 | Phnom Penh |
| OSAKA VOYAGER | OS5 | 1 / 1 | Pusan |
| PEGASUS GLORY | PG5 | 4 / 5 | Pusan |
| PEGASUS PETA | PP1 | 5 / 5 | Pusan |
| POS SHANGHAI | PH4 | 4 / 2 | Gwangyang, Pusan |
| POS YOKOHAMA | YPK | 9 / 2 | Pusan, Tokyo, Yokohama |
| ROTTERDAM TRADER | TS5 | 2 / 1 | Kobe, Pusan |
| SEABOARD SUN | SAY | 12 / 14 | Georgetown - Grand Cayman, Kingston, Montego Bay |
| SINOKOR NIIGATA | GKW | 2 / 2 | Pusan |
| STAR VOYAGER | SV1 | 9 / 2 | Pusan, Tokyo, Yokohama |
| TOYAMA TRADER | TT8 | 1 / 1 | Pusan |
| VALOR | VQL | 1 / 9 | Barcelona, Navegantes (SC), Paranagua (PR) +2 |
| VOSTOCHNY VOYAGER | WGL | 2 / 2 | Pusan |
| X-PRESS MOY | XM6 | 1 / 7 | Kingston |

Not looked up. Lookup means searching by name, call sign and IMO, then checking owner and operator, as for the queue above.

### Pure ZIM ships not on our list and not named before

These ships have only ZIM-only calls in every dump, and are not in the CSV. None has an IMO in any dump. The Hong Kong barges and Trouper are unlikely to have IMO numbers; they may need another identifier.

| Ship | Code | ZIM calls | Ports |
|---|---|---|---|
| BEIJIAO HONGKONG BARGE | BJB | 1 | Hong Kong |
| CONTSHIP ART | TP4 | 8 | Kingston |
| CONTSHIP ERA | OE4 | 11 | Haifa, Salerno |
| DP WORLD ROTTERDAM | D1P | 4 | Aarhus, Fredericia |
| EA GATUN | VQX | 1 | Pusan |
| GLORY GUANDONG | GG2 | 3 | Hakata |
| GSL AFRICA | LZH | 4 | Hong Kong |
| HELGOLAND TRADER | FMQ | 6 | Kingston |
| HONG KONG NANSHA BARGE | HDK | 7 | Hong Kong |
| HONG KONG YANTIAN BARGE | HFY | 22 | Hong Kong |
| JI YONG | HR1 | 2 | Pusan, Yokohama |
| MACKENZIE | ZB7 | 2 | Barcelona, Haifa |
| MARTI CARIBS | WTP | 8 | Kingston |
| NAVIOS SUMMER | NA2 | 1 | Mombasa |
| SHUN TAI 18 | UT6 | 5 | Hong Kong |
| STAR COMET | WZZ | 1 | Kingston |
| SUNNY PHOENIX | ZVB | 1 | Hong Kong |
| TAVRIYA 5 | TYI | 8 | Hong Kong |
| TROUPER | TU1 | 1 | Santa Cruz De Tenerife |
| VISITOR | VOV | 6 | Kingston |
| YONG SHUN | OA6 | 1 | Pusan |

### Still needed

- A source address for the schedule dumps, for citation.
- Lookups for the mixed ships above and the pure ZIM ships, one ship at a time.
- Lookups for the ships named in the earlier sections, as before.

## IACS class lookup for every ship in our list

Source: the [IACS Vessels in Class](https://iacs.org.uk/membership/vessels-in-class) file dated 17 December 2026, 87,911 rows. Every ship with an IMO in our data was checked: the 56 rows in the CSV and the other IMOs in this report that pass the IMO check digit. Two of those IMOs are not ZIM ships, KAZIMAH III (9329693) and MINERAL ZIMBABWE (9882475), which the report already excludes; they are left out. That leaves 74 ships.

The file gives class, ship name and survey dates. It does not give operator or owner, so it confirms the IMO, the name and the class, not who runs the ship.

**Result:** 72 of 74 ships have a current class row. Four Star (9280835) is not in the file. Antwerp (9398448) has only a Korean Register row with status "Reassigned" and no reason, so its current society is unclear. By society: DNV 48, Lloyd's Register 11, ABS 5, ClassNK 3, Bureau Veritas 2, RINA 2, Korean Register 1.

**Corrections to the class table above:**
- Ningbo and Tianjin are ABS. Their Korean Register rows were withdrawn in February and March 2026 as transfers of class, so the earlier ABS statement is now confirmed by IACS.
- ZIM Norfolk and ZIM Xiamen are RINA. Their DNV (NV) rows were withdrawn for overdue surveys in February and March 2026, so the "NV/RINA" entries should read RINA.
- ZIM Aries, ZIM Gemini and ZIM Scorpio are Lloyd's Register, delivered, surveyed in 2024. The ABS "Not Classed" result still stands: ABS is not their class society.
- ZIM Thailand (9936513) and ZIM Bangkok (9936525) are ClassNK. This confirms the IMOs; the report had Thailand's as unverified.
- Nestos (9954175) is still Zim Yangtze in IACS. The IMO is confirmed, the new name is not.

**Conflict to resolve:** IMO 9403229 is Jamaica (ZLD) in the schedules, but the IACS name is Zim Luanda (DNV, delivered). Check the name history before any batch uses this IMO.

| Ship | IMO | IACS class | IACS name | Note |
|---|---|---|---|---|
| Antwerp | 9398448 | no current row |  | Only row is KR with status Reassigned, no reason given (latest 31 Mar 2020). Current society unclear |
| Aquamarine | 9968097 | NV | Zim Aquamarine |  |
| Carmel I | 9395927 | NV | CARMEL I | Confirms the IMO. Earlier IACS row named Bermuda |
| Charleston | 9461506 | BV | CHARLESTON | Earlier IACS row named Mediterranean Bridge |
| Condor | 9960552 | NV | Zim Condor |  |
| Danube | 9954151 | NV | Zim Danube |  |
| Four Star | 9280835 | not listed |  | Not in the IACS file |
| Ganges | 9954163 | NV | Zim Ganges |  |
| Hawk I | 9960564 | NV | Zim Hawk |  |
| Jade I | 9968059 | NV | Zim Jade |  |
| Jamaica (ZLD) | 9403229 | NV | Zim Luanda | CONFLICT: IACS name is Zim Luanda, schedules say JAMAICA (ZLD). Check the name history before any batch |
| Jasper | 9968061 | NV | Zim Jasper |  |
| Mississippi | 9954187 | NV | MISSISSIPPI |  |
| Moonstone | 9968073 | NV | Zim Moonstone |  |
| Nestos (ex ZIM Yangtze) | 9954175 | NV | Zim Yangtze | Confirms the IMO. IACS still uses the name Zim Yangtze |
| Ningbo | 9398400 | ABS | Zim Ningbo | KR transfer of class to ABS: KR row withdrawn 19 Feb 2026 (transfer of class to another IACS member); ABS row current |
| Pelican I | 9960526 | NV | Zim Pelican |  |
| San Diego | 9398412 | KR | SAN DIEGO | Earlier IACS row named Zim San Diego |
| Sapphire | 9968011 | NV | Zim Sapphire |  |
| Seagull | 9960538 | NV | Zim Seagull |  |
| Shenzhen | 9461491 | BV | SHENZHEN | Earlier IACS row named Gulf Bridge |
| Tianjin | 9398462 | ABS | TIANJIN | KR transfer of class to ABS: both KR rows withdrawn 27 Mar 2026 (transfer of class to another IACS member); ABS row current |
| Vela | 9406180 | NV | VELA |  |
| Vulpecula | 9430789 | NV | VULPECULA | Earlier IACS row named VULPECULA; no conflict |
| ZIM Alabama | 9677026 | ABS | Zim Alabama |  |
| ZIM Albatross | 9960540 | NV | ZIM ALBATROSS |  |
| ZIM Alexandrite | 9968085 | NV | ZIM ALEXANDRITE |  |
| ZIM Amber | 9967952 | NV | ZIM AMBER |  |
| ZIM America | 9244934 | NV | ZIM AMERICA | current row, status blank in file |
| ZIM Aries | 9963217 | LRS | ZIM ARIES | Lloyd's Register, delivered; survey 24 Jan 2024. ABS shows Not Classed, which means ABS is not the class society |
| ZIM Asia | 9464716 | LRS | ZIM ASIA | Earlier IACS row named Als Ceres |
| ZIM Atlantic | 9440801 | NV | ZIM ATLANTIC |  |
| ZIM Australia | 9366445 | LRS | ZIM AUSTRALIA |  |
| ZIM Baltimore | 9395953 | NV | ZIM BALTIMORE | Earlier IACS row named Navios Felicitas |
| ZIM Bangkok | 9936525 | NKK | ZIM BANGKOK | Confirms the IMO for ZIM Bangkok; first class record for this ship |
| ZIM Canada | 9945485 | LRS | ZIM CANADA |  |
| ZIM China | 9389382 | NV | ZIM CHINA |  |
| ZIM Coral | 9967964 | NV | ZIM CORAL |  |
| ZIM Diamond | 9968047 | NV | ZIM DIAMOND |  |
| ZIM Eagle | 9960502 | NV | ZIM EAGLE |  |
| ZIM Emerald | 9967976 | NV | ZIM EMERALD |  |
| ZIM Falcon | 9960514 | NV | ZIM FALCON |  |
| ZIM Gemini | 9963229 | LRS | ZIM GEMINI | Lloyd's Register, delivered; survey 21 Mar 2024. ABS shows Not Classed |
| ZIM Iberia | 9431719 | NV | ZIM IBERIA | current row, status blank in file |
| ZIM Mount Blanc | 9931111 | NV | ZIM MOUNT BLANC |  |
| ZIM Mount Denali | 9931123 | NV | ZIM MOUNT DENALI |  |
| ZIM Mount Elbrus | 9932529 | NV | ZIM MOUNT ELBRUS |  |
| ZIM Mount Everest | 9931109 | NV | ZIM MOUNT EVEREST |  |
| ZIM Mount Fuji | 9932517 | NV | ZIM MOUNT FUJI |  |
| ZIM Mount Kilimanjaro | 9932490 | NV | ZIM MOUNT KILIMANJARO |  |
| ZIM Mount Olympus | 9932505 | NV | ZIM MOUNT OLYMPUS |  |
| ZIM Mount Rainier | 9931135 | NV | ZIM MOUNT RAINIER |  |
| ZIM Mount Vinson | 9932531 | NV | ZIM MOUNT VINSON |  |
| ZIM New Zealand | 9366471 | LRS | ZIM NEW ZEALAND |  |
| ZIM Norfolk | 9710220 | RINA | ZIM NORFOLK | RINA is the current row. NV rows withdrawn 5 Mar 2026 (survey overdue); earlier name Uasc Al Khor |
| ZIM Opal | 9967988 | NV | ZIM OPAL |  |
| ZIM Pacific | 9440837 | NV | ZIM PACIFIC | Class reinstated 24 Sep 2014 (status Reinstated) |
| ZIM Pearl | 9967990 | NV | ZIM PEARL |  |
| ZIM Ruby | 9968009 | NV | ZIM RUBY |  |
| ZIM Sammy Ofer | 9931094 | NV | ZIM SAMMY OFER |  |
| ZIM Savannah | 9250971 | NKK | Zim Savannah |  |
| ZIM Scorpio | 9963231 | LRS | ZIM SCORPIO | Lloyd's Register, delivered; survey 2 May 2024. ABS shows Not Classed |
| ZIM Shekou | 9322322 | LRS | Zim Shekou |  |
| ZIM Sparrow | 9960497 | NV | Zim Sparrow |  |
| ZIM Spinel | 9968035 | NV | ZIM SPINEL |  |
| ZIM Thailand | 9936513 | NKK | ZIM THAILAND | Confirms the IMO for ZIM Thailand, which was unverified |
| ZIM Topaz | 9968023 | NV | ZIM TOPAZ |  |
| ZIM USA | 9945473 | LRS | ZIM USA |  |
| ZIM Vancouver | 9322334 | LRS | Zim Vancouver |  |
| ZIM Vietnam | 9244922 | NV | ZIM VIETNAM | current row, status blank in file |
| ZIM Virginia | 9231808 | ABS | ZIM VIRGINIA |  |
| ZIM Wilmington | 9699115 | ABS | ZIM WILMINGTON | ABS, delivered; agrees with the ABS record |
| ZIM Xiamen | 9710232 | RINA | ZIM XIAMEN | RINA is the current row. NV row withdrawn 24 Feb 2026 (survey overdue); earlier name Maira XL |
| ZIM Yokohama | 9322346 | LRS | Zim Yokohama |  |

## IACS names for the lookup queue

These 66 ships have no IMO yet. The IACS file lists ships by name, so each queue name was searched there. **A name match is a candidate, not an identification.** Common names collide, and several names match more than one ship. Each candidate needs an owner or operator check before anything is written.

| Ship | IACS candidates (IMO, class, IACS name) |
|---|---|
| ATLANTIC SOUTH | 9414137 (NV, ATLANTIC SOUTH) |
| CONTI CONQUEST | 9293818 (NV, CONTI CONQUEST) |
| DONGJIN VENUS | 9615339 (KR, DONGJIN VENUS) |
| EA BARU | 9295517 (NV, EA BARU) |
| ECO BORA | 1020629 (ABS, ECO BORA) |
| ECO PONENTE | 9985966 (NV, ECO PONENTE) |
| ECO UMANDE | 9959541 (NV, ECO UMANDE) |
| ECO ZEPHYR | 9985978 (NV, ECO ZEPHYR) |
| EGY FUTURE | 9127538 (NV, EGY FUTURE) |
| ELBTOWER | 9968918 (ABS, ELBTOWER) |
| EVER PRIDE | 9249233 (NKK, EVER PRIDE) |
| GREEN VIEW | none found under this name |
| GSL EFFIE | 9260433 (RINA, GSL EFFIE) |
| HANSUNG WEIHAI | 1056020 (KR, HANSUNG WEIHAI) |
| HEUNG-A AKITA | 9693953 (KR, HEUNG-A AKITA) |
| HONOR GLORY | none found under this name |
| HONOR OCEAN | 9158745 (NKK, HONOR OCEAN) |
| ITX EHIME | 9629407 (NKK, ITX EHIME) |
| ITX HIGO | 9669639 (NKK, ITX HIGO) |
| JIA DE | none found under this name |
| JONA SOPHIE | 9144718 (NV, JONA SOPHIE) |
| MAERSK NARVIK | 9894648 (NKK, MAERSK NARVIK) |
| MAERSK NORESUND | 9894686 (NKK, MAERSK NORESUND) |
| MAERSK SONGKHLA | 9840726 (NKK, MAERSK SONGKHLA) |
| MAGELLAN STAR | none found under this name |
| MEDKON PERLA | 9366457 (BV, MEDKON PERLA) |
| MSC ALBANY | 9619438 (RINA, MSC ALBANY) |
| MSC AMALFI | 9605279 (NV, MSC AMALFI) |
| MSC LICIA X | 1031226 (LRS, MSC LICIA X) |
| MSC TORONTO VIII | 9299525 (NV, MSC TORONTO VIII) |
| NEW CAMELLIA | none found under this name |
| NEWPORT CYPRESS 02 | none found under this name |
| OSAKA VOYAGER | 9329576 (KR, OSAKA VOYAGER) |
| PEGASUS GLORY | 9980708 (KR, PEGASUS GLORY) |
| PEGASUS PETA | 9707522 (KR, PEGASUS PETA) |
| POS SHANGHAI | 9415985 (KR, POS SHANGHAI) |
| POS YOKOHAMA | 9164603 (KR, POS YOKOHAMA) |
| ROTTERDAM TRADER | 9255751 (PRS, ROTTERDAM TRADER) |
| SEABOARD SUN | 9014030 (RINA, SEABOARD SUN) |
| SINOKOR NIIGATA | 9209908 (KR, SINOKOR NIIGATA) |
| STAR VOYAGER | 9754795 (KR, STAR VOYAGER); 9968334 (NKK, STAR VOYAGER) |
| TOYAMA TRADER | 9968114 (KR, TOYAMA TRADER) |
| VALOR | 9258179 (NV, VALOR); 9628154 (NV, VALOR); 9993717 (BV, VALOR) |
| VOSTOCHNY VOYAGER | 9329590 (KR, VOSTOCHNY VOYAGER) |
| X-PRESS MOY | 9629419 (NV, X-PRESS MOY) |
| BEIJIAO HONGKONG BARGE | none found under this name |
| CONTSHIP ART | 9664275 (RINA, CONTSHIP ART) |
| CONTSHIP ERA | 9507702 (RINA, CONTSHIP ERA) |
| DP WORLD ROTTERDAM | 1037218 (ABS, DP WORLD ROTTERDAM) |
| EA GATUN | 9395109 (ABS, EA GATUN) |
| GLORY GUANDONG | 9742039 (NKK, GLORY GUANDONG) |
| GSL AFRICA | none found under this name |
| HELGOLAND TRADER | none found under this name |
| HONG KONG NANSHA BARGE | none found under this name |
| HONG KONG YANTIAN BARGE | none found under this name |
| JI YONG | 9117820 (KR, JI YONG) |
| MACKENZIE | 9703588 (BV, MACKENZIE); 9973688 (NV, MACKENZIE) |
| MARTI CARIBS | 9675834 (LRS, MARTI CARIBS) |
| NAVIOS SUMMER | 9308003 (NV, NAVIOS SUMMER) |
| SHUN TAI 18 | none found under this name |
| STAR COMET | 9242596 (RINA, STAR COMET) |
| SUNNY PHOENIX | 9227027 (NV, SUNNY PHOENIX) |
| TAVRIYA 5 | none found under this name |
| TROUPER | 9326952 (NV, TROUPER) |
| VISITOR | 9297606 (NV, VISITOR) |
| YONG SHUN | 9528419 (BV, Yong Shun) |

Next: confirm the candidates with an owner or operator source, then look up the rest by name.

## QuickStatements batch: new sourced lines (30 Dec 2026)

The file `reports/next_quickstatements.txt` now has 32 commands. The first 12 are the earlier ZIM Virginia and Costamare lines. The 20 below fill fields that Wikidata lacks, each with a register reference. Gross tonnage, deadweight, length and build year are added only where Wikidata has none. Lint reports 0 errors; preview reports 0 failing lines. Wikidata was rate-limited during the preview, so re-run it before handing the batch over.

| Ship | IMO | Wikidata item | Property added |
|---|---|---|---|
| ZIM Shekou | 9322322 | Q83488955 | MMSI |\n| ZIM Shekou | 9322322 | Q83488955 | deadweight |\n| ZIM Australia | 9366445 | Q83637752 | deadweight |\n| Carmel I | 9395927 | Q84264552 | MMSI |\n| Tianjin | 9398462 | Q83632377 | deadweight |\n| Jamaica (ZLD) | 9403229 | Q85981943 | MMSI |\n| ZIM Alabama | 9677026 | Q83631850 | MMSI |\n| ZIM Alabama | 9677026 | Q83631850 | deadweight |\n| ZIM Norfolk | 9710220 | Q84264112 | MMSI |\n| ZIM Xiamen | 9710232 | Q84264116 | MMSI |\n| ZIM Thailand | 9936513 | Q141256307 | call sign |\n| ZIM Thailand | 9936513 | Q141256307 | gross tonnage |\n| ZIM Thailand | 9936513 | Q141256307 | deadweight |\n| ZIM Thailand | 9936513 | Q141256307 | length overall |\n| ZIM Thailand | 9936513 | Q141256307 | build year |\n| Nestos (ex ZIM Yangtze) | 9954175 | Q138034855 | MMSI |\n| Nestos (ex ZIM Yangtze) | 9954175 | Q138034855 | gross tonnage |\n| Nestos (ex ZIM Yangtze) | 9954175 | Q138034855 | deadweight |\n| Nestos (ex ZIM Yangtze) | 9954175 | Q138034855 | length overall |\n| Nestos (ex ZIM Yangtze) | 9954175 | Q138034855 | build year |

Not added: Virginia's deadweight, which is already in the earlier batch. RINA data is not used, because the two Leonardo links could not be matched to ships. The ships with no Wikidata item are not changed.

## Partner ships: VesselFinder and EU MRV

The schedules list 261 vessel codes on partner voyages (a sailing by another line's ship shown on ZIM's schedule). Each name was searched on VesselFinder, one ship every 10 seconds, and matched by exact name. The full table is `reports/partner_ships.csv`, with 261 rows and 34 columns, including the IMO, MMSI, call sign, flag, year built, GT, DWT, last AIS time and the MRV company.

| VesselFinder result | Ships |
|---|---|
| Matched on exact name | 196 |
| Matched, but not a container ship | 9 |
| Ambiguous: two exact names (NEW CAMELLIA) | 1 |
| Not found | 55 |

- **IMO found for 197 of 261 ships.** Every match gives an IMO from the VesselFinder detail page.
- **EU MRV matched 91 ships** (2024 or 2025 reports), giving the port of registry and the company that holds the Document of Compliance (DoC). The DoC company is a manager, not necessarily the operator, so it is not written to Wikidata.
- **One name changed:** MSC COTE D'IVOIRE is MSC COTE DIVOIRE on AIS.
- **Not found on VesselFinder (55 ships):** DA XIN 7, DE FENG 201, DE JIN 7, DE QI 6, FEI LI DA 1, FEI LI DA 2, HAIXIAFANGZHOU, HENG LONG 16, HONG HAO 5, HUAXIN117, HUAXIN858, JIA XING 18, JIANG XIN 12, JIANG YUAN JI 6, JINYUANRONGHE, LING YUN HE, LOG IN ENDURANCE, LOG IN EXPERIENCE, LOG-IN PANTANAL, MEKONG 20, NEW MINGZHOU 60, NEWPORT CYPRESS 02, PUHAI213, PUHAI215, PURUIYONGHANG, QIANKUN02, RONG MAO 3, SHENGJIEPINGAN, SHI LIAN DA CHANG JIANG 1, SHUNGANG2688, SHUNYUNZHIXING, TIAN YI FA ZHAN, TUO YUAN, WAN YUAN YANG 1, WU XIANG 76, XIANGYU101, XIANGYU102, XIN YANG SHAN 1, XIN YUAN HE 9, XINGLONG29, XINMINGZHOU80, XINMINGZHOU88, XINOU15, XIU HONG, YANGSHANJI01, YINGHAI28, YUANDASHIDAI, YUANDAWEILAI, ZHONG CHENG 19, ZHONG CHENG 26, ZHONG GU DI ZHONG HAI, ZHONG YI JI TONG, ZHONG YI RUN DA, ZHONG YI RUN JIANG, ZHONG YI ZE TAI. Most are Chinese, Vietnamese or Cambodian coastal and river vessels with names that VesselFinder does not index under the schedule spelling. Each needs a search by IMO or a corrected name.
- **Not container ships:** CAMPECHE BAY, SEABOARD SUN, GLS 07, LONG SON 02, MEKONG 22, MEKONG 28, NEWPORT CYPRESS 96, PHUOC LONG 6 and SHUN ZE 1 are a general cargo ship, a Ro-Ro, or a fishing vessel. They are probably wrong matches or feeder vessels, so check them before use.
- **Not added to the QuickStatements batch.** Partner ships are not ZIM ships. A partner ship joins the list only once a charter or operator source says so.

## ABS owner tab: five screenshots (30 Dec 2026)

ABS's owner tab gives the registered owning company for each classed ship. The five pages below were read from screenshots. ABS still shows Panda 006 as "Classed" and "In Operation", so ABS does class it, and the owner tab was not empty. The EU MRV cross-check uses the 2024 and 2025 reports.

| Ship | IMO | ABS registered owning company | ABS flag, port | MRV company (2024 / 2025) | Notes |
|---|---|---|---|---|---|
| NINGBO | 9398400 | ZIM INTEGRATED SHIPPING SERVICES LTD. | Liberia, Monrovia | ZIM NINGBO LP / ZIM NINGBO LP | Owner is the operating company, not a single-ship LP. |
| TIANJIN | 9398462 | ZIM TIANJIN LP | Liberia, Monrovia | ZIM TIANJIN LP / ZIM TIANJIN LP | Single-ship LP. Not added as owner under the rules. |
| PANDA 006 (ZIM Alabama on our list) | 9677026 | KEA MARITIME CORP. | Liberia, Monrovia | KEA MARITIME CORPORATION / KEA MARITIME CORPORATION | KEA was already the DoC holder in the 2024 report, so the ABS owner does not show a recent sale. Its 2025 CO2 total is about double the 2024 total. Whether ZIM still operates the ship is not settled by these sources. |
| ZIM VIRGINIA | 9231808 | YMIR INTERNATIONAL LIMITED | Israel, Haifa | ZIM Integrated Shipping Services / same | Single-ship company. Not added as owner under the rules. Its operator statement is already in the QS batch. |
| ZIM WILMINGTON | 9699115 | SELENE RO LTD | Singapore | not in the 2024 or 2025 MRV files scanned | Single-ship company. Not added as owner under the rules. |

Still open from ABS: ZIM Aries 9963217, ZIM Gemini 9963229 and ZIM Scorpio 9963231 need their owner tabs. Owner data from ABS is recorded here only. Under the fleet-review rules, owners are ignored for the operator list, and single-ship companies are not added as owners.

## Global Ship Lease: ZIM-chartered ships (company fleet page, 30 Sep 2026)

Global Ship Lease's "Ships & Contract Cover" page is dated as of 30 September 2026, so it is newer than the Q1 2026 results PDF (31 March 2026). The live page refuses automated access ("Access Denied"), so these figures come from the copy the user uploaded. The page gives no IMO numbers.

| Ship (GSL name) | TEU | Built / yard | Flag (GSL) | Charterer | Earliest / latest charter expiry | Matches on our list |
|---|---|---|---|---|---|---|
| ZIM Norfolk | 9,115 | 2015 / Hanjin | Liberia | ZIM | 2Q32 / 4Q32 | RINA 9710220 ZIM NORFOLK, by name |
| ZIM Xiamen | 9,115 | 2015 / Hanjin | Liberia | ZIM | 3Q32 / 4Q32 | RINA 9710232 ZIM XIAMEN, by name |
| GSL Valerie | 2,824 | 2005 / Hyundai | Liberia | ZIM | 2Q27 / 3Q27 (from Q1 PDF) | Not on our list; IMO 9315874 found on VesselFinder (see below) |

- The page notes that ZIM Norfolk and ZIM Xiamen were forward extended for 60 to 63 months, with the extensions expected to start between 2Q and 3Q 2027.
- Under the fleet-review rules a chartered-in ship joins its operator's list. GSL Valerie is therefore a candidate to add to ZIM's list. Its IMO is needed first (the page doesn't give one).
- The page says GSL sold Manet, Kumasi, Julie and Ian H in 2Q 2026, and that Manet was delivered to its buyer on 4 November 2026. None of the four is chartered to ZIM.
- The Norfolk and Xiamen IMOs are matched by name only; GSL gives no IMO on the page.

### GSL Valerie: VesselFinder particulars (IMO 9315874)

The VesselFinder detail page (https://www.vesselfinder.com/vessels/details/9315874), read 30 Dec 2026, gives:

- **IMO 9315874, MMSI 636018693, call sign A8JM3.** Name GSL VALERIE, container ship, flag Liberia.
- **Built 2005.** Length overall 221.00 m, beam 30.00 m, gross tonnage 28,927, deadweight 39,418 t. The page gives no TEU, builder or registered owner or manager (those fields are empty or behind the paywall).
- **Former names on VesselFinder's history:** VALERIE SCHULTE (2006), KOTA PEMIMPIN (2005).
- **Last AIS position:** 26 Dec 2026, 05:16 UTC, under way in South East Asia.
- **Not in the EU MRV reports for 2024 or 2025.**

Wikidata already has an item for this IMO: **Q105333908 (GSL Valerie)**. It has the Liberian flag with no reference, the generic class "ship", and no operator. It is not in `zim.csv`. So no new item is needed. Ten sourced lines now update Q105333908 in `reports/next_quickstatements.txt`:

- Instance of container ship (Q17210), from VesselFinder.
- Operator ZIM (Q203386), from the GSL page, which names ZIM as charterer. Under the rules a chartered-in ship joins its operator's list. This is a current change that the user should read in the preview: operator goes from none to ZIM.
- Official name "GSL Valerie", from the GSL page.
- Call sign A8JM3, MMSI 636018693, gross tonnage 28,927, deadweight 39,418 and length overall 221.00 m, all from VesselFinder.
- Build year 2005 (year precision, from VesselFinder).
- A reference added to the existing Liberian flag statement, from VesselFinder.

Lint: 42 commands, 0 errors. Preview: 0 failing lines. Not added: a builder, because the GSL page says only "Hyundai" and does not name the yard, and the owner, because a leasing company is not added as an owner.

## Korean Register screenshot: ANTWERP (IMO 9398448)

The Korean Register (KR) record for ANTWERP, from a screenshot the user provided, resolves the open Antwerp items in the report.

| Field | KR record | Our data / Wikidata |
|---|---|---|
| Official number / signal letters | 14220 / A8SI6 | CSV and Wikidata call sign A8SI6 (matches) |
| Owner | ZIM Antwerp LP | Single-ship LP, so not added as owner under the rules |
| Manager | ZIM Integrated Shipping Services Ltd. | Operator company |
| Port of registry / flag | Monrovia / Liberia | Liberia |
| Class notations | KRS1, KRM1 (container ship; ERS, CLEAN1, IWS, BWT, HVSC, UMA) | IACS row shows "Reassigned" for KR. The KR record itself still shows KRS1 and KRM1, so the class status is unresolved. |
| Gross tonnage | 113,980 (ITC gross 113,980.00) | Wikidata has both 113,980 and 114,044 (the CSV shows 114,044). KR supports 113,980. |
| Net on ITC / deadweight | 58,784 / 116,440 | Wikidata DWT 116,440 (matches) |
| Overall length | 349.00 m (registered 337.12 m, rule 335.80 m) | Not in Wikidata |
| Shipbuilder / place / built | HD Hyundai Samho Co., Ltd., Mokpo, built 16 Dec 2009 (hull S346; keel laid 30 Mar 2009; launched 13 Jun 2009) | Build year not in Wikidata. KR gives the 2009 date, which is a sourced candidate for P793 / P585. |
| Engine builder | HD Hyundai Heavy Industries Co., Ltd. (Ulsan) | Not in Wikidata |

What this means for the batch:
- **Gross tonnage conflict:** KR says 113,980. Wikidata has two values (113,980 and 114,044). The old value should be reviewed and removed by the user; I have not added or removed any statement.
- **Build year:** the KR record gives a sourced build date (16 Dec 2009) that Wikidata doesn't have. A new P793 / P585 line could be drafted from it.
- **Class status:** the IACS row for KR says "Reassigned", but the KR record still shows KRS1 and KRM1. Neither source settles it alone.

## Twelve tracker ships: register checks (30 Dec 2026)

A MarineVesselTraffic page listed 44 ZIM container ships. Twelve of its IMOs are not in our 74-ship register data or in `zim.csv`. The IMOs are in the roster file `/tmp/claude-0/s/529788656044/scratchpad/new12_imos.txt`. Each was checked in the US Coast Guard PSIX, VesselFinder (AIS name, flag), EU MRV (2024 and 2025), DNV, and Wikidata. The tracker's names are not register names for most of them, so the tracker list is only a lead.

The fleet-review rule is that a ship joins the list only when a source says ZIM operates it. None of the 12 has a ZIM operator statement on Wikidata yet.

| Tracker name | IMO | PSIX (newest cert) | VesselFinder: name, flag, GT, built | EU MRV 2024 / 2025 | Wikidata item, operator | Verdict |
|---|---|---|---|---|---|---|
| ZIM Rotterdam | 9398450 | ROTTERDAM, Liberia (2026) | ROTTERDAM, Liberia, 113,980, 2010, call sign A8SI8 | ROTTERDAM, ZF ROTTERDAM LP, Monrovia / same | Q83592471 "Zim Rotterdam", none | Probably ZIM. Per-ship ZF LP owner, same pattern as ZIM Antwerp LP; GT and call sign series match the ZIM Antwerp KR record. Needs an operator source. |
| ZIM Shanghai | 9305570 | SHANGHAI, Malta (2026) | SHANGHAI, Malta, 109,149, 2006 | **ZIM SHANGHAI**, RENA Maritime, Valletta / SHANGHAI, same | Q1024166, COSCO Shipping Lines | Probably ZIM in 2024 (MRV uses the ZIM name). Wikidata says COSCO. Needs a current operator source. |
| ZIM Yantian | 9305582 | YANTIAN I, Malta (2022) | YANTIAN I, Malta, 109,149, 2006 | **ZIM YANTIAN**, Marina Maritime, Valletta / no 2025 row | Q52375137, COSCO Shipping Lines | Probably ZIM in 2024. Wikidata says COSCO. Needs a current operator source. |
| ZIM Monaco | 9389708 | ZIM MONACO, Malta (2021) | MONACO, Malta, 40,030, 2009 | MONACO, Danaos Shipping, Valletta / same | No Wikidata item | Conflict. ZIM name only in a 2021 PSIX record; MRV names Danaos. Not added. |
| ZIM Tampa | 9196840 | ZIM TAMPA, Liberia (2021) | TAMPA I, Liberia, 74,661, 2000 | TAMPA I, Achilleas Maritime, Monrovia / same | Q83488297, COSCO Shipping Lines | Conflict. ZIM name only in a 2021 PSIX record; MRV names Achilleas. Not added. |
| ZIM Qingdao | 9318163 | ZIM QINGDAO, Israel (2022) | QINGDAO STAR, Marshall Islands, 39,854, 2006 | QINGDAO STAR, Chartworld Shipping, Majuro / no 2025 row | Q105764351 "Zim Qingdao", none | Conflict. PSIX and VesselFinder give different flags and names. Not added. |
| ZIM Europe | 9189354 | ZIM EUROPE, Liberia (2023) | MSC MATERA VI, Liberia, 66,526, 2000 | none | Q52347133 "MSC Matera VI", MSC | Conflict. AIS and Wikidata say MSC. The ZIM name is from a 2023 PSIX record. Not added. |
| ZIM Haifa | 9218650 | TORRANCE, Liberia (2025) | TORRANCE, Liberia, 65,792, 2001 | none | Q83489284, none | No ZIM name in any register. Not added. |
| ZIM Hong Kong | 9290567 | SANTA LORETTA, Germany (2026) | SANTA LORETTA, Germany, 107,849, 2005 | none | Q6717715, CPO Containerschiffreederei | Not ZIM. |
| ZIM Newark | 9290555 | SANTA LINEA, Germany (2026) | SANTA LINEA, Germany, 107,849, 2005 | none | Q6717719 labelled "ZIM Newark", CPO | Not ZIM. The Wikidata label "ZIM Newark" is on a CPO-operated item and needs checking. |
| ZIM Kingston | 9389693 | KINGSTON, Malta (2024) | KINGSTON, Malta, 40,030, 2008 | KINGSTON, Danaos, Valletta / same | Q85978601, Ocean Network Express | Not ZIM. |
| ZIM Pusan | 9200706 | ESL MUNDRA, Liberia (2025) | ESL MUNDRA, Liberia, 66,278, 2000 | ESL MUNDRA, Conti Croce, Germany / no 2025 row | Q52349107, Hapag-Lloyd | Not ZIM. |

Summary:
- **Probably ZIM, needs an operator source:** ZIM Rotterdam (9398450), ZIM Shanghai (9305570) and ZIM Yantian (9305582).
- **Name conflicts or an old PSIX name only:** ZIM Europe (9189354), ZIM Qingdao (9318163), ZIM Tampa (9196840) and ZIM Monaco (9389708).
- **Not ZIM by any source:** ZIM Haifa (9218650), ZIM Hong Kong (9290567), ZIM Newark (9290555), ZIM Kingston (9389693) and ZIM Pusan (9200706).

Notes:
- PSIX records are not cleared when a ship changes name, so the ZIM names from 2021 to 2023 may be out of date.
- DNV has a record for 7 of the 12 (ISM, ISPS, MLC services only). None is a DNV class record.
- No QuickStatements lines are drafted for these 12. Lines need an operator source first, and the three "probably ZIM" ships are the only ones that could be drafted.

## IMO GISIS: ZIM search and four ship records (30 Dec 2026)

Source: IMO GISIS public ship particulars, updated 30 Dec 2026, from the user's upload. The advanced search "ship name starts with ZIM" gave 76 results. Its rows have no IMO numbers, so matching was by name, gross tonnage and build year. Four detail pages (IMO 9280835, 9963217, 9963229, 9963231) and the company search for ZIM Integrated Shipping Services (company number 0177302) were also uploaded.

### The four detail pages

| Ship | IMO | Flag (GISIS) | Call sign | MMSI | Built | GT | Registered owner (GISIS) | Status and notes |
|---|---|---|---|---|---|---|---|---|
| Four Star (ex Zim Barcelona) | 9280835 | Palau (2019); Israel (2004); Malta (2004) | T8A3158 | none | 2004-04 | 53,453 | Greatwave Investment Holdings (BVI), from 2019-04-05 | **Broken up, effective 2019-04-20.** Not an active ZIM ship. |
| ZIM Aries | 9963217 | Liberia (2024-01) | 5LLF5 | 636022953 | 2024-01 | 74,763 | Solt Holding Liberia 28 SA; c/o ZIM Integrated Shipping Services, Haifa | In service from 2024-01-24. No Wikidata item. |
| ZIM Gemini | 9963229 | Liberia (2024-03) | 5LLF7 | 636022955 | 2024-03 | 74,763 | Solt Holding Liberia 29 SA; c/o Eastern Pacific Shipping, Singapore | In service from 2024-03-21. No Wikidata item. |
| ZIM Scorpio | 9963231 | Liberia (2024-05) | 5LLF8 | 636022956 | 2024-05 | 74,763 | Solt Holding Liberia 30 SA; c/o ZIM Integrated Shipping Services, Haifa | In service from 2024-05-02. No Wikidata item. |

- **Four Star should come off ZIM's list.** Wikidata item Q52354063 still lists ZIM as operator and owner, and zim.csv still lists the ship because it has no end date. A demolition date of 2019-04-20 (GISIS) and an end date for the operator statement are needed on the item.
- **Aries, Gemini and Scorpio** each have a single-ship registered owner. Under the rules those owners are not added. Their operator statements need a source before any line is drafted.
- **ZIM Wilmington** (9699115) is 94,784 GT, built 2014, Singapore flag, owner Selene RO Ltd, from the name match in the search results. No IMO detail page was uploaded.

### Name matches that are not the same ship
- **ZIM Yokohama** (1972, 26,270 GT, Malta) is not IMO 9322346, which is about 39,906 GT.
- **ZIM Qingdao** (1972, 26,270 GT, Malta) is not IMO 9318163.
- **ZIM Asia, Atlantic, Iberia and Pacific** each have a 1996 or 1997 entry (41,507 GT) as well as the 2009 or 2010 ship of the same name. The 1996 and 1997 ships are separate and are not on our list.

### GISIS ZIM names not on our lists
1. **Older ZIM-owned ships, built 1996–1997, 41,507 GT, Liberia:** ZIM Asia, ZIM Atlantic, ZIM Pacific, ZIM Iberia and ZIM Jamaica. Each is owned by a ZIM "Maritime Ltd" company. No IMO numbers are in the search results, so their status (sold, scrapped or still trading) is unknown.
2. **Future ships, 105,674 GT, Marshall Islands, built 2027 or 2028:** ZIM Apex, Breakthrough, Crest, Edge, Excellence, Frontier, Genesis, Horizon, Inspiration and Momentum. Each has a single-ship "Owning Co Ltd" as owner. These are future ships, so they're not in the CSV. A ZIM operator source is needed.
3. **Built 2015, owner unknown:** ZIM Amsterdam (108,000 GT), ZIM Brittania (108,000 GT) and ZIM Hamburg (107,940 GT). Flag is unknown.
4. **Historic ZIM company ships, mostly pre-1980:** ZIM California, New York, Elat, Venezia, Colombo, Port Said, and the older Qingdao and Yokohama names. The company search lists about 15 ZIM-company ships of this age. None is current.
5. **Not container ships (excluded):** Zimbru 4, Zimbrul, Zimbrul 2, Zimbrul 3, Zimcar and Zimic.

### Matches confirmed by GISIS
The name, gross tonnage and build year match our list for: ZIM Albatross, Alexandrite, Amber, America, Asia (2010), Atlantic (2009), Australia, Baltimore, Canada, China, Coral, Diamond, Eagle, Emerald, Falcon, Iberia (2009), the nine ZIM Mount ships, New Zealand, Norfolk (94,416 GT), Opal, Pacific (2009), Pearl, Ruby, Sammy Ofer, Spinel, Topaz, USA, Vietnam, Virginia (53,453 GT) and Xiamen (94,416 GT).

Bangkok (118,523 GT, 2023) and Thailand (118,523 GT, 2022) have owners that are Thai companies (Thitti Bhum and Santi Bhum). Those are the GISIS values that our list lacks.

## Register lookups: what each register returned

Every ship with an IMO in our data was looked up in each register that could be queried without a login or a CAPTCHA. The IMOs are the 74 in the [IACS list](https://iacs.org.uk/membership/vessels-in-class) section above. The 66 queue ships have no IMO, so no register could be searched for them.

| Register | Ships searched | Records found | How it was searched | Notes |
|---|---|---|---|---|
| [DNV vessel register](https://vesselregister.dnv.com) | 48 DNV-class ships | 48 | Automatic, by IMO | Owner, manager, yard, dimensions, flag, call sign. Carmel I and Mississippi were added this round. The register answered without a sign-in this time |
| [US Coast Guard PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) | 74 | 74 | Automatic, by IMO | Call sign, flag, convention length and breadth, tonnage, dead weight. Records are never cleared, so the flag and certificate dates need checking |
| [ITU MARS](https://mmsapp.itu.int/mmsapp/ShipStation/list) | 74 | 45 | Automatic, by IMO | MMSI and call sign. The 29 without a record are not in the ITU list |
| [Bureau Veritas fleet search](https://marine-offshore.bureauveritas.com/bv-fleet/) | 2 | 2 | Automatic, by IMO; plus the ZIM search (24 results on one page, uploaded) | Flag, ship type and status only |
| [ClassNK](https://www.classnk.or.jp/register/regships/regships.aspx) | 3 | 3 | Manual: ship record, from screenshots supplied | Owner, management company, tonnage, dimensions, build date and yard. The automatic IMO search returned no result |
| [ABS Record](https://absrecord.eagle.org) | 8 | 8 | Manual: details pages, from screenshots supplied | Class, call sign, flag, official number, port, builder, dates, dimensions, tonnage. The Owner tab is still needed. The ABS search asks for a CAPTCHA, so this was not automated |
| [Lloyd's Register public search](https://www.lr.org/en/about-us/who-we-are/lr-ships-in-class/) | 12 | 11 | Automatic, by IMO (public search, no login or CAPTCHA) | IMO, name, class status, registered owner, build date, flag and type. The ClassDirect record (classification and survey detail) is behind a paywall. Four Star returned nothing by IMO |
| RINA register (Leonardo pages) | 2 | 2 | Manual: from screenshots supplied | Owner, flag, call sign, tonnage, shipyard. Norfolk's DWT is shown two ways in the record |
| [Korean Register](https://www.krs.co.kr/eng/) | 2 | 2 | Manual: ship record, from screenshots supplied | Owner, manager, tonnage, dimensions, builder. Survey status needs the shipowner's consent |

## Manual register lookups

Each register below lists the ships that need a manual lookup in that register, and what is still missing for each ship. Look each ship up by IMO. Where the register has a name search, try the former names listed in the table in the last section.

### ABS Record

[ABS Record](https://absrecord.eagle.org). The five ABS-classed ships are listed first, followed by Aries, Gemini and Scorpio. ABS holds records for those three but shows them as Not Classed, and IACS gives them to Lloyd's Register. The ABS details for all eight ships are in the table below. The Owner tab is still needed for every ship in this list

| Ship | IMO | Missing information |
|---|---|---|
| Ningbo | 9398400 | owner, manager (register) |
| Tianjin | 9398462 | owner, manager (register) |
| ZIM Alabama | 9677026 | operator (Wikidata), owner, manager (register) |
| ZIM Virginia | 9231808 | owner, manager (register) |
| ZIM Wilmington | 9699115 | operator (Wikidata), owner, manager (register) |
| ZIM Aries | 9963217 | operator (Wikidata), manager (register) |
| ZIM Gemini | 9963229 | operator (Wikidata), manager (register), length overall, breadth |
| ZIM Scorpio | 9963231 | operator (Wikidata), manager (register), length overall, breadth |

### ABS details from screenshots

Source for each row: the ABS Record details page for that IMO, from screenshots supplied on 30 Dec 2026. The search link for the sourcing is [ABS Record, search by IMO](https://absrecord.eagle.org/#/absrecord/extSearch?ImoNum=9632208) (the link supplied; it is for IMO 9632208, which is not in our data). Names and flags in the history column are the ABS timeline entries. Where the screenshot text was too small, the value is left out.

| Ship | IMO | ABS class state | ABS class no. | Call sign | Flag | Official no. | Port | Builder (hull) | Built | DWT | GT (ITC) | LOA | Breadth | Previous class | Name history (ABS) | Flag history (ABS) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NINGBO | 9398400 | Classed | 09302257 | A8SI5 | Republic of Liberia | 14219 | Monrovia | HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. (hull S350, contract 03-Jul-2006) | 14-Dec-2009 | 108574 | 91092 | 333.97 | 42.8 | Korean Register of Shipping | NINGBO (08-Dec-2025) | Republic of Liberia (08-Dec-2025) |
| PANDA 006 | 9677026 | Classed | 13247674 | D5DG4 | Republic of Liberia | 15872 | Monrovia | HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. (hull 5674, contract 07-Aug-2012) | 16-Aug-2013 | 80229.3 | 71112 | 270.07 | 42.8 | NOT SPECIFIED | PANDA 006 (14-Apr-2024); ZIM ALABAMA; KEA; MAERSK CERES (dates for the older entries not legible in the screenshot) | Republic of Liberia (16-Aug-2013) |
| TIANJIN | 9398462 | Classed | 10302260 | A8SJ2 | Republic of Liberia | 14224 | Monrovia | HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. (hull S348, contract 03-Jul-2006) | 26-Jul-2010 | 116440 | 113980 | 349.07 | 45.6 | Korean Register of Shipping | TIANJIN (08-Dec-2025) | Republic of Liberia (08-Dec-2025) |
| ZIM ARIES | 9963217 | Not Classed | 24292552 | 5LLF5 | Republic of Liberia | 22953 | Monrovia | HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. (hull 8158) | 24-Jan-2024 | 86950 | 74763 | 272 | 42.8 | OTHER | ZIM ARIES (03-Jun-2024) | Republic of Liberia (03-Jun-2024) |
| ZIM GEMINI | 9963229 | Not Classed | 24293296 | – | Republic of Liberia | 22955 | Monrovia | HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. (hull TBA) | 21-Mar-2024 | 67632 | 74763 | – | – | OTHER | ZIM GEMINI (05-Aug-2024) | Republic of Liberia (05-Aug-2024) |
| ZIM SCORPIO | 9963231 | Not Classed | 24293567 | 5LLF8 | Republic of Liberia | – | Monrovia | HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. (hull 8160) | 02-May-2024 | 86950 | 74763 | – | – | OTHER | ZIM SCORPIO (06-Sep-2024) | Republic of Liberia (06-Sep-2024) |
| ZIM VIRGINIA | 9231808 | Classed | 02112186 | 4XFV | Israel | MS-370 | Haifa | HD HYUNDAI HEAVY INDUSTRIES CO., LTD. (hull 1388, contract 12-Dec-2001) | 30-Aug-2002 | 66685 | 53453 | 294.1 | 32.2 | NOT SPECIFIED | ZIM VIRGINIA (30-Aug-2002) | Republic of Malta (30-Aug-2002); Israel (15-Jan-2003) |
| ZIM WILMINGTON | 9699115 | Classed | 14271227 | 9V9990 | Republic of Singapore | 403722 | Singapore | HYUNDAI SAMHO HEAVY INDUSTRIES CO., LTD. (hull S713, contract 26-Apr-2013) | 31-Jul-2014 | 112196 | 94784 | 299.92 | 48.2 | Det Norske Veritas | ZIM WILMINGTON (05-Jun-2021); SEAMAX NIANTIC (13-Aug-2020); UASC UMM QASR (27-Jan-2017) | Republic of Singapore (08-Jul-2024); Republic of the Marshall Islands (27-Jan-2017) |

Where ABS and the CSV give different figures, see "Figures that disagree" below. Gemini's ABS deadweight (67632) differs from Aries and Scorpio (86950), both on ABS's own record, so check it before using it.

### Lloyd's Register

Lloyd's Register ship register (lr.org). The public search gives the fields in the table below. The class and survey detail is in ClassDirect, which is paywalled, so those fields stay open. The ships below are all classed by LR according to IACS

| Ship | IMO | Missing information |
|---|---|---|
| ZIM Aries | 9963217 | operator (Wikidata), manager (register) |
| ZIM Asia | 9464716 | manager (register), builder / yard |
| ZIM Australia | 9366445 | manager (register), builder / yard |
| ZIM Canada | 9945485 | manager (register), builder / yard, breadth, deadweight |
| ZIM Gemini | 9963229 | operator (Wikidata), manager (register), length overall, breadth |
| ZIM New Zealand | 9366471 | manager (register), builder / yard, breadth |
| ZIM Scorpio | 9963231 | operator (Wikidata), manager (register), length overall, breadth |
| ZIM Shekou | 9322322 | operator (Wikidata), manager (register), builder / yard |
| ZIM USA | 9945473 | manager (register), builder / yard |
| ZIM Vancouver | 9322334 | operator (Wikidata), manager (register), builder / yard |
| ZIM Yokohama | 9322346 | operator (Wikidata), manager (register), builder / yard |

### Lloyd's Register public search

Source: [Lloyd's Register, ships in class](https://www.lr.org/en/about-us/who-we-are/lr-ships-in-class/), searched by IMO on 30 Dec 2026. The public search is limited: the class and survey detail sits in ClassDirect, which is paywalled, so those fields are not filled here.

| Ship | IMO | LR name | LR class status | LR registered owner | Built (LR) | Flag (LR) | Type (LR) | Note |
|---|---|---|---|---|---|---|---|---|
| Four Star | 9280835 | no result | – | – | – | – | – | Not found by IMO in the public search. Check by name, and check whether the ship is LR-classed |
| ZIM Aries | 9963217 | ZIM ARIES | Classed | Solt Holding Liberia 28 SA | 2024-01-24 | Liberia | Container Ship (Fully Cellular) | registered owner is a single-ship company (leave out of the owner list) |
| ZIM Asia | 9464716 | ZIM ASIA | Classed | Zim Asia LP | 2010-07-26 | Liberia | Container Ship (Fully Cellular) | – |
| ZIM Australia | 9366445 | ZIM AUSTRALIA | Classed | Zim Australia LP | 2007-02-06 | Liberia | Container Ship (Fully Cellular) | – |
| ZIM Canada | 9945485 | ZIM CANADA | Classed | LS-MHL7 Co Ltd | 2022-11-09 | Marshall Islands | Container Ship (Fully Cellular) | registered owner is a single-ship company (leave out of the owner list) |
| ZIM Gemini | 9963229 | ZIM GEMINI | Classed | Solt Holding Liberia 29 SA | 2024-03-21 | Liberia | Container Ship (Fully Cellular) | registered owner is a single-ship company (leave out of the owner list) |
| ZIM New Zealand | 9366471 | ZIM NEW ZEALAND | Classed | Zim New Zealand LP | 2007-07-17 | Liberia | Container Ship (Fully Cellular) | – |
| ZIM Scorpio | 9963231 | ZIM SCORPIO | Classed | Solt Holding Liberia 30 SA | 2024-05-02 | Liberia | Container Ship (Fully Cellular) | registered owner is a single-ship company (leave out of the owner list) |
| ZIM Shekou | 9322322 | SHEKOU STAR | Classed | Armada Shipping Corp | 2007-05-14 | Marshall Islands | Container Ship (Fully Cellular) | LR name differs from our list |
| ZIM USA | 9945473 | ZIM USA | Classed | LS-MHL6 Co Ltd | 2022-10-28 | Marshall Islands | Container Ship (Fully Cellular) | registered owner is a single-ship company (leave out of the owner list) |
| ZIM Vancouver | 9322334 | VANCOUVER STAR | Classed | Union Shipping & Trading Corp | 2007-08-08 | Marshall Islands | Container Ship (Fully Cellular) | LR name differs from our list |
| ZIM Yokohama | 9322346 | YOKOHAMA STAR | Classed | Wellington Marine Investments | 2007-08-20 | Marshall Islands | Container Ship (Fully Cellular) | LR name differs from our list |

### ClassNK

[ClassNK register](https://www.classnk.or.jp/register/regships/regships.aspx). Screenshots of the ClassNK ship record were supplied for these three ships; the details are in the table below. The automatic IMO search returned no result

| Ship | IMO | Missing information |
|---|---|---|
| ZIM Bangkok | 9936525 | MMSI, operator (Wikidata) |
| ZIM Savannah | 9250971 | operator (Wikidata) |
| ZIM Thailand | 9936513 | MMSI, operator (Wikidata) |

### ClassNK details from screenshots

Source: ClassNK ship record, screenshots supplied.

| Ship | IMO | Class no. | Call sign | Flag | Registered owner | Manager | Built | Yard | GT | DWT | LOA | Breadth | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAVANNAH | 9250971 | 020880 | 9HA3804 | Malta | ACTAEA COMPANY LIMITED | DANAOS SHIPPING CO. LTD | 2002-03-07 | Ishikawajima-Harima Heavy Industries Co., Ltd. Kure Shipyard (hull 3151) | 74071 | 74453 | 293.872 | 40.000 | former: SAVANNAH C; ZIM SAVANNAH; PERFORMANCE; MOL PERFORMANCE; TEU 6402 |
| ZIM BANGKOK | 9936525 | 239019 | HSB 8544 | Thailand | THITTI BHUM CO., LTD. | RCL SHIPMANAGEMENT PTE. LTD. | 2023-02-16 | IMABARI SHIPBUILDING CO., LTD. HIROSHIMA SHIPYARD (hull 2713) | 118523 | 137022 | 333.950 | 48.400 | TEU 11714 |
| ZIM THAILAND | 9936513 | 229119 | HSB8290 | Thailand | SANTI BHUM CO., LTD. | RCL SHIPMANAGEMENT PTE. LTD. | 2022-10-28 | IMABARI SHIPBUILDING CO., LTD. HIROSHIMA SHIPYARD (hull 2712) | 118523 | 137022 | 333.950 | 48.400 | – |


### RINA

RINA (rina.org). RINA is the current society for these two ships; NV rows were withdrawn in 2026 for overdue surveys. The details below come from screenshots supplied; the two Leonardo links supplied with them could not be checked against the ships (they return an empty app page)

| Ship | IMO | Missing information |
|---|---|---|
| ZIM Norfolk | 9710220 | operator (Wikidata), manager (register) |
| ZIM Xiamen | 9710232 | operator (Wikidata), manager (register) |

### RINA details from screenshots

Source: RINA Register Book (screenshots supplied; Leonardo pages 21318 and 21319 were supplied with them, mapping to ships not verified)

| Ship | IMO | Class no. | Call sign | Flag | Registered owner | Manager | Built | Yard | GT | DWT | LOA | Breadth | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZIM NORFOLK | 9710220 | 92746 | D5IS4 | Liberia | LAERTIS MARINE LLC | – | 2015 | HHIC-PHIL INC, Subic (building no. NCP0123) | 94416 | 94416 (register field; the additional notation reads DWT 86968.3) | 299.9 | 48.2 | former: UASC AL KHOR; class from 2015-06-12; first entry 2025-06-12 |
| ZIM XIAMEN | 9710232 | 92747 | D5IS6 | Liberia | PENELOPE MARINE LLC | – | 2015 | HHIC-PHIL INC, Subic (building no. NCP0124) | 94416 | 110973 | 299.99 | 48.2 | former: MAIRA XL; class from 2015-08-24; first entry 2025-08-24; additional notation DWT 86968.3 |


### Korean Register

[Korean Register](https://www.krs.co.kr/eng/). San Diego is delivered with Korean Register. Antwerp's Korean Register record still shows KRS1 and KRM1 notations, but IACS lists its KR row as Reassigned with no reason, so its current society is still open. Survey status is only shown to the shipowner

| Ship | IMO | Missing information |
|---|---|---|
| San Diego | 9398412 | none |
| Antwerp | 9398448 | class society, class status |

### Korean Register details from screenshots

Source: Korean Register ship record, screenshots supplied. Survey status is only shown to the shipowner, so it is not included.

| Ship | IMO | Class no. | Call sign | Flag | Registered owner | Manager | Built | Yard | GT | DWT | LOA | Breadth | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANTWERP | 9398448 | – | A8SI6 | Liberia | ZIM Antwerp LP | ZIM Integrated Shipping Services Ltd. | 2009-12-16 | HD Hyundai Samho Co., Ltd., Mokpo (hull S346) | 113980 | 116440 | 349.00 | 45.60 | notation KRS1 (container ship, CLEAN1, ERS, CDG, IHM, LG(F), LI, UMA, BWT, HVSC), KRM1 |
| SAN DIEGO | 9398412 | – | A8SI7 | Liberia | ZIM SAN DIEGO LP | ZIM Integrated Shipping Services Ltd. | 2010-01-31 | HD Hyundai Samho Co., Ltd., Mokpo (hull S351) | 91092 | 108574 | 333.97 | 42.80 | notation KRS1 (container ship, CLEAN1, ERS, CDG, IHM, LI, UMA, PMS, BWT, HVSC), KRM1 |


### Bureau Veritas

[Bureau Veritas fleet search](https://marine-offshore.bureauveritas.com/bv-fleet/). The fleet search gives only flag, type and status. Owner, yard and dimensions need the full record. Particulars for Charleston and Shenzhen are in the table below

| Ship | IMO | Missing information |
|---|---|---|
| Charleston | 9461506 | manager (register) |
| Shenzhen | 9461491 | manager (register) |

### Bureau Veritas search for ZIM

Source: BV fleet search for "ZIM", uploaded as a text file. All 24 results are on one page. The flag column was blank on the page for every row.

| BV code | Ship name | IMO | BV status | BV type | On our list | IACS class |
|---|---|---|---|---|---|---|
| 44157Y | AZIMUT | – | SNC in service | – | no | – |
| 00139D | BOZKURT | 9171371 | Active | General cargo ship | no | – |
| 36450W | CARMEL I | 9395927 | Classed by another class society | – | yes | NV |
| 33624A | CHARLESTON | 9461506 | Active | Container ship | yes | BV |
| 46348F | CONDOR | 9960552 | Classed by another class society | – | yes | NV |
| 38876J | DON ZIMMANI | – | SNC in service | General cargo vessel | no | – |
| 38877K | DON ZIMMANI II | – | SNC in service | General cargo vessel | no | – |
| 47547J | HAWK I | 9960564 | Classed by another class society | – | yes | NV |
| 52871V | KAZIM DADAYLI | 9984417 | Active | Bulk carrier | no | – |
| 24343M | MERKUR ARCHIPELAGO | 9456977 | Classed by another class society | – | no | – |
| 17845Y | MERKUR HORIZON | 9456989 | Classed by another class society | – | no | – |
| 13344G | MSC CANBERRA III | 9102722 | Active | Container ship | no | – |
| 22932D | MSC MATERA VI | 9189354 | Active | Container ship | no | – |
| 45562B | MUHANDIS SOLTAN KAZIMOV | – | Suspended | Dredger | no | – |
| 20609D | NAVIOS AZIMUTH | 9589839 | Classed by another class society | – | no | – |
| 48587P | PELICAN I | 9960526 | Classed by another class society | – | yes | NV |
| 48920B | SEAGULL | 9960538 | Classed by another class society | – | yes | NV |
| 33623Y | SHENZHEN | 9461491 | Active | Container ship | yes | BV |
| 48423L | SK AZIMUTH | 1099876 | Active | Crew boat | no | – |
| 45093R | SPARROW | 9960497 | Classed by another class society | – | yes | NV |
| 49703C | ZIM ALBATROSS | 9960540 | Classed by another class society | – | yes | NV |
| 34776C | ZIM BALTIMORE | 9395953 | Classed by another class society | – | yes | NV |
| 45590G | ZIM EAGLE | 9960502 | Classed by another class society | – | yes | NV |
| 48380P | ZIM FALCON | 9960514 | Classed by another class society | – | yes | NV |

Twelve rows are on our list. The ten that are not Charleston or Shenzhen are classed by DNV (NV) in IACS, and BV shows them as classed by another society, so the two sources agree. Charleston and Shenzhen are BV-classed and active. Eight rows with an IMO are not on our list: Bozkurt, Kazim Dadayli, Merkur Archipelago, Merkur Horizon, MSC Canberra III, MSC Matera VI, Navios Azimuth and SK Azimuth. Their names do not contain ZIM, so the match is probably on a company, which the page does not show, and that company should be checked before any of them is added. Azimut, Don Zimmani, Don Zimmani II and Muhandis Soltan Kazimov have no IMO on the page.

### Bureau Veritas particulars from screenshots

Source: BV ship particulars, screenshots supplied. BV gives the owner, builder and yard number, dimensions and tonnage; the year of build is not on the screenshots.

| Ship | IMO | Register no. | Ex names | Call sign | Flag | Port | Owner | Builder (yard no.) | GT (ITC69) | Net (ITC69) | DWT | LOA | LPP | Breadth | Depth |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHARLESTON | 9461506 | 33624A | ZIM CHARLESTON (2021); MEDITERRANEAN BRIDGE (2017) | 5LVP8 | Liberia | Monrovia | ZF CHARLESTON LP | HD Hyundai Samho (S408) | 91761 | 56159 | 102517 t | 335.63 m | 319 m | 42.8 m | 24.8 m |
| SHENZHEN | 9461491 | 33623Y | ZIM SHENZHEN (2023); GULF BRIDGE (2017) | 5LVB4 | Liberia | Monrovia | ZF SHENZHEN LP | HD Hyundai Samho (S407) | 91761 | 56159 | 102517 t | 335 m | 319 m | 42.8 m | 24.8 m |

Both ships match the CSV on flag, gross tonnage, deadweight and length. The BV owners are named as per-ship LP companies (ZF CHARLESTON LP, ZF SHENZHEN LP); check them against the operator before using them, under the fleet-review rule.


### Not in IACS

Every register. Four Star is not in the IACS file, so its class is unknown. Search each register by IMO and by name

| Ship | IMO | Missing information |
|---|---|---|
| Four Star | 9280835 | class society, class status, owner, manager (register), builder / yard, vessel type |

### DNV

Complete for all 48 DNV-class ships, so there is nothing to look up manually. DNV does not hold records for the other 26 ships.

## Information missing across all ships

The 74 ships with an IMO are checked against 15 fields. "Missing" means no source we have collected gives a value; a value from any source counts as present. The fields and their sources:

| Field | Ships missing it | Sources used | Could still come from |
|---|---|---|---|
| class society | 2 | IACS | Four Star only |
| class status | 2 | IACS | Four Star and Antwerp |
| flag | 0 | CSV, DNV, Coast Guard, ITU, BV | Already complete |
| call sign | 0 | DNV, Coast Guard, ITU | Already complete |
| MMSI | 2 | CSV, ITU | ITU; Equasis |
| operator (Wikidata) | 18 | Wikidata (CSV) | Equasis, company releases, charter reports |
| owner | 6 | DNV | ABS Owner tab, Lloyd's Register, RINA, ClassNK, Korean Register |
| manager (register) | 21 | DNV | As for owner |
| year built | 0 | CSV, DNV, Coast Guard | DNV, Coast Guard, ABS detail page |
| builder / yard | 10 | DNV | DNV; ABS detail page; Lloyd's Register; ClassNK |
| length overall | 2 | CSV, DNV, Coast Guard | CSV, DNV, Coast Guard |
| breadth | 4 | DNV, Coast Guard | DNV, Coast Guard; ABS detail page |
| gross tonnage | 0 | CSV, DNV, Coast Guard | Already complete |
| deadweight | 1 | CSV, DNV, Coast Guard | DNV, Coast Guard, ABS detail page |
| vessel type | 1 | CSV, DNV, BV | Class registers |

### Ships still needing information

Each ship below has at least one field that no source we have collected gives. The Wikidata column says whether the ship has an item (QID) that the QuickStatements batch can update; "no item" means a new item would be needed first. The 66 queue ships without an IMO are not in this list (see "Ships without an IMO").

| Ship | IMO | Wikidata | Class | Missing (count) | Missing fields |
|---|---|---|---|---|---|
| Antwerp | 9398448 | Q84264842 | no current row | 2 | class society, class status |
| Aquamarine | 9968097 | Q143002963 | NV | 0 | – |
| Carmel I | 9395927 | Q84264552 | NV | 1 | operator (Wikidata) |
| Charleston | 9461506 | Q105768286 | BV | 1 | manager (register) |
| Condor | 9960552 | Q135905123 | NV | 0 | – |
| Danube | 9954151 | Q143128037 | NV | 0 | – |
| Four Star | 9280835 | Q52354063 | not listed | 6 | class society, class status, owner, manager (register), builder / yard, vessel type |
| Ganges | 9954163 | Q143128038 | NV | 0 | – |
| Hawk I | 9960564 | Q141256450 | NV | 0 | – |
| Jade I | 9968059 | Q143002950 | NV | 0 | – |
| Jamaica (ZLD) | 9403229 | Q85981943 | NV | 1 | operator (Wikidata) |
| Jasper | 9968061 | Q143002955 | NV | 0 | – |
| Mississippi | 9954187 | no item | NV | 1 | operator (Wikidata) |
| Moonstone | 9968073 | Q143002990 | NV | 0 | – |
| Nestos (ex ZIM Yangtze) | 9954175 | Q138034855 | NV | 1 | operator (Wikidata) |
| Ningbo | 9398400 | Q84264845 | ABS | 2 | owner, manager (register) |
| Pelican I | 9960526 | Q141256447 | NV | 0 | – |
| San Diego | 9398412 | Q84264850 | KR | 0 | – |
| Sapphire | 9968011 | Q143002959 | NV | 0 | – |
| Seagull | 9960538 | Q141256448 | NV | 0 | – |
| Shenzhen | 9461491 | Q83632016 | BV | 1 | manager (register) |
| Tianjin | 9398462 | Q83632377 | ABS | 2 | owner, manager (register) |
| Vela | 9406180 | Q84262091 | NV | 0 | – |
| Vulpecula | 9430789 | Q83641665 | NV | 0 | – |
| ZIM Alabama | 9677026 | Q83631850 | ABS | 3 | operator (Wikidata), owner, manager (register) |
| ZIM Albatross | 9960540 | Q135750600 | NV | 0 | – |
| ZIM Alexandrite | 9968085 | Q143002967 | NV | 0 | – |
| ZIM Amber | 9967952 | Q143002971 | NV | 0 | – |
| ZIM America | 9244934 | Q84260493 | NV | 0 | – |
| ZIM Aries | 9963217 | no item | LRS | 2 | operator (Wikidata), manager (register) |
| ZIM Asia | 9464716 | Q84257824 | LRS | 2 | manager (register), builder / yard |
| ZIM Atlantic | 9440801 | Q52379110 | NV | 0 | – |
| ZIM Australia | 9366445 | Q83637752 | LRS | 2 | manager (register), builder / yard |
| ZIM Baltimore | 9395953 | Q84264551 | NV | 0 | – |
| ZIM Bangkok | 9936525 | no item | NKK | 2 | MMSI, operator (Wikidata) |
| ZIM Canada | 9945485 | Q143003006 | LRS | 4 | manager (register), builder / yard, breadth, deadweight |
| ZIM China | 9389382 | Q84258118 | NV | 1 | builder / yard |
| ZIM Coral | 9967964 | Q143002975 | NV | 0 | – |
| ZIM Diamond | 9968047 | Q143002988 | NV | 0 | – |
| ZIM Eagle | 9960502 | Q135904975 | NV | 0 | – |
| ZIM Emerald | 9967976 | Q143002979 | NV | 0 | – |
| ZIM Falcon | 9960514 | Q143128035 | NV | 0 | – |
| ZIM Gemini | 9963229 | no item | LRS | 4 | operator (Wikidata), manager (register), length overall, breadth |
| ZIM Iberia | 9431719 | Q84261751 | NV | 0 | – |
| ZIM Mount Blanc | 9931111 | Q143002994 | NV | 0 | – |
| ZIM Mount Denali | 9931123 | Q143002995 | NV | 0 | – |
| ZIM Mount Elbrus | 9932529 | Q143003002 | NV | 0 | – |
| ZIM Mount Everest | 9931109 | Q143002992 | NV | 0 | – |
| ZIM Mount Fuji | 9932517 | Q143003001 | NV | 0 | – |
| ZIM Mount Kilimanjaro | 9932490 | Q143002998 | NV | 0 | – |
| ZIM Mount Olympus | 9932505 | Q143002999 | NV | 0 | – |
| ZIM Mount Rainier | 9931135 | Q143002997 | NV | 0 | – |
| ZIM Mount Vinson | 9932531 | Q143003004 | NV | 0 | – |
| ZIM New Zealand | 9366471 | Q105766101 | LRS | 3 | manager (register), builder / yard, breadth |
| ZIM Norfolk | 9710220 | Q84264112 | RINA | 2 | operator (Wikidata), manager (register) |
| ZIM Opal | 9967988 | Q143002983 | NV | 0 | – |
| ZIM Pacific | 9440837 | Q84262001 | NV | 0 | – |
| ZIM Pearl | 9967990 | Q143002982 | NV | 0 | – |
| ZIM Ruby | 9968009 | Q143002984 | NV | 0 | – |
| ZIM Sammy Ofer | 9931094 | Q143002991 | NV | 0 | – |
| ZIM Savannah | 9250971 | Q117023857 | NKK | 1 | operator (Wikidata) |
| ZIM Scorpio | 9963231 | no item | LRS | 4 | operator (Wikidata), manager (register), length overall, breadth |
| ZIM Shekou | 9322322 | Q83488955 | LRS | 3 | operator (Wikidata), manager (register), builder / yard |
| ZIM Sparrow | 9960497 | no item | NV | 1 | operator (Wikidata) |
| ZIM Spinel | 9968035 | Q143002987 | NV | 0 | – |
| ZIM Thailand | 9936513 | Q141256307 | NKK | 2 | MMSI, operator (Wikidata) |
| ZIM Topaz | 9968023 | Q143002985 | NV | 0 | – |
| ZIM USA | 9945473 | Q143003005 | LRS | 2 | manager (register), builder / yard |
| ZIM Vancouver | 9322334 | no item | LRS | 3 | operator (Wikidata), manager (register), builder / yard |
| ZIM Vietnam | 9244922 | Q83488333 | NV | 0 | – |
| ZIM Virginia | 9231808 | Q52350963 | ABS | 2 | owner, manager (register) |
| ZIM Wilmington | 9699115 | no item | ABS | 3 | operator (Wikidata), owner, manager (register) |
| ZIM Xiamen | 9710232 | Q84264116 | RINA | 2 | operator (Wikidata), manager (register) |
| ZIM Yokohama | 9322346 | Q105764479 | LRS | 3 | operator (Wikidata), manager (register), builder / yard |

### Ships without an IMO

The 66 lookup-queue ships have no IMO in any dump, so none of the registers above could be searched for them. The IACS name matches in the section above are candidates only. The Hong Kong barges (Fengcheng, Zhaoqing, and the newer Beijiao, Nansha and Yantian barges), Hengchun 1 and the other queue ships all need an IMO before any register lookup.

### Figures that disagree

Both figures are kept, each with its source, under the rule for conflicting sourced figures. Coast Guard flags are not dated and may be old, so treat them as leads.

| Ship | IMO | Field | Our figure | Register figure | Source of register figure |
|---|---|---|---|---|---|
| Antwerp | 9398448 | deadweight | 116440 | 90269 | Coast Guard |
| Aquamarine | 9968097 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| Ningbo | 9398400 | deadweight | 108427 | 84500 | Coast Guard |
| Shenzhen | 9461491 | flag | Liberia | Hong Kong | Coast Guard (undated) |
| Vela | 9406180 | deadweight | 50420.12 | 56535 | DNV |
| ZIM Albatross | 9960540 | deadweight | 63055 | 69000 | Coast Guard |
| ZIM Asia | 9464716 | deadweight | 54308 | 52360 | Coast Guard |
| ZIM Asia | 9464716 | MMSI | 636021664 | 538090522 | ITU |
| ZIM Australia | 9366445 | flag | Liberia | Marshall Islands | Coast Guard (undated) |
| ZIM Coral | 9967964 | length overall | 272 | 266.82 | Coast Guard (convention length) |
| ZIM Diamond | 9968047 | length overall | 271.98 | 266.82 | Coast Guard (convention length) |
| ZIM Falcon | 9960514 | deadweight | 63027 | 65275 | Coast Guard |
| ZIM Iberia | 9431719 | deadweight | 50300 | 39272 | Coast Guard |
| ZIM Mount Blanc | 9931111 | deadweight | 160978 | 81372 | Coast Guard |
| ZIM Mount Denali | 9931123 | length overall | 366.08 | 360.0 | Coast Guard (convention length) |
| ZIM Mount Denali | 9931123 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| ZIM Mount Vinson | 9932531 | length overall | 366.08 | 360.0 | Coast Guard (convention length) |
| ZIM New Zealand | 9366471 | deadweight | 12900 | 12595 | Coast Guard |
| ZIM New Zealand | 9366471 | flag | Liberia | Marshall Islands | Coast Guard (undated) |
| ZIM Ruby | 9968009 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| ZIM Spinel | 9968035 | flag | Singapore | Hong Kong | Coast Guard (undated) |
| ZIM USA | 9945473 | length overall | 329.85 | 318.79 | Coast Guard (convention length) |
| ZIM USA | 9945473 | flag | Marshall Islands | Hong Kong | Coast Guard (undated) |
| ZIM Vietnam | 9244922 | deadweight | 101939 | 81208 | Coast Guard |
| ZIM Shekou | 9322322 | name | ZIM Shekou | SHEKOU STAR | Lloyd's Register public search (name) |
| ZIM Vancouver | 9322334 | name | ZIM Vancouver | VANCOUVER STAR | Lloyd's Register public search (name) |
| ZIM Yokohama | 9322346 | name | ZIM Yokohama | YOKOHAMA STAR | Lloyd's Register public search (name) |
| Antwerp | 9398448 | gross tonnage | 114044 | 113980 | Korean Register ship record, screenshot supplied (owner and  |

## Closing the gap: target and plan

**Target:** the ZIM 20-F for 2025 (filed 2026) reports **128 ships** at 31 December 2025, and still 128 at 1 March 2026: **115 container ships and 13 car carriers**. It owns 16 container ships and charters 112 (99 container, 13 car carriers).

**Gap:** we have **55** ZIM ships in the data file (Four Star excluded). That leaves **73 missing**: about 60 container ships and all 13 car carriers.

The filing names almost no ships, so each group needs a source that does.

| Group (20-F) | Count | Identified | Lead for the rest |
|---|---|---|---|
| Owned by ZIM | 16 container | None checked | Equasis. The DNV search shows no owner field |
| Seaspan LNG: 10 × 15,000 TEU and 15 × 8,000-class | 25 | 27 Seaspan-managed ships in our list | Check the two extra against the Seaspan fleet list |
| Navios: 5 second-hand and 8 newbuilds (Feb 2022) | 13 | 8 newbuilds, plus ZIM Baltimore | Navios's list also shows Carmel I and Navios Bahamas, both 4,360 TEU. Unverified |
| MPC and HJ Shipbuilding: 6 × 5,500 TEU wide-beam (Mar 2022) | 6 | Danube, Ganges | Four more HJ-built ships. Nestos (ex ZIM Yangtze, HJ yard no. SN00276) is a candidate |
| Kenon affiliate: 3 × 8,000-class LNG (Jan 2022) | 3 | None | ZIM Aries, Gemini and Scorpio: ABS lists them under those names, with IMO numbers, but as Not Classed. Operator still unverified |
| Non-affiliated: 4 × 8,000 TEU scrubber newbuilds (Nov 2024) | 4 | None | Due H2 2026 to H1 2027, so may have no IMO number yet |
| TMS Group / Containers Ventures: 10 × 11,500 TEU LNG (Apr 2025) | 10 | None | Due 2027–28, not in service |
| Short charters, Q4 2025: 20 at 3,000–5,000 TEU, 4 at 9,000 TEU | 24 | None | Not named in the filing |
| Car carriers | 13 | None | Not named in the filing |

**Next steps, in order:**
1. Equasis: search by company "ZIM Integrated Shipping Services" to list every ship it manages. This covers the owned ships too, and needs a login, so please send screenshots.
2. Seaspan, Navios and HJ-built ships: check the candidates above against their fleet lists and Equasis.
3. Kenon-affiliated ships: send the ABS Owner tab for Aries, Gemini and Scorpio, or check them in Equasis.
4. Car carriers: search for ZIM charter announcements and car-carrier owners' fleet lists.
5. Ships not yet delivered: add them only once they have an IMO number, a delivery record and a reference.

Hapag-Lloyd's purchase of ZIM had not closed according to the latest report found (14 December 2026).
