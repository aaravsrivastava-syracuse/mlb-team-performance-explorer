"""Run the extract-transform-save pipeline and load its processed outputs."""

from pathlib import Path

import pandas as pd

from .config import PROCESSED_DIR
from .extract import fetch_schedule
from .transform import schedule_to_games, team_game_rows, team_summary


def processed_paths(
    season: int, processed_dir: Path = PROCESSED_DIR
) -> dict[str, Path]:
    """Return the three processed output paths for a season."""
    base = Path(processed_dir)
    return {
        "games": base / f"games_{season}.csv",
        "team_games": base / f"team_games_{season}.csv",
        "summary": base / f"team_summary_{season}.csv",
    }


def run_pipeline(
    season: int,
    refresh: bool = False,
    processed_dir: Path = PROCESSED_DIR,
) -> dict[str, pd.DataFrame]:
    """Fetch, transform, save, and return all analysis tables for one season."""
    payload = fetch_schedule(season, refresh=refresh)
    games = schedule_to_games(payload)
    if games.empty:
        raise ValueError(f"No completed regular-season MLB games found for {season}")

    team_games = team_game_rows(games)
    summary = team_summary(team_games)
    outputs = {"games": games, "team_games": team_games, "summary": summary}
    paths = processed_paths(season, processed_dir)
    Path(processed_dir).mkdir(parents=True, exist_ok=True)
    for name, frame in outputs.items():
        frame.to_csv(paths[name], index=False)
    return outputs


def load_project_data(
    season: int, processed_dir: Path = PROCESSED_DIR
) -> dict[str, pd.DataFrame]:
    """Load processed tables, running the pipeline first when outputs are missing."""
    paths = processed_paths(season, processed_dir)
    if not all(path.exists() for path in paths.values()):
        return run_pipeline(season, processed_dir=processed_dir)

    games = pd.read_csv(paths["games"], parse_dates=["game_date"])
    team_games = pd.read_csv(paths["team_games"], parse_dates=["game_date"])
    summary = pd.read_csv(paths["summary"])
    boolean_columns = ["is_home", "won", "close_game", "won_close_game"]
    for column in boolean_columns:
        team_games[column] = team_games[column].astype(bool)
    return {"games": games, "team_games": team_games, "summary": summary}

