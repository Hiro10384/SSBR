"""Domain query expansion and intent detection for SSBR retrieval."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Sequence


TERM_GROUPS: List[List[str]] = [
    ["DPHL", "1,1-二苯基己基锂", "1，1-二苯基己基锂", "1,1-二苯基已基锂", "二苯基己基锂"],
    ["白炭黑", "二氧化硅", "silica", "silica-filled", "silica reinforced", "SiO2", "SiO₂"],
    ["低滚阻", "低滚动阻力", "滚动阻力低", "rolling resistance", "low rolling resistance", "loss factor at 60", "60℃ tanδ 低", "tanδ@60°C 低", "tan delta 60"],
    ["高湿抓", "抗湿滑", "湿抓", "湿地抓地力", "wet grip", "high wet grip", "anti-slip", "0℃ tanδ 高", "tanδ@0°C 高", "tan delta 0"],
    ["双端", "两端", "α,ω", "alpha omega", "bifunctional", "双官能团"],
    ["环氧化 SSBR", "环氧化溶聚丁苯橡胶", "ESSBR", "epoxidized SSBR"],
    ["BEP", "no-VOC", "low VOC", "VOC-free", "双环氧丙基多硫化物", "bis(epoxypropyl) polysulfide"],
    ["氨基", "胺基", "amino", "DPE-NMe2", "DPE-NMe₂", "二甲氨基"],
    ["硅氧烷", "硅氧烷化", "甲氧基", "硅烷氧基", "siloxane", "methoxysilane", "trimethoxysilane", "methoxy silane", "TMOS", "TMPB", "PMHS", "VTPH", "VTFS"],
    ["星形", "star", "star-shaped", "star SSBR", "star polymer", "星形溶聚丁苯橡胶", "星型"],
    ["乙烯基", "vinyl", "high-vinyl", "high vinyl", "vinyl content"],
    ["POSS", "多面体低聚倍半硅氧烷", "polyhedral oligomeric silsesquioxane"],
]


def normalize_query(query: str) -> str:
    """Normalize user query text for cache keys and lexical matching."""

    text = (query or "").strip().lower()
    text = text.replace("δ", "delta")
    text = re.sub(r"[\u2010-\u2015]", "-", text)
    text = re.sub(r"\s+", " ", text)
    return text


def _contains_term(query: str, term: str) -> bool:
    if re.search(r"[A-Za-z0-9]", term):
        return term.lower() in query.lower()
    return term in query


def expand_terms(query: str) -> List[str]:
    """Return unique domain terms related to the query."""
    terms: List[str] = []
    seen = set()
    for group in TERM_GROUPS:
        if any(_contains_term(query, term) for term in group):
            for term in group:
                key = term.lower()
                if key not in seen:
                    seen.add(key)
                    terms.append(term)
    return terms


def expand_query(query: str) -> str:
    """Append domain synonyms without removing the original query."""
    extra = [term for term in expand_terms(query) if not _contains_term(query, term)]
    if not extra:
        return query
    return f"{query} {' '.join(extra)}"


@dataclass(frozen=True)
class QueryIntent:
    name: str
    expected_sources: Sequence[str]
    is_cross_kb: bool = False


def detect_query_intent(query: str) -> QueryIntent:
    lower = query.lower()
    cross_markers = ["综合", "比较", "对比", "三类", "期刊和学位", "三知识库", "cross-library", "journal and thesis", "journal thesis patent"]
    cn_thesis_markers = ["中文学位论文", "中文论文", "chinese thesis"]
    en_thesis_markers = ["英文学位论文", "英文论文", "english thesis", "english dissertation"]
    thesis_markers = ["学位论文", "论文", "封端", "dpHL".lower(), "poss", "偶联效率"]
    patent_markers = ["专利", "patent", "权利要求", "claims"]
    journal_markers = ["doi", "期刊", "bep", "ssbr-", "α,ω", "dpe-nme", "共凝聚", "纳米复合材料"]
    extended_markers = ["扩展库", "扩展文献", "extended", "补充文献", "外围文献"]
    if any(marker in lower for marker in cross_markers):
        return QueryIntent("cross_kb", ("journal", "thesis", "patent"), True)
    if any(marker in lower for marker in cn_thesis_markers):
        return QueryIntent("thesis_pure", ("thesis",))
    if any(marker in lower for marker in en_thesis_markers):
        return QueryIntent("thesis_pure", ("thesis",))
    if any(marker in lower for marker in patent_markers):
        return QueryIntent("patent_pure", ("patent",))
    if any(marker in lower for marker in extended_markers):
        return QueryIntent("legacy_extended", ("journal",))
    if any(marker in lower for marker in thesis_markers):
        return QueryIntent("thesis_pure", ("thesis",))
    if any(marker in lower for marker in journal_markers):
        return QueryIntent("journal_pure", ("journal",))
    return QueryIntent("general", ("journal", "thesis", "patent"), False)


def lexical_tokens(query: str) -> List[str]:
    terms = expand_terms(query)
    words = re.findall(r"[A-Za-z0-9_\-]+|[\u4e00-\u9fff]{2,}", query)
    output: List[str] = []
    seen = set()
    for item in [*terms, *words]:
        cleaned = item.strip()
        if not cleaned:
            continue
        key = cleaned.lower()
        if key not in seen:
            seen.add(key)
            output.append(cleaned)
    return output
