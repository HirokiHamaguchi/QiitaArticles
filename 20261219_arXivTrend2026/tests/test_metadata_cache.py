"""Check cached and forced metadata acquisition without contacting arXiv."""

import importlib
import json

import pytest


metadata = importlib.import_module("20261299_arXivTrend2026.src.metadata")


@pytest.fixture(autouse=True)
def block_network(monkeypatch):
    def forbidden_request(*args, **kwargs):
        pytest.fail("Metadata tests must not make HTTP requests")

    monkeypatch.setattr(metadata.requests.Session, "request", forbidden_request)


def empty_feed():
    return b'''<feed xmlns="http://www.w3.org/2005/Atom"
        xmlns:os="http://a9.com/-/spec/opensearch/1.1/">
        <os:totalResults>0</os:totalResults><os:startIndex>0</os:startIndex>
        </feed>'''


def paper_feed(start, total, title):
    return f'''<feed xmlns="http://www.w3.org/2005/Atom"
        xmlns:os="http://a9.com/-/spec/opensearch/1.1/"
        xmlns:arxiv="http://arxiv.org/schemas/atom">
        <os:totalResults>{total}</os:totalResults>
        <os:startIndex>{start}</os:startIndex>
        <entry>
            <id>https://arxiv.org/abs/2601.{start + 1:05d}v2</id>
            <published>2026-01-15T12:00:00Z</published>
            <title>{title}</title><summary>Abstract: {title}</summary>
            <arxiv:primary_category term="cs.DS"/>
        </entry>
        </feed>'''.encode("utf-8")


@pytest.fixture
def cached_month(tmp_path):
    metadata.collect_snapshot(
        "cs.DS", tmp_path, 2026, "2026-01",
        lambda params: paper_feed(params["start"], 2, f"Old {params['start']}"),
    )
    return tmp_path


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


@pytest.mark.parametrize("force", [False, True])
@pytest.mark.parametrize("category,start_year,end_month", [
    ("cs.DS", 2026, "2026-01"),
    ("math.OC", 2026, "2026-03"),
    ("cs.DS", 2025, "2026-03"),
])
def test_incompatible_settings_fail_before_fetch(tmp_path, category, start_year, end_month, force):
    metadata.collect_snapshot("cs.DS", tmp_path, 2026, "2026-02", lambda params: empty_feed())
    original = (tmp_path / "download_config.json").read_bytes()

    def no_fetch(params):
        pytest.fail("Incompatible settings must fail before fetching")

    with pytest.raises(ValueError, match="Download settings differ"):
        metadata.collect_snapshot(category, tmp_path, start_year, end_month, no_fetch, force=force)
    assert (tmp_path / "download_config.json").read_bytes() == original


def test_force_refreshes_unchanged_counts_and_archives_old_responses(cached_month):
    raw = cached_month / "pages"
    old_pages = {path.name: path.read_bytes() for path in raw.glob("*.xml")}
    calls = []

    def fetch(params):
        calls.append(params)
        return paper_feed(params["start"], 2, f"New {params['start']}")

    metadata.collect_snapshot(
        "cs.DS", cached_month, 2026, "2026-01", fetch,
        check_cached_counts=True, force=True,
    )

    assert [params["start"] for params in calls] == [0, 1]
    assert all(params["max_results"] == metadata.PAGE_SIZE for params in calls)
    archived = {path.name: path.read_bytes() for path in raw.glob("archive/*/*.xml")}
    assert archived == old_pages
    records = [json.loads(line) for line in (cached_month / "snapshot.jsonl").read_text().splitlines()]
    assert [row["title"] for row in records] == ["New 0", "New 1"]
    assert [row["abstract"] for row in records] == ["Abstract: New 0", "Abstract: New 1"]
    manifest = json.loads((cached_month / "download_manifest.json").read_text())
    assert manifest["force_refresh"] is True
    assert manifest["monthly_audit"][0]["reused_pages"] == 0
    assert manifest["monthly_audit"][0]["downloaded_pages"] == 2


def test_force_removes_superseded_trailing_pages(cached_month):
    raw = cached_month / "pages"
    old_pages = {path.name: path.read_bytes() for path in raw.glob("*.xml")}
    metadata.collect_snapshot(
        "cs.DS", cached_month, 2026, "2026-01",
        lambda params: paper_feed(params["start"], 1, "New"), force=True,
    )

    assert {path.name for path in raw.glob("*.xml")} == {"2026-01-00000.xml"}
    archived = {path.name: path.read_bytes() for path in raw.glob("archive/*/*.xml")}
    assert archived == old_pages
    manifest = json.loads((cached_month / "download_manifest.json").read_text())
    assert manifest["monthly_audit"][0]["primary_count"] == 1


@pytest.mark.parametrize("failure_offset", [0, 1])
def test_failed_force_preserves_completed_snapshot_and_old_pages(cached_month, failure_offset):
    raw = cached_month / "pages"
    original_snapshot = (cached_month / "snapshot.jsonl").read_bytes()
    original_manifest = (cached_month / "download_manifest.json").read_bytes()
    old_pages = {path.name: path.read_bytes() for path in raw.glob("*.xml")}
    calls = []

    def fetch(params):
        calls.append(params["start"])
        if params["start"] == failure_offset:
            raise RuntimeError("Simulated fetch failure")
        return paper_feed(params["start"], 2, "New")

    with pytest.raises(RuntimeError, match="Simulated fetch failure"):
        metadata.collect_snapshot("cs.DS", cached_month, 2026, "2026-01", fetch, force=True)

    assert calls == list(range(failure_offset + 1))
    assert (cached_month / "snapshot.jsonl").read_bytes() == original_snapshot
    assert (cached_month / "download_manifest.json").read_bytes() == original_manifest
    if failure_offset == 0:
        assert {path.name: path.read_bytes() for path in raw.glob("*.xml")} == old_pages
    else:
        archived = {path.name: path.read_bytes() for path in raw.glob("archive/*/*.xml")}
        assert archived == old_pages


def test_invalid_first_response_does_not_replace_cached_month(cached_month):
    raw = cached_month / "pages"
    old_pages = {path.name: path.read_bytes() for path in raw.glob("*.xml")}
    with pytest.raises(metadata.ET.ParseError):
        metadata.collect_snapshot(
            "cs.DS", cached_month, 2026, "2026-01", lambda params: b"invalid XML", force=True,
        )

    assert {path.name: path.read_bytes() for path in raw.glob("*.xml")} == old_pages
    assert not list(raw.glob("archive/*/*.xml"))


def test_fetch_all_passes_force_to_both_categories(monkeypatch):
    calls = []

    def collect(category, output, start_year, end_month, fetch_page, check_cached_counts, *, force):
        calls.append((category, force))

    monkeypatch.setattr(metadata, "collect_snapshot", collect)
    metadata.fetch_all(force=True)

    assert calls == [(category, True) for category in metadata.CATEGORIES]
