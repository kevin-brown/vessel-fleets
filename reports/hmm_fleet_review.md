# HMM container fleet review, 24 December 2026

## Ships that would benefit from an Equasis data pull

Highest priority first. A screenshot of each ship's name, flag and company history.

| Priority | Ships (IMO) | What it settles |
|--:|---|---|
| 1 | Hyundai Earth class (9725110 to 9725160), seen in Equasis | Equasis names no charterer. A current statement from HMM or Zodiac would settle whether HMM still operates them |
| 2 | Hyundai Singapore (9305685), Hyundai Busan (9305659), seen in Equasis | Managed by Navios, no charterer named. A current statement from HMM or Navios would settle whether HMM operates them |
| 3 | Six Seaspan ships, seen in Equasis | Equasis does not show charterers, so the date Ocean Network Express stopped operating them is still unknown |
| 4 | HMM Algeciras (9863297), standing for its 12-ship class | Date of the flag change from Panama to South Korea |
| 5 | HMM Dream (9637222), Oakland (9385013), Colombo (9323508), Nuri (9869162) | Dates of other flag changes |

## Current state

[HMM's vessel fleet page](https://www.hmm21.com/e-service/information/vesselFleets/VesselFleets.do), printed 23 December 2026, lists **95 ships and 994,444 TEU**. It includes chartered ships. `data/wikidata/hmm.csv` holds 12 of them.

| What the batch does | Ships |
|---|--:|
| Create a new item | 33 |
| Add HMM as operator to an existing item | 50 |
| Add or correct a flag on an existing item | 44 |
| Rename an existing item | 26 |

## Before you run `next_quickstatements.txt`

- **It replaces the earlier 163-line batch.** Do not run that one.
- **Seaspan six:** the batch replaces their unreferenced China flag statements with dated Hong Kong ones, sharpens rename dates, updates call sign and tonnages, adds MMSI, and adds Seaspan Corporation as owner of Bravo, Breeze and Brightness.
- **Inferred dates:** an earlier flag or tonnage ends where the next begins.
- **Left as they are:** five Seaspan service entry years that carry a reference; ship managers.
- **Hyundai Singapore and Busan:** the batch creates their items, with no operator. Singapore's service entry month is taken from its name and flag history.
- **Hyundai Earth class:** the batch adds their flag and name histories from Equasis (month precision), adds the container ship class, and replaces the year-only service entry with the exact date. Call sign, MMSI and tonnages already match. It does not add HMM as operator: Equasis shows Zodiac Maritime as manager and no charterer, and HMM does not list them.
- **Ocean Network Express** is ended as operator of the six Seaspan ships, so they leave its list too. The only evidence is that HMM lists them.
- **Old flags, operators and official names** are ended with an unknown date, sourced to HMM's page. No statement gets a start date.
- **Algeciras class flags** change from Panama to South Korea on HMM's page alone; their D7 call signs are Korean.
- **Columbia Shipmanagement:** ended as operator on Marina One and HMM Chittagong, where Equasis shows it only as manager.
- **HMM Chittagong:** the batch adds flag and name history, HMM as owner, and an April 2022 start for HMM as operator. Equasis lists Germany, Malta and Germany all in September 2015; only the last (Germany) is used.
- **Equasis company pages:** all flags agree with HMM's list. The batch adds HMM as registered owner where shown, and adds HMM Integral and HMM Lime, which HMM's list omits. Lime rests on HMM being commercial manager.
- **Not added:** Inferro (9825415), where HMM is only commercial manager, and the 63 tankers, bulk carriers, general cargo ships and car carriers on those pages.
- **Name to check:** HMM's list says Hyundai Goodwill (9347607); Equasis says HMM Goodwill.
- **Marina One:** the batch adds its flag and name history from Equasis. The German flag and the CMA CGM Kepler name, each replaced within a month, get no statement (Kepler is kept as an alias).
- **Translated labels** in non-Latin scripts still show old names.

## All 95 ships

| Ship | IMO | TEU | Flag | Built | Wikidata | Batch changes |
|---|---|--:|---|--:|---|---|
| HAIAN OPUS | 1019113 | 1,781 | Panama | 2024 | new | create |
| HMM ALGECIRAS | 9863297 | 23,964 | South Korea | 2019 | Q96085062 | flag |
| HMM AMETHYST | 9944467 | 13,792 | Liberia | 2023 | Q141256356 | operator, flag, name |
| HMM AQUAMARINE | 9944479 | 13,792 | Liberia | 2023 | new | create |
| HMM BANGKOK | 9323510 | 6,999 | South Korea | 2007 | Q52375716 | operator, flag, name |
| HMM BLESSING | 9742170 | 11,000 | South Korea | 2018 | new | create |
| HMM CEBU | 9312418 | 2,478 | South Korea | 2005 | Q105333739 | operator, flag, name |
| HMM CHITTAGONG | 9701293 | 2,194 | South Korea | 2014 | Q84264182 | operator, flag, name |
| HMM CLOVER | 9998494 | 8,540 | Panama | 2025 | new | create |
| HMM COLOMBO | 9323508 | 6,987 | South Korea | 2007 | Q83603796 | operator, flag, name |
| HMM COPENHAGEN | 9863302 | 23,964 | South Korea | 2019 | Q101934811 | flag |
| HMM DAON | 9869227 | 16,010 | South Korea | 2021 | new | create |
| HMM DAVAO | 9308675 | 2,378 | South Korea | 2005 | Q105321650 | operator, flag, name |
| HMM DHAKA | 9658458 | 2,194 | South Korea | 2013 | Q84263899 | operator, flag, name |
| HMM DIAMOND | 9944481 | 13,792 | Liberia | 2024 | new | create |
| HMM DREAM | 9637222 | 13,154 | South Korea | 2014 | Q52380564 | operator, flag, name |
| HMM DRIVE | 9637246 | 13,154 | South Korea | 2014 | Q52380567 | operator, flag, name |
| HMM DUBLIN | 9863314 | 23,964 | South Korea | 2019 | Q101934864 | flag |
| HMM EMERALD | 9944493 | 13,792 | Liberia | 2023 | new | create |
| HMM FOREST | 9998470 | 8,540 | Panama | 2025 | new | create |
| HMM GAON | 9869174 | 16,010 | South Korea | 2021 | new | create |
| HMM GARAM | 9869186 | 16,010 | South Korea | 2021 | new | create |
| HMM GARNET | 9944455 | 13,792 | Liberia | 2024 | new | create |
| HMM GDANSK | 9863326 | 23,964 | South Korea | 2019 | Q104380655 | flag |
| HMM GREEN | 9998468 | 8,540 | Panama | 2024 | new | create |
| HMM HAMBURG | 9863338 | 23,964 | South Korea | 2019 | Q104380656 | flag |
| HMM HANBADA | 9869203 | 16,010 | South Korea | 2021 | Q111413194 | operator, flag |
| HMM HANUL | 9869239 | 16,010 | South Korea | 2021 | Q113382998 | operator, flag |
| HMM HARMONY | 9981142 | 1,875 | Panama | 2024 | new | create |
| HMM HARVEST | 9712371 | 1,808 | South Korea | 2015 | Q104035131 | operator, flag, name |
| HMM HELSINKI | 9863340 | 23,964 | South Korea | 2020 | Q104380657 | flag |
| HMM HERITAGE | 9712369 | 1,800 | South Korea | 2015 | Q104035130 | operator, flag, name |
| HMM HOPE | 9637234 | 13,154 | South Korea | 2014 | Q83632343 | operator, flag, name |
| HMM IVY | 1015961 | 8,524 | Panama | 2025 | new | create |
| HMM JADE | 9998523 | 8,688 | Panama | 2025 | new | create |
| HMM JAKARTA | 9323522 | 6,987 | South Korea | 2007 | Q83603769 | operator, name |
| HMM JUNIPER | 9998482 | 8,548 | Panama | 2025 | new | create |
| HMM LE HAVRE | 9868314 | 23,964 | South Korea | 2020 | Q110994745 | flag |
| HMM LEAF | 1015959 | 8,524 | Panama | 2025 | new | create |
| HMM MANILA | 9308663 | 2,378 | South Korea | 2005 | Q105321649 | operator, flag, name |
| HMM MASTER | 9981166 | 1,875 | Panama | 2024 | new | create |
| HMM MIR | 9869198 | 16,010 | South Korea | 2021 | new | create |
| HMM MIRACLE | 9981154 | 1,875 | Panama | 2024 | new | create |
| HMM MONGLA | 9658446 | 2,194 | South Korea | 2013 | Q84263896 | operator, flag, name |
| HMM NURI | 9869162 | 16,010 | South Korea | 2021 | Q107073476 | operator, flag |
| HMM OAKLAND | 9385013 | 6,266 | South Korea | 2009 | Q85976754 | operator, flag, name |
| HMM OCEAN | 9976587 | 7,718 | Liberia | 2025 | new | create |
| HMM OPAL | 9955272 | 13,253 | Liberia | 2023 | new | create |
| HMM OSLO | 9868326 | 23,820 | South Korea | 2019 | Q101934970 | flag |
| HMM PARAMOUNT | 9625542 | 5,023 | Liberia | 2013 | Q117027908 | operator, name |
| HMM PEARL | 9944508 | 13,792 | Liberia | 2023 | new | create |
| HMM PERIDOT | 9955258 | 13,253 | Liberia | 2024 | new | create |
| HMM PLATINUM | 9637155 | 5,023 | Liberia | 2013 | Q117028162 | operator, name |
| HMM PREMIUM | 9625530 | 5,023 | Liberia | 2013 | Q117027907 | operator, name |
| HMM PRESTIGE | 9625528 | 5,023 | Liberia | 2013 | Q117027906 | operator, name |
| HMM PRIDE | 9637260 | 13,154 | South Korea | 2014 | Q17513516 | operator, flag, name |
| HMM PRIVILEGE | 9625554 | 5,023 | Liberia | 2013 | Q117027909 | operator, name |
| HMM PROMISE | 9742168 | 11,167 | South Korea | 2018 | new | create |
| HMM RAON | 9869215 | 16,010 | South Korea | 2021 | Q112160843 | operator, flag |
| HMM ROTTERDAM | 9868338 | 23,820 | South Korea | 2020 | Q106680469 | flag |
| HMM RUBY | 9955246 | 13,253 | Liberia | 2023 | new | create |
| HMM SAGE | 9998509 | 8,688 | Panama | 2025 | new | create |
| HMM SAPPHIRE | 9955260 | 13,253 | Liberia | 2023 | new | create |
| HMM SKY | 9976599 | 7,718 | Liberia | 2024 | new | create |
| HMM SOUTHAMPTON | 9868340 | 23,820 | South Korea | 2020 | Q116445480 | flag |
| HMM ST PETERSBURG | 9868364 | 23,820 | South Korea | 2020 | Q104380822 | flag |
| HMM STOCKHOLM | 9868352 | 23,820 | South Korea | 2020 | Q104380821 | flag |
| HMM TACOMA | 9385001 | 6,266 | South Korea | 2009 | Q83489318 | operator, flag, name |
| HMM TOPAZ | 9955284 | 13,253 | Liberia | 2023 | new | create |
| HMM TURQUOISE | 9955296 | 13,253 | Liberia | 2023 | new | create |
| HMM VANCOUVER | 9463085 | 6,258 | South Korea | 2010 | new | create |
| HMM VICTORY | 9637258 | 13,154 | South Korea | 2014 | Q117028164 | operator, flag, name |
| HYUNDAI BRAVE | 9346304 | 8,566 | Marshall Islands | 2008 | Q5962552 | operator |
| HYUNDAI COURAGE | 9347542 | 8,566 | Marshall Islands | 2008 | Q105765372 | operator |
| HYUNDAI DYNASTY | 9347578 | 4,571 | Marshall Islands | 2008 | Q101899355 | operator |
| HYUNDAI FAITH | 9347554 | 8,566 | Marshall Islands | 2008 | Q83639875 | operator |
| HYUNDAI FORCE | 9347566 | 8,566 | Marshall Islands | 2008 | Q83601761 | operator |
| HYUNDAI FORWARD | 9330707 | 4,467 | Marshall Islands | 2007 | Q105764737 | operator |
| HYUNDAI GOODWILL | 9347607 | 4,479 | South Korea | 2008 | Q105765374 | operator |
| HYUNDAI GRACE | 9330721 | 4,571 | Marshall Islands | 2007 | new | create |
| HYUNDAI HONGKONG | 9305661 | 6,999 | Cyprus | 2006 | Q105321535 | operator |
| HYUNDAI SHANGHAI | 9305647 | 6,987 | Cyprus | 2006 | Q83604134 | operator |
| HYUNDAI SUPREME | 9347619 | 4,571 | Marshall Islands | 2008 | Q83652266 | operator, flag |
| HYUNDAI TOKYO | 9305673 | 6,987 | Cyprus | 2006 | Q83604124 | operator |
| HYUNDAI UNITY | 9330719 | 4,571 | Marshall Islands | 2007 | Q105764738 | operator |
| HYUNDAI VOYAGER | 9347580 | 4,571 | Marshall Islands | 2008 | Q105765373 | operator |
| LORRAINE | 9311763 | 2,741 | Liberia | 2006 | Q83585154 | operator, flag |
| MARINA ONE | 9360269 | 2,741 | Liberia | 2007 | Q84261360 | operator, flag, name |
| SEABREEZE | 9472579 | 2,553 | Liberia | 2010 | Q105768781 | operator, flag, name |
| SEASPAN BEAUTY | 9713349 | 10,100 | Singapore | 2015 | Q84254158 | operator, flag |
| SEASPAN BELLWETHER | 9713363 | 10,100 | Singapore | 2015 | Q84254164 | operator, flag |
| SEASPAN BRAVO | 9685322 | 10,100 | Singapore | 2014 | Q84253617 | operator, flag |
| SEASPAN BREEZE | 9685358 | 10,100 | Singapore | 2014 | Q83632067 | operator, flag |
| SEASPAN BRIGHTNESS | 9685346 | 10,100 | Singapore | 2014 | Q84253619 | operator, flag |
| SEASPAN BRILLIANCE | 9685334 | 10,000 | Singapore | 2013 | Q83638053 | operator, flag |
