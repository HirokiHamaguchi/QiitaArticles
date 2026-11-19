"""Conservative lexical features shared by counting and paper inspection."""

import re
import unicodedata


# Keep function words inside phrases: deleting them invents adjacency.
EDGE_STOPWORDS = frozenset(
    "a an and are as at be been by for from in into is it of on or that the "
    "their this to was we were with our using via".split()
)
SENTENCE_BOUNDARY = re.compile(r"[.!?;:]|\n\s*\n")
TOKEN = re.compile(r"[^\W_]+(?:[-'][^\W_]+)*", re.UNICODE)
MATH = re.compile(r"\$\$.*?\$\$|\$[^$]*\$|\\\(.*?\\\)|\\\[.*?\\\]", re.DOTALL)


def text_segments(text: str) -> list[list[str]]:
    """Preserve phrase boundaries and technical forms such as GPT-4 and 3D."""
    text = unicodedata.normalize("NFKC", text).casefold()
    text = text.translate(str.maketrans({"–": "-", "—": ".", "’": "'"}))
    # Replaced formulas and unknown TeX commands are boundaries, not bridges.
    text = MATH.sub(" . ", text)
    text = re.sub(r"\\[a-zA-Z]+", " . ", text)
    return [TOKEN.findall(part) for part in SENTENCE_BOUNDARY.split(text)]


def document_terms(text: str, n_values: tuple[int, ...] = (1, 2, 3)) -> set[tuple[int, str]]:
    """Return document presence, so repeated mentions count only once."""
    terms: set[tuple[int, str]] = set()
    for tokens in text_segments(text):
        for n in n_values:
            if n < 1:
                raise ValueError("n must be positive")
            for start in range(len(tokens) - n + 1):
                phrase = tokens[start : start + n]
                if phrase[0] in EDGE_STOPWORDS or phrase[-1] in EDGE_STOPWORDS:
                    continue
                if not any(character.isalpha() for token in phrase for character in token):
                    continue
                terms.add((n, " ".join(phrase)))
    return terms
