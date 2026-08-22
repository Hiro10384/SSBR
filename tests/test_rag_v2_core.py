import os
import tempfile
import unittest
from pathlib import Path

from scripts.models import Candidate, ConfidenceLevel, GeneratedAnswer, AnswerType
from scripts.qa_engine import QAEngine, QAEngineConfig
from scripts.rag_search import RAGSearchEngine, SearchResult
from scripts.rag_v2.evidence_fusion import EvidenceFusion
from scripts.rag_v2.field_index import SSBRFieldIndex
from scripts.rag_v2.ingestion import build_ingestion_manifest
from scripts.rag_v2.models import PreparedChunk, RAGWorkflowRequest, SSBRFieldRecord
from scripts.rag_v2.query_planner import SSBRQueryPlanner
from scripts.rag_v2.sufficiency import EvidenceSufficiencyEvaluator
from scripts.utils.question_rewriter import QueryRewriteResult


class _Env:
    def __init__(self, **values: str):
        self.values = values
        self.previous: dict[str, str | None] = {}

    def __enter__(self):
        for key, value in self.values.items():
            self.previous[key] = os.environ.get(key)
            os.environ[key] = value

    def __exit__(self, *_exc):
        for key, value in self.previous.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def _write_fixture(root: Path) -> tuple[Path, Path]:
    journal = root / "journal"
    thesis = root / "thesis"
    journal.mkdir()
    thesis.mkdir()
    (journal / "SSBR-001.md").write_text(
        """---
sample_id: SSBR-001
paper_title: Amino SSBR paper
---
# Amino SSBR paper
## Dynamic performance
The silica-filled SSBR compound reports tan delta at 60 C = 0.103 and tensile strength 16 MPa.

| Metric | Value |
| Payne effect | 0.22 |
""",
        encoding="utf-8",
    )
    (thesis / "THESIS-001.md").write_text(
        """---
thesis_id: THESIS-001
title: Silica thesis
---
# Silica thesis
## Processing
Reactive mixing used TESPT at 150 C for 10 min with S-SBR and silica.
""",
        encoding="utf-8",
    )
    return journal, thesis


class RagV2CoreTests(unittest.TestCase):
    def test_ingestion_manifest_stable_chunks_and_skip_reasons(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            journal, thesis = _write_fixture(root)
            manifest_path = root / "manifest.json"

            first = build_ingestion_manifest(manifest_path, journal_dir=journal, thesis_dir=thesis)
            second = build_ingestion_manifest(manifest_path, journal_dir=journal, thesis_dir=thesis)

            self.assertEqual([c.chunk_id for c in first.chunks], [c.chunk_id for c in second.chunks])
            self.assertGreaterEqual(first.manifest["chunk_count"], 2)
            self.assertIn("source_signature", first.manifest)
            table_chunks = [chunk for chunk in first.chunks if chunk.metadata.get("table_id")]
            self.assertTrue(table_chunks)

    def test_field_index_extracts_numeric_and_demotes_thesis_without_page(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            journal, thesis = _write_fixture(root)
            ingestion = build_ingestion_manifest(root / "manifest.json", journal_dir=journal, thesis_dir=thesis)
            index = SSBRFieldIndex(root / "field.sqlite")
            count = index.build(ingestion.chunks, manifest_signature="sig", force=True)

            self.assertGreater(count, 0)
            hits = index.search("tan delta at 60 C", required_fields=["tanδ@60℃"], limit=5)
            self.assertTrue(any(hit.metric_name == "tanδ@60℃" and hit.raw_value for hit in hits))
            thesis_hits = index.search("temperature time TESPT", required_fields=["temperature", "time"], limit=10)
            self.assertTrue(any(hit.source_type == "thesis" for hit in thesis_hits))
            self.assertTrue(
                all(not hit.numeric_evidence_eligible for hit in thesis_hits if hit.source_type == "thesis" and hit.raw_value)
            )

    def test_query_planner_hard_routes(self) -> None:
        planner = SSBRQueryPlanner()

        numeric = planner.plan(RAGWorkflowRequest("What tire-performance values are reported?", "answer", 5))
        self.assertEqual(numeric.question_type, "numeric_evidence")
        self.assertTrue(numeric.sufficiency_profile.require_numeric)
        self.assertTrue(numeric.subqueries[0].must_keep_field_hits)

        compare = planner.plan(
            RAGWorkflowRequest(
                "Compare carboxyl and epoxy functionalization",
                "compare",
                6,
                constraints={"scheme_names": ["carboxyl", "epoxy"]},
            )
        )
        self.assertEqual(compare.question_type, "comparison")
        self.assertEqual(len(compare.subqueries), 2)
        self.assertEqual(
            compare.sufficiency_profile.require_comparison_sides,
            ["functionalization:carboxyl", "functionalization:epoxy"],
        )

        formula = planner.plan(RAGWorkflowRequest("High wet grip and low rolling resistance", "design_formula", 8))
        self.assertEqual(formula.question_type, "formula_design")
        self.assertEqual(set(formula.sufficiency_profile.require_formula_categories), {
            "structure_modification",
            "filler_coupling",
            "performance_metrics",
            "mechanism",
        })

        abstention = planner.plan(
            RAGWorkflowRequest(
                "Give a precise formulation with unsupported exact percentages and cure temperature.",
                "design_formula",
                4,
            )
        )
        self.assertEqual(abstention.question_type, "abstention")

        locked = planner.plan(
            RAGWorkflowRequest(
                "Explain silica dispersion mechanism with tan delta and tensile strength evidence",
                "answer",
                5,
                constraints={
                    "locked_question_type": "mechanism_explanation",
                    "preclassified_question_type": "mechanism_explanation",
                    "query_rewrite": {
                        "pre_plan": {
                            "required_fields": ["tensile strength"],
                        }
                    },
                },
            )
        )
        self.assertEqual(locked.question_type, "mechanism_explanation")
        self.assertTrue(locked.diagnostics["type_lock_applied"])
        self.assertEqual(locked.required_fields, ["tensile strength"])

        source_locked = planner.plan(
            RAGWorkflowRequest(
                "journal evidence for SSBR with expanded thesis dissertation terms",
                "answer",
                5,
                constraints={
                    "locked_question_type": "journal_only",
                    "preclassified_question_type": "journal_only",
                    "query_rewrite": {
                        "pre_plan": {
                            "required_fields": [],
                            "source_policy": {
                                "mode": "journal_only",
                                "require_journal": True,
                                "require_thesis": False,
                            },
                        }
                    },
                },
            )
        )
        self.assertEqual(source_locked.question_type, "journal_only")
        self.assertEqual(source_locked.source_policy.mode, "journal_only")
        self.assertEqual(source_locked.diagnostics["source_policy_origin"], "preclassified")

    def test_evidence_fusion_and_sufficiency_detect_conflicts_and_missing_sides(self) -> None:
        planner = SSBRQueryPlanner()
        plan = planner.plan(
            RAGWorkflowRequest(
                "Compare carboxyl and epoxy functionalization",
                "compare",
                4,
                constraints={"scheme_names": ["carboxyl", "epoxy"]},
            )
        )
        ranked = [
            Candidate(
                sample_id="SSBR-001",
                similarity=0.9,
                content="Carboxyl SSBR evidence reports tensile strength 16 MPa.",
                summary_path="",
                metadata={"source_type": "journal", "target_entity": "carboxyl", "score_breakdown": {"final_score": 0.9}},
                chunk_id="chunk-1",
                evidence_view="Carboxyl SSBR evidence reports tensile strength 16 MPa.",
            )
        ]
        records = [
            SSBRFieldRecord(
                chunk_id="chunk-1",
                qualified_id="SSBR-001",
                source_type="journal",
                metric_name="tensile strength",
                raw_value="16",
                normalized_value=16.0,
                unit="MPa",
                condition=None,
                material_entity="carboxyl",
                page=None,
                evidence_text="Carboxyl SSBR evidence reports tensile strength 16 MPa.",
                confidence=0.9,
                extractor_version="test",
            )
        ]
        pool = EvidenceFusion().fuse(query_plan=plan, ranked_results=ranked, field_records=records)
        report = EvidenceSufficiencyEvaluator().evaluate(plan, pool)

        self.assertEqual(pool.items[0].support_group, "functionalization:carboxyl")
        self.assertIn("comparative_superiority_for_missing_sides", report.blocked_claim_types)
        self.assertTrue(any("epoxy" in missing for missing in report.missing_requirements))

    def test_search_v2_merge_keeps_field_hits_and_score_breakdown(self) -> None:
        engine = RAGSearchEngine(use_cache=False)
        dense = SearchResult(
            "SSBR-001",
            0.2,
            "a",
            "low",
            content="dense",
            chunk_id="chunk-1",
            metadata={"source_type": "journal", "dense_score": 0.2, "retrieval_channels": ["dense"]},
        )
        field = SearchResult(
            "SSBR-001",
            0.9,
            "a",
            "high",
            content="field",
            chunk_id="chunk-1",
            metadata={
                "source_type": "journal",
                "field_score": 0.9,
                "matched_fields": ["tanδ@60℃"],
                "retrieval_channels": ["field"],
            },
        )
        merged = engine._merge_v2_results([dense, field])
        engine._finalize_v2_score(merged[0], "sq-main")

        self.assertIn("field", merged[0].metadata["retrieval_channels"])
        self.assertIn("dense", merged[0].metadata["retrieval_channels"])
        self.assertEqual(merged[0].metadata["score_breakdown"]["matched_fields"], ["tanδ@60℃"])
        self.assertGreater(merged[0].metadata["score_breakdown"]["field_score"], 0)

    def test_v2_vector_builder_uses_prepared_chunk_ids_and_metadata(self) -> None:
        class FakeStore:
            persist_dir = Path("fake")
            collection_name = "ssbr_direct_english_summaries_v2"

            def __init__(self):
                self.metadatas = {}
                self.upserts = []

            def clear(self):
                self.metadatas = {}

            def close(self):
                pass

            def get_all_metadatas(self):
                return self.metadatas

            def delete_documents(self, _doc_ids):
                pass

            def add_documents(self, doc_ids, contents, embeddings, metadatas):
                self.upserts.append((doc_ids, contents, embeddings, metadatas))
                self.metadatas.update(dict(zip(doc_ids, metadatas)))

        class FakeCache:
            knowledge_base = "journal"

            def __init__(self):
                self.store = FakeStore()

        class FakeEmbedding:
            backend = "fake"
            model = "fake-model"

            def embedding_signature(self):
                return "fake-signature"

            def embed_batch(self, texts):
                return [[1.0, 0.0, 0.0] for _ in texts]

        engine = RAGSearchEngine(embedding_service=FakeEmbedding(), use_cache=False)
        cache = FakeCache()
        chunk = PreparedChunk(
            chunk_id="journal-stable-id",
            source_type="journal",
            source_file="SSBR-001.md",
            qualified_id="SSBR-001",
            document_title="Paper",
            section_path=["Paper", "Dynamic"],
            content="tan delta at 60 C = 0.103",
            content_hash="hash",
            metadata={
                "source_type": "journal",
                "content_hash": "hash",
                "functionalization": {"reagent": "MPTES"},
            },
        )

        updated = engine._build_v2_vector_cache_from_prepared_chunks(cache, [chunk], force_rebuild=True)

        self.assertEqual(updated, 1)
        doc_ids, _contents, _embeddings, metadatas = cache.store.upserts[0]
        self.assertEqual(doc_ids, ["journal-stable-id"])
        self.assertEqual(metadatas[0]["ingestion_schema_version"], "ssbr-rag-v2")
        self.assertEqual(metadatas[0]["rag_workflow_version"], "v2")
        self.assertIsInstance(metadatas[0]["functionalization"], str)


class _FakeSearchEngine:
    last_stage_timings_ms = {"v2_search_total": 1}
    last_diagnostics = {"rag_workflow_version": "v2"}
    last_v2_index_versions = {"field_index_path": "test.sqlite", "ready": True}

    def __init__(self):
        self.last_v2_field_records = []
        self.last_query_plan = None

    def search_v2(self, plan):
        self.last_query_plan = plan
        self.last_v2_field_records = [
            SSBRFieldRecord(
                chunk_id="chunk-1",
                qualified_id="SSBR-001",
                source_type="journal",
                metric_name="tensile strength",
                raw_value="16",
                normalized_value=16.0,
                unit="MPa",
                condition=None,
                material_entity=None,
                page=None,
                evidence_text="SSBR-001 reports tensile strength 16 MPa for amino functionalized SSBR.",
                confidence=0.9,
                extractor_version="test",
            )
        ]
        return [
            Candidate(
                sample_id="SSBR-001",
                similarity=0.9,
                content="SSBR-001 reports tensile strength 16 MPa for amino functionalized SSBR.",
                summary_path="",
                metadata={
                    "source_type": "journal",
                    "score_breakdown": {
                        "dense_score": 0.8,
                        "lexical_score": 0.4,
                        "field_score": 0.9,
                        "quality_score": 0.0,
                        "rerank_score": None,
                        "source_boost": 0.0,
                        "final_score": 0.9,
                        "matched_fields": ["tensile strength"],
                        "retrieval_route": "dense+field",
                        "subquery_id": "sq-main",
                    },
                },
                chunk_id="chunk-1",
                evidence_view="SSBR-001 reports tensile strength 16 MPa for amino functionalized SSBR.",
            )
        ]


class _FakeAnswerGenerator:
    def generate_from_context(self, context):
        evidence_id = context.evidence_pool.items[0].evidence_id
        return GeneratedAnswer(
            answer_text=f"The supported tensile strength is 16 MPa [{evidence_id}].",
            answer_type=AnswerType.DIRECT,
            citations=[],
            confidence=ConfidenceLevel.HIGH,
            query=context.query,
            source_samples=["SSBR-001"],
            generation_time_ms=1,
            model_used="fake",
        )

    def generate_guidance(self, query):
        return GeneratedAnswer(
            answer_text="No evidence found.",
            answer_type=AnswerType.GUIDANCE,
            citations=[],
            confidence=ConfidenceLevel.LOW,
            query=query,
            source_samples=[],
            generation_time_ms=1,
            model_used="fake",
        )


class _StaticRewriter:
    def __init__(self, rewritten_query: str):
        self.rewritten_query = rewritten_query

    def rewrite(self, query: str) -> QueryRewriteResult:
        return QueryRewriteResult(
            original_query=query,
            rewritten_query=self.rewritten_query,
            retrieval_query=self.rewritten_query,
            preserved_terms=[],
            validation_status="accepted",
            used=True,
            provider="fake",
            model="fake-rewriter",
            elapsed_ms=1,
            fallback_reason="",
        )


class RagV2QAIntegrationTests(unittest.TestCase):
    def test_answer_uses_v2_workflow_and_metadata_when_enabled(self) -> None:
        engine = QAEngine(
            config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
            search_engine=_FakeSearchEngine(),
            answer_generator=_FakeAnswerGenerator(),
        )
        with _Env(RAG_WORKFLOW_VERSION="v2", RAG_QUERY_REWRITE_ENABLED="false"):
            response = engine.answer("What tensile strength is reported?", top_k=1)

        self.assertEqual(response.workflow_metadata["rag_workflow_version"], "v2")
        self.assertEqual(response.workflow_metadata["evidence_sufficiency"]["status"], "sufficient")
        self.assertEqual(response.post_generation_validation["unsupported_numbers"], [])
        self.assertIn("retrieval_trace", response.workflow_metadata)

    def test_answer_uses_retrieval_query_but_keeps_original_answer_context(self) -> None:
        search_engine = _FakeSearchEngine()
        engine = QAEngine(
            config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
            search_engine=search_engine,
            answer_generator=_FakeAnswerGenerator(),
        )
        engine._question_rewriter = _StaticRewriter(
            "In SSBR silica composite systems, retrieve functionalization strategies for filler dispersion and tensile strength evidence."
        )
        with _Env(RAG_WORKFLOW_VERSION="v2", RAG_QUERY_REWRITE_ENABLED="true"):
            response = engine.answer("improve dispersion", top_k=1)

        self.assertIsNotNone(search_engine.last_query_plan)
        self.assertEqual(search_engine.last_query_plan.original_query, "improve dispersion")
        self.assertIn("functionalization strategies", search_engine.last_query_plan.normalized_query)
        self.assertEqual(response.answer.query, "improve dispersion")
        rewrite = response.retrieval_diagnostics["query_rewrite"]
        self.assertTrue(rewrite["used"])
        self.assertEqual(rewrite["question_type"], "mechanism_explanation")
        trace_validation = response.workflow_metadata["retrieval_trace"]["validation_result"]
        self.assertTrue(trace_validation["query_rewrite"]["used"])
        self.assertEqual(
            trace_validation["query_planning"]["final_question_type"],
            "mechanism_explanation",
        )

    def test_v1_env_is_ignored_and_v2_workflow_is_still_used(self) -> None:
        engine = QAEngine(
            config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
            search_engine=_FakeSearchEngine(),
            answer_generator=_FakeAnswerGenerator(),
        )
        with _Env(RAG_WORKFLOW_VERSION="v1", RAG_QUERY_REWRITE_ENABLED="false"):
            response = engine.answer("What tensile strength is reported?", top_k=1)

        self.assertEqual(response.workflow_metadata["rag_workflow_version"], "v2")
        self.assertEqual(response.workflow_metadata["evidence_sufficiency"]["status"], "sufficient")


if __name__ == "__main__":
    unittest.main()
