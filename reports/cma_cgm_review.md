# CMA CGM fleet review, 25 December 2026 (first batch)

Scope is the spider's: CMA CGM, APL and Mercosul Line.

## The batch: `next_quickstatements.txt`

385 commands:

- **123 existing ships** get CMA CGM as operator. Before this they either had no current operator (111) or only another company (12).
- **31 new items** are created for ships with no Wikidata item found by IMO number or name.
- **Flags** are added to 14 existing ships that had none, and to most new ships.
- **One wrong flag** is fixed: CMA CGM Jacques Saadé (Q103459981) had "Nazism" as its country of registry. It is removed and France added.

Lint passes with no errors. The preview shows no failing lines and no new problems. It ran against a copy of the items downloaded earlier in the session, because Wikidata was rate-limiting fresh bulk requests.

## Judgement calls

- **Which ships.** Those the EU MRV 2025 report lists under a CMA CGM company (CMA CGM SA, CMA Ships, CMA CGM International Shipping, CMA CGM Asia Shipping) and that carry a CMA CGM or APL name. That company is the ship manager in the ISM sense. I took it, together with the name, as enough for operator.
- **Age of the evidence.** The report covers 2025. A tracker was used to check current names, but a ship could have left since.
- **APL ships** in this batch get CMA CGM as operator, because that is the company the source names.
- **12 ships keep a second operator** (CPO, Reederei Nord, Columbia, Seatrade, Zeaborn). These look like former managers or owners, but I have no end dates, so I left them.
- **No start dates** on the new operator statements: the source gives none.
- **Flags added** come from the EU MRV port of registry. Zephyr, Kimberley and Galapagos use US Coast Guard records, whose newest certificates date from 2022 to 2024.
- **Left out:** Mont Ventoux (9129586) and Aknoul (8917883), which are under CMA companies but carry other names. CMA CGM Everglade, Trocadero and Sorbonne get no flag.
- **Stena Forecaster** stays as CMA CGM's: The Ferry Site and Stena RoRo's fleet page both say so.

## Not covered yet

This is not the whole fleet. CMA CGM runs about 700 ships.

- **Chartered ships.** These need the tonnage providers' fleet lists. Well over 100 Wikidata items with CMA CGM-type names still have no operator, some of them long sold or renamed.
- **Ships that did not call in Europe** in 2025 under a CMA company, and recent deliveries.
- **Mercosul Line and most APL ships** outside the EU report.
- **Out-of-date flags:** see `cma_cgm_flags.md`.
- **CMA CGM Orsay** (1028059, Q142289146) is still labelled "IMO 1028059". I had only a tracker for the name.

A sensible next batch is the chartered ships, starting with Seaspan, Costamare, Danaos, Global Ship Lease, MPC and Euroseas.
