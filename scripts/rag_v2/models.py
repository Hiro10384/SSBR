"""RAG v2 data contracts.

These types are intentionally independent from the v1 search/generation models so
the v2 workflow can fail explicitly instead of falling back to older contracts.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Literal, Optional


TaskType = Literal["answer", "search_only", "synthesize", "design_formula", "compare"]
QuestionType = Literal[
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
]
SourceType = Literal["journal", "thesis", "patent"]
SufficiencyStatus = Literal["sufficient", "partial", "insufficient", "conflict"]


def _to_dict(value: Any) -> Any:
    if hasattr(value, "to_dict"):
        return value.to_dict()
    if isinstance(value, list):
        return [_to_dict(item) for item in value]
    if isinstance(value, dict):
        return {key: _to_dict(item) for key, item in value.items()}
    return value


@dataclass
class PreparedChunk:
    chunk_id: str
    source_type: SourceType
    source_file: str
    qualified_id: str
    document_title: str
    section_path: List[str]
    content: str
    content_hash: str
    metadata: Dict[str, Any] = field(default_factory=dict)
    ingestion_schema_version: str = "ssbr-rag-v2"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "chunk_id": self.chunk_id,
            "source_type": self.source_type,
            "source_file": self.source_file,
            "qualified_id": self.qualified_id,
            "document_title": self.document_title,
            "section_path": self.section_path,
            "content": self.content,
            "content_hash": self.content_hash,
            "metadata": self.metadata,
            "ingestion_schema_version": self.ingestion_schema_version,
        }


@dataclass
class PlannedSubquery:
    subquery_id: str
    query: str
    route: Literal["dense", "lexical", "field", "hybrid"] = "hybrid"
    required_fields: List[str] = field(default_factory=list)
    target_entity: Optional[str] = None
    entity_id: Optional[str] = None
    entity_label: Optional[str] = None
    entity_aliases: List[str] = field(default_factory=list)
    evidence_category: Optional[str] = None
    comparison_dimension: Optional[str] = None
    comparison_metric: Optional[str] = None
    source_scope: Literal["journal", "thesis", "patent", "all"] = "all"
    must_keep_field_hits: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "subquery_id": self.subquery_id,
            "query": self.query,
            "route": self.route,
            "required_fields": self.required_fields,
            "target_entity": self.target_entity,
            "entity_id": self.entity_id,
            "entity_label": self.entity_label,
            "entity_aliases": self.entity_aliases,
            "evidence_category": self.evidence_category,
            "comparison_dimension": self.comparison_dimension,
            "comparison_metric": self.comparison_metric,
            "source_scope": self.source_scope,
            "must_keep_field_hits": self.must_keep_field_hits,
        }


@dataclass
class SourcePolicy:
    mode: Literal[
        "journal_only",
        "thesis_only",
        "patent_only",
        "balanced",
        "any",
    ] = "any"
    require_journal: bool = False
    require_thesis: bool = False
    require_patent: bool = False
    min_per_required_source: int = 1

    def allows(self, source_type: str) -> bool:
        normalized = (source_type or "").lower()
        if self.mode == "journal_only":
            return normalized == "journal"
        if self.mode == "thesis_only":
            return normalized == "thesis"
        if self.mode == "patent_only":
            return normalized == "patent"
        return normalized in {"journal", "thesis", "patent"}

    def to_dict(self) -> Dict[str, Any]:
        return {
            "mode": self.mode,
            "require_journal": self.require_journal,
            "require_thesis": self.require_thesis,
            "require_patent": self.require_patent,
            "min_per_required_source": self.min_per_required_source,
        }


@dataclass
class RetrievalPolicy:
    dense_top_k: int
    lexical_top_k: int
    field_top_k: int
    candidate_pool_size: int
    fusion_method: Literal["rrf", "weighted", "hybrid"] = "hybrid"
    strict_index: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "dense_top_k": self.dense_top_k,
            "lexical_top_k": self.lexical_top_k,
            "field_top_k": self.field_top_k,
            "candidate_pool_size": self.candidate_pool_size,
            "fusion_method": self.fusion_method,
            "strict_index": self.strict_index,
        }


@dataclass
class SufficiencyProfile:
    require_numeric: bool = False
    require_comparison_sides: List[str] = field(default_factory=list)
    require_formula_categories: List[str] = field(default_factory=list)
    require_cross_kb: bool = False
    minimum_evidence_items: int = 1

    def to_dict(self) -> Dict[str, Any]:
        return {
            "require_numeric": self.require_numeric,
            "require_comparison_sides": self.require_comparison_sides,
            "require_formula_categories": self.require_formula_categories,
            "require_cross_kb": self.require_cross_kb,
            "minimum_evidence_items": self.minimum_evidence_items,
        }


@dataclass
class SSBRQueryPlan:
    original_query: str
    normalized_query: str
    task_type: TaskType
    question_type: QuestionType
    subqueries: List[PlannedSubquery]
    required_fields: List[str]
    source_policy: SourcePolicy
    retrieval_policy: RetrievalPolicy
    sufficiency_profile: SufficiencyProfile
    explicit_entities: List[str] = field(default_factory=list)
    request_facets: List[str] = field(default_factory=list)
    diagnostics: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "original_query": self.original_query,
            "normalized_query": self.normalized_query,
            "task_type": self.task_type,
            "question_type": self.question_type,
            "subqueries": _to_dict(self.subqueries),
            "required_fields": self.required_fields,
            "source_policy": self.source_policy.to_dict(),
            "retrieval_policy": self.retrieval_policy.to_dict(),
            "sufficiency_profile": self.sufficiency_profile.to_dict(),
            "explicit_entities": self.explicit_entities,
            "request_facets": self.request_facets,
            "diagnostics": self.diagnostics,
        }


@dataclass
class SSBRFieldRecord:
    chunk_id: str
    qualified_id: str
    source_type: str
    metric_name: str
    raw_value: str
    normalized_value: Optional[float | str]
    unit: Optional[str]
    condition: Optional[str]
    material_entity: Optional[str]
    page: Optional[str]
    evidence_text: str
    confidence: float
    extractor_version: str
    numeric_evidence_eligible: bool = True
    source_file: str = ""
    document_title: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "chunk_id": self.chunk_id,
            "qualified_id": self.qualified_id,
            "source_type": self.source_type,
            "metric_name": self.metric_name,
            "raw_value": self.raw_value,
            "normalized_value": self.normalized_value,
            "unit": self.unit,
            "condition": self.condition,
            "material_entity": self.material_entity,
            "page": self.page,
            "evidence_text": self.evidence_text,
            "confidence": self.confidence,
            "extractor_version": self.extractor_version,
            "numeric_evidence_eligible": self.numeric_evidence_eligible,
            "source_file": self.source_file,
            "document_title": self.document_title,
            "metadata": self.metadata,
        }


@dataclass
class EvidenceItem:
    evidence_id: str
    chunk_id: str
    qualified_id: str
    source_type: str
    claim_type: str
    metric_name: Optional[str]
    value: Optional[str]
    unit: Optional[str]
    condition: Optional[str]
    page: Optional[str]
    citation_key: Optional[str]
    evidence_text: str
    numeric_evidence_eligible: bool
    score_breakdown: Dict[str, Any] = field(default_factory=dict)
    support_group: str = ""
    conflict: bool = False
    entity_ids: List[str] = field(default_factory=list)
    entity_labels: List[str] = field(default_factory=list)
    entity_aliases: List[str] = field(default_factory=list)
    evidence_categories: List[str] = field(default_factory=list)
    material_system: str = ""
    formulation_id: str = ""
    normalized_unit: Optional[str] = None
    normalized_value: Optional[float] = None
    condition_signature: str = ""
    control_group: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        document_title = str(
            self.metadata.get("document_title")
            or self.metadata.get("paper_title")
            or self.metadata.get("title")
            or ""
        )
        return {
            "source_id": self.evidence_id,
            "evidence_id": self.evidence_id,
            "qualified_evidence_id": self.evidence_id,
            "chunk_id": self.chunk_id,
            "qualified_id": self.qualified_id,
            "sample_id": self.qualified_id,
            "document_title": document_title,
            "source_type": self.source_type,
            "claim_type": self.claim_type,
            "metric_name": self.metric_name,
            "value": self.value,
            "unit": self.unit,
            "key_numeric_values": [f"{self.value} {self.unit}".strip()] if self.value and self.unit else [],
            "page_evidence": self.page or "",
            "condition": self.condition,
            "page": self.page,
            "citation_key": self.citation_key,
            "evidence_text": self.evidence_text,
            "numeric_evidence_eligible": self.numeric_evidence_eligible,
            "score_breakdown": self.score_breakdown,
            "support_group": self.support_group,
            "conflict": self.conflict,
            "entity_ids": self.entity_ids,
            "entity_labels": self.entity_labels,
            "entity_aliases": self.entity_aliases,
            "evidence_categories": self.evidence_categories,
            "material_system": self.material_system,
            "formulation_id": self.formulation_id,
            "normalized_unit": self.normalized_unit,
            "normalized_value": self.normalized_value,
            "condition_signature": self.condition_signature,
            "control_group": self.control_group,
            "metadata": self.metadata,
        }


@dataclass
class EvidencePool:
    items: List[EvidenceItem] = field(default_factory=list)
    support_groups: Dict[str, List[str]] = field(default_factory=dict)
    conflicts: List[Dict[str, Any]] = field(default_factory=list)

    def source_distribution(self) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for item in self.items:
            counts[item.source_type] = counts.get(item.source_type, 0) + 1
        return counts

    def to_dict(self) -> Dict[str, Any]:
        return {
            "items": _to_dict(self.items),
            "support_groups": self.support_groups,
            "conflicts": self.conflicts,
            "source_distribution": self.source_distribution(),
        }

    def summary(self, max_items: int = 12) -> Dict[str, Any]:
        return {
            "item_count": len(self.items),
            "source_distribution": self.source_distribution(),
            "support_group_count": len(self.support_groups),
            "conflict_count": len(self.conflicts),
            "items": [item.to_dict() for item in self.items[:max_items]],
        }


@dataclass
class EvidenceSufficiencyReport:
    status: SufficiencyStatus
    missing_requirements: List[str]
    allowed_answer_modes: List[str]
    blocked_claim_types: List[str]
    rationale: str
    coverage: Dict[str, Any] = field(default_factory=dict)
    formula_decision_coverage: Dict[str, Any] = field(default_factory=dict)
    output_mode: str = ""
    scoped_conflicts: List[Dict[str, Any]] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "status": self.status,
            "missing_requirements": self.missing_requirements,
            "allowed_answer_modes": self.allowed_answer_modes,
            "blocked_claim_types": self.blocked_claim_types,
            "rationale": self.rationale,
            "coverage": self.coverage,
            "formula_decision_coverage": self.formula_decision_coverage,
            "output_mode": self.output_mode,
            "scoped_conflicts": self.scoped_conflicts,
            "warnings": self.warnings,
        }


@dataclass
class AnswerContext:
    query: str
    query_plan: SSBRQueryPlan
    evidence_pool: EvidencePool
    sufficiency: EvidenceSufficiencyReport
    structured_evidence_summary: str
    citation_requirements: Dict[str, Any]
    generation_evidence_ids: List[str] = field(default_factory=list)
    context_selection_diagnostics: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "query": self.query,
            "query_plan": self.query_plan.to_dict(),
            "evidence_pool": self.evidence_pool.to_dict(),
            "sufficiency": self.sufficiency.to_dict(),
            "structured_evidence_summary": self.structured_evidence_summary,
            "citation_requirements": self.citation_requirements,
            "generation_evidence_ids": self.generation_evidence_ids,
            "context_selection_diagnostics": self.context_selection_diagnostics,
        }


@dataclass
class RetrievalTrace:
    workflow_version: str
    question_type: str
    subqueries: List[Dict[str, Any]]
    index_versions: Dict[str, Any]
    candidate_counts: Dict[str, int]
    source_distribution: Dict[str, int]
    score_breakdowns: List[Dict[str, Any]]
    sufficiency_status: str
    validation_result: Dict[str, Any]
    timings_ms: Dict[str, int]
    errors: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "workflow_version": self.workflow_version,
            "question_type": self.question_type,
            "subqueries": self.subqueries,
            "index_versions": self.index_versions,
            "candidate_counts": self.candidate_counts,
            "source_distribution": self.source_distribution,
            "score_breakdowns": self.score_breakdowns,
            "sufficiency_status": self.sufficiency_status,
            "validation_result": self.validation_result,
            "timings_ms": self.timings_ms,
            "errors": self.errors,
        }


@dataclass
class RAGWorkflowRequest:
    query: str
    task_type: TaskType
    top_k: int
    constraints: Dict[str, Any] = field(default_factory=dict)
    include_samples: bool = True
    original_query: str = ""


@dataclass
class RAGWorkflowResult:
    query_plan: SSBRQueryPlan
    raw_candidates: List[Any]
    ranked_results: List[Any]
    fused_evidence: EvidencePool
    sufficiency: EvidenceSufficiencyReport
    answer_context: AnswerContext
    trace: RetrievalTrace

    @property
    def search_time_ms(self) -> int:
        return int(
            self.trace.timings_ms.get(
                "v2_retrieval",
                self.trace.timings_ms.get("search", self.trace.timings_ms.get("retrieval", 0)),
            )
        )

    @property
    def rerank_time_ms(self) -> int:
        return int(self.trace.timings_ms.get("rerank", 0))

    def to_metadata(self) -> Dict[str, Any]:
        return {
            "rag_workflow_version": "v2",
            "query_plan": self.query_plan.to_dict(),
            "evidence_sufficiency": self.sufficiency.to_dict(),
            "retrieval_trace": self.trace.to_dict(),
            "evidence_pool_summary": self.fused_evidence.summary(),
        }
