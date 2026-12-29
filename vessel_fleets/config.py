"""The fleets, read from fleets.toml."""

import tomllib
from dataclasses import dataclass, fields
from pathlib import Path

FLEETS_FILE = Path(__file__).with_name("fleets.toml")


@dataclass(frozen=True)
class Fleet:
    """One fleet. fleets.toml explains the settings."""

    slug: str
    group: str
    name: str
    operators: tuple[str, ...]
    classes: tuple[str, ...] = ()
    require_imo: bool = False
    exclude_operators: tuple[str, ...] = ()
    exclude_classes: tuple[str, ...] = ()
    exclude_ships: tuple[str, ...] = ()
    exclude_name: str | None = None
    exclude_decommissioned: bool = False


def load_fleets(path=FLEETS_FILE):
    """Every fleet by slug, in file order."""
    with open(path, "rb") as handle:
        groups = tomllib.load(handle)
    known = {field.name for field in fields(Fleet)} - {"slug", "group"}
    fleets = {}
    for group, table in groups.items():
        defaults = {k: v for k, v in table.items() if not isinstance(v, dict)}
        for slug, own in table.items():
            if not isinstance(own, dict):
                continue
            settings = {**defaults, **own}
            if unknown := settings.keys() - known:
                raise ValueError(f"{slug}: unknown settings {sorted(unknown)}")
            if slug in fleets:
                raise ValueError(f"{slug} is listed twice")
            fleets[slug] = Fleet(slug, group, **{
                k: tuple(v) if isinstance(v, list) else v for k, v in settings.items()
            })
    return fleets
