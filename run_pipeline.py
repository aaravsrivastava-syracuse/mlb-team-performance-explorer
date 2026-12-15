"""Command-line entry point for the MLB data pipeline."""

import argparse

from mlb_project.config import DEFAULT_SEASON
from mlb_project.pipeline import run_pipeline


def parse_args() -> argparse.Namespace:
    """Parse the season and cache-refresh command-line options."""
    parser = argparse.ArgumentParser(description="Build MLB analysis files")
    parser.add_argument("--season", type=int, default=DEFAULT_SEASON)
    parser.add_argument(
        "--refresh", action="store_true", help="download fresh API data"
    )
    return parser.parse_args()


def main() -> None:
    """Run the pipeline and print a short description of each output."""
    args = parse_args()
    outputs = run_pipeline(args.season, refresh=args.refresh)
    for name, frame in outputs.items():
        print(f"{name}: {len(frame):,} rows")


if __name__ == "__main__":
    main()

