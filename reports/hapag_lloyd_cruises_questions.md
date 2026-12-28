# Hapag-Lloyd Cruises fleet review

Updated 28 December 2026. The review is complete; what is left below is optional.

## Fleet

| Ship | IMO | Flag | Joined |
|---|---|---|---|
| Europa | 9183855 | Malta | 1999 |
| Europa 2 | 9616230 | Malta | 2013 |
| Hanseatic nature | 9817133 | Malta | 2019 |
| Hanseatic inspiration | 9817145 | Malta | 2019 |
| Hanseatic spirit | 9857640 | Malta | 2021 |

Every column of `data/wikidata/hapag_lloyd_cruises.csv` that applies to a ship in service is filled. `vessel_type` is empty because the spider never fills it.

## What changed

Three batches, all verified on Wikidata: 92407 (51 lines), 92860 (79) and 92906 (41).

- Hanseatic inspiration was missing from the list; it now has an operator.
- Seaventure (ex-Bremen, IMO 8907424) left the list. Its operator statement is ended and its names and flags are dated.
- Europa, Hanseatic nature and Hanseatic inspiration: Bahamas until July 2020, then Malta. TUI Cruises owner from July 2020.
- Added or sourced: start dates, build dates, MMSI, call signs, lengths, tonnage, deadweight and owners.
- The duplicate company item Q120568026 is merged into Q1576783 and removed from the spider (on this branch).

## Judgement calls

- **Deadweight:** DNV and VesselFinder values are now current for Europa (2,557, was 3,252), Hanseatic nature (2,268) and Hanseatic inspiration (2,188). The older sourced values remain on Wikidata.
- **Hanseatic nature length:** kept at 138.2 m, although DNV and VesselFinder give 139 m.
- **Lengths removed:** the unsourced 139 m (inspiration) and 138.78 m (spirit), replaced by DNV figures.
- **German flag:** GISIS lists it for Europa, nature and inspiration beside the Bahamas at delivery, and for Europa 2 in July 2020. Left out.
- **Europa 2 before delivery:** GISIS lists the Bahamas from March 2013, then Malta from April 2013. The Bahamas entry is left out, as the ship was delivered on 26 April 2013.
- **Inferred end dates:** old call signs, an old MMSI, a Nassau port and Europa's previous owner end when the new flag or owner starts.
- **Start dates** come from CruiseMapper. For Hanseatic nature it gives 2 May 2019; DNV and GISIS give 30 April as the build and service date.
- **Bremen's departure:** 1 November 2020, from CruiseMapper.
- **Not added:** Seaventure's current owner (a single-ship company) and operator (no Wikidata item found). Its Japanese, Persian and Chinese labels still use the old name.

## Optional follow-ups

| Item | What to do |
|---|---|
| [Q1576783](https://www.wikidata.org/wiki/Q1576783) (company) | The batch in `reports/next_quickstatements.txt` (not yet run) records Hapag-Lloyd AG until 2008, TUI from 2008 to 8 July 2020, then TUI Cruises; dates the 2016 rename; adds the cruise line class, adds the new website and deprecates hlkf.de as link rot. It also dates Europa 2 and Hanseatic spirit from GISIS. Legal form (GmbH) and the register number HRB 90034 are unchecked |
| Europa and Seaventure | Their ended Hapag-Lloyd AG ownership is dated 2020, but TUI's 2008 report puts the cruise business under TUI from 2008. Those end dates are doubtful and unchanged |

## Class register pulls

All six ships are classed with DNV (IACS "vessels in class" file of 17 December 2026), so no other register applies. "Missing" counts these fields before the pull: call sign, MMSI, flag, port, owner, official name, builder, yard number, service entry, gross tonnage, deadweight, length, beam, draught.

### DNV (vesselregister.dnv.com): pulled 27 December 2026

| Ship | IMO | Missing then | Without a reference then | Missing now |
|---|---|---|---|---|
| Hanseatic spirit | 9857640 | 3: owner, yard number, draught | 4 | none |
| Hanseatic inspiration | 9817145 | 2: owner, draught | 5 | none |
| Hanseatic nature | 9817133 | 1: owner | 3 | none |
| Europa 2 | 9616230 | 0 | 4 | none |
| Europa | 9183855 | 0 | 3 | none |
| Seaventure | 8907424 | 0 | 3 | none |

No further pulls are needed. DNV does not give the MMSI, the flag history or the date a ship joined the company.
