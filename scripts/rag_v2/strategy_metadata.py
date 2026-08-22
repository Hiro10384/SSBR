"""Deterministic bilingual labels for functionalization, filler, and process strategies."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, Iterable

from .domain_ontology import aliases_for_entity, entity_ids_in_text


UNKNOWN_LABELS = {
    "",
    "unknown",
    "unknown functional group",
    "unknown functionalization",
    "未知",
    "未知官能团",
    "未知官能化",
    "未报告",
    "not reported",
    "-",
    "n/a",
}


@dataclass(frozen=True)
class StrategyMetadata:
    entity_id: str
    label_zh: str
    label_en: str
    strategy_type: str
    confidence: str
    reagent_zh: str = ""
    reagent_en: str = ""

    def label(self, locale: str) -> str:
        return self.label_zh if locale == "zh" else self.label_en

    def reagent(self, locale: str) -> str:
        return self.reagent_zh if locale == "zh" else self.reagent_en


STRATEGIES = (
    StrategyMetadata(
        "filler:in_situ_silica",
        "原位白炭黑分散策略",
        "in-situ silica dispersion strategy",
        "filler_strategy",
        "high",
        "TEOS/溶胶-凝胶前驱体；按文献可配合TESPT",
        "TEOS/sol-gel precursor; TESPT where supported by the source",
    ),
    StrategyMetadata(
        "filler:high_dispersion_silica",
        "高分散白炭黑策略",
        "high-dispersion silica strategy",
        "filler_strategy",
        "high",
    ),
    StrategyMetadata(
        "composition:styrene_content",
        "苯乙烯含量调控策略",
        "styrene-content control strategy",
        "composition_strategy",
        "high",
    ),
    StrategyMetadata(
        "process:reactive_mixing",
        "反应性混炼优化",
        "reactive-mixing optimization",
        "process_strategy",
        "medium",
    ),
    StrategyMetadata(
        "process:mixing_optimization",
        "混炼工艺优化",
        "mixing-process optimization",
        "process_strategy",
        "medium",
    ),
)


_STRATEGY_PATTERNS = {
    "composition:styrene_content": (
        r"苯乙烯(?:单元)?含量",
        r"\bstyrene content\b",
    ),
    "filler:in_situ_silica": (
        r"原位(?:生成|制备|白炭黑)",
        r"溶胶\s*[-—]?\s*凝胶",
        r"\bin[- ]?situ silica\b",
        r"\bsol[- ]?gel(?: derived)? silica\b",
    ),
    "filler:high_dispersion_silica": (
        r"高分散(?:性)?白炭黑",
        r"\bhigh(?:ly)?[- ]dispers(?:ed|ible) silica\b",
    ),
    "process:reactive_mixing": (
        r"反应性混炼",
        r"\breactive mixing\b",
    ),
    "process:mixing_optimization": (
        r"混炼(?:温度|工艺|条件).{0,24}(?:优化|影响|调控)",
        r"\bmixing (?:temperature|process|condition).{0,40}(?:optim|effect|control)",
    ),
}


_CANONICAL_LABELS = {
    "functionalization:amino": ("氨基官能化", "amino functionalization", "polymer_functionalization"),
    "functionalization:epoxy": ("环氧官能化", "epoxy functionalization", "polymer_functionalization"),
    "functionalization:carboxyl": ("羧基官能化", "carboxyl functionalization", "polymer_functionalization"),
    "functionalization:hydroxyl": ("羟基官能化", "hydroxyl functionalization", "polymer_functionalization"),
    "functionalization:siloxane": ("硅氧烷官能化", "siloxane functionalization", "polymer_functionalization"),
    "functionalization:dual_end": ("双端官能化", "dual-end functionalization", "polymer_functionalization"),
    "coupling:tespt": ("TESPT/Si69偶联策略", "TESPT/Si69 coupling strategy", "filler_coupling"),
    "coupling:tespd": ("TESPD偶联策略", "TESPD coupling strategy", "filler_coupling"),
    "coupling:si363": ("Si363偶联策略", "Si363 coupling strategy", "filler_coupling"),
    "coupling:silane": ("硅烷偶联策略", "silane coupling strategy", "filler_coupling"),
    "baseline:no_coupling": ("无偶联剂对照体系", "no-coupling-agent baseline", "baseline"),
}


def is_unknown_strategy(value: Any) -> bool:
    return str(value or "").strip().lower() in UNKNOWN_LABELS


def _metadata_values(metadata: Dict[str, Any], *keys: str) -> Iterable[str]:
    for key in keys:
        value = metadata.get(key)
        if isinstance(value, (list, tuple, set)):
            yield from (str(item) for item in value if item)
        elif value:
            yield str(value)


def infer_strategy_metadata(
    text: str,
    metadata: Dict[str, Any] | None = None,
) -> StrategyMetadata | None:
    """Infer a display strategy only when the source text explicitly supports it."""

    source = str(text or "")
    metadata = dict(metadata or {})
    for strategy in STRATEGIES:
        if any(re.search(pattern, source, re.IGNORECASE) for pattern in _STRATEGY_PATTERNS[strategy.entity_id]):
            return strategy

    tagged = list(_metadata_values(metadata, "indexed_entity_ids", "source_entity_ids"))
    tagged.extend(entity_ids_in_text(source))
    for entity_id in dict.fromkeys(tagged):
        labels = _CANONICAL_LABELS.get(entity_id)
        if not labels:
            continue
        aliases = aliases_for_entity(entity_id)
        if aliases and not any(re.search(re.escape(alias), source, re.IGNORECASE) for alias in aliases):
            continue
        return StrategyMetadata(entity_id, labels[0], labels[1], labels[2], "high")

    return None


def strategy_completeness_rank(label: Any, reagent: Any = "", degree: Any = "") -> int:
    """Return a deterministic display-order score; relevance remains the primary retrieval signal."""

    if is_unknown_strategy(label):
        return 0
    score = 2
    if not is_unknown_strategy(reagent):
        score += 1
    if not is_unknown_strategy(degree):
        score += 1
    return score
