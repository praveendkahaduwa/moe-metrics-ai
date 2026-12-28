"""Load the business rules and apply the simple ones."""

from pathlib import Path

import yaml


def load_config(path: Path) -> dict:
    """Read a YAML config file and return its rules."""
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")
    rules = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not rules:
        raise ValueError(f"Config file is empty: {path}")
    return rules


def is_km_in_range(km: float, rules: dict) -> bool:
    """Return True if a trip's km is inside the allowed limits."""
    return rules["min_km"] <= km <= rules["max_km"]


def bus_size(seats: int, rules: dict) -> str:
    """Return 'S', 'M' or 'L' for a bus."""

    
    if seats <= rules["small_max_seats"]:
        return "S"
    elif seats <= rules["medium_max_seats"]:
        return "M"
    else:
        return "L"
    