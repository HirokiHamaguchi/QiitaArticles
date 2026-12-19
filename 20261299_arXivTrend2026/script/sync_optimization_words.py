"""Sync the glossary appendix selected by source comments in the article README.

Run from the repository root with:
uv run --offline --no-sync --no-python-downloads python \
    20261299_arXivTrend2026/script/sync_optimization_words.py

Edit the optimization-words:source comments to change the selected articles.
Only the text between the begin/end comments is generated.
Keep the appendix heading and manually curated references before the begin comment.
Use optimization-words:extra Folder | Anchor to insert an unranked supplement
immediately after a selected glossary entry.
"""

import csv
from dataclasses import dataclass
from pathlib import Path
import re
import sys

PROJECT_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_DIR.parent
WORDS_DIR = REPO_ROOT / "20260827_OptimizationWords"
README_PATH = PROJECT_DIR / "README.md"
BEGIN_MARKER = "<!-- optimization-words:begin -->"
END_MARKER = "<!-- optimization-words:end -->"
GLOSSARY_URL = "https://qiita.com/hari64/items/7c9e56817b0e1bcf45c7"
# These two referenced sections remain in the glossary but are omitted here.
GLOSSARY_REFERENCE_REPLACEMENTS = {
    "ŁojasiewiczInequality": (
        "PL不等式も参照のこと。",
        f"[PL不等式]({GLOSSARY_URL}#polyak-inequality)も参照のこと。",
    ),
    "CompositeOptimization": (
        "Fully composite optimizationの節も参照のこと。",
        f"[Fully composite optimization]({GLOSSARY_URL}#fully-composite)の節も参照のこと。",
    ),
}
# Unicode letters are needed for glossary names such as ŁojasiewiczInequality.
SOURCE_RE = re.compile(
    r"^<!-- optimization-words:source ([^\W_]+) \| ([a-z ;]+) -->[ \t]*\r?$",
    re.MULTILINE,
)
EXTRA_RE = re.compile(
    r"^<!-- optimization-words:extra ([^\W_]+) \| ([^\W_]+) -->[ \t]*\r?$",
    re.MULTILINE,
)

# Reuse the glossary's heading, image-URL and attribution rules.
sys.path.insert(0, str(WORDS_DIR))
from update_readme import github_repository, rewrite_images, shift_headings

sys.path.insert(0, str(PROJECT_DIR))
from src.analysis_config import CATEGORIES, RESULT_DIRS


@dataclass(frozen=True)
class RankedTerm:
    category: str
    term: str
    rank: int
    count: int


def source_terms(document: str) -> dict[str, tuple[str, ...]]:
    directives = SOURCE_RE.findall(document)
    if not directives:
        raise ValueError("No optimization-words:source comments were found.")
    if document.count("<!-- optimization-words:source ") != len(directives):
        raise ValueError("Malformed optimization-words:source comment.")
    terms = {}
    for folder, phrases in directives:
        if folder in terms:
            raise ValueError("Duplicate optimization-words:source comments.")
        selected = tuple(phrase.strip() for phrase in phrases.split(";"))
        if any(not phrase for phrase in selected) or len(set(selected)) != len(
            selected
        ):
            raise ValueError(f"Empty or duplicate terms for {folder}.")
        terms[folder] = selected
    return terms


def load_rankings(result_dirs: dict[str, Path] = RESULT_DIRS) -> list[RankedTerm]:
    rankings = []
    for category in CATEGORIES:
        path = result_dirs[category] / "top100.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        ranks = [int(row["順位"]) for row in rows]
        if ranks != list(range(1, len(rows) + 1)):
            raise ValueError(f"Ranking positions are not consecutive: {path}")
        if len({row["語句"] for row in rows}) != len(rows):
            raise ValueError(f"Duplicate ranked terms: {path}")
        rankings.extend(
            RankedTerm(
                category, row["語句"], int(row["順位"]), int(row["直近12か月件数"])
            )
            for row in rows
        )
    return rankings


def rank_key(term: RankedTerm) -> tuple[int, int]:
    return CATEGORIES.index(term.category), term.rank


def match_rankings(
    terms: dict[str, tuple[str, ...]], rankings: list[RankedTerm]
) -> dict[str, list[RankedTerm]]:
    result = {}
    for folder, phrases in terms.items():
        for phrase in phrases:
            if not any(row.term == phrase for row in rankings):
                raise ValueError(f"No TOP100 entry for {folder}: {phrase}")
        result[folder] = sorted(
            (row for row in rankings if row.term in phrases), key=rank_key
        )
    return result


def selected_sources(document: str, words_dir: Path = WORDS_DIR) -> list[Path]:
    folders = source_terms(document)
    sources = [words_dir / folder / "README.md" for folder in folders]
    for source in sources:
        if not source.is_file():
            raise ValueError(f"Glossary source does not exist: {source}")
    return sources


def extra_sources(document: str, words_dir: Path = WORDS_DIR) -> list[tuple[Path, str]]:
    directives = EXTRA_RE.findall(document)
    if document.count("<!-- optimization-words:extra ") != len(directives):
        raise ValueError("Malformed optimization-words:extra comment.")
    selected = set(source_terms(document))
    seen = set(selected)
    extras = []
    for folder, anchor in directives:
        if folder in seen:
            raise ValueError(f"Duplicate glossary entry: {folder}")
        if anchor not in selected:
            raise ValueError(f"Supplement anchor is not selected: {anchor}")
        source = words_dir / folder / "README.md"
        if not source.is_file():
            raise ValueError(f"Glossary source does not exist: {source}")
        seen.add(folder)
        extras.append((source, anchor))
    return extras


def marker_positions(document: str) -> tuple[int, int]:
    for marker in (BEGIN_MARKER, END_MARKER):
        if document.count(marker) != 1:
            raise ValueError(f"Expected exactly one {marker}.")
        if not re.search(rf"^{re.escape(marker)}[ \t]*\r?$", document, re.MULTILINE):
            raise ValueError(f"Marker must be on its own line: {marker}")
    begin = document.index(BEGIN_MARKER) + len(BEGIN_MARKER)
    end = document.index(END_MARKER)
    if begin >= end:
        raise ValueError("Appendix markers are in the wrong order.")
    if SOURCE_RE.search(document[begin:end]) or EXTRA_RE.search(document[begin:end]):
        raise ValueError("Source comments must be outside the generated appendix.")
    return begin, end


def render_appendix(
    sources: list[Path], repository: str, matches: dict[str, list[RankedTerm]],
    extras: list[tuple[Path, str]] | None = None,
) -> str:
    sections = []

    def render_entry(source: Path, related: str, ending: str = "に関連する。") -> str:
        text = source.read_text(encoding="utf-8")
        body = shift_headings(text, source)
        body = rewrite_images(body, source, REPO_ROOT, repository, "main")
        if replacement := GLOSSARY_REFERENCE_REPLACEMENTS.get(source.parent.name):
            original_reference, linked_reference = replacement
            body = body.replace(original_reference, linked_reference)
        body = normalize_list_markers(body).strip()
        heading, rest = body.split("\n", 1)
        # Keep the ranking visible while folding the full source, including images.
        return (
            f"#{heading}\n\n{related}{ending}\n\n"
            f"<details>\n<summary>文献と解説</summary>\n\n{rest.lstrip()}\n\n</details>"
        )

    for source in sorted(
        sources, key=lambda path: rank_key(matches[path.parent.name][0])
    ):
        related = "、".join(
            f"{row.category}第{row.rank}位の `{row.term}` ({row.count}件)"
            for row in matches[source.parent.name]
        )
        sections.append(render_entry(source, related))
        for extra, anchor in extras or []:
            if anchor == source.parent.name:
                sections.append(render_entry(extra, related, "に関連して。"))
    return "\n\n".join(sections)


def normalize_list_markers(text: str) -> str:
    """Match the destination's dash lists without changing fenced code."""
    lines = []
    in_fence = False
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        elif not in_fence:
            line = re.sub(r"^([ \t]*)\*([ \t]+)", r"\1-\2", line)
        lines.append(line)
    return "".join(lines)


def replace_appendix(document: str, generated: str) -> str:
    begin, end = marker_positions(document)
    newline = "\r\n" if "\r\n" in document else "\n"
    generated = generated.replace("\r\n", "\n").strip().replace("\n", newline)
    # Preserve every byte outside the generated region, including manual edits.
    return document[:begin] + newline * 2 + generated + newline * 2 + document[end:]


def main() -> None:
    original = README_PATH.read_bytes().decode("utf-8")
    marker_positions(original)
    sources = selected_sources(original)
    extras = extra_sources(original)
    matches = match_rankings(source_terms(original), load_rankings())
    generated = render_appendix(sources, github_repository(REPO_ROOT), matches, extras)
    updated = replace_appendix(original, generated)
    if updated == original:
        print(f"Already up to date: {README_PATH} ({len(sources) + len(extras)} articles)")
        return
    README_PATH.write_bytes(updated.encode("utf-8"))
    print(f"Updated: {README_PATH} ({len(sources) + len(extras)} articles)")


if __name__ == "__main__":
    main()
