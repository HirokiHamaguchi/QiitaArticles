"""Text preprocessing, spelling normalization and configured exclusion rules."""

import re
import unicodedata

from .analysis_config import (
    CONTROL_PHRASES, EDGE_STOPWORDS, GENERIC_PHRASES, GENERIC_WORDS,
    IRREGULAR, UNCHANGED,
)


SENTENCE_BOUNDARY = re.compile(r"[.!?;:]|\n\s*\n")
TOKEN = re.compile(r"[^\W_]+(?:[-'][^\W_]+)*", re.UNICODE)
MATH = re.compile(r"\$\$.*?\$\$|\$[^$]*\$|\\\(.*?\\\)|\\\[.*?\\\]", re.DOTALL)
PATTERNS = {phrase: re.compile(r"\b" + re.escape(phrase) + r"s?\b") for phrase in CONTROL_PHRASES}
ANY_CONTROL = re.compile(r"\b(?:" + "|".join(re.escape(phrase) + "s?" for phrase in CONTROL_PHRASES) + r")\b")


def text_segments(text: str) -> list[list[str]]:
    """Preserve phrase boundaries and technical forms such as GPT-4 and 3D."""
    text = unicodedata.normalize("NFKC", text).casefold()
    text = text.translate(str.maketrans({"–": "-", "—": ".", "’": "'"}))
    # Replaced formulas and unknown TeX commands are boundaries, not bridges.
    text = MATH.sub(" . ", text)
    text = re.sub(r"\\[a-zA-Z]+", " . ", text)
    return [TOKEN.findall(part) for part in SENTENCE_BOUNDARY.split(text)]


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


def control_hits(title, abstract):
    texts = [" . ".join(" ".join(segment) for segment in spelling_segments(text))
             for text in (title, abstract)]
    # Most papers do not match: avoid fourteen full scans in that common case.
    if not any(ANY_CONTROL.search(text) for text in texts):
        return []
    return [phrase for phrase, pattern in PATTERNS.items() if any(pattern.search(text) for text in texts)]


def normalized_exclusions(aliases):
    words = frozenset(aliases.get(word, word) for word in GENERIC_WORDS)
    phrases = frozenset(term for phrase in GENERIC_PHRASES
                        for term in normalized_bigrams(phrase, aliases))
    return words, phrases


def exclusion_reason(term: str, words, phrases) -> str:
    tokens = term.split()
    if len(tokens) != 2:
        return "2-gram以外"
    matched = sorted(set(tokens) & words)
    if matched:
        return "一般表現の語: " + ", ".join(matched)
    if term in phrases:
        return "話題を特定しにくい定型句"
    if any(not any(character.isalpha() for character in token) for token in tokens):
        return "数値だけの構成語"
    return ""
