"""Editable analysis scope, ranking limits and lexical rules.

Categories and period are shared by acquisition and analysis.
Request settings stay in metadata.py; plotting styles in plot_overview.py.
"""

from pathlib import Path


CATEGORIES = ("math.OC", "cs.DS")  # Both entry points process these sequentially.
CONTROL_CATEGORIES = frozenset({"math.OC"})
START_YEAR = 2020
TARGET_YEAR = 2026
CUTOFF_MONTH = 10  # Last complete month; compare two non-overlapping 12-month periods.
END_MONTH = f"{TARGET_YEAR:04d}-{CUTOFF_MONTH:02d}"
ROOT = Path(__file__).resolve().parent.parent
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
    allow allowing allows also although another any approach approaches because been being between
    both broad but can cannot certain class classes demonstrate demonstrated demonstrates derive
    derived derives develop developed develops do does each either establish established establishes
    et every existing experiment experiments extensive few findings first framework frameworks
    further furthermore general given has have hence here however illustrate illustrated illustrates
    improve improved improves include included includes including introduce introduced introduces
    investigate investigated investigates its itself main many may method methods moreover most much
    need neither new next non not novel numerical only other otherwise over own paper papers
    particularly present presented presents previous previously problem problems propose proposed
    proposes prove proved proves provide provided provides rather recent recently require required
    requires requiring result results retain retaining same several show shown shows significant
    significantly simulations some standard studies study such sufficiently suitable than then there
    therefore these they those through thus together two under unlike us various very where whereas
    whether which while whose will without would yet
""".split())

# Match topic-neutral phrases and incomplete n-grams, not technical tokens.
# Keep lower bound, polynomial time, running time and specific algorithm classes.
# Also retain the selected convergence/probability concepts and named models.
GENERIC_PHRASES = frozenset({
    "across all",
    "algorithm achieve",
    "algorithm achieving",
    "algorithm based",
    "algorithm must",
    "algorithm parameterized",
    "algorithm run",
    "algorithm running",
    "algorithm use",
    "all vertex",
    "based algorithm",
    "based optimization",
    "best known",
    "best possible",
    "bound hold",
    "bound showing",
    "bound up",
    "case time",
    "computational complexity",
    "computational cost",
    "computational costs",
    "computational efficiency",
    "convergence analysis",
    "convergence guarantee",
    "convergence properties",
    "cost function",
    "cost functions",
    "efficient algorithm",
    "et al",
    "even when",
    "extensively studied",
    "finite number",
    "finitely many",
    "function value",
    "hard even",
    "hard when",
    "high quality",
    "hold even",
    "improving upon",
    "independent interest",
    "input graph",
    "known algorithm",
    "known bound",
    "known lower",
    "known upper",
    "large scale",
    "least one",
    "logarithmic factors",
    "long standing",
    "maximum number",
    "mild assumption",
    "minimum number",
    "more generally",
    "near optimal",
    "no polynomial",
    "o n",
    "objective function",
    "objective functions",
    "objective value",
    "objective values",
    "open question",
    "optimal solution",
    "optimal solutions",
    "optimal up",
    "optimality condition",
    "optimization algorithm",
    "order oracle",
    "per iteration",
    "prior work",
    "programming algorithm",
    "regularity assumptions",
    "remained open",
    "rule out",
    "sequence generated",
    "solution quality",
    "special case",
    "sufficient condition",
    "technical contribution",
    "theoretical analysis",
    "theoretical guarantee",
    "time algorithm",
    "time approximation",
    "time bound",
    "time per",
    "time when",
    "total number",
    "trade off",
    "uniformly bounded",
    "uniformly over",
    "weak assumptions",
    "well known",
    "well studied",
    "when parameterized",
    "wide range",
    "widely used",
})
