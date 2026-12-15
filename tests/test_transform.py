"""Tests for the pandas transformations behind the dashboard."""

import pandas as pd

from mlb_project.transform import schedule_to_games, team_game_rows, team_summary


def test_schedule_to_games_keeps_only_final_games(sample_schedule):
    """Scheduled games should not appear as completed results."""
    games = schedule_to_games(sample_schedule)
    assert list(games["game_id"]) == [101, 103]
    assert pd.api.types.is_datetime64_any_dtype(games["game_date"])


def test_schedule_to_games_calculates_game_features(sample_schedule):
    """Run margin, total runs, and close-game status should be correct."""
    games = schedule_to_games(sample_schedule).set_index("game_id")
    assert games.loc[101, "run_margin"] == 2
    assert games.loc[101, "total_runs"] == 8
    assert bool(games.loc[101, "close_game"])


def test_team_game_rows_creates_two_perspectives(sample_schedule):
    """Every game should create one row for each team."""
    games = schedule_to_games(sample_schedule)
    rows = team_game_rows(games)
    assert len(rows) == 2 * len(games)
    first = rows.loc[(rows["game_id"] == 101) & (rows["team_id"] == 1)].iloc[0]
    assert first["runs_for"] == 5
    assert first["runs_against"] == 3
    assert first["outcome"] == "W"
    assert bool(first["is_home"])


def test_team_game_rows_does_not_modify_games(sample_schedule):
    """The reshape should leave its input DataFrame unchanged."""
    games = schedule_to_games(sample_schedule)
    before = games.copy(deep=True)
    team_game_rows(games)
    pd.testing.assert_frame_equal(games, before)


def test_team_summary_calculates_records(sample_schedule):
    """Season totals should agree with the hand-made game results."""
    rows = team_game_rows(schedule_to_games(sample_schedule))
    summary = team_summary(rows).set_index("team")
    stars = summary.loc["Syracuse Stars"]
    assert (stars["games"], stars["wins"], stars["losses"]) == (2, 2, 0)
    assert stars["win_pct"] == 1.0
    assert stars["run_differential"] == 3
    assert stars["home_wins"] == 1 and stars["away_wins"] == 1


def test_team_summary_ranks_best_record_first(sample_schedule):
    """The strongest record should be the first dashboard row."""
    rows = team_game_rows(schedule_to_games(sample_schedule))
    summary = team_summary(rows)
    assert summary.iloc[0]["team"] == "Syracuse Stars"

