# COSCO container fleet review (2026-12-25)

## Where it stands
- Batch [91464](https://qs-dev.toolforge.org/batch/91464/) ran: all 1547 lines are on Wikidata.
- `data/wikidata/cosco.csv` (pulled from `main` afterwards) lists 170 ships, up from 7. All names match the sources, as do the flags of the ships on COSCO's own list.
- `next_quickstatements.txt` is a **new** follow-up: 766 lines on 180 ships, 16 of them new items. It has not been run.

## What the follow-up does
- Moves the chartered Seaspan ships that Wikidata still shows under Hong Kong to Singapore, and gives the Singapore ships their new MMSI and call sign (ITU, records updated 20 October 2026).
- Renames COSCO Harmony to Seaspan Harmony and Cosco Hope to Seaspan Hope.
- Adds MMSI numbers to the mainland-flagged ships that had none.
- Replaces the call signs of COSCO Shipping Universe and Virgo, and ports of registry where EU MRV reports Singapore.
- Adds official names to COSCO Thailand and Tian You, and a proper label to Cosco Japan.
- Adds call sign, tonnage, deadweight, dimensions, builder, yard number and references from the CCS and DNV registers.
- Creates 10 more ships whose IMO number the IACS file gives: COSCO Shipping Orchid, Thames, Brazil, Mexico, Yangpu, Panama, Argentina, Uruguay, Peru and Chile.
- Adds operator and particulars to 12 listed ships already on Wikidata (the Fan Ya and Yun He ships), and creates 6 whose IMO number the Coast Guard confirms: COSCO Shipping Lily, Carnation, Peony, Jasmine, Camellia and COSCO Piraeus.

Replaced values are ended with an unknown date, because no source gives the date they ended.

The Singapore and mainland ITU records carry no IMO number. Those ships are matched by name, and by call sign where the Coast Guard has the same one.

## Gaps
- **Charters.** Seaspan's page still names COSCO as charterer, but ITU has Seaspan names for Harmony, Hope, Glory, Development and Pride. Their operator is not changed.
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
| 9300300 | Tian Xiang He | CCS gives this name; Wikidata still says Cosco Xiamen. When was it renamed? |
| 9302554 | Fan Ya Ning De | CCS gives this name; Wikidata still says SCT Chile. When was it renamed? |
| 9290529 | Fan Ya Shang Hai | Not in the IACS file, and the IMO number rests on VesselFinder |

## Ships not covered yet
About 280 of the company's 466 ships are not on its public list, mostly charters. Try [HKEX filings](https://www1.hkexnews.hk), tonnage providers' fleet lists ([Costamare](https://www.costamare.com), [Danaos](https://www.danaos.com), [MPC](https://www.mpc-container.com), [Global Ship Lease](https://www.globalshiplease.com)) and EU MRV.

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
| 9262120 | Xin Yang Zhou | beam | 33.0 | 32.2 | CCS |
| 9262144 | Xin Su Zhou | beam | 33.0 | 32.2 | CCS |
| 9304813 | Xin Chang Shu | GT | 69229.0 | 66452 | CCS |
| 9467263 | CSCL Jupiter | GT | 158000.0 | 151987 | CCS |
| 9518335 | Cosco Ashdod | builder | item Q115162051 | item Q115168196 | CCS |
| 9695121 | CSCL Globe | beam | 60.0 | 58.6 | CCS |
| 9695157 | CSCL Indian Ocean | beam | 60.0 | 58.6 | CCS |
| 9731925 | Cosco Shipping Volga | GT | 94623.0 | 95601 | CCS |
| 9783502 | COSCO Shipping Leo | GT | 199000.0 | 196670 | CCS |
| 9783514 | COSCO Shipping Capricorn | GT | 199000.0 | 196670 | CCS |
| 9785809 | Cosco Shipping Rose | GT | 148500.0 | 143179 | CCS |
| 9223758 | Teng Yun He | beam | 27.0 | 27.6 | CCS |
| 9223760 | Fei Yun He | beam | 27.0 | 27.6 | CCS |
| 9214513 | Qing Yun He | beam | 27.0 | 27.6 | CCS |
| 9223772 | Ling Yun He | beam | 27.0 | 27.6 | CCS |
| 9160712 | Fengyunhe | beam | 27.0 | 27.6 | CCS |
| 9228746 | Jinyunhe | beam | 27.0 | 27.6 | CCS |
| 9228772 | Miyunhe | beam | 27.0 | 27.6 | CCS |
| 9160700 | Songyunhe | beam | 27.0 | 27.6 | CCS |
| 9228758 | Caiyunhe | beam | 27.0 | 27.6 | CCS |
| 9228760 | Qiyunhe | beam | 27.0 | 27.6 | CCS |

Length, beam, deadweight and speed also differ on some ships, mostly by rounding or design figures. The existing values were kept.

## How ships were found
[COSCO Shipping Lines' vessel list](https://lines.coscoshipping.com/home/Services/ship/0) and [Seaspan's fleet page](https://www.seaspancorp.com/operating-fleet/), matched to IMO numbers by name and checked against build year and length. Particulars came from ITU, US Coast Guard, EU MRV, CCS and DNV records.

## Ships that need data lookups
Class societies are from the [IACS ships-in-class file](https://iacs.org.uk/membership/vessels-in-class/) of 17 December. Ships in two registers are listed once, under the one that gives most. Gaps are what will still be missing after the batch is run. All ABS ships are listed; in other groups, only ships with gaps.

| Register | Ships | Still with gaps | Who looks it up |
|---|---|---|---|
| CCS | 161 | 116 | Done |
| Lloyd's Register | 12 | 12 | Public list done; details need your login |
| DNV | 9 | 0 | Done |
| ABS | 17 | 17 | **You: screenshots** |
| No current class | 2 | 2 | **You: Equasis screenshots** |

No register gives MMSI (use [ITU MARS](https://www.itu.int/mmsapp/ShipStation/list)), and none gave TEU or a service date (try the owner's or builder's delivery releases).

### ABS: screenshots needed
[ABS Record](https://absrecord.eagle.org) asks you to accept its terms of use before searching, so I did not use it. Search by IMO number, open the ship, and screenshot the page with flag, port, call sign, builder, hull number, dimensions, gross tonnage and deadweight.

| IMO | Ship | Still missing |
|---|---|---|
| 9516404 | COSCO Belgium | builder, yard no. |
| 9516478 | COSCO Denmark | builder, yard no. |
| 9516428 | Cosco England | builder, yard no. |
| 9472189 | Cosco Excellence | beam, TEU, speed |
| 9472141 | Cosco Faith | beam, TEU, yard no., speed |
| 9472127 | Cosco Fortune | beam, TEU, speed |
| 9516416 | Cosco France | builder, yard no. |
| 9472177 | Cosco Harmony | beam, TEU, speed |
| 9472165 | Cosco Hope | beam, TEU, yard no., speed |
| 9516454 | Cosco Italy | builder, yard no. |
| 9355563 | Cosco Kaohsiung | builder, yard no. |
| 9516430 | Cosco Netherlands | builder, yard no. |
| 9334923 | COSCO Oceania | builder, yard no. |
| 9355551 | Cosco Pacific | builder, yard no. |
| 9516466 | COSCO Portugal | builder, yard no. |
| 9516442 | Cosco Spain | nothing; screenshot would add a reference |
| 9355575 | COSCO Taicang | port, DWT, builder, yard no. |

### Lloyd's Register: screenshots needed for details
The [public list](https://www.lr.org/en/about-us/who-we-are/lr-ships-in-class/) gives only name, flag, owner and build date. [Class Direct](https://classdirect.lr.org) needs a login: screenshot the particulars page (`classdirect.lr.org/lros?lrno=<IMO>`) if you have one.

| IMO | Ship | Still missing |
|---|---|---|
| 9345439 | Cosco Africa | yard no. |
| 9345427 | Cosco America | yard no. |
| 9345403 | Cosco Asia | port, builder, yard no. |
| 9345415 | COSCO Europe | port, yard no. |
| 9448786 | Cosco Indonesia | beam, DWT, TEU, yard no., speed |
| 9448748 | Cosco Japan | TEU, speed |
| 9448750 | COSCO Korea | beam, DWT, TEU, speed |
| 9448774 | Cosco Malaysia | yard no., speed |
| 9448762 | Cosco Philippines | yard no. |
| 9448803 | Cosco Prince Rupert | port, beam, TEU, yard no., speed |
| 9448798 | COSCO Thailand | beam, DWT, TEU, yard no. |
| 9448815 | COSCO Vietnam | port, beam, TEU, yard no., speed |

### CCS: looked up, gaps remain
[CCS Register of Ships](https://www.ccs.org.cn/ccswzen/internationalShipsList?columnid=201900002000000123) has no yard number or TEU. Where it names a builder that I could not match to one Wikidata item with confidence, the name is shown.

| IMO | Ship | Still missing | Register gives builder as |
|---|---|---|---|
| 9228758 | Caiyunhe | port |  |
| 9518359 | Cosco Aqaba | yard no. |  |
| 9518335 | Cosco Ashdod | yard no. |  |
| 9247871 | Cosco Kiku | port, builder, yard no. | Kyokuyo Shipyard Corporation, Shimonoseki |
| 9484364 | COSCO Piraeus | MMSI, yard no., service date |  |
| 9789623 | COSCO Shipping Aquarius | builder, yard no., service date | Nantong COSCO KHI Ship Engineering Co., Ltd. |
| 9945849 | COSCO Shipping Argentina | MMSI, builder, service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9783497 | COSCO Shipping Aries | builder, yard no. | Nantong COSCO KHI Ship Engineering Co., Ltd. |
| 9945837 | COSCO Shipping Brazil | MMSI, builder, service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9785782 | COSCO Shipping Camellia | MMSI, yard no., service date |  |
| 9783514 | COSCO Shipping Capricorn | builder, yard no. | Nantong COSCO KHI Ship Engineering Co., Ltd. |
| 9945904 | COSCO Shipping Carnation | MMSI, builder, yard no., service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9945887 | COSCO Shipping Chile | MMSI, builder, yard no., service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9731913 | Cosco Shipping Danube | MMSI, yard no. |  |
| 9795634 | COSCO Shipping Galaxy | yard no. |  |
| 9785768 | COSCO Shipping Jasmine | MMSI, yard no., service date |  |
| 9783502 | COSCO Shipping Leo | builder, yard no. | Nantong COSCO KHI Ship Engineering Co., Ltd. |
| 9945928 | COSCO Shipping Lily | MMSI, builder, yard no., service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9785811 | COSCO Shipping Lotus | yard no., service date |  |
| 9945863 | COSCO Shipping Mexico | MMSI, builder, yard no., service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9785770 | COSCO Shipping Orchid | MMSI, yard no., service date |  |
| 9945916 | COSCO Shipping Panama | MMSI, builder, yard no., service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9785744 | COSCO Shipping Peony | MMSI, yard no., service date |  |
| 9945875 | COSCO Shipping Peru | MMSI, builder, yard no., service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9789647 | Cosco Shipping Pisces | builder, yard no. | Dalian COSCO KHI Ship Engineering Co.,Ltd. |
| 9731951 | COSCO Shipping Rhine | yard no. |  |
| 9785794 | COSCO Shipping Sakura | yard no., service date |  |
| 9789635 | COSCO Shipping Scorpio | yard no. |  |
| 9731949 | COSCO Shipping Seine | yard no. |  |
| 9731937 | COSCO Shipping Thames | MMSI, yard no., service date |  |
| 9945851 | COSCO Shipping Uruguay | MMSI, builder, service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9731925 | Cosco Shipping Volga | yard no. |  |
| 9945899 | COSCO Shipping Yangpu | MMSI, builder, yard no., service date | COSCO SHIPPING Heavy Industry (Yangzhou) Co., Ltd. |
| 9518347 | Cosco Surabaya | yard no. |  |
| 9484405 | Cosco Venice | yard no. |  |
| 9300300 | Cosco Xiamen | beam, DWT, TEU, official name |  |
| 9645891 | CSCL Autumn | yard no. |  |
| 9645889 | CSCL Bohai Sea | yard no. |  |
| 9645918 | CSCL East China Sea | yard no. |  |
| 9467263 | CSCL Jupiter | yard no. |  |
| 9467316 | CSCL Neptune | yard no. |  |
| 9645920 | CSCL South China Sea | yard no. |  |
| 9645853 | CSCL Spring | yard no. |  |
| 9645865 | CSCL Summer | yard no. |  |
| 9645906 | CSCL Yellow Sea | yard no. |  |
| 9295359 | Fan Ya Tian Jin | port, yard no. |  |
| 9223760 | Fei Yun He | port, builder, yard no. | Shanghai Shipyard Co.,Ltd. |
| 9160712 | Fengyunhe | port, yard no. |  |
| 9228746 | Jinyunhe | port |  |
| 9223772 | Ling Yun He | port, builder, yard no. | Shanghai Shipyard Co.,Ltd. |
| 9228772 | Miyunhe | port |  |
| 9214513 | Qing Yun He | port, yard no. |  |
| 9228760 | Qiyunhe | port |  |
| 9302554 | SCT Chile | port, beam, DWT, TEU, yard no. |  |
| 9160700 | Songyunhe | port, yard no. |  |
| 9223758 | Teng Yun He | port, builder, yard no. | Shanghai Shipyard Co.,Ltd. |
| 9400564 | Tian An He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9390616 | Tian Bao He | yard no. |  |
| 9437567 | Tian Fu He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9437531 | Tian Jin He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9400576 | Tian Kang He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9400552 | Tian Li He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9400538 | Tian Long He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9437555 | Tian Qing He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9437543 | Tian Sheng He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9400526 | Tian Xing He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9400540 | Tian Xiu He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9823625 | Tian You | TEU, speed |  |
| 9400514 | Tian Yun He | builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited,China |
| 9309966 | Xin Bei Lun | yard no. |  |
| 9523093 | Xin Cang Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9312559 | Xin Chang Sha | port, yard no. |  |
| 9304813 | Xin Chang Shu | yard no. |  |
| 9304772 | Xin Chi Wan | yard no. |  |
| 9262118 | Xin Chong Qing | port, yard no. |  |
| 9234331 | Xin Da Lian | port, yard no. |  |
| 9312597 | Xin Dan Dong | builder, yard no. | 大连船舶重工集团有限公司舵轴有限公司 |
| 9309930 | Xin Fang Cheng | yard no. |  |
| 9304796 | Xin Fu Zhou | yard no. |  |
| 9309954 | Xin Hai Kou | yard no. |  |
| 9523017 | Xin Hang Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9310044 | Xin Huang Pu | port, yard no. |  |
| 9523108 | Xin Hui Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9523031 | Xin Lan Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9234355 | Xin Lian Yun Gang | port, yard no. |  |
| 9307217 | Xin Los Angeles | yard no. |  |
| 9337925 | Xin Mei Zhou | port, yard no. |  |
| 9310056 | Xin Nan Sha | yard no. |  |
| 9262132 | Xin Nan Tong | MMSI, yard no. |  |
| 9270464 | Xin Ning Bo | port, yard no. |  |
| 9337913 | Xin Ou Zhou | yard no. |  |
| 9270440 | Xin Pu Dong | port, yard no. |  |
| 9304784 | Xin Qin Huang Dao | port |  |
| 9523005 | Xin Qin Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9270452 | Xin Qing Dao | yard no. |  |
| 9310032 | Xin Quan Zhou | yard no. |  |
| 9312561 | Xin Ri Zhao | yard no. |  |
| 9309942 | Xin Shan Tou | yard no. |  |
| 9262144 | Xin Su Zhou | yard no. |  |
| 9320465 | Xin Tai Cang | yard no. |  |
| 9234343 | Xin Tian Jin | yard no. |  |
| 9312573 | Xin Wei Hai | yard no. |  |
| 9523043 | Xin Wen Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9328596 | Xin Wu Han | yard no. |  |
| 9270476 | Xin Xia Men | port, yard no. |  |
| 9523081 | Xin Xu Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |
| 9334935 | Xin Ya Zhou | port, yard no. |  |
| 9304801 | Xin Yan Tai | yard no. |  |
| 9234367 | Xin Yan Tian | yard no. |  |
| 9320477 | Xin Yang Pu | port, yard no. |  |
| 9310020 | Xin Yang Shan | yard no. |  |
| 9262120 | Xin Yang Zhou | yard no. |  |
| 9312585 | Xin Ying Kou | yard no. |  |
| 9378814 | Xin Zhan Jiang | yard no. |  |
| 9328601 | Xin Zhang Zhou | port, yard no. |  |
| 9523029 | Xin Zheng Zhou | port, builder, yard no. | Shanghai Jiangnan Changxing Heavy Industry Company Limited |

### No current class: screenshots needed
Equasis ship info and history, please.

| IMO | Ship | Still missing |
|---|---|---|
| 9073672 | Full City | beam, DWT, TEU, official name, speed |
| 9290529 | Maxine | port, beam, DWT, TEU, yard no. |

XIN China is on COSCO's list, but I found no IMO number in the IACS file or on VesselFinder. An Equasis search by name may find it.

## Ships that need a second source
VesselFinder agrees with all 10 IMO numbers that were matched by name only, and all 36 MMSI numbers taken from ITU records with no IMO number. Still resting on one source:

- **Charters:** every Seaspan ship relies on Seaspan's undated fleet page. Try Seaspan's annual report (20-F) on [SEC EDGAR](https://www.sec.gov/edgar/search/), or Equasis.
- **Fan Ya Guang Zhou and Fan Ya Tian Jin:** the Coast Guard has these IMO numbers under older names. Try Equasis.

### Existing values with no reference
After the batch. A screenshot or register for the ship's class, above, may support these.

| IMO | Ship | Unsourced |
|---|---|---|
| 9228758 | Caiyunhe | MMSI, builder, yard no., service date |
| 9484003 | Cosco Aden | port, beam, service date |
| 9345439 | Cosco Africa | port, builder, service date |
| 9345427 | Cosco America | port, builder, service date |
| 9518359 | Cosco Aqaba | service date |
| 9518335 | Cosco Ashdod | builder, service date |
| 9345403 | Cosco Asia | length, beam, DWT, service date |
| 9484261 | Cosco Auckland | port, beam, service date |
| 9516404 | COSCO Belgium | port, service date |
| 9335173 | Cosco Boston | port, length, builder, service date |
| 9484285 | Cosco Colombo | port, beam, service date |
| 9516478 | COSCO Denmark | service date |
| 9484297 | Cosco Durban | port, beam, service date |
| 9516428 | Cosco England | port, service date |
| 9345415 | COSCO Europe | builder, service date |
| 9472189 | Cosco Excellence | builder, service date |
| 9472141 | Cosco Faith | port, builder, service date |
| 9472127 | Cosco Fortune | builder, service date |
| 9484302 | Cosco Fos | port, beam, service date |
| 9516416 | Cosco France | service date |
| 9484326 | Cosco Genoa | port, beam, service date |
| 9484338 | COSCO Haifa | port, yard no., service date |
| 9472177 | Cosco Harmony | port, builder, service date |
| 9472165 | Cosco Hope | builder, service date |
| 9484273 | Cosco Houston | port, beam, DWT, service date |
| 9448786 | Cosco Indonesia | builder, service date |
| 9484340 | Cosco Istanbul | port, yard no., service date |
| 9516454 | Cosco Italy | port, service date |
| 9484508 | Cosco Izmir | port, DWT, yard no., service date |
| 9448748 | Cosco Japan | beam, builder, service date |
| 9484352 | Cosco Jeddah | port, yard no., service date |
| 9355563 | Cosco Kaohsiung | port, length, service date, official name |
| 9247871 | Cosco Kiku | service date |
| 9448750 | COSCO Korea | port, builder, service date |
| 9448774 | Cosco Malaysia | port, length, beam, DWT, TEU, builder, service date, official name |
| 9516430 | Cosco Netherlands | service date |
| 9335185 | COSCO New York | port, builder, service date |
| 9334923 | COSCO Oceania | port, service date |
| 9355551 | Cosco Pacific | port, service date |
| 9448762 | Cosco Philippines | port, length, beam, DWT, TEU, builder, service date, official name |
| 9516466 | COSCO Portugal | service date |
| 9448803 | Cosco Prince Rupert | builder, service date |
| 9484376 | Cosco Santos | port, DWT, yard no., service date |
| 9484388 | Cosco Sao Paulo | port, DWT, yard no., service date |
| 9757864 | COSCO Shipping Alps | yard no., service date |
| 9757888 | Cosco Shipping Andes | port, yard no., service date |
| 9783497 | COSCO Shipping Aries | service date |
| 9785756 | Cosco Shipping Azalea | port, yard no., service date |
| 9783514 | COSCO Shipping Capricorn | service date |
| 9731913 | Cosco Shipping Danube | service date |
| 9757876 | Cosco Shipping Denali | port, yard no., service date |
| 9795634 | COSCO Shipping Galaxy | service date |
| 9783526 | COSCO Shipping Gemini | service date |
| 9757840 | COSCO Shipping Himalayas | yard no., service date |
| 9757852 | Cosco Shipping Kilimanjaro | beam, DWT, yard no., service date |
| 9783502 | COSCO Shipping Leo | port, service date |
| 9783538 | COSCO Shipping Libra | service date |
| 9795622 | Cosco Shipping Nebula | yard no., service date |
| 9789647 | Cosco Shipping Pisces | service date |
| 9795660 | Cosco Shipping Planet | port, length, beam, DWT, yard no., service date |
| 9731951 | COSCO Shipping Rhine | port |
| 9785809 | Cosco Shipping Rose | yard no., service date |
| 9783473 | COSCO Shipping Sagittarius | service date |
| 9789635 | COSCO Shipping Scorpio | builder, service date |
| 9731949 | COSCO Shipping Seine | service date |
| 9795646 | Cosco Shipping Solar | length, beam, DWT, service date |
| 9795658 | Cosco Shipping Star | length, beam, GT, DWT, yard no., service date |
| 9783459 | COSCO Shipping Taurus | service date |
| 9795610 | COSCO Shipping Universe | port, yard no., service date |
| 9783461 | COSCO Shipping Virgo | port, yard no., service date |
| 9731925 | Cosco Shipping Volga | port, GT, DWT, service date |
| 9516442 | Cosco Spain | port, length, builder, service date |
| 9518347 | Cosco Surabaya | service date |
| 9355575 | COSCO Taicang | service date |
| 9448798 | COSCO Thailand | port, length, builder, service date |
| 9484390 | Cosco Valencia | port, DWT, yard no., service date |
| 9484405 | Cosco Venice | port, DWT, service date |
| 9448815 | COSCO Vietnam | builder, service date |
| 9484417 | Cosco Wellington | port, DWT, yard no., service date |
| 9300300 | Cosco Xiamen | MMSI, call sign, port, length, GT, builder, yard no., service date, flag |
| 9695169 | CSCL Arctic Ocean | port, yard no., service date, official name |
| 9285976 | CSCL Asia | port, builder, service date, official name |
| 9695145 | CSCL Atlantic Ocean | port, yard no., service date |
| 9645891 | CSCL Autumn | port, length, beam, service date |
| 9645889 | CSCL Bohai Sea | port, length, beam, service date |
| 9645918 | CSCL East China Sea | port, beam, service date |
| 9695121 | CSCL Globe | port, GT, yard no., service date, official name |
| 9695157 | CSCL Indian Ocean | port, GT, yard no., service date, official name |
| 9467263 | CSCL Jupiter | service date |
| 9467287 | CSCL Mars | builder, yard no., service date, official name |
| 9467275 | CSCL Mercury | port, GT, yard no., service date, official name |
| 9467316 | CSCL Neptune | length, beam, GT, DWT, service date |
| 9695133 | CSCL Pacific Ocean | port, GT, yard no., service date |
| 9467299 | CSCL Saturn | port, yard no., service date, official name |
| 9645920 | CSCL South China Sea | port, service date |
| 9645853 | CSCL Spring | port, length, beam, service date |
| 9466867 | CSCL Star | port, GT, builder, yard no., service date, official name |
| 9645865 | CSCL Summer | port, length, service date |
| 9467304 | CSCL Uranus | builder, yard no., service date |
| 9467251 | CSCL Venus | port, GT, builder, yard no., service date |
| 9645877 | CSCL Winter | port, beam, DWT, service date |
| 9645906 | CSCL Yellow Sea | port, length, beam, service date |
| 9302580 | Fan Ya Guang Zhou | MMSI, port, DWT, builder, yard no., service date |
| 9295359 | Fan Ya Tian Jin | MMSI, service date |
| 9223760 | Fei Yun He | MMSI, service date |
| 9160712 | Fengyunhe | MMSI, builder, service date |
| 9073672 | Full City | MMSI, call sign, port, builder, service date, flag |
| 9228746 | Jinyunhe | MMSI, builder, yard no., service date |
| 9223772 | Ling Yun He | MMSI, service date |
| 9290529 | Maxine | MMSI, call sign, length, GT, builder, service date, official name, flag |
| 9228772 | Miyunhe | MMSI, builder, yard no., service date |
| 9214513 | Qing Yun He | MMSI, service date |
| 9228760 | Qiyunhe | MMSI, builder, yard no., service date |
| 9302554 | SCT Chile | MMSI, call sign, length, GT, builder, service date, official name, flag |
| 9160700 | Songyunhe | MMSI, builder, service date |
| 9223758 | Teng Yun He | MMSI, service date |
| 9400564 | Tian An He | port, DWT, service date, official name |
| 9390616 | Tian Bao He | MMSI, port, builder, service date |
| 9300324 | Tian Chang He | MMSI, port, length, yard no., service date |
| 9437567 | Tian Fu He | MMSI, port, DWT, service date |
| 9437531 | Tian Jin He | port, DWT, service date, official name |
| 9400576 | Tian Kang He | port, DWT, service date, official name |
| 9400552 | Tian Li He | port, service date, official name |
| 9400538 | Tian Long He | port, service date |
| 9437555 | Tian Qing He | port, DWT, service date, official name |
| 9437543 | Tian Sheng He | port, DWT, service date, official name |
| 9300312 | Tian Shun He | MMSI, port, length, yard no., service date |
| 9400526 | Tian Xing He | MMSI, port, DWT, service date |
| 9400540 | Tian Xiu He | port, DWT, service date, official name |
| 9823625 | Tian You | builder, yard no., service date |
| 9400514 | Tian Yun He | MMSI, port, DWT, service date |
| 9309966 | Xin Bei Lun | MMSI, port, length, service date |
| 9314246 | Xin Beijing | port, builder, yard no., service date |
| 9523093 | Xin Cang Zhou | MMSI, service date |
| 9312559 | Xin Chang Sha | service date, official name |
| 9304813 | Xin Chang Shu | port, service date |
| 9304772 | Xin Chi Wan | MMSI, port, service date |
| 9262118 | Xin Chong Qing | MMSI, service date |
| 9234331 | Xin Da Lian | MMSI, service date |
| 9337949 | Xin Da Yang Zhou | port, yard no., service date |
| 9312597 | Xin Dan Dong | MMSI, port, length, service date |
| 9309930 | Xin Fang Cheng | MMSI, port, length, service date |
| 9337937 | Xin Fei Zhou | MMSI, port, yard no., service date |
| 9304796 | Xin Fu Zhou | MMSI, port, service date |
| 9309954 | Xin Hai Kou | MMSI, port, length, service date |
| 9523017 | Xin Hang Zhou | MMSI, service date |
| 9314222 | Xin Hong Kong | port, builder, yard no., service date |
| 9310044 | Xin Huang Pu | service date |
| 9523108 | Xin Hui Zhou | MMSI, service date |
| 9523031 | Xin Lan Zhou | MMSI, service date |
| 9234355 | Xin Lian Yun Gang | service date |
| 9307217 | Xin Los Angeles | service date |
| 9337925 | Xin Mei Zhou | service date |
| 9310056 | Xin Nan Sha | MMSI, port, length, service date |
| 9262132 | Xin Nan Tong | port, service date |
| 9270464 | Xin Ning Bo | MMSI, service date |
| 9337913 | Xin Ou Zhou | MMSI, port, DWT, service date |
| 9270440 | Xin Pu Dong | MMSI, service date |
| 9304784 | Xin Qin Huang Dao | MMSI, service date |
| 9523005 | Xin Qin Zhou | MMSI, service date |
| 9270452 | Xin Qing Dao | MMSI, port, service date |
| 9310032 | Xin Quan Zhou | MMSI, port, length, service date |
| 9312561 | Xin Ri Zhao | MMSI, port, length, service date |
| 9309942 | Xin Shan Tou | MMSI, port, length, service date |
| 9262144 | Xin Su Zhou | port, service date |
| 9320465 | Xin Tai Cang | MMSI, port, length, service date |
| 9234343 | Xin Tian Jin | MMSI, port, service date |
| 9312573 | Xin Wei Hai | MMSI, port, length, service date |
| 9523043 | Xin Wen Zhou | MMSI, service date |
| 9328596 | Xin Wu Han | MMSI, port, length, DWT, service date |
| 9270476 | Xin Xia Men | MMSI, service date |
| 9523081 | Xin Xu Zhou | MMSI, service date |
| 9334935 | Xin Ya Zhou | MMSI, service date |
| 9304801 | Xin Yan Tai | MMSI, port, DWT, service date |
| 9234367 | Xin Yan Tian | port, service date |
| 9310020 | Xin Yang Shan | MMSI, port, length, service date |
| 9262120 | Xin Yang Zhou | port, service date |
| 9312585 | Xin Ying Kou | MMSI, port, length, service date |
| 9378814 | Xin Zhan Jiang | port, service date, official name |
| 9328601 | Xin Zhang Zhou | service date |
| 9523029 | Xin Zheng Zhou | MMSI, service date |
