"""One transparent exclusion rule on title and abstract, without category vetoes."""

import re

from run_analysis import selected_category
from term_normalization import spelling_segments


# Do not use control, system, stability or Lyapunov alone: they also occur in
# optimization algorithm analysis (e.g. control variates and Lyapunov proofs).
CONTROL_PHRASES = (
    "optimal control", "stochastic control", "feedback control", "model predictive control",
    "control system", "control theory", "controller", "controllability", "observability",
    "stabilization", "stabilisation", "hamilton jacobi bellman", "hjb", "linear quadratic regulator",
)
PATTERNS = {phrase: re.compile(r"\b" + re.escape(phrase) + r"s?\b") for phrase in CONTROL_PHRASES}
ANY_CONTROL = re.compile(r"\b(?:" + "|".join(re.escape(phrase) + "s?" for phrase in CONTROL_PHRASES) + r")\b")


def control_hits(title, abstract):
    texts = [" . ".join(" ".join(segment) for segment in spelling_segments(text))
             for text in (title, abstract)]
    # Most papers do not match: avoid fourteen full scans in that common case.
    if not any(ANY_CONTROL.search(text) for text in texts):
        return []
    return [phrase for phrase, pattern in PATTERNS.items() if any(pattern.search(text) for text in texts)]


def selected_paper(paper):
    return selected_category(paper.categories) and not control_hits(paper.title, paper.abstract)


def filter_settings():
    return {"fields": ["title", "abstract"], "exclude_if_any": list(CONTROL_PHRASES)}
