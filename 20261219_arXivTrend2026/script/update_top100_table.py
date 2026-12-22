"""Update only the article's TOP100 table from saved CSVs and term-link JSON.

Run from the repository root with:
uv run --offline --no-sync --no-python-downloads python \
    20261299_arXivTrend2026/script/update_top100_table.py
"""

import csv
import json
from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from src.analysis_config import CATEGORIES, RESULT_DIRS, TOP


BEGIN_MARKER = "<!-- top100-table:begin -->"
END_MARKER = "<!-- top100-table:end -->"


def linked_term(term: str, links: dict[str, str]) -> str:
    if term not in links:
        return term
    # Encode parentheses so Markdown link parsers cannot mistake them for the end.
    url = links[term].replace("(", "%28").replace(")", "%29")
    return f"[{term}]({url})"


def main() -> None:
    links = json.loads((PROJECT_DIR / "top100_term_links.json").read_text(encoding="utf-8"))
    if not isinstance(links, dict) or any(
        not isinstance(term, str) or not isinstance(url, str)
        for term, url in links.items()
    ):
        raise ValueError("Expected a JSON object mapping terms to URL strings")
    readme = PROJECT_DIR / "README.md"
    original = readme.read_bytes().decode("utf-8")
    if original.count(BEGIN_MARKER) != 1 or original.count(END_MARKER) != 1:
        raise ValueError("Expected one pair of top100-table markers in README.md")
    begin = original.index(BEGIN_MARKER) + len(BEGIN_MARKER)
    end = original.index(END_MARKER)
    if begin >= end:
        raise ValueError("Reversed top100-table markers in README.md")

    rankings = {}
    for category in CATEGORIES:
        path = RESULT_DIRS[category] / "top100.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = [
                {key: value if key == "語句" else int(value)
                 for key, value in row.items()}
                for row in csv.DictReader(stream)
            ]
        # Require complete rankings so rows in both columns have the same rank.
        if [row["順位"] for row in rows] != list(range(1, TOP + 1)):
            raise ValueError(f"Expected ranks 1 through {TOP}: {path}")
        rankings[category] = rows

    lines = ["| 順位 | " + " | ".join(CATEGORIES) + " |",
             "| ---: | " + " | ".join("---" for _ in CATEGORIES) + " |"]
    for index in range(TOP):
        terms = [linked_term(str(rankings[category][index]["語句"]), links)
                 for category in CATEGORIES]
        lines.append(f"| {index + 1} | " + " | ".join(terms) + " |")

    newline = "\r\n" if "\r\n" in original else "\n"
    generated = "\n".join(lines).strip().replace("\n", newline)
    # Keep headings, figures and manual prose outside the table byte-for-byte intact.
    updated = original[:begin] + newline * 2 + generated + newline * 2 + original[end:]
    if updated != original:
        readme.write_bytes(updated.encode("utf-8"))
    print("Updated TOP100 table.")


if __name__ == "__main__":
    main()
