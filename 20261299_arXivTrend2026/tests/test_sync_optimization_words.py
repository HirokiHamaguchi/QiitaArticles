"""Protect manual article text and validate the glossary export boundary."""

import importlib
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sync = importlib.import_module("20261299_arXivTrend2026.script.sync_optimization_words")


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
def test_replacement_preserves_manual_text_and_is_idempotent(newline):
    before = f"# 記事{newline}{newline}{sync.BEGIN_MARKER}"
    after = (
        f"{sync.END_MARKER}{newline}{newline}## 既存の付録{newline}手動編集{newline}"
    )
    document = before + newline + "古い内容" + newline + after
    updated = sync.replace_appendix(document, "## 新しい付録\n\n本文\n")
    assert updated.startswith(before + newline * 2)
    assert updated.endswith(newline * 2 + after)
    assert "古い内容" not in updated
    assert sync.replace_appendix(updated, "## 新しい付録\n\n本文\n") == updated


@pytest.mark.parametrize(
    "document",
    [
        "# No markers",
        sync.BEGIN_MARKER,
        sync.BEGIN_MARKER + "\n" + sync.END_MARKER + "\n" + sync.END_MARKER,
        sync.END_MARKER + "\n" + sync.BEGIN_MARKER,
        "inline " + sync.BEGIN_MARKER + "\n" + sync.END_MARKER,
        sync.BEGIN_MARKER
        + "\n<!-- optimization-words:source Foo | foo bar -->\n"
        + sync.END_MARKER,
    ],
)
def test_ambiguous_generation_boundaries_fail(document):
    with pytest.raises(ValueError):
        sync.replace_appendix(document, "replacement")


def test_source_selection_rejects_missing_files_and_duplicates(tmp_path):
    comment = "<!-- optimization-words:source Foo | foo bar -->"
    with pytest.raises(ValueError, match="does not exist"):
        sync.selected_sources(comment, tmp_path)
    with pytest.raises(ValueError, match="Duplicate"):
        sync.selected_sources(comment + "\n" + comment, tmp_path)


def test_render_preserves_body_and_rewrites_images(tmp_path, monkeypatch):
    monkeypatch.setattr(sync, "REPO_ROOT", tmp_path)
    source = tmp_path / "Glossary" / "README.md"
    source.parent.mkdir()
    source.write_text(
        "# 用語\n\n元の説明 $x^2$。\n\n![図](plot.png)\n", encoding="utf-8"
    )
    source.with_name("plot.png").write_bytes(b"image existence check")
    matches = {"Glossary": [sync.RankedTerm("math.OC", "example term", 7, 42)]}
    result = sync.render_appendix([source], "owner/repository", matches)
    assert "### 用語" in result
    assert "元の説明 $x^2$。" in result
    assert "math.OC第7位の `example term` (42件)に関連する。" in result
    assert (
        "https://raw.githubusercontent.com/owner/repository/main/Glossary/plot.png"
        in result
    )
    assert sync.selected_sources(
        "<!-- optimization-words:source Glossary | example term -->", tmp_path
    ) == [source]


def test_missing_image_fails_before_export(tmp_path):
    source = tmp_path / "README.md"
    source.write_text("# 用語\n\n![図](missing.png)\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        sync.render_appendix(
            [source],
            "owner/repository",
            {tmp_path.name: [sync.RankedTerm("math.OC", "example term", 1, 5)]},
        )


def test_list_formatting_preserves_fenced_code():
    text = "* 説明\n\n```text\n* code\n```\n\n* 続き\n"
    expected = "- 説明\n\n```text\n* code\n```\n\n- 続き\n"
    assert sync.normalize_list_markers(text) == expected


def test_rank_matching_uses_exact_terms_and_collects_both_categories():
    rows = [
        sync.RankedTerm("cs.DS", "shared term", 1, 100),
        sync.RankedTerm("math.OC", "second phrase", 9, 50),
        sync.RankedTerm("math.OC", "shared term", 4, 70),
    ]
    matches = sync.match_rankings({"Glossary": ("shared term", "second phrase")}, rows)
    assert [(row.category, row.rank) for row in matches["Glossary"]] == [
        ("math.OC", 4),
        ("math.OC", 9),
        ("cs.DS", 1),
    ]
    with pytest.raises(ValueError, match="No TOP100 entry"):
        sync.match_rankings({"Glossary": ("shared",)}, rows)


def test_render_sorts_by_category_and_best_related_rank(tmp_path):
    sources = []
    matches = {}
    for folder, category, ranks in [
        ("A", "cs.DS", [1]),
        ("B", "math.OC", [12]),
        ("C", "math.OC", [8, 2]),
    ]:
        source = tmp_path / folder / "README.md"
        source.parent.mkdir()
        source.write_text(f"# {folder}\n\n本文\n", encoding="utf-8")
        sources.append(source)
        matches[folder] = sorted(
            [sync.RankedTerm(category, f"term {rank}", rank, 50) for rank in ranks],
            key=sync.rank_key,
        )
    result = sync.render_appendix(sources, "owner/repository", matches)
    assert result.index("### C") < result.index("### B") < result.index("### A")


def test_rankings_are_read_from_csv(tmp_path):
    result_dirs = {}
    for category in sync.CATEGORIES:
        directory = tmp_path / category
        directory.mkdir()
        (directory / "top100.csv").write_text(
            "順位,語句,直近12か月件数\n1,example term,37\n", encoding="utf-8-sig"
        )
        result_dirs[category] = directory
    rows = sync.load_rankings(result_dirs)
    assert [(row.category, row.term, row.rank, row.count) for row in rows] == [
        (category, "example term", 1, 37) for category in sync.CATEGORIES
    ]


@pytest.mark.parametrize(
    "comment",
    [
        "<!-- optimization-words:source Foo -->",
        "<!-- optimization-words:source Foo | foo bar; -->",
        "<!-- optimization-words:source Foo | foo bar; foo bar -->",
    ],
)
def test_malformed_source_directives_fail(comment):
    with pytest.raises(ValueError):
        sync.source_terms(comment)
