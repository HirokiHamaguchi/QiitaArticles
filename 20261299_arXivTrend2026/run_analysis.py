"""Settings and entry point for the compact offline bigram report."""

from datetime import date
from pathlib import Path

from snapshot_io import Settings


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "math-oc-2020-through-2026-10" / "snapshot.jsonl"
OUTPUT = ROOT / "results" / "2026-10-rolling12-math-oc"
SETTINGS = Settings(
    start_year=2020,
    complete_through=date(2026, 10, 31),
    source_note=(
        "API snapshot completed 2026-11-20 JST. All 82 monthly API totals and offsets "
        "match cached pages; JSONL SHA-256 and monthly primary-math.OC counts verified. "
        "25,985 unique papers, no empty title/abstract. Coverage is assessed against "
        "the saved API responses, without independent external completeness verification."
    ),
)


def selected_category(categories):
    """Keep the original primary-category scope; cross-list categories are unrestricted."""
    return categories[0] == "math.OC"


def category_description():
    return "主分類math.OC、題名・要旨の制御系語句で除外"


def main() -> None:
    from compact_analysis import main as compact_main

    compact_main()


if __name__ == "__main__":
    main()
