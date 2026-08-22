"""Query planning for strict SSBR RAG v2 retrieval."""

from __future__ import annotations

import re
from typing import Any, Dict, List

from .query_expansion import expand_query
from .rag_v2_models import (
    PlannedSubquery,
    RetrievalPolicy,
    SourcePolicy,
    SSBRQueryPlan,
    SufficiencyProfile,
)


def _expanded_text(query: str) -> str:
    """Adapt either bilingual query-expansion API to planner text."""

    expanded = expand_query(query)
    return str(getattr(expanded, "expanded_query", expanded))


NUMERIC_TERMS = [
    "value", "number", "numeric", "MPa", "%", "Tg", "tan", "Payne",
    "数据", "数值", "多少", "范围", "最高", "最低", "提高", "降低",
]
MECHANISM_TERMS = ["mechanism", "why", "原因", "机理", "机制", "为什么", "如何影响"]
FORMULA_TERMS = ["formula", "design", "配方", "设计", "推荐", "目标性能"]
COMPARE_TERMS = ["compare", "comparison", "vs", "versus", "对比", "比较", "差异"]
SYNTHESIS_TERMS = ["synthesis", "trend", "综合", "趋势", "规律", "关系", "跨库"]
THESIS_TERMS = ["thesis", "dissertation", "学位论文", "论文"]
JOURNAL_TERMS = ["journal", "paper", "article", "期刊", "文献"]
PATENT_TERMS = ["patent", "专利", "权利要求", "claims"]
EXTENDED_TERMS = ["extended", "extension", "supplement", "扩展", "扩展文献", "补充文献"]

CN_THESIS_TERMS = ["chinese thesis", "中文学位论文", "中文论文"]
EN_THESIS_TERMS = ["english thesis", "english dissertation", "英文学位论文", "英文论文"]
CANONICAL_SOURCES = ["journal", "thesis", "patent"]

VALID_QUESTION_TYPES = {
    "direct_lookup",
    "mechanism_explanation",
    "numeric_evidence",
    "condition_extraction",
    "property_targeting",
    "formula_design",
    "comparison",
    "cross_kb_synthesis",
    "journal_only",
    "thesis_only",
    "patent_only",
    "abstention",
}


FIELD_QUERY_MAP = {
    "tensile_strength": ["tensile", "strength", "MPa", "拉伸强度"],
    "elongation": ["elongation", "伸长率", "断裂伸长"],
    "tg": ["Tg", "玻璃化"],
    "tan_delta_0c": ["tan", "0", "湿抓", "wet grip", "high wet grip", "anti-slip"],
    "tan_delta_60c": ["tan", "60", "滚阻", "rolling", "rolling resistance", "low rolling resistance"],
    "payne_effect": ["Payne", "分散"],
    "functionalization_degree": ["degree", "接枝", "官能化程度"],
    "functional_group": ["functional group", "官能团", "羟基", "环氧", "硅烷", "siloxane", "methoxysilane", "epoxidized"],
    "coupling_agent": ["coupling", "偶联剂", "Si69", "TESPT", "BEP", "no-VOC", "VOC-free"],
    "filler": ["silica", "silica-filled", "silica reinforced", "carbon black", "白炭黑", "炭黑", "填料"],
    "vinyl_content": ["vinyl", "high-vinyl", "high vinyl", "乙烯基"],
    "temperature": ["temperature", "温度", "℃", "°C"],
    "time": ["time", "时间"],
}


def _contains_any(text: str, terms: List[str]) -> bool:
    lower = text.lower()
    return any(term.lower() in lower for term in terms)


def _dedupe(items: List[str]) -> List[str]:
    seen: set[str] = set()
    output: List[str] = []
    for item in items:
        if item not in seen:
            output.append(item)
            seen.add(item)
    return output


def _explicit_entities(query: str) -> List[str]:
    entities: List[str] = []
    for source, sample_id in re.findall(
        r"\b(journal|thesis|patent)::(Journal-\d{3,}|Thesis-\d{3,}|Patent-\d{3,})\b",
        query,
        re.IGNORECASE,
    ):
        sequence = int(sample_id.rsplit("-", 1)[1])
        prefix = {
            "journal": "Journal",
            "thesis": "Thesis",
            "patent": "Patent",
        }[source.lower()]
        entities.append(f"{source.lower()}::{prefix}-{sequence:03d}")
    visible_patterns = {
        "journal": r"\bJournal-\d{3,}\b",
        "thesis": r"\bThesis-\d{3,}\b",
        "patent": r"\bPatent-\d{3,}\b",
    }
    for source, pattern in visible_patterns.items():
        for sample_id in re.findall(pattern, query, re.IGNORECASE):
            sequence = int(sample_id.rsplit("-", 1)[1])
            prefix = {
                "journal": "Journal",
                "thesis": "Thesis",
                "patent": "Patent",
            }[source]
            entities.append(f"{source}::{prefix}-{sequence:03d}")
    legacy_ids = re.findall(
        r"\b(?:CN_Thesis-\d{3,}|EN_Thesis-\d{3,}|SSBR-\d{3,}|THESIS-[A-Fa-f0-9]{8,}|EXT-[A-Fa-f0-9]{8,}|PATENT-[A-Fa-f0-9-]{8,}|(?:CN|EP|US|WO)[A-Z0-9]{6,})\b",
        query,
        re.IGNORECASE,
    )
    if legacy_ids:
        try:
            from canonical_library import resolve_document_identifier

            for legacy_id in legacy_ids:
                resolved = resolve_document_identifier(legacy_id)
                if resolved:
                    source, visible_id = resolved
                    source = {
                        "cn_thesis": "thesis",
                        "en_thesis": "thesis",
                        "extended": "journal",
                    }.get(source, source)
                    entities.append(f"{source}::{visible_id}")
        except (ImportError, FileNotFoundError, ValueError):
            pass
    return _dedupe(entities)


def _canonical_sources(values: List[str]) -> List[str]:
    output: List[str] = []
    for value in values:
        normalized = str(value).strip().lower()
        if normalized in {"cn_thesis", "en_thesis"}:
            output.append("thesis")
        elif normalized in {"extended", "extended_journal"}:
            output.append("journal")
        elif normalized in CANONICAL_SOURCES:
            output.append(normalized)
    return _dedupe(output)


def _preclassified_source_policy(constraints: Dict[str, Any]) -> SourcePolicy | None:
    rewrite = constraints.get("query_rewrite")
    if not isinstance(rewrite, dict):
        return None
    pre_plan = rewrite.get("pre_plan")
    if not isinstance(pre_plan, dict):
        return None
    policy = pre_plan.get("source_policy")
    if not isinstance(policy, dict):
        return None

    if isinstance(policy.get("allowed_sources"), list):
        raw_allowed = [
            str(item).strip().lower()
            for item in policy.get("allowed_sources", [])
            if str(item).strip()
        ]
        allowed = _canonical_sources(
            raw_allowed
        )
        expected = _canonical_sources(
            [str(item) for item in policy.get("expected_sources", []) if str(item).strip()]
        )
        if allowed:
            if (
                {"journal", "thesis"}.issubset(set(allowed))
                and any(
                    value in {"extended", "extended_journal"}
                    for value in raw_allowed
                )
            ):
                allowed = CANONICAL_SOURCES.copy()
            return SourcePolicy(
                allowed_sources=allowed,
                expected_sources=expected,
                min_per_source=int(policy.get("min_per_source", 0) or 0),
            )

    mode = str(policy.get("mode") or "any")
    mode_sources = {
        "journal_only": ["journal"],
        "thesis_only": ["thesis"],
        "cn_thesis_only": ["thesis"],
        "en_thesis_only": ["thesis"],
        "patent_only": ["patent"],
        "extended_only": ["journal"],
        "balanced": CANONICAL_SOURCES,
        "any": CANONICAL_SOURCES,
    }
    allowed_sources = mode_sources.get(mode, mode_sources["any"])
    expected_sources = allowed_sources if mode != "any" else []
    return SourcePolicy(
        allowed_sources=allowed_sources,
        expected_sources=expected_sources,
        min_per_source=1
        if mode in {
            "journal_only",
            "thesis_only",
            "cn_thesis_only",
            "en_thesis_only",
            "patent_only",
            "extended_only",
        }
        else 0,
    )


def _narrow_source_policy(preclassified: SourcePolicy, explicit_entities: List[str]) -> SourcePolicy:
    if not explicit_entities:
        return preclassified
    sources = _dedupe([item.split("::", 1)[0] for item in explicit_entities if "::" in item])
    if not sources:
        return preclassified
    return SourcePolicy(
        allowed_sources=sources,
        expected_sources=sources,
        min_per_source=1 if len(sources) > 1 else 0,
    )


def _required_fields(query: str, task_type: str) -> List[str]:
    fields: List[str] = []
    lower = query.lower()
    for field_name, aliases in FIELD_QUERY_MAP.items():
        if any(alias.lower() in lower for alias in aliases):
            fields.append(field_name)
    if task_type == "design_formula":
        for field in ["functional_group", "functionalization_degree", "filler", "tan_delta_0c", "tan_delta_60c", "tensile_strength"]:
            if field not in fields:
                fields.append(field)
    return fields


def _comparison_arms(query: str, constraints: Dict[str, Any]) -> List[str]:
    explicit = constraints.get("scheme_names")
    if explicit:
        return [str(item).strip() for item in explicit if str(item).strip()]
    document_arms = re.findall(
        r"\b(?:Journal|Thesis|Patent)-\d{3}\b",
        query,
        flags=re.IGNORECASE,
    )
    document_arms = _dedupe(document_arms)
    if len(document_arms) >= 2:
        return document_arms
    patterns = [
        r"(.+?)\s+(?:vs\.?|versus|对比|比较)\s+(.+)",
        r"(.+?)\s+(?:和|与|及)\s+(.+?)\s+(?:差异|区别|对比|比较)",
    ]
    for pattern in patterns:
        match = re.search(pattern, query, flags=re.IGNORECASE)
        if match:
            return [match.group(1).strip(" ，,;；"), match.group(2).strip(" ，,;；")]
    return []


class SSBRQueryPlanner:
    """Build executable, source-aware RAG v2 query plans."""

    def plan(self, query: str, task_type: str = "answer", constraints: Dict[str, Any] | None = None) -> SSBRQueryPlan:
        constraints = constraints or {}
        normalized_query = re.sub(r"\s+", " ", query.strip())
        inferred_question_type = self._question_type(normalized_query, task_type, constraints)
        locked_question_type = str(constraints.get("locked_question_type") or "")
        if locked_question_type in VALID_QUESTION_TYPES:
            question_type = locked_question_type
            type_lock_applied = locked_question_type != inferred_question_type
        else:
            question_type = inferred_question_type
            type_lock_applied = False
        fields = _required_fields(normalized_query, task_type)
        explicit_entities = _explicit_entities(normalized_query)
        source_policy = self._source_policy(normalized_query, question_type, explicit_entities)
        source_policy_origin = "recomputed"
        preclassified_source_policy = _preclassified_source_policy(constraints)
        if locked_question_type in VALID_QUESTION_TYPES and preclassified_source_policy is not None:
            source_policy = _narrow_source_policy(preclassified_source_policy, explicit_entities)
            source_policy_origin = "preclassified"
        retrieval_policy = self._retrieval_policy(question_type)
        profile = self._sufficiency_profile(question_type, fields, source_policy, constraints)
        subqueries = self._subqueries(
            normalized_query,
            task_type,
            question_type,
            fields,
            source_policy,
            constraints,
        )
        return SSBRQueryPlan(
            original_query=query,
            normalized_query=normalized_query,
            task_type=task_type,
            question_type=question_type,
            subqueries=subqueries,
            required_fields=fields,
            source_policy=source_policy,
            retrieval_policy=retrieval_policy,
            sufficiency_profile=profile,
            missing_constraints=self._missing_constraints(question_type, constraints, subqueries),
            explicit_entities=explicit_entities,
            diagnostics={
                "preclassified_question_type": constraints.get("preclassified_question_type", ""),
                "inferred_question_type": inferred_question_type,
                "final_question_type": question_type,
                "type_lock_applied": type_lock_applied,
                "required_fields": fields,
                "source_policy": source_policy.to_dict(),
                "source_policy_origin": source_policy_origin,
            },
        )

    def _question_type(self, query: str, task_type: str, constraints: Dict[str, Any]) -> str:
        if task_type == "design_formula" or _contains_any(query, FORMULA_TERMS):
            return "formula_design"
        if task_type == "compare" or _contains_any(query, COMPARE_TERMS) or constraints.get("scheme_names"):
            return "comparison"
        if task_type == "synthesize" or _contains_any(query, SYNTHESIS_TERMS):
            return "cross_kb_synthesis" if _contains_any(query, ["cross", "跨库", "期刊和", "文献和", "journal and thesis"]) else "property_targeting"
        if _contains_any(query, NUMERIC_TERMS):
            return "numeric_evidence"
        if _contains_any(query, MECHANISM_TERMS):
            return "mechanism_explanation"
        if _contains_any(query, ["condition", "条件", "工艺", "温度", "时间"]):
            return "condition_extraction"
        if _contains_any(query, PATENT_TERMS) or re.search(
            r"\b(?:CN|EP|US|WO)[A-Z0-9]{6,}\b", query, flags=re.IGNORECASE
        ):
            return "patent_only"
        if _contains_any(query, CN_THESIS_TERMS + EN_THESIS_TERMS):
            return "thesis_only"
        if _contains_any(query, THESIS_TERMS) and not _contains_any(query, JOURNAL_TERMS):
            return "thesis_only"
        if _contains_any(query, EXTENDED_TERMS) and not _contains_any(query, JOURNAL_TERMS + THESIS_TERMS):
            return "journal_only"
        if _contains_any(query, JOURNAL_TERMS) and not _contains_any(query, THESIS_TERMS):
            return "journal_only"
        return "direct_lookup"

    def _source_policy(self, query: str, question_type: str, explicit_entities: List[str]) -> SourcePolicy:
        if explicit_entities:
            sources = _dedupe([item.split("::", 1)[0] for item in explicit_entities])
            return SourcePolicy(allowed_sources=sources, expected_sources=sources, min_per_source=1 if len(sources) > 1 else 0)
        if question_type == "thesis_only":
            return SourcePolicy(
                allowed_sources=["thesis"],
                expected_sources=[],
                min_per_source=0,
            )
        if question_type == "patent_only":
            return SourcePolicy(allowed_sources=["patent"], expected_sources=["patent"], min_per_source=1)
        if question_type == "journal_only":
            return SourcePolicy(allowed_sources=["journal"], expected_sources=["journal"], min_per_source=1)
        if question_type in {"cross_kb_synthesis", "formula_design", "comparison"}:
            return SourcePolicy(
                allowed_sources=CANONICAL_SOURCES.copy(),
                expected_sources=CANONICAL_SOURCES.copy(),
                min_per_source=2,
            )
        if _contains_any(query, ["期刊和", "文献和", "journal and thesis", "cross-kb", "跨库"]):
            return SourcePolicy(
                allowed_sources=CANONICAL_SOURCES.copy(),
                expected_sources=CANONICAL_SOURCES.copy(),
                min_per_source=2,
            )
        return SourcePolicy(allowed_sources=CANONICAL_SOURCES.copy(), expected_sources=[], min_per_source=0)

    def _retrieval_policy(self, question_type: str) -> RetrievalPolicy:
        policies = {
            "numeric_evidence": RetrievalPolicy(40, 12, 0.8, 0.8, 1.4, require_field_index=True),
            "condition_extraction": RetrievalPolicy(32, 10, 0.8, 0.9, 1.2, require_field_index=True),
            "formula_design": RetrievalPolicy(56, 16, 0.9, 0.8, 1.3, require_field_index=True, require_source_balance=True),
            "comparison": RetrievalPolicy(36, 14, 0.9, 0.9, 1.1, require_field_index=True, require_source_balance=True),
            "cross_kb_synthesis": RetrievalPolicy(48, 16, 1.0, 0.9, 0.8, require_source_balance=True),
            "mechanism_explanation": RetrievalPolicy(32, 10, 1.2, 0.8, 0.4),
            "property_targeting": RetrievalPolicy(40, 12, 1.0, 0.9, 1.0, require_field_index=True),
            "thesis_only": RetrievalPolicy(28, 8, 1.0, 1.0, 0.8),
            "patent_only": RetrievalPolicy(28, 8, 1.0, 1.0, 0.8),
            "journal_only": RetrievalPolicy(28, 8, 1.0, 1.0, 0.8),
            "abstention": RetrievalPolicy(0, 0, 0.0, 0.0, 0.0),
        }
        return policies.get(question_type, RetrievalPolicy(28, 8, 1.0, 1.0, 0.5))

    def _sufficiency_profile(
        self,
        question_type: str,
        fields: List[str],
        source_policy: SourcePolicy,
        constraints: Dict[str, Any],
    ) -> SufficiencyProfile:
        if question_type == "numeric_evidence":
            return SufficiencyProfile(require_numeric_evidence=True, min_supporting_items=1)
        if question_type == "comparison":
            return SufficiencyProfile(
                require_numeric_evidence=bool(fields),
                require_comparison_arms=[str(item) for item in constraints.get("scheme_names", [])],
                min_supporting_items=2,
            )
        if question_type == "formula_design":
            return SufficiencyProfile(
                require_numeric_evidence=True,
                require_source_coverage=source_policy.expected_sources,
                require_evidence_categories=["structure", "performance", "processing", "mechanism"],
                min_supporting_items=4,
            )
        if question_type == "cross_kb_synthesis":
            return SufficiencyProfile(require_source_coverage=source_policy.expected_sources, min_supporting_items=3)
        return SufficiencyProfile(min_supporting_items=1)

    def _subqueries(
        self,
        query: str,
        task_type: str,
        question_type: str,
        fields: List[str],
        source_policy: SourcePolicy,
        constraints: Dict[str, Any],
    ) -> List[PlannedSubquery]:
        if question_type == "abstention":
            return []
        expanded = _expanded_text(query)
        expected_sources = source_policy.expected_sources or source_policy.allowed_sources
        if question_type == "comparison":
            arms = _comparison_arms(query, constraints)
            if not arms:
                arms = [query]
            return [
                PlannedSubquery(
                    subquery_id=f"compare-{index + 1}",
                    text=_expanded_text(f"{arm} {query}"),
                    route="hybrid_field",
                    required_fields=fields,
                    expected_sources=expected_sources,
                    comparison_arm=arm,
                )
                for index, arm in enumerate(arms)
            ]
        if question_type == "formula_design":
            target_props = " ".join(str(key) for key in constraints.get("target_properties", {}).keys())
            return [
                PlannedSubquery("formula-structure", _expanded_text(f"{query} functional group degree {target_props}"), "hybrid_field", fields, expected_sources),
                PlannedSubquery("formula-performance", _expanded_text(f"{query} tensile Tg tan Payne {target_props}"), "hybrid_field", fields, expected_sources),
                PlannedSubquery("formula-processing", _expanded_text(f"{query} filler coupling agent processing temperature"), "hybrid_field", fields, expected_sources),
                PlannedSubquery("formula-mechanism", _expanded_text(f"{query} mechanism interaction silica rubber"), "hybrid", fields, expected_sources),
            ]
        if question_type in {"numeric_evidence", "condition_extraction", "property_targeting"}:
            return [
                PlannedSubquery("main-field", expanded, "hybrid_field", fields, expected_sources),
                PlannedSubquery("metric-focused", _expanded_text(f"{query} {' '.join(fields)}"), "field_first", fields, expected_sources),
            ]
        return [PlannedSubquery("main", expanded, "hybrid", fields, expected_sources)]

    def _missing_constraints(self, question_type: str, constraints: Dict[str, Any], subqueries: List[PlannedSubquery]) -> List[str]:
        missing: List[str] = []
        if question_type == "comparison" and not any(item.comparison_arm for item in subqueries):
            missing.append("comparison_arms")
        if question_type == "formula_design" and not constraints.get("target_properties"):
            missing.append("target_properties")
        return missing
