# Stena Line fleet review, 24 December 2026

## Ships that would benefit from an Equasis pull

For each ship, the useful screenshot is its Equasis ship history (flag and name, with dates).

**Worth doing first.** The flag history has a real gap.

| Ship | IMO | What is unknown |
|---|---|---|
| Skåne | 9133915 | Whether it was always Swedish. It was delivered to an owner "c/o" a US trust company |

Stena Germanica, Forwarder and Hibernia have been pulled, and their flag histories are in the batch.

**Lower value.** Probably one flag all along, so Equasis would mostly add a start date.

| Ship | IMO | Note |
|---|---|---|
| Stena Ebba | 9863003 | Danish from December 2022. It was delivered to a Cyprus company in September, so there may be an earlier Cyprus flag |
| Stena Danica | 7907245 | Undated Swedish flag |
| Stena Jutlandica | 9125944 | Undated Swedish flag |
| Stena Transporter | 9469376 | Undated Dutch flag |
| Mistral | 9183788 | Undated Finnish flag. The charter is about to end |
| Mega Serena | 7907659 | Would confirm the two inferred flag dates below |

## Result

- The current list (32 ships) matches the ships on Stena Line's own [fleet page](https://stenaline.com/about-us/our-ships/) except for one: **Mistral** (IMO 9183788), chartered from Godby Shipping, is missing.
- I found no ship on the list that should come off, and no current flag that needs changing.
- The batch of 60 lines on 18 ships has been run as [batch 91219](https://qs-dev.toolforge.org/batch/91219/) and verified: all 60 lines are on Wikidata.

## What the batch did

| Change | Ships |
|---|---|
| Adds Stena Line as operator | Mistral |
| Adds or dates flag periods | Stena Hollandica, Britannica, Transit, Adventurer, Estrid, Estelle, Ebba, Scandinavica, Flavia, Hibernia, Mecklenburg-Vorpommern, Germanica, Forwarder |
| Adds or dates official names, including former names | Stena Flavia, Horizon, Scandinavica, Germanica, Spirit, Hibernia |
| Adds a company-page reference to unreferenced operator statements | Stena Transporter, Transit, Estrid, Estelle, Ebba, Hollandica, Scandinavica, Flavia, Horizon, Forwarder |
| Adds an EU MRV reference to the flag | Mistral |
| Changes the deprecated Stena Line operator and owner statements to normal rank, ended 17 November 2025 | Mega Serena (ex Stena Vision) |
| Changes the deprecated Swedish flag to normal rank, ended June 2021, and adds the Cyprus period that followed | Mega Serena |

It changed no current flag. The only change of current operator was Mistral's.

## Judgement calls

- **Mistral is added although it is leaving.** Stena Line [said on 15 October](https://news.cision.com/stena-line/r/stena-line-to-acquire-vessel-and-make-changes-to-its-network,c4408974) it goes back at the end of the year. It is still on the company's route page today. Once it has left, its operator statement needs an end date.
- **Stena Germanica's Swedish flag of 2001 is left out.** Equasis lists it, but the ship register shows it was registered and struck off the same day.
- **Flag dates otherwise come mostly from [Fakta om Fartyg](https://www.faktaomfartyg.se)**, a Swedish ship register, not from Equasis. If Equasis disagrees, Equasis wins.
- **Inferences from that source:**
  - Stena Adventurer's UK start date rests on "home port London" at delivery.
  - Stena Estrid's first flag is given as Welsh, home port Cardiff, which I recorded as the United Kingdom.
  - Mecklenburg-Vorpommern's German period has an end date only.
- **Source typo:** the Stena Transit page gives IMO 9469398. The ship is 9469388. The name, build date and Dutch flag match.
- **Mega Serena (IMO 7907659)** is the only ship with a deprecated Stena Line operator statement. The batch removes the "obsolete" reason from its three deprecated statements. Sources are [Fakta om Fartyg](https://www.faktaomfartyg.se/stena_germanica_1987.htm) and EU MRV.
  - The operator dates run from 7 April 1987, when the ship entered service, to the sale to Corsica Ferries on 17 November 2025.
  - The June 2021 flag change is inferred: the register gives the move to a Cyprus company that month, and EU MRV shows Karlskrona for 2020 and Limassol from 2021.
  - The Cyprus period ending in November 2025 is inferred from the sale. The Italian flag keeps no start date.
- **Company pages were not used for flags.** Some are out of date (Stena Foreteller shows Danish, Stena Horizon Italian).
- **Stena Horizon's Danish flag from December 2026** is already sourced to Equasis on Wikidata. The Ferry Site still shows Cyprus. I left it as it is.

## Left out of the fleet

| Ship | Why |
|---|---|
| Aurora Botnia | Run by Wasaline, which Stena Line bought in February 2026 and keeps as its own brand. It stays a separate operator, as you decided |
| Morocco Star, Morocco Sun, Stena Europe | Africa Morocco Link, where Stena Line holds [49 percent](https://news.cision.com/stena-line/r/new-managing-director-for-aml-appointed,c4127177) |
| Thuleland | Charter ended; The Ferry Site gives 6 December |
| Drotten | [Chartered](https://news.cision.com/stena-line/r/stena-line-charters-ms-drotten-from-gotlandsbolaget,c4438663) from early January 2027, so not yet |
| Stena Forecaster, Stena Shipper | Stena RoRo ships working for CMA CGM and CoTuNav |
| Stena Nautica, Stena Vinga | Sold in 2026 |
| Color Line's ships | The purchase awaits regulatory approval, and Color Line is to stay a separate business |

## Noticed but not changed

These ships are no longer in the fleet.

- Stena Shipper (IMO 9503639) still shows an Italian flag on Wikidata. EU MRV for 2025 gives Odense.
- Stena Europe (IMO 7901760) shows a UK flag. EU MRV gives Limassol.

## Next

- Re-run the Stena Line spider so `data/wikidata/stena_line.csv` picks up Mistral.
- After 31 December, end Mistral's Stena Line operator statement once its return is confirmed.
