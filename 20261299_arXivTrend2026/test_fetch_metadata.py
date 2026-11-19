"""Offline API contract checks using fabricated Atom pages and mocked transport."""

import json
from unittest.mock import Mock
import xml.etree.ElementTree as ET

import pytest
import requests

import fetch_metadata as fetch
from trend_analysis import iter_snapshot


@pytest.fixture(autouse=True)
def forbid_network(monkeypatch):
    def fail_request(*args, **kwargs):
        raise AssertionError("Real network requests are forbidden in tests")

    monkeypatch.setattr(requests.Session, "request", fail_request)


def atom_page(total: int, start: int, categories: list[str]) -> bytes:
    root = ET.Element(f"{{{fetch.NS['atom']}}}feed")
    ET.SubElement(root, f"{{{fetch.NS['os']}}}totalResults").text = str(total)
    ET.SubElement(root, f"{{{fetch.NS['os']}}}startIndex").text = str(start)
    for index, category in enumerate(categories, start + 1):
        entry = ET.SubElement(root, f"{{{fetch.NS['atom']}}}entry")
        for tag, value in {"id": f"https://arxiv.org/abs/2001.{index:05d}v3",
                           "published": "2020-01-01T12:00:00Z",
                           "title": "Convex optimization", "summary": "Synthetic abstract"}.items():
            ET.SubElement(entry, f"{{{fetch.NS['atom']}}}{tag}").text = value
        ET.SubElement(entry, f"{{{fetch.NS['arxiv']}}}primary_category", term=category)
        for term in dict.fromkeys(("math.OC", category)):
            ET.SubElement(entry, f"{{{fetch.NS['atom']}}}category", term=term,
                          scheme=fetch.NS["arxiv"])
    return ET.tostring(root, encoding="utf-8")


def test_atom_normalization_preserves_primary_category():
    page = fetch.parse_feed(atom_page(2, 0, ["math.OC", "stat.ML"]))
    assert page.records[0]["id"] == "2001.00001"
    assert page.records[1]["categories"] == "stat.ML math.OC"
    assert page.records[0]["versions"][0]["version"] == "v1"


def test_query_uses_full_month_utc_bounds():
    params = fetch.query_parameters("2024-02", 500)
    assert params["search_query"] == "cat:math.OC AND submittedDate:[202402010000 TO 202402292359]"
    assert params["sortBy"] == "submittedDate"
    assert params["start"] == 500


def test_collect_snapshot_paginates_and_filters_crosslists(tmp_path, monkeypatch):
    monkeypatch.setattr(fetch, "PAGE_SIZE", 2)
    calls = []

    def fake_fetch(params):
        calls.append(params["start"])
        return atom_page(3, params["start"],
                         ["math.OC", "stat.ML"] if params["start"] == 0 else ["math.OC"])

    output = tmp_path / "data"
    fetch.collect_snapshot(output, 2020, "2020-01", fake_fetch)
    assert calls == [0, 2]
    assert len(list(iter_snapshot(output / "snapshot.jsonl"))) == 2
    manifest = json.loads((output / "download_manifest.json").read_text(encoding="utf-8"))
    assert manifest["monthly_audit"][0]["api_total_including_crosslists"] == 3
    assert manifest["monthly_audit"][0]["primary_math_oc"] == 2
    assert len(list((output / "pages").glob("*.xml"))) == 2
    original = (output / "snapshot.jsonl").read_bytes()
    cached_only = Mock(side_effect=AssertionError("Completed pages must not be requested again"))
    fetch.collect_snapshot(output, 2020, "2020-01", cached_only)
    cached_only.assert_not_called()
    assert (output / "snapshot.jsonl").read_bytes() == original
    manifest = json.loads((output / "download_manifest.json").read_text(encoding="utf-8"))
    assert manifest["monthly_audit"][0]["reused_pages"] == 2
    assert manifest["monthly_audit"][0]["downloaded_pages"] == 0


@pytest.mark.parametrize("failure", ["changed_total", "empty_page", "duplicate", "wrong_month"])
def test_incomplete_download_has_no_completion_manifest(tmp_path, monkeypatch, failure):
    monkeypatch.setattr(fetch, "PAGE_SIZE", 1)

    def fake_fetch(params):
        start = params["start"]
        if failure == "wrong_month":
            return atom_page(1, 0, ["math.OC"]).replace(b"2020-01-01", b"2020-02-01")
        if start == 0:
            return atom_page(2, 0, ["math.OC"])
        if failure == "changed_total":
            return atom_page(3, start, ["math.OC"])
        if failure == "empty_page":
            return atom_page(2, start, [])
        return atom_page(2, start, ["math.OC"]).replace(b"2001.00002", b"2001.00001")

    output = tmp_path / "data"
    with pytest.raises(ValueError):
        fetch.collect_snapshot(output, 2020, "2020-01", fake_fetch)
    assert not (output / "download_manifest.json").exists()


def test_retry_respects_rate_limit_and_retry_after(monkeypatch):
    sleep = Mock()
    monkeypatch.setattr(fetch.time, "sleep", sleep)
    unavailable = Mock(status_code=503, headers={"Retry-After": "7"})
    success = Mock(status_code=200, content=b"synthetic")
    get = Mock(side_effect=[unavailable, success])
    monkeypatch.setattr(requests.Session, "get", get)
    with requests.Session() as session:
        assert fetch.request_page(session, {}) == b"synthetic"
    assert [call.args[0] for call in sleep.call_args_list] == [4.0, 7.0, 4.0]
    success.raise_for_status.assert_called_once()


def test_main_requires_identification_before_any_network(monkeypatch):
    monkeypatch.setattr(fetch, "USER_AGENT", "")
    collect = Mock()
    monkeypatch.setattr(fetch, "collect_snapshot", collect)
    with pytest.raises(ValueError, match="USER_AGENT"):
        fetch.main()
    collect.assert_not_called()


def test_redirect_does_not_bypass_request_spacing(monkeypatch):
    monkeypatch.setattr(fetch.time, "sleep", Mock())
    get = Mock(return_value=Mock(status_code=302))
    monkeypatch.setattr(requests.Session, "get", get)
    with requests.Session() as session:
        with pytest.raises(RuntimeError, match="redirect"):
            fetch.request_page(session, {})
    assert get.call_args.kwargs["allow_redirects"] is False


def test_resume_legacy_partial_download_without_appending_duplicates(tmp_path, monkeypatch):
    monkeypatch.setattr(fetch, "PAGE_SIZE", 2)
    output = tmp_path / "data"
    raw = output / "pages"
    raw.mkdir(parents=True)
    first_page = atom_page(3, 0, ["math.OC", "math.OC"])
    (raw / "2020-01-00000.xml").write_bytes(first_page)
    source = output / "snapshot.jsonl"
    source.write_bytes(b"old interrupted snapshot\n")
    missing = Mock(side_effect=requests.ConnectionError("synthetic interruption"))
    with pytest.raises(requests.ConnectionError):
        fetch.collect_snapshot(output, 2020, "2020-01", missing)
    assert missing.call_args.args[0]["start"] == 2
    assert source.read_bytes() == b"old interrupted snapshot\n"
    assert not (output / "download_manifest.json").exists()
    get = Mock(return_value=atom_page(3, 2, ["math.OC"]))
    fetch.collect_snapshot(output, 2020, "2020-01", get)
    get.assert_called_once()
    assert get.call_args.args[0]["start"] == 2
    assert len(list(iter_snapshot(source))) == 3
    assert (raw / "2020-01-00000.xml").read_bytes() == first_page
    assert not (output / "snapshot.jsonl.part").exists()


def test_broken_cached_response_is_preserved_and_refetched(tmp_path):
    output = tmp_path / "data"
    raw = output / "pages"
    raw.mkdir(parents=True)
    (raw / "2020-01-00000.xml").write_bytes(b"<broken")
    get = Mock(return_value=atom_page(1, 0, ["math.OC"]))
    fetch.collect_snapshot(output, 2020, "2020-01", get)
    get.assert_called_once()
    archived = list((raw / "archive").glob("*/2020-01-00000.xml"))
    assert len(archived) == 1 and archived[0].read_bytes() == b"<broken"


def test_optional_server_count_check_does_not_redownload_matching_month(tmp_path, monkeypatch):
    monkeypatch.setattr(fetch, "PAGE_SIZE", 2)
    output = tmp_path / "data"
    fetch.collect_snapshot(output, 2020, "2020-01",
                           lambda params: atom_page(2, 0, ["math.OC", "math.OC"]))
    get = Mock(return_value=atom_page(2, 0, ["math.OC"]))
    fetch.collect_snapshot(output, 2020, "2020-01", get, check_cached_counts=True)
    get.assert_called_once()
    assert get.call_args.args[0]["max_results"] == 1
    manifest = json.loads((output / "download_manifest.json").read_text(encoding="utf-8"))
    assert manifest["monthly_audit"][0]["server_count_checked"] is True
    assert manifest["monthly_audit"][0]["downloaded_pages"] == 0
    assert len(list(iter_snapshot(output / "snapshot.jsonl"))) == 2


def test_changed_server_count_refreshes_only_that_month(tmp_path, monkeypatch):
    monkeypatch.setattr(fetch, "PAGE_SIZE", 2)
    output = tmp_path / "data"
    original = atom_page(2, 0, ["math.OC", "math.OC"])
    fetch.collect_snapshot(output, 2020, "2020-01", lambda params: original)
    calls = []

    def updated(params):
        calls.append((params["start"], params["max_results"]))
        if params["max_results"] == 1:
            return atom_page(3, 0, ["math.OC"])
        return atom_page(3, params["start"],
                         ["math.OC", "math.OC"] if params["start"] == 0 else ["math.OC"])

    fetch.collect_snapshot(output, 2020, "2020-01", updated, check_cached_counts=True)
    assert calls == [(0, 1), (0, 2), (2, 2)]
    assert len(list(iter_snapshot(output / "snapshot.jsonl"))) == 3
    archived = list((output / "pages" / "archive").glob("*/2020-01-00000.xml"))
    assert len(archived) == 1 and archived[0].read_bytes() == original


def test_resuming_with_different_settings_stops_before_network(tmp_path):
    output = tmp_path / "data"
    fetch.collect_snapshot(output, 2020, "2020-01", lambda params: atom_page(0, 0, []))
    original = (output / "snapshot.jsonl").read_bytes()
    get = Mock(side_effect=AssertionError("Must not access network"))
    with pytest.raises(ValueError, match="settings differ"):
        fetch.collect_snapshot(output, 2020, "2020-02", get)
    get.assert_not_called()
    assert (output / "snapshot.jsonl").read_bytes() == original
