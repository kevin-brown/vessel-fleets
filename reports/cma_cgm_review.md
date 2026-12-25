# CMA CGM fleet review, 25 December 2026 (first batch)

Scope is the spider's: CMA CGM, APL and Mercosul Line.

## The batch: `next_quickstatements.txt`

939 commands:

- **123 existing ships** get CMA CGM as operator. Before this they either had no current operator (111) or only another company (12).
- **31 new items** are created for ships with no Wikidata item found by IMO number or name.
- **Ship details** are filled in where an item lacked them and a citable source had them (see below).
- **25 labels** replace an "IMO 1234567" placeholder with the ship's name.
- **One wrong flag** is fixed: CMA CGM Jacques Saadé (Q103459981) had "Nazism" as its country of registry. It is removed and France added.

**Sources:** every statement the batch adds has a reference (811 lines). The other 97 are labels, descriptions and the one removal, which cannot carry one.

Lint passes with no errors. The preview shows no failing lines and no new problems. It ran against a copy of the items downloaded earlier in the session, because Wikidata was rate-limiting fresh bulk requests.

## Ship details

Sources are the DNV Vessel Register (class society), US Coast Guard PSIX and EU MRV. This covers 208 existing and new ships. The new ships get the same details; the middle column counts existing items only.

| Detail | Added to existing items | Still missing |
|---|---|---|
| Date built | 107 | 100 |
| Beam | 108 | 82 |
| Official name | 73 | 44 |
| Owner (only where it is CMA CGM) | 53 | 140 |
| Port of registry | 44 | 9 |
| Yard number | 39 | 80 |
| Call sign | 34 | 32 |
| Length | 20 | 19 |
| Draught | 18 | not counted |
| Gross tonnage | 10 | 32 |
| Builder | 10 | 55 |
| MMSI | 0 | 140 |

- **MMSI:** I found no citable source. The ITU register did not answer scripted searches, and trackers are not used as references. Equasis would give it.
- **Container capacity (TEU)** was not found in these sources and is not filled.
- **Owner:** single-ship and leasing companies are not added.
- **Bureau Veritas** was not used: its search needs a key from its own web page. Its ships rely on the Coast Guard and EU records.
- **Builder:** yards without a clear Wikidata item are left out.

### Where DNV disagrees with Wikidata

Nothing was changed. DNV is the more authoritative source, so these are worth a look.

| IMO | Item | Ship | Detail | Wikidata | DNV |
|---|---|---|---|---|---|
| 9214678 | Q10573165 | Stena Forecaster | length | 179.2 | 195.3 |
| 9461881 | Q84257078 | APL Le Havre | length | 349 | 354.24 |
| 9461893 | Q84257076 | APL Qingdao | length | 349 | 354.24 |
| 9631955 | Q83493216 | APL Temasek | gross tonnage | 166253 | 169423 |
| 9631979 | Q29378806 | APL Raffles | length | 369 | 397.56 |
| 9631979 | Q29378806 | APL Raffles | length | 368.5 | 397.56 |
| 9631979 | Q29378806 | APL Raffles | gross tonnage | 151963 | 169423 |
| 9631981 | Q52380526 | APL Changi | length | 369 | 397.88 |
| 9631981 | Q52380526 | APL Changi | gross tonnage | 151963 | 169423 |
| 9631993 | Q83489266 | APL Vanda | length | 368.5 | 397.88 |
| 9631993 | Q83489266 | APL Vanda | gross tonnage | 151963 | 169423 |
| 9632002 | Q52380532 | APL Singapura | length | 368.5 | 397.56 |
| 9632002 | Q52380532 | APL Singapura | gross tonnage | 151963 | 169423 |
| 9632014 | Q52380536 | APL Merlion | length | 369 | 397.88 |
| 9632014 | Q52380536 | APL Merlion | length | 368.5 | 397.88 |
| 9632014 | Q52380536 | APL Merlion | gross tonnage | 151015 | 168423 |
| 9632026 | Q83490438 | APL Fullerton | length | 368.5 | 397.88 |
| 9632026 | Q83490438 | APL Fullerton | gross tonnage | 151963 | 168423 |
| 9632040 | Q52380537 | APL Sentosa | gross tonnage | 151015 | 152350 |
| 9729075 | Q84264158 | CMA CGM Rodolphe | gross tonnage | 95256 | 96223 |
| 9729087 | Q84264160 | CMA CGM Carl Antoine | gross tonnage | 95256 | 96223 |
| 9729099 | Q84264165 | CMA CGM Lisa Marie | gross tonnage | 95256 | 96223 |
| 9729104 | Q84264166 | CMA CGM Jacques Joseph | gross tonnage | 95256 | 96223 |
| 9729128 | Q84264173 | CMA CGM Jean Gabriel | gross tonnage | 95256 | 96223 |

## Judgement calls

- **Which ships.** Those the EU MRV 2025 report lists under a CMA CGM company (CMA CGM SA, CMA Ships, CMA CGM International Shipping, CMA CGM Asia Shipping) and that carry a CMA CGM or APL name. That company is the ship manager in the ISM sense. I took it, together with the name, as enough for operator.
- **Age of the evidence.** The report covers 2025. A tracker was used to check current names, but a ship could have left since.
- **APL ships** in this batch get CMA CGM as operator, because that is the company the source names.
- **12 ships keep a second operator** (CPO, Reederei Nord, Columbia, Seatrade, Zeaborn). These look like former managers or owners, but I have no end dates, so I left them.
- **No start dates** on the new operator statements: the source gives none.
- **Flags added** come from the EU MRV port of registry, DNV or the US Coast Guard.
- **Coast Guard records** are used only where the newest certificate is from 2020 or later.
- **Left out:** Mont Ventoux (9129586) and Aknoul (8917883), which are under CMA companies but carry other names. 
- **Stena Forecaster** stays as CMA CGM's: The Ferry Site and Stena RoRo's fleet page both say so.

## Not covered yet

This is not the whole fleet. CMA CGM runs about 700 ships.

- **Chartered ships.** These need the tonnage providers' fleet lists. Well over 100 Wikidata items with CMA CGM-type names still have no operator, some of them long sold or renamed.
- **Ships that did not call in Europe** in 2025 under a CMA company, and recent deliveries.
- **Mercosul Line and most APL ships** outside the EU report.
- **Out-of-date flags:** see the last section.
- **CMA CGM Orsay** (1028059, Q142289146) is still labelled "IMO 1028059". I had only a tracker for the name.

A sensible next batch is the chartered ships, starting with Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas.

## Open questions

Equasis screenshots of the name, flag and company history (https://www.equasis.org, search by IMO number):

| IMO | Ship | What it settles |
|---|---|---|
| 9265586 | CMA CGM Agadir (Q85214874) | Now named NOAH, Antigua and Barbuda flag (US Coast Guard agrees). When did CMA CGM stop operating it? It is still in the CSV |
| 8616283 | President Truman (Q52332709) | US Coast Guard says scrapped. The APL operator statement has no end date |
| 9632038 | MOL Quintet (Q83490519) | Now APL Esplanade. Date of the rename |
| 9597501 | APL Phoenix (Q116980528) | A tracker shows CMA CGM Phoenix, US flag. Date of the rename and flag change |
| 9454436 | CMA CGM Marco Polo (Q761593) | Wikidata says United Kingdom, now Bahamas. Flag periods |

## Flags that look out of date

Nothing in the batch changes these. A tracker (VesselFinder, a lead only) shows a different flag from Wikidata. Each needs a dated history (Equasis) before a new period can be written.

| IMO | Item | Current name | Wikidata flag | Tracker flag | EU MRV 2025 port |
|---|---|---|---|---|---|
| 9220861 | Q52350310 | CMA CGM SAHARA | The Bahamas | Morocco | TANGER |
| 9234135 | Q84266016 | CMA CGM GUARANI | Brazil | Singapore | SINGAPORE |
| 9246683 | Q84260670 | CMA CGM PARANAGUA | Liberia | Malta | Valletta |
| 9294173 | Q84264432 | CMA CGM SAN ANTONIO | Marshall Islands | Malta | VALLETTA |
| 9295218 | Q84264430 | CMA CGM NINGBO | United States | Malta | Valletta |
| 9299630 | Q52355062 | CMA CGM NABUCCO | France | Cyprus | Limassol |
| 9299642 | Q2931717 | CMA CGM FIDELIO | France | Malta | Valetta |
| 9303780 | Q105303571 | CMA CGM NAVEGANTES | Liberia | Malta | Valetta |
| 9315953 | Q84264489 | CMA CGM SYDNEY | Panama | Malta | Valletta |
| 9322463 | Q105764485 | CMA CGM MARLIN | Italy | Malta | Valetta |
| 9322475 | Q105764487 | CMA CGM BARRACUDA | Italy | Malta | – |
| 9322487 | Q83631953 | CMA CGM DOLPHIN | Italy | Malta | Valletta |
| 9322499 | Q52375687 | CMA CGM MANTA RAY | Italy | Malta | Valletta |
| 9323481 | Q83638316 | CMA CGM ABIDJAN | Liberia | Malta | – |
| 9348431 | Q105765396 | CMA CGM SAVANNAH | People's Republic of China | Malta | Valletta |
| 9356696 | Q52377431 | CMA CGM F.SAGAN | Panama | Malta | VALLETTA |
| 9357547 | Q84260098 | CMA CGM SAIGON | Liberia | Malta | VALLETTA |
| 9362736 | Q84261635 | CMA CGM CEBU | Liberia | Malta | – |
| 9363417 | Q105765964 | CMA CGM MONTREAL | The Bahamas | Malta | Valletta |
| 9376892 | Q83641655 | CMA CGM NOUADHIBOU | Liberia | Malta | Valetta |
| 9377133 | Q84261344 | CMA CGM SEMARANG | Panama | India | Valletta |
| 9400291 | Q85981109 | CMA CGM OSAKA | Panama | Malta | Valetta |
| 9410727 | Q2388024 | CMA CGM ANDROMEDA | United Kingdom | Malta | Valletta |
| 9412830 | Q86059980 | CMA CGM SURABAYA | Panama | Malta | Valletta |
| 9443463 | Q84262116 | CMA CGM LEBU | Hong Kong | Malta | Valletta |
| 9449106 | Q84262061 | CMA CGM MENDELSSOHN | Liberia | India | Valletta |
| 9450624 | Q105767912 | CMA CGM DALILA | France | Malta | VALLETTA |
| 9450636 | Q105767913 | CMA CGM TITUS | France | Malta | VALLETTA |
| 9454450 | Q5012848 | CMA CGM JULES VERNE | France | Malta | valletta |
| 9461594 | Q52379356 | CMA CGM DAKHLA | Cyprus | Morocco | CASABLANCA |
| 9471214 | Q84262120 | CMA CGM TARRAGONA | Israel | Malta | Valletta |
| 9491628 | Q105769553 | CMA CGM MAPUTO | Liberia | Malta | VALLETTA |
| 9550307 | Q117026164 | CMA CGM NACALA | Panama | Malta | Valletta |
| 9596313 | Q84262771 | CMA CGM FUZHOU | Singapore | Malta | VALLETTA |
| 9629380 | Q83642608 | CMA CGM TOKYO | Liberia | Malta | VALLETTA |
| 9635652 | Q83638031 | CMA CGM VOLTAIRE | Liberia | Malta | – |
| 9679892 | Q83638591 | CMA CGM CONGO | Liberia | Malta | – |
| 9690092 | Q108769779 | CMA CGM ORANGE | Liberia | Malta | Valletta |
| 9709192 | Q104034959 | CMA CGM CAYENNE | France | Malta | VALLETTA |
| 9732606 | Q104036003 | CMA CGM YUKON | Marshall Islands | Malta | Valletta |
| 9756092 | Q107073206 | CMA CGM WHITE | Liberia | Malta | Valletta |
| 9776418 | Q50016014 | CMA CGM ST EXUPERY | France | Malta | Valetta |
| 9809825 | Q104378566 | CMA CGM FORTDEFRANCE | France | Malta | VALLETTA |
| 9809837 | Q104378567 | CMA CGM FORT ROYAL | France | Malta | VALLETTA |
| 9845659 | Q101934185 | CMA CGM KOUROU | Cyprus | France | MARSEILLE |
| 9261906 | Q22248256 | CMACGM FORTSTE MARIE | France | Malta | VALLETTA |
| 9809849 | Q104378568 | CCFORT SAINT CHARLES | France | Malta | – |
| 9809851 | Q104378569 | CC FORT FLEUR DEPEE | France | Malta | VALLETTA |
| 9301433 | Q84260816 | CMA CGM MALTA | Madeira | Malta | Valletta |
| 9321902 | Q84264535 | CMA CGM ISKENDERUN | Madeira | Malta | Valetta |
| 9344655 | Q84261227 | CMA CGM BALBOA | Liberia | Malta | Valletta |
| 9347293 | Q84261241 | CMA CGM DAVAO | Liberia | Malta | Valletta |
| 9365790 | Q5012847 | CMA CGM BUTTERFLY | Germany | Bahamas | Nassau |
| 9365805 | Q83578120 | CMA CGM IVANHOE | Germany | Malta | VALLETTA |
| 9445576 | Q84262071 | CMA CGM DEBUSSY | Liberia | Malta | Valletta |
| 9690107 | Q108377129 | CMA CGM RED | Liberia | Malta | Valletta |
| 9454448 | Q5012846 | CMA CGM VON HUMBOLD | United Kingdom | Malta | valletta |
