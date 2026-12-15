# Video Talking-Point Guide

Use this as a checklist, not a script. The reflection must be on camera and in your own
words. Practice until you can explain the ideas without reading sentences from this
file.

## Video 1 — Overview and demo (3:00 maximum)

### 0:00–0:30 — Problem and audience

- Name the MLB Team Performance Explorer.
- Say it is for baseball fans who want to compare teams.
- State the main question: how run differential, location, and monthly performance
  relate to winning.

### 0:30–0:55 — Data and pipeline

- Show the MLB schedule endpoint in `extract.py`.
- Explain that the project downloads regular-season JSON, caches it, cleans it with
  pandas, and saves processed CSV files.

### 0:55–2:35 — Run and demonstrate

- Run `python run_pipeline.py --season 2025` in the terminal.
- Run `streamlit run app.py` or open the already-running dashboard.
- Show the league ranking and run-differential scatter plot.
- Pick one team and show its record, home/away chart, scoring distribution, and recent
  games.
- Show the monthly trend and state one observation from the chart.

### 2:35–3:00 — Meaning

- Explain that run differential is strongly related to winning but does not fully
  explain every team's record.
- Mention that splits add context and that the dashboard is descriptive, not a
  prediction system.

## Video 2 — Reflection (7:00 maximum, on camera)

### 0:00–1:00 — Approach

- Why baseball was chosen and why the public MLB feed fit the question.
- Why the project caches raw JSON and saves processed CSV files.
- Mention that a team-perspective table was more useful than only one row per game.

### 1:00–4:30 — Three meaningful code sections

1. `fetch_schedule()` in `extract.py`
   - Parameterized API request, timeout, HTTP error handling, validation, and cache.
   - Connect this to the APIs unit and reproducibility.
2. `team_game_rows()` and `team_summary()` in `transform.py`
   - Nested JSON becomes a DataFrame.
   - Home and away frames are renamed and combined with `concat`.
   - `groupby` and named aggregations calculate records and scoring.
   - Explain why `concat` is appropriate instead of `merge` here.
3. `app.py` plus a function from `charts.py`
   - Streamlit widgets select a season or team.
   - Cached data avoids repeated API calls on reruns.
   - Plotly provides interactive hover information and multiple chart types.

### 4:30–5:15 — Evolution

- Show the Git commit history.
- Explain the structure commit, pipeline commit, dashboard commit, and documentation
  commit.
- Mention changing from only game rows to team-perspective rows.

### 5:15–5:55 — AI use and correction

- State honestly that Codex helped plan, generate, test, debug, and document the work.
- Show the chart code or test related to the `pandas.melt` problem.
- Explain that the generated code tried to create a column named `games` when one
  already existed, the AppTest caught it, and it was changed to `count`.

### 5:55–7:00 — Gap analysis

- API response structure could change.
- One season cannot establish a permanent trend.
- The analysis omits injuries, player changes, strength of schedule, weather, and
  ballpark differences.
- Improvement order: harden API validation, add opponent/player context, add multiple
  seasons, then improve storage and interface features.

