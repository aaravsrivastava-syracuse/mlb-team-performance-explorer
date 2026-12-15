"""Tests that each chart builder returns the intended Plotly figure."""

from mlb_project.charts import (
    home_away_chart,
    monthly_chart,
    run_differential_chart,
    scoring_distribution_chart,
    standings_chart,
)
from mlb_project.transform import schedule_to_games, team_game_rows, team_summary


def chart_data(payload):
    """Return team-game and summary tables for chart tests."""
    rows = team_game_rows(schedule_to_games(payload))
    return rows, team_summary(rows)


def test_league_charts_include_every_team(sample_schedule):
    """League charts should contain the teams in the summary table."""
    _, summary = chart_data(sample_schedule)
    standings = standings_chart(summary)
    scatter = run_differential_chart(summary)
    assert len(standings.data[0].y) == len(summary)
    assert len(scatter.data[0].x) == len(summary)


def test_team_charts_return_expected_trace_types(sample_schedule):
    """Team chart builders should make line, bar, and box traces."""
    rows, _ = chart_data(sample_schedule)
    line = monthly_chart(rows, "Syracuse Stars")
    bars = home_away_chart(rows, "Syracuse Stars")
    boxes = scoring_distribution_chart(rows, "Syracuse Stars")
    assert {trace.type for trace in line.data} == {"scatter"}
    assert {trace.type for trace in bars.data} == {"bar"}
    assert {trace.type for trace in boxes.data} == {"box"}

