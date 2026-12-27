"""
Publish the real-Reddit corpus into outputs/ for the dashboard.

data/ is gitignored — the corpus is large and regenerates — so a hosted dashboard
would find nothing there. This copies the small, display-sized artifacts into
outputs/, which is committed, so the Real Reddit page works on the deployed app
and not only on the machine that collected the data.

Writes:
    outputs/real_reddit_daily.csv    per-community daily series

This script publishes only per-community daily numbers, not comment text or usernames.

    python export_real_reddit.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
DAILY_SRC = ROOT / "data" / "reddit_live_daily.csv"
OUT = ROOT / "outputs"


def main() -> None:
    OUT.mkdir(exist_ok=True)

    if DAILY_SRC.exists():
        d = pd.read_csv(DAILY_SRC)
        d.to_csv(OUT / "real_reddit_daily.csv", index=False)
        print(f"daily series -> outputs/real_reddit_daily.csv "
              f"({len(d)} rows, {d['subreddit'].nunique()} communities)")
    else:
        print("data/reddit_live_daily.csv not found — run score_real_reddit.py first")


if __name__ == "__main__":
    main()
