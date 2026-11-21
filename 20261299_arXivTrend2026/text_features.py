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
