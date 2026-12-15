"""Shared hand-checkable data for the MLB project tests."""

import pytest


@pytest.fixture
def sample_schedule() -> dict:
    """Two final games and one scheduled game in MLB API-shaped JSON."""
    return {
        "dates": [
            {
                "date": "2025-04-01",
                "games": [
                    {
                        "gamePk": 101,
                        "officialDate": "2025-04-01",
                        "status": {"abstractGameState": "Final"},
                        "venue": {"name": "Orange Park"},
                        "linescore": {"currentInning": 9},
                        "teams": {
                            "home": {
                                "score": 5,
                                "team": {"id": 1, "name": "Syracuse Stars"},
                            },
                            "away": {
                                "score": 3,
                                "team": {"id": 2, "name": "Buffalo Bats"},
                            },
                        },
                    },
                    {
                        "gamePk": 102,
                        "officialDate": "2025-04-01",
                        "status": {"abstractGameState": "Preview"},
                        "teams": {
                            "home": {"team": {"id": 3, "name": "Albany Aces"}},
                            "away": {"team": {"id": 1, "name": "Syracuse Stars"}},
                        },
                    },
                ],
            },
            {
                "date": "2025-05-03",
                "games": [
                    {
                        "gamePk": 103,
                        "officialDate": "2025-05-03",
                        "status": {"abstractGameState": "Final"},
                        "venue": {"name": "Bison Field"},
                        "linescore": {"currentInning": 10},
                        "teams": {
                            "home": {
                                "score": 2,
                                "team": {"id": 2, "name": "Buffalo Bats"},
                            },
                            "away": {
                                "score": 3,
                                "team": {"id": 1, "name": "Syracuse Stars"},
                            },
                        },
                    }
                ],
            },
        ]
    }

