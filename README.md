# MLB Team Performance Explorer

The MLB Team Performance Explorer is a reproducible Python data pipeline and
Streamlit dashboard that helps baseball fans compare teams and investigate which
factors are connected to winning. It downloads completed regular-season games from
the public MLB Stats API, cleans and reshapes the nested JSON with pandas, saves
analysis-ready CSV files, and presents team records, run differential, scoring,
home/away splits, close-game results, monthly trends, and recent games through
interactive Plotly charts. The main analytical question is: **How well do run
differential, home/away performance, and month-to-month results explain a team's
season record?**

## Features

- Downloads MLB regular-season schedules with `requests` and caches the raw JSON.
- Keeps completed games and validates dates, teams, and scores.
- Reshapes each game into two team-perspective rows with `pandas.concat`.
- Calculates wins, losses, win percentage, run differential, scoring averages,
  home/away splits, and close-game records.
- Saves game, team-game, and team-summary CSV files for downstream use.
- Displays interactive Plotly rankings, scatter plots, line charts, bars, and boxes.
- Includes 18 automated tests covering extraction, transformation, aggregation,
  charts, pipeline output, and Streamlit startup.

## Data source

The project uses the public JSON feed behind MLB.com:

- MLB Stats API schedule endpoint: `https://statsapi.mlb.com/api/v1/schedule`
- Community documentation:
  [MLB-StatsAPI schedule function](https://github.com/toddrob99/MLB-StatsAPI/wiki/Function%3A-schedule/46b528359237cacb4e5eedf7e5626df54becdf33)

No API key or secret is required. The API is publicly accessible but not supported as
a formally documented public developer product, so its response structure could
change. The extractor validates the response and reports a clear error if expected
fields are missing.

## Project structure

```text
app.py                         Streamlit dashboard
run_pipeline.py                Command-line pipeline entry point
mlb_project/
  config.py                    Paths, seasons, and API URL
  extract.py                   HTTP request, validation, and JSON cache
  transform.py                 Game cleaning, reshape, and season summary
  analysis.py                  Monthly, location, and recent-game tables
  charts.py                    Plotly chart builders
data/
  cache/                       Raw API JSON (ignored by Git)
  processed/                   Reusable processed CSV outputs
tests/                         Hand-checkable unit and integration tests
DEVELOPMENT_NOTES.md           How the project evolved and known limitations
VIDEO_GUIDE.md                 Talking-point checklist for both required videos
```

## Install and run

Python 3.11 or newer is recommended.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Build or rebuild the processed 2025 season files:

```powershell
python run_pipeline.py --season 2025
```

Use `--refresh` to ignore the saved raw response and download the season again:

```powershell
python run_pipeline.py --season 2025 --refresh
```

Start the dashboard:

```powershell
streamlit run app.py
```

Run the automated tests and style check:

```powershell
python -m pytest -q
python -m ruff check .
```

## Pipeline design

1. **Extract:** `fetch_schedule()` sends a parameterized GET request, checks the HTTP
   response, validates the JSON shape, and writes a season-specific cache file.
2. **Transform:** `schedule_to_games()` filters to final games and normalizes nested
   team and score fields. `team_game_rows()` uses `concat` to represent each game from
   both teams' perspectives. `team_summary()` uses `groupby` and named aggregations.
3. **Load:** `run_pipeline()` saves three processed CSV files. The dashboard reads
   those files instead of repeating the API request on every Streamlit rerun.
4. **Visualize:** Streamlit provides season and team widgets while Plotly supplies
   hover details, filtering context, and interactive charts.

## Interpretation and limitations

Run differential generally moves with win percentage because teams that consistently
outscore their opponents tend to win more games. Home/away and monthly splits add
context by showing where and when performance changed. However, these relationships do
not prove causation. The project does not account for player injuries, roster changes,
strength of schedule, weather, ballpark effects, or playoff games. Close games are
defined as a final margin of one or two runs, which is useful but still an analytical
choice. A future version should add player-level data, opponent strength, and multiple
seasons before making predictive claims.

## AI use statement

OpenAI Codex was used to help choose the project topic, organize the repository, draft
the first versions of the Python functions and tests, debug failures, and improve this
documentation. Its output was not accepted without checks. One generated chart
transformation used `DataFrame.melt(..., value_name="games")` even though the source
table already contained a `games` column. Pandas rejected that collision during the
automated dashboard test. The value column was renamed to `count`, the dashboard was
rerun, and the full test suite was used to confirm the correction. Before submission,
the student should run the project, review the code, and be prepared to explain the
design decisions and limitations in their own words.

