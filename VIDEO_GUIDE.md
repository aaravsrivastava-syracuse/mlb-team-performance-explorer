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

#### Part 1 — API extraction and caching (about 60 seconds)

Show `fetch_schedule()` in `extract.py`.

- **What it does:** The function takes a season, checks for saved JSON, and either
  reads the cache or sends a GET request to the MLB Stats API. The request includes
  the sport, season, regular-season game type, and linescore information.
- **Why it was made this way:** The cache stops the program from downloading the same
  season on every run. The timeout, `raise_for_status()`, and response validation make
  failed or unexpected API responses easier to identify.
- **Course concepts:** API requests, HTTP GET parameters, JSON, error handling,
  caching, and reproducibility.

Explain in your own words: "This function extracts the MLB data. It checks whether the
season has already been saved before calling the API again. I used a timeout and HTTP
error handling so the program does not silently continue when the request fails. The
cache also makes the pipeline faster and more reproducible."

#### Part 2 — Pandas transformation and concat (about 90 seconds)

Show `team_game_rows()` and `team_summary()` in `transform.py`. Point out the creation
of the home and away DataFrames and the `pd.concat()` line.

- **What it does:** The function changes one row per game into two rows per game, with
  one row from each team's perspective. It renames the home and away fields into the
  same columns, including team, opponent, runs for, and runs against. `team_summary()`
  then calculates records and scoring statistics.
- **Why it was made this way:** Team-level analysis is much easier when every team has
  its own row for every game. `concat` stacks two tables containing the same type of
  rows. A `merge` would combine columns by matching a shared key, which is not what is
  needed here.
- **Course concepts:** pandas DataFrames, cleaning and renaming, `concat` versus
  `merge`, reshaping, calculated Boolean columns, `groupby`, and named aggregations.

Explain in your own words: "The API starts with one row for each game, but I needed to
analyze each team separately. I created a home table and an away table, renamed their
columns so they matched, and stacked them with concat. I used concat instead of merge
because I wanted to add rows instead of joining extra columns. The groupby summary can
then calculate wins, losses, run differential, and home or away records."

#### Part 3 — Streamlit caching and Plotly (about 75 seconds)

Show `app.py`, including `@st.cache_data`, a selectbox, the tabs, and a
`st.plotly_chart()` call. Then show `run_differential_chart()` or `monthly_chart()` in
`charts.py`.

- **What it does:** Streamlit creates the page, metrics, season and team selections,
  and tabs. Plotly creates the interactive charts and hover information.
- **Why it was made this way:** `st.cache_data` keeps Streamlit from loading the same
  processed files again after every widget change. Keeping charts in `charts.py` keeps
  the interface shorter and separates the display from the data pipeline.
- **Course concepts:** Streamlit widgets and reruns, Streamlit caching, modules,
  separation of responsibilities, Plotly visualizations, and interactive hover data.

Explain in your own words: "This is the user interface for the project. The widgets
allow someone to choose a season or team, and the tabs organize the different parts of
the analysis. Streamlit reruns the page when a widget changes, so I used cache data to
avoid loading everything again. Plotly was useful because a user can hover over the
charts and see the actual team statistics."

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
