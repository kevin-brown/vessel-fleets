# DFDS fleet review, 24 December 2026

## Ships that would benefit from an Equasis pull

For each, please screenshot the ship's **name history** and **flag history** (Ship info → Ship history). None of these blocks the batch.

| Priority | Ship | IMO | What it would settle |
|---|---|---|---|
| 1 | Marhaba Seaways | 9281322 | Whether it has been re-registered since DFDS bought it in October 2026. Wikidata has the new name from November 2026 but still the Spanish flag, and VesselFinder still shows *Volcan de Tamasite*, Spain |
| 2 | Levante Jet | 9722819 | The flag dates before the United Kingdom. EU MRV shows Limassol as port of registry in 2024, but Wikidata has no Cyprus period (nor the earlier Japanese one) |
| 3 | Kattegat | 9112765 | When the Cypriot flag began, and the Danish period before it. Wikidata has one undated flag |
| 3 | Tanger Express | 9112777 | The same for its Moroccan flag |

## Result

- The CSV has 65 ships. I found **one missing: Ciudad de Valencia** (IMO 9869722), chartered in for Karlshamn–Klaipėda. With it the fleet is 66.
- I found no ship in the CSV that should come off it.
- One history error: **Hafnia Sea** was shown as DFDS-operated continuously since 2011. DFDS's charter ended on 31 December 2017, Transfennica had it until December 2025, and DFDS took it back in January 2026 ([Fakta om Fartyg](https://www.faktaomfartyg.se/tor_hafnia_2008.htm)).
- Where I compared current flags (EU MRV 2025, and VesselFinder for 12 ships) I found no conflict with Wikidata.

The roster is DFDS's [fleet list at year-end 2025](https://assets.ctfassets.net/mivicpf5zews/5ESFZPK5x1Jg9BfITjXyOx/18e3e2ec06d7ae7a4d95ff8d41af7095/DFDS_Annual_Report_2025.pdf) (annual report, p. 209–210), updated for 2026 changes from DFDS releases and trade press.

## The batch: `next_quickstatements.txt` (42 lines)

| Lines | Change |
|---|---|
| 3 | Hafnia Sea: end the first DFDS period, add Transfennica, add the 2026 DFDS period |
| 2 | Ciudad de Valencia: add DFDS Seaways as operator from 2026, and a source for the Italian flag |
| 37 | Add the annual report as a source to current operator statements that had none. No values change |

The preview shows one change of current operator (Ciudad de Valencia: none → DFDS Seaways), no change of current flag, and no failing lines.

## For you to do

Merge these duplicates. I left both ships out of the batch.

| Ship | IMO | Keep | Merge in |
|---|---|---|---|
| Tarifa Jet | 9150999 | Q5635933 | Q83568182 |
| Begonia Seaways | 9262089 | Q142865618 | Q83631322 (labelled *Tor Begonia*) |

Also, the Wikimedia category item [Q83945050](https://www.wikidata.org/wiki/Q83945050) carries Caesarea Trader's IMO number (9117985). Removing that statement by hand would stop IMO searches returning two items.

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
