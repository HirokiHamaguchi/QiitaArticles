"""Count ranking, document deduplication and unchanged selection rules."""

from datetime import date

import pytest

from compact_analysis import prepare_snapshot, rank_terms, write_summary
from snapshot_io import Paper, Settings
from test_snapshot_io import record, snapshot


def test_ranking_uses_current_counts_even_when_year_on_year_change_is_negative():
    settings = Settings(complete_through=date(2026, 10, 31), source_note="test")
    papers = [Paper(str(i), date(2026, 1, 1), "", "Graph models. Graph model.", ("math.OC",)) for i in range(3)]
    papers += [Paper(f"p{i}", date(2025, 1, 1), "", "Graph model", ("math.OC",)) for i in range(5)]
    papers += [Paper(f"r{i}", date(2026, 1, 1), "", "Neural network", ("math.OC",)) for i in range(2)]
    rows, audit, totals, windows = rank_terms(papers, {"models": "model"}, settings, top=2, minimum=1)
    assert totals == [5, 5]
    assert rows[0] == {"順位": 1, "語句": "graph model", "直近12か月件数": 3, "直前12か月件数": 5, "件数差": -2}
    assert rows[1]["語句"] == "neural network" and rows[1]["件数差"] == 2
    assert len(audit) == 2
    with pytest.raises(ValueError, match="cannot fill"):
        rank_terms(papers, {}, settings, top=100, minimum=20)


def test_prepare_preserves_eess_and_excludes_control_text(tmp_path):
    records = [record(f"{year}-{month}", year, month, "Graph bounds. Graph bound")
               for year in range(2023, 2027)
               for month in range(1, (10 if year == 2026 else 12) + 1)]
    records[-1]["categories"] = "math.OC eess.SY"
    excluded = record("excluded", 2026, 10, "Feedback control")
    crosslist = record("crosslist", 2026, 10, "Graph bound")
    crosslist["categories"] = "cs.LG math.OC"
    settings = Settings(start_year=2023, complete_through=date(2026, 10, 31), source_note="test")
    source = snapshot(tmp_path / "snapshot.jsonl", [*records, excluded, crosslist])
    papers, aliases, raw, monthly, omitted = prepare_snapshot(source, settings)
    assert len(papers) == sum(monthly.values()) == 46
    assert sum(raw.values()) == 47 and len(omitted) == 1
    assert any("eess.SY" in p.categories for p in papers)
    assert aliases["bounds"] == "bound"
    rows, _, totals, windows = rank_terms(papers, aliases, settings, top=1, minimum=1)
    assert totals == [12, 12] and rows[0]["直近12か月件数"] == 12
    report = tmp_path / "summary.md"
    write_summary(report, totals, windows, monthly, len(omitted))
    text = report.read_text(encoding="utf-8")
    assert "![" in text and "graph bound" not in text and "| ---" not in text
    records.append(records[0])
    source = snapshot(source, records)
    with pytest.raises(ValueError, match="Duplicate"):
        prepare_snapshot(source, settings)
