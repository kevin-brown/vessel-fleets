# COSCO container fleet review, batch 1 (2026-12-25)

Batch: `next_quickstatements.txt` (1547 lines, 168 ships, 2 of them new items).

## Sources
- [COSCO Shipping Lines vessel list](https://lines.coscoshipping.com/home/Services/ship/0): 187 ships in five size pages. The company says it operated 466 at the end of October 2026, so this list is partial.
- [Seaspan operating fleet](https://www.seaspancorp.com/operating-fleet/): ships chartered to COSCO.
- EU MRV and US Coast Guard PSIX: IMO numbers and some flags.

## What the batch does
- Operator COSCO Shipping Lines, flags, official names and label fixes.
- Fills empty particulars: TEU, service speed, beam, length (COSCO list); MMSI and call sign (ITU); call sign, yard number, tonnage and deadweight (US Coast Guard); port of registry (EU MRV).
- Adds "container ship" to 68 items typed only as "ship", and Chinese labels from COSCO's list.
- References existing unsourced values where a source gives exactly the same value.
- Every statement has a reference. Labels, aliases and descriptions cannot take one.

## Still empty
- Builder (66 ships) and yard number (112): no source I could query gives them for most ships.
- Deadweight (51), port of registry (31), MMSI (29), call sign (18).
- Owner: not researched. Equasis would be needed.
- ITU began refusing requests part way through, so some MMSIs may be obtainable later.

## Judgement calls
- Ships were matched to IMO numbers by name, then checked against build year and length.
- The older China Ocean Shipping and China Shipping Container Lines operator statements on 4 ships stay open: I have no dated source for ending them.
- Ended with an unknown date: "Nrc Quest" (Xin Qing Dao), "Cosco Sagittarius", "COSCO Himalayas".
- Xin Yang Pu (IMO 9320477) is typed as an oil tanker. The batch adds container ship and keeps the old class.
- Chartered ships get the operator only, not Seaspan's spelling of the name.
- Earlier flags and start dates were not researched. That needs Equasis histories.

## Not covered yet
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
| 9472189 | COSCO Excellence | port | Hong Kong | Singapore | MRV |
| 9472141 | COSCO Faith | call sign | VRJL6 | 9V6245 | USCG |
| 9472127 | COSCO Fortune | port | Hong Kong | Singapore | MRV |
| 9472165 | COSCO Hope | port | Hong Kong | Singapore | MRV |
| 9448750 | COSCO Korea | gross tonnage | 88600 | 91051 | USCG |
| 9448762 | COSCO Philippines | call sign | VRGM7 | 9VMV7 | USCG |
| 9448815 | COSCO Vietnam | call sign | VRID5 | 9VMW4 | USCG |
| 9448815 | COSCO Vietnam | gross tonnage | 88600 | 91051 | USCG |
| 9516428 | COSCO England | gross tonnage | 153666 | 154592 | USCG |
| 9516454 | COSCO Italy | gross tonnage | 153666 | 154592 | USCG |
| 9355563 | COSCO Kaohsiung | gross tonnage | 115776 | 116739 | USCG |
| 9334923 | COSCO Oceania | gross tonnage | 115776 | 116739 | USCG |
| 9785809 | COSCO Shipping Rose | gross tonnage | 148500 | 143179 | USCG |
| 9795610 | COSCO Shipping Universe | call sign | VRQQ9 | VRRP4 | ITU |
| 9783461 | COSCO Shipping Virgo | call sign | VRRE2 | VRRT2 | ITU |
| 9516442 | COSCO Spain | TEU | 13350 | 13386 | COSCO |
| 9355575 | COSCO Taicang | gross tonnage | 115933 | 116897 | USCG |
| 9695145 | CSCL Atlantic Ocean | gross tonnage | 187541 | 188638 | USCG |
| 9695157 | CSCL Indian Ocean | gross tonnage | 187541 | 188638 | USCG |
| 9466867 | CSCL Star | gross tonnage | 150853 | 151987 | USCG |
| 9304813 | Xin Chang Shu | gross tonnage | 69229 | 66452 | USCG |
| 9334935 | Xin Ya Zhou | gross tonnage | 90757 | 90644 | USCG |

Length (79), beam (42), deadweight (12) and speed (10) also differ, mostly by rounding or design figures. The existing values were kept.

## Open questions

Equasis ship folder screenshots (name, flag and company history), when convenient:

| IMO | Ship | Why |
|---|---|---|
| 9472139 | Cosco / Seaspan Development | Seaspan lists COSCO as charterer; Wikidata says Maersk |
| 9466245 | Cosco / Seaspan Glory | Same |
| 9472153 | Cosco / Seaspan Pride | Same |
| 9472127 | Cosco Fortune | Wikidata flag Hong Kong; EU MRV 2025 says Singapore |
| 9448786 | Cosco Indonesia | Same |
| 9448762 | Cosco Philippines | Wikidata flag Hong Kong; Coast Guard gives a Singapore-format call sign (9VMV7) |
