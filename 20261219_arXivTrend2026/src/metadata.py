"""Prepare a local primary-category snapshot. Network access occurs only in main().

API contract: https://info.arxiv.org/help/api/user-manual.html
Rate policy: https://info.arxiv.org/help/api/tou.html
"""

from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime, timezone
from email.utils import format_datetime, parsedate_to_datetime
import calendar
import hashlib
import json
from pathlib import Path
import re
import time
from typing import Any
from uuid import uuid4
import xml.etree.ElementTree as ET

import requests


from .analysis_config import CATEGORIES, DATA_DIRS, END_MONTH, START_YEAR


USER_AGENT = "arXivTrend2026/0.1 (mailto:hari64boli64@gmail.com)"
API_URL = "https://export.arxiv.org/api/query"
PAGE_SIZE = 500
REQUEST_INTERVAL = 4.0
# Cached months need no network by default; enable only for server count checks.
CHECK_CACHED_COUNTS = False
NS = {"atom": "http://www.w3.org/2005/Atom",
      "arxiv": "http://arxiv.org/schemas/atom",
      "os": "http://a9.com/-/spec/opensearch/1.1/"}


@dataclass(frozen=True)
class FeedPage:
    total: int
    start: int
    records: list[dict[str, Any]]


def parse_feed(content: bytes) -> FeedPage:
    root = ET.fromstring(content)
    if root.tag != f"{{{NS['atom']}}}feed":
        raise ValueError("Expected an Atom feed")

    def required(element: ET.Element, name: str) -> str:
        value = element.findtext(name, namespaces=NS)
        if value is None or not value.strip():
            raise ValueError(f"Missing Atom field: {name}")
        return value.strip()

    total = int(required(root, "os:totalResults"))
    start = int(required(root, "os:startIndex"))
    if min(total, start) < 0:
        raise ValueError("Negative feed totals or offset")
    records = []
    for entry in root.findall("atom:entry", NS):
        identity = required(entry, "atom:id")
        if "/abs/" not in identity or identity.endswith("/errors"):
            raise ValueError(f"Unexpected arXiv entry id: {identity}")
        paper_id = re.sub(r"v\d+$", "", identity.split("/abs/", 1)[1])
        published = datetime.fromisoformat(required(entry, "atom:published").replace("Z", "+00:00"))
        if published.tzinfo is None:
            raise ValueError("published must contain a timezone")
        primary = entry.find("arxiv:primary_category", NS)
        if primary is None or not primary.get("term"):
            raise ValueError(f"Missing primary category for {paper_id}")
        category = primary.attrib["term"]
        others = [node.attrib["term"] for node in entry.findall("atom:category", NS)
                  if node.get("scheme") == NS["arxiv"] and node.get("term") != category]
        # Normalize to the existing offline reader's format, with primary first.
        records.append({
            "id": paper_id, "title": required(entry, "atom:title"),
            "abstract": required(entry, "atom:summary"),
            "categories": " ".join([category, *dict.fromkeys(others)]),
            "versions": [{"version": "v1", "created": format_datetime(
                published.astimezone(timezone.utc), usegmt=True)}],
        })
    return FeedPage(total, start, records)


def query_parameters(category: str, month: str, start: int) -> dict[str, str | int]:
    first = date.fromisoformat(month + "-01")
    last = calendar.monthrange(first.year, first.month)[1]
    query = (f"cat:{category} AND submittedDate:[{first:%Y%m}010000 "
             f"TO {first:%Y%m}{last:02d}2359]")
    return {"search_query": query, "start": start, "max_results": PAGE_SIZE,
            "sortBy": "submittedDate", "sortOrder": "ascending"}


def request_page(session: requests.Session, params: dict[str, str | int]) -> bytes:
    for attempt in range(4):
        # Single connection, at least four seconds between every request/retry.
        time.sleep(REQUEST_INTERVAL)
        response = session.get(API_URL, params=params, timeout=(15, 120), allow_redirects=False)
        if 300 <= response.status_code < 400:
            raise RuntimeError("Unexpected API redirect; check the official endpoint before retrying")
        if response.status_code not in (429, 503) or attempt == 3:
            response.raise_for_status()
            return response.content
        retry_after = response.headers.get("Retry-After", "60")
        if retry_after.isdigit():
            delay = float(retry_after)
        else:
            delay = max(0.0, (parsedate_to_datetime(retry_after)
                              - datetime.now(timezone.utc)).total_seconds())
        if delay > 300:
            raise RuntimeError(f"Server requested a long wait ({delay}s); retry this run later")
        time.sleep(delay)
    raise AssertionError("Unreachable")


def atomic_write(path: Path, content: bytes) -> None:
    """A failed write must leave the last complete file available for resuming."""
    temporary = path.with_name(path.name + ".part")
    temporary.write_bytes(content)
    temporary.replace(path)


def archive_pages(raw: Path, paths: list[Path]) -> None:
    """Preserve superseded or invalid responses instead of deleting them."""
    destination = raw / "archive" / uuid4().hex
    destination.mkdir(parents=True)
    for path in paths:
        if path.resolve().parent != raw.resolve():
            raise ValueError("Cached page must be directly inside the pages directory")
        path.replace(destination / path.name)


def read_month(category: str, raw: Path, month: str, fetch_page: Callable[[dict[str, str | int]], bytes],
               check_cached_counts: bool, *, force: bool = False) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    paths = sorted(raw.glob(f"{month}-[0-9][0-9][0-9][0-9][0-9].xml"))
    expected = None
    count_checked = False
    refreshed = False
    if force:
        print(f"{month}: キャッシュを再利用せず強制再取得", flush=True)
    if paths and check_cached_counts and not force:
        print(f"{month}: APIの総件数を確認", flush=True)
        params = query_parameters(category, month, 0)
        params["max_results"] = 1
        expected = parse_feed(fetch_page(params)).total
        count_checked = True
        try:
            cached_total = parse_feed((raw / f"{month}-00000.xml").read_bytes()).total
        except (OSError, ValueError, KeyError, ET.ParseError):
            cached_total = None
        if cached_total != expected:
            archive_pages(raw, paths)
            refreshed = True
            print(f"{month}: 総件数が不一致のため、この月だけ再取得", flush=True)
    records: list[dict[str, Any]] = []
    seen: set[str] = set()
    offset = reused = downloaded = 0
    while True:
        path = raw / f"{month}-{offset:05d}.xml"
        page = None
        invalid_cache = False
        if path.is_file() and not force:
            try:
                page = parse_feed(path.read_bytes())
                invalid_cache = (page.start != offset or len(page.records) > PAGE_SIZE
                                 or offset + len(page.records) > page.total
                                 or (not page.records and offset < page.total))
            except (ValueError, KeyError, ET.ParseError):
                invalid_cache = True
            if invalid_cache:
                page = None
        is_cached = page is not None
        if page is None:
            print(f"{month}: {offset}件目から取得", flush=True)
            content = fetch_page(query_parameters(category, month, offset))
            page = parse_feed(content)
        if expected is None:
            expected = page.total
        if expected >= 30000:
            raise ValueError(f"{month}: narrow the query to shorter date intervals")
        if page.total != expected or page.start != offset:
            raise ValueError(f"{month}: pagination changed; retry with CHECK_CACHED_COUNTS=True")
        if len(page.records) > PAGE_SIZE or offset + len(page.records) > expected:
            raise ValueError(f"{month}: unexpected page length")
        if not page.records and offset < expected:
            raise ValueError(f"{month}: incomplete empty page")
        for record in page.records:
            paper_id = record["id"]
            if paper_id in seen:
                raise ValueError(f"Duplicate API record: {paper_id}")
            seen.add(paper_id)
            submitted = parsedate_to_datetime(record["versions"][0]["created"])
            if submitted.strftime("%Y-%m") != month:
                raise ValueError(f"{paper_id}: published date outside requested month")
        if is_cached:
            reused += 1
        else:
            # Do not replace an older response until its replacement passes validation.
            if force and paths:
                # Archive the entire old month, including trailing pages if totals fell.
                archive_pages(raw, paths)
                paths = []
            elif invalid_cache:
                archive_pages(raw, [path])
            atomic_write(path, content)
            downloaded += 1
        records.extend(page.records)
        offset += len(page.records)
        if offset == expected:
            break
    kept = sum(r["categories"].split()[0] == category for r in records)
    print(f"{month}: 完了 / 保存済み{reused}ページ / 新規{downloaded}ページ / {category} {kept}件",
          flush=True)
    return records, {"month": month, "api_total_including_crosslists": expected,
                     "primary_count": kept, "reused_pages": reused,
                     "downloaded_pages": downloaded, "server_count_checked": count_checked,
                     "refreshed_after_count_change": refreshed}


def collect_snapshot(category: str, output: Path, start_year: int, end_month: str,
                     fetch_page: Callable[[dict[str, str | int]], bytes],
                     check_cached_counts: bool = False, *, force: bool = False) -> None:
    """Rebuild JSONL from cached pages, or refetch every page when force is True."""
    end = date.fromisoformat(end_month + "-01")
    if not 1 <= start_year <= end.year:
        raise ValueError("Invalid starting year")
    months = [f"{year}-{month:02d}" for year in range(start_year, end.year + 1)
              for month in range(1, (end.month if year == end.year else 12) + 1)]
    output.mkdir(parents=True, exist_ok=True)
    raw = output / "pages"
    raw.mkdir(exist_ok=True)
    config = {"endpoint": API_URL, "start_year": start_year, "end_month": end_month,
              "page_size": PAGE_SIZE, "primary_category": category}
    config_path = output / "download_config.json"
    if config_path.is_file():
        saved_config = json.loads(config_path.read_text(encoding="utf-8"))
        # Extending the period preserves monthly queries and their cached pages.
        saved_end = saved_config.get("end_month", "")
        if (not saved_end or saved_end > end_month
                or {**saved_config, "end_month": end_month} != config):
            raise ValueError("Download settings differ from the saved run; use another data directory")
    else:
        # Only legacy math.OC downloads may lack a category record.
        if category != "math.OC" and any(raw.glob("*.xml")):
            raise ValueError("Cached pages have no category record; use another data directory")
        if any(p.name[:7] not in months for p in raw.glob("*.xml")):
            raise ValueError("Cached pages are outside the requested range; check the data directory")
    atomic_write(config_path, (json.dumps(config, indent=2) + "\n").encode("utf-8"))
    audit = []
    seen: set[str] = set()
    started = datetime.now(timezone.utc).isoformat()
    source = output / "snapshot.jsonl"
    temporary_source = output / "snapshot.jsonl.part"
    with temporary_source.open("w", encoding="utf-8") as stream:
        for month in months:
            records, month_audit = read_month(category, raw, month, fetch_page,
                                             check_cached_counts, force=force)
            for record in records:
                paper_id = record["id"]
                if paper_id in seen:
                    raise ValueError(f"Duplicate API record: {paper_id}")
                seen.add(paper_id)
                if record["categories"].split()[0] == category:
                    stream.write(json.dumps(record, ensure_ascii=False) + "\n")
            audit.append(month_audit)
    with temporary_source.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    manifest = {"status": "complete", "endpoint": API_URL, "start_year": start_year,
                "end_month": end_month, "primary_category": category,
                "started_at_utc": started,
                "completed_at_utc": datetime.now(timezone.utc).isoformat(),
                "snapshot_sha256": digest, "monthly_audit": audit,
                "check_cached_counts": check_cached_counts,
                "force_refresh": force,
                "raw_page_time_range_utc": _page_time_range(raw),
                "requests_version": requests.__version__,
                "fetch_code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                "coverage_note": "Pagination checked; publication/indexing lag still requires review."}
    temporary_source.replace(source)
    atomic_write(output / "download_manifest.json", (
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def _page_time_range(raw: Path) -> dict[str, str]:
    times = [p.stat().st_mtime for p in raw.glob("*.xml")]
    return {"oldest": datetime.fromtimestamp(min(times), timezone.utc).isoformat(),
            "newest": datetime.fromtimestamp(max(times), timezone.utc).isoformat()}


def fetch_all(*, force: bool = False) -> None:
    if not USER_AGENT.strip():
        raise ValueError("Set USER_AGENT to your project name and a real contact address")
    with requests.Session() as session:
        session.headers["User-Agent"] = USER_AGENT
        for category in CATEGORIES:
            print(f"=== {category} ===", flush=True)
            collect_snapshot(category, DATA_DIRS[category], START_YEAR, END_MONTH,
                             lambda params: request_page(session, params), CHECK_CACHED_COUNTS,
                             force=force)
