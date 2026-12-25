# COSCO container fleet review (2026-12-25)

## Where it stands
- Batch [91464](https://qs-dev.toolforge.org/batch/91464/) ran: all 1547 lines are on Wikidata.
- `data/wikidata/cosco.csv` (pulled from `main` afterwards) lists 170 ships, up from 7. All names match the sources, as do the flags of the ships on COSCO's own list.
- `next_quickstatements.txt` is a **new** follow-up: 123 lines on 39 ships. It has not been run.

## What the follow-up does
- Moves the chartered Seaspan ships that Wikidata still shows under Hong Kong to Singapore, and gives the Singapore ships their new MMSI and call sign (ITU, records updated 20 October 2026).
- Renames COSCO Harmony to Seaspan Harmony and Cosco Hope to Seaspan Hope.
- Adds MMSI numbers to the mainland-flagged ships that had none.
- Replaces the call signs of COSCO Shipping Universe and Virgo, and ports of registry where EU MRV reports Singapore.
- Adds official names to COSCO Thailand and Tian You, and a proper label to Cosco Japan.

Replaced values are ended with an unknown date, because no source gives the date they ended.

The Singapore and mainland ITU records carry no IMO number. Those ships are matched by name, and by call sign where the Coast Guard has the same one.

## Gaps
- **Charters.** Seaspan's page still names COSCO as charterer, but ITU has Seaspan names for Harmony, Hope, Glory, Development and Pride. Their operator is not changed.
- **Port of registry** may still say Hong Kong on some ships that moved to Singapore. ITU does not give a port.
- **MMSI** not found for Xin Nan Tong and COSCO Shipping Danube.
- **Empty in the CSV:** deadweight 55, MMSI 30 (before the follow-up), year built 3, gross tonnage 2, length 1. Operator start dates are empty for every ship.
- **Empty on Wikidata:** builder and yard number on many ships. Owner was not researched.
- **Full City (IMO 9073672)** is still listed under COSCO. It appears to have been renamed Rising Eagle under new owners in 2011, but I only found that on a ship-photo site, so nothing is changed. Wikidata also records a 2025 scrapping, sourced to a forum.
- **Old names on COSCO Boston, America and Africa** carry two start or end dates on one statement. This predates the review and there is no source for the correct periods.
- Four ships still have an older China Ocean Shipping or China Shipping Container Lines operator statement open.
- Earlier flags and start dates need Equasis histories.

## Open questions
Equasis ship folder screenshots (name, flag and company history), when convenient:

| IMO | Ship | Why |
|---|---|---|
| 9472139 | Cosco / Seaspan Development | Seaspan lists COSCO as charterer; Wikidata says Maersk |
| 9466245 | Cosco / Seaspan Glory | Same |
| 9472153 | Cosco / Seaspan Pride | Same |
| 9472177 | Seaspan Harmony | Is COSCO still the charterer? |
| 9472165 | Seaspan Hope | Same |
| 9073672 | Full City / Rising Eagle | When did COSCO stop operating it, and was it scrapped? |

## Ships not covered yet
- About 280 of the company's 466 ships are not on its public list, mostly charters.
- 32 listed ships have no confirmed IMO number:
  - COSCO SHIPPING YANGPU (2025, 16136 TEU, Hong Kong)
  - COSCO SHIPPING CARNATION (2025, 16136 TEU, Hong Kong)
  - COSCO SHIPPING PANAMA (2025, 16136 TEU, Hong Kong)
  - COSCO SHIPPING LILY (2026, 16136 TEU, Hong Kong)
  - COSCO SHIPPING BRAZIL (2023, 14100 TEU, Hong Kong)
  - COSCO SHIPPING ARGENTINA (2024, 14100 TEU, Hong Kong)
  - COSCO SHIPPING URUGUAY (2024, 14100 TEU, Hong Kong)
  - COSCO SHIPPING MEXICO (2024, 14100 TEU, Hong Kong)
  - COSCO SHIPPING PERU (2024, 14100 TEU, Hong Kong)
  - COSCO SHIPPING CHILE (2024, 14100 TEU, Hong Kong)
  - COSCO SHIPPING PEONY (2018, 13394 TEU, Hong Kong)
  - COSCO SHIPPING JASMINE (2018, 13394 TEU, Hong Kong)
  - COSCO SHIPPING CAMELLIA (2019, 13800 TEU, Hong Kong)
  - COSCO SHIPPING ORCHID (2019, 13800 TEU, Hong Kong)
  - XIN China (2006, 9572 TEU, Hong Kong)
  - COSCO SHIPPING THAMES (2017, 9092 TEU, Hong Kong)
  - TIAN XIANG HE (2005, 5816 TEU, China)
  - FAN YA NING DE (2006, 5048 TEU, China)
  - FAN YA GUANG ZHOU (2006, 5048 TEU, China)
  - FAN YA SHANG HAI (2004, 5029 TEU, China)
  - FAN YA TIAN JIN (2005, 5029 TEU, China)
  - COSCO PIRAEUS (2013, 4253 TEU, Hong Kong)
  - TENG YUN HE (2000, 1702 TEU, China)
  - FEI YUN HE (2000, 1702 TEU, China)
  - QING YUN HE (2000, 1702 TEU, China)
  - LING YUN HE (2000, 1702 TEU, China)
  - FENGYUNHE (1998, 1432 TEU, Panama)
  - JINYUNHE (2000, 1432 TEU, Panama)
  - MIYUNHE (2001, 1432 TEU, Panama)
  - SONGYUNHE (1998, 1432 TEU, Panama)
  - CAIYUNHE (2000, 1432 TEU, Panama)
  - QIYUNHE (2001, 1432 TEU, Panama)
- XIN SHANGHAI (9307231), COSCO ANTWERP (9246396) and COSCO SHANGHAI (9221097) report under COSCO managers in MRV but are not on the list. Left alone.

## Where a source disagrees with Wikidata (nothing changed)
| IMO | Ship | Field | Wikidata | Source says | Source |
|---|---|---|---|---|---|
| 9472189 | COSCO Excellence | gross tonnage | 141823 | 141832 | USCG |
| 9448750 | COSCO Korea | gross tonnage | 88600 | 91051 | USCG |
| 9448815 | COSCO Vietnam | gross tonnage | 88600 | 91051 | USCG |
| 9516428 | COSCO England | gross tonnage | 153666 | 154592 | USCG |
| 9516454 | COSCO Italy | gross tonnage | 153666 | 154592 | USCG |
| 9355563 | COSCO Kaohsiung | gross tonnage | 115776 | 116739 | USCG |
| 9334923 | COSCO Oceania | gross tonnage | 115776 | 116739 | USCG |
| 9785809 | COSCO Shipping Rose | gross tonnage | 148500 | 143179 | USCG |
| 9516442 | COSCO Spain | TEU | 13350 | 13386 | COSCO |
| 9355575 | COSCO Taicang | gross tonnage | 115933 | 116897 | USCG |
| 9695145 | CSCL Atlantic Ocean | gross tonnage | 187541 | 188638 | USCG |
| 9695157 | CSCL Indian Ocean | gross tonnage | 187541 | 188638 | USCG |
| 9466867 | CSCL Star | gross tonnage | 150853 | 151987 | USCG |
| 9304813 | Xin Chang Shu | gross tonnage | 69229 | 66452 | USCG |
| 9334935 | Xin Ya Zhou | gross tonnage | 90757 | 90644 | USCG |

Length, beam, deadweight and speed also differ on some ships, mostly by rounding or design figures. The existing values were kept.

## How ships were found
[COSCO Shipping Lines' vessel list](https://lines.coscoshipping.com/home/Services/ship/0) and [Seaspan's fleet page](https://www.seaspancorp.com/operating-fleet/), matched to IMO numbers by name and checked against build year and length. Particulars came from ITU, US Coast Guard and EU MRV records.
