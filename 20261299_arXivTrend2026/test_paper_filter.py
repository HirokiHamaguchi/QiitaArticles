"""One title-or-abstract rule with no independent category exclusion."""

from paper_filter import control_hits, selected_paper
from snapshot_io import parse_paper
from test_snapshot_io import record


def test_specific_phrases_match_either_field_and_spelling():
    assert "optimal control" in control_hits("OPTIMAL-CONTROL methods", "")
    assert "model predictive control" in control_hits("An algorithm", "Model-predictive control systems.")
    assert "controller" in control_hits("", "Distributed controllers")
    assert not control_hits("An optimal algorithm", "A control variate and a Lyapunov proof for system identification.")
    assert not control_hits("optimal", "control")


def test_eess_is_allowed_but_control_abstract_is_rejected():
    r = record("a", 2026, 1, "Mirror descent")
    r["categories"] = "math.OC eess.SY"
    assert selected_paper(parse_paper(r))
    r["abstract"] = "Applications include optimal control."
    assert not selected_paper(parse_paper(r))
