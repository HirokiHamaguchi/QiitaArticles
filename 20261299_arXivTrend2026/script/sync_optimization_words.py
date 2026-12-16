"""Sync the glossary appendix selected by source comments in the article README.

Run from the repository root with:
uv run --offline --no-sync --no-python-downloads python \
    20261299_arXivTrend2026/script/sync_optimization_words.py

Edit the optimization-words:source comments to change the selected articles.
Only the text between the begin/end comments is generated.
"""

from pathlib import Path
import re
import sys

PROJECT_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = PROJECT_DIR.parent
WORDS_DIR = REPO_ROOT / "20260827_OptimizationWords"
README_PATH = PROJECT_DIR / "README.md"
BEGIN_MARKER = "<!-- optimization-words:begin -->"
END_MARKER = "<!-- optimization-words:end -->"
SOURCE_RE = re.compile(
    r"^<!-- optimization-words:source ([A-Za-z0-9]+) -->[ \t]*\r?$", re.MULTILINE
)

# Reuse the glossary's heading, image-URL and attribution rules.
sys.path.insert(0, str(WORDS_DIR))
from update_readme import github_repository, rewrite_images, shift_headings


def selected_sources(document: str, words_dir: Path = WORDS_DIR) -> list[Path]:
    folders = SOURCE_RE.findall(document)
    if not folders:
        raise ValueError("No optimization-words:source comments were found.")
    if len(set(folders)) != len(folders):
        raise ValueError("Duplicate optimization-words:source comments.")
    sources = [words_dir / folder / "README.md" for folder in folders]
    for source in sources:
        if not source.is_file():
            raise ValueError(f"Glossary source does not exist: {source}")
    return sources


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
    if SOURCE_RE.search(document[begin:end]):
        raise ValueError("Source comments must be outside the generated appendix.")
    return begin, end


def render_appendix(sources: list[Path], repository: str) -> str:
    sections = [
        "## Appendix: 頻出用語の解説",
        "以下は、[最適化関連の個人的用語集]"
        "(../20260827_OptimizationWords/README.md)のうち、"
        "本記事のTOP100語句に対応する項目をまとめたものである。",
    ]
    for source in sources:
        text = source.read_text(encoding="utf-8")
        body = shift_headings(text, source)
        body = rewrite_images(body, source, REPO_ROOT, repository, "main")
        sections.append(normalize_list_markers(body).strip())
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
    generated = render_appendix(sources, github_repository(REPO_ROOT))
    updated = replace_appendix(original, generated)
    if updated == original:
        print(f"Already up to date: {README_PATH} ({len(sources)} articles)")
        return
    README_PATH.write_bytes(updated.encode("utf-8"))
    print(f"Updated: {README_PATH} ({len(sources)} articles)")


if __name__ == "__main__":
    main()
