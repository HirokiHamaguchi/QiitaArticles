"""Classify explicit uses of lower bounds with sentence-level phrase rules.

Rules describe observable expressions, not a paper's uniquely determined main
contribution. There are no distance scores or paper-specific label overrides.
"""

from collections import Counter
import re

from .text_processing import MATH, normalized_bigrams, spelling_segments


PURPOSES = {
    "derive": ("下界の導出・改善", "`prove/derive/establish … lower bound`, `new/improved lower bound`"),
    "attain": ("手法・上界の最適性・性能評価", "`match/achieve/attain … lower bound`"),
    "use": ("下界の計算・利用", "`compute/use … lower bound`, `lower bound computation`"),
    "context": ("背景・仮定・補助評価", "`known/existing lower bound`, 変数・ステップ幅の下限など"),
}
LOWER = r"\blower bounds?\b"
PROOF = r"\b(?:prov(?:e|es|ing)|establish(?:es|ing)?|deriv(?:e|es|ing)|obtain(?:s|ing)?|provid(?:e|es|ing)|present(?:s|ing)?|giv(?:e|es|ing)|show(?:s|ing)?|construct(?:s|ing)?|develop(?:s|ing)?|improv(?:e|es|ing)|sharpen(?:s|ing)?|strengthen(?:s|ing)?)\b"
MATCH = r"\b(?:match(?:es|ed|ing)?|achiev\w*|attain\w*|meet\w*)\b"
USE = r"\b(?:comput(?:e|es|ed|ing|ation)|calculat\w*|evaluat\w*|certif\w*|us(?:e|es|ed|ing)|utiliz\w*|exploit\w*)\b"
OTHER_OBJECT = r"\b(?:algorithm|method|rate|upper bound|guarantee|convergence|estimator)\w*\b"
CLAUSE_LINK = r"\b(?:that|which|whereas|while|not|cannot)\b"
REFERENCE = r"\b(?:known|existing|previous|prior|classical|literature)\b"
AUXILIARY = (
    r"\b(?:variable|parameter)\w* lower bounds?\b"
    r"|lower bounds? (?:on|for|of) (?:the |a |positive |adopted |accepted )*"
    r"(?:step sizes?|stepsizes?|coefficients?|parameters?)\b"
    r"|variables? (?:are |is )?fixed at their lower bounds?\b"
)
VALUE_USE = (
    r"\b(?:lower bound computation|affine lower bounds?"
    r"|relaxation based lower bounds?"
    r"|lower bounds? (?:on|for|of) (?:the )?(?:global (?:optimum|minimum)|optimal (?:value|objective|system cost)|minimum of|objective value)\b"
    r"|(?:improved )?values? (?:for|of) lower bounds?"
    r"|lower bounds? (?:is|are) (?:computed|calculated|certified|used)"
    r"|(?:relaxations?|underestimators?|semidefinite programs?|semidefinite programming) [^.]*?"
    r"(?:provid\w*|yield\w*|generat\w*|produc\w*) [^.]*?" + LOWER
    + r"|lower bounds? [^.]*?\b(?:branch and bound|solver|relaxation|underestimator)\w*\b)"
)


def sentences(abstract):
    # Physical line wrapping is not a sentence boundary. Keep decimals and
    # arXiv IDs intact when separating sentences for the phrase rules.
    joined = re.sub(r"\s+", " ", abstract).strip()
    return re.split(r"(?<=[.!?])\s+(?=[A-Z])", joined)


def negated(prefix):
    # "Not only" is additive; an actual negated claim must not become evidence.
    prefix = prefix.replace("not only", "")
    return bool(re.search(r"\b(?:not|never|cannot|can't|unable to|fails? to)\b", prefix)
                or re.search(r"\bno\s*$", prefix))


def classify_purposes(abstract, aliases):
    """Return matched rules, original sentences, and normalized expressions."""
    evidence = []
    context = []
    mentions = []

    def record(label, rule, match, source):
        target = context if label == "context" else evidence
        item = dict(label=label, rule=rule, match=match, sentence=source)
        if item not in target:
            target.append(item)

    for source in sentences(abstract):
        # Mask formulas before the common tokenizer so a formula between a
        # verb and its object neither breaks the relation nor adds keywords.
        segments = spelling_segments(MATH.sub(" mathvalue ", source))
        for segment in segments:
            text = " ".join(aliases.get(token, token) for token in segment)
            if not re.search(LOWER, text):
                continue
            if source not in mentions:
                mentions.append(source)
            auxiliary = re.search(AUXILIARY, text)
            if auxiliary:
                record("context", "auxiliary", auxiliary.group(), source)
                continue
            new = re.search(r"\b(?:new|novel|improved|sharper|stronger|tightened) (?:[a-z]+ )*?" + LOWER, text)
            if new and not negated(text[:new.start()]) and not re.search(r"\b(?:algorithm|method|rate|upper|known|previous|existing)\b", new.group()):
                record("derive", "new_bound", new.group(), source)
            own = re.search(r"\bour lower bounds?\b", text)
            if own and not negated(text[:own.start()]):
                record("derive", "own_bound", own.group(), source)
            direct = re.search(r"\b(?:a|our) matching (?:[a-z]+ )*?" + LOWER + "|" + LOWER + r" (?:shows?|establishes?|holds?)\b", text)
            if direct and not negated(text[:direct.start()]) and not re.search(REFERENCE, text[:direct.start()] + direct.group()):
                record("derive", "bound_assertion", direct.group(), source)
            joint = re.search(r"\bmatching upper and lower bounds?\b", text)
            if joint and not re.search(REFERENCE + r"|\b(?:not|no)\b", text):
                for label in ("derive", "attain"):
                    record(label, "matching_pair", joint.group(), source)

            for action in re.finditer(PROOF, text):
                if negated(text[:action.start()]):
                    continue
                # An active proof claim must be attributed to the authors;
                # otherwise a literature-summary sentence can look identical.
                if not re.search(r"\b(?:we|our|this paper|this work)\b", text[:action.start()]):
                    continue
                bound = re.search(LOWER, text[action.end():])
                if bound is None:
                    continue
                obj = text[action.end():action.end() + bound.start()]
                # A proof of a rate/method matching a bound is an upper-bound
                # claim, not a proof whose object is the lower bound itself.
                if re.search(OTHER_OBJECT + "|" + CLAUSE_LINK, obj):
                    continue
                if re.search(REFERENCE, obj) and not re.search(r"improv|sharpen|strengthen", action.group()):
                    continue
                if re.search(MATCH, obj) and not re.fullmatch(r"\s*(?:a |an |the |nearly |almost |tight |new |corresponding )*matching\s+", obj):
                    continue
                record("derive", "prove_bound", text[action.start():action.end() + bound.end()], source)
            passive = re.search(LOWER + r" (?:is|are|was|were|has been|have been) (?:also |then |further |rigorously )*(?:proved|established|derived|obtained|shown|improved)\b", text)
            if passive and not negated(text[:passive.start()]) and not re.search(REFERENCE, text):
                record("derive", "passive_proof", passive.group(), source)

            for action in re.finditer(MATCH, text):
                prefix = text[:action.start()]
                bound = re.search(LOWER, text[action.end():])
                if bound is None or re.search(LOWER, prefix):
                    continue
                obj = text[action.end():action.end() + bound.start()]
                if re.search(r"\b(?:not|cannot|could|would|fails?)\b", prefix + obj):
                    continue
                if re.search(OTHER_OBJECT + "|" + CLAUSE_LINK, obj):
                    continue
                # Determiner + matching/matched is adjectival, as in 'a matching
                # lower bound' or 'the matched case', not a method attaining it.
                if action.group() in {"matching", "matched"} and (not prefix.strip() or re.search(r"\b(?:a|an|the|new|our|tight|corresponding)\s*$", prefix)):
                    continue
                if action.group() == "matching":
                    proofs = list(re.finditer(PROOF + r"|\b(?:proved|established|derived|obtained|provided|shown|constructed)\b", prefix))
                    if proofs and not re.search(OTHER_OBJECT, prefix[proofs[-1].end():]):
                        continue
                record("attain", "attain_bound", text[action.start():action.end() + bound.end()], source)

            for action in re.finditer(USE, text):
                if negated(text[:action.start()]):
                    continue
                bound = re.search(LOWER, text[action.end():])
                if bound is None:
                    continue
                obj = text[action.end():action.end() + bound.start()]
                if re.search(OTHER_OBJECT + "|" + CLAUSE_LINK + "|" + PROOF + "|" + MATCH, obj):
                    continue
                if re.search(r"\b(?:has|have|is|are|requires?|needs?)\b", obj):
                    continue
                record("use", "compute_or_use_bound", text[action.start():action.end() + bound.end()], source)
            value_use = re.search(VALUE_USE, text)
            if value_use and not re.search(r"\blower bounds? on (?:the )?(?:complexity|number|iterations?)\b", text):
                record("use", "bound_value_or_model", value_use.group(), source)
            if re.search(REFERENCE + r"|\b(?:assume|assuming|given|available)\b", text):
                record("context", "reference_or_assumption", text, source)

    # This row means background/auxiliary expressions only; it must not swallow
    # an algorithm explicitly attaining the same known bound elsewhere.
    if not evidence:
        evidence = context
    return dict(labels=sorted({item["label"] for item in evidence}), evidence=evidence, mentions=mentions)


def summarize_purposes(papers, aliases, windows):
    """Summarize already filtered papers using the TOP100 comparison windows."""
    periods = [[paper for paper in papers if paper.submitted.strftime("%Y-%m") in window
                and paper.abstract.strip()] for window in windows]
    lower_papers = [[paper for paper in period
                     if "lower bound" in normalized_bigrams(paper.abstract, aliases)]
                    for period in periods]
    counts = Counter()
    unmatched = 0
    for paper in lower_papers[0]:
        labels = classify_purposes(paper.abstract, aliases)["labels"]
        counts.update(labels)
        unmatched += not labels
    return dict(
        documents=[len(period) for period in periods],
        lower_bound_documents=[len(period) for period in lower_papers],
        purpose_counts=dict(counts), unmatched=unmatched,
    )
