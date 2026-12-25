# Maersk Tankers fleet review (24 December 2026)

The list holds 34 ships. Every current name and flag matches what VesselFinder shows today. 3 ships may be missing and 2 listed ships may only be commercially managed. No changes to the list are proposed.

## Equasis data pull

The eight ships were checked on Equasis (screenshots of 24 December 2026). None changes the list. Their names and flags agree with Wikidata, which already cites Equasis for them.

### Still open (5 ships)

| IMO | Ship | What Equasis shows | What is still needed |
|---|---|---|---|
| 9682978, 9682980, 9682992 | [Effie](https://www.wikidata.org/wiki/Q117028803), [Elisabeth](https://www.wikidata.org/wiki/Q117028804) and [Eva Maersk](https://www.wikidata.org/wiki/Q117028805) | Renamed from BP names in 2020, Synergy Denmark as ISM manager, BP Shipping still listed as commercial manager. Maersk Tankers is not listed | A source naming these ships as operated by Maersk Tankers |
| 9718064, 9718090 | CL Yingdu, CL Zhaoge | Maersk Tankers is commercial manager since November 2021. Leasing companies own them since January 2024 | Whether this is more than commercial management. Left on the list |

**The three suezmaxes** are probably the ones in the 2019 deal under which Maersk Tankers [bareboat chartered 11 tankers](https://gcaptain.com/maersk-tankers-to-add-eleven-vessels-to-its-managed-fleet/) and hired them to BP for three years. The timing, builder country and BP history fit, but the article names no ships. You accepted that match, so `reports/next_quickstatements.txt` adds Maersk Tankers as their operator from 2020.

### Settled

| Ships | Result |
|---|---|
| Helene and Henning Maersk | No sale recorded as of 22 December 2026. Both stay |
| Primeway | Maersk Tankers is commercial manager since December 2024; Eastern Pacific is ISM manager. That may be pool management only. Its existing operator statement is left as it is |

### Operator start dates (13 ships, not yet pulled)

Equasis manager history may date these. A manager date is a guide, not proof of when Maersk Tankers became operator.

9423712, 9431288, 9431290, 9431305, 9431317, 9447732, 9447768, 9636632, 9708617, 9708629, 9718076, 9726451, 9726463

## Other information gaps

| Ships | Gap | Action |
|---|---|---|
| Sea Cumulus, Altus, Caelum, Navigator, Fractus, Cirrus, Nimbus, Stratus (not on the list) | Maersk-operated period from the 2019 deal is not recorded as operator. Cirrus still has its British name on Wikidata | Nimbus and Stratus names and flags were fixed in batch 91084. Cirrus needs an Equasis pull. The list is unaffected |
| Maersk Cancun to Cyprus (9 ships) | Owner statements ended in 2020 or 2021 with no successor | Likely [sale and leaseback to CDB Leasing](https://gcaptain.com/maersk-tankers-sells-14-product-tankers-for-422-million/). We do not add leasing companies, so no action |

## Judgement calls and limits

- **Scope:** ships that Maersk Tankers only manages commercially, such as pool tonnage, are left off.
- **No official roster:** I found no current fleet list on the company's site. The list was checked against US Coast Guard, EU MRV, VesselFinder and press reports, so a missing ship without a Maersk name could have slipped through.
- **Leads not read in full:** the TradeWinds, broker and vessel-site claims come from search result summaries. None is used as a Wikidata reference.
- **Wikidata reads:** its main API was rate limiting, so I read through the query service, which can lag by a few minutes.
