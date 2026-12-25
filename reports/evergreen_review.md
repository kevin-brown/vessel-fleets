# Evergreen fleet review, 2026-12-25

## Where things stand
- Batch [91465](https://qs-dev.toolforge.org/batch/91465/) ran: all 442 lines are on Wikidata.
- Batch [91689](https://qs-dev.toolforge.org/batch/91689/) ran: all 88 lines are on Wikidata.
- No batch is waiting.
- `data/wikidata/evergreen.csv` (from `main`) has 65 ships. The five Italia Marittima ships
  (Ital Bonny, Ital Bonus, Ital Way, Ital Wit, Ever Cozy) appear once it is re-pulled with this
  branch's spider, which adds Italia Marittima (Q1675041).

## What batch 91689 changed
- **Flags:** ended the old flag, call sign, MMSI and port, and adds the new values, for
  Ever Forward and Ever Fortune (Hong Kong to Singapore), Ever Genius (Panama to Singapore),
  Ever Gentle (Liberia to Singapore), Ever Given 9811000 (Panama to Liberia) and Ever Ally
  (Palau to Singapore).
- **Names:** Ever Eon (1025215), Ever Edit (1025239), Ever Compose (9913810) replace IMO labels;
  Ever Elite gets its official name.
- **Labels:** replaces IMO-number or wrong labels in other languages (Polish called Ever Given
  "Ever Green").
- **Ever Golden** (9811012): Panama to Liberia, from an ITU record dated 2026-08-04.
- **Call signs and MMSI:** adds those ITU confirms. Ever Top's call sign becomes 3E4046, per the
  US Coast Guard (Wikidata had 9V2230).

## Judgement calls
- **Flag changes** rest on ITU's register; a tracker (VesselFinder) agrees on flag, call sign and
  MMSI for all of them, and the US Coast Guard agrees for Forward and Fortune. No source gives the
  change dates, so the old statements end at an unknown date. Equasis would give the dates.
- **Operator** for most added ships rests on EU MRV, where "company" is the safety (ISM) manager.
- **Costamare ships:** "Evergreen/(*)" is read as Evergreen now, then an undisclosed charterer.
  Arkadia was matched on name, build year and size.

## Check these first
- **9202170 Uni-Phoenix:** VesselFinder now calls it Cairo Pyramid. It has probably left the
  fleet, although batch 91465 added Evergreen as operator from the 2024 EU report. The IACS file shows
  it left ClassNK in June 2022 and is classed by ABS as Cairo Pyramid, which points to a sale then.
- **8204523 Ever Greet:** now "Greet", Marshall Islands, on VesselFinder.
- **7900819 Ever Level and 8320901 Ever Given:** VesselFinder has no page, so likely scrapped.

## Questions only you can answer
1. **Evergreen's vessel list** (the site refuses Claude's agents). Please open
   https://www.evergreen-line.com/vesselparticulars/jsp/VSL_Index.jsp and paste or save it.
2. **Equasis screenshots** (name, flag and company history):
   - 7900819 Ever Level, 8204523 Ever Greet, 8320901 Ever Given (built 1980s): when did each leave?
   - 9202170 Uni-Phoenix: when did it leave?
   - 9787003: the tracker calls it Ever Beamy, but ITU has no record to cite.
   - The six reflagged ships above, for the change dates.

## Differences not changed
- Ever Ally: Wikidata gross tonnage 14,807, length 165 m and deadweight 15,606 look wrong for this ship. The batch
  adds ITU's 236,680 alongside; the old value has a reference, so check it before removing it.
- Triton class: Wikidata gross tonnage 148,386 to 148,401, DNV 149,210.
- Theseus: Wikidata deadweight 131,600; DNV and VesselFinder 165,318.
- Taurus: deadweight 165,312 (from DNV), VesselFinder 153,593 (close to its sisters).
- Gross tonnage differs from VesselFinder by 0.5-2% on Ever Smile, Strong, Lawful, Living,
  Lucent, Lifting, Top, Genius, Glory, Globe, Birth, Goods, Grade and Apex.

## Ships that need a source for the operator

### No source at all (21)
Ever Birth (9786956), Ever Compose (9913810), Ever Core (9875070), Ever Edit (1025239), Ever Elite (9241281), Ever Envoy (9241308), Ever Eon (1025215), Ever Fortune (9850563), Ever Forward (9850551), Ever Genius (9786815), Ever Gentle (9820922), Ever Given (8320901), Ever Given (9811000), Ever Globe (9786841), Ever Glory (9786839), Ever Golden (9811012), Ever Goods (9810991), Ever Grade (9820855), Ever Greet (8204523), Ever Logic (9604081), IMO 9787003 (9787003).

Where to look: Evergreen's vessel list or Equasis (ISM manager and name history).

### One source only (48)
A second source would confirm these; Evergreen's vessel list is the best for all of them.

- **EU MRV 2025, safety manager only:** Ever Ace (9893890), Ever Acme (9943267), Ever Act (9893905), Ever Aeon (9943279), Ever Aim (9893917), Ever Ally (9975791), Ever Alot (9893955), Ever Alp (9893929), Ever Apex (9893979), Ever Aria (9909132), Ever Arm (9893931), Ever Art (9893943), Ever Atop (9893993), Ever Champ (9950765), Ever Chart (9950777), Ever Cozy (9904510), Ever Eco (1025203), Ever Excel (9241322), Ever Faith (9850525), Ever Forever (9850575), Ever Frank (9850587), Ever Lawful (9595498), Ever Lenient (9604146), Ever Lifting (9629122), Ever Living (9629031), Ever Loading (9629081), Ever Lucent (9629067), Ever Mass (9935234), Ever Meed (9935258), Ever Mega (9935260), Ever Mercy (9935325), Ever Muse (9935349), Ever Pride (9249233), Ever Smile (9300415), Ever Top (9665619), Ital Bonny (9786970), Ital Way (9950789), Ital Wit (9950791).
- **EU MRV 2024 only, so possibly out of date:** Ever Legion (9604110), Ever Strong (9300441), Ital Bonus (9786994), Uni-Phoenix (9202170).
- **Costamare fleet list only:** Arkadia (9226815), Talos (9728930), Taurus (9728942), Theseus (9728954), Titan (9728928), Triton (9728916). Also check Alphaliner or the trade press.

### Not in the fleet yet, for want of a source
- **Ever name and recent US Coast Guard certificate:** 9168879 Ever Useful, 9241310 Ever Eagle,
  9300386 Ever Shine, 9300398 Ever Sigma, 9300427 Ever Superb, 9300439 Ever Steady,
  9300453 Ever Summit, 9300465 Ever Safety, 9300477 Ever Salute, 9595448 Ever Laden,
  9604093 Ever Legend, 9604122 Ever Lotus, 9604134 Ever Lively, 9604158 Ever Loyal,
  9604160 Ever Liberal, 9604172 Ever Lucky, 9629043 Ever Linking, 9629110 Ever Lovely,
  9850537 Ever Focus.
- **Chartered, known by name only:** 9786827 Ever Gifted, 9832717 Ever Govern, 9832729 Ever Greet.
  The list may be longer.

Where to look: Evergreen's vessel list, Equasis, or owners' and Evergreen's announcements.

## Ships with missing information

65 of the 70 ships still lack something. "Name" means the
official name. Counts: DWT 52, Yard no. 45, Builder 26, Port 15, Length 14, Built 10, Call sign 10, MMSI 10, GT 8, Name 3, Flag 1.

| Ship | IMO | Item | Missing |
|---|---|---|---|
| 7900819 | 7900819 | Q1381937 | Name, Call sign, MMSI, GT, Port, DWT |
| Ever Ace | 9893890 | Q108770098 | DWT |
| Ever Acme | 9943267 | Q124343136 | Length, Port, DWT |
| Ever Act | 9893905 | Q112144968 | DWT |
| Ever Aeon | 9943279 | Q141256346 | Length, Built, Builder, Yard no., DWT |
| Ever Aim | 9893917 | Q116444524 | Call sign, DWT |
| Ever Ally | 9975791 | Q117011858 | Port, Builder, Yard no. |
| Ever Alot | 9893955 | Q113635374 | DWT |
| Ever Alp | 9893929 | Q116444567 | Call sign, DWT |
| Ever Apex | 9893979 | Q116444986 | DWT |
| Ever Aria | 9909132 | Q116444079 | Call sign, DWT |
| Ever Arm | 9893931 | Q112152795 | DWT |
| Ever Art | 9893943 | Q116444604 | Call sign, DWT |
| Ever Atop | 9893993 | Q116444171 | DWT |
| Ever Birth | 9786956 | Q107398693 | Length, Yard no., DWT |
| Ever Champ | 9950765 | Q143002707 | Length, Built, Builder, Yard no., DWT |
| Ever Chart | 9950777 | Q143002708 | Length, Built, Builder, Yard no., DWT |
| Ever Compose | 9913810 | Q142551419 | Length, Port, Yard no., DWT |
| Ever Core | 9875070 | Q104380985 | Port, DWT |
| Ever Cozy | 9904510 | Q143002700 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
| Ever Eco | 1025203 | Q137969857 | GT, Length, Built, Builder, Yard no., DWT |
| Ever Edit | 1025239 | Q141540970 | GT, Yard no., DWT |
| Ever Elite | 9241281 | Q83638081 | Builder, Yard no., DWT |
| Ever Envoy | 9241308 | Q83637537 | Builder, Yard no., DWT |
| Ever Eon | 1025215 | Q138511186 | Yard no., DWT |
| Ever Excel | 9241322 | Q83571147 | Builder, Yard no., DWT |
| Ever Faith | 9850525 | Q104380143 | Builder, Yard no. |
| Ever Forever | 9850575 | Q131681402 | Builder, Yard no., DWT |
| Ever Fortune | 9850563 | Q104380147 | Port |
| Ever Forward | 9850551 | Q104380146 | Port |
| Ever Frank | 9850587 | Q135511809 | Yard no., DWT |
| Ever Genius | 9786815 | Q83493354 | Port, Yard no., DWT |
| Ever Gentle | 9820922 | Q83651834 | Port, DWT |
| Ever Given | 8320901 | Q83606957 | MMSI, Port |
| Ever Given | 9811000 | Q104378621 | Port |
| Ever Globe | 9786841 | Q83652151 | Builder, Yard no., DWT |
| Ever Glory | 9786839 | Q83651789 | Builder, Yard no., DWT |
| Ever Golden | 9811012 | Q104378622 | Port, Builder, Yard no. |
| Ever Goods | 9810991 | Q83493163 | Yard no., DWT |
| Ever Grade | 9820855 | Q101932038 | DWT |
| Ever Greet | 8204523 | Q106223133 | Flag, Name, MMSI, GT, Length, Port, Yard no., DWT |
| Ever Lawful | 9595498 | Q83631876 | Yard no., DWT |
| Ever Legion | 9604110 | Q117027414 | Builder, Yard no. |
| Ever Lenient | 9604146 | Q117027417 | Builder, Yard no. |
| Ever Lifting | 9629122 | Q117027987 | Yard no. |
| Ever Living | 9629031 | Q52380494 | Yard no., DWT |
| Ever Loading | 9629081 | Q117027983 | Yard no. |
| Ever Logic | 9604081 | Q52380352 | Port, Yard no., DWT |
| Ever Lucent | 9629067 | Q83639869 | MMSI, Port, Builder, Yard no., DWT |
| Ever Mass | 9935234 | Q130547431 | Yard no., DWT |
| Ever Meed | 9935258 | Q143002702 | Length, Built, Builder, Yard no., DWT |
| Ever Mega | 9935260 | Q137991036 | Yard no., DWT |
| Ever Mercy | 9935325 | Q137149079 | Yard no., DWT |
| Ever Muse | 9935349 | Q143002704 | Built, Builder, Yard no., DWT |
| Ever Pride | 9249233 | Q83632074 | Builder, Yard no., DWT |
| Ever Smile | 9300415 | Q52375015 | Yard no., DWT |
| Ever Strong | 9300441 | Q83489984 | Builder, Yard no., DWT |
| Ever Top | 9665619 | Q83490528 | MMSI, Yard no., DWT |
| IMO 9787003 | 9787003 | Q142833469 | Name, Call sign, MMSI, Yard no., DWT |
| Ital Bonny | 9786970 | Q110378441 | Call sign, MMSI, Length, Builder, Yard no., DWT |
| Ital Bonus | 9786994 | Q143002696 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
| Ital Way | 9950789 | Q143002709 | GT, Length, Built, Builder, Yard no., DWT |
| Ital Wit | 9950791 | Q143002710 | GT, Length, Built, Builder, Yard no., DWT |
| Taurus | 9728942 | Q83649413 | MMSI |
| Uni-Phoenix | 9202170 | Q117021857 | Call sign, Builder, Yard no. |

## Class register for each ship
Matched by IMO number against the IACS "ships in class" files of 2026-12-04, 11 and 17. None of
these ships is classed by Bureau Veritas.

### Fleet (70)
| Ship | IMO | Class register |
|---|---|---|
| Ever Acme | 9943267 | ABS |
| Ever Aeon | 9943279 | ABS |
| Ever Ally | 9975791 | ABS |
| Ever Alot | 9893955 | ABS |
| Ever Aria | 9909132 | ABS |
| Ever Birth | 9786956 | ABS |
| Ever Eco | 1025203 | ABS |
| Ever Edit | 1025239 | ABS |
| Ever Elite | 9241281 | ABS |
| Ever Envoy | 9241308 | ABS |
| Ever Eon | 1025215 | ABS |
| Ever Excel | 9241322 | ABS |
| Ever Faith | 9850525 | ABS |
| Ever Forever | 9850575 | ABS |
| Ever Gentle | 9820922 | ABS |
| Ever Given | 9811000 | ABS |
| Ever Golden | 9811012 | ABS |
| Ever Goods | 9810991 | ABS |
| Ever Lawful | 9595498 | ABS |
| Ever Legion | 9604110 | ABS |
| Ever Living | 9629031 | ABS |
| Ever Lucent | 9629067 | ABS |
| Ever Mega | 9935260 | ABS |
| Ever Mercy | 9935325 | ABS |
| Ever Strong | 9300441 | ABS |
| Ital Bonny | 9786970 | ABS |
| Ital Bonus | 9786994 | ABS |
| Ital Way | 9950789 | ABS |
| Ital Wit | 9950791 | ABS |
| Uni-Phoenix | 9202170 | ABS |
| Ever Aim | 9893917 | ClassNK |
| Ever Alp | 9893929 | ClassNK |
| Ever Arm | 9893931 | ClassNK |
| Ever Art | 9893943 | ClassNK |
| Ever Champ | 9950765 | ClassNK |
| Ever Chart | 9950777 | ClassNK |
| Ever Compose | 9913810 | ClassNK |
| Ever Core | 9875070 | ClassNK |
| Ever Globe | 9786841 | ClassNK |
| Ever Grade | 9820855 | ClassNK |
| Ever Logic | 9604081 | ClassNK |
| Ever Meed | 9935258 | ClassNK |
| Ever Muse | 9935349 | ClassNK |
| Ever Pride | 9249233 | ClassNK |
| Ever Top | 9665619 | ClassNK |
| IMO 9787003 | 9787003 | ClassNK |
| Ever Cozy | 9904510 | ClassNK, RINA |
| Arkadia | 9226815 | DNV |
| Talos | 9728930 | DNV |
| Taurus | 9728942 | DNV |
| Theseus | 9728954 | DNV |
| Titan | 9728928 | DNV |
| Triton | 9728916 | DNV |
| Ever Ace | 9893890 | Lloyd's Register |
| Ever Act | 9893905 | Lloyd's Register |
| Ever Apex | 9893979 | Lloyd's Register |
| Ever Atop | 9893993 | Lloyd's Register |
| Ever Fortune | 9850563 | Lloyd's Register |
| Ever Forward | 9850551 | Lloyd's Register |
| Ever Frank | 9850587 | Lloyd's Register |
| Ever Genius | 9786815 | Lloyd's Register |
| Ever Glory | 9786839 | Lloyd's Register |
| Ever Lenient | 9604146 | Lloyd's Register |
| Ever Lifting | 9629122 | Lloyd's Register |
| Ever Loading | 9629081 | Lloyd's Register |
| Ever Mass | 9935234 | Lloyd's Register |
| Ever Smile | 9300415 | Lloyd's Register |
| Ever Given | 8320901 | Not in IACS class |
| Ever Greet | 8204523 | Not in IACS class |
| Ever Level | 7900819 | Not in IACS class |

### Left out of the fleet (22)
| Ship | IMO | Class register |
|---|---|---|
| Ever Eagle | 9241310 | ABS |
| Ever Focus | 9850537 | ABS |
| Ever Govern | 9832717 | ABS |
| Ever Legend | 9604093 | ABS |
| Ever Lively | 9604134 | ABS |
| Ever Lovely | 9629110 | ABS |
| Ever Salute | 9300477 | ABS |
| Ever Steady | 9300439 | ABS |
| Ever Summit | 9300453 | ABS |
| Ever Gifted | 9786827 | ClassNK |
| Ever Greet | 9832729 | ClassNK |
| Ever Laden | 9595448 | ClassNK |
| Ever Lotus | 9604122 | ClassNK |
| Ever Loyal | 9604158 | ClassNK |
| Ever Lucky | 9604172 | ClassNK |
| Ever Safety | 9300465 | ClassNK |
| Ever Superb | 9300427 | ClassNK |
| Ever Useful | 9168879 | ClassNK |
| Ever Liberal | 9604160 | Lloyd's Register |
| Ever Linking | 9629043 | Lloyd's Register |
| Ever Shine | 9300386 | Lloyd's Register |
| Ever Sigma | 9300398 | Lloyd's Register |

## Screenshot list, by register
Capture each ship's particulars page: name, IMO, flag, port, call sign, tonnage, deadweight,
length, build date, builder and yard number. Search by IMO number. A register may not show
every field. The class society is from the IACS "ships in class" file of 2026-12-17
(https://iacs.org.uk/membership/vessels-in-class).

### ABS (30)
https://ww2.eagle.org (ABS Record)

| Ship | IMO | Needed |
|---|---|---|
| Ever Acme | 9943267 | Length, Port, DWT |
| Ever Aeon | 9943279 | Length, Built, Builder, Yard no., DWT |
| Ever Ally | 9975791 | Port, Builder, Yard no. |
| Ever Alot | 9893955 | DWT |
| Ever Aria | 9909132 | Call sign, DWT |
| Ever Birth | 9786956 | Length, Yard no., DWT |
| Ever Eco | 1025203 | GT, Length, Built, Builder, Yard no., DWT |
| Ever Edit | 1025239 | GT, Yard no., DWT |
| Ever Elite | 9241281 | Builder, Yard no., DWT |
| Ever Envoy | 9241308 | Builder, Yard no., DWT |
| Ever Eon | 1025215 | Yard no., DWT |
| Ever Excel | 9241322 | Builder, Yard no., DWT |
| Ever Faith | 9850525 | Builder, Yard no. |
| Ever Forever | 9850575 | Builder, Yard no., DWT |
| Ever Gentle | 9820922 | Port, DWT |
| Ever Given | 9811000 | Port |
| Ever Golden | 9811012 | Port, Builder, Yard no. |
| Ever Goods | 9810991 | Yard no., DWT |
| Ever Lawful | 9595498 | Yard no., DWT |
| Ever Legion | 9604110 | Builder, Yard no. |
| Ever Living | 9629031 | Yard no., DWT |
| Ever Lucent | 9629067 | Port, Builder, Yard no., DWT |
| Ever Mega | 9935260 | Yard no., DWT |
| Ever Mercy | 9935325 | Yard no., DWT |
| Ever Strong | 9300441 | Builder, Yard no., DWT |
| Ital Bonny | 9786970 | Call sign, Length, Builder, Yard no., DWT |
| Ital Bonus | 9786994 | Call sign, GT, Length, Built, Builder, Yard no., DWT |
| Ital Way | 9950789 | GT, Length, Built, Builder, Yard no., DWT |
| Ital Wit | 9950791 | GT, Length, Built, Builder, Yard no., DWT |
| Uni-Phoenix | 9202170 | Call sign, Builder, Yard no. |

### ClassNK (17)
https://www.classnk.or.jp (Register of Ships)

| Ship | IMO | Needed |
|---|---|---|
| Ever Aim | 9893917 | Call sign, DWT |
| Ever Alp | 9893929 | Call sign, DWT |
| Ever Arm | 9893931 | DWT |
| Ever Art | 9893943 | Call sign, DWT |
| Ever Champ | 9950765 | Length, Built, Builder, Yard no., DWT |
| Ever Chart | 9950777 | Length, Built, Builder, Yard no., DWT |
| Ever Compose | 9913810 | Length, Port, Yard no., DWT |
| Ever Core | 9875070 | Port, DWT |
| Ever Cozy | 9904510 | Call sign, GT, Length, Built, Builder, Yard no., DWT (also RINA) |
| Ever Globe | 9786841 | Builder, Yard no., DWT |
| Ever Grade | 9820855 | DWT |
| Ever Logic | 9604081 | Port, Yard no., DWT |
| Ever Meed | 9935258 | Length, Built, Builder, Yard no., DWT |
| Ever Muse | 9935349 | Built, Builder, Yard no., DWT |
| Ever Pride | 9249233 | Builder, Yard no., DWT |
| Ever Top | 9665619 | Yard no., DWT |
| IMO 9787003 | 9787003 | Name, Call sign, Yard no., DWT |

### Lloyd's Register (14)
https://www.lr.org (Ships in Class)

| Ship | IMO | Needed |
|---|---|---|
| Ever Ace | 9893890 | DWT |
| Ever Act | 9893905 | DWT |
| Ever Apex | 9893979 | DWT |
| Ever Atop | 9893993 | DWT |
| Ever Fortune | 9850563 | Port |
| Ever Forward | 9850551 | Port |
| Ever Frank | 9850587 | Yard no., DWT |
| Ever Genius | 9786815 | Port, Yard no., DWT |
| Ever Glory | 9786839 | Builder, Yard no., DWT |
| Ever Lenient | 9604146 | Builder, Yard no. |
| Ever Lifting | 9629122 | Yard no. |
| Ever Loading | 9629081 | Yard no. |
| Ever Mass | 9935234 | Yard no., DWT |
| Ever Smile | 9300415 | Yard no., DWT |

### Equasis: not in IACS class (3)
https://www.equasis.org (free login)

| Ship | IMO | Needed |
|---|---|---|
| 7900819 | 7900819 | Name, Call sign, GT, Port, DWT |
| Ever Given | 8320901 | Port |
| Ever Greet | 8204523 | Flag, Name, GT, Length, Port, Yard no., DWT |

### ITU MARS: call sign and MMSI (15)
https://mmsapp.itu.int/mmsapp/ShipStation/list. Search by name, then open the matching record.
It refused my requests, so search by hand.

| Ship | IMO | Needed |
|---|---|---|
| 7900819 | 7900819 | Call sign, MMSI |
| Ever Aim | 9893917 | Call sign |
| Ever Alp | 9893929 | Call sign |
| Ever Aria | 9909132 | Call sign |
| Ever Art | 9893943 | Call sign |
| Ever Cozy | 9904510 | Call sign, MMSI |
| Ever Given | 8320901 | MMSI |
| Ever Greet | 8204523 | MMSI |
| Ever Lucent | 9629067 | MMSI |
| Ever Top | 9665619 | MMSI |
| IMO 9787003 | 9787003 | Call sign, MMSI |
| Ital Bonny | 9786970 | Call sign, MMSI |
| Ital Bonus | 9786994 | Call sign, MMSI |
| Taurus | 9728942 | MMSI |
| Uni-Phoenix | 9202170 | Call sign |

### Equasis history: operator, flag and name questions
These are listed under "Check these first" and "Questions only you can answer" above. Capture the
name, flag and company history.

## Leads for the gaps

### VesselFinder values (leads, not added to Wikidata)
Checked 2026-12-25. This repository's rules treat trackers as leads, not references.
It showed no builder, yard number or port.

| Ship | IMO | Values for missing fields |
|---|---|---|
| Ever Ace | 9893890 | DWT 241960 |
| Ever Acme | 9943267 | Length 399.99; DWT 241816 |
| Ever Act | 9893905 | DWT 241960 |
| Ever Aeon | 9943279 | Length 399.90; Built 2024; DWT 241638 |
| Ever Aim | 9893917 | Call sign 3E3532; DWT 241960 |
| Ever Alot | 9893955 | DWT 224982 |
| Ever Alp | 9893929 | Call sign 3E2012; DWT 241960 |
| Ever Apex | 9893979 | DWT 241816 |
| Ever Aria | 9909132 | Call sign 3E2585; DWT 241816 |
| Ever Arm | 9893931 | DWT 241960 |
| Ever Art | 9893943 | Call sign BHJH; DWT 241960 |
| Ever Atop | 9893993 | DWT 241816 |
| Ever Birth | 9786956 | Length 211.90; DWT 37534 |
| Ever Champ | 9950765 | Length 172.00; Built 2023; DWT 24594 |
| Ever Chart | 9950777 | Length 172.00; Built 2024; DWT 24570 |
| Ever Compose | 9913810 | Length 171.98; DWT 22377 |
| Ever Core | 9875070 | DWT 22217 |
| Ever Cozy | 9904510 | Call sign IBFZ; MMSI 247439600; GT 17970; Length 172.07; Built 2021; DWT 22149 |
| Ever Eco | 1025203 | GT 170795; Length 369.00; Built 2025; DWT 184268 |
| Ever Edit | 1025239 | GT 172405; DWT 183784 |
| Ever Elite | 9241281 | DWT 75898 |
| Ever Envoy | 9241308 | DWT 75898 |
| Ever Eon | 1025215 | DWT 184494 |
| Ever Excel | 9241322 | DWT 75898 |
| Ever Forever | 9850575 | DWT 127076 |
| Ever Frank | 9850587 | DWT 127076 |
| Ever Genius | 9786815 | DWT 199089 |
| Ever Gentle | 9820922 | DWT 199489 |
| Ever Globe | 9786841 | DWT 198937 |
| Ever Glory | 9786839 | DWT 198937 |
| Ever Goods | 9810991 | DWT 199692 |
| Ever Grade | 9820855 | DWT 198886 |
| Ever Greet | 8204523 | Name GREET; GT 37479; Length 230.80; DWT 43293 |
| Ever Lawful | 9595498 | DWT 103668 |
| Ever Living | 9629031 | DWT 104652 |
| Ever Logic | 9604081 | DWT 103518 |
| Ever Lucent | 9629067 | MMSI 564345000; DWT 104397 |
| Ever Mass | 9935234 | DWT 156278 |
| Ever Meed | 9935258 | Length 366.11; Built 2024; DWT 156349 |
| Ever Mega | 9935260 | DWT 156160 |
| Ever Mercy | 9935325 | DWT 156256 |
| Ever Muse | 9935349 | Built 2025; DWT 155950 |
| Ever Pride | 9249233 | DWT 19309 |
| Ever Smile | 9300415 | DWT 78268 |
| Ever Strong | 9300441 | DWT 78715 |
| Ever Top | 9665619 | MMSI 352001313; DWT 150207 |
| IMO 9787003 | 9787003 | Name EVER BEAMY; Call sign BKLK; MMSI 416034000; DWT 37568 |
| Ital Bonny | 9786970 | Call sign ICAP; MMSI 247437600; Length 211.90; DWT 37539 |
| Ital Bonus | 9786994 | Call sign IBIE; MMSI 247437900; GT 33266; Length 211.90; Built 2018; DWT 37541 |
| Ital Way | 9950789 | GT 27145; Length 172.00; Built 2024; DWT 27948 |
| Ital Wit | 9950791 | GT 27145; Length 172.00; Built 2024; DWT 28038 |
| Taurus | 9728942 | MMSI 249773000 |
| Uni-Phoenix | 9202170 | Call sign 3FYQ9 |

## Ships left out of the fleet, as seen on VesselFinder
No source names their operator. The name alone does not prove it.

| Name | IMO | Flag | MMSI | Call sign |
|---|---|---|---|---|
| EVER USEFUL | 9168879 | Panama | 357874000 | 3FCC9 |
| EVER EAGLE | 9241310 | United Kingdom | 235335000 | ZNZH6 |
| EVER SHINE | 9300386 | United Kingdom | 235009240 | MJKZ4 |
| EVER SIGMA | 9300398 | United Kingdom | 235009850 | MKKZ7 |
| EVER SUPERB | 9300427 | Singapore | 563077800 | 9V6256 |
| EVER STEADY | 9300439 | Singapore | 563084800 | 9V6386 |
| EVER SUMMIT | 9300453 | Singapore | 563142100 | 9V7524 |
| EVER SAFETY | 9300465 | Singapore | 563096700 | 9V2792 |
| EVER SALUTE | 9300477 | Singapore | 563102400 | 9V2791 |
| EVER LADEN | 9595448 | Panama | 373721000 | 3FXM3 |
| EVER LEGEND | 9604093 | Singapore | 566949000 | 9V9724 |
| EVER LOTUS | 9604122 | Panama | 352135000 | 3FWH8 |
| EVER LIVELY | 9604134 | Singapore | 563982000 | 9V9726 |
| EVER LOYAL | 9604158 | Taiwan | 416495000 | BKIZ |
| EVER LIBERAL | 9604160 | United Kingdom | 235102678 | 2HDG2 |
| EVER LUCKY | 9604172 | Panama | 356407000 | 3FAE4 |
| EVER LINKING | 9629043 | United Kingdom | 235098383 | 2GLI9 |
| EVER LOVELY | 9629110 | Singapore | 563033000 | 9V9793 |
| EVER FOCUS | 9850537 | Panama | 374158000 | H9DU |
| EVER GIFTED | 9786827 | Singapore | 563068900 | 9V5825 |
| EVER GOVERN | 9832717 | Singapore | 563339300 | 9VEM2 |
| EVER GREET | 9832729 | Panama | 563339600 | 9VEM3 |
