"""Small analysis tables used by the Streamlit dashboard and charts."""

import pandas as pd


def monthly_performance(team_games: pd.DataFrame, team: str) -> pd.DataFrame:
    """Summarize a team's games, wins, scoring, and win rate by month."""
    selected = team_games.loc[team_games["team"] == team]
    monthly = (
        selected.groupby("month", as_index=False)
        .agg(
            games=("game_id", "count"),
            wins=("won", "sum"),
            runs_for=("runs_for", "sum"),
            runs_against=("runs_against", "sum"),
            run_differential=("run_differential", "sum"),
        )
        .sort_values("month")
    )
    monthly["losses"] = monthly["games"] - monthly["wins"]
    monthly["win_pct"] = (monthly["wins"] / monthly["games"]).round(3)
    return monthly


def home_away_performance(team_games: pd.DataFrame, team: str) -> pd.DataFrame:
    """Compare a team's home and away records and scoring."""
    selected = team_games.loc[team_games["team"] == team].assign(
        location=lambda frame: frame["is_home"].map({True: "Home", False: "Away"})
    )
    result = (
        selected.groupby("location", as_index=False)
        .agg(
            games=("game_id", "count"),
            wins=("won", "sum"),
            runs_for=("runs_for", "sum"),
            runs_against=("runs_against", "sum"),
        )
        .set_index("location")
        .reindex(["Home", "Away"])
        .reset_index()
    )
    result["losses"] = result["games"] - result["wins"]
    result["win_pct"] = (result["wins"] / result["games"]).round(3)
    return result


def recent_games(team_games: pd.DataFrame, team: str, count: int = 10) -> pd.DataFrame:
    """Return a team's most recent games, newest first, for dashboard display."""
    columns = [
        "game_date",
        "opponent",
        "is_home",
        "outcome",
        "runs_for",
        "runs_against",
    ]
    selected = team_games.loc[team_games["team"] == team].nlargest(count, "game_date")
    result = selected[columns].copy()
    result["location"] = result["is_home"].map({True: "Home", False: "Away"})
    return result.drop(columns="is_home")

