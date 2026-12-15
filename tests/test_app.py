"""Smoke test for the Streamlit dashboard."""

from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_dashboard_loads_without_an_exception():
    """The checked-in processed season should open without an API call."""
    app_path = Path(__file__).resolve().parent.parent / "app.py"
    app = AppTest.from_file(str(app_path), default_timeout=60).run()
    assert not app.exception
    assert app.title and "MLB Team Performance Explorer" in app.title[0].value
    assert len(app.tabs) == 4
    assert app.get("plotly_chart")

