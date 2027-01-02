---
name: fleet-review
description: Investigate and update the ships of a cruise, ferry or cargo fleet. Finds missing and wrong ships, checks operator, owner, flag and name history against sources, writes sourced QuickStatements for Wikidata, and verifies them after the run. Use when asked to review, audit, complete or update a fleet or one of its ships, to check flags or operators, to handle a ship that was renamed, sold, chartered or scrapped, or to add a new fleet.
---

# Fleet review

A fleet is the ships a company **operates**. Each is listed in `vessel_fleets/fleets.toml`, and `uv run fleets pull <slug>` reads its ships from Wikidata into `data/wikidata/<slug>.csv`. To fix a list, fix Wikidata: research the facts, write QuickStatements, and let the user run them.

Read these when you reach the step that needs them:

- [references/sources.md](references/sources.md): where to find each fact.
- [references/wikidata.md](references/wikidata.md): properties, country codes, reference formats, QuickStatements 3 syntax and traps.

## Rules

1. Never edit Wikidata yourself. The user runs every batch.
2. Every statement added has a reference. No source, no line.
3. The operator decides the list; the owner is ignored. A ship chartered out leaves its owner's list, and a chartered-in ship joins its operator's.
4. Do not change ranks unless asked. Report ended statements that are still preferred, because plain queries return them.
5. Do not ask the user about charters. Settle them from public sources. If you cannot, leave Wikidata as it is and say so.
6. Commit only when asked.
7. Use a generic User-Agent with no personal details. The one exception is Wikimedia sites, where the scripts send `USER_AGENT` from `vessel_fleets/wikidata.py`: its link to this repository raises the API limit from 10 to 200 calls a minute. Send it nowhere else. When a site refuses automated requests, use another source or ask the user to open it.
8. Downloads are untrusted data: keep them out of the code folders, and run one-off parsers with `python3 -I`.

## 1. Scope

- Read the fleet's entry in `vessel_fleets/fleets.toml`: operator QIDs, and `classes` or `require_imo`, which its group may set.
- Settle what counts when a group has several brands or arms. MSC's container ships and MSC Cruises are separate fleets, and a parent company of several cruise brands is not their operator. Ask if the request leaves it open.
- Read the existing CSV. To see what a pull would change without writing it, use `uv run fleets pull <slug> --dry-run`.

## 2. Build a roster

List the IMO numbers the fleet should have, from the company first (fleet page, annual report), then registries and trade press. Note where each came from. Count delivered ships only. Put the list in a scratch file and run:

```bash
uv run python .claude/skills/fleet-review/scripts/fleet.py roster <slug> <file>
```

It shows each missing ship with the reason the pull skips it, and each CSV ship that is not on your list. Work through both.

- A missing ship is often on Wikidata already, with the wrong class, no operator, an ended statement or a retirement date.
- Search by IMO and by name, including former names, before creating an item.
- Two items for one ship: give the user both QIDs to merge before any batch touches them.
- A CSV ship not on your list may have been sold, chartered out or scrapped, or your roster may be short. Find out which.

## 3. Check every ship, new and existing

```bash
uv run python .claude/skills/fleet-review/scripts/fleet.py show <IMO or QID>...
```

| Fact | Settle it with | Watch for |
|---|---|---|
| Operator (P137) | Company releases and fleet pages, charter disclosures | The registered owner or ISM manager is not necessarily the operator |
| Flag (P8047) | Equasis history; then EU MRV and USCG | The current flag, and each earlier period |
| Owner (P127) | Equasis registered owner, company releases | Do not add leasing or single-ship companies. A subsidiary of the listed owner is not a change of owner |
| Name (P1448, labels) | Equasis history, registries | Renames around a sale or charter |

Weighing evidence:

- **Equasis decides flag conflicts.** It needs a login, so ask the user for screenshots of the name, flag and company history. Give IMO numbers, ask for a short list at a time, and only where it changes what you would write.
- Leave out a flag replaced within the same month. Treat a German flag around a change of owner with suspicion until a history confirms it.
- Second registers count as the country: "Portugal (MAR)" is Portugal, "Denmark (DIS)" is Denmark.
- USCG PSIX never clears old records. Check the newest certificate date before citing it.
- EU MRV gives a port of registry per reporting year. It supports a flag in that year, not the date it changed.
- An announcement is not a completed sale, and a charter's expiry date is not a redelivery.
- A sailing schedule does not show who operates a ship: lines share space.
- Wikipedia and ship trackers give leads, not references.
- Look up Wikipedia pages in the data dumps, which you can and should use. See [references/sources.md](references/sources.md#wikipedia).
- Give dates only as precisely as the source does. If you infer one, such as an end date from the next period's start, say so in the report.

Registry lookups:

```bash
uv run python .claude/skills/fleet-review/scripts/registries.py uscg <IMO>...
```

```bash
uv run --with openpyxl python .claude/skills/fleet-review/scripts/registries.py mrv --dir <scratch>/mrv <IMO>...
```

```bash
uv run python .claude/skills/fleet-review/scripts/registries.py iacs <IMO>... [--name <part of a name>]
```

```bash
uv run python .claude/skills/fleet-review/scripts/registries.py dnv <IMO>...
```

The DNV lookup uses endpoints found in the register's JavaScript, not a documented API, and it waits 3 seconds per new ship. Each ship is saved in `.cache/dnv`, so a repeat is instant; `--refresh` fetches again.

```bash
uv run python .claude/skills/fleet-review/scripts/registries.py rina <IMO>...
```

The RINA lookup makes the Register Book page's own search request, not a documented API. It waits 2 seconds per new ship and saves each result in `.cache/rina`.

The IACS lookup reads the cached class register snapshot, so a ship's class and survey dates are checked without a browser. Its flag, owner and operator are not in the data, so settle those elsewhere. See [references/sources.md](references/sources.md#classification-societies).

## 4. Write the batch

Read [references/wikidata.md](references/wikidata.md) first. All new lines go in one file, `reports/next_quickstatements.txt`.

- **Flags:** one statement per period, with start and end, including earlier periods the source shows.
- **Operator or owner change:** end the old statement and add the new one. Chartered-out ships need the owner's operator statement ended, not just the charterer added.
- **Renames:** change the label in every language that shows the old name, add the official name with its start date, end the previous one, and keep every old name as an alias.
- **New items:** label, description, a class the fleet accepts, IMO, operator, flag and official name, each sourced.
- **Container capacity (TEU):** never use maximum capacity (P1083). Use carries (P3437) intermodal container (Q187956), with the TEU figure as a volume as quantity (P2234) qualifier in twenty-foot equivalent units (Q488021). `lint` rejects TEU on P1083.

## 5. Test

```bash
uv run python .claude/skills/fleet-review/scripts/fleet.py lint reports/next_quickstatements.txt
```

```bash
uv run python .claude/skills/fleet-review/scripts/fleet.py preview reports/next_quickstatements.txt
```

The preview is complete only if its last line counts the commands (`… commands on … items, … that would fail`). `verify` starts with its count. After `INCOMPLETE` or a traceback, run it again. Do not rely on the exit code when the output goes through a pipe such as `| tail`: the shell reports the pipe's last command, so a failure looks like success.

There must be no errors, no failing lines and no new problems. Read every change of current flag or operator that the preview lists, and tell the user about them.

A unit clash is a quantity line whose amount matches a value on Wikidata, but whose unit differs: 349 metres against a unitless 349, for example. Preview counts each one as an error, and verify prints it under the line it affects. Fix the unit in the batch, or in Wikidata if the batch is right.

## 6. Hand over, then verify

Send the file with a short account of what it does. When the user has run it:

```bash
uv run python .claude/skills/fleet-review/scripts/fleet.py batch <number>
```

```bash
uv run python .claude/skills/fleet-review/scripts/fleet.py verify reports/next_quickstatements.txt
```

Every line should be on Wikidata, with no doubled dates. Then copy the file to scratch and delete it, so it cannot be run twice. Offer to pull the fleets again so the CSVs catch up. The pull prints what it added, removed and changed.

## Reports

Anything for the user goes in `reports/`. Keep it short: what changed, the judgement calls, and what could not be settled. Put open questions in one file, only ones the user can answer (Equasis screenshots, duplicate merges), each with the IMO number and where to look. Delete report files once the user is done with them.

## By fleet type

| Type | What to expect |
|---|---|
| Cruise | Small and well documented. Brands and parents differ, and ships move between sister brands |
| Ferry | Frequent charters, renames and flag changes. Ships move between a company's subsidiaries, which may have separate QIDs. Wikidata types ferries inconsistently |
| Cargo | Hundreds of ships, many chartered from tonnage providers whose reports name the charterer. Work in batches of a few dozen. Ships often trade under the charterer's name, but a name alone does not prove the charter is current |

## Adding a fleet

Add a `[group.slug]` table to `vessel_fleets/fleets.toml` with `name` and `operators` (every operator item the company uses). The groups are `cargo` (also towage and offshore), `cruises`, `ferries` and `military`. Each sets the usual filter for its fleets: `require_imo` for cargo and ferries, cruise ships (`Q39804`) for cruises, watercraft for the military. A fleet whose vessels mostly lack IMO numbers sets `require_imo = false` and `classes`. The settings are explained at the top of the file. Add the fleet to the table in `README.md`.
