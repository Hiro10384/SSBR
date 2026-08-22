import unittest

from scripts.rag_search import (
    LITERATURE_KB_WEIGHT,
    THESIS_KB_WEIGHT,
    THESIS_QUERY_WEIGHT,
    RAGSearchEngine,
)


class _FakeEmbeddingService:
    def is_available(self) -> bool:
        return True

    def embed(self, _text: str) -> list[float]:
        return [1.0, 0.0, 0.0]


class RetrievalTuningTests(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = RAGSearchEngine(embedding_service=_FakeEmbeddingService(), use_cache=False)

    def test_thesis_weight_is_query_sensitive(self) -> None:
        metadata = {"knowledge_base": "thesis", "source_type": "thesis"}

        ordinary_weight = self.engine._kb_weight(metadata, "How can silica dispersion be improved?")
        thesis_weight = self.engine._kb_weight(metadata, "What does this thesis report about S-SBR?")

        self.assertEqual(ordinary_weight, THESIS_KB_WEIGHT)
        self.assertEqual(thesis_weight, THESIS_QUERY_WEIGHT)
        self.assertGreater(thesis_weight, ordinary_weight)

    def test_literature_weight_stays_neutral(self) -> None:
        metadata = {"knowledge_base": "", "source_type": "english_literature_pdf"}
        self.assertEqual(self.engine._kb_weight(metadata, "any query"), LITERATURE_KB_WEIGHT)

    def test_rejected_sample_is_preserved_for_explicit_query(self) -> None:
        metadata = {"kb_status": "rejected"}
        explicit = self.engine._adjust_similarity_for_kb_status(0.9, "Why is SSBR-100 rejected?", "SSBR-100", metadata)
        self.assertAlmostEqual(explicit, 0.9 * LITERATURE_KB_WEIGHT)
        self.assertEqual(metadata["kb_status_adjustment"], "none")


if __name__ == "__main__":
    unittest.main()
