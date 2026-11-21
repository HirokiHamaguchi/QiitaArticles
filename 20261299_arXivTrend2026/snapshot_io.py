"""Read the saved metadata and define two complete twelve-month periods."""

from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date, timezone
from email.utils import parsedate_to_datetime
import calendar
import gzip
import json
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    start_year: int = 2020
    target_year: int = 2026
    cutoff_month: int = 10
    complete_through: date | None = None
    source_note: str = ""

    def validate(self):
        if not 1 <= self.cutoff_month <= 12:
            raise ValueError("Invalid cutoff month")
        if f"{self.start_year}-01" > period_months(self.target_year, self.cutoff_month, 1)[0]:
            raise ValueError("Need both complete comparison periods")
        end = date(self.target_year, self.cutoff_month,
                   calendar.monthrange(self.target_year, self.cutoff_month)[1])
        if self.complete_through is None or self.complete_through < end or not self.source_note.strip():
            raise ValueError("Record verified snapshot coverage and its source")


def period_months(year, month, lag=0):
    end = year * 12 + month - 1 - 12 * lag
    return [f"{index // 12:04d}-{index % 12 + 1:02d}" for index in range(end - 11, end + 1)]


@dataclass(frozen=True)
class Paper:
    paper_id: str
    submitted: date
    title: str
    abstract: str
    categories: tuple[str, ...]


def parse_paper(record):
    # v1 is the initial submission date, not the text version being analyzed.
    versions = [v for v in record["versions"] if v["version"] == "v1"]
    if len(versions) != 1:
        raise ValueError("Exactly one v1 version is required")
    submitted = parsedate_to_datetime(versions[0]["created"])
    if submitted.tzinfo is None:
        raise ValueError("Submission time must contain a timezone")
    paper_id, title, abstract = record["id"], record["title"], record["abstract"]
    if not isinstance(paper_id, str) or not paper_id.strip():
        raise ValueError("Missing paper id")
    if not isinstance(title, str) or not isinstance(abstract, str):
        raise ValueError("title and abstract must be strings")
    categories = tuple(record["categories"].split())
    if not categories:
        raise ValueError("Missing categories")
    return Paper(paper_id, submitted.astimezone(timezone.utc).date(), title, abstract, categories)


def iter_snapshot(path: Path) -> Iterator[Paper]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            try:
                yield parse_paper(json.loads(line))
            except (KeyError, TypeError, ValueError, IndexError) as error:
                raise ValueError(f"{path.name}:{number}: {error}") from error
