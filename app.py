"""Streamlit dashboard for exploring MLB team performance."""

import streamlit as st

from mlb_project.analysis import recent_games
from mlb_project.charts import (
    home_away_chart,
    monthly_chart,
    run_differential_chart,
    scoring_distribution_chart,
    standings_chart,
)
from mlb_project.config import AVAILABLE_SEASONS, DEFAULT_SEASON
from mlb_project.pipeline import load_project_data

st.set_page_config(page_title="MLB Team Performance Explorer", layout="wide")
st.title("⚾ MLB Team Performance Explorer")
st.caption(
    "Compare records, scoring, home and away performance, and monthly trends "
    "from completed MLB regular-season games."
)


@st.cache_data(show_spinner="Loading MLB season data...")
def get_data(season: int) -> dict:
    """Load and cache the processed tables for the selected season."""
    return load_project_data(season)


season = st.sidebar.selectbox(
    "Season",
    AVAILABLE_SEASONS,
    index=AVAILABLE_SEASONS.index(DEFAULT_SEASON),
)

try:
    data = get_data(season)
except Exception as exc:
    st.error(f"The season data could not be loaded: {exc}")
    st.stop()

games = data["games"]
team_games = data["team_games"]
summary = data["summary"]
teams = sorted(summary["team"].tolist())

overview, team_tab, trends, data_tab = st.tabs(
    ["League overview", "Team explorer", "Monthly trends", "Data and methods"]
)

with overview:
    home_wins = int(
        team_games.loc[team_games["is_home"].astype(bool), "won"].astype(bool).sum()
    )
    close_games = int(games["close_game"].astype(bool).sum())
    columns = st.columns(4)
    columns[0].metric("Completed games", f"{len(games):,}")
    columns[1].metric("Average runs per game", f"{games['total_runs'].mean():.2f}")
    columns[2].metric("Home win rate", f"{home_wins / len(games):.1%}")
    columns[3].metric("Games decided by 1–2 runs", f"{close_games:,}")

    st.plotly_chart(standings_chart(summary), width="stretch")
    st.plotly_chart(run_differential_chart(summary), width="stretch")
    st.info(
        "Teams farther to the right in the second chart scored more runs than they "
        "allowed. The upward pattern shows why run differential is useful when "
        "explaining team success, while outliers show that it is not the whole story."
    )

with team_tab:
    team = st.selectbox("Choose a team", teams, key="team_explorer")
    record = summary.loc[summary["team"] == team].iloc[0]
    columns = st.columns(5)
    columns[0].metric("Record", f"{record['wins']}-{record['losses']}")
    columns[1].metric("Win percentage", f"{record['win_pct']:.3f}")
    columns[2].metric("Run differential", f"{record['run_differential']:+.0f}")
    columns[3].metric("Runs per game", f"{record['runs_per_game']:.2f}")
    close_losses = record["close_games"] - record["close_wins"]
    columns[4].metric(
        "Close-game record", f"{record['close_wins']}-{close_losses}"
    )

    left, right = st.columns(2)
    with left:
        st.plotly_chart(home_away_chart(team_games, team), width="stretch")
    with right:
        st.plotly_chart(
            scoring_distribution_chart(team_games, team), width="stretch"
        )

    st.subheader("Most recent games")
    st.dataframe(recent_games(team_games, team), hide_index=True, width="stretch")

with trends:
    team = st.selectbox("Choose a team", teams, key="monthly_team")
    st.plotly_chart(monthly_chart(team_games, team), width="stretch")
    st.caption(
        "Monthly totals make hot and cold stretches visible, but each month contains "
        "a different number of games, so the season totals still need context."
    )

with data_tab:
    st.subheader("How the pipeline works")
    st.markdown(
        """
        1. **Extract:** request one regular season from the public MLB Stats API and
           cache the nested JSON response.
        2. **Transform:** keep completed games, clean dates and scores, then reshape
           every game into one row from each team's perspective.
        3. **Load:** save game, team-game, and team-summary CSV files for reuse.
        4. **Visualize:** load those processed files into this Streamlit dashboard and
           build interactive Plotly charts.
        """
    )
    st.subheader("Season summary data")
    st.dataframe(summary, hide_index=True, width="stretch")

