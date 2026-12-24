# DFDS fleet review, 24 December 2026

## Class register lookups

The [fleet list](#fleet-list-and-class-registers) at the end shows each ship's class society and what its register could fill in. Entries in **bold** are the ones to do first.

## Result

- The CSV has 65 ships. I found **one missing: Ciudad de Valencia** (IMO 9869722), chartered in for Karlshamn–Klaipėda. With it the fleet is 66.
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

## Fleet list and class registers

All 66 ships, grouped by class society: Lloyd's Register 38, DNV 12, RINA 9, Bureau Veritas 6, ABS 1. The society comes from the [IACS ships-in-class file](https://iacs.org.uk/membership/vessels-in-class/) dated 17 December 2026.

The column lists what Wikidata lacks and a class register usually holds. Fields differ between registers, and I have not opened these ones. They are unlikely to give flag registration dates or earlier flags.

| Class | Ship | IMO | From the class register |
|---|---|---|---|
| Lloyd's Register | Acacia Seaways | 9809112 | Yard number |
| Lloyd's Register | Ark Dania | 9609964 | Yard number, length, port of registry |
| Lloyd's Register | Ark Futura | 9129598 | Former names (Dana Futura, Tor Futura); port of registry |
| Lloyd's Register | Ark Germania | 9609952 | Yard number, port of registry |
| Lloyd's Register | Artemis Seaways | 9293428 | Builder, yard number, gross tonnage, length |
| Lloyd's Register | Aspendos Seaways | 9322425 | Former names (UN Pendik) |
| Lloyd's Register | Assos Seaways | 9293416 | Former names (Saffet Ulusoy); yard number, port of registry |
| Lloyd's Register | Aura Seaways | 9851036 | Yard number |
| Lloyd's Register | Begonia Seaways | 9262089 | Yard number |
| Lloyd's Register | Botnia Seaways | 9192129 | — |
| Lloyd's Register | Britannia Seaways | 9153032 | Former names (Tor Britannia) |
| Lloyd's Register | Corbière Seaways | 9323699 | Port of registry |
| Lloyd's Register | Dardanelles Seaways | 9322437 | Former names (UN Trieste); yard number |
| Lloyd's Register | Delft Seaways | 9293088 | Port of registry |
| Lloyd's Register | Dover Seaways | 9318345 | Port of registry |
| Lloyd's Register | Dunkerque Seaways | 9293076 | Former names (Maersk Dunkerque); port of registry |
| Lloyd's Register | Ephesus Seaways | 9816830 | Former names (Gothia Seaways); yard number, gross tonnage, length, port of registry |
| Lloyd's Register | Ficaria Seaways | 9320568 | Yard number |
| Lloyd's Register | Flandria Seaways | 9860142 | Builder, yard number, gross tonnage, length, port of registry |
| Lloyd's Register | Freesia Seaways | 9274848 | Yard number |
| Lloyd's Register | Galata Seaways | 9422134 | Former names (Cemil Bayülgen); yard number |
| Lloyd's Register | Gallipoli Seaways | 9215476 | Gross tonnage, length |
| Lloyd's Register | Hollandia Seaways | 9832585 | Builder, yard number |
| Lloyd's Register | Humbria Seaways | 9832597 | Builder, yard number, gross tonnage |
| Lloyd's Register | Luna Seaways | 9851048 | — |
| Lloyd's Register | Magnolia Seaways | 9259496 | Yard number |
| Lloyd's Register | Myra Seaways | 9422122 | Former names (Cüneyt Solakoglu) |
| Lloyd's Register | Olympos Seaways | 9242390 | Former names (UND Birlik); yard number |
| Lloyd's Register | Patria Seaways | 8917390 | Yard number |
| Lloyd's Register | Pergamon Seaways | 9506277 | Former names (UN Istanbul); yard number, port of registry |
| Lloyd's Register | Petunia Seaways | 9259501 | Yard number |
| Lloyd's Register | Primula Seaways | 9259513 | Yard number |
| Lloyd's Register | Scandia Seaways | 9864681 | Builder, yard number |
| Lloyd's Register | Selandia Seaways | 9157284 | Former names (Tor Selandia); builder, yard number |
| Lloyd's Register | Suecia Seaways | 9153020 | Former names (Tor Suecia) |
| Lloyd's Register | Sumela Seaways | 9356749 | Gross tonnage |
| Lloyd's Register | Troy Seaways | 9816842 | Builder, yard number, gross tonnage, length, port of registry |
| Lloyd's Register | Zeugma Seaways | 9356737 | Former names (UN Akdeniz); yard number |
| DNV | Ceuta Jet | 9174323 | Yard number |
| DNV | Côte d'Opale | 9858321 | Port of registry |
| DNV | Côte des Dunes | 9232527 | Former names (Rodin) |
| DNV | Côte des Flandres | 9305843 | Former names (Berlioz) |
| DNV | Fadiq | 9809590 | — |
| DNV | Levante Jet | 9722819 | — |
| DNV | Lysbris Seaways | 9144263 | — |
| DNV | Lysvik Seaways | 9144251 | — |
| DNV | Paqize | 9457206 | Former names (Mercia); yard number |
| DNV | Tarifa Jet | 9150999 | Former names (Sicilia Jet, Pescara Jet) |
| DNV | Transporter | 8820858 | Yard number, port of registry |
| DNV | Tulipa Seaways | 9809100 | Yard number |
| RINA | Athena Seaways | 9350680 | — |
| RINA | Belgia Seaways | 9188233 | Port of registry |
| RINA | Ciudad de Valencia | 9869722 | Yard number |
| RINA | Eos | 9132014 | Done ([batch 91240](https://qs-dev.toolforge.org/batch/91240/)) |
| RINA | King Seaways | 8502406 | — |
| RINA | Princess Seaways | 8502391 | — |
| RINA | Regina Seaways | 9458535 | — |
| RINA | Sirena Seaways | 9212163 | Done ([batch 91240](https://qs-dev.toolforge.org/batch/91240/)) |
| RINA | Victoria Seaways | 9350721 | — |
| Bureau Veritas | Caesarea Trader | 9117985 | Checked on 24 December; changes are in the pending batch |
| Bureau Veritas | Côte d'Albâtre | 9320128 | — |
| Bureau Veritas | Kattegat | 9112765 | Former names (Maren Mols) |
| Bureau Veritas | Marhaba Seaways | 9281322 | Checked on 24 December: the register still shows the pre-sale name, flag and owner; changes are in the pending batch |
| Bureau Veritas | Seven Sisters | 9320130 | Checked on 24 December; changes are in the pending batch |
| Bureau Veritas | Tanger Express | 9112777 | — |
| ABS | Hafnia Sea | 9357602 | Yard number |
