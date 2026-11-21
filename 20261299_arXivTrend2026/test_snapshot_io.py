"""Initial-submission dates and snapshot validation."""

from datetime import date
import calendar
import json

import pytest

from snapshot_io import Settings, iter_snapshot, parse_paper, period_months


def record(paper_id, year, month, title="Graph model"):
    return {"id": paper_id, "title": title, "abstract": title, "categories": "math.OC stat.ML",
            "versions": [{"version": "v1", "created": f"01 {calendar.month_abbr[month]} {year} 12:00:00 GMT"}]}


def snapshot(path, records):
    path.write_text("\n".join(json.dumps(row) for row in records) + "\n", encoding="utf-8")
    return path


def test_periods_and_explicit_coverage():
    assert period_months(2026, 10)[0] == "2025-11"
    assert period_months(2026, 10, 1)[-1] == "2025-10"
    with pytest.raises(ValueError, match="coverage"):
        Settings().validate()
    Settings(complete_through=date(2026, 10, 31), source_note="test").validate()


def test_initial_submission_utc_and_invalid_input(tmp_path):
    row = record("a", 2025, 1)
    row["versions"].append({"version": "v2", "created": "01 Nov 2026 12:00:00 GMT"})
    assert parse_paper(row).submitted == date(2025, 1, 1)
    row["versions"][0]["created"] = "01 Jan 2025 00:30:00 +0100"
    assert parse_paper(row).submitted == date(2024, 12, 31)
    path = snapshot(tmp_path / "data.jsonl", [row])
    assert len(list(iter_snapshot(path))) == 1
    path.write_text("{}\n", encoding="utf-8")
    with pytest.raises(ValueError, match="data.jsonl:1"):
        list(iter_snapshot(path))
