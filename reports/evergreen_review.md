# Evergreen fleet review, 2026-12-26

## Where things stand
- Batches [91465](https://qs-dev.toolforge.org/batch/91465/) and
  [91689](https://qs-dev.toolforge.org/batch/91689/) ran.
- Next batch: `next_quickstatements.txt` (2756 lines). Not yet run.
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
- New items get flags from ITU or the US Coast Guard where one exists; 0 have none yet.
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

## ClassNK and ABS differences, both kept
Deadweight on Ever Obey, Onward and Opus (ClassNK about 33,500; Evergreen 32,500). Build date on
Ever Onward (8 and 10 August 2022) and Ever Viva (29 and 30 October 2024).
From ABS:
- **Deadweight:** Ever Optima (33,503) and Outdo (33,512) against 32,500; Ever Command, Concert and
  Consist (about 22,380) against 21,500; Ever Echo (183,575 against 184,268).
- **Gross tonnage:** Ever Echo (172,405 against 170,795).
- **TEU:** Ever Bliss (2,926 against 2,881), Ever Brace (2,910 against 2,867).
- **Hull numbers:** the five 1,900-class ships (ABS S-975 to S-979; Evergreen 232 to 236).
- **Build date:** Texas Triumph (22 and 23 September 2017).

ABS's round "design TEU" (2,300, 2,400, 1,900, 14,000) is not cited where it is more than 1% from Evergreen's figure.
Its cut-off lengths are cited on the fuller figure.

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

## Added at your request although Evergreen does not list them
22 container ships named "Ever ..." from your ClassNK and ABS searches. Their name, IMO number,
class and (ClassNK) flag are sourced. **Their operator statements (P137 = Evergreen Marine) have no
reference:** the search results do not name an operator. To leave any out, delete its lines.

A source for each can come from the ABS Record Owner tab (operating company) or the ClassNK ship
page (management company). For Ever Eclat, this article reports the delivery to Evergreen; its site
is blocked here, so I have not read it or cited it:
https://www.shipmag.it/evergreen-amplia-la-flotta-a-metanolo-consegnata-la-ever-eclat-da-16-556-teu/

| Ship | IMO | Register | Item |
|---|---|---|---|
| Ever Eclat | 1025265 | ClassNK | new |
| Ever Edify | 1025277 | ClassNK | new |
| Ever Educe | 1025289 | ClassNK | new |
| Ever Magic | 9935363 | ABS | new |
| Ever Magna | 9935399 | ClassNK | new |
| Ever Match | 9935387 | ClassNK | new |
| Ever Meta | 9935428 | ABS | new |
| Ever Model | 9935430 | ABS | new |
| Ever Omni | 9919498 | ABS | new |
| Ever Origin | 9919486 | ClassNK | new |
| Ever Outwit | 9913901 | ClassNK | new |
| Ever Pearl | 9249219 | ClassNK | existing |
| Ever Prima | 9249245 | ClassNK | existing |
| Ever Urban | 9169160 | ClassNK | existing |
| Ever Useful | 9168879 | ClassNK | existing |
| Ever Utile | 9188154 | ClassNK | existing |
| Ever Verse | 9951006 | ClassNK | new |
| Ever Verve | 9951018 | ClassNK | new |
| Ever Vibe | 9951032 | ClassNK | new |
| Ever Vista | 9951020 | ClassNK | new |
| Ever Vive | 9950997 | ClassNK | new |
| Ever Wise | 9950844 | ABS | new |

Ever Unicorn is also in the batch, sourced to its ABS Owner tab. Ever Ally and Ever Pride already had
Evergreen as operator.

## Flags changed on ClassNK's evidence
- **Ever Greet and Ever Safety:** Panama to Singapore. The old call sign, MMSI and port are ended too.
- **Ever Fine:** Liberia, where the US Coast Guard record showed Panama.

## Gaps after the next batch, by class register
173 of 213 ships still lack something:
Builder 112, Port 111, MMSI 106, Call sign 78, Yard no. 23, Flag 6.
Registers, from the IACS file of 2026-12-17: ABS https://ww2.eagle.org, ClassNK
https://www.classnk.or.jp, Lloyd's Register https://www.lr.org, DNV https://vesselregister.dnv.com.

Sorted by priority. **1** is missing a flag, **2** has a flag but no MMSI, **3** lacks only other
details. ClassNK has no priority 2, as it does not show MMSI. Within a priority, ships with the most gaps come first.

| Register | Priority 1 | Priority 2 | Priority 3 |
|---|---|---|---|
| ClassNK | 0 | 0 | 85 |
| ABS | 5 | 30 | 26 |
| Lloyd's Register | 1 | 6 | 12 |

### ClassNK (85)

Search https://www.classnk.or.jp/register/regships/regships.aspx by IMO number (ships have no direct
links). Only fields ClassNK shows are listed. It does not show MMSI: get that from ITU MARS
(https://mmsapp.itu.int/mmsapp/ShipStation/list).

Still without an MMSI (64): Ever Balmy, Ever Basis, Ever Beady, Ever Beamy, Ever Befit, Ever Being, Ever Blink, Ever Bloom, Ever Career, Ever Center, Ever Chaste, Ever Clear, Ever Clever, Ever Concise, Ever Conform, Ever Connect, Ever Convey, Ever Cozy, Ever Create, Ever Crown, Ever Eclat, Ever Edify, Ever Educe, Ever Fashion, Ever Favor, Ever Fine, Ever Fond, Ever Fore, Ever Full, Ever Gifted, Ever Greet, Ever Lucky, Ever Mach, Ever Macro, Ever Magna, Ever Match, Ever Mode, Ever Oasis, Ever Oath, Ever Obey, Ever Ocean, Ever Onward, Ever Opus, Ever Order, Ever Origin, Ever Outwit, Ever Own, Ever Safety, Ever Superb, Ever Top, Ever Urban, Ever Useful, Ever Vast, Ever Vera, Ever Verse, Ever Vert, Ever Verve, Ever Vibe, Ever Vim, Ever Vista, Ever Viva, Ever Vive, Ever Vow, Green Celeste.

| Priority | Ship | IMO | Missing |
|---|---|---|---|
| 3 | Ever Eclat | 1025265 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Edify | 1025277 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Educe | 1025289 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Magna | 9935399 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Match | 9935387 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Origin | 9919486 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Outwit | 9913901 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Pearl | 9249219 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Prima | 9249245 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Verse | 9951006 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Verve | 9951018 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Vibe | 9951032 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Vista | 9951020 | Call sign, Port, Builder, Yard no. |
| 3 | Ever Vive | 9950997 | Call sign, Port, Builder, Yard no. |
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
| 3 | Ever Utile | 9188154 | Call sign, Port, Yard no. |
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
| 3 | Ever Greet | 9832729 | Port, Call sign |
| 3 | Ever Lucid | 9629055 | Call sign, Port |
| 3 | Ever Lunar | 9629093 | Call sign, Port |
| 3 | Ever Lyric | 9629108 | Call sign, Port |
| 3 | Ever Mach | 9935210 | Call sign, Port |
| 3 | Ever Macro | 9935351 | Port, Builder |
| 3 | Ever Mast | 9935246 | Port, Builder |
| 3 | Ever Max | 9935208 | Port, Builder |
| 3 | Ever Mild | 9935284 | Port, Builder |
| 3 | Ever Mode | 9935296 | Port, Builder |
| 3 | Ever Safety | 9300465 | Port, Call sign |
| 3 | Ever Useful | 9168879 | Builder, Yard no. |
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
| 3 | Ever Urban | 9169160 | Yard no. |
| 3 | Green Celebrity | 9859923 | Port |
| 3 | Green Clarity | 9859935 | Port |

### ABS (61)

| Priority | Ship | IMO | Missing |
|---|---|---|---|
| 1 | Ever Magic | 9935363 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| 1 | Ever Meta | 9935428 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| 1 | Ever Model | 9935430 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| 1 | Ever Omni | 9919498 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
| 1 | Ever Wise | 9950844 | Flag, Call sign, MMSI, Port, Builder, Yard no. |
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
| 2 | Ever Bliss | 9786932 | MMSI |
| 2 | Ever Boomy | 9787015 | MMSI |
| 2 | Ever Brace | 9784116 | MMSI |
| 2 | Ever Brave | 9784130 | MMSI |
| 2 | Ever Breed | 9784154 | MMSI |
| 2 | Ever Certain | 9903255 | MMSI |
| 2 | Ever Command | 9903267 | MMSI |
| 2 | Ever Concert | 9913834 | MMSI |
| 2 | Ever Consist | 9919450 | MMSI |
| 2 | Ever Echo | 1025227 | MMSI |
| 2 | Ever Optima | 9919474 | MMSI |
| 2 | Ever Outdo | 9913884 | MMSI |
| 2 | Ever Web | 9950818 | MMSI |
| 2 | Ever Will | 9950832 | MMSI |
| 2 | Ever Win | 9950806 | MMSI |
| 2 | Ever Wiz | 9950820 | MMSI |
| 2 | Texas Triumph | 9737503 | MMSI |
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
