# Wikidata and QuickStatements 3

## Properties

| Property | Meaning | Property | Meaning |
|---|---|---|---|
| P31 | instance of | P580 / P582 | start / end time |
| P458 | IMO ship number | P1448 | official name (text with a language) |
| P587 | MMSI | P729 / P730 | service entry / retirement |
| P2317 | call sign | P576 | scrapped |
| P8047 | country of registry (flag) | P532 | port of registry |
| P137 | operator | P176 | builder; yard number (P617) is its qualifier |
| P127 | owner | P1093 / P2043 | gross tonnage / length |
| P3437 | carries (passengers or cargo) | P2234 | volume as quantity |

Container capacity goes on P3437, never on maximum capacity (P1083). Intermodal container is `Q187956` and the TEU unit is `Q488021`:

`Q1|P3437|Q187956|P2234|10622U488021|S854|"url"|S813|+2026-12-27T00:00:00Z/11`

The yard number (P617) belongs to the builder, so make it a qualifier on manufacturer (P176) rather than a statement of its own:

`Q1|P176|Q705377|P617|"2345"|S854|"url"|S813|+2026-12-27T00:00:00Z/11`

If the item already names that builder, the same line adds the yard number to the existing statement. Leave existing yard number statements in place unless the user asks to move them.

## Flag countries

| | | | |
|---|---|---|---|
| Panama Q804 | Liberia Q1014 | Marshall Islands Q709 | Malta Q233 |
| Bahamas Q778 | Bermuda Q23635 | Hong Kong Q8646 | Singapore Q334 |
| Cyprus Q229 | Portugal Q45 | Italy Q38 | United Kingdom Q145 |
| Isle of Man Q9676 | Gibraltar Q1410 | Cayman Islands Q5785 | Antigua and Barbuda Q781 |
| St Vincent Q757 | Denmark Q35 | Faroe Islands Q4628 | Norway Q20 |
| Sweden Q34 | Finland Q33 | Estonia Q191 | Latvia Q211 |
| Lithuania Q37 | Poland Q36 | Germany Q183 | Netherlands Q55 |
| Belgium Q31 | France Q142 | Ireland Q27 | Spain Q29 |
| Greece Q41 | Turkey Q43 | Morocco Q1028 | Algeria Q262 |
| United States Q30 | Canada Q16 | Ecuador Q736 | China Q148 |
| Japan Q17 | South Korea Q884 | Taiwan Q865 | India Q668 |
| Australia Q408 | Tuvalu Q672 | | |

## What the CSV shows

- **Listed:** some operator statement for the fleet's QIDs is not deprecated and has not ended, the item has no retirement or demolition date and no ship breaking event (`Q336332`) without a later event, and it passes the class or IMO filter. Owner is ignored.
- **Future ships:** not listed. The marks are the class watercraft project (`Q16214696`) or proposed entity (`Q64728694`) without a completion, commissioning or service entry date, or an inception, service entry or operator start date still to come. A ship under construction needs one of these.
- **Flag:** among statements not deprecated or ended, preferred rank first, then the latest start date, then the first listed.
- **Build year:** the date (P585) on a ship completed event (P793 `Q27581330`), the most precise one if there are several; then inception (P571); then service entry (P729).
- **Length:** a current P2043 with criterion used (P1013) length overall (`Q2358152`), else one with no criterion. Length between perpendiculars (`Q2716072`) and other criteria are never used.
- **Name:** the official name (P1448), chosen the same way, English or multilingual first. The label is used only when there is no current official name. So a rename needs the old official name ended and the new one added, and a wrong official name shows up in the CSV.

## Reference formats

Put one after the statement. Start a second reference on the same statement by writing `!` before its first property (`!S854`). Titles cannot contain double quotes.

Equasis:

```
S248|Q3055889|S854|"https://www.equasis.org"|S1476|en:"Equasis ship folder: NAME (IMO 1234567)"|S813|+2026-01-31T00:00:00Z/11
```

A web page or release (add `S577` when it is dated; use the page's language on the title):

```
S854|"https://example.com/release"|S1476|en:"Title of the page"|S577|+2026-01-15T00:00:00Z/11|S813|+2026-01-31T00:00:00Z/11
```

EU MRV and USCG: `registries.py` prints the parts. Add `S813` with today's date.

`S813` is the date you retrieved the source.

## Syntax

Fields are separated by `|`.

| Line | Does |
|---|---|
| `Q1\|P8047\|Q34\|P580\|+2020-03-00T00:00:00Z/10\|S854\|"url"` | Adds the statement, or edits the **first** statement with that value |
| `+Q1\|P8047\|Q34\|…` | Always adds a new statement, for a second period under the same value |
| `REMOVE_QUAL\|Q1\|P8047\|Q34\|P580\|+2020-00-00T00:00:00Z/9` | Removes one qualifier; its value and precision must match exactly |
| `-STATEMENT\|Q1$GUID` | Removes a statement. Get the id from `fleet.py show --ids` |
| `Q1\|P8047\|Q34\|R0` | Sets rank, written right after the value: `R+` preferred, `R0` normal, `R-` deprecated |
| `Q1\|Len\|"Name"` | Sets a label (`Lmul` for all languages) |
| `Q1\|Aen\|"Old name"\|"Older name"` | Adds aliases |
| `-Q1\|Aen\|"Wrong name"` | Removes an alias; the text must match exactly |
| `Q1\|Den\|"Swedish ferry"` | Sets a description |
| `CREATE` then `LAST\|…` | Creates an item and fills it |

Values: items `Q34`; text `"9375654"`; official names `en:"Viking XPRS"`; unknown `somevalue`; quantities `182.5U11573` (metres) or a bare number; dates `+2020-00-00T00:00:00Z/9` (year), `+2020-03-00T00:00:00Z/10` (month), `+2020-03-15T00:00:00Z/11` (day).

## Traps

- **Run a file once.** A plain line appends qualifiers without checking, so a second run doubles the dates.
- A plain line always lands on the first statement with that value, even an ended one. Use `+` for a new period.
- To sharpen a date, remove the coarse one with `REMOVE_QUAL`, then add the precise one.
- A second statement with the same value can only be edited by removing it with `-STATEMENT` and recreating it with `+`. Do that only if no references would be lost.
- Adding a new flag or operator does not end the old one. Add its end date.
- After the user merges duplicates, use the surviving QID.
