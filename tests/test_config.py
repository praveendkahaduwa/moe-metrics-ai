"""Check that the rules in config/metrics.yaml are applied correctly."""

from pathlib import Path

from src.config import bus_size, is_km_in_range, load_config

RULES = load_config(Path(__file__).parent.parent / "config" / "metrics.yaml")


def test_km_limits():
    km_rules = RULES["trip_cleaning"]
    assert is_km_in_range(1, km_rules)
    assert is_km_in_range(200, km_rules)
    assert not is_km_in_range(0.9, km_rules)
    assert not is_km_in_range(200.1, km_rules)


def test_bus_size_limits():
    size_rules = RULES["bus_size"]
    assert bus_size(23, size_rules) == "S"
    assert bus_size(24, size_rules) == "M"
    assert bus_size(37, size_rules) == "M"
    assert bus_size(38, size_rules) == "L"
