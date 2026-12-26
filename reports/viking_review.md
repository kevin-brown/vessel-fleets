# Viking fleet review, 26 December 2026

## Fleet

| Arm | Ships | In the CSV before |
|---|---|---|
| River, including Mississippi, Saigon and Tonle (chartered) | 99 | 10 (plus one that left) |
| Ocean, including Viking Yi Dun | 15 | 4 |
| Expedition | 2 | 2 |

Roster: the fleet table in the [FY2025 annual report](https://ir.viking.com/sec-filings/all-sec-filings/content/0001745201-26-000007/0001745201-26-000007.pdf) (103 ships), plus the 12 deliveries announced in 2026 (10 river, Viking Mira and Viking Libra).

## What `next_quickstatements.txt` does

725 lines. Lint: no errors. Preview: no failing lines, no new problems.

- Creates 74 items: 73 river ships and Viking Libra.
- Adds Viking River Cruises as operator to the existing river items that lack it, and Viking Ocean Cruises to Jupiter, Mars, Mira, Neptune, Orion, Saturn, Vela and Venus.
- Renames items labelled only with an ENI or IMO number.
- Viking Yi Dun (Q57313095): bought from China Merchants Viking in 2026. Renames it from Zhao Shang Yi Dun, moves the operator to Viking Ocean, and records the flag as Norway, then China (2021 to March 2026), then Norway.
- Rhein Symphonie (Q134087215), the former Viking Helvetia: ends Viking's operator statement in 2016.

Current operator or flag changes: only those above, and first-time operators and flags.

## Judgement calls

- **Russia and Ukraine ships** (Akun, Helgi, Ingvar, Rurik, Sineus, Truvor) are included. The annual report still counts them, though it sells no itineraries on them.
- **Chartered ships** are filed under Viking River Cruises. Viking calls the Mississippi a separate product from Viking River, but there is no separate operator item in the spider.
- **River flags** come from CruiseMapper, as I found no official register for them.
- **Yi Dun dates:** March 2026 is the rename and reflag. I used it for the operator change too. The 2021 start of the Chinese flag is given to the year.
- **Spelling:** "Viking Yi Dun" as painted on the ship. The annual report writes "Yidun".

## Left out

- **No flag source:** Amun, Antares, Aton, Halogi, Hathor, Ptah, Rota, Sekhmet, Sobek, Thoth, Tonle. They are created or updated without one.
- **IMO numbers for river ships:** the only full list I found is on Wikipedia, and it repeats numbers across two pairs of ships.
- **Owners:** not added.
- **Viking Lif** (Q105815333) carries IMO 1212480, which differs from Wikipedia's 8339835. Unchanged.

## Open question

- **Viking Akun** (IMO 8707707, Q18622946): Wikidata says Ukraine, without a reference. CruiseMapper says Russia. Could you send a screenshot of the flag history from [Equasis](https://www.equasis.org)? Nothing in the batch changes it.
