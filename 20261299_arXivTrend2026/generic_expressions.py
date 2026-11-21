"""Editable negative rules for screening English research bigrams."""

from term_normalization import normalized_bigrams


# These lexical rules remove writing conventions, not words from the text.
# Filtering after n-gram extraction preserves adjacency and document counts.
# Do not exclude technical words such as bound, convexity, control or learning.
GENERIC_WORDS = frozenset("""
    allow allows allowing us et also although another any approach approaches because been being between both
    broad but can cannot certain class classes demonstrate demonstrated demonstrates
    derive derived derives develop developed develops do does each either establish
    established establishes every existing experiment experiments extensive few
    findings first framework frameworks further furthermore general given has have
    hence here however illustrate illustrated illustrates improve improved improves
    include included includes including introduce introduced introduces investigate
    investigated investigates its itself main many may method methods moreover most
    much need neither new next non novel not numerical only other otherwise over own
    paper papers particularly present presented presents previous previously problem
    problems propose proposed proposes prove proved proves provide provided provides
    rather recent recently require required requires requiring result results retain
    retaining same several show shown shows significant significantly simulations
    some standard studies study such sufficiently suitable than then there therefore
    these they those through thus together two under unlike various very where
    whereas whether which while whose will without would yet
""".split())

# Topic-neutral mathematical scaffolding is explicit rather than an expansive
# ban on technical tokens: e.g. value function and error bound must survive.
GENERIC_PHRASES = frozenset({
    "computational efficiency", "computational complexity", "computational cost",
    "computational costs", "cost function", "cost functions", "objective function",
    "objective functions", "objective value", "objective values", "optimal solution",
    "optimal solutions", "convergence analysis", "convergence properties",
    "convergence rate", "convergence rates", "global convergence", "local convergence",
    "high probability", "finitely many", "finite number", "logarithmic factors",
    "uniformly bounded", "uniformly over", "regularity assumptions", "weak assumptions",
    "wide range",
    "widely used", "et al",
    "well known", "real world", "large scale",
    "best known", "special case", "even when", "mild assumption", "sequence generated",
})


def normalized_exclusions(aliases):
    words = frozenset(aliases.get(word, word) for word in GENERIC_WORDS)
    phrases = frozenset(term for phrase in GENERIC_PHRASES
                        for term in normalized_bigrams(phrase, aliases))
    return words, phrases


def exclusion_reason(term: str, words=GENERIC_WORDS, phrases=GENERIC_PHRASES) -> str:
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
