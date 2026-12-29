# Wikidata class Q check (in progress)

This checks the Wikidata class (P289 vessel class Q numbers) of linked but unverified Royal Navy items against the uboat.net class of the row they are linked to. It is a read-only check: no CSV statuses were changed and nothing was written to Wikidata.

Class values fetched so far: 188 Wikidata items (the full pending set is about 1,379 and is still being fetched).

## Result so far

- Agrees with the uboat.net class: 3
- Disagrees: 1
- Wikidata class not yet mapped to a uboat.net class: 15
- No class on Wikidata: 12
- Not fetched yet: 178

## Agreeing links (not yet confirmed by the user)

| Ship | uboat.net class | Pennant |
|---|---|---|
| Morpeth Castle | Castle | K 693 |
| Tintagel Castle | Castle | K 399 |
| Meynell | Hunt (Type I) | L 82 |

## Disagreeing links

| Ship | uboat.net class | Pennant | Wikidata item | Wikidata class Q mapped to |
|---|---|---|---|---|
| Brissenden | Hunt (Type IV) | L 79 | Q11860934 | [['Hunt (Type I)']] |

Brissenden is not a true conflict. Q282411 is the general Hunt-class destroyer item, which covers Hunt Types I to IV. The mapping for it was built only from Cotswold and Pytchley (both Type I), so it is too narrow. It should be treated as a Hunt family mapping.

## Notes

- P289 Q1262069 maps to S, T and U submarines. It is a group item, so it was excluded from matching.
- Q-class matching found no new unambiguous links in the fetched items, because each candidate was already linked to its Wikidata item.
- Wikidata classes with no confirmed uboat.net class yet include Algerine (Q359276), Flower (Q4832128) and the Q111... Royal Navy class items. Each needs a user-confirmed pair before it can be used.
