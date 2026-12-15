# MLB Team Performance Explorer

For this project I wanted to make something around sports because that is something I
am actually interested in, so I decided to create an MLB team performance dashboard.
The project gets completed regular season games from the MLB Stats API and cleans the
JSON data with pandas before saving it into CSV files. The Streamlit dashboard lets a
user compare team records, run differential, home and away results, close games,
monthly trends, and recent games with interactive Plotly charts. The main question I
wanted to answer was: **How much do run differential, home and away performance, and
monthly results help explain a team's season record?**

## Features

- Gets MLB regular season schedules with `requests` and saves the raw JSON in a cache.
- Keeps the completed games and checks the dates, team names, and scores.
- Uses `pandas.concat` to turn each game into one row for each team's point of view.
- Calculates wins, losses, win percentage, run differential, scoring averages, home
  and away records, and close-game records.
- Saves processed CSV files so the dashboard does not need to call the API every time.
- Uses Plotly for the rankings, scatter plots, line charts, bar charts, and box plots.
- Has 18 automated tests for the pipeline, transformations, charts, and dashboard.

## Data source

The project uses the public JSON feed behind MLB.com:

- MLB Stats API schedule endpoint: `https://statsapi.mlb.com/api/v1/schedule`
- Community documentation:
  [MLB-StatsAPI schedule function](https://github.com/toddrob99/MLB-StatsAPI/wiki/Function%3A-schedule/46b528359237cacb4e5eedf7e5626df54becdf33)

The API does not need an API key. One thing that could become a problem is that it is
not a fully documented developer product, so the response could possibly change later.
I added validation and error handling so the program gives a useful error if the data
does not have the fields the project expects.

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

## How the pipeline works

1. **Extract:** `fetch_schedule()` sends the GET request, checks the response, makes
   sure the JSON has the expected structure, and saves a cache for that season.
2. **Transform:** `schedule_to_games()` keeps final games and cleans the nested team and
   score data. `team_game_rows()` uses `concat` so each game can be looked at from both
   teams' perspectives. `team_summary()` uses `groupby` to calculate the season totals.
3. **Load:** `run_pipeline()` saves three processed CSV files. The dashboard can load
   these files instead of downloading everything again on each Streamlit rerun.
4. **Visualize:** Streamlit provides the season and team choices, while Plotly is used
   for the interactive charts and hover information.

## Interpretation and limitations

The biggest thing I noticed was that run differential usually moves with win percentage
because teams that score more than they allow are normally going to win more games. The
home and away records and monthly results give more context because they show where or
when a team did better. This still does not mean run differential causes the record,
and the project does not include injuries, roster changes, strength of schedule,
weather, ballpark differences, or playoff games. I also chose to call a game close when
the final difference was one or two runs, but another person could choose a different
cutoff. If I continued the project I would add player data, opponent strength, and more
seasons before trying to make predictions.

## AI use statement

I used OpenAI Codex a lot for coding help during this project. It helped me decide how
to organize the folders, make first versions of many of the functions and tests, build
parts of the Streamlit dashboard, and figure out errors when the code did not run. The
AI output was not always correct though. One chart used
`DataFrame.melt(..., value_name="games")` even though the table already had a column
named `games`, so pandas stopped the dashboard with an error. The column had to be
changed to `count`, and then the dashboard and all of the tests were run again. Codex
also helped with the README and the testing process, but I still need to review the
project and make sure I can explain how the API request, pandas transformations, saved
CSV files, tests, and dashboard work before I present it.

