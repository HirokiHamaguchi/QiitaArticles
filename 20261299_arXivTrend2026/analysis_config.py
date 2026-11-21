"""Editable analysis scope, ranking limits and lexical rules.

Categories and period are shared by acquisition and analysis.
Request settings stay in fetch_metadata.py; plotting styles in plot_overview.py.
"""

from pathlib import Path


CATEGORIES = ("math.OC", "cs.DS")  # Both entry points process these sequentially.
CONTROL_CATEGORIES = frozenset({"math.OC"})
START_YEAR = 2020
TARGET_YEAR = 2026
CUTOFF_MONTH = 10  # Last complete month; compare two non-overlapping 12-month periods.
END_MONTH = f"{TARGET_YEAR:04d}-{CUTOFF_MONTH:02d}"
ROOT = Path(__file__).resolve().parent
DATA_DIRS = {category: ROOT / "data" / f"{category.lower().replace('.', '-')}-{START_YEAR}-through-{END_MONTH}"
             for category in CATEGORIES}
RESULT_DIRS = {category: ROOT / "results" / f"{END_MONTH}-rolling12-{category.lower().replace('.', '-')}"
               for category in CATEGORIES}
TOP = 100
MIN_DOCUMENTS = 20


# Do not use control, system, stability or Lyapunov alone: they also occur in
# optimization algorithm analysis (e.g. control variates and Lyapunov proofs).
CONTROL_PHRASES = (
    "optimal control", "stochastic control", "feedback control", "model predictive control",
    "control system", "control theory", "controller", "controllability", "observability",
    "stabilization", "stabilisation", "hamilton jacobi bellman", "hjb", "linear quadratic regulator",
)


# Keep function words inside phrases: deleting them invents adjacency.
EDGE_STOPWORDS = frozenset(
    "a an and are as at be been by for from in into is it of on or that the "
    "their this to was we were with our using via".split()
)


# Avoid stripping singular words and technical names merely ending in s.
UNCHANGED = frozenset({"adams", "analysis", "axes", "bases", "basis", "bias", "chaos", "lens", "news", "series", "species",
                       "physics", "dynamics", "statistics", "mathematics", "economics", "mechanics"})
IRREGULAR = {"analyses": "analysis", "hypotheses": "hypothesis", "matrices": "matrix",
             "indices": "index", "vertices": "vertex"}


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

# Match topic-neutral phrases and incomplete n-grams, not technical tokens.
# Keep lower bound, polynomial time, running time and specific algorithm classes.
GENERIC_PHRASES = frozenset({
    "computational efficiency",
    "computational complexity",
    "computational cost",
    "computational costs",
    "cost function",
    "cost functions",
    "objective function",
    "objective functions",
    "objective value",
    "objective values",
    "optimal solution",
    "optimal solutions",
    "convergence analysis",
    "convergence properties",
    "convergence rate",
    "convergence rates",
    "global convergence",
    "local convergence",
    "high probability",
    "finitely many",
    "finite number",
    "logarithmic factors",
    "uniformly bounded",
    "uniformly over",
    "regularity assumptions",
    "weak assumptions",
    "wide range",
    "widely used",
    "et al",
    "well known",
    "large scale",
    "best known",
    "special case",
    "even when",
    "mild assumption",
    "sequence generated",
    "open question",
    "prior work",
    "independent interest",
    "well studied",
    "extensively studied",
    "long standing",
    "remained open",
    "best possible",
    "technical contribution",
    "more generally",
    "improving upon",
    "rule out",
    "efficient algorithm",
    "known algorithm",
    "input graph",
    "known bound",
    "known lower",
    "known upper",
    "theoretical analysis",
    "theoretical guarantee",
    "solution quality",
    "high quality",
    "minimum number",
    "maximum number",
    "total number",
    "least one",
    "across all",
    "all vertex",
    "time algorithm",
    "time approximation",
    "algorithm achieve",
    "algorithm achieving",
    "algorithm run",
    "algorithm running",
    "algorithm use",
    "algorithm must",
    "algorithm based",
    "based algorithm",
    "based optimization",
    "programming algorithm",
    "when parameterized",
    "algorithm parameterized",
    "no polynomial",
    "hard even",
    "hard when",
    "hold even",
    "bound hold",
    "bound showing",
    "time when",
    "time per",
    "case time",
    "optimal up",
    "bound up",
    "o n",
})
