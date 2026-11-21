"""Conservative spelling normalization before document-level bigram counting."""

import re

from text_features import EDGE_STOPWORDS, text_segments


# Avoid stripping singular words and technical names merely ending in s.
UNCHANGED = frozenset({"adams", "analysis", "axes", "bases", "basis", "bias", "chaos", "lens", "news", "series", "species",
                       "physics", "dynamics", "statistics", "mathematics", "economics", "mechanics"})
IRREGULAR = {"analyses": "analysis", "hypotheses": "hypothesis", "matrices": "matrix",
             "indices": "index", "vertices": "vertex"}


def spelling_segments(text):
    """Treat letter-to-letter hyphens as word boundaries; keep GPT-4 intact."""
    result = []
    for segment in text_segments(text):
        tokens = []
        for token in segment:
            # non-convex must not turn into convex optimization after splitting.
            token = re.sub(r"^non-(?=[a-z])", "non", token)
            tokens.extend(re.split(r"(?<=[a-z])-(?=[a-z])", token))
        joined = []
        index = 0
        while index < len(tokens):
            if tokens[index] == "non" and index + 1 < len(tokens):
                joined.append("non" + tokens[index + 1])
                index += 2
            else:
                joined.append(tokens[index])
                index += 1
        result.append(joined)
    return result


def plural_candidate(token):
    if token in UNCHANGED or len(token) <= 3:
        return token
    if token in IRREGULAR:
        return IRREGULAR[token]
    if token.endswith("ies") and len(token) > 4:
        return token[:-3] + "y"
    if token.endswith(("sses", "ches", "shes", "xes", "zzes")):
        return token[:-2]
    if token.endswith("s") and not token.endswith(("ss", "us", "is", "ics")):
        return token[:-1]
    return token


def plural_aliases(vocabulary):
    """Require both forms in the corpus rather than inventing unseen stems."""
    aliases = {}
    for token in sorted(vocabulary):
        candidate = plural_candidate(token)
        if candidate != token and candidate in vocabulary:
            aliases[token] = candidate
    return aliases


def normalized_bigrams(text, aliases):
    terms = set()
    for segment in spelling_segments(text):
        tokens = [aliases.get(token, token) for token in segment]
        for left, right in zip(tokens, tokens[1:]):
            if left in EDGE_STOPWORDS or right in EDGE_STOPWORDS:
                continue
            if any(character.isalpha() for character in left + right):
                terms.add(left + " " + right)
    return terms
