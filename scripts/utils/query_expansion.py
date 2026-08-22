"""English SSBR query expansion and intent classification."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Iterable, List, Sequence


TERM_GROUPS: Sequence[Sequence[str]] = (
    ("silica", "sio2", "si o2", "silicon dioxide", "white carbon black"),
    ("low rolling resistance", "rolling resistance", "low tan delta at 60 c", "low tan delta 60 c", "tan delta at 60 c"),
    ("wet grip", "wet skid", "wet traction", "high tan delta at 0 c", "tan delta at 0 c"),
    ("chain-end", "chain end", "alpha omega", "alpha,omega", "a,w", "bifunctional", "difunctional"),
    ("epoxidized ssbr", "epoxy-functionalized ssbr", "epoxy functionalized ssbr", "essbr"),
    ("dphl", "1,1-diphenylhexyllithium", "1,1 diphenylhexyllithium"),
    ("mptes", "3-mercaptopropyltriethoxysilane", "mercaptopropyl triethoxysilane"),
    ("mua", "mercaptoundecanoic acid", "11-mercaptoundecanoic acid", "carboxyl"),
    ("mpl", "3-mercaptopropanol", "mercaptopropanol", "hydroxyl"),
    ("ammo", "[3-(2-aminoethyl) aminopropyl] trimethoxy silane", "aminoethyl aminopropyl trimethoxy silane"),
    ("tespt", "bis(triethoxysilylpropyl) tetrasulfide"),
    ("tespd", "bis(triethoxysilylpropyl) disulfide"),
    ("si363", "si 363"),
    ("bep", "bis(epoxypropyl) polysulfide", "bis epoxypropyl polysulfide"),
    ("payne effect", "payne", "deltag", "ddeltag", "d delta g"),
    ("bound rubber", "bound-rubber"),
    ("s-sbr", "ssbr", "solution styrene butadiene rubber", "solution-polymerized styrene-butadiene rubber"),
)

BROAD_FUNCTIONALIZATION_TERMS: Sequence[str] = (
    "mptes",
    "alkoxysilane",
    "silane",
    "amino",
    "amine",
    "dpe-nme2",
    "epoxy",
    "epoxidized ssbr",
    "essbr",
    "carboxyl",
    "mua",
    "hydroxyl",
    "mpl",
    "bound rubber",
    "payne effect",
)


STOPWORDS = {
    "about",
    "after",
    "also",
    "and",
    "are",
    "can",
    "does",
    "for",
    "from",
    "give",
    "have",
    "how",
    "into",
    "the",
    "this",
    "that",
    "what",
    "when",
    "which",
    "with",
}


@dataclass(frozen=True)
class ExpandedQuery:
    """Expanded query representation used by dense and lexical retrieval."""

    original: str
    normalized: str
    terms: List[str] = field(default_factory=list)
    expanded_query: str = ""
    intent: str = "journal_pure"


def normalize_query(query: str) -> str:
    """Normalize user query text for cache keys and lexical matching."""

    text = (query or "").strip().lower()
    text = text.replace("δ", "delta")
    text = re.sub(r"[\u2010-\u2015]", "-", text)
    text = re.sub(r"\s+", " ", text)
    return text


def _compact(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def _token_terms(query: str) -> Iterable[str]:
    for token in re.findall(r"[a-z0-9][a-z0-9+\-']{2,}", query.lower()):
        if token not in STOPWORDS:
            yield token


def expand_query(query: str) -> ExpandedQuery:
    """Expand SSBR domain terms without changing the semantic intent."""

    normalized = normalize_query(query)
    compact_query = _compact(normalized)
    terms: List[str] = []

    def add(term: str) -> None:
        clean = normalize_query(term)
        if clean and clean not in terms:
            terms.append(clean)

    for term in _token_terms(normalized):
        add(term)

    for group in TERM_GROUPS:
        if any(_compact(alias) and _compact(alias) in compact_query for alias in group):
            for alias in group:
                add(alias)

    broad_functionalization_query = (
        any(term in normalized for term in ("functionalization", "functionalized", "functional group", "functional ssbr"))
        and any(term in normalized for term in ("silica", "sio2", "dispersion", "filler"))
    )
    if broad_functionalization_query:
        for term in BROAD_FUNCTIONALIZATION_TERMS:
            add(term)

    expanded_query = " ".join(terms) if terms else normalized
    return ExpandedQuery(
        original=query,
        normalized=normalized,
        terms=terms,
        expanded_query=expanded_query,
        intent=classify_query_intent(query),
    )


def lexical_tokens(query: str) -> List[str]:
    """Return stable lexical retrieval terms for the canonical FTS index.

    The English project keeps the structured :class:`ExpandedQuery` response
    used by its public tests and reranker, while the unified three-library
    retriever consumes this language-neutral token interface.
    """

    expanded = expand_query(query)
    output: List[str] = []
    seen = set()
    for item in [*expanded.terms, *_token_terms(expanded.normalized)]:
        cleaned = normalize_query(item)
        if not cleaned or cleaned in seen:
            continue
        seen.add(cleaned)
        output.append(cleaned)
    return output


def classify_query_intent(query: str) -> str:
    """Classify retrieval intent for source-aware candidate pooling."""

    text = normalize_query(query)
    has_thesis = any(term in text for term in ("thesis", "dissertation", "doctoral", "master's", "masters"))
    has_literature = any(term in text for term in ("journal", "paper", "literature", "direct-english", "doi", "sample"))
    has_compare = any(term in text for term in ("compare", "comparison", "versus", "vs", "trade-off", "trade off", "balance"))
    has_formula = any(term in text for term in ("formula", "formulation", "design", "recommend", "target", "recipe"))
    has_cross = any(term in text for term in ("extend the evidence", "combine", "synthesize", "across", "both", "cross-kb"))
    thesis_evidence_only = bool(
        re.search(r"\b(which|what|where|show|list)\s+thesis\s+evidence\b", text)
        or re.search(r"\b(thesis|dissertation)\s+evidence\b", text)
    )

    if has_formula:
        return "formula/design"
    if thesis_evidence_only and not has_literature and not has_cross:
        return "thesis_pure"
    if has_thesis and (has_literature or has_cross or has_compare):
        return "cross_kb"
    if has_compare or has_cross:
        return "comparison"
    if has_thesis:
        return "thesis_pure"
    return "journal_pure"


def query_targets_source(intent: str, source_type: str, knowledge_base: str = "") -> bool:
    """Return whether a source matches the query intent."""

    source_text = f"{source_type} {knowledge_base}".lower()
    is_thesis = "thesis" in source_text
    if intent == "thesis_pure":
        return is_thesis
    if intent == "journal_pure":
        return not is_thesis
    if intent in {"cross_kb", "comparison", "formula/design"}:
        return True
    return True
