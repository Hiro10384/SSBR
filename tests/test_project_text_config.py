from pathlib import Path
import unittest


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class ProjectTextConfigTests(unittest.TestCase):
    def test_env_example_has_english_runtime_defaults(self) -> None:
        text = (PROJECT_ROOT / ".env.example").read_text(encoding="utf-8")

        self.assertIn("RAG_INTERPRETATIONS_DIR=english_literature_kb/interpretations", text)
        self.assertIn("RAG_COLLECTION_NAME=ssbr_direct_english_summaries", text)
        self.assertIn("RAG_THESIS_QUERY_WEIGHT=1.05", text)
        self.assertIn("RAG_AUTO_UPDATE_INDEX=true", text)
        self.assertIn("RAG_QUERY_EMBEDDING_CACHE=true", text)
        self.assertIn("RAG_FUSION_METHOD=rrf", text)
        self.assertIn("RAG_CROSS_KB_MIN_PER_SOURCE=3", text)
        self.assertIn("ENABLE_RERANK=true", text)
        self.assertIn("RERANK_SCORE_CACHE=true", text)
        self.assertIn("RERANK_DEVICE=auto", text)
        self.assertIn("RAG_UI_ENABLE_RERANK=true", text)
        self.assertIn("RAG_V2_EXTENDED_JOURNAL_COLLECTION_NAME=ssbr_extended_journal_summaries_v2", text)
        self.assertIn("SSBR_ENABLE_DATABASE_PAGE=true", text)
        self.assertIn("GRADIO_SERVER_PORT=7862", text)
        self.assertNotIn("RAG_THESIS_DIR=Thesis", text)

    def test_readme_documents_current_verification_commands(self) -> None:
        text = (PROJECT_ROOT / "README.md").read_text(encoding="utf-8")

        self.assertIn("scripts\\doctor.py --quick", text)
        self.assertIn("scripts\\report_quality_remediation.py", text)
        self.assertIn("evaluation\\report_after_retrieval_tuning.md", text)

    def test_ui_no_longer_calls_current_corpus_translated(self) -> None:
        text = (PROJECT_ROOT / "demo" / "app.py").read_text(encoding="utf-8")

        self.assertNotIn("translated SSBR samples", text)
        self.assertNotIn("translated summary", text)
        self.assertIn("multiple English SSBR samples", text)
        self.assertIn("RAG_UI_PRELOAD_CACHE", text)
        self.assertIn('UI_ENABLE_RERANK = _env_bool("RAG_UI_ENABLE_RERANK", True)', text)
        self.assertIn("SSBR_ENABLE_DATABASE_PAGE", text)
        self.assertIn('href="/database"', text)
        self.assertIn("def _friendly_synthesis_text", text)
        self.assertIn("Evidence is insufficient for a definitive", text)
        self.assertIn("validation_blocked", text)
        self.assertIn("_format_elapsed(response.total_time_ms)", text)

    def test_direct_english_builder_uses_local_doi_workbook(self) -> None:
        text = (PROJECT_ROOT / "scripts" / "build_direct_english_literature_kb.py").read_text(encoding="utf-8")

        self.assertIn('default=PROJECT_ROOT / "SSBR_sample_doi_list_multi.xlsx"', text)
        self.assertTrue((PROJECT_ROOT / "SSBR_sample_doi_list_multi.xlsx").exists())

    def test_ragas_report_rejects_empty_results(self) -> None:
        from scripts.evaluation.ragas_evaluator import RAGASEvaluator

        evaluator = object.__new__(RAGASEvaluator)
        with self.assertRaisesRegex(RuntimeError, "refusing to generate"):
            evaluator.generate_report([], mode="synthesis")


if __name__ == "__main__":
    unittest.main()
