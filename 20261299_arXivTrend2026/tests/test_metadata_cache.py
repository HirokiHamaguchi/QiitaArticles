"""Check period extension without contacting arXiv."""

import importlib
import json

import pytest


metadata = importlib.import_module("20261299_arXivTrend2026.src.metadata")


def empty_feed():
    return b'''<feed xmlns="http://www.w3.org/2005/Atom"
        xmlns:os="http://a9.com/-/spec/opensearch/1.1/">
        <os:totalResults>0</os:totalResults><os:startIndex>0</os:startIndex>
        </feed>'''


def test_extension_fetches_only_missing_month(tmp_path):
    calls = []

    def fetch(params):
        calls.append(params["search_query"])
        return empty_feed()

    metadata.collect_snapshot("cs.DS", tmp_path, 2026, "2026-01", fetch)
    cached = (tmp_path / "pages/2026-01-00000.xml").read_bytes()
    calls.clear()
    metadata.collect_snapshot("cs.DS", tmp_path, 2026, "2026-02", fetch)

    assert len(calls) == 1
    assert "202602010000 TO 202602282359" in calls[0]
    assert (tmp_path / "pages/2026-01-00000.xml").read_bytes() == cached
    manifest = json.loads((tmp_path / "download_manifest.json").read_text())
    assert manifest["end_month"] == "2026-02"
    assert [row["downloaded_pages"] for row in manifest["monthly_audit"]] == [0, 1]


@pytest.mark.parametrize("category,start_year,end_month", [
    ("cs.DS", 2026, "2026-01"),
    ("math.OC", 2026, "2026-03"),
    ("cs.DS", 2025, "2026-03"),
])
def test_incompatible_settings_fail_before_fetch(tmp_path, category, start_year, end_month):
    metadata.collect_snapshot("cs.DS", tmp_path, 2026, "2026-02", lambda params: empty_feed())
    original = (tmp_path / "download_config.json").read_bytes()

    def no_fetch(params):
        pytest.fail("Incompatible settings must fail before fetching")

    with pytest.raises(ValueError, match="Download settings differ"):
        metadata.collect_snapshot(category, tmp_path, start_year, end_month, no_fetch)
    assert (tmp_path / "download_config.json").read_bytes() == original
