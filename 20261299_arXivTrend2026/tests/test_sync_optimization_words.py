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
        + "\n<!-- optimization-words:source Foo -->\n"
        + sync.END_MARKER,
    ],
)
def test_ambiguous_generation_boundaries_fail(document):
    with pytest.raises(ValueError):
        sync.replace_appendix(document, "replacement")


def test_source_selection_rejects_missing_files_and_duplicates(tmp_path):
    comment = "<!-- optimization-words:source Foo -->"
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
    result = sync.render_appendix([source], "owner/repository")
    assert "### 用語\n\n元の説明 $x^2$。" in result
    assert (
        "https://raw.githubusercontent.com/owner/repository/main/Glossary/plot.png"
        in result
    )
    assert sync.selected_sources(
        "<!-- optimization-words:source Glossary -->", tmp_path
    ) == [source]


def test_missing_image_fails_before_export(tmp_path):
    source = tmp_path / "README.md"
    source.write_text("# 用語\n\n![図](missing.png)\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        sync.render_appendix([source], "owner/repository")


def test_list_formatting_preserves_fenced_code():
    text = "* 説明\n\n```text\n* code\n```\n\n* 続き\n"
    expected = "- 説明\n\n```text\n* code\n```\n\n- 続き\n"
    assert sync.normalize_list_markers(text) == expected
