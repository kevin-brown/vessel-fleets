# DFDS fleet review, 24 December 2026

## Register lookups

The [fleet list](#fleet-list-and-register-lookups) at the end has a column showing what each ship's flag register could supply. Entries in **bold** are the ones to do first: there the flag history is incomplete or the current registration is in doubt.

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
- **Sirena Seaways:** its current operator statement still has no source. It shares a value with an older statement, so a batch line would land on the wrong one.
- **Hafnia Sea** started with DFDS Tor Line in May 2008; Wikidata starts DFDS in 2011. Left as is.
- **Former ships:** Nordic Pearl still has *Pearl Seaways* as its official name, and the ex-Cappadocia Seaways item is still called *Und Atilim*. Neither affects the DFDS list.

## Sources and access

Added to your Default environment during this review: `www.dfds.com`, `assets.ctfassets.net` (DFDS reports), `ferryshippingnews.com`, `www.ferry-site.dk`, `www.faktaomfartyg.se`, `news.cision.com` and `www.globenewswire.com`. The last two gave nothing here (GlobeNewswire refused the request, and the Cision page I tried did not exist), so you can remove them. The Ferry Site began showing a bot check partway through; I stopped querying it then, apart from two single lookups later.

## Fleet list and register lookups

All 66 ships, grouped by flag so each register can be done in one go. Taken from Wikidata on 24 December 2026.

- **Registration date** (47 ships lack it): the current flag on Wikidata has no start date.
- **Owner** (54 ships lack it): Wikidata has no current owner. Send me the registered owner as shown; I will leave out leasing and single-ship companies.
- **—** means I have nothing to ask the register.

| Flag | Ship | IMO | From the register |
|---|---|---|---|
| Cyprus | Ceuta Jet | 9174323 | — |
| Cyprus | Eos | 9132014 | Owner |
| Cyprus | Kattegat | 9112765 | **Registration date; previous Danish registration**; owner |
| Denmark | Ark Dania | 9609964 | Registration date; owner |
| Denmark | Ark Futura | 9129598 | Registration date; owner |
| Denmark | Ark Germania | 9609952 | Registration date; owner |
| Denmark | Aura Seaways | 9851036 | Registration date; owner |
| Denmark | Begonia Seaways | 9262089 | Registration date; owner |
| Denmark | Botnia Seaways | 9192129 | — |
| Denmark | Britannia Seaways | 9153032 | Registration date; owner |
| Denmark | Ficaria Seaways | 9320568 | Registration date; owner |
| Denmark | Flandria Seaways | 9860142 | Registration date; owner |
| Denmark | Freesia Seaways | 9274848 | Registration date; owner |
| Denmark | Hollandia Seaways | 9832585 | Registration date; owner |
| Denmark | Humbria Seaways | 9832597 | Registration date; owner |
| Denmark | King Seaways | 8502406 | Owner |
| Denmark | Luna Seaways | 9851048 | Registration date; owner |
| Denmark | Magnolia Seaways | 9259496 | Registration date; owner |
| Denmark | Petunia Seaways | 9259501 | Registration date; owner |
| Denmark | Primula Seaways | 9259513 | Registration date; owner |
| Denmark | Princess Seaways | 8502391 | Owner |
| Denmark | Scandia Seaways | 9864681 | Registration date; owner |
| Denmark | Selandia Seaways | 9157284 | Registration date; owner |
| Denmark | Suecia Seaways | 9153020 | Registration date; owner |
| Finland | Transporter | 8820858 | **Flags before Spain (2016), with dates**; owner |
| France | Côte d'Albâtre | 9320128 | Registration date; owner |
| France | Côte d'Opale | 9858321 | Registration date |
| France | Côte des Dunes | 9232527 | Registration date |
| France | Côte des Flandres | 9305843 | Registration date |
| France | Seven Sisters | 9320130 | Registration date; owner |
| Italy | Ciudad de Valencia | 9869722 | Registration date; owner |
| Lithuania | Acacia Seaways | 9809112 | — |
| Lithuania | Athena Seaways | 9350680 | Registration date; owner |
| Lithuania | Belgia Seaways | 9188233 | — |
| Lithuania | Patria Seaways | 8917390 | **Flags before Lithuania (2004), with dates** |
| Lithuania | Regina Seaways | 9458535 | — |
| Lithuania | Sirena Seaways | 9212163 | **When the French flag began, and the registration before it**; owner |
| Lithuania | Tulipa Seaways | 9809100 | Registration date; owner |
| Lithuania | Victoria Seaways | 9350721 | Registration date; owner |
| Malta | Fadiq | 9809590 | Owner |
| Malta | Paqize | 9457206 | Owner |
| Morocco | Tanger Express | 9112777 | **Registration date; previous Danish registration**; owner |
| Norway | Lysbris Seaways | 9144263 | Registration date; owner |
| Norway | Lysvik Seaways | 9144251 | Registration date; owner |
| Portugal | Hafnia Sea | 9357602 | Owner |
| Spain | Marhaba Seaways | 9281322 | **Registered name and flag since the October 2026 purchase**; owner |
| Turkey | Artemis Seaways | 9293428 | Registration date; owner |
| Turkey | Aspendos Seaways | 9322425 | Registration date; owner |
| Turkey | Assos Seaways | 9293416 | Registration date; owner |
| Turkey | Dardanelles Seaways | 9322437 | Registration date; owner |
| Turkey | Ephesus Seaways | 9816830 | Registration date; owner |
| Turkey | Galata Seaways | 9422134 | Registration date; owner |
| Turkey | Gallipoli Seaways | 9215476 | Registration date; owner |
| Turkey | Myra Seaways | 9422122 | Registration date; owner |
| Turkey | Olympos Seaways | 9242390 | Registration date; owner |
| Turkey | Pergamon Seaways | 9506277 | Registration date; owner |
| Turkey | Sumela Seaways | 9356749 | Registration date; owner |
| Turkey | Troy Seaways | 9816842 | Registration date; owner |
| Turkey | Zeugma Seaways | 9356737 | Registration date; owner |
| United Kingdom | Caesarea Trader | 9117985 | — |
| United Kingdom | Corbière Seaways | 9323699 | — |
| United Kingdom | Delft Seaways | 9293088 | Registration date; owner |
| United Kingdom | Dover Seaways | 9318345 | Registration date; owner |
| United Kingdom | Dunkerque Seaways | 9293076 | Registration date; owner |
| United Kingdom | Levante Jet | 9722819 | **Previous flags (Japan, Cyprus) with dates** |
| United Kingdom | Tarifa Jet | 9150999 | Owner |
