# Viking fleet review, 26 December 2026

## Fleet

| Arm | Ships | In the CSV before |
|---|---|---|
| River, including Mississippi, Saigon and Tonle (chartered) | 99 | 10 (plus one that left) |
| Ocean, including Viking Yi Dun | 14 | 4 |
| Expedition | 2 | 2 |

Roster: the fleet table in the [FY2025 annual report](https://ir.viking.com/sec-filings/all-sec-filings/content/0001745201-26-000007/0001745201-26-000007.pdf) (103 ships), plus the 12 deliveries announced in 2026 (10 river, Viking Mira and Viking Libra).

## What batch 92493 did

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

- **No flag source:** Amun, Antares, Aton, Hathor, Ptah, Ra, Sekhmet, Sobek, Thoth.
- **IMO numbers for river ships:** the only full list I found is on Wikipedia, and it repeats numbers across two pairs of ships.
- **Beam and tonnage for river ships:** CruiseMapper gives 29 m for ships about 11 m wide, and one generic tonnage.
- **Class society:** the [IACS list](https://iacs.org.uk/membership/vessels-in-class) gives Lloyd's Register for the ocean ships and DNV for the expedition ships, but Wikidata has no property for it. River ships are not listed.
- **Viking Lif** (Q105815333) carries IMO 1212480, which differs from Wikipedia's 8339835. Unchanged.

## VesselFinder check

All 115 ships looked up, one every 20 seconds. It is a tracker, so it is cited only for call signs and MMSI, as you approved.

- **Flags:** agree with the batch wherever both give one. It also showed Switzerland for Halogi and Rota and Vietnam for Tonle, added in batch 92855 with Viking Ingvi's corrected length.
- **Viking Haki:** CruiseMapper's MMSI (269057220) broadcasts as Viking Rota, so the batch gives it to Rota, and gives Haki 269057218.
- **Viking Hervor:** MMSI 269087721 with call sign HE7721. It may be a mistyped 269057721 set on board. Kept.
- **Viking Truvor:** call sign UAWG2; Wikidata has UAXG2. Unchanged.
- **Call signs left out:** Skadi shows 557414, which is not a Swiss call sign, and Tonle shows SSD, which looks incomplete.
- **Not found:** the Nile ships, Saigon, Helgi and Rurik. Sineus shows no flag.

## Ships needing data lookups

111 ships. A check of IMO GISIS on 27 December 2026 turned up none of the other ships without an IMO number, which does not show they have none. Gross tonnage and deadweight are not listed for river ships, as nearly all lack them. ENI is given to help with searches.

| Ship | IMO | ENI | To look up |
|---|---|---|---|
| Viking Aegir | – | 07001957 | IMO |
| Viking Akun | 8707707 | – | date the flag changed from Ukraine |
| Viking Alruna | – | 07002038 | IMO |
| Viking Alsvin | – | 07001989 | IMO |
| Viking Amun | – | – | IMO, flag, MMSI, call sign |
| Viking Annar | – | 07002257 | IMO |
| Viking Antares | – | – | IMO, flag, MMSI, call sign |
| Viking Astrild | – | 07002023 | IMO |
| Viking Atla | – | 07001968 | IMO |
| Viking Aton | – | – | IMO, flag, MMSI, call sign |
| Viking Baldur | – | 07001969 | IMO |
| Viking Bestla | – | 07001988 | IMO |
| Viking Beyla | – | 07002022 | IMO |
| Viking Bragi | – | 07001961 | IMO |
| Viking Buri | – | 07001978 | IMO |
| Viking Dagur | – | 07002268 | IMO |
| Viking Delling | – | 07001982 | IMO |
| Viking Egdir | – | 07002151 | IMO |
| Viking Egil | – | 07002039 | IMO |
| Viking Einar | – | 07002108 | IMO |
| Viking Eir | – | 07002021 | IMO |
| Viking Eistla | – | 07001987 | IMO |
| Viking Eldir | – | 07002256 | IMO |
| Viking Embla | – | 07001956 | IMO |
| Viking Fjolvar | – | 07002269 | IMO |
| Viking Fjorgyn | – | 07002138 | IMO |
| Viking Forseti | – | 07001965 | IMO |
| Viking Freya | – | 07001954 | IMO |
| Viking Gefjon | – | 07002016 | IMO |
| Viking Gersemi | – | 07002128 | IMO |
| Viking Gullveig | – | 07001984 | IMO |
| Viking Gyda | – | – | IMO, ENI |
| Viking Gymir | – | 07002150 | IMO |
| Viking Haki | – | – | IMO, ENI |
| Viking Halogi | – | – | IMO, ENI |
| Viking Hathor | – | – | IMO, flag, MMSI, call sign |
| Viking Heimdal | – | 07001979 | IMO |
| Viking Helgi | 8422606 | – | call sign |
| Viking Helgrim | – | – | IMO, ENI |
| Viking Hemming | – | – | IMO, ENI |
| Viking Herja | – | 07002059 | IMO |
| Viking Hermod | – | 07001977 | IMO |
| Viking Hervor | – | 07002127 | IMO, confirm MMSI 269087721 |
| Viking Hild | – | 07002058 | IMO |
| Viking Hlin | – | 07002001 | IMO |
| Viking Honir | – | 07002255 | IMO |
| Viking Idi | – | 07001992 | IMO |
| Viking Idun | – | 07001951 | IMO |
| Viking Ingvar | – | – | IMO |
| Viking Ingvi | – | 07001985 | IMO |
| Viking Jarl | – | 07001970 | IMO |
| Viking Jupiter | 9796262 | – | deadweight |
| Viking Kadlin | – | 07002035 | IMO |
| Viking Kara | – | 07002000 | IMO |
| Viking Kari | – | 07002129 | IMO |
| Viking Kvasir | – | 07001991 | IMO |
| Viking Libra | 9852468 | – | deadweight |
| Viking Lif | 1212480 | 07001983 | confirm IMO 1212480 (Wikipedia: 8339835) |
| Viking Lofn | – | 07002020 | IMO |
| Viking Magni | – | 07001972 | IMO |
| Viking Mani | – | 07002003 | IMO |
| Viking Mars | 9833187 | – | deadweight |
| Viking Mimir | – | 07002025 | IMO |
| Viking Mira | 9852456 | – | deadweight |
| Viking Mississippi | – | – | IMO |
| Viking Modi | – | 07002017 | IMO |
| Viking Neptune | 9845910 | – | deadweight |
| Viking Nerthus | – | 07002232 | IMO |
| Viking Njord | – | 07001955 | IMO |
| Viking Octantis | 9863194 | – | deadweight |
| Viking Odin | – | 07001950 | IMO |
| Viking Orion | 9796250 | – | deadweight |
| Viking Osfrid | – | – | IMO, ENI |
| Viking Osiris | 9869746 | – | MMSI, call sign |
| Viking Prestige | – | 07001942 | IMO |
| Viking Ptah | – | – | IMO, flag, MMSI, call sign |
| Viking Ra | – | – | IMO, flag, MMSI, call sign |
| Viking Radgrid | – | 07002130 | IMO |
| Viking Rinda | – | 07001966 | IMO |
| Viking Rolf | – | 07002037 | IMO |
| Viking Rota | – | 07002270 | IMO |
| Viking Rurik | – | – | IMO, MMSI, call sign |
| Viking Saigon | – | – | IMO, MMSI, call sign |
| Viking Saturn | 9845922 | – | deadweight |
| Viking Sea | 9725421 | – | deadweight |
| Viking Sekhmet | – | – | IMO, flag, MMSI, call sign |
| Viking Sigrun | – | 07002109 | IMO |
| Viking Sigyn | – | 07002115 | IMO |
| Viking Sjofn | – | 07002273 | IMO |
| Viking Skadi | – | 07001960 | IMO, call sign |
| Viking Skaga | – | 07002139 | IMO |
| Viking Skirnir | – | 07002018 | IMO |
| Viking Sobek | – | – | IMO, flag, MMSI, call sign |
| Viking Star | 9650418 | – | deadweight |
| Viking Thoth | – | – | IMO, flag, MMSI, call sign |
| Viking Tialfi | – | 07002036 | IMO |
| Viking Tir | – | 07002110 | IMO |
| Viking Tonle | – | – | IMO, call sign |
| Viking Tor | – | 07001962 | IMO |
| Viking Torgil | – | – | IMO, ENI |
| Viking Truvor | 8707680 | – | call sign: UAXG2 or UAWG2 |
| Viking Ullur | – | 07002114 | IMO |
| Viking Vali | – | 07002111 | IMO |
| Viking Var | – | 07001963 | IMO |
| Viking Ve | – | 07002015 | IMO |
| Viking Vela | 9852432 | – | deadweight |
| Viking Vesta | 9852444 | – | deadweight |
| Viking Vidar | – | 07002019 | IMO |
| Viking Vilhjalm | – | 07002034 | IMO |
| Viking Vili | – | 07002026 | IMO |
| Viking Yi Dun | 9725433 | – | deadweight |

## De Binnenvaart differences

[De Binnenvaart](https://www.debinnenvaart.nl) lists 56 of the river ships. Where it differs from Wikidata, or looks doubtful, the value was left out of the batch.

| Ship | Fact | De Binnenvaart | Wikidata or expected |
|---|---|---|---|
| Viking Alsvin | shipyard | Meyer Werft in Papenburg | none |
| Viking Eistla | shipyard | Meyer Werft in Papenburg | none |
| Viking Embla | length | 134.83 m | 135 m |
| Viking Mimir | beam | 11.08 m | sister ships 11.45 m |
| Viking Mimir | length | 134.72 m | 135 m |
| Viking Prestige | year built | 2009 | 2011 |
| Viking Rolf | year built | 2015 | 2016 |
| Viking Rolf | length | 134.64 m | 135 m |
| Viking Sigyn | beam | 11.45 m | 12 m |
| Viking Tialfi | length | 134.9 m | 135 m |
| Viking Ullur | length | 135 m (added in batch 93390) | 125 m |
| Viking Gullveig | year built | 2014 (added in batch 93390) | service entry corrected from 2013 to 2014 in batch 93581 |
