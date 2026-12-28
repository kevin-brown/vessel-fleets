# Swedish Navy fleet review, 27 December 2026

The CSV has 204 entries. **Most are not in service**: ships of the line, frigates,
torpedo boats and other vessels from the 1500s to the 2000s with no end date on
Wikidata. This review does not fix that backlog.

## Batch run

[Batch 92865](https://qs-dev.toolforge.org/batch/92865/): 347 of 347 done. The
re-pulled data file has 59 ships, down from 204.

**Checked against Wikidata:** all 337 statement lines are there, and the other
10 of the 347 lines, the CREATE commands, made these items: Hector Q143166270,
Hercules Q143166271, Hermes Q143166272, Hera Q143166273, Hebe Q143166275, Heros
Q143166277, Tyr Q143166279, Ran Q143166281, Eir Q143166282, Rödnäbba
Q143166283.

- The line restoring the Navy as operator on
  Q10513202 (Gotlands långresor) was withdrawn while you investigate, along
  with any change to its class (now "cruiser"). The cruiser itself is Q2594353.

## Next batch: identifiers from VesselFinder

`reports/next_quickstatements.txt`, 21 lines: MMSI for 19 ships and IMO numbers
for the tugs Hector and Hercules, each citing its VesselFinder page. Left out:
the 46/47 series "IMO numbers" VesselFinder shows without an MMSI or position.

Left to look at:

- Styrsö, Ran and Eir have no start date.
- Valen (Q20380174): label "HSwMS Valen", official name "HMS Valen".
- Four ships are marked decommissioned only because they are not on the active
  list: Barösund, Belos (1885), Cronhielm and Draken (1541). Navypedia gave an
  error. An archived Kustartilleriet page may date Barösund:
  https://web.archive.org/web/20160305024800/http://kustartilleriet.gearhead.se/muldiv.html

## In the batch (`next_quickstatements.txt`)

- **KBV 001, 002, 003** are Coast Guard ships. Adds the Coast Guard as operator
  and removes the unreferenced Navy statement.
- **HMS Orion (A201)**: adds decommissioning, November 2023. Judgement call: the
  Armed Forces say it is to return with new tasks in early 2028. It leaves the
  CSV until a recommissioning is added.
- **HMS Ärlig**: adds the Navy as operator (FMV delivery, 2020). Its existing
  Coastal Artillery operator statement is left alone.
- **M20 and M22**: add retirement dates (December 2004 and 2007), from
  Sjöhistoriska museet's heritage ship pages.

- **Mars (1563)**: adds retirement, 1564, from the Three Decks search list you
  saved (sunk in action).

- **18 more sailing ships**: retirement years from your Three Decks pages
  (all 20), matched on name and year built. Years only.

## Start dates (same batch)

- **33 sailing ships**: year acquired, from your Three Decks pages.
- **45 ships of the modern fleet**: from Wikipedia's list of active ships. The
  Armed Forces pages it cites no longer load. Delete the lines with `S143` to
  leave them out.
- Left out: Skåne 1683, Göta and ships with no clear match. The destroyer list
  matched only by reused names.

## From the individual Wikipedia pages (in the batch)

46 retirement years and 26 start dates, each referenced as imported from
Wikipedia with a link to the revision read. This now covers several ships listed
below as left out, using Wikipedia's date where Three Decks differs (Estland,
Halland, Tapperheten, Äran, af Chapman 1830, Skåne 1683, Göta, Illerim, Ulla
Fersen), and Göteborg and Kalmar. Eugenie is still out (1888 or 1919).
The coastal defence ships on Wikipedia's list are not in our fleet list at all.

## Missing ships (in the batch)

- **Loke (A344):** operator and start added to the existing item Q60970021.
- **10 new items:** Hector, Hercules, Hermes, Hera, Hebe, Heros, Tyr, Ran, Eir
  and Rödnäbba. I found no existing item by name, but search was limited, so
  check for duplicates if QuickStatements or Wikidata suggests one. No IMO
  numbers: the only source for Hector's was a photo site.

## Second reading of the Swedish Wikipedia pages (9 more dates, in the batch)

Read in prose: Arkösund, Johan Nordenankar, M21, Castor, Karlshamn, Konung Adolf
Fredrik, Östhammar, Jarramas 1900 and Spiggen (marked "circa").

Gone from the navy with no date, marked decommissioned undated: Bredskär,
Ekeskär, Gråskär, Grundsund, Sandhamn, Pingvinen. Sources unclear: Eugenie (1888 or
1919), Dalarö (2003 or 2004), Belos 1885 ("early 1960s").

## Class pages (20 more dates, in the batch)

Torpedo boats (1940-1947), Halmstad and Västerås, Delfinen and Nordkaparen,
Gondul and Gudur, and Svärtan.

## Other-language pages (16 dates, in the batch)

15 from Finnish Wikipedia and Hedan's surrender in 1703 from Polish Wikipedia.
They replace 16 of the inferred lines.

**Vega (Q5412056)** is the British destroyer HMS Vega (D52), wrongly given the
Swedish Navy as operator. The batch removes that unreferenced statement.

## Frigate Luleå (Q139851349)

Still being built, so the batch replaces its unreferenced operator statement
with an owner statement. Add the operator once it enters service.

## Gotlands långresor (Q10513202)

An article about the cruiser Gotland's long voyages, not a ship. The batch
removes its Swedish Navy operator statement. Under discussion: see Batch run.

## Combat Boat 2010 (Q5150611)

A project cancelled before any boat was built. The batch removes its Swedish
Navy operator statement.

## Vasaorden barges

Q10713281 is the 1774 original, destroyed by fire on 8 August 1921. The batch
gives it that end date and removes its 1923 build date, which belongs to the
replica. Q122687040, the 1923 replica, stays: the navy owns and crews it.

## Hans Högman and Seaforces (in the batch)

- Luleå 2003, Dalarö and Sandhamn 2004.
- Halmstad changed from 2005 (Wikipedia) to 2003 (both sites).
- Eight patrol boats: still undated, but now cite Högman, who says the class
  served into the 2000s and passed to the Sjövärnskåren.
- M22 stays at 2007 (maritime museums' list); Högman says 2004.
- Navypedia's ship pages returned server errors, so nothing is cited from it.

## Capital ships list

- Skåne (1697): broken up 1768, matching your Three Decks page.
- Lovisa Ulrika (Q113584379): end date 4 July 1790 from Three Decks' 74-gun
  Drottning Lovisa Ulrika. Your call that it is the same ship.

## Later fixes

- Jarramas 1716 ends 1741 (Three Decks). Eugenie ends 8 May 1888 (Swedish
  Wikipedia; it also says sold 1919).
- Axel: never called up, so the batch removes its operator statement.
- Kalmarsund: undated, now cites the maritime museums' page.
- Barösund: a web search reports Navypedia giving 2003, but the page would not
  load for me. Open https://navypedia.org/ships/sweden/sw_ms_mul12.htm and save it.

## Last resort: not on the active list (4 lines, at the end of the batch)

These have no date anywhere I read. They are marked decommissioned, undated,
only because Wikipedia's list of active ships leaves them out. The page does not
say they left service: this is an inference. They are the `P793` lines citing
revision 1392368729; delete them to leave these ships as they are.
Not marked: Trossö, Styrsö and URF (on the list), the frigate Luleå (being
built), and the Vasaorden replica.

## Cited to Wikipedia only (10 lines, your choice)

Barbara (1962), Belos 1961 (1993), Björn (1919), Sjölejonet (1959), Valen (1944),
Folke (1919), Draken 1926 (1948), Gripen 1928 (1947), U1 (1960) and
Östergötland (decommissioned 2021, held in material reserve). I found no source
for these that I could read. Delete the lines with `S143` to leave them out.

Name matches rejected because they are a different ship: Hugin 1884, Munin 1886,
Äran, Draken (galley), Gotland 1682. Left open: Belos 1885 (date vague),
Delfinen and Nordkaparen (items give no year).

## Sailing ships left out

- **Sources disagree** (Swedish Wikipedia, a lead only, against Three Decks):
  Tapperheten 1785 (sold 1826 or 1825), Estland (1732 or 1733), Halland (1722 or
  1737), Skåne 1683 (1690 or 1691), Äran (1880 or 1839), Eugenie (1888 or 1871),
  af Chapman 1830 (1884 or 1854), Göta, Illerim 1754, Ulla Fersen.
- **Rebuilt, so unclear whether one item covers both lives**: Konung Adolf
  Fredrik, Stockholm 1708, Skåne 1697, Westmanland, Jarramas 1716.
- **No end date in Three Decks** ("last known"): Gotland 1682, Lodbrok,
  Cronhielm.

## Not fixed

- **Completeness.** I did not build a full roster of current ships. The Armed
  Forces' materiel pages no longer show per-ship text.
