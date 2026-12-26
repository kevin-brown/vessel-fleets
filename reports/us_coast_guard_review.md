# US Coast Guard fleet review, 2026-12-25 (partial)

## The batch: next_quickstatements.txt

**Run it once only**: a second run would create the new items again.
Hull numbers (P879) are set on all new items and on 78 existing cutters (3 already had one):
full form for cutters (WLM-551), number only for boats.

| Part | Count | Source |
|---|---|---|
| Coast Guard added as operator, existing cutters | 81 | PSIX 22; Coast Guard history office cutter list 59 |
| New cutter items | 40 | Cutter list |
| New boat items | 496 | VesselFinder 402 (you approved it as a reference); PSIX 94 |

- The cutter list mixes retired and serving ships without marking which. Current service rests
  on Wikipedia and on no retirement being recorded.
- VesselFinder records carry an MMSI, added as well (also to 42 of the PSIX boats).
  Two boats have two MMSIs, so neither was added.
- PSIX never clears old records: the PSIX-only boats are not confirmed in service.
- Boats: about 496 of 1,400. VesselFinder shows at most 10 pages per search.

## Found but not fixed

**Possible duplicate items** (same name, please check and merge):

| Cutter | Items |
|---|---|
| Jacob Poroo | Q124329028, Q124362798 |
| Terrell Horne | Q124329079, Q124408770 |
| Benjamin Bottoms | Q124329108, Q124416102 |
| William Hart | Q124329156, Q130288130 |
| Oliver Henry | Q124329574, Q130366386 |
| Robert Goldman | Q124329611, Q130547023 |
| Clarence Sutphin Jr. | Q124331424, Q142378350 |
| Melvin Bell | Q124336688, Q135415217 |

**More cutters still missing the Coast Guard operator**, with no usable source yet:
most of the 210-ft Reliance class, four 270-ft Famous class (Northland Q7866163,
Escanaba Q7866077, Thetis Q7866273, Mohawk Q7866153), several National Security
Cutters, several Bay, Juniper and Marine Protector cutters, and the small tenders and tugs.

**No Wikidata item found** by name (not searched by hull number, so check before creating):
Thunder Bay, most 75-ft and 65-ft tenders, and most 65-ft tugs.

**Listed but probably wrong:**
- Mustang (Q7866161) and Liberty (Q16202112): search results report both retired in 2025.
- The list also holds historic ships, museum ships, a boat type (LCM) and
  P191 Starobilsk, which is Ukrainian.

## Not checked

Flags, owners, names and history. Decommissioned 210-ft and 87-ft cutters were not sorted
from active ones.

## Retired or not

Ships of unknown status are included, at your request, and will show as current.
`coast_guard_status_to_check.csv` lists the 115 to verify: the classes with known or
likely retirements, the PSIX-only boats, and Mustang and Liberty.

Still left out: cutter classes that are long retired (for example the Hamilton and Island
classes), and boats with no record in PSIX or on VesselFinder.

## Cutters on VesselFinder (2026-12-26)

136 cutter names matched a US-flag entry. MMSIs added: 21 new items, 53 existing cutters.
In coast_guard_status_to_check.csv, the `on_vesselfinder` column shows 28 seen, 35 not
matched and 52 boats not searched again. A match shows a transmitter under that name, and
no match does not show retirement.

Not added: Melvin Bell, Oliver Henry, Terrell Horne and William Hart (duplicate items).

Every MMSI in the batch has a point in time (P585), the day it was read, because the
Coast Guard rotates MMSIs.

**MMSI differs: the VesselFinder number is added beside the old one** (they look like
swapped or mistyped digits, so delete those three lines if you doubt them):

| Cutter | Item | Wikidata | VesselFinder |
|---|---|---|---|
| Northland | Q7866163 | 367259000 | 367254000 |
| Bertholf | Q10753488 | 369980000 | 369890000 |
| Douglas Denman | Q124331460 | 338926449 | 338962449 |

## Retirements from your screenshots

| Cutter | Retired (P730, and end of the USCG operator statement) |
|---|---|
| Courageous, Durable | 2001 (year only, from the Decisive release) |
| Decisive | 2023-03-02 |
| Steadfast | 2024-02-01 (Thursday before the Feb 6 release) |
| Mustang | 2025-04-15 (Tuesday before the April 16 release) |
| Liberty | 2025-04-29 (Tuesday before the April 30 release) |

Valiant is not retired: in commission, special status, since June 2025.
The spider will leave the six retired ships off the list.

## Checked against the Order of Battle (17 June 2026)

It gives class totals only (226 cutters), no names.

- **210-ft (official 8):** VesselFinder showed exactly 8 names (Reliance, Diligence, Vigilant,
  Active, Resolute, Venturous, Vigorous, Alert). That suggests Confidence, Dauntless and
  Dependable are out of service and Valiant is not counted. Inference only; nothing changed.
- **65-ft harbor tugs (official 6):** we still list 12; VesselFinder showed Tackle, Bridle
  and Hawser.
- **110-ft Island class (absent, and Liberty was the last):** 12 items with the USCG as operator
  still have no retirement date: Adak Q7865995, Assateague Q7866003, P190 Sloviansk
  Q7866049, P191 Starobilsk Q7866065, Knight Island Q7866123, Ocracoke Q7866168,
  Chincoteague Q11707311, Roanoke Island Q20050652, MY Farley Mowat Q24534712,
  Washington Q55636426, Maui Q96411903, Farallon Q131936900. No date, so not changed.

## Area cutter pages (screenshots, 2026-12-26)

- All listed cutters are covered. Added the USCG operator for Alex Haley and Polar Sea
  (Polar Sea is listed, but the Order of Battle counts one heavy icebreaker: Polar Star).
- Added hull numbers from the Atlantic page to cutters that had none.
- The Atlantic page covers "select" cutters, and its side menu still shows Decisive, so
  being listed or missing there is not proof on its own.
- 210-ft: this corrects the inference above about Dependable. A July 2026 blog list
  (lead only) has Dependable at Virginia Beach and omits Vigorous; the official page has
  Vigorous and not Dependable. Confidence and Dauntless are on neither.

## Ship facts for the CSV columns

Added where Wikidata had none: year built 19, service entry 5, length 5, gross tonnage 2,
deadweight 6, IMO 2 (Skipjack, Edgar Culbertson). PSIX has build years but no size or
tonnage for these ships. VesselFinder has those for only nine of them, and its lengths are
whole metres. Vessel type has no Wikidata property that the scraper reads.

## Ships that would benefit from a characteristics page

Screenshot the page and include its address. Only the Alex Haley and Active addresses
are confirmed (both done). The links below are **guesses** from the sites' address
patterns and may not exist; the Area cutter list pages link to the real ones.

- [Pacific Area cutter list](https://www.pacificarea.uscg.mil/Our-Organization/Cutters/)
- [Atlantic Area cutter list](https://www.atlanticarea.uscg.mil/Our-Organization/Area-Cutters/)

| Cutter | Missing | Likely page |
|---|---|---|
| Alert | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCALERT/) |
| Bear | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCBEAR/) |
| Bertholf | length, tonnage, year | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Bertholf/) |
| Calhoun | tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCCALHOUN/) |
| Campbell | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCCAMPBELL/) |
| Charles Moulthrope | length, tonnage | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCCHARLESMOULTHROPE/) |
| Clarence Sutphin Jr. | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCCLARENCESUTPHINJR/) |
| Diligence | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCDILIGENCE/) |
| Emlen Tunnell | length, tonnage | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCEMLENTUNNELL/) |
| Escanaba | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCESCANABA/) |
| Forward | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCFORWARD/) |
| Glen Harris | length, tonnage | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCGLENHARRIS/) |
| Hamilton | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCHAMILTON/) |
| Harriet Lane | length, tonnage | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Harriet-Lane/) |
| James | length, tonnage | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCJAMES/) |
| John Scheuerman | length, tonnage | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCJOHNSCHEUERMAN/) |
| Kimball | length, tonnage | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Kimball/) |
| Legare | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCLEGARE/) |
| Midgett | length, tonnage | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Midgett/) |
| Mohawk | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCMOHAWK/) |
| Munro | length, tonnage | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Munro/) |
| Northland | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCNORTHLAND/) |
| Polar Sea | tonnage | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Polar-Sea/) |
| Reliance | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCRELIANCE/) |
| Resolute | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCRESOLUTE/) |
| Robert Goldman | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCROBERTGOLDMAN/) |
| Seneca | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCSENECA/) |
| Spencer | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCSPENCER/) |
| Stone | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCSTONE/) |
| Stratton | length, tonnage, year | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Stratton/) |
| Tahoma | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCTAHOMA/) |
| Tampa | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCTAMPA/) |
| Thetis | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCTHETIS/) |
| Venturous | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCVENTUROUS/) |
| Vigilant | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCVIGILANT/) |
| Vigorous | length, tonnage, year | [guess](https://www.atlanticarea.uscg.mil/Area-Cutters/CGCVIGOROUS/) |
| Waesche | length, tonnage, year | [guess](https://www.pacificarea.uscg.mil/Our-Organization/Area-Cutters/CGC-Waesche/) |

**No address to suggest (225):** smaller cutters. A district or sector page, or one page per
class, would help. Abbie Burgess, Adak, Adelie, Ahi, Albacore, Amberjack, Angela McShan, Anthony Petit, Anvil, Argo, Argus, Assateague, Attu, Axe, Bailey T. Barco, Barbara Mabrity, Barracuda, Bayberry, Beluga, Benjamin Bottoms, Bernard C. Webber, Biscayne Bay, Bitt, Blackberry, Blacktip, Blue Shark, Bluebell, Blueberry, Bluefin, Bollard, Bonito, Bridle, Bristol Bay, Buckthorn, Cape Higgon, Capstan, Catenary, Charles David Jr., Charles Sexton, Chautauqua (WHEC-41), Chena, Cheyenne, Chincoteague, Chinook, Chippewa, Chock, Chokeberry, Cimarron, Clamp, Cleat, Cobia, Cochito, Coho, Confidence, Cormorant, Crocodile, Daniel Tarr, Dauntless, David Duren, Dependable, Diamondback, Dione, Dolphin, Donald Horsley, Dorado, Douglas Denman, Earl Cunningham, Elderberry, Farallon, Finback, Florence Finch, Flyingfish, Forrest Rednour, Frank Drew, Frederick Hatch, Frederick Mann, Gannet, Gasconade, George Cobb, Greenbrier, Haddock, Halibut, Hammer, Hammerhead, Harold Miller, Hatchet, Hawk, Hawksbill, Hawser, Heriberto Hernandez, Heron, Hudson, Ibis, Ida Lewis, Isaac Mayo, Jacob Poroo, James Rankin, Jeffrey Palazzo, John F. McCormick, John Patterson, John Witherspoon, Joseph Doyle, Joseph Gerczak, Joseph Napier, Joseph Tezanos, Kanawha, Kankakee, Katherine Walker, Kathleen Moore, Katmai Bay, Kennebec, Key Largo, Kickapoo, Kingfisher, Kittiwake, Knight Island, Lawrence O. Lawson, Line, Loganberry, Mako, Mallet, Manatee, Manitou, Manowar, Manta, Margaret Norvell, Maria Bray, Marlin, Marvin Perrett, Maui, Maurice Jester, Melvin Bell, Mobile Bay, Monhegan, Moray, Morro Bay, Muskingum, Myrtle Hazard, Narwhal, Nathan Bruckenthal, Neah Bay, Nunivak, Obion, Ocracoke, Oliver Berry, Oliver Henry, Olivia Hooker, Osage, Osprey, Ouachita, Pablo Valent, Pamlico, Pandora, Patoka, Paul Clark, Pendant, Petrel, Pike, Point Evans, Pompano, Pontchartrain, Raymond Evans, Razorbill, Reef Shark, Richard Dixon, Richard Etheridge, Richard Snyder, Ridley, Roanoke Island, Robert Ward, Robert Yered, Rockaway (WAVP-377), Rollin A. Fritch, Rush, Saginaw, Sailfish, Salvia, Sangamon, Sawfish, Scioto, Sea Devil, Sea Dog, Sea Dragon, Sea Horse, Sea Lion, Sea Otter, Seahawk, Shackle, Shearwater, Shrike, Sledge, Smilax, Sockeye, Spike, Steelhead, Stingray, Sturgeon, Swivel, Swordfish, Tackle, Taney, Tarpon, Tern, Terrapin, Terrell Horne, Thunder Bay, Tiger Shark, Towline, Triumph, Valiant, Vise, Wahoo, Warren Deyampert, Wedge, White Alder, William Chadwick, William Flores, William Hart, William Sparling, William Tate, William Trump, Winslow W. Griesser, Wire, Wyaconda, Yellowfin.

## Scraper

No change needed: it already accepts boats. Do not turn on `exclude_decommissioned` for the
Coast Guard yet: it would drop Eagle, whose item records a 1939 decommissioning and no
later commissioning.

## Questions for you

1. A current Coast Guard list, or screenshots of its unit pages, would settle the statuses
   in coast_guard_status_to_check.csv.
