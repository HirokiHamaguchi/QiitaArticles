"""Regenerate the article's TOP30 figures and TOP100 table from saved CSVs.

Run from the repository root with:
uv run --offline --no-sync --no-python-downloads python \
    20261299_arXivTrend2026/script/update_overview.py
"""

import csv
from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from src.analysis import period_months
from src.analysis_config import CATEGORIES, CUTOFF_MONTH, RESULT_DIRS, TARGET_YEAR, TOP
from src.plot_overview import plot_selected


BEGIN_MARKER = "<!-- trend-overview:begin -->"
END_MARKER = "<!-- trend-overview:end -->"


def main() -> None:
    readme = PROJECT_DIR / "README.md"
    original = readme.read_bytes().decode("utf-8")
    if original.count(BEGIN_MARKER) != 1 or original.count(END_MARKER) != 1:
        raise ValueError("Expected one pair of trend-overview markers in README.md")
    begin = original.index(BEGIN_MARKER) + len(BEGIN_MARKER)
    end = original.index(END_MARKER)
    if begin >= end:
        raise ValueError("Reversed trend-overview markers in README.md")

    rankings = {}
    for category in CATEGORIES:
        path = RESULT_DIRS[category] / "top100.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = [
                {key: value if key == "語句" else int(value)
                 for key, value in row.items()}
                for row in csv.DictReader(stream)
            ]
        # Require the same complete ranking for the figures and both table columns.
        if [row["順位"] for row in rows] != list(range(1, TOP + 1)):
            raise ValueError(f"Expected ranks 1 through {TOP}: {path}")
        rankings[category] = rows

    lines = ["## 直近のTOP30の変化", "",
             "上位30語句を10位ずつ3段に分けて示す。", ""]
    windows = [period_months(TARGET_YEAR, CUTOFF_MONTH, lag) for lag in (0, 1)]
    for category, rows in rankings.items():
        overview = RESULT_DIRS[category] / "overview"
        plot_selected(rows, windows, overview, category, mobile=True)
        image = (overview / "selected_changes_top30.png").relative_to(PROJECT_DIR)
        lines.extend([f"![{category} TOP30]({image.as_posix()})", ""])

    lines.extend(["### TOP100一覧", "",
                  "各分類の語句を直近12か月の件数順に並べる。", "",
                  "| 順位 | " + " | ".join(CATEGORIES) + " |",
                  "| ---: | " + " | ".join("---" for _ in CATEGORIES) + " |"])
    for index in range(TOP):
        terms = [rankings[category][index]["語句"] for category in CATEGORIES]
        lines.append(f"| {index + 1} | " + " | ".join(terms) + " |")

    newline = "\r\n" if "\r\n" in original else "\n"
    generated = "\n".join(lines).strip().replace("\n", newline)
    # Keep all manual text outside the marked overview byte-for-byte intact.
    updated = original[:begin] + newline * 2 + generated + newline * 2 + original[end:]
    if updated != original:
        readme.write_bytes(updated.encode("utf-8"))
    print("Updated TOP30 figures and TOP100 table.")


if __name__ == "__main__":
    main()
