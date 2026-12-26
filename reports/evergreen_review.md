# Evergreen fleet review, 2026-12-26

## Where things stand
- Batches [91465](https://qs-dev.toolforge.org/batch/91465/) and
  [91689](https://qs-dev.toolforge.org/batch/91689/) ran.
- Next batch: `next_quickstatements.txt` (2410 lines). Not yet run.
- The main source is now Evergreen Line's vessel particulars pages, which you pasted
  (https://www.evergreen-line.com/vesselparticulars/jsp/VSL_Index.jsp). They list 199 ships in
  14 classes, matching the overview's totals.
- `data/wikidata/evergreen.csv` can be re-pulled after the batch runs.

## What the next batch does
- Creates 65 items for listed ships that Wikidata lacks.
- Adds Evergreen as operator to 62 existing items and adds Evergreen's page as a reference
  on the 63 that already had it.
- Fills missing yard number, tonnage, deadweight, length, breadth, TEU and build date from
  Evergreen's pages.
- Merges rounded figures into the more precise one, moving the references across.
- Removes 24 other unreferenced figures that disagreed with Evergreen's and adds Evergreen's, sourced.
- Where a referenced figure truly disagrees, keeps it and adds Evergreen's (70 cases).
- Appends Evergreen's page as a reference where it agrees with an existing figure.
- Replaces IMO-number labels with names.
- Adds Taurus's MMSI, from ITU.
- New items get flags from ITU or the US Coast Guard where one exists; 15 have none yet.
- Ever Balmy, Obey, Onward, Opus and Viva also get port, call sign, builder, yard number and
  particulars from your ClassNK screenshots.

## Judgement calls
- **Nine Thalassa ships are left out.** Evergreen still lists them, but the IACS file of 2026-12-17
  (DNV class) has each under a Hapag-Lloyd "Express" name.

| Evergreen lists | IMO | Now |
|---|---|---|
| Thalassa Hellas | 9665592 | Norfolk Express |
| Thalassa Patris | 9665607 | Savannah Express |
| Thalassa Elpida | 9665621 | Baltimore Express |
| Thalassa Avra | 9665633 | Los Angeles Express |
| Thalassa Niki | 9665645 | Charleston Express |
| Thalassa Mana | 9667150 | Houston Express |
| Thalassa Tyhi | 9667162 | Atlanta Express |
| Thalassa Doxa | 9667174 | Oakland Express |
| Thalassa Axia | 9667186 | Vancouver Express |

  Thalassa Patris and Doxa already show Hapag-Lloyd on Wikidata; the other seven show no operator.
  They belong in a Hapag-Lloyd review.
- **Build date** goes in as service entry (P729), as existing items do.
- **Deadweight** for the A class is Evergreen's 224,999 where Wikidata had none; its sisters show
  about 241,960 from other sources.
- **Ever Viva:** Evergreen repeats Ever Vast's yard number (2460); ClassNK's H2462 is used.
- **Ever Fore** gets no flag: the US Coast Guard record pairs a Liberian flag with a Panamanian
  call sign.

## ClassNK differences, both kept
Deadweight on Ever Obey, Onward and Opus (ClassNK about 33,500; Evergreen 32,500). Build date on
Ever Onward (8 and 10 August 2022) and Ever Viva (29 and 30 October 2024).

## Rounded figures merged
A figure counts as rounded when rounding or cutting off the precise one gives it, within 1%. The
precise one stays and takes both sets of references, so a few sources now sit on a figure more
precise than they state.
- **Gross tonnage:** Ever Gentle (217600 into 217612).
- **Deadweight:** Ever Chant (22390 into 22398).
- **Length:** Ever Board (211 into 210.9), Ever Bless (211 into 210.9), Ever Golden (400 into 399.98), Ever Govern (399.9 into 399.98), Ever Faith (334 into 333.96), Ever Forward (334 into 333.96), Ever Fortune (334 into 333.96), Ever Focus (334 into 333.96), Ever Front (334 into 333.96), Ever Core (171.9 into 171.98), Ever Salute (300 into 299.99), Ever Alot (399.9 into 399.99), Ever Feat (333.9 into 333.95), Ever Edit (369 into 369.17), Ever Top (368 into 368.47), Tokyo Triumph (365.9 into 365.94), Ever Goods (400 into 399.98), Ever Genius (400 into 399.98), Ever Excel (300 into 299.99), Ever Lucent (335 into 334.8), Ever Lucky (335 into 334.98), Ever Glory (400 into 399.98), Ever Gentle (400 into 399.98), Ever Gifted (400 into 399.98), Ever Globe (400 into 399.98), Theseus (369 into 369.078), Ever Grade (400 into 399.98), Ever Greet (400 into 399.98), Toledo Triumph (365 into 365.94), Taipei Triumph (365.9 into 365.94), Ever Ace (399.9 into 399.98), Ever Aria (399.9 into 399.99), Ever Atop (399.9 into 399.99), Ever Aim (399.9 into 399.98), Ever Eon (369 into 369.17), Ever Alp (399.9 into 399.98), Ever Art (399.9 into 399.98), Ever Apex (399.9 into 399.99), Ever Ethic (299 into 299.99), Ever Leader (334 into 334.98), Ever Liven (334 into 334.98), Ever Laden (334 into 334.98), Ever Laurel (334 into 334.98), Ever Legion (334 into 334.98), Ever Lotus (334 into 334.98), Ever Legend (334 into 334.98), Ever Learned (334 into 334.98), Ever Loyal (334 into 334.98), Ever Liberal (334 into 334.98), Ever Lively (334 into 334.98), Ever Lenient (334 into 334.98), Ever Lissome (335 into 334.8), Ever Loading (334 into 334.8), Ever Linking (335 into 334.8), Ever Lucid (334 into 334.8), Ever Lovely (334 into 334.8), Ever Lifting (335 into 334.8), Ever Lunar (334 into 334.8), Ever Lyric (334 into 334.8), Ever Forever (333.9 into 333.96), Ever Shine (300 into 299.99), Ever Sigma (300 into 299.99), Ever Smart (300 into 299.99), Ever Smile (300 into 299.99), Ever Summit (300 into 299.99), Ever Safety (300 into 299.99), Ever Lasting (334 into 334.98), Ever Logic (335 into 334.98), Ever Living (335 into 334.8), Ever Mercy (366 into 366.107), Ever Mach (366 into 366.11), Ever Mega (366 into 366.11), Ever Muse (366.1 into 366.107).
- **Breadth:** Ever Act (61.5 into 61.52), Ever Arm (61.5 into 61.52), Ever Atop (62 into 61.5).
- **Build date:** 104 year-only dates give way to full dates.

## Unreferenced figures replaced
- **Gross tonnage:** Ever Burly (30000 → 32691), Talos (148386 → 149210), Tokyo Triumph (150709 → 152426), Theseus (148386 → 149210), Toledo Triumph (150709 → 152426), Ever Apex (230757 → 236228), Ever Logic (99640 → 99995).
- **Deadweight:** Ever Burly (37259 → 36972), Ever Build (30000 → 36972), Ever Golden (199692 → 199089), Ever Given (199692 → 198886), Ever Govern (199489 → 198000), Ever Focus (135000 → 127076), Ever Cheer (22405 → 22398), Ever Charm (22382 → 22398), Ever Salute (78733 → 78268), Theseus (131600 → 153338), Toledo Triumph (146791 → 146186), Taipei Triumph (146792 → 146186).
- **Length:** Ever Act (399.97 → 399.98), Ever Arm (399.97 → 399.98).
- **Breadth:** Texas Triumph (51.33 → 51.2), Tampa Triumph (51.33 → 51.2).
- **TEU:** Ever Given (25 → 20124).

## Both figures kept (they disagree and the old one is referenced)
- **Gross tonnage:** Ever Libra (99640 and 99995), Ever Lambent (99640 and 99995), Ever Steady (75246 and 76261), Ever Birth (32659 and 33266), Ever Superb (75246 and 76185), Ever Strong (75246 and 76261), Ever Goods (217600 and 219079), Ever Genius (217600 and 219400), Ever Legacy (98882 and 99995), Ever Lawful (98882 and 99995), Ever Lucent (100254 and 101063), Ever Lucky (98882 and 99995), Taurus (148386 and 149210), Ever Glory (217600 and 219775), Ever Gifted (217600 and 219352), Ever Globe (217600 and 219775), Ever Grade (217600 and 219158), Ever Leading (99640 and 99995), Ever Leader (98830 and 99995), Ever Liven (98882 and 99995), Ever Laurel (98830 and 99995), Ever Lotus (98830 and 99995), Ever Legend (98830 and 99995), Ever Learned (98882 and 99995), Ever Lively (98830 and 99995), Ever Lissome (99946 and 101063), Ever Lucid (99998 and 101063), Ever Lifting (99946 and 101063), Ever Lunar (99946 and 101063), Ever Shine (75246 and 76185), Ever Sigma (75246 and 76185), Ever Smart (75246 and 76185), Ever Smile (75246 and 76185), Ever Summit (75246 and 76261), Ever Safety (75246 and 76261), Ever Lasting (98882 and 99995), Ever Logic (98882 and 99995), Ever Living (100254 and 101063), Triton (148401 and 149210), Titan (148386 and 149210).
- **Deadweight:** Talos (153803 and 153547), Taurus (165312 and 153337), Ever Ethic (75814 and 75898), Ever Leader (104504 and 103668), Ever Liven (104409 and 103668), Ever Laurel (104375 and 103668), Ever Legion (104216 and 103668), Ever Lotus (104262 and 103668), Ever Legend (104127 and 103668), Ever Learned (104286 and 103668), Ever Liberal (104103 and 103668), Ever Lively (104004 and 103668), Ever Lenient (104103 and 103668), Ever Lissome (104701 and 103891), Ever Loading (104300 and 103891), Ever Linking (104701 and 103891), Ever Lucid (104555 and 103891), Ever Lovely (104606 and 103891), Ever Lifting (104620 and 103891), Ever Lunar (104372 and 103891), Triton (153520 and 153264), Titan (153708 and 153453).
- **Length:** Ever Given (399.94 and 399.98), Ever Libra (334.8 and 334.98), Ever Lambent (334.8 and 334.98), Ever Legacy (334.8 and 334.98), Ever Lawful (334.8 and 334.98), Ever Leading (334.8 and 334.98), Ever Lasting (334.8 and 334.98), Ever Logic (334.8 and 334.98).

## Not on Evergreen's list
These carry Evergreen as operator on Wikidata (or did in our roster) but Evergreen does not list
them. I have not ended any statement. The page can lag: Ever Ally (9975791) was delivered in 2025
and is missing from it. Equasis history would show which of the others have left.

| IMO | Name on VesselFinder |
|---|---|
| 7900819 | - |
| 8204523 | GREET |
| 8320901 | - |
| 9202170 | CAIRO PYRAMID |
| 9226815 | ARKADIA |
| 9249233 | EVER PRIDE |
| 9975791 | EVER ALLY |

## ClassNK container ships that Evergreen does not list
From your ClassNK search. A name alone does not show who operates a ship, so none of these is in the
batch as Evergreen's. Ever Eclat, Edify, Educe, Magna, Match, Origin, Outwit, Verse, Verve, Vibe,
Vista and Vive look like ships the pages do not yet show. Their ClassNK ship pages (management
company and owner) would help settle it.

| Ship | IMO | Flag |
|---|---|---|
| Ever Eclat | 1025265 | Singapore |
| Ever Edify | 1025277 | Singapore |
| Ever Educe | 1025289 | Singapore |
| Ever Magna | 9935399 | Singapore |
| Ever Match | 9935387 | Singapore |
| Ever Origin | 9919486 | Liberia |
| Ever Outwit | 9913901 | Panama |
| Ever Pearl | 9249219 | Singapore |
| Ever Pride | 9249233 | United Kingdom |
| Ever Prima | 9249245 | United Kingdom |
| Ever Urban | 9169160 | Panama |
| Ever Useful | 9168879 | Panama |
| Ever Utile | 9188154 | Panama |
| Ever Verse | 9951006 | Singapore |
| Ever Verve | 9951018 | Singapore |
| Ever Vibe | 9951032 | Singapore |
| Ever Vista | 9951020 | Singapore |
| Ever Vive | 9950997 | Singapore |

## More unlisted ships, from ABS Record
Your ABS searches (https://absrecord.eagle.org/#/absrecord/search) add these container ships. They
show no flag or company, so none is in the batch.

| Ship | IMO | ABS class no. |
|---|---|---|
| Ever Magic | 9935363 | 25285479 |
| Ever Meta | 9935428 | 25285475 |
| Ever Model | 9935430 | 25285477 |
| Ever Omni | 9919498 | 23284267 |
| Ever Wise | 9950844 | 25286663 |

**Ever Unicorn** (9196967) is now in the batch: ABS names Evergreen Marine (Singapore) as its
operating company. Its flags (Panama 2002-2009, then Singapore) and names (LT Unicorn 2002-2005) come
from the ABS timeline, replacing undated or contradictory name statements. The first "Ever Unicorn"
period keeps Wikidata's start year of 2000; ABS shows only when it ended.

## Flags changed on ClassNK's evidence
- **Ever Greet and Ever Safety:** Panama to Singapore. The old call sign, MMSI and port are ended too.
- **Ever Fine:** Liberia, where the US Coast Guard record showed Panama.

## New items without a flag
Equasis or ITU MARS (https://mmsapp.itu.int/mmsapp/ShipStation/list) would give it. ITU refused my
requests after a few.

For the ABS ships, open each ship's page in ABS Record; the search results do not show a flag.
Class numbers seen so far: Ever Boomy 18266251, Brace 18266092, Web 24286660, Will 24286662,
Win 24286659, Wiz 24286661. Ever Optima and Outdo are in the results too.

| Ship | IMO | Class register |
|---|---|---|
| Ever Bliss | 9786932 | ABS |
| Ever Boomy | 9787015 | ABS |
| Ever Brace | 9784116 | ABS |
| Ever Breed | 9784154 | ABS |
| Ever Certain | 9903255 | ABS |
| Ever Command | 9903267 | ABS |
| Ever Concert | 9913834 | ABS |
| Ever Consist | 9919450 | ABS |
| Ever Optima | 9919474 | ABS |
| Ever Outdo | 9913884 | ABS |
| Ever Web | 9950818 | ABS |
| Ever Will | 9950832 | ABS |
| Ever Win | 9950806 | ABS |
| Ever Wiz | 9950820 | ABS |
| Green Celeste | 9860532 | ClassNK |

## Gaps after the next batch, by class register
151 of 191 ships still lack something:
Port 108, Builder 108, MMSI 87, Call sign 74, Flag 18, Yard no. 3.
Registers, from the IACS file of 2026-12-17: ABS https://ww2.eagle.org, ClassNK
https://www.classnk.or.jp, Lloyd's Register https://www.lr.org, DNV https://vesselregister.dnv.com.

Sorted by priority. **1** is missing a flag, **2** has a flag but no MMSI, **3** lacks only other
details. ClassNK has no priority 2, as it does not show MMSI. Within a priority, ships with the most gaps come first.

| Register | Priority 1 | Priority 2 | Priority 3 |
|---|---|---|---|
| ClassNK | 1 | 0 | 68 |
| ABS | 16 | 14 | 26 |
| Lloyd's Register | 1 | 6 | 12 |

### ClassNK (69)

Search https://www.classnk.or.jp/register/regships/regships.aspx by IMO number (ships have no direct
links). Only fields ClassNK shows are listed. It does not show MMSI: get that from ITU MARS
(https://mmsapp.itu.int/mmsapp/ShipStation/list).

Still without an MMSI (50): Ever Balmy, Ever Basis, Ever Beady, Ever Beamy, Ever Befit, Ever Being, Ever Blink, Ever Bloom, Ever Career, Ever Center, Ever Chaste, Ever Clear, Ever Clever, Ever Concise, Ever Conform, Ever Connect, Ever Convey, Ever Cozy, Ever Create, Ever Crown, Ever Fashion, Ever Favor, Ever Fine, Ever Fond, Ever Fore, Ever Full, Ever Gifted, Ever Greet, Ever Lucky, Ever Mach, Ever Macro, Ever Mode, Ever Oasis, Ever Oath, Ever Obey, Ever Ocean, Ever Onward, Ever Opus, Ever Order, Ever Own, Ever Safety, Ever Superb, Ever Top, Ever Vast, Ever Vera, Ever Vert, Ever Vim, Ever Viva, Ever Vow, Green Celeste.

| Priority | Ship | IMO | Missing |
|---|---|---|---|
| 1 | Green Celeste | 9860532 | Flag, Call sign, Port, Builder |
| 3 | Ever Basis | 9786968 | Call sign, Port, Builder |
| 3 | Ever Beady | 9786982 | Call sign, Port, Builder |
| 3 | Ever Befit | 9784128 | Call sign, Port, Builder |
| 3 | Ever Being | 9784142 | Call sign, Port, Builder |
| 3 | Ever Blink | 9790098 | Call sign, Port, Builder |
| 3 | Ever Bloom | 9787027 | Call sign, Port, Builder |
| 3 | Ever Center | 9886990 | Call sign, Port, Builder |
| 3 | Ever Chaste | 9887009 | Call sign, Port, Builder |
| 3 | Ever Clear | 9890874 | Call sign, Port, Builder |
| 3 | Ever Clever | 9903243 | Call sign, Port, Builder |
| 3 | Ever Concise | 9913822 | Call sign, Port, Builder |
| 3 | Ever Conform | 9913846 | Call sign, Port, Builder |
| 3 | Ever Connect | 9919589 | Call sign, Port, Builder |
| 3 | Ever Convey | 9904522 | Call sign, Port, Builder |
| 3 | Ever Create | 9904508 | Call sign, Port, Builder |
| 3 | Ever Crown | 9890886 | Call sign, Port, Builder |
| 3 | Ever Fore | 9850824 | Call sign, Port, Builder |
| 3 | Ever Full | 9850903 | Call sign, Port, Builder |
| 3 | Ever Laden | 9595448 | Call sign, Port, Builder |
| 3 | Ever Lotus | 9604122 | Call sign, Port, Builder |
| 3 | Ever Loyal | 9604158 | Call sign, Port, Builder |
| 3 | Ever Oath | 9913858 | Call sign, Port, Builder |
| 3 | Ever Ocean | 9872389 | Call sign, Port, Builder |
| 3 | Ever Order | 9872406 | Call sign, Port, Builder |
| 3 | Ever Own | 9913860 | Call sign, Port, Builder |
| 3 | Ever Vast | 9950959 | Call sign, Port, Builder |
| 3 | Ever Vera | 9950961 | Call sign, Port, Builder |
| 3 | Ever Vert | 9950985 | Call sign, Port, Builder |
| 3 | Ever Vim | 9950935 | Call sign, Port, Builder |
| 3 | Ever Vow | 9950947 | Call sign, Port, Builder |
| 3 | Ever Career | 9904534 | Port, Builder |
| 3 | Ever Cheer | 9870006 | Port, Builder |
| 3 | Ever Cozy | 9904510 | Call sign, Builder |
| 3 | Ever Fashion | 9850836 | Port, Builder |
| 3 | Ever Favor | 9850850 | Port, Builder |
| 3 | Ever Fine | 9850812 | Port, Builder |
| 3 | Ever Fond | 9850848 | Port, Builder |
| 3 | Ever Gifted | 9786827 | Call sign, Builder |
| 3 | Ever Lucid | 9629055 | Call sign, Port |
| 3 | Ever Lunar | 9629093 | Call sign, Port |
| 3 | Ever Lyric | 9629108 | Call sign, Port |
| 3 | Ever Mach | 9935210 | Call sign, Port |
| 3 | Ever Macro | 9935351 | Port, Builder |
| 3 | Ever Mast | 9935246 | Port, Builder |
| 3 | Ever Max | 9935208 | Port, Builder |
| 3 | Ever Mild | 9935284 | Port, Builder |
| 3 | Ever Mode | 9935296 | Port, Builder |
| 3 | Ever Aim | 9893917 | Call sign |
| 3 | Ever Alp | 9893929 | Call sign |
| 3 | Ever Art | 9893943 | Call sign |
| 3 | Ever Beamy | 9787003 | Call sign |
| 3 | Ever Cast | 9869978 | Port |
| 3 | Ever Champ | 9950765 | Builder |
| 3 | Ever Chant | 9869980 | Port |
| 3 | Ever Chart | 9950777 | Builder |
| 3 | Ever Compose | 9913810 | Port |
| 3 | Ever Core | 9875070 | Port |
| 3 | Ever Globe | 9786841 | Builder |
| 3 | Ever Logic | 9604081 | Port |
| 3 | Ever Meed | 9935258 | Builder |
| 3 | Ever Muse | 9935349 | Builder |
| 3 | Ever Orient | 9872377 | Builder |
| 3 | Ever Superb | 9300427 | Builder |
| 3 | Ever Top | 9665619 | Yard no. |
| 3 | Green Celebrity | 9859923 | Port |
| 3 | Green Clarity | 9859935 | Port |
| 3 | Ever Greet | 9832729 | Port, Call sign |
| 3 | Ever Safety | 9300465 | Port, Call sign |

### ABS (56)

| Priority | Ship | IMO | Missing |
|---|---|---|---|
| 1 | Ever Optima | 9919474 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| 1 | Ever Outdo | 9913884 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| 1 | Ever Bliss | 9786932 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Boomy | 9787015 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Brace | 9784116 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Breed | 9784154 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Certain | 9903255 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Command | 9903267 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Concert | 9913834 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Consist | 9919450 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Echo | 1025227 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Web | 9950818 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Will | 9950832 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Win | 9950806 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Ever Wiz | 9950820 | Flag, Call sign, MMSI, Port, Builder |
| 1 | Texas Triumph | 9737503 | Flag, MMSI, Port |
| 2 | Ever Eagle | 9241310 | MMSI, Port, Builder |
| 2 | Ever Fair | 9850886 | MMSI, Port, Builder |
| 2 | Ever Fame | 9850800 | MMSI, Port, Builder |
| 2 | Ever Far | 9850862 | MMSI, Port, Builder |
| 2 | Ever Fast | 9850874 | MMSI, Port, Builder |
| 2 | Ever Fit | 9850795 | MMSI, Port, Builder |
| 2 | Ever Lucent | 9629067 | MMSI, Port, Builder |
| 2 | Ever Magi | 9935222 | MMSI, Port, Builder |
| 2 | Ital Bonny | 9786970 | Call sign, MMSI, Builder |
| 2 | Ital Bonus | 9786994 | Call sign, MMSI, Builder |
| 2 | Ever Feat | 9850898 | Call sign, MMSI |
| 2 | Ever Legacy | 9595515 | MMSI, Port |
| 2 | Ever Steady | 9300439 | MMSI, Builder |
| 2 | Ever Brave | 9784130 | MMSI |
| 3 | Ever Laurel | 9595474 | Call sign, Port, Builder |
| 3 | Ever Leader | 9595503 | Call sign, Port, Builder |
| 3 | Ever Legend | 9604093 | Call sign, Port, Builder |
| 3 | Ever Lively | 9604134 | Call sign, Port, Builder |
| 3 | Ever Ethic | 9241293 | Call sign, Port |
| 3 | Ever Focus | 9850537 | Port, Builder |
| 3 | Ever Front | 9850549 | Port, Builder |
| 3 | Ever Golden | 9811012 | Port, Builder |
| 3 | Ever Lovely | 9629110 | Call sign, Port |
| 3 | Taipei Triumph | 9737498 | Port, Builder |
| 3 | Ever Acme | 9943267 | Port |
| 3 | Ever Aeon | 9943279 | Builder |
| 3 | Ever Aria | 9909132 | Call sign |
| 3 | Ever Eco | 1025203 | Builder |
| 3 | Ever Elite | 9241281 | Builder |
| 3 | Ever Envoy | 9241308 | Builder |
| 3 | Ever Excel | 9241322 | Builder |
| 3 | Ever Faith | 9850525 | Builder |
| 3 | Ever Forever | 9850575 | Builder |
| 3 | Ever Gentle | 9820922 | Port |
| 3 | Ever Given | 9811000 | Port |
| 3 | Ever Legion | 9604110 | Builder |
| 3 | Ever Salute | 9300477 | Builder |
| 3 | Ever Strong | 9300441 | Builder |
| 3 | Ital Way | 9950789 | Builder |
| 3 | Ital Wit | 9950791 | Builder |

### Lloyd's Register (19)

| Priority | Ship | IMO | Missing |
|---|---|---|---|
| 1 | Ever Libra | 9595486 | Flag, MMSI, Port |
| 2 | Tampa Triumph | 9737462 | Call sign, MMSI, Port, Builder |
| 2 | Ever Future | 9850599 | MMSI, Port, Builder |
| 2 | Ever Most | 9935337 | MMSI, Port, Builder |
| 2 | Tokyo Triumph | 9737474 | MMSI, Port, Builder |
| 2 | Ever Lambent | 9595436 | MMSI, Port |
| 2 | Ever Leading | 9595462 | MMSI |
| 3 | Ever Learned | 9604108 | Call sign, Port, Builder |
| 3 | Ever Liberal | 9604160 | Call sign, Port, Builder |
| 3 | Ever Liven | 9595527 | Call sign, Port, Builder |
| 3 | Ever Linking | 9629043 | Call sign, Port |
| 3 | Ever Lissome | 9629079 | Call sign, Port |
| 3 | Ever Memo | 9935272 | Port, Builder |
| 3 | Ever Fortune | 9850563 | Port |
| 3 | Ever Forward | 9850551 | Port |
| 3 | Ever Genius | 9786815 | Port |
| 3 | Ever Glory | 9786839 | Builder |
| 3 | Ever Lenient | 9604146 | Builder |
| 3 | Toledo Triumph | 9737486 | Builder |
