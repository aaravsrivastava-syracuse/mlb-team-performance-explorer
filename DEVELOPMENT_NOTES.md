# Development Notes

## How the project evolved

### 1. Repository structure

The first commit created only the package, data folders, dependencies, and a short
README. This made the project structure visible before the implementation existed.

### 2. Extract, transform, and load pipeline

The second stage added a cached API extractor and pandas transformations. An early
design represented one row per game, which was useful for league totals but awkward for
questions about an individual team. The pipeline was improved by creating a second
table with two rows per game: one from the home team's perspective and one from the
away team's perspective. That made team records and `groupby` operations much simpler.

The stage also added hand-made API-shaped test data. The tests do not depend on the
network and make the expected wins, scores, and run differentials easy to verify.

### 3. Dashboard and analysis

The third stage added small analysis functions, Plotly chart builders, and the
Streamlit interface. A dashboard smoke test exposed a mistake in the first chart code:
`pandas.melt` was asked to create a value column named `games`, but `games` was already
in the source table. The code was corrected to use `count`, then all charts and the
whole dashboard were tested again.

### 4. Documentation and final checks

The final stage added reproducible setup instructions, the data-source explanation,
limitations, the AI use statement, and video talking points. The final checks run the
pipeline on real 2025 data, execute the complete test suite, run Ruff, and verify that
Git has no unintended changes.

## Current weaknesses and improvement order

1. **API stability:** the MLB feed is public but not a formally supported developer
   product. Add a saved response schema and more defensive parsing first.
2. **Analytical depth:** team-level totals omit player availability, strength of
   schedule, and ballpark effects. Add opponent-strength and player tables second.
3. **Historical context:** one season can make unusual results look permanent. Add
   several seasons and normalize them third.
4. **Scalability:** CSV is appropriate for this project size but not ideal for many
   seasons of pitch-level data. Move processed data to Parquet or a database fourth.
5. **Usability:** the dashboard could add team logos, downloadable filtered tables,
   and more accessible color choices after the data limitations are addressed.

