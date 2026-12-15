"""Integration test for the pipeline using a hand-made API response."""

from mlb_project import pipeline


def test_pipeline_saves_all_processed_outputs(
    tmp_path, sample_schedule, monkeypatch
):
    """An end-to-end run should write games, team games, and a summary."""
    monkeypatch.setattr(
        pipeline,
        "fetch_schedule",
        lambda season, refresh=False: sample_schedule,
    )
    outputs = pipeline.run_pipeline(2025, processed_dir=tmp_path)
    assert set(outputs) == {"games", "team_games", "summary"}
    assert len(list(tmp_path.glob("*.csv"))) == 3
    loaded = pipeline.load_project_data(2025, processed_dir=tmp_path)
    assert len(loaded["games"]) == 2

