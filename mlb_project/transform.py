"""Transform nested MLB schedule JSON into analysis-ready pandas tables."""

import pandas as pd


GAME_COLUMNS = [
    "game_id",
    "game_date",
    "venue",
    "innings",
    "home_team_id",
    "home_team",
    "away_team_id",
    "away_team",
    "home_score",
    "away_score",
]


def schedule_to_games(payload: dict) -> pd.DataFrame:
    """Return one row per completed regular-season game in an MLB response."""
    records = []
    for date_group in payload.get("dates", []):
        for game in date_group.get("games", []):
            status = game.get("status", {})
            if status.get("abstractGameState") != "Final":
                continue

            teams = game.get("teams", {})
            home = teams.get("home", {})
            away = teams.get("away", {})
            if "score" not in home or "score" not in away:
                continue

            records.append(
                {
                    "game_id": game.get("gamePk"),
                    "game_date": game.get("officialDate", date_group.get("date")),
                    "venue": game.get("venue", {}).get("name", "Unknown"),
                    "innings": game.get("linescore", {}).get("currentInning"),
                    "home_team_id": home.get("team", {}).get("id"),
                    "home_team": home.get("team", {}).get("name"),
                    "away_team_id": away.get("team", {}).get("id"),
                    "away_team": away.get("team", {}).get("name"),
                    "home_score": home.get("score"),
                    "away_score": away.get("score"),
                }
            )

    games = pd.DataFrame(records, columns=GAME_COLUMNS)
    if games.empty:
        return games

    games["game_date"] = pd.to_datetime(games["game_date"])
    numeric = [
        "game_id",
        "innings",
        "home_team_id",
        "away_team_id",
        "home_score",
        "away_score",
    ]
    games[numeric] = games[numeric].apply(pd.to_numeric, errors="coerce")
    games = games.dropna(
        subset=["game_id", "home_team", "away_team", "home_score", "away_score"]
    )
    games = games.loc[games["home_score"] != games["away_score"]].copy()
    games["run_margin"] = (games["home_score"] - games["away_score"]).abs()
    games["total_runs"] = games["home_score"] + games["away_score"]
    games["close_game"] = games["run_margin"] <= 2
    return games.sort_values(["game_date", "game_id"]).reset_index(drop=True)


def team_game_rows(games: pd.DataFrame) -> pd.DataFrame:
    """Reshape games into two rows per game, one from each team's perspective."""
    if games.empty:
        return pd.DataFrame(
            columns=[
                "game_id",
                "game_date",
                "month",
                "team_id",
                "team",
                "opponent_id",
                "opponent",
                "is_home",
                "runs_for",
                "runs_against",
                "won",
                "outcome",
                "run_differential",
                "close_game",
                "won_close_game",
            ]
        )

    home = games[
        [
            "game_id",
            "game_date",
            "home_team_id",
            "home_team",
            "away_team_id",
            "away_team",
            "home_score",
            "away_score",
            "close_game",
        ]
    ].rename(
        columns={
            "home_team_id": "team_id",
            "home_team": "team",
            "away_team_id": "opponent_id",
            "away_team": "opponent",
            "home_score": "runs_for",
            "away_score": "runs_against",
        }
    )
    home["is_home"] = True

    away = games[
        [
            "game_id",
            "game_date",
            "away_team_id",
            "away_team",
            "home_team_id",
            "home_team",
            "away_score",
            "home_score",
            "close_game",
        ]
    ].rename(
        columns={
            "away_team_id": "team_id",
            "away_team": "team",
            "home_team_id": "opponent_id",
            "home_team": "opponent",
            "away_score": "runs_for",
            "home_score": "runs_against",
        }
    )
    away["is_home"] = False

    rows = pd.concat([home, away], ignore_index=True)
    rows["month"] = rows["game_date"].dt.strftime("%Y-%m")
    rows["won"] = rows["runs_for"] > rows["runs_against"]
    rows["outcome"] = rows["won"].map({True: "W", False: "L"})
    rows["run_differential"] = rows["runs_for"] - rows["runs_against"]
    rows["won_close_game"] = rows["won"] & rows["close_game"]
    columns = [
        "game_id",
        "game_date",
        "month",
        "team_id",
        "team",
        "opponent_id",
        "opponent",
        "is_home",
        "runs_for",
        "runs_against",
        "won",
        "outcome",
        "run_differential",
        "close_game",
        "won_close_game",
    ]
    return rows.sort_values(["team", "game_date", "game_id"])[columns].reset_index(
        drop=True
    )


def team_summary(team_games: pd.DataFrame) -> pd.DataFrame:
    """Aggregate team-perspective game rows into season-level team statistics."""
    if team_games.empty:
        return pd.DataFrame()

    frame = team_games.assign(
        home_game=team_games["is_home"].astype(int),
        away_game=(~team_games["is_home"]).astype(int),
        home_win=(team_games["is_home"] & team_games["won"]).astype(int),
        away_win=(~team_games["is_home"] & team_games["won"]).astype(int),
    )
    summary = (
        frame.groupby(["team_id", "team"], as_index=False)
        .agg(
            games=("game_id", "count"),
            wins=("won", "sum"),
            runs_for=("runs_for", "sum"),
            runs_against=("runs_against", "sum"),
            run_differential=("run_differential", "sum"),
            home_games=("home_game", "sum"),
            home_wins=("home_win", "sum"),
            away_games=("away_game", "sum"),
            away_wins=("away_win", "sum"),
            close_games=("close_game", "sum"),
            close_wins=("won_close_game", "sum"),
        )
    )
    summary["losses"] = summary["games"] - summary["wins"]
    summary["win_pct"] = (summary["wins"] / summary["games"]).round(3)
    summary["home_win_pct"] = (
        summary["home_wins"] / summary["home_games"]
    ).round(3)
    summary["away_win_pct"] = (
        summary["away_wins"] / summary["away_games"]
    ).round(3)
    summary["close_win_pct"] = (
        summary["close_wins"] / summary["close_games"]
    ).round(3)
    summary["runs_per_game"] = (summary["runs_for"] / summary["games"]).round(2)
    columns = [
        "team_id",
        "team",
        "games",
        "wins",
        "losses",
        "win_pct",
        "runs_for",
        "runs_against",
        "runs_per_game",
        "run_differential",
        "home_games",
        "home_wins",
        "home_win_pct",
        "away_games",
        "away_wins",
        "away_win_pct",
        "close_games",
        "close_wins",
        "close_win_pct",
    ]
    return summary.sort_values(
        ["win_pct", "run_differential"], ascending=False
    )[columns].reset_index(drop=True)

