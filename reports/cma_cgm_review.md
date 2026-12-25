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

## Gaps ship by ship

192 of the 208 ships are missing something, rest on a weak single source, or both.

### Where to look

| Gap | Ships missing it | Possible sources | Access |
|---|---|---|---|
| MMSI | 140 | [Equasis](https://www.equasis.org), [IMO GISIS](https://gisis.imo.org), [ITU MARS](https://www.itu.int/mmsapp/ShipStation/list) | Equasis and GISIS need your login. Search MARS in a browser |
| Call sign | 32 | Equasis, ITU MARS, the ship's class register | As above |
| Owner | 140 | Equasis registered owner, CMA CGM releases | Login. Leave out single-ship and leasing companies |
| Build date, size, tonnage | 16 build date, 82 beam, 19 length, 32 tonnage | [Bureau Veritas](https://marine-offshore.bureauveritas.com/bv-fleet), [Lloyd's Register](https://www.lr.org), [ABS](https://ww2.eagle.org), [ClassNK](https://www.classnk.or.jp), [RINA](https://www.rina.org); Equasis names the class society | Mostly browser search |
| Builder, yard number | 55 builder, 80 yard number | Class register, shipbuilder delivery releases | Browser |
| Official name | 44 | Equasis name history, class register | Login or browser |
| Home port, flag | 9 port, 3 flag | EU MRV, class register, Equasis flag history | MRV is open |
| Container capacity (TEU) | all, not checked against existing items | [CMA CGM Group news](https://www.cmacgm-group.com/en/news-media), shipbuilder releases, class register | Open or browser |

### Where to find a second source

| Claim | Ships | What it rests on now | Second source |
|---|---|---|---|
| Operator | 106 | EU MRV company, which is the ship manager | CMA CGM releases and [fleet pages](https://www.cma-cgm.com) (browser only), Equasis company history, charter lists from Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas |
| Flag | 43 | MRV port of registry, or a Coast Guard record older than 2024 | Equasis flag history, class register, [Paris MoU](https://parismou.org/inspection-search) or [Tokyo MoU](https://apcis.tmou.org/public/) inspections |
| Size or build year | 45 | US Coast Guard record only | Class register, Equasis |

Ships where DNV names a CMA CGM company as owner or manager are not listed for operator. That DNV record is not yet cited on the operator statement.

### The list

"Register" is where I already found the ship: DNV, US Coast Guard (USCG), or neither. For "neither", start with Equasis. "Needs a second source" covers only statements this batch adds.

| Ship | IMO | Item | Missing | Needs a second source | Register |
|---|---|---|---|---|---|
| APL Barcelona | 9462043 | Q84262282 | MMSI | – | DNV |
| APL Boston | 9597496 | Q117046834 | owner, yard no. | operator, size or build year | USCG |
| APL Cairo | 9234109 | Q84266010 | MMSI | – | DNV |
| APL Columbus | 9597525 | Q117046837 | owner, beam, yard no. | operator | USCG |
| APL DETROIT | 9632208 | Q112161591 | MMSI, owner, beam, yard no., official name | – | USCG |
| APL Dublin | 9601314 | Q84262774 | MMSI, owner | – | DNV |
| APL Fullerton | 9632026 | Q83490438 | MMSI | – | DNV |
| APL Gwangyang | 9461879 | Q84257075 | MMSI | – | DNV |
| APL Le Havre | 9461881 | Q84257078 | MMSI | – | DNV |
| APL Miami | 9597549 | Q83641591 | MMSI, owner, beam, yard no. | operator | USCG |
| APL New York | 9597484 | Q107071875 | MMSI, owner, beam, yard no., length | operator | USCG |
| APL Paris | 9601302 | Q83631877 | MMSI, owner | – | DNV |
| APL Pheonix | 9597501 | Q116980528 | MMSI, owner, beam, yard no., official name, call sign, tonnage, home port | operator, flag | neither |
| APL Pusan | 9234123 | Q84266014 | MMSI | – | DNV |
| APL Qingdao | 9461893 | Q84257076 | MMSI | – | DNV |
| APL Saipan | 9239850 | new | MMSI, owner, build date, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| APL Salalah | 9462029 | Q84262277 | MMSI | – | DNV |
| APL Savannah | 9597513 | Q83651781 | MMSI, owner, beam, yard no. | operator | USCG |
| APL Southampton | 9462017 | Q83638404 | MMSI, owner | – | DNV |
| APL Temasek | 9631955 | Q83493216 | MMSI | – | DNV |
| APL Vancouver | 9597472 | Q117046832 | owner, yard no. | operator, size or build year | USCG |
| APL Vanda | 9631993 | Q83489266 | MMSI | – | DNV |
| APL Yangshan | 9462031 | Q84262279 | MMSI | – | DNV |
| Akadimos | 9706308 | Q104034827 | owner, official name | operator, size or build year | USCG |
| Anassa | 9312652 | Q84261029 | MMSI, official name | – | DNV |
| Bomar Caen | 9301433 | Q84260816 | MMSI, official name | – | DNV |
| CC CHAMPS ELYSEES | 9839131 | Q104379689 | owner, beam, builder, official name | operator | neither |
| CMA CGM Adonis | 9882528 | new | MMSI, owner, beam, yard no., builder, tonnage, length | operator, flag, size or build year | USCG |
| CMA CGM Africa Three | 9451939 | Q52379277 | owner, beam, yard no. | operator | USCG |
| CMA CGM Africa Two | 9451927 | Q83632235 | MMSI, owner, beam | operator | neither |
| CMA CGM Altamira | 9961350 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Ambition | 9951551 | new | MMSI, owner | flag | DNV |
| CMA CGM Amerigo Vespucci | 9454395 | Q2931715 | home port | – | USCG |
| CMA CGM Andromeda | 9410727 | Q2388024 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Antoine de Saint Exupery | 9776418 | Q50016014 | owner, yard no., call sign | operator | neither |
| CMA CGM Apollon | 9882516 | new | MMSI, owner, beam, yard no., builder, tonnage, length | operator, flag, size or build year | USCG |
| CMA CGM Aquila | 9410741 | Q83631926 | MMSI, owner, beam, yard no. | operator, flag | USCG |
| CMA CGM Argon | 9996692 | new | MMSI, owner | flag | DNV |
| CMA CGM Barracuda | 9322475 | Q105764487 | owner, beam | operator | USCG |
| CMA CGM Benjamin Franklin | 9706891 | Q22248113 | beam, builder | – | USCG |
| CMA CGM Big Sur | 9938169 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Blue Whale | 9317963 | Q83641264 | MMSI, owner, yard no. | operator, flag, size or build year | USCG |
| CMA CGM Callisto | 9410753 | Q83638403 | MMSI, owner, yard no. | operator, flag, size or build year | USCG |
| CMA CGM Cape Cod | 9938133 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Carl Antoine | 9729087 | Q84264160 | MMSI, owner | – | DNV |
| CMA CGM Cayenne | 9709192 | Q104034959 | owner, beam | operator | USCG |
| CMA CGM Cedrus | 9938121 | new | MMSI, owner, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| CMA CGM Cendrillon | 9449819 | Q83638589 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Centaurus | 9410777 | Q83631982 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Chiwan | 9224312 | Q114988068 | MMSI | – | DNV |
| CMA CGM Chopin | 9280603 | Q83630920 | MMSI, owner, beam, yard no. | operator | neither |
| CMA CGM Cobalt | 9996680 | new | MMSI, owner | flag | DNV |
| CMA CGM Columba | 9410789 | Q83631369 | MMSI, owner, yard no. | operator, flag, size or build year | USCG |
| CMA CGM Columbia | 9722663 | Q104035593 | owner, beam | operator | USCG |
| CMA CGM Concorde | 9839208 | Q140701241 | MMSI, owner, beam, yard no., builder, call sign | – | neither |
| CMA CGM Congo | 9679892 | Q83638591 | MMSI | – | DNV |
| CMA CGM Constanza | 9471202 | Q126202898 | MMSI, owner, beam, yard no., call sign | operator | USCG |
| CMA CGM Corte Real | 9454400 | Q1593454 | – | size or build year | USCG |
| CMA CGM Eiffel | 9248112 | Q106319806 | MMSI, owner, beam, call sign, length | operator | USCG |
| CMA CGM Elbe | 9674529 | Q141437618 | MMSI, owner, yard no., tonnage | size or build year | USCG |
| CMA CGM Endurance | 9951549 | new | MMSI, owner | flag | DNV |
| CMA CGM Ermitage | 9961295 | Q130361050 | MMSI, owner, beam, yard no., call sign | operator | neither |
| CMA CGM Estelle | 9729116 | Q84264171 | MMSI, owner | – | DNV |
| CMA CGM Everglade | 9894985 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length, home port, flag | operator | neither |
| CMA CGM Fort Bourbon | 9966752 | new | MMSI, owner | flag | DNV |
| CMA CGM Fort De France | 9809825 | Q104378566 | owner, beam, builder | operator | USCG |
| CMA CGM Fort Fleur Depee | 9809851 | Q104378569 | owner, beam, builder, official name | operator | USCG |
| CMA CGM Fort James | 9966764 | new | MMSI, owner | flag | DNV |
| CMA CGM Fort Royal | 9809837 | Q104378567 | owner, beam, builder | operator | neither |
| CMA CGM Fort Saint Charles | 9809849 | Q104378568 | owner, beam, builder, official name | operator | neither |
| CMA CGM Fort St Pierre | 9261891 | Q2931718 | owner, beam, call sign | operator | USCG |
| CMA CGM Fort Ste Marie | 9261906 | Q22248256 | owner, beam, yard no. | operator | USCG |
| CMA CGM Galapagos | 9894997 | new | MMSI, owner, yard no., builder, tonnage, home port | operator, size or build year | USCG |
| CMA CGM Ganges | 9718117 | new | MMSI, owner, build date, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| CMA CGM Gemini | 9410791 | Q83597654 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Georg Forster | 9702144 | Q21512813 | beam | – | neither |
| CMA CGM Goya | 9365972 | Q52377771 | owner, beam | operator | neither |
| CMA CGM Grace Bay | 9938145 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Greenland | 9895006 | Q138027004 | MMSI, owner, beam, yard no., call sign | – | neither |
| CMA CGM Gulf Express | 9239874 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | USCG |
| CMA CGM Hamlet | 9763710 | Q57313725 | MMSI | – | DNV |
| CMA CGM Helium | 9996721 | new | MMSI, owner | flag | DNV |
| CMA CGM Hermes | 9882499 | Q141255687 | MMSI, owner, build date, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| CMA CGM Innovation | 9951525 | new | MMSI | flag | DNV |
| CMA CGM Iron | 9996678 | new | MMSI, owner | flag | DNV |
| CMA CGM Ivanhoe | 9365805 | Q83578120 | MMSI | – | DNV |
| CMA CGM Jacques Cartier | 9454450 | Q5012848 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Jacques Joseph | 9729104 | Q84264166 | MMSI, owner, beam, yard no., official name | – | DNV |
| CMA CGM Jacques Saadé | 9839179 | Q103459981 | owner, beam, builder, official name | operator, flag | neither |
| CMA CGM Jean Gabriel | 9729128 | Q84264173 | MMSI, owner | – | DNV |
| CMA CGM Jean Mermoz | 9776420 | Q83493152 | MMSI, owner, beam | operator | neither |
| CMA CGM Kailas | 9339545 | Q84261011 | MMSI, owner, beam | operator | USCG |
| CMA CGM Khao Sok | 9925837 | Q136745427 | MMSI, owner, beam, yard no., builder, call sign | – | neither |
| CMA CGM Kimberley | 9894973 | new | MMSI, owner, beam, yard no., builder, tonnage, length, home port | operator, flag, size or build year | USCG |
| CMA CGM Kou Rou | 9845659 | Q101934185 | MMSI, owner, beam, tonnage, length | operator | neither |
| CMA CGM La Traviata | 9299795 | Q2116458 | – | operator, size or build year | USCG |
| CMA CGM Lamartine | 9409194 | Q83637668 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Laperouse | 9454412 | Q5012850 | – | size or build year | USCG |
| CMA CGM Lisa Marie | 9729099 | Q84264165 | MMSI, owner | – | DNV |
| CMA CGM Loire | 9674531 | Q102159323 | MMSI, owner, tonnage | operator, size or build year | USCG |
| CMA CGM Louga | 9745550 | Q83651955 | MMSI, owner, builder | flag | DNV |
| CMA CGM Louis Bleriot | 9776432 | Q106322080 | MMSI, owner, beam | operator | neither |
| CMA CGM Louvre | 9839143 | Q104379690 | owner, beam | operator | neither |
| CMA CGM Marseille | 9709207 | Q104034960 | MMSI, owner, beam, yard no., call sign | – | USCG |
| CMA CGM Maui | 9938157 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Mermaid | 9961283 | Q125946647 | MMSI, owner, yard no., call sign | – | neither |
| CMA CGM Mombasa | 9367815 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Montmartre | 9839155 | Q104379692 | owner, beam | operator | neither |
| CMA CGM Montoir | 9348443 | Q105765397 | MMSI | – | DNV |
| CMA CGM Mozart | 9280615 | Q52354029 | owner, beam | operator, size or build year | USCG |
| CMA CGM Murcia | 9461594 | Q52379356 | owner | operator | neither |
| CMA CGM Nabucco | 9299630 | Q52355062 | owner, yard no. | operator, size or build year | USCG |
| CMA CGM Nador | 9396696 | Q83490730 | owner, beam | operator | neither |
| CMA CGM Neva | 9745548 | Q84264223 | MMSI, owner, builder | – | DNV |
| CMA CGM Niagara | 9722675 | Q83492904 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM ORSAY | 1028059 | Q142289146 | MMSI, owner, beam, yard no., official name, call sign | – | USCG |
| CMA CGM Osiris | 9882504 | new | MMSI, owner, build date, beam, yard no., builder, tonnage, length | operator, flag | USCG |
| CMA CGM Palais Royal | 9839181 | Q104379694 | owner, beam, builder | operator | neither |
| CMA CGM Pelleas | 9365788 | Q83601901 | MMSI | flag | DNV |
| CMA CGM Platinum | 9996707 | new | MMSI, owner | flag | DNV |
| CMA CGM Pregolia | 9745500 | Q84264220 | MMSI, owner, builder | – | DNV |
| CMA CGM Puget | 9248124 | Q83631968 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Red | 9690107 | Q108377129 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CMA CGM Rivoli | 9839193 | Q104379696 | owner, beam, builder | operator | neither |
| CMA CGM Rodolphe | 9729075 | Q84264158 | MMSI, owner, builder | – | DNV |
| CMA CGM Rundale | 9961300 | Q131183110 | MMSI, owner, beam, yard no., call sign | operator | neither |
| CMA CGM Saint Germain | 9987201 | Q136205526 | MMSI, owner, beam, call sign | operator, flag | neither |
| CMA CGM Saint Laurent | 9709219 | Q83642092 | MMSI, owner, beam, yard no., official name, call sign | operator | USCG |
| CMA CGM Salamanque | 9961348 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Samson | 9436379 | Q83638082 | owner, builder | – | DNV |
| CMA CGM Seine | 9987196 | Q134822879 | MMSI, owner, beam, call sign | operator, flag | neither |
| CMA CGM Sinnamary | 9845673 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Sintra | 9961362 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Sorbonne | 9839210 | Q110471341 | MMSI, owner, beam, yard no., builder, call sign, tonnage, home port, flag | operator | neither |
| CMA CGM Sydney | 9315953 | Q84264489 | MMSI, owner, beam | operator | USCG |
| CMA CGM Tage | 9674555 | Q124067568 | MMSI, owner, yard no., builder, tonnage | operator, flag, size or build year | USCG |
| CMA CGM Tiga | 9938418 | Q136745445 | MMSI, owner, beam, yard no., builder, call sign | – | neither |
| CMA CGM Titan | 9399222 | Q83638036 | MMSI, owner, yard no. | operator, flag, size or build year | USCG |
| CMA CGM Tivoli | 9961312 | Q134561444 | MMSI, owner, beam, yard no., call sign, tonnage | – | neither |
| CMA CGM Tokyo | 9629380 | Q83642608 | MMSI, owner, beam | operator | DNV |
| CMA CGM Trocadero | 9839167 | Q109061900 | MMSI, owner, beam, call sign, tonnage, flag | operator | neither |
| CMA CGM Ural | 9705079 | Q101922824 | MMSI, owner, builder, tonnage | operator, size or build year | USCG |
| CMA CGM Vasco de Gama | 9706889 | Q21168542 | beam, builder | – | neither |
| CMA CGM Vendome | 9987213 | new | MMSI, owner, build date, beam, yard no., builder, call sign, tonnage, length | operator, flag | neither |
| CMA CGM Zephyr | 9882487 | new | MMSI, owner, yard no., builder, tonnage, home port | operator, flag, size or build year | USCG |
| CMA CGM Zheng He | 9706906 | Q21657725 | beam | – | neither |
| CMA Cgm Pegasus | 9399210 | Q85980835 | MMSI, owner, yard no. | operator, size or build year | USCG |
| CPO Jacksonville | 9445576 | Q84262071 | MMSI, owner, beam, official name | operator | DNV |
| Cap Pasley | 9344655 | Q84261227 | MMSI, official name | – | DNV |
| Cartagena Trader | 9436422 | Q83652490 | MMSI, builder, official name | – | DNV |
| Cma Cgm Africa Four | 9451965 | Q105767961 | owner | operator, size or build year | USCG |
| Cma Cgm Africa One | 9451915 | Q105767960 | owner, beam | operator | neither |
| Cma Cgm Dalila | 9450624 | Q105767912 | owner, yard no., builder | operator, size or build year | USCG |
| Cma Cgm Titus | 9450636 | Q105767913 | owner, beam, yard no., builder | operator | USCG |
| Cosco Osaka | 9400291 | Q85981109 | MMSI, owner, beam, yard no. | operator | DNV |
| Cosco Shipping Panama | 9732606 | Q104036003 | owner, official name | operator, size or build year | USCG |
| Edison | 9463011 | Q83641537 | MMSI, owner, yard no., home port | size or build year | USCG |
| Hansa Limburg | 9323481 | Q83638316 | MMSI | – | DNV |
| Irenes Rainbow | 9303780 | Q105303571 | owner, beam, yard no., official name | operator, size or build year | USCG |
| Irenes Rose | 9363417 | Q105765964 | builder, official name | – | DNV |
| Ital Laguna | 9322463 | Q105764485 | owner, beam, official name | operator | USCG |
| Ital Lirica | 9322487 | Q83631953 | MMSI, owner, yard no., official name | operator, size or build year | USCG |
| Ital Lunare | 9322499 | Q52375687 | owner, yard no., official name | operator, size or build year | USCG |
| Kuo Lin | 9796511 | Q84264270 | MMSI, builder | – | DNV |
| Kuo Long | 9796509 | Q84264267 | MMSI, builder | – | DNV |
| Letavia | 9246683 | Q84260670 | MMSI, official name | – | DNV |
| Lilly Schulte | 9449106 | Q84262061 | MMSI, builder, official name | – | DNV |
| MCC Kyoto | 9357547 | Q84260098 | MMSI, owner, beam, builder, official name | operator | neither |
| MOL Quintet | 9632038 | Q83490519 | MMSI | – | DNV |
| Maersk Langkloof | 9635652 | Q83638031 | MMSI, owner, beam, yard no., official name | operator | USCG |
| Marion Dufresne | 7208388 | Q15833995 | MMSI, owner, yard no., official name, tonnage, home port | – | neither |
| Melbourne Strait | 9362736 | Q84261635 | MMSI, builder, official name | – | DNV |
| Mercosul Guarani | 9234135 | Q84266016 | MMSI, official name | – | DNV |
| Moen Island | 9294173 | Q84264432 | MMSI, official name | – | DNV |
| NYK Themis | 9356696 | Q52377431 | owner, beam, yard no. | – | DNV |
| Nefeli | 9491628 | Q105769553 | owner, official name | operator, size or build year | USCG |
| Nicolas Delmas | 9220861 | Q52350310 | owner, beam, yard no. | operator | USCG |
| Nordautumn | 9323039 | Q83631960 | MMSI, official name | flag | DNV |
| Nordmarsh | 9802499 | Q104378299 | yard no., builder, official name | – | DNV |
| Nordsummer | 9321902 | Q84264535 | MMSI, official name | – | DNV |
| Pocahontas | 9376892 | Q83641655 | MMSI, official name | – | DNV |
| President Kennedy | 9295218 | Q84264430 | MMSI, official name | – | DNV |
| SITC Semarang | 9377133 | Q84261344 | MMSI, official name | – | DNV |
| San Alessio | 9347293 | Q84261241 | MMSI, official name | – | DNV |
| Seaspan Lebu | 9443463 | Q84262116 | MMSI, official name | – | DNV |
| Seatrade Orange | 9690092 | Q108769779 | MMSI, owner, yard no., builder, official name | operator, size or build year | USCG |
| Seatrade White | 9756092 | Q107073206 | MMSI, owner, yard no., builder, official name | operator, size or build year | USCG |
| Stellar Windsor | 9550307 | Q117026164 | official name | – | DNV |
| Sunshine Bandama | 9412830 | Q86059980 | MMSI | – | DNV |
| Viking Merlin | 9596313 | Q84262771 | MMSI, official name | – | DNV |
| Zhong Gu Guang Dong | 9348431 | Q105765396 | official name | – | DNV |
| Zim Tarragona | 9471214 | Q84262120 | MMSI, owner, beam, official name | operator | USCG |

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
