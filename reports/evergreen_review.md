# Evergreen fleet review, 2026-12-25

## Where things stand
- Batch [91465](https://qs-dev.toolforge.org/batch/91465/) ran: all 442 lines are on Wikidata.
- Next batch: `next_quickstatements.txt` (64 lines on 15 items). Not yet run.
- `data/wikidata/evergreen.csv` (from `main`) has 65 ships. The five Italia Marittima ships
  (Ital Bonny, Ital Bonus, Ital Way, Ital Wit, Ever Cozy) appear once it is re-pulled with this
  branch's spider, which adds Italia Marittima (Q1675041).

## What the next batch does
- **Flags:** ends the old flag, call sign, MMSI and port, and adds the new values, for
  Ever Forward and Ever Fortune (Hong Kong to Singapore), Ever Genius (Panama to Singapore),
  Ever Gentle (Liberia to Singapore), Ever Given 9811000 (Panama to Liberia) and Ever Ally
  (Palau to Singapore).
- **Names:** Ever Eon (1025215), Ever Edit (1025239), Ever Compose (9913810) replace IMO labels;
  Ever Elite gets its official name.
- **Labels:** replaces IMO-number or wrong labels in other languages (Polish called Ever Given
  "Ever Green").

## Judgement calls
- **Flag changes** rest on ITU's register; a tracker (VesselFinder) agrees on flag, call sign and
  MMSI for all six, and the US Coast Guard agrees for Forward and Fortune. No source gives the
  change dates, so the old statements end at an unknown date. Equasis would give the dates.
- **Operator** for most added ships rests on EU MRV, where "company" is the safety (ISM) manager.
- **Costamare ships:** "Evergreen/(*)" is read as Evergreen now, then an undisclosed charterer.
  Arkadia was matched on name, build year and size.

## Questions only you can answer
1. **Evergreen's vessel list** (the site refuses Claude's agents). Please open
   https://www.evergreen-line.com/vesselparticulars/jsp/VSL_Index.jsp and paste or save it.
2. **Equasis screenshots** (name, flag and company history):
   - 7900819 Ever Level, 8204523 Ever Greet, 8320901 Ever Given (built 1980s): when did each leave?
   - 9787003: the tracker calls it Ever Beamy, but ITU has no record to cite.
   - The six reflagged ships above, for the change dates.

## Differences not changed
- Ever Ally: Wikidata gross tonnage 14,807 and length 165 m look wrong for this ship. The batch
  adds ITU's 236,680 alongside; the old value has a reference, so check it before removing it.
- Triton class: Wikidata gross tonnage 148,386 to 148,401, DNV 149,210.
- Theseus: Wikidata deadweight 131,600, DNV 165,318.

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

65 of the 70 ships will still lack something after the next batch. "Name" means the
official name. Counts: DWT 52, Yard no. 45, Builder 26, MMSI 16, Call sign 15, Length 14, Port 14, GT 12, Built 10, Name 3, Flag 1.

| Missing | Where it may come from |
|---|---|
| Flag, name | Equasis; Evergreen's vessel list |
| Call sign, MMSI | ITU MARS searched by hand, including former names; IMO GISIS (login) |
| GT, deadweight, build year | Equasis; the ship's class register |
| Length, builder, yard number | The ship's class register (Equasis names the society); shipbuilder releases |
| Port of registry | Class register; dated photos of the stern as a lead only |

Class registers: DNV (already used, only the six Costamare ships are in it), ABS (refuses
automated use, so by hand), ClassNK (my queries failed), Lloyd's Register and Bureau Veritas
(not tried), CR Classification Society in Taiwan (not allowed by this session's network).
Evergreen Marine's annual report may give deadweight and builders (not tried). Which of these
fills a given gap is untested.

| Ship | IMO | Item | Missing |
|---|---|---|---|
| 7900819 | 7900819 | Q1381937 | Name, Call sign, MMSI, GT, Port, DWT |
| Ever Ace | 9893890 | Q108770098 | DWT |
| Ever Acme | 9943267 | Q124343136 | Call sign, MMSI, GT, Length, Port, DWT |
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
| Ever Champ | 9950765 | Q143002707 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
| Ever Chart | 9950777 | Q143002708 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
| Ever Compose | 9913810 | Q142551419 | Length, Port, Yard no., DWT |
| Ever Core | 9875070 | Q104380985 | Port, DWT |
| Ever Cozy | 9904510 | Q143002700 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
| Ever Eco | 1025203 | Q137969857 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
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
| Ever Golden | 9811012 | Q104378622 | Builder, Yard no. |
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
| Ever Meed | 9935258 | Q143002702 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
| Ever Mega | 9935260 | Q137991036 | Yard no., DWT |
| Ever Mercy | 9935325 | Q137149079 | Yard no., DWT |
| Ever Muse | 9935349 | Q143002704 | Built, Builder, Yard no., DWT |
| Ever Pride | 9249233 | Q83632074 | Builder, Yard no., DWT |
| Ever Smile | 9300415 | Q52375015 | Yard no., DWT |
| Ever Strong | 9300441 | Q83489984 | MMSI, Builder, Yard no., DWT |
| Ever Top | 9665619 | Q83490528 | MMSI, Yard no., DWT |
| IMO 9787003 | 9787003 | Q142833469 | Name, Call sign, MMSI, Yard no., DWT |
| Ital Bonny | 9786970 | Q110378441 | Call sign, MMSI, Length, Builder, Yard no., DWT |
| Ital Bonus | 9786994 | Q143002696 | Call sign, MMSI, GT, Length, Built, Builder, Yard no., DWT |
| Ital Way | 9950789 | Q143002709 | GT, Length, Built, Builder, Yard no., DWT |
| Ital Wit | 9950791 | Q143002710 | GT, Length, Built, Builder, Yard no., DWT |
| Taurus | 9728942 | Q83649413 | MMSI |
| Uni-Phoenix | 9202170 | Q117021857 | Call sign, Builder, Yard no. |
