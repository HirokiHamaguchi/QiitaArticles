"""Select a TOP100 term and copy matching papers as Markdown links.

Clipboard API: https://pyperclip.readthedocs.io/en/latest/
"""

import csv
from pathlib import Path
import sys
from urllib.parse import quote

import pyperclip

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.analysis import period_months, prepare_snapshot
from src.analysis_config import CATEGORIES, CUTOFF_MONTH, DATA_DIRS, RESULT_DIRS, TARGET_YEAR
from src.text_processing import normalized_bigrams


def choose_number(prompt, maximum):
    while True:
        value = input(prompt).strip()
        if value.isascii() and value.isdecimal() and 0 <= int(value) <= maximum:
            return int(value)
        print(f"0〜{maximum}の整数を入力してください。")


def paper_link(paper):
    # Brackets and backslashes in a title must not break Markdown link syntax.
    title = " ".join(paper.title.split()).replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")
    return f"- [{title}](https://arxiv.org/abs/{quote(paper.paper_id, safe='/')})"


def load_links(category, ranked):
    papers, aliases, _, _, _ = prepare_snapshot(DATA_DIRS[category] / "snapshot.jsonl", category)
    window = set(period_months(TARGET_YEAR, CUTOFF_MONTH))
    links = {row["語句"]: [] for row in ranked}
    # Extract each abstract once even when the user selects several terms.
    for paper in sorted(papers, key=lambda paper: (paper.submitted, paper.paper_id), reverse=True):
        if paper.submitted.strftime("%Y-%m") not in window or not paper.abstract.strip():
            continue
        for term in normalized_bigrams(paper.abstract, aliases) & links.keys():
            links[term].append(paper_link(paper))
    if any(len(links[row["語句"]]) != int(row["直近12か月件数"]) for row in ranked):
        raise ValueError("保存済みTOP100と件数が異なります。script/analyze.pyを再実行してください。")
    return links


def main():
    for number, category in enumerate(CATEGORIES, 1):
        print(f"{number}. {category}")
    number = choose_number("分類の番号 (0で終了): ", len(CATEGORIES))
    if number == 0:
        return
    category = CATEGORIES[number - 1]
    path = RESULT_DIRS[category] / "top100.csv"
    if not path.is_file():
        raise FileNotFoundError(f"{path}: script/analyze.pyを先に実行してください。")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        ranked = list(csv.DictReader(stream))
    for number, row in enumerate(ranked, 1):
        print(f"{number:3}. {row['語句']} ({row['直近12か月件数']}件)")
    links = None
    while True:
        number = choose_number("語句の番号 (0で終了): ", len(ranked))
        if number == 0:
            return
        if links is None:
            print("対象論文を確認しています...", flush=True)
            links = load_links(category, ranked)
        term = ranked[number - 1]["語句"]
        try:
            pyperclip.copy("\n".join(links[term]))
        except pyperclip.PyperclipException as error:
            print(f"クリップボードに保存できませんでした: {error}")
            continue
        print(f"{term}: {len(links[term])}件のMarkdownリンクをコピーしました。")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\n終了しました。")
