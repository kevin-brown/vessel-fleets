# Swedish Navy fleet review, 27 December 2026

The CSV has 204 entries. **Most are not in service**: ships of the line, frigates,
torpedo boats and other vessels from the 1500s to the 2000s with no end date on
Wikidata. This review does not fix that backlog.

## In the batch (`next_quickstatements.txt`)

- **KBV 001, 002, 003** are Coast Guard ships. Adds the Coast Guard as operator
  and removes the unreferenced Navy statement.
- **HMS Orion (A201)**: adds decommissioning, November 2023. Judgement call: the
  Armed Forces say it is to return with new tasks in early 2028. It leaves the
  CSV until a recommissioning is added.
- **HMS Ärlig**: adds the Navy as operator (FMV delivery, 2020). Its existing
  Coastal Artillery operator statement is left alone.

## Not fixed

- **Old ships still listed.** I found no source I could cite for when they left
  service. Swedish Wikipedia and Wikidata imports from it are leads only.
  DigitaltMuseum refused automated requests and its demo API key did not work.
- **Retired modern ships** (for example the corvettes Göteborg and Kalmar, and the
  missile boats Halmstad and Luleå): same reason.
- **HMS Luleå (Q139851349)** is a frigate still being built, but is listed.
- **HMS Loke (A344, Q60970021)** looks to be in service but has no operator. The
  official page Wikipedia cites is gone.
- **Tugs Hector and Hercules** appear to have no item (Hector: searched by name and
  IMO 9744867). No official source read, so none created.
- **Completeness.** I did not build a full roster of current ships. The Armed
  Forces' materiel pages no longer show per-ship text.

## To help

For old ships, open a few DigitaltMuseum ship records (digitaltmuseum.se, search
"HMS <name>") and send screenshots showing when each left service.
