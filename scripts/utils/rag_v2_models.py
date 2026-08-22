"""Shared data models for the strict SSBR RAG v2 workflow."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Literal, Optional


RAG_V2_SCHEMA_VERSION = "ssbr-rag-v2"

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


@dataclass(frozen=True)
class PreparedChunk:
    chunk_id: str
    source_type: str
    source_file: str
    qualified_id: str
    sample_id: str
    document_title: str
    section_path: List[str]
    content: str
    content_hash: str
    metadata: Dict[str, Any] = field(default_factory=dict)
    ingestion_schema_version: str = RAG_V2_SCHEMA_VERSION

    def to_index_record(self) -> Dict[str, Any]:
        metadata = dict(self.metadata)
        metadata.update(
            {
                "chunk_id": self.chunk_id,
                "sample_id": self.sample_id,
                "entity_id": self.sample_id,
                "source_type": self.source_type,
                "source_file": self.source_file,
                "qualified_id": self.qualified_id,
                "document_title": self.document_title,
                "section_path": " > ".join(self.section_path),
                "section_heading": self.section_path[-1] if self.section_path else "",
                "hash": self.content_hash,
                "index_schema_version": self.ingestion_schema_version,
                "ingestion_schema_version": self.ingestion_schema_version,
            }
        )
        return {
            "id": self.chunk_id,
            "sample_id": self.sample_id,
            "path": self.source_file,
            "content": self.content,
            "hash": self.content_hash,
            "mtime": metadata.get("mtime", 0),
            "metadata": metadata,
        }


@dataclass
class IngestionManifestSource:
    source_type: str
    root_dir: str
    source_signature: str
    document_count: int
    chunk_count: int
    skipped_count: int
    extractor_version: str
    schema_version: str = RAG_V2_SCHEMA_VERSION
    skipped_reasons: Dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class SSBRFieldRecord:
    chunk_id: str
    qualified_id: str
    source_type: str
    source_file: str
    sample_id: str
    document_title: str
    section_heading: str
    metric_name: str
    raw_value: str
    normalized_value: Optional[float | str]
    unit: Optional[str]
    condition: Optional[str]
    material_entity: Optional[str]
    page: Optional[str]
    evidence_text: str
    confidence: float
    numeric_evidence_eligible: bool
    extractor_version: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class PlannedSubquery:
    subquery_id: str
    text: str
    route: str
    required_fields: List[str] = field(default_factory=list)
    expected_sources: List[str] = field(default_factory=list)
    comparison_arm: Optional[str] = None
    entity_id: Optional[str] = None
    entity_label: Optional[str] = None
    entity_aliases: List[str] = field(default_factory=list)
    evidence_category: Optional[str] = None
    comparison_dimension: Optional[str] = None
    comparison_metric: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class RetrievalPolicy:
    initial_k: int
    final_k: int
    dense_weight: float
    lexical_weight: float
    field_weight: float
    source_boost: float = 0.0
    require_field_index: bool = False
    require_source_balance: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class SourcePolicy:
    allowed_sources: List[str]
    expected_sources: List[str]
    min_per_source: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class SufficiencyProfile:
    require_numeric_evidence: bool = False
    require_page_for_thesis_numeric: bool = True
    require_comparison_arms: List[str] = field(default_factory=list)
    require_source_coverage: List[str] = field(default_factory=list)
    require_evidence_categories: List[str] = field(default_factory=list)
    min_supporting_items: int = 1

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class SSBRQueryPlan:
    original_query: str
    normalized_query: str
    task_type: str
    question_type: QuestionType
    subqueries: List[PlannedSubquery]
    required_fields: List[str]
    source_policy: SourcePolicy
    retrieval_policy: RetrievalPolicy
    sufficiency_profile: SufficiencyProfile
    missing_constraints: List[str] = field(default_factory=list)
    explicit_entities: List[str] = field(default_factory=list)
    diagnostics: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["subqueries"] = [item.to_dict() for item in self.subqueries]
        data["source_policy"] = self.source_policy.to_dict()
        data["retrieval_policy"] = self.retrieval_policy.to_dict()
        data["sufficiency_profile"] = self.sufficiency_profile.to_dict()
        return data


@dataclass
class EvidenceItem:
    evidence_id: str
    chunk_id: str
    qualified_id: str
    source_type: str
    source_label: str
    sample_id: str
    document_title: str
    section_heading: str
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
    matched_fields: List[str] = field(default_factory=list)
    comparison_arm: Optional[str] = None
    conflict: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class EvidencePool:
    items: List[EvidenceItem] = field(default_factory=list)
    support_groups: Dict[str, List[str]] = field(default_factory=dict)
    conflicts: List[Dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "items": [item.to_dict() for item in self.items],
            "support_groups": self.support_groups,
            "conflicts": self.conflicts,
            "source_distribution": self.source_distribution(),
            "field_coverage": self.field_coverage(),
        }

    def source_distribution(self) -> Dict[str, int]:
        output: Dict[str, int] = {}
        for item in self.items:
            output[item.source_type] = output.get(item.source_type, 0) + 1
        return output

    def field_coverage(self) -> Dict[str, int]:
        output: Dict[str, int] = {}
        for item in self.items:
            fields = item.matched_fields or ([item.metric_name] if item.metric_name else [])
            for field_name in fields:
                if field_name:
                    output[field_name] = output.get(field_name, 0) + 1
        return output

    def to_prompt_content(self, max_items: int = 12) -> str:
        lines: List[str] = []
        for index, item in enumerate(self.items[:max_items], 1):
            value = ""
            if item.value:
                value = f" value={item.value}{(' ' + item.unit) if item.unit else ''}"
            page = f" page={item.page}" if item.page else ""
            fields = ",".join(item.matched_fields or [])
            lines.extend(
                [
                    f"## Evidence {index}: {item.evidence_id}",
                    f"- source: {item.source_type}::{item.sample_id}",
                    f"- document: {item.document_title}",
                    f"- section: {item.section_heading}",
                    f"- claim_type: {item.claim_type}",
                    f"- metric: {item.metric_name or 'unspecified'}{value}{page}",
                    f"- numeric_eligible: {item.numeric_evidence_eligible}",
                    f"- matched_fields: {fields or 'none'}",
                    item.evidence_text.strip(),
                    "",
                ]
            )
        if len(self.items) > max_items:
            lines.append(f"... {len(self.items) - max_items} more evidence items omitted")
        return "\n".join(lines).strip()


@dataclass
class EvidenceSufficiencyReport:
    status: Literal["sufficient", "partial", "insufficient", "conflict"]
    missing_requirements: List[str]
    allowed_answer_modes: List[str]
    blocked_claim_types: List[str]
    rationale: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class AnswerContext:
    query: str
    query_plan: SSBRQueryPlan
    evidence_pool: EvidencePool
    sufficiency: EvidenceSufficiencyReport
    structured_evidence_summary: str
    citation_requirements: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "query": self.query,
            "query_plan": self.query_plan.to_dict(),
            "evidence_pool": self.evidence_pool.to_dict(),
            "sufficiency": self.sufficiency.to_dict(),
            "structured_evidence_summary": self.structured_evidence_summary,
            "citation_requirements": self.citation_requirements,
        }


@dataclass
class RetrievalTrace:
    workflow_version: str = "v2"
    question_type: str = ""
    subqueries: List[Dict[str, Any]] = field(default_factory=list)
    index_versions: Dict[str, Any] = field(default_factory=dict)
    candidate_counts: Dict[str, int] = field(default_factory=dict)
    source_distribution: Dict[str, int] = field(default_factory=dict)
    score_breakdowns: List[Dict[str, Any]] = field(default_factory=list)
    sufficiency_status: str = ""
    validation_result: Dict[str, Any] = field(default_factory=dict)
    timings_ms: Dict[str, float] = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class RAGWorkflowRequest:
    query: str
    task_type: Literal["answer", "search_only", "synthesize", "design_formula", "compare"]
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
    search_time_ms: int
    rerank_time_ms: int

    def to_dict(self) -> Dict[str, Any]:
        return {
            "query_plan": self.query_plan.to_dict(),
            "raw_candidate_count": len(self.raw_candidates),
            "ranked_result_count": len(self.ranked_results),
            "fused_evidence": self.fused_evidence.to_dict(),
            "sufficiency": self.sufficiency.to_dict(),
            "answer_context": self.answer_context.to_dict(),
            "trace": self.trace.to_dict(),
            "search_time_ms": self.search_time_ms,
            "rerank_time_ms": self.rerank_time_ms,
        }
