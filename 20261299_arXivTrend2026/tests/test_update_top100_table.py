"""Check linked table generation without changing manually maintained article text."""

import importlib
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
table = importlib.import_module("20261299_arXivTrend2026.script.update_top100_table")


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
def test_main_preserves_manual_text_and_links_only_selected_terms(tmp_path, monkeypatch, newline):
    monkeypatch.setattr(table, "PROJECT_DIR", tmp_path)
    monkeypatch.setattr(table, "TOP", 2)
    result_dirs = {}
    for category in table.CATEGORIES:
        directory = tmp_path / category
        directory.mkdir()
        (directory / "top100.csv").write_text(
            "順位,語句,直近12か月件数\n1,linked term,25\n2,plain term,20\n",
            encoding="utf-8-sig",
        )
        result_dirs[category] = directory
    monkeypatch.setattr(table, "RESULT_DIRS", result_dirs)
    (tmp_path / "top100_term_links.json").write_text(
        json.dumps({"linked term": "https://example.org/Topic_(math)#Section"}),
        encoding="utf-8",
    )
    prefix = f"# 手動の見出し{newline}{newline}{table.BEGIN_MARKER}"
    suffix = f"{table.END_MARKER}{newline}{newline}手動の追記。{newline}"
    readme = tmp_path / "README.md"
    readme.write_bytes((prefix + newline + "古い表" + newline + suffix).encode("utf-8"))
    table.main()
    updated = readme.read_bytes()
    text = updated.decode("utf-8")
    assert text.startswith(prefix + newline * 2)
    assert text.endswith(newline * 2 + suffix)
    assert text.count("[linked term](https://example.org/Topic_%28math%29#Section)") == 2
    assert "| 2 | plain term | plain term |" in text
    assert "古い表" not in text
    table.main()
    assert readme.read_bytes() == updated
