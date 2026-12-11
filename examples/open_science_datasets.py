#!/usr/bin/env python3
"""Zero-dependency Python 3.9+ example: fetch live CC-BY-4.0 Shark Snip open-science CSV datasets.

Run directly (no pip install, no API key):
    python3 examples/open_science_datasets.py
"""
from __future__ import annotations

import csv
import io
import urllib.request

DATASETS = [
    ("NFL Player Prop Unders Right-Skew (90d Audited)", "nfl-prop-unders-skew-90d"),
    ("Outdoor NFL Wind Physics Closing-Line Residuals", "nfl-wind-physics-m4"),
    ("1,030 Sports Betting Myths Tested (Dec 9, 2026 Audit)", "myth-reactor-1030-summary"),
]


def fetch_csv(slug: str) -> list[dict[str, str]]:
    url = f"https://sharksnip.com/api/v1/public/datasets/{slug}?format=csv"
    req = urllib.request.Request(url, headers={"User-Agent": "open-sports-mcp-example/1.2"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        text = resp.read().decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def main() -> None:
    for title, slug in DATASETS:
        rows = fetch_csv(slug)
        print(f"\n=== {title} ({len(rows)} rows) ===")
        for row in rows[:5]:
            print(" ", dict(row))
    print("\nExplore interactive studies & full catalog: https://sharksnip.com/data-catalog")
    print("Live calibrated boards & track record: https://sharksnip.com/results")


if __name__ == "__main__":
    main()
