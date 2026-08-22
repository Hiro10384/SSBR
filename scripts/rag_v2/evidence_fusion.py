"""Evidence fusion with canonical entities and context-scoped conflicts."""

from __future__ import annotations

import hashlib
import math
import re
from typing import Any, Dict, Iterable, List, Optional, Tuple

from .domain_ontology import (
    SCHEME_BY_ID,
    aliases_for_entity,
    entity_ids_in_text,
    resolve_scheme,
    text_supports_entity,
)
from .comparison_analysis import evidence_supports_comparison_arm
from .models import EvidenceItem, EvidencePool, SSBRFieldRecord, SSBRQueryPlan


FORMULA_CATEGORY_FIELDS: Dict[str, set[str]] = {
    "structure_modification": {
        "functional group",
        "functional_group",
        "functionalization degree",
        "functionalization_degree",
        "reagent",
        "method",
        "mn",
        "mw",
        "pdi",
    },
    "filler_coupling": {
        "silica",
        "filler",
        "filler loading",
        "coupling agent",
        "coupling_agent",
        "phr",
    },
    "performance_metrics": {
        "tensile strength",
        "tensile_strength",
        "elongation at break",
        "elongation",
        "tg",
        "tanδ@0℃",
        "tan_delta_0c",
        "tanδ@60℃",
        "tan_delta_60c",
        "payne effect",
        "payne_effect",
        "hardness",
        "modulus",
    },
    "mechanism": {
        "mixing/cure condition",
        "temperature",
        "time",
        "solvent",
        "initiator",
    },
}

FORMULA_CATEGORY_TERMS: Dict[str, Tuple[str, ...]] = {
    "structure_modification": (
        "functional group",
        "functionalization",
        "官能团",
        "官能化",
        "end-capping",
        "封端",
        "grafting",
        "接枝",
    ),
    "filler_coupling": (
        "silica",
        "白炭黑",
        "二氧化硅",
        "carbon black",
        "炭黑",
        "coupling agent",
        "偶联剂",
        "silane",
        "硅烷",
        "tespt",
        "si69",
    ),
    "performance_metrics": (
        "wet grip",
        "湿地抓地",
        "湿滑",
        "rolling resistance",
        "滚动阻力",
        "tan delta",
        "tanδ",
        "payne",
        "tensile",
        "拉伸",
        "elongation",
        "伸长率",
        "hardness",
        "硬度",
    ),
    "mechanism": (
        "mechanism",
        "机理",
        "机制",
        "interaction",
        "相互作用",
        "hydrogen bond",
        "氢键",
        "dispersion",
        "分散",
        "bound rubber",
        "结合胶",
        "mixing",
        "混炼",
        "curing",
        "硫化",
    ),
}


def _hash_id(*parts: str) -> str:
    return hashlib.sha1("||".join(parts).encode("utf-8")).hexdigest()[:16]


def _as_list(value: Any) -> List[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, (list, tuple, set)):
        return [str(item) for item in value if str(item).strip()]
    return [str(value)]


def _metadata_values(metadata: Dict[str, Any], *keys: str) -> List[str]:
    values: List[str] = []
    for key in keys:
        values.extend(_as_list(metadata.get(key)))
    return list(dict.fromkeys(values))


def _source_type(metadata: Dict[str, Any], sample_id: str = "") -> str:
    source = str(metadata.get("source_type") or metadata.get("knowledge_base") or "").lower()
    if sample_id.startswith("THESIS-") or "thesis" in source:
        return "thesis"
    return source or "journal"


def _score_breakdown_from_result(result: Any) -> Dict[str, Any]:
    metadata = dict(getattr(result, "metadata", {}) or {})
    score_breakdown = dict(metadata.get("score_breakdown") or {})
    defaults = {
        "dense_score": metadata.get("dense_score", getattr(result, "similarity", 0.0)),
        "lexical_score": metadata.get("lexical_score", 0.0),
        "field_score": metadata.get("field_score", 0.0),
        "quality_score": getattr(result, "quality_score", metadata.get("quality_score", 0.0)),
        "rerank_score": getattr(result, "rerank_score", metadata.get("rerank_score")),
        "source_boost": metadata.get("source_boost", 0.0),
        "final_score": getattr(result, "final_score", metadata.get("final_score", getattr(result, "similarity", 0.0))),
        "matched_fields": metadata.get("matched_fields", []),
        "retrieval_route": metadata.get("retrieval_route", ",".join(metadata.get("retrieval_channels", [])) or "dense"),
        "subquery_id": metadata.get("subquery_id", ""),
    }
    for key, value in defaults.items():
        score_breakdown.setdefault(key, value)
    return score_breakdown


def _best_text(result: Any) -> str:
    evidence_view = str(getattr(result, "evidence_view", "") or "")
    content = str(getattr(result, "content", "") or "")
    return "\n\n".join(part for part in (evidence_view, content) if part).strip()[:2200]


def _first_numeric(text: str) -> tuple[Optional[str], Optional[str]]:
    match = re.search(
        r"([-+]?\d+(?:\.\d+)?(?:\s*[-~]\s*[-+]?\d+(?:\.\d+)?)?)\s*"
        r"(%|wt%|mol%|phr|mpa|kpa|pa|kg/mol|g/mol|c|degc|min|h|hr|shore\s*a)?",
        text or "",
        flags=re.IGNORECASE,
    )
    if not match:
        return None, None
    return match.group(1).strip(), (match.group(2) or "").strip() or None


def _page_from_text(text: str) -> Optional[str]:
    match = re.search(
        r"(?:PDF\s*p\.?\s*|PDF\s*第\s*|原\s*PDF\s*第\s*)(\d+)\s*(?:页)?",
        str(text or ""),
        flags=re.IGNORECASE,
    )
    return f"PDF p.{int(match.group(1))}" if match else None


def _normalized_numeric(value: Optional[str], unit: Optional[str]) -> tuple[Optional[float], Optional[str]]:
    if not value:
        return None, unit.lower() if unit else None
    number_match = re.search(r"[-+]?\d+(?:\.\d+)?", str(value))
    if not number_match:
        return None, unit.lower() if unit else None
    number = float(number_match.group(0))
    normalized_unit = (unit or "").strip().lower().replace("degrees c", "degc")
    if normalized_unit == "kpa":
        return number / 1000.0, "mpa"
    if normalized_unit == "pa":
        return number / 1_000_000.0, "mpa"
    if normalized_unit in {"c", "°c", "℃"}:
        normalized_unit = "degc"
    return number, normalized_unit or None


def _normalize_context(text: str) -> str:
    normalized = str(text or "").lower().replace("℃", " degc ").replace("°c", " degc ")
    normalized = re.sub(r"\s+", " ", normalized)
    return normalized.strip(" ,;")


def _condition_signature(condition: Optional[str], evidence_text: str) -> str:
    explicit = _normalize_context(condition or "")
    if explicit:
        return explicit
    text = _normalize_context(evidence_text)
    tokens = []
    patterns = (
        r"[-+]?\d+(?:\.\d+)?\s*(?:degc|c)\b",
        r"[-+]?\d+(?:\.\d+)?\s*%\s*(?:strain|应变)",
        r"[-+]?\d+(?:\.\d+)?\s*(?:hz|min|h|hr)\b",
        r"(?:temperature|温度|strain|应变|frequency|频率)[^.;,]{0,45}",
    )
    for pattern in patterns:
        tokens.extend(re.findall(pattern, text, flags=re.IGNORECASE))
    return "|".join(dict.fromkeys(_normalize_context(token) for token in tokens if token))


def _claim_type(plan: SSBRQueryPlan, metric_name: Optional[str]) -> str:
    if metric_name:
        return "numeric" if plan.question_type in {"numeric_evidence", "condition_extraction"} else "field"
    if plan.question_type == "formula_design":
        return "formula_support"
    if plan.question_type == "comparison":
        return "comparison_support"
    if plan.question_type == "mechanism_explanation":
        return "mechanism"
    return "claim"


def _category_supported(category: str, record: SSBRFieldRecord, text: str) -> bool:
    indexed_categories = _metadata_values(
        record.metadata,
        "indexed_evidence_categories",
        "source_evidence_categories",
    )
    # Existing v2 field indexes predate the explicit origin fields. Their
    # records are still source-derived, unlike the ranked-result fallback.
    if record.extractor_version != "ranked-result":
        indexed_categories.extend(
            _metadata_values(record.metadata, "evidence_categories", "formula_categories")
        )
    metric = str(record.metric_name or "").lower()
    metric_supported = metric in FORMULA_CATEGORY_FIELDS.get(category, set())
    lowered = str(text or "").lower()
    text_supported = any(term in lowered for term in FORMULA_CATEGORY_TERMS.get(category, ()))
    # A retrieval/subquery label is necessary provenance, but never sufficient
    # by itself. The structured metric or the source excerpt must independently
    # support the category to prevent a deduped hit from inheriting all four.
    return metric_supported or text_supported


def _local_chunk_context(chunk_text: str, evidence_text: str, radius: int = 700) -> str:
    """Return bounded context around an extracted field sentence."""

    content = str(chunk_text or "").strip()
    if not content:
        return ""
    needle = str(evidence_text or "").strip()
    if needle:
        index = content.find(needle)
        if index >= 0:
            return content[max(0, index - radius) : index + len(needle) + radius]
        short = needle[:80]
        index = content.find(short) if short else -1
        if index >= 0:
            return content[max(0, index - radius) : index + len(short) + radius]
    return content[: radius * 2]


class EvidenceFusion:
    """Merge ranked retrieval results and structured records into traceable evidence."""

    def fuse(
        self,
        *,
        query_plan: SSBRQueryPlan,
        ranked_results: Iterable[Any],
        field_records: Iterable[SSBRFieldRecord],
    ) -> EvidencePool:
        items: List[EvidenceItem] = []
        field_by_chunk: Dict[str, List[SSBRFieldRecord]] = {}
        for record in field_records:
            field_by_chunk.setdefault(record.chunk_id, []).append(record)

        for result in ranked_results:
            metadata = dict(getattr(result, "metadata", {}) or {})
            sample_id = str(getattr(result, "sample_id", "") or metadata.get("sample_id") or metadata.get("qualified_id") or "")
            chunk_id = str(getattr(result, "chunk_id", "") or metadata.get("chunk_id") or sample_id)
            source_type = _source_type(metadata, sample_id)
            records = field_by_chunk.get(chunk_id, [])
            qualitative_text = _best_text(result)
            if records and qualitative_text:
                records = [*records, SSBRFieldRecord(
                    chunk_id=chunk_id,
                    qualified_id=sample_id,
                    source_type=source_type,
                    metric_name="",
                    raw_value="",
                    normalized_value=None,
                    unit=None,
                    condition=None,
                    material_entity=None,
                    page=str(metadata.get("page") or metadata.get("page_evidence") or "") or None,
                    evidence_text=qualitative_text,
                    confidence=float(metadata.get("final_score", getattr(result, "similarity", 0.0)) or 0.0),
                    extractor_version="ranked-result",
                    numeric_evidence_eligible=False,
                    source_file=str(getattr(result, "summary_path", "") or metadata.get("source_file") or ""),
                    document_title=str(metadata.get("document_title") or metadata.get("paper_title") or sample_id),
                    metadata={},
                )]
            if not records:
                value, unit = _first_numeric(_best_text(result))
                records = [
                    SSBRFieldRecord(
                        chunk_id=chunk_id,
                        qualified_id=sample_id,
                        source_type=source_type,
                        metric_name="",
                        raw_value=value or "",
                        normalized_value=value,
                        unit=unit,
                        condition=None,
                        material_entity=None,
                        page=str(metadata.get("page") or metadata.get("page_evidence") or "") or None,
                        evidence_text=qualitative_text,
                        confidence=float(metadata.get("final_score", getattr(result, "similarity", 0.0)) or 0.0),
                        extractor_version="ranked-result",
                        numeric_evidence_eligible=bool(
                            value
                            and query_plan.question_type != "formula_design"
                            and not (source_type == "thesis" and not metadata.get("page"))
                        ),
                        source_file=str(getattr(result, "summary_path", "") or metadata.get("source_file") or ""),
                        document_title=str(metadata.get("document_title") or metadata.get("paper_title") or sample_id),
                        metadata={},
                    )
                ]

            for record in records:
                evidence_text = record.evidence_text or _best_text(result)
                metric_name = record.metric_name or None
                resolved_page = record.page or _page_from_text(evidence_text)
                has_page_backed_number = bool(
                    resolved_page and _first_numeric(evidence_text)[0]
                )
                evidence_id = f"ev-{_hash_id(record.chunk_id, metric_name or '', evidence_text[:120])}"
                value = record.raw_value or None
                normalized_value, normalized_unit = _normalized_numeric(value, record.unit)
                if metadata.get("query_type") == "comparison":
                    comparison_context = _local_chunk_context(qualitative_text, evidence_text)
                    all_context_entity_ids = list(
                        entity_ids_in_text(
                            comparison_context,
                            include_ancestors=False,
                        )
                    )
                    metadata["comparison_scheme_ids"] = list(
                        query_plan.sufficiency_profile.require_comparison_sides
                    )
                    metadata["comparison_local_context_all_entity_ids"] = all_context_entity_ids
                    metadata["comparison_local_context_entity_ids"] = list(
                        entity_id
                        for entity_id in all_context_entity_ids
                        if entity_id
                        in set(query_plan.sufficiency_profile.require_comparison_sides)
                    )
                entity_ids, entity_labels, entity_aliases = self._entities(
                    metadata,
                    record,
                    evidence_text,
                    qualitative_text,
                )
                categories = self._categories(metadata, record, evidence_text)
                material_system = str(
                    record.metadata.get("material_system")
                    or metadata.get("material_system")
                    or metadata.get("polymer_type")
                    or ""
                )
                formulation_id = str(
                    record.metadata.get("formulation_id")
                    or metadata.get("formulation_id")
                    or metadata.get("sample_id")
                    or record.qualified_id
                )
                control_group = str(
                    record.metadata.get("control_group") or metadata.get("control_group") or ""
                )
                condition_signature = _condition_signature(record.condition, evidence_text)
                presentation_metadata = {**metadata, **record.metadata}
                presentation_metadata.setdefault(
                    "document_title",
                    record.document_title
                    or metadata.get("document_title")
                    or metadata.get("paper_title")
                    or "",
                )
                presentation_metadata.setdefault("source_file", record.source_file or "")
                presentation_metadata.setdefault("source_type", record.source_type or source_type)
                if record.page:
                    presentation_metadata.setdefault("page", record.page)
                if metadata.get("query_type") == "comparison" and len(entity_ids) == 1:
                    presentation_metadata["comparison_arm_id"] = entity_ids[0]
                    presentation_metadata["comparison_assignment_basis"] = (
                        "explicit_source"
                        if entity_ids[0]
                        in set(
                            _metadata_values(
                                record.metadata,
                                "indexed_entity_ids",
                                "source_entity_ids",
                            )
                        )
                        else "local_evidence_text"
                    )
                items.append(
                    EvidenceItem(
                        evidence_id=evidence_id,
                        chunk_id=record.chunk_id,
                        qualified_id=record.qualified_id or sample_id,
                        source_type=record.source_type or source_type,
                        claim_type=_claim_type(query_plan, metric_name),
                        metric_name=metric_name,
                        value=value,
                        unit=record.unit,
                        condition=record.condition,
                        page=resolved_page,
                        citation_key=record.qualified_id or sample_id,
                        evidence_text=evidence_text,
                        numeric_evidence_eligible=bool(
                            record.numeric_evidence_eligible
                            or has_page_backed_number
                        ),
                        score_breakdown=_score_breakdown_from_result(result),
                        support_group=self._support_group(query_plan, entity_ids, categories, record),
                        entity_ids=entity_ids,
                        entity_labels=entity_labels,
                        entity_aliases=entity_aliases,
                        evidence_categories=categories,
                        material_system=material_system,
                        formulation_id=formulation_id,
                        normalized_unit=normalized_unit,
                        normalized_value=normalized_value,
                        condition_signature=condition_signature,
                        control_group=control_group,
                        metadata=presentation_metadata,
                    )
                )

        items = self._dedupe(items)
        support_groups = self._support_groups(items)
        conflicts = self._mark_conflicts(items)
        return EvidencePool(items=items, support_groups=support_groups, conflicts=conflicts)

    def _entities(
        self,
        metadata: Dict[str, Any],
        record: SSBRFieldRecord,
        evidence_text: str,
        chunk_text: str = "",
    ) -> tuple[List[str], List[str], List[str]]:
        tagged_ids = _metadata_values(
            metadata,
            "query_entity_ids",
            "entity_ids",
            "target_entities",
            "entity_id",
            "target_entity",
            "comparison_arm",
        )
        tagged_ids.extend(_metadata_values(record.metadata, "entity_ids", "entity_id"))
        if record.material_entity:
            resolution = resolve_scheme(record.material_entity)
            if resolution.resolved:
                tagged_ids.append(resolution.entity_id)
        tagged_ids = list(dict.fromkeys(tagged_ids))
        tagged_ids = [
            entity_id for entity_id in tagged_ids
            if entity_id in SCHEME_BY_ID or entity_id.startswith("unresolved:")
        ]
        labels = _metadata_values(metadata, "entity_labels", "entity_label")
        aliases = _metadata_values(metadata, "entity_aliases")
        explicit_record_ids = set(
            _metadata_values(
                record.metadata,
                "indexed_entity_ids",
                "source_entity_ids",
            )
        )
        if record.extractor_version != "ranked-result":
            explicit_record_ids.update(
                _metadata_values(record.metadata, "entity_ids", "entity_id")
            )
        document_arm = str(metadata.get("comparison_document_arm") or "")
        document_assignment_confirmed = (
            metadata.get("comparison_document_assignment_basis") == "primary_study_support"
            and bool(document_arm)
        )
        if document_assignment_confirmed:
            explicit_record_ids.add(document_arm)
        local_chunk_context = _local_chunk_context(chunk_text, evidence_text)
        material_text = " ".join(
            [record.material_entity or "", evidence_text, local_chunk_context]
            if metadata.get("query_type") == "comparison"
            else [record.material_entity or "", evidence_text, str(record.document_title or "")]
        )
        comparison_context_ids = set(
            _metadata_values(metadata, "comparison_local_context_entity_ids")
        )
        all_context_ids = set(
            _metadata_values(metadata, "comparison_local_context_all_entity_ids")
        )
        confirmed = []
        for entity_id in tagged_ids:
            entity_aliases = list(aliases_for_entity(entity_id))
            # Flat query aliases may contain terms for every comparison arm.
            # Known entities must be confirmed only by their own ontology
            # aliases, otherwise an epoxy hit can incorrectly confirm amino.
            if not entity_aliases:
                entity_aliases.extend(aliases)
            record_text_confirmed = (
                evidence_supports_comparison_arm(
                    " ".join([record.material_entity or "", evidence_text]),
                    entity_id,
                )
                if metadata.get("query_type") == "comparison"
                else False
            )
            record_entity_ids = set(
                entity_ids_in_text(evidence_text, include_ancestors=False)
            )
            record_competing_functionalizations = {
                candidate
                for candidate in record_entity_ids
                if candidate.startswith("functionalization:")
                and candidate not in {entity_id, "functionalization:dual_end"}
            }
            if record_competing_functionalizations:
                record_text_confirmed = False
            text_confirmed = (
                evidence_supports_comparison_arm(material_text, entity_id)
                if metadata.get("query_type") == "comparison"
                else text_supports_entity(material_text, entity_id, entity_aliases)
            )
            competing_context_ids = comparison_context_ids - {entity_id}
            competing_context_ids.update(
                candidate
                for candidate in all_context_ids
                if candidate.startswith("functionalization:")
                and candidate not in {entity_id, "functionalization:dual_end"}
            )
            if metadata.get("query_type") == "comparison" and competing_context_ids:
                text_confirmed = record_text_confirmed
            document_context_confirmed = (
                document_assignment_confirmed
                and document_arm == entity_id
                and comparison_context_ids == {entity_id}
            )
            explicit_confirmed = entity_id in explicit_record_ids and (
                entity_id != "functionalization:hydroxyl"
                or text_confirmed
                or document_context_confirmed
            )
            if document_assignment_confirmed and entity_id == document_arm:
                explicit_confirmed = document_context_confirmed or record_text_confirmed
            if (
                explicit_confirmed
                or text_confirmed
                or entity_id.startswith("unresolved:")
                and any(alias.lower() in material_text.lower() for alias in aliases if alias)
            ):
                confirmed.append(entity_id)
        return list(dict.fromkeys(confirmed)), labels, aliases

    def _categories(
        self, metadata: Dict[str, Any], record: SSBRFieldRecord, evidence_text: str
    ) -> List[str]:
        requested = _metadata_values(
            metadata,
            "query_evidence_categories",
            "evidence_categories",
            "evidence_category",
            "formula_categories",
        )
        requested.extend(
            _metadata_values(record.metadata, "evidence_categories", "evidence_category")
        )
        return [
            category
            for category in dict.fromkeys(requested)
            if category in FORMULA_CATEGORY_FIELDS
            and _category_supported(category, record, evidence_text)
        ]

    @staticmethod
    def _support_group(
        plan: SSBRQueryPlan,
        entity_ids: List[str],
        categories: List[str],
        record: SSBRFieldRecord,
    ) -> str:
        if plan.question_type == "comparison" and entity_ids:
            return entity_ids[0]
        if plan.question_type == "formula_design" and categories:
            return categories[0]
        return str(record.metric_name or record.material_entity or record.qualified_id)

    @staticmethod
    def _dedupe(items: List[EvidenceItem]) -> List[EvidenceItem]:
        best: Dict[tuple[str, str, str, str], EvidenceItem] = {}
        for item in items:
            key = (
                item.source_type,
                item.qualified_id,
                item.chunk_id or item.evidence_text[:120],
                item.metric_name or "",
            )
            previous = best.get(key)
            if previous is None:
                best[key] = item
                continue
            previous.entity_ids = list(dict.fromkeys([*previous.entity_ids, *item.entity_ids]))
            previous.entity_labels = list(dict.fromkeys([*previous.entity_labels, *item.entity_labels]))
            previous.entity_aliases = list(dict.fromkeys([*previous.entity_aliases, *item.entity_aliases]))
            previous.evidence_categories = list(
                dict.fromkeys([*previous.evidence_categories, *item.evidence_categories])
            )
            if float(item.score_breakdown.get("final_score") or 0.0) > float(
                previous.score_breakdown.get("final_score") or 0.0
            ):
                item.entity_ids = previous.entity_ids
                item.entity_labels = previous.entity_labels
                item.entity_aliases = previous.entity_aliases
                item.evidence_categories = previous.evidence_categories
                best[key] = item
        return list(best.values())

    @staticmethod
    def _support_groups(items: List[EvidenceItem]) -> Dict[str, List[str]]:
        groups: Dict[str, List[str]] = {}
        for item in items:
            keys = [*item.entity_ids, *item.evidence_categories]
            if not keys:
                keys = [item.support_group or item.claim_type]
            for group in dict.fromkeys(keys):
                groups.setdefault(group, []).append(item.evidence_id)
        return groups

    @staticmethod
    def _mark_conflicts(items: List[EvidenceItem]) -> List[Dict[str, Any]]:
        grouped: Dict[tuple[str, str, str, str, str, str, str], List[EvidenceItem]] = {}
        for item in items:
            if not item.metric_name or item.normalized_value is None:
                continue
            if not item.condition_signature:
                continue
            entities = item.entity_ids or [item.qualified_id]
            for entity_id in entities:
                key = (
                    item.metric_name.lower(),
                    entity_id,
                    item.material_system.lower() or item.qualified_id.lower(),
                    item.formulation_id.lower() or item.qualified_id.lower(),
                    item.condition_signature,
                    item.normalized_unit or "dimensionless",
                    item.control_group.lower(),
                )
                grouped.setdefault(key, []).append(item)

        conflicts: List[Dict[str, Any]] = []
        for key, group_items in grouped.items():
            values = [item.normalized_value for item in group_items if item.normalized_value is not None]
            unique_values = sorted(set(values))
            if len(unique_values) <= 1:
                continue
            reference = unique_values[0]
            if all(math.isclose(reference, value, rel_tol=0.03, abs_tol=1e-9) for value in unique_values[1:]):
                continue
            for item in group_items:
                item.conflict = True
            conflicts.append(
                {
                    "metric_name": key[0],
                    "entity_id": key[1],
                    "material_system": key[2],
                    "formulation_id": key[3],
                    "condition_signature": key[4],
                    "normalized_unit": key[5],
                    "control_group": key[6],
                    "values": unique_values,
                    "evidence_ids": [item.evidence_id for item in group_items],
                    "scope": "metric_context",
                }
            )
        return conflicts
