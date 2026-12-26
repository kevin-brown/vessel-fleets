# Evergreen fleet review, 2026-12-26

## Where things stand
- Batches [91465](https://qs-dev.toolforge.org/batch/91465/) and
  [91689](https://qs-dev.toolforge.org/batch/91689/) ran.
- Next batch: `next_quickstatements.txt` (1560 lines). Not yet run.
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
- Replaces IMO-number labels with names.
- Adds Taurus's MMSI, from ITU.
- New items get flags from ITU or the US Coast Guard where one exists; 46 have none yet.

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
- **Ever Viva** gets no yard number: the page gives it the same one as Ever Vast (2460).
- **Ever Fore** gets no flag: the US Coast Guard record pairs a Liberian flag with a Panamanian
  call sign.

## Differences not changed
- **Gross tonnage** (Wikidata vs Evergreen): Ever Apex (230757 vs 236228), Ever Goods (217600 vs 219079), Ever Genius (217600 vs 219400), Ever Gifted (217600 vs 219352), Ever Grade (217600 vs 219158), Ever Glory (217600 vs 219775), Ever Globe (217600 vs 219775), Triton (148401 vs 149210), Titan (148386 vs 149210), Talos (148386 vs 149210), Taurus (148386 vs 149210), Theseus (148386 vs 149210), Tokyo Triumph (150709 vs 152426), Toledo Triumph (150709 vs 152426), Ever Lambent (99640 vs 99995), Ever Lasting (98882 vs 99995), Ever Leading (99640 vs 99995), Ever Laurel (98830 vs 99995), Ever Libra (99640 vs 99995), Ever Lawful (98882 vs 99995), Ever Leader (98830 vs 99995), Ever Legacy (98882 vs 99995), Ever Logic (98882/99640 vs 99995), Ever Liven (98882 vs 99995), Ever Legend (98830 vs 99995), Ever Learned (98882 vs 99995), Ever Lotus (98830 vs 99995), Ever Lively (98830 vs 99995), Ever Lucky (98882 vs 99995), Ever Living (100254 vs 101063), Ever Lucid (99998 vs 101063), Ever Lucent (100254 vs 101063), Ever Lissome (99946 vs 101063), Ever Lunar (99946 vs 101063), Ever Lifting (99946 vs 101063), Ever Shine (75246 vs 76185), Ever Sigma (75246 vs 76185), Ever Smart (75246 vs 76185), Ever Smile (75246 vs 76185), Ever Superb (75246 vs 76185), Ever Steady (75246 vs 76261), Ever Strong (75246 vs 76261), Ever Summit (75246 vs 76261), Ever Safety (75246 vs 76261), Ever Birth (32659 vs 33266), Ever Burly (30000 vs 32691).
- **Deadweight** (Wikidata vs Evergreen): Ever Govern (199489 vs 198000), Taurus (165312 vs 153337), Theseus (131600 vs 153338), Ever Focus (135000 vs 127076), Ever Laurel (104375 vs 103668), Ever Leader (104504 vs 103668), Ever Liven (104409 vs 103668), Ever Learned (104286 vs 103668), Ever Legion (104216 vs 103668), Ever Lotus (104262 vs 103668), Ever Linking (104701 vs 103891), Ever Lucid (104555 vs 103891), Ever Lissome (104701 vs 103891), Ever Lovely (104606 vs 103891), Ever Lifting (104620 vs 103891), Ever Salute (78733 vs 78268), Ever Build (30000 vs 36972), Ever Burly (37259 vs 36972).
- **Length** (Wikidata vs Evergreen): Toledo Triumph (365 vs 365.94), Ever Ethic (299 vs 299.99), Ever Laden (334 vs 334.98), Ever Laurel (334 vs 334.98), Ever Leader (334 vs 334.98), Ever Liven (334 vs 334.98), Ever Legend (334 vs 334.98), Ever Learned (334 vs 334.98), Ever Legion (334 vs 334.98), Ever Lotus (334 vs 334.98), Ever Lively (334 vs 334.98), Ever Lenient (334 vs 334.98), Ever Loyal (334 vs 334.98), Ever Liberal (334 vs 334.98), Ever Lucid (334 vs 334.8), Ever Loading (334 vs 334.8), Ever Lunar (334 vs 334.8), Ever Lyric (334 vs 334.8), Ever Lovely (334 vs 334.8).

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

## New items without a flag
Equasis or ITU MARS (https://mmsapp.itu.int/mmsapp/ShipStation/list) would give it. ITU refused my
requests after a few.

| Ship | IMO | Class register |
|---|---|---|
| Ever Balmy | 9786944 | ClassNK |
| Ever Basis | 9786968 | ClassNK |
| Ever Beady | 9786982 | ClassNK |
| Ever Befit | 9784128 | ClassNK |
| Ever Being | 9784142 | ClassNK |
| Ever Blink | 9790098 | ClassNK |
| Ever Bliss | 9786932 | ABS |
| Ever Bloom | 9787027 | ClassNK |
| Ever Boomy | 9787015 | ABS |
| Ever Brace | 9784116 | ABS |
| Ever Breed | 9784154 | ABS |
| Ever Center | 9886990 | ClassNK |
| Ever Certain | 9903255 | ABS |
| Ever Chaste | 9887009 | ClassNK |
| Ever Clear | 9890874 | ClassNK |
| Ever Clever | 9903243 | ClassNK |
| Ever Command | 9903267 | ABS |
| Ever Concert | 9913834 | ABS |
| Ever Concise | 9913822 | ClassNK |
| Ever Conform | 9913846 | ClassNK |
| Ever Connect | 9919589 | ClassNK |
| Ever Consist | 9919450 | ABS |
| Ever Convey | 9904522 | ClassNK |
| Ever Create | 9904508 | ClassNK |
| Ever Crown | 9890886 | ClassNK |
| Ever Fore | 9850824 | ClassNK |
| Ever Oath | 9913858 | ClassNK |
| Ever Obey | 9919462 | ClassNK |
| Ever Ocean | 9872389 | ClassNK |
| Ever Onward | 9913896 | ClassNK |
| Ever Optima | 9919474 | ABS |
| Ever Opus | 9913872 | ClassNK |
| Ever Order | 9872406 | ClassNK |
| Ever Outdo | 9913884 | ABS |
| Ever Own | 9913860 | ClassNK |
| Ever Vast | 9950959 | ClassNK |
| Ever Vera | 9950961 | ClassNK |
| Ever Vert | 9950985 | ClassNK |
| Ever Vim | 9950935 | ClassNK |
| Ever Viva | 9950973 | ClassNK |
| Ever Vow | 9950947 | ClassNK |
| Ever Web | 9950818 | ABS |
| Ever Will | 9950832 | ABS |
| Ever Win | 9950806 | ABS |
| Ever Wiz | 9950820 | ABS |
| Green Celeste | 9860532 | ClassNK |

## Gaps after the next batch, by class register
149 of 190 ships still lack something:
Builder 113, Port 111, MMSI 85, Call sign 77, Flag 52, Yard no. 7.
Registers, from the IACS file of 2026-12-17: ABS https://ww2.eagle.org, ClassNK
https://www.classnk.or.jp, Lloyd's Register https://www.lr.org, DNV https://vesselregister.dnv.com.

### ClassNK (74)

| Ship | IMO | Missing |
|---|---|---|
| Ever Aim | 9893917 | Call sign |
| Ever Alp | 9893929 | Call sign |
| Ever Art | 9893943 | Call sign |
| Ever Balmy | 9786944 | Flag, Call sign, MMSI, Port, Builder |
| Ever Basis | 9786968 | Flag, Call sign, MMSI, Port, Builder |
| Ever Beady | 9786982 | Flag, Call sign, MMSI, Port, Builder |
| Ever Beamy | 9787003 | Call sign, MMSI |
| Ever Befit | 9784128 | Flag, Call sign, MMSI, Port, Builder |
| Ever Being | 9784142 | Flag, Call sign, MMSI, Port, Builder |
| Ever Blink | 9790098 | Flag, Call sign, MMSI, Port, Builder |
| Ever Bloom | 9787027 | Flag, Call sign, MMSI, Port, Builder |
| Ever Career | 9904534 | MMSI, Port, Builder |
| Ever Cast | 9869978 | Port |
| Ever Center | 9886990 | Flag, Call sign, MMSI, Port, Builder |
| Ever Champ | 9950765 | Builder |
| Ever Chant | 9869980 | Port |
| Ever Chart | 9950777 | Builder |
| Ever Chaste | 9887009 | Flag, Call sign, MMSI, Port, Builder |
| Ever Cheer | 9870006 | Port, Builder |
| Ever Clear | 9890874 | Flag, Call sign, MMSI, Port, Builder |
| Ever Clever | 9903243 | Flag, Call sign, MMSI, Port, Builder |
| Ever Compose | 9913810 | Port |
| Ever Concise | 9913822 | Flag, Call sign, MMSI, Port, Builder |
| Ever Conform | 9913846 | Flag, Call sign, MMSI, Port, Builder |
| Ever Connect | 9919589 | Flag, Call sign, MMSI, Port, Builder |
| Ever Convey | 9904522 | Flag, Call sign, MMSI, Port, Builder |
| Ever Core | 9875070 | Port |
| Ever Cozy | 9904510 | Call sign, MMSI, Builder |
| Ever Create | 9904508 | Flag, Call sign, MMSI, Port, Builder |
| Ever Crown | 9890886 | Flag, Call sign, MMSI, Port, Builder |
| Ever Fashion | 9850836 | MMSI, Port, Builder |
| Ever Favor | 9850850 | MMSI, Port, Builder |
| Ever Fine | 9850812 | MMSI, Port, Builder |
| Ever Fond | 9850848 | MMSI, Port, Builder |
| Ever Fore | 9850824 | Flag, Call sign, MMSI, Port, Builder |
| Ever Full | 9850903 | Flag, Call sign, MMSI, Port, Builder |
| Ever Gifted | 9786827 | Call sign, MMSI, Builder |
| Ever Globe | 9786841 | Builder |
| Ever Laden | 9595448 | Call sign, Port, Builder |
| Ever Logic | 9604081 | Port |
| Ever Lotus | 9604122 | Call sign, Port, Builder |
| Ever Loyal | 9604158 | Call sign, Port, Builder |
| Ever Lucid | 9629055 | Call sign, Port |
| Ever Lucky | 9604172 | MMSI |
| Ever Lunar | 9629093 | Call sign, Port |
| Ever Lyric | 9629108 | Call sign, Port |
| Ever Mach | 9935210 | Flag, Call sign, MMSI, Port |
| Ever Macro | 9935351 | MMSI, Port, Builder |
| Ever Mast | 9935246 | Port, Builder |
| Ever Max | 9935208 | Port, Builder |
| Ever Meed | 9935258 | Builder |
| Ever Mild | 9935284 | Port, Builder |
| Ever Mode | 9935296 | MMSI, Port, Builder |
| Ever Muse | 9935349 | Builder |
| Ever Oasis | 9872391 | Flag, MMSI |
| Ever Oath | 9913858 | Flag, Call sign, MMSI, Port, Builder |
| Ever Obey | 9919462 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| Ever Ocean | 9872389 | Flag, Call sign, MMSI, Port, Builder |
| Ever Onward | 9913896 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| Ever Opus | 9913872 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| Ever Order | 9872406 | Flag, Call sign, MMSI, Port, Builder |
| Ever Orient | 9872377 | Builder |
| Ever Own | 9913860 | Flag, Call sign, MMSI, Port, Builder |
| Ever Superb | 9300427 | MMSI, Builder |
| Ever Top | 9665619 | MMSI, Yard no. |
| Ever Vast | 9950959 | Flag, Call sign, MMSI, Port, Builder |
| Ever Vera | 9950961 | Flag, Call sign, MMSI, Port, Builder |
| Ever Vert | 9950985 | Flag, Call sign, MMSI, Port, Builder |
| Ever Vim | 9950935 | Flag, Call sign, MMSI, Port, Builder |
| Ever Viva | 9950973 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| Ever Vow | 9950947 | Flag, Call sign, MMSI, Port, Builder |
| Green Celebrity | 9859923 | Port |
| Green Celeste | 9860532 | Flag, Call sign, MMSI, Port, Builder |
| Green Clarity | 9859935 | Port |

### ABS (56)

| Ship | IMO | Missing |
|---|---|---|
| Ever Acme | 9943267 | Port |
| Ever Aeon | 9943279 | Builder |
| Ever Aria | 9909132 | Call sign |
| Ever Bliss | 9786932 | Flag, Call sign, MMSI, Port, Builder |
| Ever Boomy | 9787015 | Flag, Call sign, MMSI, Port, Builder |
| Ever Brace | 9784116 | Flag, Call sign, MMSI, Port, Builder |
| Ever Brave | 9784130 | MMSI |
| Ever Breed | 9784154 | Flag, Call sign, MMSI, Port, Builder |
| Ever Certain | 9903255 | Flag, Call sign, MMSI, Port, Builder |
| Ever Command | 9903267 | Flag, Call sign, MMSI, Port, Builder |
| Ever Concert | 9913834 | Flag, Call sign, MMSI, Port, Builder |
| Ever Consist | 9919450 | Flag, Call sign, MMSI, Port, Builder |
| Ever Eagle | 9241310 | MMSI, Port, Builder |
| Ever Echo | 1025227 | Flag, Call sign, MMSI, Port, Builder |
| Ever Eco | 1025203 | Builder |
| Ever Elite | 9241281 | Builder |
| Ever Envoy | 9241308 | Builder |
| Ever Ethic | 9241293 | Call sign, Port |
| Ever Excel | 9241322 | Builder |
| Ever Fair | 9850886 | MMSI, Port, Builder |
| Ever Faith | 9850525 | Builder |
| Ever Fame | 9850800 | MMSI, Port, Builder |
| Ever Far | 9850862 | MMSI, Port, Builder |
| Ever Fast | 9850874 | MMSI, Port, Builder |
| Ever Feat | 9850898 | Call sign, MMSI |
| Ever Fit | 9850795 | MMSI, Port, Builder |
| Ever Focus | 9850537 | Port, Builder |
| Ever Forever | 9850575 | Builder |
| Ever Front | 9850549 | Port, Builder |
| Ever Gentle | 9820922 | Port |
| Ever Given | 9811000 | Port |
| Ever Golden | 9811012 | Port, Builder |
| Ever Laurel | 9595474 | Call sign, Port, Builder |
| Ever Leader | 9595503 | Call sign, Port, Builder |
| Ever Legacy | 9595515 | MMSI, Port |
| Ever Legend | 9604093 | Call sign, Port, Builder |
| Ever Legion | 9604110 | Builder |
| Ever Lively | 9604134 | Call sign, Port, Builder |
| Ever Lovely | 9629110 | Call sign, Port |
| Ever Lucent | 9629067 | MMSI, Port, Builder |
| Ever Magi | 9935222 | MMSI, Port, Builder |
| Ever Optima | 9919474 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| Ever Outdo | 9913884 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| Ever Salute | 9300477 | Builder |
| Ever Steady | 9300439 | MMSI, Builder |
| Ever Strong | 9300441 | Builder |
| Ever Web | 9950818 | Flag, Call sign, MMSI, Port, Builder |
| Ever Will | 9950832 | Flag, Call sign, MMSI, Port, Builder |
| Ever Win | 9950806 | Flag, Call sign, MMSI, Port, Builder |
| Ever Wiz | 9950820 | Flag, Call sign, MMSI, Port, Builder |
| Ital Bonny | 9786970 | Call sign, MMSI, Builder |
| Ital Bonus | 9786994 | Call sign, MMSI, Builder |
| Ital Way | 9950789 | Builder |
| Ital Wit | 9950791 | Builder |
| Taipei Triumph | 9737498 | Port, Builder |
| Texas Triumph | 9737503 | Flag, MMSI, Port |

### Lloyd's Register (19)

| Ship | IMO | Missing |
|---|---|---|
| Ever Fortune | 9850563 | Port |
| Ever Forward | 9850551 | Port |
| Ever Future | 9850599 | MMSI, Port, Builder |
| Ever Genius | 9786815 | Port |
| Ever Glory | 9786839 | Builder |
| Ever Lambent | 9595436 | MMSI, Port |
| Ever Leading | 9595462 | MMSI |
| Ever Learned | 9604108 | Call sign, Port, Builder |
| Ever Lenient | 9604146 | Builder |
| Ever Liberal | 9604160 | Call sign, Port, Builder |
| Ever Libra | 9595486 | Flag, MMSI, Port |
| Ever Linking | 9629043 | Call sign, Port |
| Ever Lissome | 9629079 | Call sign, Port |
| Ever Liven | 9595527 | Call sign, Port, Builder |
| Ever Memo | 9935272 | Port, Builder |
| Ever Most | 9935337 | MMSI, Port, Builder |
| Tampa Triumph | 9737462 | Call sign, MMSI, Port, Builder |
| Tokyo Triumph | 9737474 | MMSI, Port, Builder |
| Toledo Triumph | 9737486 | Builder |
