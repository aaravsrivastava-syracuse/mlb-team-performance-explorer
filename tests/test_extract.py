"""Tests for API extraction and cache behavior."""

import json

import pytest

from mlb_project.extract import cache_path_for, fetch_schedule


def test_cache_path_uses_season(tmp_path):
    """Each season should have its own raw cache file."""
    assert cache_path_for(2025, tmp_path).name == "mlb_schedule_2025.json"


def test_fetch_schedule_reads_cache_without_network(tmp_path, sample_schedule):
    """A saved response should make the extractor reproducible offline."""
    path = cache_path_for(2025, tmp_path)
    path.write_text(json.dumps(sample_schedule), encoding="utf-8")
    assert fetch_schedule(2025, cache_dir=tmp_path) == sample_schedule


@pytest.mark.parametrize("season", [1899, 2200, "2025"])
def test_fetch_schedule_rejects_invalid_season(season, tmp_path):
    """Invalid years should fail before an HTTP request is attempted."""
    with pytest.raises(ValueError, match="four-digit year"):
        fetch_schedule(season, cache_dir=tmp_path)

