# DFDS fleet review, 24 December 2026

## Class register lookups

[Register lookups still to do](#register-lookups-still-to-do), at the end, groups the ships by class register.

## Result

- The CSV had 65 ships and was **missing one: Ciudad de Valencia** (IMO 9869722), chartered in for Karlshamn–Klaipėda. A later spider run added it, so the CSV now has all 66.
- I found no ship in the CSV that should come off it.
- One history error: **Hafnia Sea** was shown as DFDS-operated continuously since 2011. DFDS's charter ended on 31 December 2017, Transfennica had it until December 2025, and DFDS took it back in January 2026 ([Fakta om Fartyg](https://www.faktaomfartyg.se/tor_hafnia_2008.htm)).
- Where I compared current flags (EU MRV 2025, and VesselFinder for 12 ships) I found no conflict with Wikidata.

The roster is DFDS's [fleet list at year-end 2025](https://assets.ctfassets.net/mivicpf5zews/5ESFZPK5x1Jg9BfITjXyOx/18e3e2ec06d7ae7a4d95ff8d41af7095/DFDS_Annual_Report_2025.pdf) (annual report, p. 209–210), updated for 2026 changes from DFDS releases and trade press.

## Batches

- **First batch (42 lines):** run as [batch 91221](https://qs-dev.toolforge.org/batch/91221/) and verified, all 42 lines are on Wikidata.
- **Duplicates:** merged by hand. Q83568182 now redirects to Q5635933 (Tarifa Jet), and Q142865618 to Q83631322 (Begonia Seaways).
- **Follow-up (5 lines):** run as [batch 91222](https://qs-dev.toolforge.org/batch/91222/) and confirmed through the Wikidata Query Service. The *Begonia Seaways* label is restored and the undated Cyprus flag on Tarifa Jet is gone.

- **Eos and Sirena Seaways (17 lines):** from the RINA register, run as [batch 91240](https://qs-dev.toolforge.org/batch/91240/) and confirmed through the Wikidata Query Service.

## Optional

The Wikimedia category item [Q83945050](https://www.wikidata.org/wiki/Q83945050) carries Caesarea Trader's IMO number (9117985). Removing that statement by hand would stop IMO searches returning two items.

## Judgement calls

| Ship | Decision | Why |
|---|---|---|
| Kaunas (8311924) | Not added | Time-chartered to DFDS at year-end 2025, but a later [DFDS release](https://www.dfds.com/en/about/media/news/dfds-expands-capacity-on-Strait-of-gibraltar-route) counts only two ferries on the Strait before Marhaba. That it has left is my inference |
| Arrow (9119414) | Not added | Listed as not allocated at year-end 2025. Trade press puts the end of the charter at March 2026 |
| Francesco Nullo (9457189) | Not added | Listed under a vessel-sharing agreement, so DFDS does not operate it |
| Britannia Seaways, Patria Seaways | Kept | Listed as chartered out or not allocated at year-end 2025, but DFDS-owned and I found no lasting charter to another operator. Patria had short Stena Line charters in early 2026 |
| Eos | Kept | Time-chartered by DFDS; capacity is shared with other operators |
| Ciudad de Valencia | Start given as 2026 only | Announced for mid-September; a [December report](https://ferryshippingnews.com/former-optima-seaways-heads-to-egypt-as-pan-mariam/) shows it has taken over, but I saw no exact date |

Already correctly off the list: Optima Seaways (sold, now *Pan Mariam*), Cappadocia Seaways, Pearl Seaways and Crown Seaways.

## Not done

- **Flag and owner history** was not checked ship by ship. Many current flags on Wikidata have no start date.
- **Hafnia Sea** started with DFDS Tor Line in May 2008; Wikidata starts DFDS in 2011. Left as is.
- **Former ships:** Nordic Pearl still has *Pearl Seaways* as its official name, and the ex-Cappadocia Seaways item is still called *Und Atilim*. Neither affects the DFDS list.

## Sources and access

Added to your Default environment during this review: `www.dfds.com`, `assets.ctfassets.net` (DFDS reports), `ferryshippingnews.com`, `www.ferry-site.dk`, `www.faktaomfartyg.se`, `news.cision.com` and `www.globenewswire.com`. The last two gave nothing here (GlobeNewswire refused the request, and the Cision page I tried did not exist), so you can remove them. The Ferry Site began showing a bot check partway through; I stopped querying it then, apart from two single lookups later.

## Register lookups still to do

36 of 66 ships, grouped by class register. The society comes from the [IACS ships-in-class file](https://iacs.org.uk/membership/vessels-in-class/) dated 17 December 2026. Within each register, ships missing a former name come first. The last column is what Wikidata lacks; I have not checked what each register shows. Registers are unlikely to give flag dates or earlier flags.

### Lloyd's Register (36)

| Ship | IMO | Missing from Wikidata |
|---|---|---|
| Ark Futura | 9129598 | Former names (Dana Futura, Tor Futura); port of registry |
| Aspendos Seaways | 9322425 | Former names (UN Pendik) |
| Assos Seaways | 9293416 | Former names (Saffet Ulusoy); yard number, port of registry |
| Britannia Seaways | 9153032 | Former names (Tor Britannia) |
| Dardanelles Seaways | 9322437 | Former names (UN Trieste); yard number |
| Dunkerque Seaways | 9293076 | Former names (Maersk Dunkerque); port of registry |
| Ephesus Seaways | 9816830 | Former names (Gothia Seaways); yard number, gross tonnage, length, port of registry |
| Galata Seaways | 9422134 | Former names (Cemil Bayülgen); yard number |
| Myra Seaways | 9422122 | Former names (Cüneyt Solakoglu) |
| Olympos Seaways | 9242390 | Former names (UND Birlik); yard number |
| Pergamon Seaways | 9506277 | Former names (UN Istanbul); yard number, port of registry |
| Selandia Seaways | 9157284 | Former names (Tor Selandia); builder, yard number |
| Suecia Seaways | 9153020 | Former names (Tor Suecia) |
| Zeugma Seaways | 9356737 | Former names (UN Akdeniz); yard number |
| Acacia Seaways | 9809112 | Yard number |
| Ark Dania | 9609964 | Yard number, length, port of registry |
| Ark Germania | 9609952 | Yard number, port of registry |
| Artemis Seaways | 9293428 | Builder, yard number, gross tonnage, length |
| Aura Seaways | 9851036 | Yard number |
| Begonia Seaways | 9262089 | Yard number |
| Corbière Seaways | 9323699 | Port of registry |
| Delft Seaways | 9293088 | Port of registry |
| Dover Seaways | 9318345 | Port of registry |
| Ficaria Seaways | 9320568 | Yard number |
| Flandria Seaways | 9860142 | Builder, yard number, gross tonnage, length, port of registry |
| Freesia Seaways | 9274848 | Yard number |
| Gallipoli Seaways | 9215476 | Gross tonnage, length |
| Hollandia Seaways | 9832585 | Builder, yard number |
| Humbria Seaways | 9832597 | Builder, yard number, gross tonnage |
| Magnolia Seaways | 9259496 | Yard number |
| Patria Seaways | 8917390 | Yard number |
| Petunia Seaways | 9259501 | Yard number |
| Primula Seaways | 9259513 | Yard number |
| Scandia Seaways | 9864681 | Builder, yard number |
| Sumela Seaways | 9356749 | Gross tonnage |
| Troy Seaways | 9816842 | Builder, yard number, gross tonnage, length, port of registry |

### No lookup needed

- **Already looked up (17):** Ceuta Jet, Côte d'Opale, Côte des Dunes, Côte des Flandres, Paqize, Tarifa Jet, Transporter, Tulipa Seaways, Belgia Seaways, Ciudad de Valencia, Hafnia Sea, Kattegat, Eos, Sirena Seaways, Caesarea Trader, Marhaba Seaways, Seven Sisters. Changes for all but Eos and Sirena Seaways are in the pending batch.
- **Nothing missing (13):** Botnia Seaways, Luna Seaways, Fadiq, Levante Jet, Lysbris Seaways, Lysvik Seaways, Athena Seaways, King Seaways, Princess Seaways, Regina Seaways, Victoria Seaways, Côte d'Albâtre, Tanger Express.

## IMO GISIS lookups

[GISIS](https://gisis.imo.org) is the IMO's ship database (free login). It is worth pulling mainly for **flag history**, which the class registers mostly lack: 47 ships have no start date on their current flag. It also shows call sign, MMSI, registered owner, gross tonnage and month of build. Name, flag and owner have a dropdown arrow, which I take to open their history. **Open it before taking the screenshot.** Each IMO number links to the ship's page.

### 1. No flag date, and a former name to confirm (16)

| Ship | IMO | Former names not on Wikidata |
|---|---|---|
| Ark Futura (screenshot received) | [9129598](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9129598) | Dana Futura, Tor Futura |
| Aspendos Seaways (screenshot received) | [9322425](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9322425) | UN Pendik |
| Assos Seaways | [9293416](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9293416) | Saffet Ulusoy |
| Britannia Seaways | [9153032](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9153032) | Tor Britannia |
| Côte des Dunes | [9232527](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9232527) | Rodin |
| Côte des Flandres | [9305843](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9305843) | Berlioz |
| Dardanelles Seaways | [9322437](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9322437) | UN Trieste |
| Dunkerque Seaways | [9293076](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9293076) | Maersk Dunkerque |
| Ephesus Seaways | [9816830](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9816830) | Gothia Seaways |
| Galata Seaways | [9422134](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9422134) | Cemil Bayülgen |
| Myra Seaways | [9422122](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9422122) | Cüneyt Solakoglu |
| Olympos Seaways | [9242390](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9242390) | UND Birlik |
| Pergamon Seaways | [9506277](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9506277) | UN Istanbul |
| Selandia Seaways | [9157284](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9157284) | Tor Selandia |
| Suecia Seaways | [9153020](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9153020) | Tor Suecia |
| Zeugma Seaways | [9356737](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9356737) | UN Akdeniz |

### 2. No flag date (31)

The last column lists other gaps GISIS could fill.

| Ship | IMO | Also missing |
|---|---|---|
| Ark Dania | [9609964](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9609964) | call sign, MMSI, owner |
| Ark Germania | [9609952](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9609952) | owner |
| Artemis Seaways | [9293428](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9293428) | call sign, owner |
| Athena Seaways | [9350680](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9350680) | owner |
| Aura Seaways | [9851036](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9851036) | owner |
| Begonia Seaways | [9262089](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9262089) | owner |
| Ciudad de Valencia | [9869722](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9869722) | owner |
| Côte d'Albâtre | [9320128](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9320128) | owner |
| Côte d'Opale | [9858321](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9858321) | call sign, MMSI |
| Delft Seaways | [9293088](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9293088) | owner |
| Dover Seaways | [9318345](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9318345) | owner |
| Ficaria Seaways | [9320568](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9320568) | owner |
| Flandria Seaways | [9860142](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9860142) | call sign, MMSI, owner |
| Freesia Seaways | [9274848](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9274848) | owner |
| Gallipoli Seaways | [9215476](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9215476) | MMSI, owner |
| Hollandia Seaways | [9832585](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9832585) | owner |
| Humbria Seaways | [9832597](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9832597) | MMSI, owner |
| Kattegat | [9112765](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9112765) | MMSI, owner |
| Luna Seaways | [9851048](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9851048) | owner |
| Lysbris Seaways | [9144263](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9144263) | owner |
| Lysvik Seaways | [9144251](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9144251) | owner |
| Magnolia Seaways | [9259496](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9259496) | owner |
| Petunia Seaways | [9259501](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9259501) | owner |
| Primula Seaways | [9259513](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9259513) | owner |
| Scandia Seaways | [9864681](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9864681) | owner |
| Seven Sisters | [9320130](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9320130) | owner |
| Sumela Seaways | [9356749](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9356749) | owner |
| Tanger Express | [9112777](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9112777) | owner |
| Troy Seaways | [9816842](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9816842) | call sign, MMSI, owner |
| Tulipa Seaways | [9809100](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9809100) | MMSI, owner |
| Victoria Seaways | [9350721](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9350721) | owner |

### 3. Flag already dated, other gaps (6)

| Ship | IMO | Missing |
|---|---|---|
| Acacia Seaways | [9809112](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9809112) | MMSI |
| Fadiq | [9809590](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9809590) | MMSI, owner |
| Levante Jet | [9722819](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9722819) | call sign |
| Paqize | [9457206](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9457206) | former names (Mercia) |
| Sirena Seaways | [9212163](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9212163) | former names (Dana Sirena, Baie de Seine) |
| Tarifa Jet | [9150999](https://gisis.imo.org/Public/SHIPS/ShipDetails.aspx?IMONumber=9150999) | former names (Sicilia Jet, Pescara Jet) |

The other 13 ships have a dated flag and nothing else that GISIS would add, apart from owner or build date.
