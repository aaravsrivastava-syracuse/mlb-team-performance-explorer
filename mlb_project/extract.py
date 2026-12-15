"""Extract regular-season game data from the public MLB Stats API."""

import json
from pathlib import Path

import requests

from .config import CACHE_DIR, MLB_SCHEDULE_URL


def cache_path_for(season: int, cache_dir: Path = CACHE_DIR) -> Path:
    """Return the raw JSON cache path for a season."""
    return Path(cache_dir) / f"mlb_schedule_{season}.json"


def fetch_schedule(
    season: int,
    cache_dir: Path = CACHE_DIR,
    refresh: bool = False,
    timeout: int = 60,
) -> dict:
    """Fetch one MLB regular season, using a local JSON cache when available.

    The function raises a clear error for an invalid year, a malformed cached file,
    an unsuccessful HTTP response, or an unexpected API response.
    """
    if not isinstance(season, int) or not 1901 <= season <= 2100:
        raise ValueError("season must be a four-digit year from 1901 through 2100")

    path = cache_path_for(season, cache_dir)
    if path.exists() and not refresh:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            message = f"The cached MLB response is not valid JSON: {path}"
            raise ValueError(message) from exc

    params = {
        "sportId": 1,
        "season": season,
        "gameType": "R",
        "hydrate": "linescore",
    }
    response = requests.get(MLB_SCHEDULE_URL, params=params, timeout=timeout)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload.get("dates"), list):
        raise ValueError("The MLB API response did not contain a dates list")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload

