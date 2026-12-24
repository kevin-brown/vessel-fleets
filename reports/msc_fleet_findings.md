# MSC container fleet: findings

Updated 24 December 2026. Batches [91056](https://qs-dev.toolforge.org/batch/91056/), [91080](https://qs-dev.toolforge.org/batch/91080/) and [91272](https://qs-dev.toolforge.org/batch/91272/) have run, and a new `next_quickstatements.txt` for 9 ships is waiting to be run. Batch 91272 (693 commands, the register and scrapping records below) is confirmed on Wikidata.

## How complete the list is

[Alphaliner's Top 100](https://alphaliner.axsmarine.com/PublicTop100/) on 24 December 2026 gives MSC **1,037 ships: 792 owned and 245 chartered**, including WEC Lines and Log-In Logistica. The pull of `data/wikidata/msc.csv` made after batch 91080 has **899** ships, so roughly **138** are still missing. The two counts are not exactly like for like: ours includes a few ro-ro and general cargo ships and excludes WEC.

[Costamare's containership fleet list](https://www.costamare.com/fleet/containership-fleet-list) names its charterers. It added 23 MSC-chartered ships to batch 91080. KOWLOON (2005, 7,471 TEU) is also listed as chartered to MSC but could not be matched to an IMO number. Other lessors added nothing:

- [Seaspan](https://www.seaspancorp.com/operating-fleet/): all 22 ships with MSC names are already covered.
- [Danaos](https://www.danaos.com): reports 10 charters with MSC (annual report, February 2026) but does not say which ships.
- [MPC Container Ships](https://www.mpc-container.com/fleet/our-fleet/): the fleet page names no MSC ship or charterer.
- Global Ship Lease: the site refuses automated requests.

In that pull there are no duplicate or invalid IMO numbers, and every ship batch 91080 gave MSC as operator is there. 22 have names without "MSC". Three have no flag: Etoile (9301469), MSC Athens (9618305) and MSC Athos (9618317); their Equasis histories would settle it.

## Register records received

The [DNV Vessel Register](https://vesselregister.dnv.com) shows MSC Bari, Genova, La Spezia, Livorno, Rapallo, Ravenna, Savona, Taranto, Trieste and Vigo in operation under those names, in DNV class, managed by CPO Containerschiffreederei. It does not name a charterer, so their operator on Wikidata is unchanged: MSC for Genova, CPO Containerschiffreederei for the other nine, which therefore stay out of the MSC pull. A public source naming MSC as charterer would settle them.

Batch 91272 adds the register as a reference to their DNV register ID, IMO number, flag and call sign, adds classes, official names and referenced tonnage where missing, and moves MSC Savona from the Liberian to the German flag.

DNV shows the former MSC Alessia (9225653) as ALESSIA, managed by NSB, under the Liberian flag. Batch 91272 renames it and replaces its Portuguese flag and call sign. It has no operator on Wikidata, and none is added.

Ten more DNV records came in. Seven of those ships have dropped their MSC names: Navios Nerine (was MSC Atlanta), Santa Loretta (MSC Bruxelles), Matson Waikiki (MSC Cordoba), Madrid Express (MSC Fabiola), Southampton Express (MSC Faustina), Ilona (MSC Ilona) and Santa Vanessa (MSC Tokyo). Batch 91272 renames them in labels and official names. None has MSC as operator on Wikidata. DNV shows only the new name, so where Wikidata had no official name statement for the old one, the ended statement rests on the old label. Etoile, MSC Athens and MSC Athos gain flags.

Where Wikidata differed from DNV, batch 91272 now replaces the value and cites DNV. The values replaced had no source, or came from the Port of Hamburg's ship database or German Wikipedia. It changes gross tonnage on 8 ships, length on 10, width on 6 and draught on 14, and ends and replaces the port of registry on 6.

MSC Elsa 3 sank on 25 May 2025 ([gCaptain](https://gcaptain.com/containership-msc-elsa-3-sinks-off-indias-coast-all-24-crew-rescued/)). Wikidata already recorded the sinking, dated 23 May, the day it left port. Batch 91272 corrects the date, adds its retirement and ends MSC Shipmanagement as operator.

Five RINA Register Book records came in (MSC Albany, Altamira, Apollo, Roma and Aurelia). All five trade under MSC names, and batch 91272 adds RINA's flag, call sign, port of registry and other details. RINA shows the owner but no operator or charterer, and none of the five has an operator on Wikidata, so that is unchanged and they stay out of the MSC pull.

- MSC Aurelia is the ro-ro ship formerly named Aurelia. It is now under the Portuguese flag (Madeira), and its owner is Marinvest SRL. Batch 91272 renames it and ends the Italian flag and old call sign.
- RINA differs from Wikidata on MSC Altamira's tonnage, length and draught, and on the lengths of MSC Apollo and MSC Roma. Batch 91272 replaces those values.

Six more RINA records came in.

- MSC Bosphorus (was NYK Artemis), MSC Calista II (was Calisto) and MSC Tianjin (was GSL Tianjin) trade under MSC names. Batch 91272 renames them and updates flag, call sign and port. Wikidata has other companies as their operators (Columbia Shipmanagement, Peter Döhle and Anglo-Eastern), and RINA names no operator or charterer, so those are unchanged and the three stay out of the MSC pull.
- MSC Dardanelles is now Maria H. Batch 91272 renames it and ends the old name.
- MSC Carouge and MSC Geneva are now Jolly Verde and Jolly Bianco, owned by Ignazio Messina. Batch 91272 adds Messina as owner and ends the previous owners on Wikidata (MSC and NSB); RINA gives no dates for that change. Wikidata already has Messina as their operator.

Four Korean Register records came in. The register's ship pages share one address, so all four references point to it, with the ship named in the reference title.

- MSC Agadir and MSC Antigua are now Joel Schulte and Julius Schulte, under the Singapore flag. Batch 91272 renames them and ends the old names.
- MSC Elba III (was APL Sydney) and MSC Prosperity II (was Hong Prosperity, earlier Easline Ningbo) trade under MSC names. Batch 91272 renames them. The register shows third-party managers (Bernhard Schulte and NSB) and no operator or charterer, so their operator is unchanged and they stay out of the MSC pull.

Both Bureau Veritas ships are settled.

- MSC Qingdao (was OOCL Qingdao) trades under its MSC name. Batch 91272 renames it and replaces its length and draught. BV names no operator or charterer, so it stays out of the MSC pull. The reference points to the BV Fleet search page, which has no address per ship.
- MSC Texas (IMO 9286243) is not in the BV database, but the IACS file and VesselFinder show it as Conti Makalu. Our pull has a newer MSC Texas (IMO 9318058). Batch 91272 renames the old ship, citing IACS. Its flag is unchanged.

The ABS record for Maersk Boston came in. MSC is not its current operator: it traded as Boston from 2010 to 2012, and Wikidata already records MSC's operation then as ended. The ABS owner page shows Maersk A/S as owner. The new file adds exact dates from ABS for the name and flag changes, the two earlier periods as Maersk Boston, and ABS's length.

Lloyd's Register pulls were not working, so its seven ships were settled from [EU MRV](https://mrv.emsa.europa.eu/#public/emission-report) reports and US Coast Guard records instead.

| IMO | Now | Before | MRV company, 2025 |
|---|---|---|---|
| 9085558 | Karlskrona | MSC Karlskrona | (2024: Selden Marine) |
| 9304734 | MSC Agata III | Saint Nikolaos, then Cindy | Darina Oceanway |
| 9246346 | MSC Erminia III | E.R. Elsfleth, then Elizabeth | Dorota Oceanway |
| 9618276 | Ruby Tower | MSC Agrigento | Zodiac Maritime |
| 9618288 | Emerald Tower | MSC Alghero | Zodiac Maritime |
| 9135638 | Med Mersin | MSC Jeanne | Medlog Shipping |
| 9256365 | Med Cesme | Durande, then MSC Turin II | Medlog Shipping |

MSC Agata III and MSC Erminia III carry MSC names, but their companies are single-ship firms and no source seen names MSC as operator, so their operator is unchanged. Med Mersin and Med Cesme are with Medlog, which belongs to the MSC group; their operator is also unchanged. Name change years come from the MRV reporting year.

## Class register pulls

**1 ship** to pull, grouped by class society. The class comes from [IACS Vessels in Class](https://iacs.org.uk/membership/vessels-in-class), snapshot of 17 December 2026. Some are new leads: they have MSC names in that file but are not in our pull. Cruise ships are left out, but a lead may still be a car carrier or another non-cargo ship, or carry an out-of-date name.

For each ship, send whatever the register shows: current and former names, flag and port of registry, owner and manager, class status, and any dates. Search by IMO number. Within each register, ships are in priority order. "Name in IACS file" is shown only where it differs; some of those are older names.

### ClassNK (1)

| IMO | Ship | To settle | Name in IACS file | Class status |
|---|---|---|---|---|
| 9286449 | MSC HOGGAR | Still under an MSC name? |  |  |

### Not in the IACS list (1)

No member society lists these, and the scrapping lists do not name them.

| IMO | Ship |
|---|---|
| 9000601 | MSC Napoli |

### Settled by the NGO Shipbreaking Platform lists, no pull needed

| IMO | Name when scrapped | Arrived at the breakers |
|---|---|---|
| 9003483 | MSC Amy | 2012 |
| 9007506 | MSC Brooke | 2012 |
| 9008548 | Palermo | 2012 |
| 9057135 | MSC Prospect | 2012 |
| 9030723 | MSC Antwerp | 2013 |
| 9073995 | MSC Catania | 2013 |
| 9103697 | MSC Venezuela | 2013 |
| 9122411 | MSE | 2013-03 |
| 9003304 | MSC Anafi | 2014 |
| 9005546 | Leuc | 2014 |
| 9074004 | MSC Socotra | 2014 |
| 9128207 | Fuji | 2014 |
| 9231781 | MSC Panama | 2016-11 |
| 9275634 | Roman | 2017-02 |
| 9236547 | Florida 1 | 2017-10 |
| 9062960 | MSC KERRY | 2023-06 |
| 8608200 | MSC LEVINA | 2023-10 |
| 8521402 | MSC ANNAMARIA | 2024-08 |
| 8413875 | MSC GABRIELLA | 2024-09 |
| 8512906 | MSC ADELE | 2024-10 |
| 9129873 | MSC ALEXA | 2024-10 |
| 8201636 | MSC MALIN | 2024-11 |
| 9129885 | MSC RAFAELA | 2024-11 |
| 8512891 | MSC AUGUSTA | 2024-12 |
| 9004231 | MSC ESHA F | 2025-01 |

MSC Gabriella (8413875) had no Wikidata item; batch 91272 created it ([Q142973692](https://www.wikidata.org/wiki/Q142973692)). Seven container ships on the Equasis lists also have none, but are not yet delivered (due 2027): MSC Iskra X, Sneiddon X, Dora, Maria Luisa XXI, Lola XXI, Dora XXI and United Arab Emirates XXI. Create them once delivered. MSC Rita (9289116) is not in the DNV register or these lists; its fate is unknown and Wikidata is unchanged.

### Settled by the IACS file, no pull needed

| IMO | Ship | Class society | Class withdrawn | Reason |
|---|---|---|---|---|
| 9241475 | MSC BALTIC III | Lloyd's Register | 2026-05-05 | Sold for recycling (scrap) |
| 9123221 | MSC Elsa 3 | Bureau Veritas | 2025-10-16 | Casualty |
| 8918057 | MSC Grace | Bureau Veritas | 2024-06-25 | Sold for recycling (scrap) |
| 8201624 | MSC IRIS | Bureau Veritas | 2024-08-08 | Sold for recycling (scrap) |
| 8413887 | MSC LUCIA | DNV | 2023-06-02 | Sold for recycling (scrap) |

## Equasis lookups needed

Ordered by how much each would change the list. Search by IMO number at [equasis.org](https://www.equasis.org). For each ship, send the Ship History page (names, flags and companies with dates). None of these ships is on the four company fleet lists received so far, so a history showing another MSC company as manager would also point to a fleet list worth sending.

[VesselFinder](https://www.vesselfinder.com) was checked on 24 December 2026 for 48 ships then unconfirmed (MSC Kleven is since confirmed by Costamare). It is a lead, not a reference, so nothing here has been added to Wikidata.

### 1. Still trading under an MSC name (16)

The most likely to be missing from Wikidata's MSC fleet. A history confirms it.

| IMO | Ship | Flag | Last position | Company previously in record |
|---|---|---|---|---|
| 9247730 | MSC APOLLO | Cyprus | 4 days ago |  |
| 9241475 | MSC BALTIC III | Liberia | 55 days ago |  |
| 9461386 | MSC GENOVA | Germany | 2 days ago | Wikidata says MSC operates it |
| 9461403 | MSC LA SPEZIA | Germany | 3 min ago |  |
| 9461427 | MSC LIVORNO | Germany | 2 min ago |  |
| 9619438 | MSC ALBANY | Liberia | 0 min ago | ASM Maritime BV |
| 9619426 | MSC ALTAMIRA | Liberia | 2 min ago | ASM Maritime BV |
| 9461441 | MSC BARI | Liberia | 2 days ago | Kommanditgesellschaft MS "CPO NAPOLI" Offen Reederei UG (haftungsbeschraenkt) & Co. |
| 9286449 | MSC HOGGAR | Turkey | 1 min ago | BAYRAKTAR GEMI ISLETMECILIGI VE KIRALAMA A.S |
| 9484455 | MSC RAPALLO | Liberia | 2 hours ago | Kommanditgesellschaft MS "CPO VENEZIA" Offen Reederei GmbH & Co. |
| 9484431 | MSC RAVENNA | Liberia | 9 days ago | Kommanditgesellschaft MS "CPO ANCONA" Offen Reederei GmbH & Co. |
| 9304447 | MSC ROMA | Liberia | 4 hours ago | TECHNOMAR SHIPPING INC-LIB |
| 9460356 | MSC SAVONA | Germany | 4 hours ago | Kommanditgesellschaft MS "2. CPO Savona" Offen Reederei UG (haftungsbeschraenkt) & Co. |
| 9475258 | MSC TARANTO | Liberia | 6 hours ago | Kommanditgesellschaft MS "CPO PALERMO" Offen Reederei GmbH & Co. |
| 9484479 | MSC TRIESTE | Malta | 14 days ago | Kommanditgesellschaft MS "CPO TRIESTE" Offen Reederei GmbH & Co. |
| 9480227 | MSC VIGO | Germany | 41 hours ago | Kommanditgesellschaft MS "CPO VIGO" Offen Reederei UG (haftungsbeschraenkt) & Co. |

### 2. Trading under another name (13)

Some may have left MSC; others may still be chartered. A history shows which.

| IMO | Was | Now | Flag | Last position |
|---|---|---|---|---|
| 9225653 | MSC Alessia | ALESSIA | Liberia | 2 days ago |
| 9345972 | MSC Atlanta | NAVIOS NERINE | Cyprus | 47 min ago |
| 9290567 | MSC Bruxelles | SANTA LORETTA | Germany | 6 days ago |
| 9349801 | MSC Cordoba | MATSON WAIKIKI | Liberia | 1 min ago |
| 9447847 | MSC Fabiola | MADRID EXPRESS | Singapore | 2 hours ago |
| 9447885 | MSC Faustina | SOUTHAMPTON EXPRESS | Portugal | 2 days ago |
| 9225641 | MSC Ilona | ILONA | Liberia | 2 days ago |
| 9085558 | MSC Karlskrona | KARLSKRONA | Liberia | 16 hours ago |
| 9286243 | MSC Texas | CONTI MAKALU | Liberia | 2 min ago |
| 9295361 | MSC Tokyo | SANTA VANESSA | Liberia | 3 days ago |
| 9313905 | MV Mærsk Boston | MAERSK BOSTON | Denmark | 2 min ago |
| 9619464 | Msc Agadir | JOEL SCHULTE | Singapore | 40 hours ago |
| 9619476 | Msc Antigua | JULIUS SCHULTE | Singapore | 10 days ago |

### 3. Shown as not in service, or with no page (18)

Probably scrapped or lost. Lowest priority for the fleet list.

| IMO | Ship | Name on VesselFinder | Last flag |
|---|---|---|---|
| 9003483 | MSC Amy | MSC AMY | Panama |
| 9003304 | MSC Anafi | MSC ANAFI | Liberia |
| 9030723 | MSC Antwerp | MSC ANTWERP | Hong Kong |
| 9007506 | MSC Brooke | MSC BROOKE | Panama |
| 9073995 | MSC Catania | MSC CATANIA | United Kingdom |
| 9122411 | MSC China | MSE | Comoros |
| 9005546 | MSC Dalton | LEUC | United Kingdom |
| 9123221 | MSC Elsa 3 | MSC ELSA 3 | Liberia |
| 9236547 | MSC Florida | FLORIDA 1 | Saint Kitts & Nevis |
| 9128207 | MSC Fuji | FUJI | Togo |
| 9000601 | MSC Napoli | no page |  |
| 9008548 | MSC Palermo | PALERMO | Liberia |
| 9231781 | MSC Panama | MSC PANAMA | United Kingdom |
| 9057135 | MSC Prospect | MSC PROSPECT | Antigua & Barbuda |
| 9289116 | MSC Rita | ERICA | Comoros |
| 9275634 | MSC Romanos | ROMAN | Comoros |
| 9074004 | MSC Socotra | MSC SOCOTRA | Panama |
| 9103697 | MSC Venezuela | MSC VENEZUELA | United Kingdom |

### 4. Flags: dates only (209)

Batch 91080 ended the old flag with an unknown date. The EU emissions reports for 2018-2025 give each ship's port of registry by reporting year, which narrows some changes but gives no dates: 37 ships have the old flag in one year and the new flag in a later one, 120 have only one side, and 52 have neither. Ships with the least information are listed first.

| IMO | Ship | New flag | Old flag last reported | New flag first reported |
|---|---|---|---|---|
| 9404209 | MSC Accra IV | Cyprus |  |  |
| 9341122 | MSC Aldi III | Liberia |  |  |
| 9306275 | MSC Andrea F | Liberia |  |  |
| 9303792 | MSC Augusta III | Portugal (MAR) |  |  |
| 9360764 | MSC Basel V | Portugal (MAR) |  |  |
| 9445899 | MSC Calidris III | Cyprus |  |  |
| 9360271 | MSC Cape III | Portugal (MAR) |  |  |
| 9336189 | MSC Chiquita III | Portugal (MAR) |  |  |
| 9305013 | MSC Chulai III | Liberia |  |  |
| 9232761 | MSC Colette III | Liberia |  |  |
| 9238753 | MSC Conakry IV | Liberia |  |  |
| 9307267 | MSC Corinna III | Liberia |  |  |
| 9219795 | MSC Denisse X | Liberia |  |  |
| 9435222 | MSC Eyra II | Cyprus |  |  |
| 9332729 | MSC Fortune F | Liberia |  |  |
| 9289051 | MSC Giannina II | Liberia |  |  |
| 9261815 | MSC Hailey Ann III | Liberia |  |  |
| 9313931 | MSC Iniya V | Cyprus |  |  |
| 9466972 | MSC Jaguar IX | Portugal (MAR) |  |  |
| 9214903 | MSC Jasmine X | Liberia |  |  |
| 9224336 | MSC Jeanne IV | Liberia |  |  |
| 9236585 | MSC Kanu F | Liberia |  |  |
| 9348986 | MSC Kavya II | Liberia |  |  |
| 9215696 | MSC Lana IV | Liberia |  |  |
| 9439735 | MSC Langsar | Liberia |  |  |
| 9484558 | MSC Lome V | Portugal (MAR) |  |  |
| 9327798 | MSC Los Angeles | Liberia |  |  |
| 9332250 | MSC Magnolia V | Cyprus |  |  |
| 9236212 | MSC Makoto II | Panama |  |  |
| 9238882 | MSC Manasa F | Liberia |  |  |
| 9465318 | MSC Margrit XIII | Portugal (MAR) |  |  |
| 9386976 | MSC Marti F | Liberia |  |  |
| 9292266 | MSC Mira V | Liberia |  |  |
| 9297527 | MSC Miraya V | Liberia |  |  |
| 9380271 | MSC Nagoya V | Liberia |  |  |
| 9315886 | MSC Nimisha III | Liberia |  |  |
| 9233636 | MSC Ocean II | Liberia |  |  |
| 9315965 | MSC Panda V | Cyprus |  |  |
| 9221059 | MSC Qingdao F | Panama |  |  |
| 9139505 | MSC Rebecca III | Liberia |  |  |
| 9252230 | MSC Ren V | Liberia |  |  |
| 9290452 | MSC Shina V | Liberia |  |  |
| 9472567 | MSC Sparkle III | Cyprus |  |  |
| 9259381 | MSC Tara III | Liberia |  |  |
| 9232113 | MSC Tia V | Liberia |  |  |
| 9248928 | MSC Tiger F | Panama |  |  |
| 9270828 | MSC Tiphaine II | Liberia |  |  |
| 9230775 | MSC Trader II | Liberia |  |  |
| 9168843 | MSC Unific VI | Liberia |  |  |
| 9315836 | MSC Vaiga III | Liberia |  |  |
| 9409041 | MSC West V | Cyprus |  |  |
| 9334519 | MSC Zaina III | Cyprus |  |  |
| 9307059 | MSC Abuja VI | Cyprus | 2025 |  |
| 9166778 | MSC Aby X | Liberia |  | 2021 |
| 9315381 | MSC Agamemnon VIII | Portugal (MAR) |  | 2022 |
| 9499010 | MSC Alba F | Liberia |  | 2022 |
| 9480174 | MSC Alicante VI | Portugal (MAR) | 2022 |  |
| 9449687 | MSC Amihan F | Liberia |  | 2023 |
| 9242651 | MSC Amy | Portugal (MAR) |  | 2020 |
| 9261827 | MSC Ana Camila III | Liberia |  | 2025 |
| 9302085 | MSC Anahita | Liberia |  | 2021 |
| 9222120 | MSC Andriana III | Liberia |  | 2021 |
| 9282261 | MSC Ans V | Liberia | 2025 |  |
| 9839284 | MSC Arina | Liberia | 2025 |  |
| 8913447 | MSC Atlantic III | Liberia | 2025 |  |
| 9220859 | MSC Avya II | Liberia | 2024 |  |
| 9359301 | MSC Bahrain II | Portugal (MAR) | 2025 |  |
| 9362449 | MSC Bern V | Portugal (MAR) |  | 2023 |
| 9328481 | MSC Brisbane III | Liberia | 2025 |  |
| 9480203 | MSC Cadiz VI | Portugal (MAR) | 2025 |  |
| 9300972 | MSC Clarita III | Liberia | 2021 |  |
| 9484429 | MSC Clorinda | Liberia | 2025 |  |
| 9480215 | MSC Coruna VI | Portugal (MAR) | 2021 |  |
| 9295165 | MSC Daisy | Liberia |  | 2022 |
| 9158525 | MSC Dar Es Salaam III | Liberia |  | 2023 |
| 9120841 | MSC Domna X | Liberia |  | 2023 |
| 9102746 | MSC Don Giovanni | Liberia | 2022 |  |
| 9237151 | MSC Donata | Liberia | 2025 |  |
| 9301328 | MSC Dorine V | Liberia |  | 2021 |
| 9318773 | MSC Elke F | Cyprus |  | 2019 |
| 8917778 | MSC Eloise | Liberia | 2025 |  |
| 9236444 | MSC Emily II | Liberia |  | 2022 |
| 9449833 | MSC Eras II | Portugal (MAR) | 2021 |  |
| 9286231 | MSC Everest VIII | Cyprus | 2025 |  |
| 9359325 | MSC Ferrol II | Portugal (MAR) | 2025 |  |
| 9168831 | MSC Floriana VI | Liberia | 2019 |  |
| 9301330 | MSC Freeport V | Liberia |  | 2023 |
| 9219393 | MSC Helena III | Panama |  | 2024 |
| 9224946 | MSC Ida II | Liberia |  | 2019 |
| 9336191 | MSC Independent III | Portugal (MAR) | 2020 |  |
| 9305714 | MSC Ines | Liberia | 2025 |  |
| 9839272 | MSC Isabella | Liberia | 2025 |  |
| 9110975 | MSC Japan III | Liberia | 2023 |  |
| 9622007 | MSC Jersey V | Portugal (MAR) |  | 2022 |
| 9252242 | MSC Johannesburg V | Liberia |  | 2025 |
| 8918980 | MSC Jordan III | Liberia | 2025 |  |
| 9450337 | MSC Jubilee IX | Liberia | 2025 |  |
| 9299549 | MSC Judith | Liberia | 2025 |  |
| 9244946 | MSC Kalamata VII | Liberia |  | 2024 |
| 9467457 | MSC Katie | Liberia | 2025 |  |
| 9467445 | MSC Katrina | Liberia | 2024 |  |
| 9242637 | MSC Kayla | Liberia |  | 2018 |
| 9351581 | MSC Kim | Liberia | 2025 |  |
| 9123154 | MSC Korea III | Liberia | 2019 |  |
| 9330264 | MSC Levante F | Panama |  | 2021 |
| 9383223 | MSC Lidia III | Liberia | 2020 |  |
| 9332717 | MSC Lila F | Liberia |  | 2024 |
| 9286774 | MSC Lucia III | Liberia | 2021 |  |
| 9347724 | MSC Manasvi II | Liberia |  | 2024 |
| 9435820 | MSC Manon | Portugal (MAR) |  | 2018 |
| 9287900 | MSC Maria Clara | Liberia |  | 2021 |
| 9189354 | MSC Matera VI | Liberia |  | 2018 |
| 9315915 | MSC Mattina | Liberia |  | 2022 |
| 9060649 | MSC Monica III | Liberia | 2022 |  |
| 9445916 | MSC Moss III | Portugal (MAR) | 2025 |  |
| 9471226 | MSC Nassau IV | Portugal (MAR) | 2023 |  |
| 9278155 | MSC Nerissa V | Liberia | 2024 |  |
| 9293777 | MSC New Haven VIII | Portugal (MAR) |  | 2022 |
| 9571301 | MSC New Jersey III | Cyprus | 2019 |  |
| 9214898 | MSC Nicole X | Liberia |  | 2024 |
| 9327671 | MSC Nora III | Portugal (MAR) |  | 2024 |
| 9256315 | MSC Norderoog F | Liberia |  | 2022 |
| 9336359 | MSC Olga F | Liberia |  | 2021 |
| 9008603 | MSC Oran III | Liberia | 2023 |  |
| 9239903 | MSC Pamira III | Liberia |  | 2021 |
| 9217565 | MSC Panaya | Liberia |  | 2021 |
| 9256391 | MSC Paxi II | Liberia |  | 2023 |
| 9376141 | MSC Polina | Liberia |  | 2023 |
| 9219379 | MSC Polonia III | Liberia |  | 2023 |
| 9212010 | MSC Rachel F | Liberia | 2025 |  |
| 9419644 | MSC Rini III | Liberia | 2018 |  |
| 9313929 | MSC Rita V | Liberia |  | 2025 |
| 9320025 | MSC Rossella III | Portugal (MAR) |  | 2024 |
| 9502960 | MSC Ruby | Liberia |  | 2019 |
| 9401166 | MSC Sagitta III | Cyprus | 2019 |  |
| 9440150 | MSC Salina III | Portugal (MAR) | 2025 |  |
| 9110377 | MSC Samantha VI | Liberia | 2025 |  |
| 8913411 | MSC Santhya III | Liberia | 2025 |  |
| 9231822 | MSC Shanghai V | Liberia |  | 2022 |
| 9393022 | MSC Shay | Liberia | 2024 |  |
| 9292230 | MSC Shrinika V | Liberia | 2018 |  |
| 9309459 | MSC Silvana VIII | Cyprus | 2023 |  |
| 9225249 | MSC Silver II | Liberia |  | 2022 |
| 9224348 | MSC Singapore IV | Liberia |  | 2022 |
| 9793947 | MSC Siya B | Portugal (MAR) |  | 2021 |
| 9220328 | MSC Somya III | Liberia | 2021 |  |
| 9279989 | MSC Stella | Liberia | 2024 |  |
| 9222285 | MSC Suape VII | Liberia |  | 2019 |
| 9330068 | MSC Surabaya VIII | Cyprus | 2023 |  |
| 9351579 | MSC Tamara IV | Liberia | 2025 |  |
| 9317937 | MSC Tampico V | Portugal (MAR) |  | 2022 |
| 9189342 | MSC Tasman VI | Liberia |  | 2025 |
| 9247766 | MSC Taurus VII | Cyprus |  | 2024 |
| 9189366 | MSC Tavvishi VI | Liberia |  | 2018 |
| 9305489 | MSC Tianping | Liberia |  | 2022 |
| 9305477 | MSC Tianshan | Liberia |  | 2019 |
| 9347970 | MSC Tokata F | Liberia |  | 2022 |
| 9502908 | MSC Topaz | Liberia |  | 2018 |
| 9295177 | MSC Tracy V | Liberia |  | 2023 |
| 9301938 | MSC Turin III | Cyprus | 2025 |  |
| 9305001 | MSC Ulsan III | Panama |  | 2025 |
| 9302619 | MSC United VIII | Cyprus | 2024 |  |
| 9302621 | MSC Utmost VIII | Cyprus | 2021 |  |
| 9344722 | MSC Vala II | Portugal (MAR) |  | 2019 |
| 9285691 | MSC Vancouver | Liberia |  | 2019 |
| 9251688 | MSC Vanessa | Liberia | 2020 |  |
| 9232462 | MSC Wave F | Liberia |  | 2024 |
| 9288409 | MSC Yamuna VI | Portugal (MAR) |  | 2023 |
| 9146467 | MSC Yukta X | Liberia |  | 2023 |
| 9302944 | MSC Zanzibar III | Liberia | 2025 |  |
| 9436472 | MSC Zonda III | Portugal (MAR) |  | 2025 |
| 9138800 | Sardinia | Cyprus |  | 2025 |
| 9338278 | MSC Key F | Cyprus | 2019 | 2025 |
| 9197545 | MSC Illinois VII | Liberia | 2018 | 2023 |
| 9329643 | MSC Rabat IV | Portugal (MAR) | 2020 | 2025 |
| 9386988 | MSC Richika F | Portugal (MAR) | 2020 | 2025 |
| 9471238 | MSC Shahar | Liberia | 2018 | 2023 |
| 9631876 | MSC Guernsey V | Portugal (MAR) | 2018 | 2022 |
| 9449120 | MSC Pioneer IV | Marshall Islands | 2021 | 2025 |
| 9243409 | MSC Bridgeport | Portugal (MAR) | 2019 | 2022 |
| 9290426 | MSC Santa Maria | Panama | 2020 | 2023 |
| 9241451 | MSC Sarya III | Liberia | 2020 | 2023 |
| 9293442 | MSC Shristi | Liberia | 2018 | 2021 |
| 9302449 | MSC Eagle III | Liberia | 2023 | 2025 |
| 9357107 | MSC Georgia II | Liberia | 2020 | 2022 |
| 9226413 | MSC Kuwait III | Liberia | 2019 | 2021 |
| 9307839 | MSC Naisha III | Liberia | 2020 | 2022 |
| 9236274 | MSC Potomac F | Liberia | 2019 | 2021 |
| 9144134 | MSC Riona | Liberia | 2020 | 2022 |
| 9434462 | MSC Samira III | Liberia | 2020 | 2022 |
| 9344564 | MSC Yurida III | Liberia | 2020 | 2022 |
| 9196852 | MSC Alma VII | Liberia | 2022 | 2023 |
| 9304746 | MSC Antwerp III | Liberia | 2020 | 2021 |
| 9243590 | MSC Assunta III | Liberia | 2024 | 2025 |
| 9724049 | MSC Brittany | Portugal (MAR) | 2020 | 2021 |
| 9231092 | MSC Cedar II | Liberia | 2024 | 2025 |
| 9299537 | MSC Charleston VIII | Portugal (MAR) | 2019 | 2020 |
| 9153850 | MSC Giovanna VII | Liberia | 2022 | 2023 |
| 9286267 | MSC Greenwich | Portugal (MAR) | 2021 | 2022 |
| 9323493 | MSC Ira II | Liberia | 2022 | 2023 |
| 9330513 | MSC Levina III | Liberia | 2024 | 2025 |
| 9231119 | MSC Madison II | Liberia | 2021 | 2022 |
| 9203538 | MSC Malena III | Liberia | 2019 | 2020 |
| 9290488 | MSC Niovi VIII | Liberia | 2022 | 2023 |
| 9240873 | MSC Resilient III | Liberia | 2018 | 2019 |
| 9393307 | MSC Rida VIII | Portugal (MAR) | 2021 | 2022 |
| 9393319 | MSC Rikku | Portugal (MAR) | 2021 | 2022 |
| 9223904 | MSC Sun F | Panama | 2022 | 2023 |
| 9337444 | MSC Uberty VIII | Cyprus | 2024 | 2025 |

[Paris MoU](https://parismou.org/inspection-search) and [Tokyo MoU](https://apcis.tmou.org/public/) record the flag at each port inspection, which would narrow these much further. Both were tried on 24 December 2026 and neither can be searched automatically: Tokyo MoU needs a CAPTCHA, and the Paris MoU search (THETIS) sends its files to an EMSA sign-in. Search them by hand in a browser.

### 5. Lowest value

- **Renames (392) and previous operators (58):** dates only.
- **Ships without an MSC name, left out of batch 91080:** WEC BOUMEESTER, JOLLY EXPRESS, JOLLY BLUE, MAYAR, WEC VERMEER, WEC VAN GOGH, WEC VAN RUYSDAEL, WEC VAN RIJN, WEC DE HOOGH, WEC CORNEILLE, WEC FRANS HALS, WEC MONDRIAAN, WEC JAN STEEN, WEC VAN EYCK, GOLD KOCHAV, WEC DE KOONING, GOLD HOSHI. A history would show whether MSC operates them or only manages them.

## What batch 91080 did

- **Sources:** four Equasis fleet lists (MSC Mediterranean Shipping Co, Geneva; MSC Shipmanagement Ltd; Mediterranean Shipping Co SRL; MSC Ship Management HK Ltd), 11 ship histories, and Costamare's fleet list.
- **Coverage:** 892 ships from the lists plus the ship histories, with 53 new items.
- **Changes:** 392 renames, 210 flags ended and replaced, 58 previous operators ended.
- **Hong Kong list:** 6 entries. Five MSC ships are in batch 91080; GOLD HOSHI, a car carrier, is not.

## Judgement calls made in batch 91080

- **Manager as operator:** ships on a Shipmanagement or SRL list with an MSC name are treated as MSC-operated, though Equasis shows MSC only as safety (ISM) manager for some.
- **Ranks:** on MSC Acapulco IV, MSC Nassau IV, MSC Rachel F and Sardinia, batch 91080 set the ended preferred name (and Nassau's ended preferred flag) to normal.
- **Conti Lyon:** on MSC Suape VII batch 91080 removed the unsourced 2015 English name statement by its ID and recreated it, ended.
- **Unknown dates:** fleet lists show only what is true now, so old names, flags and operators are ended with no date.
- **Left out:** 8 ships dated after today, and GNV CRISTAL, GNV ATLAS, MSC DRAGON, MSC ORCHESTRA, MSC OCEAN ONE (not cargo ships). The future ones are worth adding once delivered.
- **Labels in other scripts** (144) still show old names.
- **Container loss of MSC Zoe in 2019** (Q60553742) has MSC as operator on Wikidata. It is an event, not a ship. It is unchanged.

## Left for later

[MSC Malin](https://www.wikidata.org/wiki/Q52326497) has one official name statement (Tavira) holding two periods, and [Fuji](https://www.wikidata.org/wiki/Q52343958) has one (Conti Albany) holding three. Both predate batch 91272. Neither statement has a source, so they were not split.

## Sources

- [EU THETIS-MRV emission reports](https://mrv.emsa.europa.eu/#public/emission-report), 2024 and 2025, published 23 December 2026
- [US Coast Guard PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx)
- NGO Shipbreaking Platform annual lists, 2018-2020 and 2022-2025 (2021 could not be downloaded)
- Equasis company fleet lists and ship histories supplied on 24 December 2026.
