# Maersk Tankers fleet review (24 December 2026)

The list holds 34 ships. Every current name and flag matches what VesselFinder shows today. The open questions are about **which ships belong on the list**: 3 look to be missing and 5 listed ships are doubtful. No Wikidata changes to the list are proposed yet.

## Equasis data pull

On [Equasis](https://www.equasis.org) (free login), search each IMO number, open the ship, and screenshot the **ship history**: names, flags and companies with their dates.

### First: these could change the list (8 ships)

| IMO | Ship | Question | Why it is open |
|---|---|---|---|
| 9682978 | [Effie Maersk](https://www.wikidata.org/wiki/Q117028803) | Missing from the list? | See below |
| 9682980 | [Elisabeth Maersk](https://www.wikidata.org/wiki/Q117028804) | Missing from the list? | See below |
| 9682992 | [Eva Maersk](https://www.wikidata.org/wiki/Q117028805) | Missing from the list? | See below |
| 9389514 | Helene Maersk | Sold? | A [broker report](https://frelsea.com/insights/2026-week-45-market-commentary/) says Nigerian buyers took it and Henning Maersk in November 2026 |
| 9389526 | Henning Maersk | Sold? | As above |
| 9817626 | Primeway | Does Maersk Tankers operate it? | EU MRV 2025 names Eastern Pacific Shipping as the company. Vessel sites disagree on Maersk Tankers' role |
| 9718064 | CL Yingdu | Operator, or only commercial manager? | Renamed from Maersk Tianjin in 2021. No current owner on Wikidata, and not in EU MRV 2025 |
| 9718090 | CL Zhaoge | Same | Renamed from Maersk Timaru in 2021. One vessel site gives a leasing company as owner and Maersk Tankers as commercial manager |

**The three E ships** are 2017-built suezmax tankers, formerly British Century, Heritage and Tradition.

- In 2019 Maersk Tankers agreed to [bareboat charter 11 BP-linked tankers](https://gcaptain.com/maersk-tankers-to-add-eleven-vessels-to-its-managed-fleet/), three of them suezmaxes. The article names no ships. A TradeWinds search result names these three.
- They still carry Maersk names and the Danish flag, and EU MRV 2025 gives Synergy Denmark, the company it gives for the listed Maersk-named ships.
- Their Wikidata items have no operator or owner, so the spider cannot see them.
- The other eight ships of that deal now trade under "Sea" names, so the three may have changed hands too.

**Sale of Helene and Henning:** treat it as unconfirmed. Both still show their Maersk names and the Danish flag. [TradeWinds](https://www.tradewindsnews.com/tankers/maersk-tankers-lands-33m-profit-from-offloading-product-carriers-into-nigeria/2-1-2072604) reports two 2010-built MR tankers sold into Nigeria, but its search result names no ships. Henriette, Henry, Hulda, Karen Maersk and Maersk Magellan were also built in 2010.

### Second: operator start dates (13 ships)

These are on the list correctly as far as I can tell, but their operator statement has no start date. Equasis manager history may show when Maersk Tankers took each one on. A manager date is a guide, not proof of when it became operator.

| IMO | Ship | IMO | Ship |
|---|---|---|---|
| 9423712 | Karen Maersk | 9636632 | Maersk Adriatic |
| 9431288 | Maersk Kaya | 9708617 | Maersk Trieste |
| 9431290 | Maersk Katarina | 9708629 | Maersk Tampa |
| 9431305 | Maersk Kiera | 9718076 | Maersk Timaru |
| 9431317 | Maersk Katalin | 9726451 | Maersk Tahiti |
| 9447732 | Maersk Magellan | 9726463 | Maersk Teesport |
| 9447768 | Maersk Malaga | | |

## Other information gaps

| Ships | Gap | Action |
|---|---|---|
| Sea Cumulus, Altus, Caelum, Navigator, Fractus, Cirrus, Nimbus, Stratus (not on the list) | Maersk-operated period from the 2019 deal is not recorded as operator. Nimbus, Stratus and Cirrus still have their British names on Wikidata | A batch for Nimbus and Stratus is in `reports/next_quickstatements.txt`. The list is unaffected |
| Maersk Cancun to Cyprus (9 ships) | Owner statements ended in 2020 or 2021 with no successor | Likely [sale and leaseback to CDB Leasing](https://gcaptain.com/maersk-tankers-sells-14-product-tankers-for-422-million/). We do not add leasing companies, so no action |

## No pull needed (16 ships)

Jane Maersk, Jessie Maersk, Bro Anna, Henriette Maersk, Henry Maersk, Hulda Maersk, Maersk Aegean, and Maersk Cancun, Capri, Callao, Cayman, Cebu, Corsica, Crete, Curacao and Cyprus.

## Judgement calls and limits

- **Scope:** ships that Maersk Tankers only manages commercially, such as pool tonnage, are left off.
- **No official roster:** I found no current fleet list on the company's site. The list was checked against US Coast Guard, EU MRV, VesselFinder and press reports, so a missing ship without a Maersk name could have slipped through.
- **Leads not read in full:** the TradeWinds, broker and vessel-site claims come from search result summaries. None is used as a Wikidata reference.
- **Wikidata reads:** its main API was rate limiting, so I read through the query service, which can lag by a few minutes.

## Next step

Send the eight screenshots in the first table. They settle whether to add the E ships and whether to end Maersk Tankers as operator on any of the other five.
