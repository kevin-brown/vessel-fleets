# Maersk Tankers: data pulls still needed (25 December 2026)

Nothing below is a known error. These are the ships where more data would confirm the list or fill a gap.

## Equasis

[Equasis](https://www.equasis.org), free login. Search the IMO number and screenshot the **Ship History** tab (names, flags and companies).

### 1. Possible sale (3 ships)

[TradeWinds](https://www.tradewindsnews.com/tankers/maersk-tankers-lands-33m-profit-from-offloading-product-carriers-into-nigeria/2-1-2072604) reports two 2010-built tankers sold into Nigeria without naming them in what I could read. Equasis showed no sale for Helene or Henning Maersk, so check the other 2010 sisters.

| IMO | Ship |
|---|---|
| 9399349 | Henriette Maersk |
| 9399351 | Henry Maersk |
| 9399363 | Hulda Maersk |

Karen Maersk and Maersk Magellan, also built in 2010, are in the next group.

### 2. No operator start date (13 ships)

A manager date is a guide, not proof of when Maersk Tankers became operator.

| IMO | Ship | IMO | Ship |
|---|---|---|---|
| 9423712 | Karen Maersk | 9636632 | Maersk Adriatic |
| 9431288 | Maersk Kaya | 9708617 | Maersk Trieste |
| 9431290 | Maersk Katarina | 9708629 | Maersk Tampa |
| 9431305 | Maersk Kiera | 9718076 | Maersk Timaru |
| 9431317 | Maersk Katalin | 9726451 | Maersk Tahiti |
| 9447732 | Maersk Magellan | 9726463 | Maersk Teesport |
| 9447768 | Maersk Malaga | | |

### 3. Check on the CL Yingdu and CL Zhaoge decision (9 ships)

Those two were taken off on the inference that these nine are the ships chartered back in the [2020 CDB Leasing sale](https://gcaptain.com/maersk-tankers-sells-14-product-tankers-for-422-million/). A Chinese leasing owner from late 2020 or 2021 would support that.

| IMO | Ship | IMO | Ship |
|---|---|---|---|
| 9786138 | Maersk Cancun | 9786188 | Maersk Corsica |
| 9786140 | Maersk Capri | 9786190 | Maersk Crete |
| 9786152 | Maersk Callao | 9786205 | Maersk Curacao |
| 9786164 | Maersk Cayman | 9786217 | Maersk Cyprus |
| 9786176 | Maersk Cebu | | |

### 4. Outside the list (1 ship)

| IMO | Ship | Why |
|---|---|---|
| 9724568 | Sea Cirrus | Still under its old name, British Cirrus, on Wikidata |

## Company statements or trade press

Equasis has been checked for these and cannot settle them. The sources would be a Maersk Tankers release or annual report, or a TradeWinds or Lloyd's List article that names the ship (both are largely paywalled).

| IMO | Ship | Question |
|---|---|---|
| 9817626 | Primeway | Operated, or only commercially managed (pool)? Left on the list |
| 9682978, 9682980, 9682992 | Effie, Elisabeth, Eva Maersk | Added by matching them to a [2019 deal](https://gcaptain.com/maersk-tankers-to-add-eleven-vessels-to-its-managed-fleet/) that names no ships. Are they still operated by Maersk Tankers? |
| 9389514, 9389526 | Helene, Henning Maersk | A [broker report](https://frelsea.com/insights/2026-week-45-market-commentary/) says they were sold in November 2026; Equasis showed no sale on 22 December. Worth another Equasis look in a few weeks |

## Where the list stands

- Batch 91430 added the three suezmaxes and batch 91436 ended CL Yingdu and CL Zhaoge. Sea Nimbus and Sea Stratus were corrected in batch 91084.
- `maersk_tankers.csv` on `main` has 37 ships and still includes the CL pair. The next spider run should give 35.
- Ships that Maersk Tankers only manages commercially are left off. There is no current company fleet list, so a missing ship without a Maersk name could have slipped through.
