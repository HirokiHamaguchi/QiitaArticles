"""Check claim direction rather than abstract-level keyword cooccurrence."""

from datetime import date
import importlib
from pathlib import Path
import sys

import pytest


sys.path.insert(0, str(Path(__file__).parents[2]))
summary = importlib.import_module("20261299_arXivTrend2026.src.lower_bound_purposes")
Paper = importlib.import_module("20261299_arXivTrend2026.src.analysis").Paper


@pytest.mark.parametrize("abstract, expected", [
    ("We prove a new lower bound matching the known upper bound.", {"derive"}),
    ("Our algorithm matches the known lower bound.", {"attain"}),
    ("Our algorithm matched the known lower bound.", {"attain"}),
    ("Our result resolves the matched case left open by existing lower bounds.", {"context"}),
    ("We prove our algorithm matches a known lower bound.", {"attain"}),
    ("We provide a matching lower bound.", {"derive"}),
    ("We provide matching upper and lower bounds.", {"derive", "attain"}),
    ("This matches the horizon dependence of established lower bounds.", {"attain"}),
    ("Previous work established matching lower bounds for many algorithm classes.", {"context"}),
    ("Our algorithm achieves performance nearly equivalent to the ideal oracle lower bound.", {"attain"}),
    ("We compute a valid lower bound.", {"use"}),
    ("We use a known lower bound to prove our result.", {"use"}),
    ("The variables are fixed at their lower bounds.", {"context"}),
    ("We derive lower bounds on the accepted stepsizes.", {"context"}),
    ("Known lower bounds remain open. We show convergence.", {"context"}),
    ("We do not prove a new lower bound.", set()),
    ("Our method does not match the lower bound.", set()),
    ("We do not compute a lower bound.", set()),
    ("The lower bound was proved in previous work.", {"context"}),
    ("We study convex and nonconvex stochastic optimization.", set()),
])
def test_explicit_claim_roles(abstract, expected):
    result = summary.classify_purposes(abstract, {})
    assert set(result["labels"]) == expected
    assert all(item["sentence"] in abstract for item in result["evidence"])


def test_separate_lower_and_upper_claims_keep_both_roles():
    abstract = "Our method matches a known lower bound. We also prove a new lower bound for another problem."
    assert set(summary.classify_purposes(abstract, {})["labels"]) == {"derive", "attain"}


def test_formula_length_does_not_change_the_verb_object_relation():
    short = "We establish a $x$ lower bound."
    long = "We establish a $" + "x+y+" * 300 + "x$ lower bound."
    assert summary.classify_purposes(short, {})["labels"] == summary.classify_purposes(long, {})["labels"] == ["derive"]


def test_hyphen_plural_and_line_wrapping_preserve_purposes():
    aliases = {"bounds": "bound"}
    texts = ["Our algorithm matches known lower bounds.", "Our algorithm matches known lower-bounds.",
             "Our algorithm matches known lower\nbounds."]
    assert all(summary.classify_purposes(text, aliases)["labels"] == ["attain"] for text in texts)


def test_lower_bound_extraction_excludes_boundary_and_bounded():
    aliases = {"bounds": "bound"}
    for text in ("lower bound", "lower bounds", "lower-bound", "lower\nbounds"):
        assert "lower bound" in summary.normalized_bigrams(text, aliases)
    for text in ("lower boundary", "lower bounded", "lower boundedness"):
        assert "lower bound" not in summary.normalized_bigrams(text, aliases)


def test_sentence_splitting_preserves_decimals_ids_and_wrapped_claims():
    abstract = "We prove a $1.5$ lower bound in arXiv:2610.12345.\nOur algorithm matches\nthe known lower bound."
    result = summary.classify_purposes(abstract, {})
    assert set(result["labels"]) == {"derive", "attain"}
    assert len(result["mentions"]) == 2


def test_summary_counts_documents_and_overlapping_purposes_in_the_same_windows():
    papers = [
        Paper("current", date(2026, 10, 1), "Current", "We prove a new lower-bound. "
              "Our algorithm matches known lower bounds. We derive another lower bound.", ("math.OC",)),
        Paper("unmatched", date(2026, 10, 2), "Open", "A lower bound remains open.", ("math.OC",)),
        Paper("boundary", date(2026, 10, 3), "Boundary", "We study a lower boundary.", ("math.OC",)),
        Paper("empty", date(2026, 10, 4), "Empty", " ", ("math.OC",)),
        Paper("previous", date(2025, 10, 1), "Previous", "We compute lower bounds.", ("math.OC",)),
        Paper("outside", date(2024, 10, 1), "Outside", "We prove a lower bound.", ("math.OC",)),
    ]
    result = summary.summarize_purposes(papers, {"bounds": "bound"}, [["2026-10"], ["2025-10"]])
    assert result["documents"] == [3, 1]
    assert result["lower_bound_documents"] == [2, 1]
    assert result["purpose_counts"] == {"derive": 1, "attain": 1}
    assert result["unmatched"] == 1
