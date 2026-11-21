"""Spelling equivalence must preserve document counts and technical meaning."""

from term_normalization import normalized_bigrams, plural_aliases, spelling_segments
from generic_expressions import exclusion_reason, normalized_exclusions


def aliases_for(text):
    return plural_aliases({token for segment in spelling_segments(text) for token in segment})


def test_hyphens_and_plural_forms_share_one_document_presence():
    text = "Lower bounds. Lower bound. primal-dual methods. primal dual method."
    aliases = aliases_for(text)
    terms = normalized_bigrams(text, aliases)
    assert aliases == {"bounds": "bound", "methods": "method"}
    assert "lower bound" in terms and "lower bounds" not in terms
    assert "primal dual" in terms and "dual method" in terms
    assert normalized_bigrams("primal-dual methods", aliases) == normalized_bigrams("primal dual method", aliases)
    assert normalized_bigrams("positive-definite matrix", aliases) == normalized_bigrams("positive definite matrix", aliases)


def test_plural_candidate_must_exist_and_singular_s_words_survive():
    aliases = plural_aliases({"bounds", "analysis", "analysi", "bias", "bia", "adams", "adam",
                              "properties", "property", "matrices", "matrix"})
    assert aliases == {"matrices": "matrix", "properties": "property"}
    assert "bounds" not in aliases


def test_negation_formula_boundaries_and_model_names_are_preserved():
    for text in ("non-convex optimization", "non convex optimization", "nonconvex optimization"):
        terms = normalized_bigrams(text, {})
        assert "nonconvex optimization" in terms and "convex optimization" not in terms
    assert "strongly convex" not in normalized_bigrams("non-strongly-convex", {})
    assert "graph model" not in normalized_bigrams(r"graph $x$ model", {})
    assert "stochastic control" not in normalized_bigrams("stochastic and control", {})
    assert "gpt-4 model" in normalized_bigrams("GPT-4 model", {})


def test_generic_phrases_use_the_same_plural_normalization():
    words, phrases = normalized_exclusions({"properties": "property", "findings": "finding"})
    assert exclusion_reason("convergence property", words, phrases)
    assert exclusion_reason("theoretical finding", words, phrases)
    assert exclusion_reason("real world", words, phrases)
    aliases = plural_aliases({"ties", "tie", "ty", "axes", "ax"})
    assert aliases == {"ties": "tie"}
    assert plural_aliases({"sizes", "size", "prizes", "prize"}) == {"prizes": "prize", "sizes": "size"}
    assert exclusion_reason("allow us", words, phrases)
    assert exclusion_reason("convex et", words, phrases)
