"""Small synthetic checks only; never reads or retrieves real arXiv data."""

from contextlib import closing
from datetime import date
import calendar
import gzip
import json
from pathlib import Path
import sqlite3

import pytest

from text_features import document_terms
from trend_analysis import (
    SCHEMA, Settings, comparison_metrics, comparison_rows, count_terms,
    ingest, iter_snapshot, matching_papers, parse_paper, period_months, run,
)


def record(paper_id: str, year: int, month: int, title: str = "Graph model") -> dict:
    return {"id": paper_id, "title": title, "abstract": title,
            "categories": "math.OC stat.ML", "update_date": "2026-11-15",
            "versions": [{"version": "v2", "created": "Sun, 15 Nov 2026 12:00:00 GMT"},
                         {"version": "v1", "created": f"01 {calendar.month_abbr[month]} "
                          f"{year} 12:00:00 GMT"}]}


def settings(**kwargs) -> Settings:
    return Settings(cutoff_month=2, complete_through=date(2026, 2, 28),
                    source_note="synthetic test", min_documents=1, buffer_documents=2, **kwargs)


def snapshot(path: Path, records: list[dict]) -> Path:
    path.write_text("\n".join(json.dumps(row) for row in records) + "\n", encoding="utf-8")
    return path


def full_records() -> list[dict]:
    return [record(f"{year}-{month:02d}", year, month,
                   "Graph graph" if (year, month) >= (2025, 3) else "Neural model")
            for year in range(2023, 2027)
            for month in range(1, (2 if year == 2026 else 12) + 1)]


def test_phrase_presence_and_boundaries():
    terms = document_terms("Graph graph. Neural and symbolic models; GPT-4 in 3D. 2026")
    assert (1, "graph") in terms
    assert (2, "graph graph") in terms
    assert (2, "graph neural") not in terms
    assert (2, "neural symbolic") not in terms
    assert (3, "neural and symbolic") in terms
    assert (1, "gpt-4") in terms and (1, "3d") in terms
    assert (1, "2026") not in terms
    assert (2, "graph model") not in document_terms(r"graph $x+y$ model")


def test_initial_submission_not_latest_version():
    assert parse_paper(record("x", 2023, 1)).submitted == date(2023, 1, 1)
    invalid = record("x", 2023, 1)
    invalid["versions"] = invalid["versions"][:1]
    with pytest.raises(ValueError, match="v1"):
        parse_paper(invalid)


def test_timezone_uses_utc():
    row = record("x", 2023, 1)
    row["versions"][1]["created"] = "01 Jan 2024 00:30:00 +0100"
    assert parse_paper(row).submitted == date(2023, 12, 31)


def test_incomplete_coverage_fails_before_writing(tmp_path):
    output = tmp_path / "not-created"
    with pytest.raises(ValueError, match="complete_through"):
        run(tmp_path / "missing.json", output, Settings())
    assert not output.exists()


def test_comparison_separates_volume_and_share():
    same_share = comparison_metrics(20, 10, 200, 100)
    assert same_share["delta_count"] == 10
    assert same_share["delta_per_10k"] == 0
    assert same_share["excess_documents"] == 0
    assert same_share["share_direction"] == "横ばい"
    assert same_share["count_direction"] == "増加"
    decline = comparison_metrics(10, 10, 200, 100)
    assert decline["delta_per_10k"] == pytest.approx(-500)
    assert decline["share_direction"] == "減少"
    assert decline["count_direction"] == "横ばい"
    assert comparison_metrics(10, 0, 100, 100)["rate_ratio"] is None
    assert comparison_metrics(0, 10, 100, 100)["rate_ratio"] == 0
    with pytest.raises(ValueError):
        comparison_metrics(11, 1, 10, 10)


def test_jsonl_gzip_and_malformed_rows(tmp_path):
    source = tmp_path / "snapshot.json.gz"
    with gzip.open(source, "wt", encoding="utf-8") as stream:
        stream.write(json.dumps(record("x", 2023, 1)) + "\nnot json\n")
    rows = iter_snapshot(source)
    assert next(rows).paper_id == "x"
    with pytest.raises(ValueError, match=":2:"):
        next(rows)


def test_duplicate_and_crosslist(tmp_path):
    source = snapshot(tmp_path / "data.json", [record("x", 2023, 1)] * 2)
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(SCHEMA)
        assert ingest(db, source, settings(categories=("stat.ML",)))["outside_categories"] == 2
        with pytest.raises(ValueError, match="Duplicate"):
            ingest(db, source, settings(categories=("stat.ML",), category_mode="any"))


def test_synthetic_end_to_end(tmp_path):
    records = full_records()
    records.append(record("empty", 2026, 1, ""))
    source = snapshot(tmp_path / "data.json", records)
    output = tmp_path / "result"
    run(source, output, settings())
    manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["audit"]["selected_records"] == 39
    assert manifest["audit"]["empty_title"] == 1
    with closing(sqlite3.connect(output / "corpus.sqlite3")) as db:
        rows = list(comparison_rows(db, settings()))
        disappearing = next(r for r in rows if r["term"] == "neural model")
        assert disappearing["count_current"] == 0
        assert disappearing["count_previous"] == 12
        emerging = next(r for r in rows if r["term"] == "graph")
        assert emerging["count_current"] == 12  # Repetition is not term frequency.
        assert emerging["total_current"] == 12  # Empty text is excluded.
        assert emerging["current_start"] == "2025-03"
        assert emerging["previous_end"] == "2025-02"
        examples = matching_papers(db, "title", "graph", "2026-01", "2026-02", limit=1)
        assert len(examples) == 1
        assert examples[0]["id"] == "2026-01"
    from table_labels import read_comparisons

    assert next(read_comparisons(output / "comparisons.csv"))["field"] == "abstract"
    assert (output / "comparisons.csv").read_text(encoding="utf-8-sig").startswith("対象文章,")
    with pytest.raises(FileExistsError):
        run(source, output, settings())


def test_missing_month_is_not_zero(tmp_path):
    source = snapshot(tmp_path / "data.json", [record("x", 2026, 1)])
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(SCHEMA)
        ingest(db, source, settings())
        count_terms(db, settings())
        with pytest.raises(ValueError, match="Missing nonempty"):
            list(comparison_rows(db, settings()))


def test_rolling_window_excludes_earlier_and_unfinished_months(tmp_path):
    rows = full_records()
    rows.append(record("earlier", 2023, 1, "Seasonal topic"))
    rows.append(record("unfinished", 2026, 3, "Seasonal topic"))
    source = snapshot(tmp_path / "data.json", rows)
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(SCHEMA)
        ingest(db, source, settings())
        count_terms(db, settings())
        comparisons = list(comparison_rows(db, settings()))
        assert all(row["total_previous"] == 12 for row in comparisons)
        assert all(row["term"] != "seasonal" for row in comparisons)


def test_twelve_month_boundaries_and_history():
    assert period_months(2026, 10) == [f"2025-{m:02d}" for m in (11, 12)] + [
        f"2026-{m:02d}" for m in range(1, 11)]
    assert period_months(2026, 10, 1)[-1] == "2025-10"
    assert period_months(2026, 1)[0] == "2025-02"
    assert period_months(2026, 12)[0] == "2026-01"
    with pytest.raises(ValueError, match="three complete"):
        Settings(start_year=2024).validate()


def test_primary_math_oc_excludes_crosslisted_papers(tmp_path):
    crosslist = record("cross", 2026, 1)
    crosslist["categories"] = "stat.ML math.OC"
    source = snapshot(tmp_path / "data.json", [record("primary", 2026, 1), crosslist])
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(SCHEMA)
        audit = ingest(db, source, settings())
        assert audit["selected_records"] == 1
        assert audit["outside_categories"] == 1


def test_rolling_rate_uses_pooled_denominators():
    from plot_trends import rolling_rates

    window = period_months(2026, 2)
    denominators = {m: 1 for m in window}
    denominators[window[-1]] = 100
    rates = rolling_rates([window[-1]], {window[-1]: 1}, denominators)
    assert rates[0] == pytest.approx(10000 / 111)


def test_support_threshold_retains_declines(tmp_path):
    source = snapshot(tmp_path / "data.json", full_records())
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(SCHEMA)
        ingest(db, source, settings())
        count_terms(db, settings())
        threshold = Settings(cutoff_month=2, min_documents=12)
        assert any(row["term"] == "neural model" and row["count_current"] == 0
                   for row in comparison_rows(db, threshold))
        higher = Settings(cutoff_month=2, min_documents=13)
        assert list(comparison_rows(db, higher)) == []


def test_plot_smoke_on_synthetic_data(tmp_path, monkeypatch):
    monkeypatch.setenv("MPLBACKEND", "Agg")
    from plot_trends import plot_run

    rows = full_records()
    source = snapshot(tmp_path / "data.json", rows)
    output = tmp_path / "result"
    run(source, output, settings())
    figures = plot_run(output, top=1)
    assert (figures / "trends.png").read_bytes().startswith(b"\x89PNG")
    assert (figures / "trends.svg").is_file()
    selection = json.loads((figures / "selection.json").read_text(encoding="utf-8"))
    assert {row["term"] for row in selection["selected"]} == {"graph graph", "neural model"}
