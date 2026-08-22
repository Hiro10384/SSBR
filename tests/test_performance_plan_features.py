import tempfile
import unittest
from pathlib import Path

from scripts.models import Candidate, RankedResult, SampleSummary
from scripts.qa_engine import QAEngine
from scripts.rag_search import RAGSearchEngine, SearchResult
from scripts.reranker import RerankScoreCache, Reranker
from scripts.synthesis.citation_validator import CitationValidator
from scripts.utils.evidence_packer import (
    build_evidence_packets,
    enforce_evidence_constraints,
    validate_generated_answer,
)
from scripts.utils.lexical_index import LexicalIndex
from scripts.utils.query_expansion import classify_query_intent, expand_query


class _FakeEmbeddingService:
    backend = "test"
    model = "unit"
    base_url = "local"

    def is_available(self) -> bool:
        return True

    def embed(self, _text: str) -> list[float]:
        return [1.0, 0.0, 0.0]

    def embedding_signature(self) -> str:
        return "test|unit|local"


class PerformancePlanFeatureTests(unittest.TestCase):
    def test_query_expansion_covers_english_domain_terms(self) -> None:
        expanded = expand_query("How can ESSBR improve wet grip and low rolling resistance with SiO2?")

        self.assertIn("epoxidized ssbr", expanded.terms)
        self.assertIn("wet skid", expanded.terms)
        self.assertIn("low tan delta at 60 c", expanded.terms)
        self.assertIn("silicon dioxide", expanded.terms)
        self.assertEqual(classify_query_intent("Compare thesis and journal evidence"), "cross_kb")
        self.assertEqual(
            classify_query_intent(
                "Which thesis evidence discusses silica-filled tire tread compounds and wet grip balance?"
            ),
            "thesis_pure",
        )
        broad = expand_query("How can functionalization improve silica dispersion in SSBR compounds?")
        self.assertIn("mptes", broad.terms)
        self.assertIn("epoxy", broad.terms)
        self.assertIn("bound rubber", broad.terms)

    def test_explicit_ssbr_range_is_expanded(self) -> None:
        engine = RAGSearchEngine(embedding_service=_FakeEmbeddingService(), use_cache=False)

        self.assertEqual(
            engine._explicit_sample_ids_from_query("Compare SSBR-003 to SSBR-005."),
            ["SSBR-003", "SSBR-004", "SSBR-005"],
        )

    def test_lexical_index_returns_domain_hit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            index = LexicalIndex(Path(tmp) / "lexical.sqlite")
            chunks = [
                {
                    "id": "SSBR-001::chunk-000",
                    "sample_id": "SSBR-001",
                    "path": "SSBR-001/summary.md",
                    "content": "Silica wet grip evidence with tan delta at 0 C.",
                    "hash": "a",
                    "mtime": 1,
                    "metadata": {
                        "sample_id": "SSBR-001",
                        "chunk_id": "SSBR-001::chunk-000",
                        "source_type": "journal",
                        "knowledge_base": "literature",
                        "section_heading": "Dynamic performance",
                        "source_file": "SSBR-001/summary.md",
                    },
                }
            ]

            self.assertTrue(index.build_or_update(chunks, force=True))
            hits = index.search("white carbon black wet skid", limit=5)

            self.assertTrue(hits)
            self.assertEqual(hits[0].sample_id, "SSBR-001")

    def test_fusion_and_source_floor_preserve_cross_kb_candidates(self) -> None:
        engine = RAGSearchEngine(embedding_service=_FakeEmbeddingService(), use_cache=False)
        dense = [
            SearchResult("SSBR-001", 0.9, "a", "high", metadata={"source_type": "journal"}),
            SearchResult("SSBR-002", 0.8, "b", "high", metadata={"source_type": "journal"}),
        ]
        lexical = [
            SearchResult("THESIS-ABCDEF123456", 0.7, "c", "high", metadata={"source_type": "thesis"}),
        ]

        fused = engine._fuse_dense_and_lexical(dense, lexical)
        top = engine._select_top_k_with_source_floor(fused, "cross_kb", 3)
        sources = {engine._source_bucket(result) for result in top}

        self.assertIn("journal", sources)
        self.assertIn("thesis", sources)

        pure_top = engine._select_top_k_with_source_floor(fused, "thesis_pure", 2)
        self.assertEqual(engine._source_bucket(pure_top[0]), "thesis")

    def test_evidence_packet_enforces_thesis_numeric_page_rule(self) -> None:
        result = RankedResult(
            sample_id="THESIS-ABCDEF123456",
            original_rank=1,
            rerank_score=0.8,
            final_rank=1,
            similarity=0.7,
            quality_score=0.9,
            content="The tan delta at 60 C is 0.103, but no page is supplied.",
            metadata={"source_type": "thesis", "document_title": "Test thesis"},
        )

        packet = build_evidence_packets([result])[0]
        validation = validate_generated_answer("The value is 0.103 tan delta [THESIS-ABCDEF123456].", [packet])

        self.assertFalse(packet["numeric_evidence_eligible"])
        self.assertIn("0.103tandelta", validation["unsupported_numbers"])

    def test_post_generation_constraints_remove_untraceable_numbers_and_fill_schema(self) -> None:
        packet = {
            "source_id": "THESIS-ABCDEF123456",
            "functional_group": "amine",
            "reagent": "insufficient evidence",
            "numeric_evidence_eligible": False,
            "key_numeric_values": ["20 min"],
            "uncertainty_notes": ["thesis numeric value lacks page evidence"],
            "evidence_text": "Improved dispersion is described qualitatively.",
            "metadata": {},
        }
        constrained = enforce_evidence_constraints(
            "Recommendation table: use 20 min and cite [THESIS-ABCDEF123456].",
            [packet],
            query_text="Give a formulation recommendation.",
        )
        validation = validate_generated_answer(constrained, [packet], query_text="Give a formulation recommendation.")

        self.assertNotIn("20 min", constrained)
        self.assertIn("Recommended functional group", constrained)
        self.assertIn("Recommended reagent", constrained)
        self.assertIn("Evidence limits", constrained)
        self.assertTrue(validation["passed"])

    def test_readable_citations_preserve_internal_traceability_and_numeric_boundaries(self) -> None:
        sample = SampleSummary(
            sample_id="SSBR-086",
            functional_group="amine",
            functionalization_degree="not reported",
            reagent="not reported",
            method="not reported",
        )
        converted, citations = CitationValidator().validate_and_convert(
            "The evidence is valid [Candidate 1].",
            [sample],
        )
        validation = validate_generated_answer(
            converted,
            [{"source_id": "SSBR-086", "numeric_evidence_eligible": True, "key_numeric_values": []}],
        )

        self.assertIn("(Authors not listed)", converted)
        self.assertNotIn("SSBR-086", converted)
        self.assertEqual(citations[0].sample_id, "SSBR-086")
        self.assertEqual(validation["unsupported_numbers"], [])

    def test_reranker_builds_parent_aware_evidence_view_and_score_cache(self) -> None:
        candidate = Candidate(
            sample_id="SSBR-021",
            similarity=0.8,
            content="Full summary",
            summary_path="summary.md",
            metadata={
                "source_type": "journal",
                "document_title": "In-chain amino SSBR",
                "section_heading": "Morphology",
                "retrieval_channels": ["dense", "lexical"],
            },
            chunk_id="SSBR-021::chunk-001",
            section_heading="Morphology",
            evidence_view="Amino functionalization reduces silica aggregates to 90-125 nm.",
        )
        reranker = Reranker(lazy_load=True)
        view = reranker._build_evidence_view("amino silica dispersion", candidate)

        self.assertIn("Document title: In-chain amino SSBR", view)
        self.assertIn("Retrieved evidence:", view)

        with tempfile.TemporaryDirectory() as tmp:
            cache = RerankScoreCache(Path(tmp) / "scores.sqlite", enabled=True)
            key = cache.key_for("query", candidate, "BAAI/bge-reranker-base", view)
            self.assertEqual(cache.get_many([key]), {})
            cache.put_many({key: 0.42})
            self.assertEqual(cache.get_many([key])[key], 0.42)

    def test_synthesis_coverage_selector_preserves_mechanism_routes(self) -> None:
        engine = QAEngine()
        query = "How can functionalization improve silica dispersion in SSBR compounds?"

        def result(sample_id: str, score: float, text: str, metadata: dict | None = None) -> RankedResult:
            return RankedResult(
                sample_id=sample_id,
                original_rank=1,
                rerank_score=score,
                final_rank=1,
                similarity=score,
                quality_score=1.0,
                content=text,
                metadata=metadata or {},
                evidence_view=text,
                final_score=score,
            )

        ranked = [
            result("SSBR-018", 1.40, "chain_end amino functionalization improves silica dispersion."),
            result("SSBR-003", 1.15, "low-level MPTES alkoxysilane silica dispersion."),
            result("SSBR-021", 1.30, "in_chain amino functionalization reduces silica aggregate size."),
            result(
                "SSBR-005",
                1.05,
                "in_chain MPTES alkoxysilane highest grafting 70 MPTES 9.5% best Payne bound rubber.",
            ),
            result(
                "SSBR-062",
                0.95,
                "in_chain epoxy ESSBR coupling agent improves silica surface interaction without volatile VOC-free byproducts.",
                {"functionalization_type": "in_chain"},
            ),
            result("SSBR-061", 1.20, "chain_end APTES amino ethoxysilane bound rubber."),
        ]

        selected = engine._select_coverage_aware_results(query, ranked, top_k=5)
        selected_ids = {item.sample_id for item in selected}

        self.assertTrue({"SSBR-005", "SSBR-018", "SSBR-021", "SSBR-062"}.issubset(selected_ids))


if __name__ == "__main__":
    unittest.main()
