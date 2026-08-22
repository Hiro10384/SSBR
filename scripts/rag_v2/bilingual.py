"""Language-independent query and result contracts for the bilingual SSBR UI.

This module deliberately contains domain concepts and schemas, not answers.  It
normalizes equivalent user wording before retrieval and removes localized prose
when a result is compared across locales.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass
from typing import Any, Dict, Iterable, Mapping, Optional, Sequence, Tuple

from utils.retrieval_constraints import extract_explicit_entities


PARITY_SCHEMA_VERSION = "ssbr-bilingual-result-v2"

QA_TABLE_SCHEMA = (
    "rank",
    "literature_or_scheme",
    "source_type",
    "document_relevance",
    "evidence_preview",
)

COMPARISON_TABLE_SCHEMA = (
    "metric",
    "scheme_a_evidence",
    "scheme_b_evidence",
    "comparability",
    "current_conclusion",
    "conclusion_confidence",
)

FORMULA_TABLE_SCHEMA = (
    "parameter",
    "recommendation",
    "evidence_status",
    "evidence_grade",
    "applicability_and_limitations",
)


def _normalized_text(value: str) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).lower()
    text = text.replace("δ", " delta ")
    text = re.sub(r"[\u2010-\u2015_]", "-", text)
    text = re.sub(r"[^0-9a-z\u4e00-\u9fff@%+.,-]+", " ", text)
    return re.sub(r"\s+", " ", text).strip(" .,;:!?？。")


def _contains_any(text: str, aliases: Sequence[str]) -> bool:
    compact = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", text)
    for alias in aliases:
        normalized = _normalized_text(alias)
        if not normalized:
            continue
        compact_alias = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", normalized)
        # Latin domain tokens must match whole tokens.  Compact substring
        # matching would otherwise find ``tg`` across "wet grip" or ``essbr``
        # across the word boundary in "the SSBR".
        if re.fullmatch(r"[0-9a-z]+", normalized):
            if re.search(rf"(?<![0-9a-z]){re.escape(normalized)}(?![0-9a-z])", text):
                return True
            continue
        if normalized in text:
            return True
        if compact_alias and compact_alias in compact:
            return True
    return False


CONCEPT_ALIASES: Dict[str, Tuple[str, ...]] = {
    "silica": (
        "白炭黑",
        "白碳黑",
        "二氧化硅",
        "silica",
        "white carbon black",
        "silicon dioxide",
        "sio2",
        "si o2",
    ),
    "improve_dispersion": (
        "改善白炭黑分散性",
        "改善白碳黑分散性",
        "改善二氧化硅分散",
        "提高白炭黑分散",
        "分散性",
        "白炭黑分散",
        "improve silica dispersion",
        "improve the dispersion of silica",
        "dispersion of silica",
        "improve the dispersibility of white carbon black",
        "silica dispersion",
        "dispersibility",
    ),
    "wet_grip": (
        "湿地抓地力",
        "湿抓",
        "高湿抓",
        "抗湿滑",
        "wet grip",
        "wet traction",
        "wetland traction",
        "adhesion to wet surfaces",
        "wet surface adhesion",
        "wet skid",
    ),
    "rolling_resistance": (
        "滚动阻力",
        "低滚阻",
        "滚阻",
        "低滚动阻力",
        "rolling resistance",
        "low rolling resistance",
    ),
    "hydroxyl_functionalization": (
        "羟基官能化",
        "羟基改性",
        "端羟基",
        "羟基封端",
        "羟基化ssbr",
        "羟基官能化",
        "羟基封端",
        "hydroxyl functionalization",
        "hydroxyl-functionalized",
        "hydroxy-functionalized",
        "hydroxyl-terminated",
        "hydroxy terminated",
    ),
    "epoxy_functionalization": (
        "环氧官能化",
        "环氧化",
        "环氧改性",
        "环氧化ssbr",
        "环氧化溶聚丁苯橡胶",
        "环氧官能化",
        "环氧化 ssbr",
        "epoxy functionalization",
        "epoxy-functionalized",
        "epoxidized ssbr",
        "essbr",
    ),
    "payne_effect": ("payne 效应", "payne效应", "payne effect", "payne"),
    "glass_transition_temperature": (
        "玻璃化转变温度",
        "glass transition temperature",
        "glass-transition temperature",
        "tg",
    ),
}

STABLE_CONSTRAINT_ALIASES: Dict[str, Tuple[str, ...]] = {
    "amino_functionalization": (
        "氨基官能化",
        "含氨基官能化",
        "amino functionalization",
        "amino-functional",
    ),
    "voc_free": ("无 voc", "无voc", "voc-free", "no voc"),
    "dual_end_functionalization": ("双端基官能化", "dual-end functionalized"),
    "end_capping": ("封端", "端封", "end-capping", "end capping"),
    "poss": ("poss",),
    "essbr": ("essbr",),
    "bep": ("bep",),
    "low_tg": ("低 tg", "低tg", "low-tg", "low tg"),
    "siloxane_additive": ("硅氧烷添加剂", "siloxane additive"),
    "halosilane_end_capping": ("卤代硅烷端封", "halosilane end-capping"),
}

REQUEST_FACET_ALIASES: Dict[str, Tuple[str, ...]] = {
    "mechanism": (
        "机理",
        "作用机制",
        "如何作用",
        "mechanism",
        "mechanisms",
        "how do they act",
        "how does it act",
    ),
    "quantitative_effect": (
        "量化效果",
        "定量效果",
        "具体数值",
        "quantitative effect",
        "quantitative effects",
        "numeric effect",
    ),
    "process_conditions": (
        "封端条件",
        "反应条件",
        "工艺条件",
        "工艺窗口",
        "end-capping condition",
        "end-capping conditions",
        "reaction condition",
        "process condition",
        "process window",
        "process windows",
    ),
    "efficiency": (
        "封端效率",
        "官能化效率",
        "efficiency",
        "efficiencies",
        "end-capping efficiency",
        "end-capping efficiencies",
        "functionalization efficiency",
    ),
    "dynamic_performance": (
        "动态性能",
        "动态力学性能",
        "制动与滚阻",
        "制动/滚动阻力",
        "dynamic performance",
        "dynamic-performance",
        "braking/rolling-resistance",
        "braking and rolling resistance",
    ),
    "benefits": (
        "收益",
        "优势",
        "优点",
        "benefit",
        "benefits",
        "advantage",
        "advantages",
    ),
    "limitations": (
        "局限",
        "限制",
        "不足",
        "limitation",
        "limitations",
        "drawback",
        "drawbacks",
    ),
    "preparation": (
        "制备证据",
        "制备路线",
        "如何制备",
        "preparation evidence",
        "preparation route",
        "how to prepare",
        "synthesis evidence",
    ),
    "application": (
        "应用证据",
        "复合材料应用",
        "如何应用",
        "application evidence",
        "composite application",
        "how to use",
    ),
    "evidence_roles": (
        "分别提供了什么证据",
        "证据如何互补",
        "如何互补",
        "证据角色",
        "what evidence does each provide",
        "what evidence each provides",
        "evidence complement",
        "complement",
        "complement each other",
    ),
    "formulation_boundaries": (
        "配方边界",
        "关键工艺窗口",
        "权利要求边界",
        "formulation boundary",
        "formulation boundaries",
        "key process window",
        "claim boundary",
        "claim boundaries",
    ),
    "recommendation": (
        "推荐",
        "建议",
        "recommend",
        "recommended",
        "recommendation",
    ),
}


@dataclass(frozen=True)
class CanonicalQuery:
    """Stable, language-independent representation used by retrieval."""

    material: str
    filler: Optional[str]
    task: str
    target_properties: Tuple[str, ...]
    functionalizations: Tuple[str, ...]
    comparison_entities: Tuple[str, ...]
    concepts: Tuple[str, ...]
    retrieval_query: str
    source_scope: str = "all"
    explicit_entities: Tuple[str, ...] = ()
    stable_constraints: Tuple[str, ...] = ()
    request_facets: Tuple[str, ...] = ()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "material": self.material,
            "filler": self.filler,
            "task": self.task,
            "target_properties": list(self.target_properties),
            "functionalizations": list(self.functionalizations),
            "comparison_entities": list(self.comparison_entities),
            "concepts": list(self.concepts),
            "retrieval_query": self.retrieval_query,
            "source_scope": self.source_scope,
            "explicit_entities": list(self.explicit_entities),
            "stable_constraints": list(self.stable_constraints),
            "request_facets": list(self.request_facets),
        }

    @property
    def semantic_key(self) -> str:
        payload = json.dumps(self.to_dict(), ensure_ascii=True, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _matched_concepts(text: str) -> Tuple[str, ...]:
    return tuple(
        concept
        for concept, aliases in CONCEPT_ALIASES.items()
        if _contains_any(text, aliases)
    )


def _matched_stable_constraints(text: str) -> Tuple[str, ...]:
    return tuple(
        constraint
        for constraint, aliases in STABLE_CONSTRAINT_ALIASES.items()
        if _contains_any(text, aliases)
    )


def matched_request_facets(text: str) -> Tuple[str, ...]:
    """Return language-independent answer/retrieval facets in stable order."""

    normalized = _normalized_text(text)
    return tuple(
        facet
        for facet, aliases in REQUEST_FACET_ALIASES.items()
        if _contains_any(normalized, aliases)
    )


def _task_name(text: str, task_type: str, concepts: Iterable[str]) -> str:
    concept_set = set(concepts)
    if task_type == "compare" or _contains_any(
        text,
        (" vs ", "versus", "compare", "comparison", "对比", "比较"),
    ):
        return "comparison"
    if task_type == "design_formula" or _contains_any(text, ("配方", "formulation", "formula", "recipe")):
        return "formula_design"
    if task_type == "synthesize":
        return "synthesis"
    if "improve_dispersion" in concept_set:
        return "improve_dispersion"
    return "direct_lookup"


def _retrieval_query(
    task: str,
    concepts: Sequence[str],
    target_properties: Sequence[str],
    functionalizations: Sequence[str],
    stable_constraints: Sequence[str] = (),
    explicit_entities: Sequence[str] = (),
    request_facets: Sequence[str] = (),
) -> str:
    tokens = ["ssbr"]
    if "silica" in concepts:
        tokens.append("silica")
    if task in {"improve_dispersion", "synthesis"} and "improve_dispersion" in concepts:
        tokens.extend(("improve", "dispersion"))
    if task == "comparison":
        tokens.append("compare")
    if task == "formula_design":
        tokens.extend(("formula", "design"))
    if task == "synthesis":
        tokens.extend(("cross", "evidence", "synthesis"))
    for entity in functionalizations:
        tokens.extend(entity.replace("_", " ").split())
    labels = {
        "wet_grip": ("wet", "grip"),
        "rolling_resistance": ("rolling", "resistance"),
        "payne_effect": ("payne", "effect"),
        "glass_transition_temperature": ("glass", "transition", "temperature"),
    }
    for prop in target_properties:
        tokens.extend(labels[prop])
    for constraint in stable_constraints:
        tokens.extend(constraint.replace("_", " ").split())
    for facet in request_facets:
        tokens.extend(facet.replace("_", " ").split())
    for entity in explicit_entities:
        tokens.append(entity.split("::", 1)[-1])
    return " ".join(dict.fromkeys(tokens))


def canonicalize_query(query: str, task_type: str = "answer") -> CanonicalQuery:
    """Map bilingual SSBR wording to one deterministic query object."""

    text = _normalized_text(query)
    concepts = _matched_concepts(text)
    stable_constraints = _matched_stable_constraints(text)
    request_facets = matched_request_facets(text)
    explicit_entities = tuple(extract_explicit_entities(query))
    task = _task_name(f" {text} ", task_type, concepts)
    target_properties = tuple(
        concept
        for concept in (
            "wet_grip",
            "rolling_resistance",
            "payne_effect",
            "glass_transition_temperature",
        )
        if concept in concepts
    )
    functionalizations = tuple(
        concept
        for concept in ("hydroxyl_functionalization", "epoxy_functionalization")
        if concept in concepts
    )
    comparison_entities = functionalizations if task == "comparison" else ()
    retrieval_query = _retrieval_query(
        task,
        concepts,
        target_properties,
        functionalizations,
        stable_constraints,
        explicit_entities,
        request_facets,
    )
    if len(retrieval_query.split()) == 1 and text:
        # Unknown domain wording still uses the shared path.  It is retained only
        # when the deterministic ontology cannot produce a safer canonical term.
        retrieval_query = text
    return CanonicalQuery(
        material="SSBR",
        filler="silica" if "silica" in concepts else None,
        task=task,
        target_properties=target_properties,
        functionalizations=functionalizations,
        comparison_entities=comparison_entities,
        concepts=concepts,
        retrieval_query=retrieval_query,
        explicit_entities=explicit_entities,
        stable_constraints=stable_constraints,
        request_facets=request_facets,
    )


def _get(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, Mapping):
        return value.get(key, default)
    return getattr(value, key, default)


def _as_items(value: Any) -> Sequence[Any]:
    if value is None:
        return ()
    if isinstance(value, Mapping):
        nested = value.get("items")
        return tuple(nested) if isinstance(nested, (list, tuple)) else ()
    nested = getattr(value, "items", None)
    if isinstance(nested, (list, tuple)):
        return tuple(nested)
    return tuple(value) if isinstance(value, (list, tuple)) else ()


def _stable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, bool)):
        return value
    if isinstance(value, float):
        return round(value, 8)
    if isinstance(value, Mapping):
        return {str(key): _stable(value[key]) for key in sorted(value, key=str)}
    if isinstance(value, (list, tuple, set)):
        return [_stable(item) for item in value]
    if hasattr(value, "to_dict"):
        return _stable(value.to_dict())
    if hasattr(value, "__dict__"):
        return _stable(vars(value))
    return str(value)


def _documents(payload: Any) -> list[Dict[str, Any]]:
    output = []
    for rank, item in enumerate(_get(payload, "samples", ()) or (), 1):
        sample_id = str(_get(item, "sample_id", _get(item, "document_id", "")) or "")
        source_type = str(_get(item, "source_type", "journal") or "journal")
        output.append(
            {
                "rank": rank,
                "document_id": f"{source_type}::{sample_id}",
                "source_type": source_type,
                "ranking_score": round(
                    float(_get(item, "ranking_score", _get(item, "similarity", 0.0)) or 0.0),
                    8,
                ),
                "relevance": str(_get(item, "relevance", "") or ""),
            }
        )
    return output


def _evidence(payload: Any) -> list[Dict[str, Any]]:
    output = []
    for item in _as_items(_get(payload, "evidence_pool", None)):
        output.append(
            {
                "evidence_id": str(_get(item, "evidence_id", "") or ""),
                "document_id": str(
                    _get(item, "document_id", _get(item, "sample_id", "")) or ""
                ),
                "metric_name": str(_get(item, "metric_name", "") or ""),
                "value": _stable(_get(item, "value", None)),
                "unit": str(_get(item, "unit", "") or ""),
                "grade": str(_get(item, "grade", _get(item, "evidence_grade", "")) or ""),
                "conditions": _stable(_get(item, "conditions", {})),
                "claim_type": str(_get(item, "claim_type", "") or ""),
                "entity_ids": [
                    str(value)
                    for value in (_get(item, "entity_ids", []) or [])
                    if str(value)
                ],
                "evidence_categories": [
                    str(value)
                    for value in (_get(item, "evidence_categories", []) or [])
                    if str(value)
                ],
                "page": str(_get(item, "page", "") or ""),
            }
        )
    return output


def _derived_recommendations(evidence_items: Sequence[Mapping[str, Any]]) -> list[Dict[str, Any]]:
    recommendations: list[Dict[str, Any]] = []
    seen: set[str] = set()
    for item in evidence_items:
        for entity_id in item.get("entity_ids", []) or []:
            if not entity_id or entity_id in seen or entity_id.startswith("unresolved:"):
                continue
            seen.add(entity_id)
            recommendations.append(
                {
                    "entity_id": entity_id,
                    "status": "evidence_supported_candidate",
                    "evidence_ids": [item.get("evidence_id", "")],
                }
            )
    return recommendations


def _derived_comparison_rows(evidence_items: Sequence[Mapping[str, Any]]) -> list[Dict[str, Any]]:
    return [
        {
            "metric_name": item.get("metric_name", ""),
            "entity_ids": item.get("entity_ids", []),
            "value": item.get("value"),
            "unit": item.get("unit", ""),
            "evidence_id": item.get("evidence_id", ""),
        }
        for item in evidence_items
        if item.get("metric_name") or item.get("entity_ids")
    ]


def _derived_formulation(evidence_items: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    candidate_ids: list[str] = []
    evidence_ids: list[str] = []
    for item in evidence_items:
        if item.get("evidence_id"):
            evidence_ids.append(str(item["evidence_id"]))
        for entity_id in item.get("entity_ids", []) or []:
            if entity_id and not entity_id.startswith("unresolved:") and entity_id not in candidate_ids:
                candidate_ids.append(entity_id)
    return {
        "candidate_ids": candidate_ids,
        "evidence_ids": evidence_ids,
        "boundary": "experimental_validation_required",
    }


def _formula_decision_contract(
    analysis: Mapping[str, Any],
    validation: Mapping[str, Any],
) -> Dict[str, Any]:
    """Keep formula decisions in the bilingual fingerprint without localized prose."""
    candidates = list(analysis.get("candidates", []) or [])[:3]
    ranges = list(analysis.get("parameter_ranges", []) or [])
    return {
        "primary_candidate_id": candidates[0].get("candidate_id") if candidates else None,
        "alternative_candidate_ids": [item.get("candidate_id") for item in candidates[1:3]],
        "candidates": [
            {
                "candidate_id": item.get("candidate_id"),
                "priority": index + 1,
                "best_grade": item.get("best_grade"),
                "transfer_risk": item.get("transfer_risk"),
                "source_ids": sorted(item.get("source_ids", []) or []),
                "evidence_ids": list(item.get("evidence_ids", []) or []),
                "target_support": sorted(item.get("target_support", []) or []),
            }
            for index, item in enumerate(candidates)
        ],
        "parameter_ranges": [
            {
                key: item.get(key)
                for key in (
                    "parameter_id",
                    "kind",
                    "minimum",
                    "maximum",
                    "unit",
                    "material_family",
                    "source_count",
                    "value_count",
                    "source_ids",
                    "transfer_risk",
                )
            }
            for item in ranges
        ],
        "decision_coverage": _stable(analysis.get("decision_coverage", {})),
        "output_state": validation.get("formula_output_state", ""),
        "removed_claim_count": int(validation.get("removed_claim_count", 0) or 0),
        "range_derivation_status": validation.get("range_derivation_status", ""),
    }


def _table_schema(mode: str) -> list[str]:
    if mode == "compare":
        return list(COMPARISON_TABLE_SCHEMA)
    if mode in {"design_formula", "synthesize"}:
        return list(FORMULA_TABLE_SCHEMA)
    return list(QA_TABLE_SCHEMA)


def build_language_independent_result(
    query: str,
    payload: Any,
    mode: str = "answer",
) -> Dict[str, Any]:
    """Build the exact data compared by bilingual parity regression tests."""

    canonical = canonicalize_query(query, task_type=mode)
    evidence_items = _evidence(payload)
    recommendations = _get(payload, "recommendations", None)
    comparison_rows = _get(payload, "comparison_rows", None)
    formulation = _get(payload, "formulation", None)
    formula_analysis = _get(payload, "formula_analysis", None)
    formula_validation = _get(payload, "formula_validation", {}) or {}
    if mode == "design_formula" and formula_analysis is not None:
        formulation = _formula_decision_contract(formula_analysis, formula_validation)
    contract: Dict[str, Any] = {
        "schema_version": PARITY_SCHEMA_VERSION,
        "mode": mode,
        "query_concept": canonical.to_dict(),
        "retrieved_documents": _documents(payload),
        "evidence_items": evidence_items,
        "recommendations": _stable(
            recommendations if recommendations is not None else _derived_recommendations(evidence_items)
        ),
        "comparison_rows": _stable(
            comparison_rows if comparison_rows is not None else (
                _derived_comparison_rows(evidence_items) if mode == "compare" else []
            )
        ),
        "formulation": _stable(
            formulation if formulation is not None else (
                _derived_formulation(evidence_items)
                if mode in {"design_formula", "synthesize"}
                else {}
            )
        ),
        "confidence": _stable(_get(payload, "confidence", {})),
        "limitations": _stable(_get(payload, "limitations", [])),
        "citations": _stable(_get(payload, "citations", [])),
        "table_schema": _table_schema(mode),
    }
    fingerprint_payload = json.dumps(
        contract,
        ensure_ascii=True,
        sort_keys=True,
        separators=(",", ":"),
    )
    contract["parity_fingerprint"] = hashlib.sha256(
        fingerprint_payload.encode("utf-8")
    ).hexdigest()
    return contract
