# OOCL fleet review, 25 December 2026

`next_quickstatements.txt` covers 91 ships: 72 items already on Wikidata and 19 new ones.
It passes `lint`, and `preview` shows no failing lines and no new problems. It has not been run.

## What it does

- Adds OOCL as operator to 62 existing items that lacked it (the CSV now has 11 ships).
- Creates 19 ships.
- Adds a referenced flag to every ship.
- Renames NYK Helios, Hermes and Hercules to OOCL Poland, Egypt and France, and Shanghai Trader to OOCL St. Lawrence.
- Fixes placeholder ("IMO 9198109") and mis-cased ("Oocl Texas") labels.

Current flags that change: OOCL Kuala Lumpur (Singapore to Hong Kong), OOCL Oakland
(Panama to Hong Kong) and OOCL St. Lawrence (Malta to Marshall Islands). The old flags are
ended with an unknown date.

## Judgement calls

- The source for operator and flag is the fleet table in OOIL's 2025 Annual Report, which is
  dated 31 December 2025. VesselFinder showed the same names today; it is not cited for those.
- IMO numbers come from matching ship names across the report, registries and VesselFinder.
  New items cite EU MRV or US Coast Guard for the number.
- No start dates and no owner statements were added.

## Left out

- **62 chartered ships under other names** (43 long-term, 19 short-term, many from COSCO) are
  in the annual report. By the usual rule they belong to OOCL's fleet, but I did not confirm
  that any charter is still running, so Wikidata is left as it is. This is the main gap.
- **OOCL Brazil and OOCL Durban** were chartered in at the end of 2025 and now show as
  ONE Brazil and ONE Durban.
- **OOCL Rauma** now shows as Elbspring. Its item (Q52379368) is unchanged.
- **OOCL Faith** was named in November, but I found no report of delivery.
- **Six 2026 ships** need your help: see `open_questions.md`.

## Also noticed

- Q84727200 (Samson, a 1900 dredger) carries IMO 1094187, which VesselFinder gives to
  OOCL Chile. One of the two is probably wrong.
- `www.oocl.com` and `www.ooilgroup.com` are now allowed in your Default environment, but both
  answer with a bot check, so they did not help. You can remove them.
