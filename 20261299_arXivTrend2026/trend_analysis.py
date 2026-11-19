"""Offline, disk-backed arXiv lexical trend analysis. No network operations."""

from collections import Counter
from collections.abc import Iterator
from contextlib import closing
from dataclasses import asdict, dataclass
from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime
import calendar
import csv
import gzip
import hashlib
import json
import math
from pathlib import Path
import platform
import sqlite3
from typing import Any

from text_features import document_terms
from table_labels import CSV_LABELS, FIELD_LABELS


@dataclass(frozen=True)
class Settings:
    start_year: int = 2020
    target_year: int = 2026
    cutoff_month: int = 10
    # Coverage is an explicit user assertion, never inferred from the newest paper.
    complete_through: date | None = None
    source_note: str = ""
    categories: tuple[str, ...] = ("math.OC",)
    category_mode: str = "primary"
    n_values: tuple[int, ...] = (1, 2, 3)
    min_documents: int = 20
    buffer_documents: int = 500

    def validate(self) -> None:
        if not 1 <= self.cutoff_month <= 12:
            raise ValueError("Need a valid cutoff month")
        earliest = period_months(self.target_year, self.cutoff_month, lag=2)[0]
        if f"{self.start_year}-01" > earliest:
            raise ValueError("Need three complete 12-month periods within the input years")
        end = date(self.target_year, self.cutoff_month,
                   calendar.monthrange(self.target_year, self.cutoff_month)[1])
        if self.complete_through is None or self.complete_through < end:
            raise ValueError("Set complete_through after checking snapshot coverage")
        if not self.source_note.strip():
            raise ValueError("Record snapshot version, retrieval date and coverage evidence")
        if self.category_mode not in {"primary", "any"}:
            raise ValueError("category_mode must be primary or any")
        if not self.n_values or any(n not in (1, 2, 3) for n in self.n_values):
            raise ValueError("n_values must contain values from 1, 2, 3")
        if len(set(self.n_values)) != len(self.n_values):
            raise ValueError("n_values must be unique")
        if min(self.min_documents, self.buffer_documents) < 1:
            raise ValueError("Support and buffer size must be positive")


@dataclass(frozen=True)
class Paper:
    paper_id: str
    submitted: date
    title: str
    abstract: str
    categories: tuple[str, ...]


def parse_paper(record: dict[str, Any]) -> Paper:
    """Read Kaggle metadata using v1, never update_date or an OAI datestamp."""
    versions = [v for v in record["versions"] if v["version"] == "v1"]
    if len(versions) != 1:
        raise ValueError("Exactly one v1 version is required")
    submitted = parsedate_to_datetime(versions[0]["created"])
    if submitted.tzinfo is None:
        raise ValueError("Submission time must contain a timezone")
    paper_id = record["id"]
    if not isinstance(paper_id, str) or not paper_id.strip():
        raise ValueError("Missing paper id")
    title, abstract = record["title"], record["abstract"]
    if not isinstance(title, str) or not isinstance(abstract, str):
        raise ValueError("title and abstract must be strings; empty strings are allowed")
    categories = tuple(record["categories"].split())
    if not categories:
        raise ValueError("Missing categories")
    return Paper(paper_id, submitted.astimezone(timezone.utc).date(), title, abstract, categories)


def iter_snapshot(path: Path) -> Iterator[Paper]:
    """Stream JSONL (optionally gzip); malformed rows fail with a line number."""
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            try:
                yield parse_paper(json.loads(line))
            except (KeyError, TypeError, ValueError, IndexError) as error:
                raise ValueError(f"{path.name}:{number}: {error}") from error


SCHEMA = """
CREATE TABLE papers (
    id TEXT PRIMARY KEY, month TEXT NOT NULL, primary_category TEXT NOT NULL,
    title TEXT NOT NULL, abstract TEXT NOT NULL
);
CREATE TABLE denominators (
    field TEXT, month TEXT, documents INTEGER NOT NULL,
    PRIMARY KEY(field, month)
) WITHOUT ROWID;
CREATE TABLE counts (
    field TEXT, n INTEGER, term TEXT, month TEXT, documents INTEGER NOT NULL,
    PRIMARY KEY(field, n, term, month)
) WITHOUT ROWID;
"""


def ingest(db: sqlite3.Connection, source: Path, settings: Settings) -> dict[str, int]:
    complete_through = settings.complete_through
    if complete_through is None:
        raise ValueError("Set complete_through before ingestion")
    audit: Counter[str] = Counter()
    for paper in iter_snapshot(source):
        audit["source_records"] += 1
        if not settings.start_year <= paper.submitted.year <= settings.target_year:
            audit["outside_years"] += 1
            continue
        if paper.submitted > complete_through:
            audit["after_coverage"] += 1
            continue
        if paper.submitted.year == settings.target_year and paper.submitted.month > settings.cutoff_month:
            audit["after_cutoff"] += 1
            continue
        selected = paper.categories[:1] if settings.category_mode == "primary" else paper.categories
        if settings.categories and not set(settings.categories).intersection(selected):
            audit["outside_categories"] += 1
            continue
        # A duplicate is an input error, not a second paper or an implicit update.
        try:
            db.execute("INSERT INTO papers VALUES (?, ?, ?, ?, ?)",
                       (paper.paper_id, paper.submitted.strftime("%Y-%m"), paper.categories[0],
                        paper.title, paper.abstract))
        except sqlite3.IntegrityError as error:
            raise ValueError(f"Duplicate paper id: {paper.paper_id}") from error
        audit["selected_records"] += 1
        audit["empty_title"] += not bool(paper.title.strip())
        audit["empty_abstract"] += not bool(paper.abstract.strip())
        if audit["selected_records"] % 10000 == 0:
            db.commit()
    db.commit()
    return dict(audit)


def count_terms(db: sqlite3.Connection, settings: Settings) -> None:
    """Flush bounded document batches to disk without pruning rare old terms."""
    pending: Counter[tuple[str, int, str, str]] = Counter()
    totals: Counter[tuple[str, str]] = Counter()

    def flush() -> None:
        db.executemany(
            "INSERT INTO counts VALUES (?, ?, ?, ?, ?) "
            "ON CONFLICT(field, n, term, month) DO UPDATE "
            "SET documents = documents + excluded.documents",
            ((*key, count) for key, count in pending.items()),
        )
        db.commit()
        pending.clear()

    for index, (month, title, abstract) in enumerate(
        db.execute("SELECT month, title, abstract FROM papers ORDER BY id"), 1
    ):
        for field, text in (("title", title), ("abstract", abstract)):
            if not text.strip():
                continue
            totals[field, month] += 1
            for n, term in document_terms(text, settings.n_values):
                pending[field, n, term, month] += 1
        if index % settings.buffer_documents == 0:
            flush()
    flush()
    db.executemany("INSERT INTO denominators VALUES (?, ?, ?)",
                   ((*key, count) for key, count in totals.items()))
    db.commit()


def comparison_metrics(current: int, previous: int, total_current: int,
                       total_previous: int) -> dict[str, float | int | str | None]:
    """Descriptive effect sizes; smoothing is not a significance test."""
    if not (0 <= current <= total_current and 0 <= previous <= total_previous):
        raise ValueError("Counts must lie within denominators")
    if min(total_current, total_previous) <= 0:
        raise ValueError("Both periods need a positive denominator")
    p_current, p_previous = current / total_current, previous / total_previous
    return {
        "count_current": current, "count_previous": previous,
        "total_current": total_current, "total_previous": total_previous,
        "delta_count": current - previous,
        "per_10k_current": p_current * 10000,
        "per_10k_previous": p_previous * 10000,
        "delta_per_10k": (p_current - p_previous) * 10000,
        "rate_ratio": p_current / p_previous if previous else None,
        "log2_rate_ratio_smoothed": math.log2(
            ((current + 0.5) / (total_current + 1))
            / ((previous + 0.5) / (total_previous + 1))
        ),
        "excess_documents": current - total_current * p_previous,
        # Integer cross-products avoid floating-point direction errors at equal rates.
        "share_direction": direction(current * total_previous - previous * total_current),
        "count_direction": direction(current - previous),
    }


def direction(difference: int) -> str:
    return "増加" if difference > 0 else "減少" if difference < 0 else "横ばい"


def period_months(year: int, month: int, lag: int = 0) -> list[str]:
    """Twelve inclusive calendar months, shifted backwards by whole years."""
    if not 1 <= month <= 12 or lag < 0:
        raise ValueError("Invalid end month or lag")
    end = year * 12 + month - 1 - lag * 12
    return [f"{index // 12}-{index % 12 + 1:02d}" for index in range(end - 11, end + 1)]


def comparison_rows(db: sqlite3.Connection, settings: Settings) -> Iterator[dict[str, Any]]:
    for lag in (1, 2):
        current_months = period_months(settings.target_year, settings.cutoff_month)
        old_months = period_months(settings.target_year, settings.cutoff_month, lag)
        for field in ("abstract", "title"):
            denominators = dict(db.execute(
                "SELECT month, documents FROM denominators WHERE field = ?", (field,)))
            missing = set(current_months + old_months) - denominators.keys()
            if missing:
                raise ValueError(f"Missing nonempty {field} data for months: {sorted(missing)}")
            total_current = sum(denominators[m] for m in current_months)
            total_previous = sum(denominators[m] for m in old_months)
            # Selecting by support in either period retains genuinely disappearing terms.
            query = """
                SELECT n, term,
                    SUM(CASE WHEN month BETWEEN ? AND ? THEN documents ELSE 0 END) AS current,
                    SUM(CASE WHEN month BETWEEN ? AND ? THEN documents ELSE 0 END) AS previous
                FROM counts WHERE field = ?
                    AND ((month BETWEEN ? AND ?) OR (month BETWEEN ? AND ?))
                GROUP BY n, term HAVING MAX(current, previous) >= ? ORDER BY n, term
            """
            bounds = (current_months[0], current_months[-1], old_months[0], old_months[-1])
            for n, term, current, previous in db.execute(
                query, (*bounds, field, *bounds, settings.min_documents)
            ):
                yield {"field": field, "n": n, "term": term,
                       "baseline_lag": lag,
                       "current_start": bounds[0], "current_end": bounds[1],
                       "previous_start": bounds[2], "previous_end": bounds[3],
                       **comparison_metrics(current, previous, total_current, total_previous)}


def write_csv(path: Path, columns: list[str], rows: Any) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.writer(stream)
        writer.writerow([CSV_LABELS[column] for column in columns])
        for row in rows:
            writer.writerow([FIELD_LABELS[value] if column == "field" else value
                             for column, value in zip(columns, row, strict=True)])


def export_tables(db: sqlite3.Connection, output: Path, settings: Settings) -> None:
    rows = comparison_rows(db, settings)
    first = next(rows, None)
    if first is None:
        raise ValueError("No terms pass min_documents; inspect coverage and support")
    def comparison_values():
        yield first.values()
        for row in rows:
            yield row.values()

    write_csv(output / "comparisons.csv", list(first), comparison_values())
    write_csv(output / "denominators.csv", ["field", "month", "documents"], db.execute(
        "SELECT * FROM denominators ORDER BY field, month"))
    write_csv(output / "category_months.csv", ["month", "primary_category", "documents"],
              db.execute("SELECT month, primary_category, COUNT(*) FROM papers "
                         "GROUP BY month, primary_category ORDER BY month, primary_category"))
    # Absence is zero only where a denominator exists; export all counts, not just winners.
    write_csv(output / "monthly_terms.csv", ["field", "n", "term", "month", "documents"],
              db.execute("SELECT * FROM counts ORDER BY field, n, term, month"))


def matching_papers(db: sqlite3.Connection, field: str, term: str,
                    start_month: str, end_month: str, limit: int = 10) -> list[dict[str, str]]:
    """Deterministic inspection examples; these are not representative samples."""
    if field not in {"title", "abstract"} or limit < 1:
        raise ValueError("Invalid field, cutoff or limit")
    for month in (start_month, end_month):
        date.fromisoformat(month + "-01")
    if start_month > end_month:
        raise ValueError("start_month must not exceed end_month")
    n = len(term.split())
    examples = []
    for paper_id, month, title, text in db.execute(
        f"SELECT id, month, title, {field} FROM papers "
        "WHERE month BETWEEN ? AND ? ORDER BY id",
        (start_month, end_month),
    ):
        if (n, term) in document_terms(text, (n,)):
            examples.append({"id": paper_id, "month": month, "title": title,
                             "url": f"https://arxiv.org/abs/{paper_id}"})
            if len(examples) >= limit:
                break
    return examples


def run(source: Path, output: Path, settings: Settings) -> None:
    """Create a fresh run directory; incomplete runs never receive a manifest."""
    settings.validate()
    if not source.is_file():
        raise FileNotFoundError(source)
    # Existing results are preserved, including interrupted runs requiring inspection.
    output.mkdir(parents=True, exist_ok=False)
    with source.open("rb") as stream:
        source_hash = hashlib.file_digest(stream, "sha256").hexdigest()
    with closing(sqlite3.connect(output / "corpus.sqlite3")) as db:
        db.executescript(SCHEMA)
        audit = ingest(db, source, settings)
        if not audit.get("selected_records"):
            raise ValueError("No papers selected")
        count_terms(db, settings)
        export_tables(db, output, settings)
    # Hash code as well as the source so unstaged edits remain reproducible.
    code_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in Path(__file__).parent.glob("*.py")}
    manifest = {"settings": asdict(settings), "source": str(source.resolve()),
                "source_sha256": source_hash, "audit": audit, "code_sha256": code_hashes,
                "python": platform.python_version(), "sqlite": sqlite3.sqlite_version,
                "completed_at_utc": datetime.now(timezone.utc).isoformat(),
                "status": "complete"}
    (output / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, default=str) + "\n", encoding="utf-8")
