"""Tests for dashboard analysis tables."""

from mlb_project.analysis import (
    home_away_performance,
    monthly_performance,
    recent_games,
)
from mlb_project.transform import schedule_to_games, team_game_rows


def sample_rows(payload):
    """Build team-perspective rows from a hand-made API response."""
    return team_game_rows(schedule_to_games(payload))


def test_monthly_performance_groups_games_by_month(sample_schedule):
    """The monthly table should preserve both months and total games."""
    monthly = monthly_performance(sample_rows(sample_schedule), "Syracuse Stars")
    assert list(monthly["month"]) == ["2025-04", "2025-05"]
    assert monthly["games"].sum() == 2
    assert monthly["wins"].sum() == 2


def test_home_away_performance_has_both_locations(sample_schedule):
    """Home and away records should be reported as separate rows."""
    result = home_away_performance(sample_rows(sample_schedule), "Syracuse Stars")
    assert list(result["location"]) == ["Home", "Away"]
    assert list(result["wins"]) == [1, 1]


def test_recent_games_returns_newest_first(sample_schedule):
    """Recent results should be limited and sorted newest first."""
    result = recent_games(sample_rows(sample_schedule), "Syracuse Stars", count=1)
    assert len(result) == 1
    assert result.iloc[0]["opponent"] == "Buffalo Bats"
    assert result.iloc[0]["location"] == "Away"

