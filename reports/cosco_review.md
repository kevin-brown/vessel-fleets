# COSCO container fleet review (2026-12-25)

## Where it stands
- Batch [91464](https://qs-dev.toolforge.org/batch/91464/) ran: all 1547 lines are on Wikidata.
- `data/wikidata/cosco.csv` (pulled from `main` afterwards) lists 170 ships, up from 7. All names match the sources, as do the flags of the ships on COSCO's own list.
- `next_quickstatements.txt` is a **new** follow-up: 303 lines on 57 ships, 6 of them new items. It has not been run.

## What the follow-up does
- Moves the chartered Seaspan ships that Wikidata still shows under Hong Kong to Singapore, and gives the Singapore ships their new MMSI and call sign (ITU, records updated 20 October 2026).
- Renames COSCO Harmony to Seaspan Harmony and Cosco Hope to Seaspan Hope.
- Adds MMSI numbers to the mainland-flagged ships that had none.
- Replaces the call signs of COSCO Shipping Universe and Virgo, and ports of registry where EU MRV reports Singapore.
- Adds official names to COSCO Thailand and Tian You, and a proper label to Cosco Japan.
- Adds operator and particulars to 12 listed ships already on Wikidata (the Fan Ya and Yun He ships), and creates 6 whose IMO number the Coast Guard confirms: COSCO Shipping Lily, Carnation, Peony, Jasmine, Camellia and COSCO Piraeus.

Replaced values are ended with an unknown date, because no source gives the date they ended.

The Singapore and mainland ITU records carry no IMO number. Those ships are matched by name, and by call sign where the Coast Guard has the same one.

## Gaps
- **Charters.** Seaspan's page still names COSCO as charterer, but ITU has Seaspan names for Harmony, Hope, Glory, Development and Pride. Their operator is not changed.
- **Full City (IMO 9073672)** is still listed under COSCO. It appears to have been renamed Rising Eagle under new owners in 2011, but I only found that on a ship-photo site, so nothing is changed. Wikidata also records a 2025 scrapping, sourced to a forum.
- **Old names on COSCO Boston, America and Africa** carry two start or end dates on one statement. This predates the review and there is no source for the correct periods.
- Four ships still have an older China Ocean Shipping or China Shipping Container Lines operator statement open.
- Earlier flags and start dates need Equasis histories.

## Where to fill the gaps
"Used" means the source gave data in this review. The others are untested here and may not have it.

| Missing | Ships | Where to look |
|---|---|---|
| Builder | 70 | A class register: [CCS](https://www.ccs.org.cn), [DNV](https://vesselregister.dnv.com), [ABS](https://ww2.eagle.org), [LR](https://www.lr.org), [ClassNK](https://www.classnk.or.jp). IMO GISIS (free login). Shipbuilder delivery releases. Seaspan's fleet page (used) for its ships |
| Yard number | 117 | US Coast Guard PSIX (used, only ships that called in the US), then the class registers |
| Deadweight | 58 | Class registers, Coast Guard PSIX (used), the owner's annual report |
| Port of registry, missing or out of date | 39 | EU MRV (used, ships calling in Europe), Equasis, class registers |
| Call sign | 18 | ITU MARS (used; search by name), Coast Guard PSIX (used) |
| MMSI | 2 | ITU MARS (used). [VesselFinder](https://www.vesselfinder.com) for a lead |
| TEU, beam, length, speed | see list | COSCO's vessel list (used, listed ships only), class registers |
| Gross tonnage, service year, official name | see list | Equasis, class registers, Coast Guard PSIX |
| Owner | all | Equasis registered owner, [HKEX filings](https://www1.hkexnews.hk), owners' annual reports |
| Operator start dates, earlier flags and names | all | Equasis history (needs your login), [HKEX circulars](https://www1.hkexnews.hk), company releases |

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
About 280 of the company's 466 ships are not on its public list, mostly charters. Try [HKEX filings](https://www1.hkexnews.hk), tonnage providers' fleet lists ([Costamare](https://www.costamare.com), [Danaos](https://www.danaos.com), [MPC](https://www.mpc-container.com), [Global Ship Lease](https://www.globalshiplease.com)) and EU MRV.

### IMO number found on VesselFinder, not yet confirmed
Confirm with Equasis or a class register, then they can be added.

| IMO | Ship | Note |
|---|---|---|
| [9945849](https://www.vesselfinder.com/vessels/details/9945849) | COSCO SHIPPING ARGENTINA | No Coast Guard record, no Wikidata item found |
| [9945851](https://www.vesselfinder.com/vessels/details/9945851) | COSCO SHIPPING URUGUAY | No Coast Guard record, no Wikidata item found |
| [9945875](https://www.vesselfinder.com/vessels/details/9945875) | COSCO SHIPPING PERU | No Coast Guard record, no Wikidata item found |
| [9945887](https://www.vesselfinder.com/vessels/details/9945887) | COSCO SHIPPING CHILE | No Coast Guard record, no Wikidata item found |
| [9300300](https://www.vesselfinder.com/vessels/details/9300300) | TIAN XIANG HE | Wikidata item and Coast Guard still use a former name: Cosco Xiamen |
| [9302554](https://www.vesselfinder.com/vessels/details/9302554) | FAN YA NING DE | Wikidata item and Coast Guard still use a former name: SCT Chile / ALM Wodonga |
| [9290529](https://www.vesselfinder.com/vessels/details/9290529) | FAN YA SHANG HAI | Wikidata item and Coast Guard still use a former name: Maxine / ALM Crystal |

### No IMO number found
- COSCO SHIPPING YANGPU
- COSCO SHIPPING PANAMA
- COSCO SHIPPING BRAZIL
- COSCO SHIPPING MEXICO
- COSCO SHIPPING ORCHID
- XIN China
- COSCO SHIPPING THAMES

Try Equasis by name, or [CCS](https://www.ccs.org.cn). COSCO's list gives their Chinese names, which may help.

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

## Ships with missing information
141 of 173 ships. Owner and operator start date are missing for all of them and are not repeated below. This assumes the follow-up has run.

The last column is from VesselFinder (ship page: `vesselfinder.com/vessels/details/<IMO>`). It is a lead to confirm, not a reference, so none of it is in the file. It gave no builder, yard number or port.

| IMO | Ship | Missing | Out of date | VesselFinder says |
|---|---|---|---|---|
| 9345439 | COSCO Africa | yard no. |  |  |
| 9345427 | COSCO America | yard no. |  |  |
| 9518359 | COSCO Aqaba | port, builder, yard no. |  |  |
| 9518335 | COSCO Ashdod | port, yard no. |  |  |
| 9345403 | COSCO Asia | port, builder, yard no. |  |  |
| 9516404 | COSCO Belgium | builder, yard no. |  |  |
| 9516478 | COSCO Denmark | builder, yard no. |  |  |
| 9516428 | Cosco England | builder, yard no. |  |  |
| 9345415 | COSCO Europe | port, yard no. |  |  |
| 9472189 | COSCO Excellence | TEU, beam, speed |  | beam 48.20 m |
| 9472141 | COSCO Faith | yard no., TEU, beam, speed | port | beam 48.20 m |
| 9472127 | Cosco Fortune | TEU, beam, speed |  | beam 48.20 m |
| 9516416 | Cosco France | builder, yard no. |  |  |
| 9484338 | COSCO Haifa | DWT |  | DWT 49949 t |
| 9448786 | Cosco Indonesia | yard no., DWT, TEU, beam, speed |  | DWT 119889 t, beam 42.80 m |
| 9516454 | COSCO Italy | builder, yard no. |  |  |
| 9448748 | Cosco Japan | TEU, speed |  |  |
| 9355563 | Cosco Kaohsiung | builder, yard no. |  |  |
| 9247871 | COSCO Kiku | port, builder, yard no. |  |  |
| 9448750 | COSCO Korea | DWT, TEU, beam, speed | port | DWT 119713 t, beam 42.80 m |
| 9448774 | Cosco Malaysia | yard no., speed | port |  |
| 9516430 | Cosco Netherlands | builder, yard no. |  |  |
| 9335185 | COSCO New York | yard no., DWT |  | DWT 68234 t |
| 9334923 | COSCO Oceania | builder, yard no. |  |  |
| 9355551 | COSCO Pacific | builder, yard no. |  |  |
| 9448762 | Cosco Philippines | yard no. | port |  |
| 9516466 | COSCO Portugal | builder, yard no. |  |  |
| 9448803 | Cosco Prince Rupert | port, yard no., TEU, beam, speed |  | beam 42.80 m |
| 9789623 | COSCO Shipping Aquarius | builder, yard no., service year |  |  |
| 9783497 | COSCO Shipping Aries | builder, yard no., DWT |  | DWT 197021 t |
| 9783514 | COSCO Shipping Capricorn | builder, yard no., DWT |  | DWT 197087 t |
| 9731913 | Cosco Shipping Danube | MMSI, port, builder, yard no., DWT |  | DWT 111290 t, MMSI 477858800 |
| 9795634 | COSCO Shipping Galaxy | yard no., GT, DWT |  | DWT 198070 t, GT 216359 |
| 9783526 | COSCO Shipping Gemini | yard no., DWT |  | DWT 202015 t |
| 9783502 | COSCO Shipping Leo | builder, yard no., DWT |  | DWT 197061 t |
| 9783538 | COSCO Shipping Libra | yard no., DWT |  | DWT 201823 t |
| 9785811 | COSCO Shipping Lotus | builder, yard no., DWT, service year |  | DWT 146591 t |
| 9795622 | Cosco Shipping Nebula | DWT |  | DWT 197902 t |
| 9789647 | Cosco Shipping Pisces | builder, yard no., DWT |  | DWT 196996 t |
| 9731951 | COSCO Shipping Rhine | builder, yard no., DWT |  | DWT 111189 t |
| 9783473 | COSCO Shipping Sagittarius | yard no., DWT |  | DWT 202133 t |
| 9785794 | COSCO Shipping Sakura | builder, yard no., DWT, service year |  | DWT 146507 t |
| 9789635 | COSCO Shipping Scorpio | yard no., DWT |  | DWT 196913 t |
| 9731949 | COSCO Shipping Seine | builder, yard no. |  |  |
| 9795646 | COSCO Shipping Solar | yard no. |  |  |
| 9783459 | COSCO Shipping Taurus | yard no., DWT |  | DWT 201868 t |
| 9795610 | COSCO Shipping Universe | DWT |  | DWT 198485 t |
| 9783461 | COSCO Shipping Virgo | DWT |  | DWT 201827 t |
| 9731925 | COSCO Shipping Volga | builder, yard no. |  |  |
| 9518347 | COSCO Surabaya | port, builder, yard no. |  |  |
| 9355575 | COSCO Taicang | port, builder, yard no., DWT |  | DWT 111499 t |
| 9448798 | COSCO Thailand | yard no., DWT, TEU, beam |  | DWT 108564 t, beam 42.87 m |
| 9484405 | COSCO Venice | builder, yard no. |  |  |
| 9448815 | COSCO Vietnam | port, yard no., TEU, beam, speed |  | beam 42.80 m |
| 9695169 | CSCL Arctic Ocean | DWT |  | DWT 184320 t |
| 9285976 | CSCL Asia | DWT |  | DWT 101612 t |
| 9695145 | CSCL Atlantic Ocean | DWT |  | DWT 184320 t |
| 9645891 | CSCL Autumn | yard no. |  |  |
| 9645889 | CSCL Bohai Sea | yard no. |  |  |
| 9645918 | CSCL East China Sea | yard no. |  |  |
| 9695121 | CSCL Globe | DWT |  | DWT 184320 t |
| 9695157 | CSCL Indian Ocean | DWT |  | DWT 184320 t |
| 9467263 | CSCL Jupiter | yard no., DWT |  | DWT 155480 t |
| 9467287 | CSCL Mars | DWT |  | DWT 155467 t |
| 9467275 | CSCL Mercury | DWT |  | DWT 155373 t |
| 9467316 | CSCL Neptune | yard no. |  |  |
| 9695133 | CSCL Pacific Ocean | DWT |  | DWT 184320 t |
| 9645920 | CSCL South China Sea | yard no. |  |  |
| 9645853 | CSCL Spring | yard no. |  |  |
| 9466867 | CSCL Star | DWT |  | DWT 155470 t |
| 9645865 | CSCL Summer | yard no. |  |  |
| 9467304 | CSCL Uranus | DWT |  | DWT 155627 t |
| 9467251 | CSCL Venus | DWT |  | DWT 155470 t |
| 9645906 | CSCL Yellow Sea | yard no. |  |  |
| 9073672 | IMO 9073672 | official name, builder, DWT, beam, speed |  | DWT 26758 t, beam 26.00 m |
| 9472139 | Seaspan Development | yard no., DWT, TEU, beam, speed | port | DWT 140609 t, beam 48.20 m |
| 9466245 | Seaspan Glory | port, yard no., DWT, TEU, beam, speed |  | DWT 140637 t, beam 48.20 m |
| 9472177 | Seaspan Harmony | TEU, beam, speed | port | beam 48.20 m |
| 9472165 | Seaspan Hope | yard no., TEU, beam, speed |  | beam 48.20 m |
| 9472153 | Seaspan Pride | yard no., DWT, TEU, beam, speed | port | DWT 140665 t, beam 48.20 m |
| 9400564 | Tian An He | builder, yard no. |  |  |
| 9390616 | Tian Bao He | yard no., DWT |  | DWT 62997 t |
| 9437567 | Tian Fu He | builder, yard no. |  |  |
| 9437531 | Tian Jin He | builder, yard no. |  |  |
| 9400576 | Tian Kang He | builder, yard no. |  |  |
| 9400552 | Tian Li He | builder, yard no. |  |  |
| 9400538 | Tian Long He | builder, yard no., DWT |  | DWT 63195 t |
| 9437555 | Tian Qing He | builder, yard no. |  |  |
| 9437543 | Tian Sheng He | builder, yard no. |  |  |
| 9400526 | Tian Xing He | builder, yard no. |  |  |
| 9400540 | Tian Xiu He | builder, yard no. |  |  |
| 9823625 | Tian You | call sign, builder, GT, DWT, length, beam, speed |  | DWT 37077 t, GT 26787, beam 28.50 m, length 189.99 m, call sign BOKI |
| 9400514 | Tian Yun He | builder, yard no. |  |  |
| 9309966 | Xin Bei Lun | builder, yard no. |  |  |
| 9314246 | Xin Beijing | DWT |  | DWT 111571 t |
| 9523093 | Xin Cang Zhou | call sign, port, builder, yard no. |  | call sign BPKL |
| 9312559 | Xin Chang Sha | port, builder, yard no., DWT |  | DWT 52214 t |
| 9304813 | Xin Chang Shu | call sign, yard no., DWT |  | DWT 69229 t, call sign BPBG |
| 9304772 | Xin Chi Wan | builder, yard no. |  |  |
| 9262118 | Xin Chong Qing | call sign, port, yard no. |  | call sign BPBH |
| 9234331 | Xin Da Lian | call sign, port, yard no. |  | call sign BPAO |
| 9312597 | Xin Dan Dong | builder, yard no. |  |  |
| 9309930 | Xin Fang Cheng | yard no. |  |  |
| 9304796 | Xin Fu Zhou | yard no., DWT |  | DWT 69235 t |
| 9309954 | Xin Hai Kou | builder, yard no. |  |  |
| 9523017 | Xin Hang Zhou | call sign, port, builder, yard no. |  | call sign BPKG |
| 9310044 | Xin Huang Pu | call sign, port, builder, yard no., DWT |  | DWT 52247 t, call sign BPBP |
| 9523108 | Xin Hui Zhou | call sign, port, builder, yard no. |  | call sign BPKM |
| 9523031 | Xin Lan Zhou | call sign, port, builder, yard no. |  | call sign BPKI |
| 9234355 | Xin Lian Yun Gang | port, builder, yard no., DWT |  | DWT 68944 t |
| 9307217 | Xin Los Angeles | yard no., DWT |  | DWT 111889 t |
| 9337925 | Xin Mei Zhou | port, builder, yard no., DWT |  | DWT 102453 t |
| 9310056 | Xin Nan Sha | builder, yard no. |  |  |
| 9262132 | Xin Nan Tong | MMSI, call sign, yard no., DWT |  | DWT 50151 t, call sign BPBJ, MMSI 413063000 |
| 9270464 | Xin Ning Bo | call sign, port, yard no. |  | call sign BPAS |
| 9337913 | Xin Ou Zhou | builder, yard no. |  |  |
| 9270440 | Xin Pu Dong | call sign, port, yard no. |  | call sign BPAP |
| 9304784 | Xin Qin Huang Dao | port, DWT |  | DWT 69303 t |
| 9523005 | Xin Qin Zhou | call sign, port, builder, yard no. |  | call sign BPKF |
| 9270452 | Xin Qing Dao | yard no., DWT |  | DWT 69423 t |
| 9310032 | Xin Quan Zhou | builder, yard no. |  |  |
| 9312561 | Xin Ri Zhao | builder, yard no. |  |  |
| 9309942 | Xin Shan Tou | builder, yard no. |  |  |
| 9262144 | Xin Su Zhou | builder, yard no., DWT |  | DWT 50137 t |
| 9320465 | Xin Tai Cang | builder, yard no. |  |  |
| 9234343 | Xin Tian Jin | yard no. |  |  |
| 9312573 | Xin Wei Hai | yard no. |  |  |
| 9523043 | Xin Wen Zhou | call sign, port, builder, yard no. |  | call sign BPKJ |
| 9328596 | Xin Wu Han | builder, yard no. |  |  |
| 9270476 | Xin Xia Men | call sign, port, builder, yard no. |  | call sign BPBB |
| 9523081 | Xin Xu Zhou | call sign, port, builder, yard no. |  | call sign BPKK |
| 9334935 | Xin Ya Zhou | port, yard no. |  |  |
| 9304801 | Xin Yan Tai | yard no. |  |  |
| 9234367 | Xin Yan Tian | yard no., DWT |  | DWT 68961 t |
| 9320477 | Xin Yang Pu | port, builder, yard no., DWT |  | DWT 52200 t |
| 9310020 | Xin Yang Shan | builder, yard no. |  |  |
| 9262120 | Xin Yang Zhou | call sign, builder, yard no., DWT |  | DWT 50137 t, call sign BPBI |
| 9312585 | Xin Ying Kou | builder, yard no. |  |  |
| 9378814 | Xin Zhan Jiang | builder, yard no. |  |  |
| 9328601 | Xin Zhang Zhou | port, yard no., DWT |  | DWT 52216 t |
| 9523029 | Xin Zheng Zhou | call sign, port, builder, yard no. |  | call sign BPKH |

## Ships that need a second source
VesselFinder agrees with all 10 IMO numbers that were matched by name only, and all 36 MMSI numbers taken from ITU records with no IMO number. Still resting on one source:

- **Charters:** every Seaspan ship relies on Seaspan's undated fleet page. Try Seaspan's annual report (20-F) on [SEC EDGAR](https://www.sec.gov/edgar/search/), or Equasis.
- **Fan Ya Guang Zhou and Fan Ya Tian Jin:** the Coast Guard has these IMO numbers under older names. Try Equasis.

### Existing values with no reference
Builder and length values that predate the review are also often unsourced, and are not listed here. A class register can support both.

| IMO | Ship | Unsourced |
|---|---|---|
| 9484003 | COSCO Aden | port |
| 9345439 | COSCO Africa | port |
| 9345427 | COSCO America | port |
| 9484261 | COSCO Auckland | port |
| 9516404 | COSCO Belgium | port |
| 9335173 | COSCO Boston | port |
| 9484285 | COSCO Colombo | port |
| 9484297 | COSCO Durban | port |
| 9516428 | Cosco England | port |
| 9472141 | COSCO Faith | port |
| 9484302 | COSCO Fos | port |
| 9484326 | COSCO Genoa | port |
| 9484338 | COSCO Haifa | port |
| 9484273 | COSCO Houston | port |
| 9484340 | COSCO Istanbul | port |
| 9516454 | COSCO Italy | port |
| 9484508 | COSCO Izmir | port |
| 9484352 | COSCO Jeddah | port |
| 9355563 | Cosco Kaohsiung | official name, port |
| 9448750 | COSCO Korea | port |
| 9448774 | Cosco Malaysia | official name, port |
| 9335185 | COSCO New York | port |
| 9334923 | COSCO Oceania | port |
| 9355551 | COSCO Pacific | port |
| 9448762 | Cosco Philippines | official name, port |
| 9484376 | COSCO Santos | port |
| 9484388 | COSCO Sao Paulo | port |
| 9757888 | Cosco Shipping Andes | port |
| 9785756 | Cosco Shipping Azalea | port |
| 9757876 | Cosco Shipping Denali | port |
| 9783502 | COSCO Shipping Leo | port |
| 9795660 | COSCO Shipping Planet | port |
| 9731951 | COSCO Shipping Rhine | port |
| 9795610 | COSCO Shipping Universe | port |
| 9783461 | COSCO Shipping Virgo | port |
| 9731925 | COSCO Shipping Volga | port |
| 9516442 | COSCO Spain | port |
| 9448798 | COSCO Thailand | port |
| 9484390 | COSCO Valencia | port |
| 9484405 | COSCO Venice | port |
| 9484417 | COSCO Wellington | port |
| 9695169 | CSCL Arctic Ocean | official name, port |
| 9285976 | CSCL Asia | official name, port |
| 9695145 | CSCL Atlantic Ocean | port |
| 9645891 | CSCL Autumn | port |
| 9645889 | CSCL Bohai Sea | port |
| 9645918 | CSCL East China Sea | port |
| 9695121 | CSCL Globe | official name, port |
| 9695157 | CSCL Indian Ocean | official name, port |
| 9467287 | CSCL Mars | official name |
| 9467275 | CSCL Mercury | official name, port |
| 9695133 | CSCL Pacific Ocean | port |
| 9467299 | CSCL Saturn | official name, port |
| 9645920 | CSCL South China Sea | port |
| 9645853 | CSCL Spring | port |
| 9466867 | CSCL Star | official name, port |
| 9645865 | CSCL Summer | port |
| 9467251 | CSCL Venus | port |
| 9645877 | CSCL Winter | port |
| 9645906 | CSCL Yellow Sea | port |
| 9073672 | IMO 9073672 | flag, MMSI, call sign, port |
| 9472139 | Seaspan Development | port |
| 9472177 | Seaspan Harmony | port |
| 9472153 | Seaspan Pride | port |
| 9400564 | Tian An He | official name, port |
| 9390616 | Tian Bao He | MMSI, port |
| 9300324 | Tian Chang He | MMSI, call sign, port |
| 9437567 | Tian Fu He | MMSI, port |
| 9437531 | Tian Jin He | official name, port |
| 9400576 | Tian Kang He | official name, port |
| 9400552 | Tian Li He | official name, port |
| 9400538 | Tian Long He | port |
| 9437555 | Tian Qing He | official name, port |
| 9437543 | Tian Sheng He | official name, port |
| 9300312 | Tian Shun He | MMSI, call sign, port |
| 9400526 | Tian Xing He | MMSI, port |
| 9400540 | Tian Xiu He | official name, port |
| 9823625 | Tian You | flag |
| 9400514 | Tian Yun He | MMSI, port |
| 9309966 | Xin Bei Lun | MMSI, port |
| 9314246 | Xin Beijing | port |
| 9523093 | Xin Cang Zhou | MMSI |
| 9312559 | Xin Chang Sha | official name |
| 9304813 | Xin Chang Shu | port |
| 9304772 | Xin Chi Wan | MMSI, port |
| 9262118 | Xin Chong Qing | MMSI |
| 9234331 | Xin Da Lian | MMSI |
| 9337949 | Xin Da Yang Zhou | port |
| 9312597 | Xin Dan Dong | MMSI, port |
| 9309930 | Xin Fang Cheng | MMSI, port |
| 9337937 | Xin Fei Zhou | MMSI, port |
| 9304796 | Xin Fu Zhou | MMSI, port |
| 9309954 | Xin Hai Kou | MMSI, port |
| 9523017 | Xin Hang Zhou | MMSI |
| 9314222 | Xin Hong Kong | port |
| 9523108 | Xin Hui Zhou | MMSI |
| 9523031 | Xin Lan Zhou | MMSI |
| 9310056 | Xin Nan Sha | MMSI, port |
| 9262132 | Xin Nan Tong | port |
| 9270464 | Xin Ning Bo | MMSI |
| 9337913 | Xin Ou Zhou | MMSI, port |
| 9270440 | Xin Pu Dong | MMSI |
| 9304784 | Xin Qin Huang Dao | MMSI |
| 9523005 | Xin Qin Zhou | MMSI |
| 9270452 | Xin Qing Dao | MMSI, port |
| 9310032 | Xin Quan Zhou | MMSI, port |
| 9312561 | Xin Ri Zhao | MMSI, port |
| 9309942 | Xin Shan Tou | MMSI, port |
| 9262144 | Xin Su Zhou | port |
| 9320465 | Xin Tai Cang | MMSI, port |
| 9234343 | Xin Tian Jin | MMSI, port |
| 9312573 | Xin Wei Hai | MMSI, port |
| 9523043 | Xin Wen Zhou | MMSI |
| 9328596 | Xin Wu Han | MMSI, port |
| 9270476 | Xin Xia Men | MMSI |
| 9523081 | Xin Xu Zhou | MMSI |
| 9334935 | Xin Ya Zhou | MMSI |
| 9304801 | Xin Yan Tai | MMSI, port |
| 9234367 | Xin Yan Tian | port |
| 9310020 | Xin Yang Shan | MMSI, port |
| 9262120 | Xin Yang Zhou | port |
| 9312585 | Xin Ying Kou | MMSI, port |
| 9378814 | Xin Zhan Jiang | official name, port |
| 9523029 | Xin Zheng Zhou | MMSI |
