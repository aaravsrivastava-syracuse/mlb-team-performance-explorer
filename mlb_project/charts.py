"""Interactive Plotly chart builders for the MLB dashboard."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from .analysis import home_away_performance, monthly_performance


def standings_chart(summary: pd.DataFrame) -> go.Figure:
    """Build a horizontal win-percentage ranking for every team."""
    ordered = summary.sort_values("win_pct")
    fig = px.bar(
        ordered,
        x="win_pct",
        y="team",
        orientation="h",
        color="run_differential",
        color_continuous_scale="RdYlGn",
        hover_data=["wins", "losses", "run_differential"],
        title="MLB team win percentage",
        labels={"win_pct": "Win percentage", "team": "Team"},
    )
    fig.update_layout(height=760, coloraxis_colorbar_title="Run diff.")
    fig.update_xaxes(tickformat=".3f")
    return fig


def run_differential_chart(summary: pd.DataFrame) -> go.Figure:
    """Compare each team's run differential with its win percentage."""
    fig = px.scatter(
        summary,
        x="run_differential",
        y="win_pct",
        text="team",
        size="wins",
        color="win_pct",
        color_continuous_scale="Blues",
        hover_data=["wins", "losses", "runs_for", "runs_against"],
        title="Run differential and winning",
        labels={
            "run_differential": "Season run differential",
            "win_pct": "Win percentage",
        },
    )
    fig.update_traces(textposition="top center", textfont_size=9)
    fig.update_yaxes(tickformat=".3f")
    return fig


def monthly_chart(team_games: pd.DataFrame, team: str) -> go.Figure:
    """Build a line chart of one team's monthly wins and losses."""
    monthly = monthly_performance(team_games, team)
    long = monthly.melt(
        id_vars="month",
        value_vars=["wins", "losses"],
        var_name="result",
        value_name="count",
    )
    return px.line(
        long,
        x="month",
        y="count",
        color="result",
        markers=True,
        title=f"{team}: wins and losses by month",
        color_discrete_map={"wins": "#1f77b4", "losses": "#d62728"},
        labels={"month": "Month", "count": "Games", "result": "Result"},
    )


def home_away_chart(team_games: pd.DataFrame, team: str) -> go.Figure:
    """Build a grouped bar chart comparing a team's home and away record."""
    locations = home_away_performance(team_games, team)
    long = locations.melt(
        id_vars="location",
        value_vars=["wins", "losses"],
        var_name="result",
        value_name="count",
    )
    return px.bar(
        long,
        x="location",
        y="count",
        color="result",
        barmode="group",
        title=f"{team}: home and away record",
        color_discrete_map={"wins": "#1f77b4", "losses": "#d62728"},
        labels={"location": "Location", "count": "Games", "result": "Result"},
    )


def scoring_distribution_chart(team_games: pd.DataFrame, team: str) -> go.Figure:
    """Show the distribution of runs scored and allowed by one team."""
    selected = team_games.loc[team_games["team"] == team]
    long = selected.melt(
        id_vars="game_id",
        value_vars=["runs_for", "runs_against"],
        var_name="measure",
        value_name="runs",
    )
    long["measure"] = long["measure"].map(
        {"runs_for": "Runs scored", "runs_against": "Runs allowed"}
    )
    return px.box(
        long,
        x="measure",
        y="runs",
        color="measure",
        points="outliers",
        title=f"{team}: scoring distribution",
        labels={"measure": "", "runs": "Runs per game"},
    )

