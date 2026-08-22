from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from rag_search import RAGSearchEngine
from models import AnswerType, ConfidenceLevel, GeneratedAnswer
from qa_engine import QAEngine, QAEngineConfig
from utils.evidence_fusion import EvidenceFusion
from utils.evidence_sufficiency import EvidenceSufficiencyEvaluator
from utils.field_index import FieldIndex
from utils.query_planner import SSBRQueryPlanner
from utils.question_rewriter import QueryRewriteResult
from utils.rag_ingestion import prepare_rag_document
from utils.rag_v2_models import (
    AnswerContext,
    EvidencePool,
    EvidenceSufficiencyReport,
    RAGWorkflowResult,
    RetrievalTrace,
)
from utils.vector_store import VectorStore


class FakeEmbedding:
    def embed(self, _text):
        return [1.0, 0.0]

    def is_available(self):
        return True


class FakeStore:
    def __init__(self, hits):
        self.hits = hits

    def count(self):
        return max(1, len(self.hits))

    def search(self, _query_embedding, top_k=5):
        return self.hits[:top_k]


class FakeCache:
    source_label = "journal"

    def __init__(self, chunks):
        self.store = FakeStore([])
        self._chunks = chunks

    def load(self):
        return True

    def get_all_summaries(self):
        return self._chunks

    def check_updates(self, _chunks):
        return [], []

    def build_cache(self, *_args, **_kwargs):
        return 0


class FakeQuestionRewriter:
    def __init__(self, rewritten_query: str | None = None):
        self.rewritten_query = rewritten_query

    def rewrite(self, query):
        rewritten = self.rewritten_query or query
        return QueryRewriteResult(
            original_query=query,
            rewritten_query=rewritten,
            retrieval_query=rewritten,
            preserved_terms=[],
            validation_status="accepted" if rewritten != query else "skipped",
            used=rewritten != query,
            provider="fake",
            model="fake",
        )


def _summary(content: str, sample_id: str = "SSBR-T1"):
    return {
        "sample_id": sample_id,
        "path": f"{sample_id}/summary.md",
        "content": content,
        "file_hash": "source-hash",
        "mtime": 1.0,
        "source_metadata": {"title": f"{sample_id} title"},
    }


def test_rag_v2_ingestion_stable_ids_and_dedupes_admin_sections():
    content = """
# Sample

## Results
Tensile strength was 22.1 MPa after silica coupling.

## TODO
internal workflow note that must be skipped

## Results duplicate
Tensile strength was 22.1 MPa after silica coupling.
"""
    chunks1, skipped1 = prepare_rag_document(
        _summary(content),
        source_type="journal",
        source_label="journal",
        knowledge_base="journal",
        chunk_mode="markdown",
        chunk_size=800,
        chunk_overlap=120,
    )
    chunks2, skipped2 = prepare_rag_document(
        _summary(content),
        source_type="journal",
        source_label="journal",
        knowledge_base="journal",
        chunk_mode="markdown",
        chunk_size=800,
        chunk_overlap=120,
    )

    assert [chunk["id"] for chunk in chunks1] == [chunk["id"] for chunk in chunks2]
    assert any("Tensile strength" in chunk["content"] for chunk in chunks1)
    assert all("internal workflow note" not in chunk["content"] for chunk in chunks1)
    assert skipped1["duplicate_chunk"] == skipped2["duplicate_chunk"]


def test_field_index_extracts_numeric_records_and_marks_thesis_page_requirement(tmp_path):
    chunks, _ = prepare_rag_document(
        _summary("## Results\nTensile strength increased to 22.1 MPa without page evidence.", "THESIS-T1"),
        source_type="thesis",
        source_label="thesis",
        knowledge_base="thesis",
        chunk_mode="markdown",
        chunk_size=800,
        chunk_overlap=120,
    )
    index = FieldIndex(tmp_path / "field.sqlite")
    assert index.rebuild_source("thesis", chunks) >= 1

    hits = index.search("tensile strength MPa", "thesis", top_k=5, required_fields=["tensile_strength"])
    assert hits
    metadata = hits[0][3]
    assert "tensile_strength" in metadata["matched_fields"]
    assert metadata["field_records"][0]["numeric_evidence_eligible"] is False


def test_field_index_deduplicates_main_and_fts_records(tmp_path):
    chunks, _ = prepare_rag_document(
        _summary(
            "## Results\n"
            "Tensile strength increased to 22.1 MPa.\n"
            "Tensile strength increased to 22.1 MPa.",
            "J-DUP",
        ),
        source_type="journal",
        source_label="journal",
        knowledge_base="journal",
        chunk_mode="markdown",
        chunk_size=800,
        chunk_overlap=120,
    )
    index = FieldIndex(tmp_path / "field.sqlite")

    assert index.rebuild_source("journal", chunks) == 1
    assert index.source_count("journal") == 1
    assert (
        index.conn.execute(
            "SELECT COUNT(*) AS count FROM field_records_fts WHERE source_type = ?",
            ("journal",),
        ).fetchone()["count"]
        == 1
    )
    assert (
        index.conn.execute(
            "SELECT record_count FROM source_meta WHERE source_type = ?",
            ("journal",),
        ).fetchone()["record_count"]
        == 1
    )


def test_vector_store_uses_safe_chroma_hnsw_metadata_by_default(tmp_path, monkeypatch):
    monkeypatch.delenv("RAG_CHROMA_HNSW_SYNC_THRESHOLD", raising=False)
    monkeypatch.delenv("RAG_CHROMA_HNSW_BATCH_SIZE", raising=False)

    metadata = VectorStore(tmp_path / "chroma", "test_collection")._collection_metadata()

    assert metadata["hnsw:space"] == "cosine"
    assert metadata["hnsw:sync_threshold"] == 5000
    assert metadata["hnsw:batch_size"] == 500


def test_query_planner_formula_design_requires_field_index_and_source_balance():
    plan = SSBRQueryPlanner().plan(
        "Design SSBR formula for high wet grip and low rolling resistance",
        task_type="design_formula",
        constraints={"target_properties": {"tan_delta_0c": "high", "tan_delta_60c": "low"}},
    )

    assert plan.question_type == "formula_design"
    assert plan.retrieval_policy.require_field_index is True
    assert plan.retrieval_policy.require_source_balance is True
    assert len(plan.subqueries) == 4
    assert set(plan.source_policy.expected_sources) == {
        "journal",
        "thesis",
        "patent",
    }


def test_query_planner_extracts_explicit_sample_ids_and_sources():
    plan = SSBRQueryPlanner().plan(
        "Find the key evidence for Journal-001 functional group and mechanical performance.",
        task_type="answer",
    )

    assert plan.explicit_entities == ["journal::Journal-001"]
    assert plan.source_policy.allowed_sources == ["journal"]
    assert plan.source_policy.expected_sources == ["journal"]


def test_query_planner_locked_type_inherits_preclassified_source_policy():
    plan = SSBRQueryPlanner().plan(
        "journal evidence for SSBR with expanded thesis terms",
        task_type="answer",
        constraints={
            "locked_question_type": "journal_only",
            "preclassified_question_type": "journal_only",
            "query_rewrite": {
                "pre_plan": {
                    "required_fields": [],
                    "source_policy": {
                        "allowed_sources": ["journal"],
                        "expected_sources": ["journal"],
                        "min_per_source": 1,
                    },
                }
            },
        },
    )

    assert plan.question_type == "journal_only"
    assert plan.source_policy.allowed_sources == ["journal"]
    assert plan.diagnostics["source_policy_origin"] == "preclassified"


def test_evidence_sufficiency_blocks_thesis_numeric_without_page():
    class Result:
        sample_id = "THESIS-T1"
        source_type = "thesis"
        source_label = "thesis"
        document_title = "Thesis"
        summary_path = "thesis.md"
        chunk_id = "thesis::THESIS-T1::chunk-a"
        section_heading = "Results"
        similarity = 0.9
        final_score_components = {}
        rerank_score = 0.9
        content = "Tensile strength was 22.1 MPa."
        evidence_view = content
        metadata = {
            "hit_chunk": content,
            "matched_fields": ["tensile_strength"],
            "numeric_evidence_eligible": False,
        }

        @property
        def qualified_id(self):
            return f"{self.source_type}::{self.sample_id}"

    plan = SSBRQueryPlanner().plan("What is the tensile strength in MPa?", task_type="answer")
    pool = EvidenceFusion().fuse([Result()], plan)
    report = EvidenceSufficiencyEvaluator().evaluate(plan, pool)

    assert report.status in {"partial", "insufficient"}
    assert "numeric_claims" in report.blocked_claim_types
    assert "thesis_numeric_page_evidence" in report.missing_requirements


def test_rag_search_v2_field_route_returns_field_hit(monkeypatch, tmp_path):
    chunks, _ = prepare_rag_document(
        _summary("## Results\nTensile strength was 22.1 MPa. PDF p.12", "SSBR-T1"),
        source_type="journal",
        source_label="journal",
        knowledge_base="journal",
        chunk_mode="markdown",
        chunk_size=800,
        chunk_overlap=120,
    )
    field_index = FieldIndex(tmp_path / "field.sqlite")
    field_index.rebuild_source("journal", chunks)

    import rag_search as rag_search_module

    monkeypatch.setattr(rag_search_module, "get_field_index", lambda: field_index)
    engine = RAGSearchEngine(
        embedding_service=FakeEmbedding(),
        source_types=["journal"],
        workflow_version="v2",
    )
    engine.enable_hybrid = False
    engine._vector_caches = {"journal": FakeCache(chunks)}

    plan = SSBRQueryPlanner().plan("tensile strength MPa", task_type="answer")
    results = engine.search_with_plan(plan, k=3)

    assert results
    assert results[0].metadata["field_score"] > 0
    assert "tensile_strength" in results[0].metadata["matched_fields"]
    assert results[0].metadata["score_breakdown"]["field_score"] > 0


def test_qa_engine_answer_uses_rag_v2_answer_context(monkeypatch):
    plan = SSBRQueryPlanner().plan("unknown numeric target", task_type="answer")
    pool = EvidencePool()
    report = EvidenceSufficiencyReport(
        status="insufficient",
        missing_requirements=["no_retrieved_evidence"],
        allowed_answer_modes=["abstention"],
        blocked_claim_types=["all"],
        rationale="no evidence",
    )
    context = AnswerContext(
        query="unknown numeric target",
        query_plan=plan,
        evidence_pool=pool,
        sufficiency=report,
        structured_evidence_summary="",
        citation_requirements={"require_evidence_ids": True},
    )
    workflow_result = RAGWorkflowResult(
        query_plan=plan,
        raw_candidates=[],
        ranked_results=[],
        fused_evidence=pool,
        sufficiency=report,
        answer_context=context,
        trace=RetrievalTrace(question_type=plan.question_type, sufficiency_status=report.status),
        search_time_ms=1,
        rerank_time_ms=0,
    )

    class FakeWorkflow:
        def run(self, request):
            assert request.task_type == "answer"
            assert request.query == "expanded unknown numeric target"
            assert request.original_query == "unknown numeric target"
            assert request.constraints["query_rewrite"]["used"] is True
            return workflow_result

    class FakeGenerator:
        seen_context = None

        def generate(self, query, ranked_results, answer_type, evidence_packets=None, answer_context=None):
            self.seen_context = answer_context
            return GeneratedAnswer(
                answer_text="blocked by v2",
                answer_type=AnswerType.GUIDANCE,
                citations=[],
                confidence=ConfidenceLevel.LOW,
                query=query,
                source_samples=[],
                generation_time_ms=0,
                model_used="fake",
                evidence_packets=[],
                post_generation_validation={"valid": True},
            )

        def generate_fallback(self, query, error):
            raise AssertionError("v2 answer path should not fall back")

    monkeypatch.setenv("RAG_WORKFLOW_VERSION", "v2")
    generator = FakeGenerator()
    engine = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        answer_generator=generator,
        question_rewriter=FakeQuestionRewriter("expanded unknown numeric target"),
    )
    engine._rag_workflow_v2 = FakeWorkflow()

    response = engine.answer("unknown numeric target")

    assert response.answer.answer_text == "blocked by v2"
    assert generator.seen_context is context
    assert response.diagnostics["evidence_sufficiency"]["status"] == "insufficient"
    assert response.diagnostics["query_rewrite"]["retrieval_query"] == "expanded unknown numeric target"


def test_rag_v2_golden_dataset_has_required_coverage():
    from evaluation.rag_v2_benchmark import load_dataset, validate_dataset

    rows = load_dataset()
    report = validate_dataset(rows)

    assert report["case_count"] >= 60
    assert report["by_task_type"]["answer"] > 0
    assert report["by_task_type"]["synthesize"] > 0
    assert report["by_task_type"]["design_formula"] > 0
    assert report["by_task_type"]["compare"] > 0
    assert report["by_question_type"]["numeric_evidence"] > 0
    assert report["by_question_type"]["formula_design"] > 0
    assert report["by_question_type"]["comparison"] > 0
    assert report["by_question_type"]["cross_kb_synthesis"] > 0
