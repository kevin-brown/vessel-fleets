# Viking fleet review, 26 December 2026

## Fleet

| Arm | Ships | In the CSV before |
|---|---|---|
| River, including Mississippi, Saigon and Tonle (chartered) | 99 | 10 (plus one that left) |
| Ocean, including Viking Yi Dun | 14 | 4 |
| Expedition | 2 | 2 |

Roster: the fleet table in the [FY2025 annual report](https://ir.viking.com/sec-filings/all-sec-filings/content/0001745201-26-000007/0001745201-26-000007.pdf) (103 ships), plus the 12 deliveries announced in 2026 (10 river, Viking Mira and Viking Libra).

## What `next_quickstatements.txt` does

1567 lines. Lint: no errors. Preview: no failing lines, no new problems.

- Creates 74 items: 73 river ships and Viking Libra.
- Adds Viking River Cruises as operator to the existing river items that lack it, and Viking Ocean Cruises to Jupiter, Mars, Mira, Neptune, Orion, Saturn, Vela and Venus.
- Renames items labelled only with an ENI or IMO number.
- Viking Yi Dun (Q57313095): bought from China Merchants Viking in 2026. Renames it from Zhao Shang Yi Dun, moves the operator to Viking Ocean, and records the flag as Norway, then China (2021 to March 2026), then Norway.
- Adds facts where an item has none: year built, passenger capacity and owner (annual report and releases); class for Longships and the 930-passenger ocean ships; builder, length, ENI number and MMSI (CruiseMapper); home port for Swiss and some ocean ships.
- Adds 89 call signs, and the MMSI for Haki, Rota, Halogi, Ingvar, Tonle and Akun, from VesselFinder.
- Viking Akun (Q18622946): adds the Russian flag, MMSI and call sign, and ends the Ukrainian ones.
- Rhein Symphonie (Q134087215), the former Viking Helvetia: ends Viking's operator statement in 2016.

Current operator or flag changes: only those above, and first-time operators and flags.

## Judgement calls

- **Russia and Ukraine ships** (Akun, Helgi, Ingvar, Rurik, Sineus, Truvor) are included. The annual report still counts them, though it sells no itineraries on them.
- **Chartered ships** are filed under Viking River Cruises. Viking calls the Mississippi a separate product from Viking River, but there is no separate operator item in the spider.
- **River flags** come from CruiseMapper, as I found no official register for them.
- **Akun's flag:** CruiseMapper shows Russia, and VesselFinder agrees. The date of the change is not known, so the Ukrainian flag ends with "unknown value".
- **Owner** is Viking (Q24249643) on every ship except the three charters.
- **Yi Dun dates:** March 2026 is the rename and reflag. I used it for the operator change too. The 2021 start of the Chinese flag is given to the year.
- **Spelling:** "Viking Yi Dun" as painted on the ship. The annual report writes "Yidun".

## Left out

- **No flag source:** Amun, Antares, Aton, Halogi, Hathor, Ptah, Rota, Sekhmet, Sobek, Thoth, Tonle. They are created or updated without one.
- **IMO numbers for river ships:** the only full list I found is on Wikipedia, and it repeats numbers across two pairs of ships.
- **Beam and tonnage for river ships:** CruiseMapper gives 29 m for ships about 11 m wide, and one generic tonnage.
- **Class society:** the [IACS list](https://iacs.org.uk/membership/vessels-in-class) gives Lloyd's Register for the ocean ships and DNV for the expedition ships, but Wikidata has no property for it. River ships are not listed.
- **Viking Lif** (Q105815333) carries IMO 1212480, which differs from Wikipedia's 8339835. Unchanged.

## VesselFinder check

All 115 ships looked up, one every 20 seconds. It is a tracker, so it is cited only for call signs and MMSI, as you approved.

- **Flags:** agree with the batch wherever both give one. It also shows Switzerland for Halogi and Rota and Vietnam for Tonle, which the batch leaves without a flag.
- **Viking Haki:** CruiseMapper's MMSI (269057220) broadcasts as Viking Rota, so the batch gives it to Rota, and gives Haki 269057218.
- **Viking Hervor:** MMSI 269087721 with call sign HE7721. It may be a mistyped 269057721 set on board. Kept.
- **Viking Truvor:** call sign UAWG2; Wikidata has UAXG2. Unchanged.
- **Call signs left out:** Skadi shows 557414, which is not a Swiss call sign, and Tonle shows SSD, which looks incomplete.
- **Not found:** the Nile ships, Saigon, Helgi and Rurik. Sineus shows no flag.
