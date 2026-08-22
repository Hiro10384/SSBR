"""Evidence fusion for SSBR RAG v2."""

from __future__ import annotations

import hashlib
import re
from collections import defaultdict
from typing import Any, Dict, Iterable, List, Optional, Tuple

from .rag_v2_models import EvidenceItem, EvidencePool, SSBRQueryPlan


VALUE_RE = re.compile(r"(?<![A-Za-z0-9])-?\d+(?:\.\d+)?\s*(?:MPa|%|phr|wt%|mol%|K|degC|°C|℃)?", re.IGNORECASE)
PAGE_RE = re.compile(r"(PDF\s*p\.\d+|p\.\d+|\bpage\s+\d+)", re.IGNORECASE)


def _first_value(text: str) -> Tuple[Optional[str], Optional[str]]:
    match = VALUE_RE.search(text or "")
    if not match:
        return None, None
    raw = match.group(0).strip()
    unit_match = re.search(r"(MPa|%|phr|wt%|mol%|K|degC|°C|℃)$", raw, flags=re.IGNORECASE)
    return raw, unit_match.group(1) if unit_match else None


def _first_page(text: str) -> Optional[str]:
    match = PAGE_RE.search(text or "")
    return match.group(1) if match else None


def _score_breakdown(result: Any) -> Dict[str, Any]:
    metadata = getattr(result, "metadata", {}) or {}
    breakdown = dict(metadata.get("score_breakdown") or {})
    for key in [
        "dense_score",
        "dense_similarity",
        "lexical_score",
        "field_score",
        "fused_score",
        "retrieval_ranking_score",
        "combined_rerank_score",
    ]:
        if key in metadata and key not in breakdown:
            breakdown[key] = metadata.get(key)
    if getattr(result, "final_score_components", None):
        breakdown["final_score_components"] = getattr(result, "final_score_components")
    if getattr(result, "rerank_score", None) is not None:
        breakdown["rerank_score"] = getattr(result, "rerank_score")
    return breakdown


class EvidenceFusion:
    """Merge reranked results and field hits into a traceable evidence pool."""

    def fuse(self, results: Iterable[Any], query_plan: SSBRQueryPlan) -> EvidencePool:
        items: List[EvidenceItem] = []
        seen: set[str] = set()
        for result in results:
            metadata = getattr(result, "metadata", {}) or {}
            field_records = metadata.get("field_records") or []
            if field_records:
                for record in field_records:
                    item = self._item_from_field_record(result, record, query_plan)
                    if item.evidence_id not in seen:
                        seen.add(item.evidence_id)
                        items.append(item)
            item = self._item_from_result(result, query_plan)
            if item.evidence_id not in seen:
                seen.add(item.evidence_id)
                items.append(item)
        pool = EvidencePool(items=items)
        self._build_support_groups(pool)
        self._mark_conflicts(pool)
        return pool

    def _item_from_result(self, result: Any, query_plan: SSBRQueryPlan) -> EvidenceItem:
        metadata = getattr(result, "metadata", {}) or {}
        text = (
            metadata.get("hit_chunk")
            or metadata.get("retrieved_chunk")
            or getattr(result, "evidence_view", "")
            or getattr(result, "content", "")
            or ""
        )
        value, unit = _first_value(text)
        page = _first_page(text) or self._first_list_item(metadata.get("evidence_pages"))
        source_type = getattr(result, "source_type", metadata.get("source_type", "journal"))
        numeric_ok = bool(metadata.get("numeric_evidence_eligible", True))
        if source_type == "thesis" and value and not page:
            numeric_ok = False
        matched_fields = list(metadata.get("matched_fields") or query_plan.required_fields or [])
        metric_name = matched_fields[0] if matched_fields else None
        evidence_id = self._evidence_id(result, metric_name, value, text)
        return EvidenceItem(
            evidence_id=evidence_id,
            chunk_id=getattr(result, "chunk_id", metadata.get("chunk_id", "")),
            qualified_id=getattr(result, "qualified_id", f"{source_type}::{getattr(result, 'sample_id', '')}"),
            source_type=source_type,
            source_label=getattr(result, "source_label", metadata.get("source_label", "")),
            sample_id=getattr(result, "sample_id", metadata.get("sample_id", "")),
            document_title=getattr(result, "document_title", metadata.get("document_title", "")),
            section_heading=getattr(result, "section_heading", metadata.get("section_heading", "")),
            claim_type=query_plan.question_type,
            metric_name=metric_name,
            value=value,
            unit=unit,
            condition=metadata.get("condition"),
            page=page,
            citation_key=metadata.get("doi") or metadata.get("citation_key"),
            evidence_text=str(text)[:1600],
            numeric_evidence_eligible=numeric_ok,
            score_breakdown=_score_breakdown(result),
            matched_fields=matched_fields,
            comparison_arm=metadata.get("comparison_arm"),
        )

    def _item_from_field_record(self, result: Any, record: Dict[str, Any], query_plan: SSBRQueryPlan) -> EvidenceItem:
        metadata = getattr(result, "metadata", {}) or {}
        text = str(record.get("evidence_text") or metadata.get("hit_chunk") or "")
        metric_name = record.get("metric_name")
        value = record.get("raw_value") or _first_value(text)[0]
        unit = record.get("unit") or _first_value(text)[1]
        page = record.get("page") or _first_page(text)
        source_type = getattr(result, "source_type", metadata.get("source_type", "journal"))
        numeric_ok = bool(record.get("numeric_evidence_eligible", True))
        if source_type == "thesis" and value and not page:
            numeric_ok = False
        evidence_id = self._evidence_id(result, metric_name, value, text)
        return EvidenceItem(
            evidence_id=evidence_id,
            chunk_id=getattr(result, "chunk_id", metadata.get("chunk_id", "")),
            qualified_id=getattr(result, "qualified_id", f"{source_type}::{getattr(result, 'sample_id', '')}"),
            source_type=source_type,
            source_label=getattr(result, "source_label", metadata.get("source_label", "")),
            sample_id=getattr(result, "sample_id", metadata.get("sample_id", "")),
            document_title=getattr(result, "document_title", metadata.get("document_title", "")),
            section_heading=getattr(result, "section_heading", metadata.get("section_heading", "")),
            claim_type=query_plan.question_type,
            metric_name=metric_name,
            value=value,
            unit=unit,
            condition=record.get("condition"),
            page=page,
            citation_key=metadata.get("doi") or metadata.get("citation_key"),
            evidence_text=text[:1600],
            numeric_evidence_eligible=numeric_ok,
            score_breakdown=_score_breakdown(result),
            matched_fields=[metric_name] if metric_name else [],
            comparison_arm=metadata.get("comparison_arm"),
        )

    def _build_support_groups(self, pool: EvidencePool) -> None:
        groups: Dict[str, List[str]] = defaultdict(list)
        for item in pool.items:
            key = self._claim_key(item)
            groups[key].append(item.evidence_id)
        pool.support_groups = dict(groups)

    def _mark_conflicts(self, pool: EvidencePool) -> None:
        by_metric: Dict[Tuple[str, str], Dict[str, List[EvidenceItem]]] = defaultdict(lambda: defaultdict(list))
        for item in pool.items:
            if not item.metric_name or not item.value:
                continue
            key = (item.metric_name, item.comparison_arm or item.sample_id)
            normalized = re.sub(r"\s+", "", item.value)
            by_metric[key][normalized].append(item)
        for (metric_name, entity), values in by_metric.items():
            if len(values) <= 1:
                continue
            conflict = {"metric_name": metric_name, "entity": entity, "values": sorted(values)}
            pool.conflicts.append(conflict)
            for group_items in values.values():
                for item in group_items:
                    item.conflict = True

    def _claim_key(self, item: EvidenceItem) -> str:
        return "|".join([item.claim_type, item.metric_name or "", item.comparison_arm or "", item.value or item.chunk_id])

    def _evidence_id(self, result: Any, metric_name: Optional[str], value: Optional[str], text: str) -> str:
        base = "|".join(
            [
                getattr(result, "qualified_id", ""),
                getattr(result, "chunk_id", ""),
                metric_name or "",
                value or "",
                hashlib.sha1((text or "").encode("utf-8")).hexdigest()[:12],
            ]
        )
        return "ev-" + hashlib.sha1(base.encode("utf-8")).hexdigest()[:16]

    def _first_list_item(self, value: Any) -> Optional[str]:
        if isinstance(value, list) and value:
            return str(value[0])
        if isinstance(value, str) and value:
            return value
        return None
