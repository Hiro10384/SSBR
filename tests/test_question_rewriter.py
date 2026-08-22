import os
import unittest

from scripts.qa_engine import QAEngine, QAEngineConfig
from scripts.utils.question_rewriter import QueryRewriteResult, QuestionRewriter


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


class _FakeLLM:
    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = 0

    def chat(self, system_prompt: str, user_prompt: str):
        self.calls += 1
        response = self.responses[min(self.calls - 1, len(self.responses) - 1)]
        if isinstance(response, Exception):
            raise response
        return response, "fake"

    def get_model_name(self) -> str:
        return "fake-rewriter"


class QuestionRewriterTests(unittest.TestCase):
    def test_disabled_returns_original_without_calling_llm(self) -> None:
        fake = _FakeLLM(['{"rewritten_query": "should not be used"}'])
        with _Env(RAG_QUERY_REWRITE_ENABLED="false"):
            result = QuestionRewriter(fake).rewrite("improve silica dispersion")

        self.assertEqual(result.retrieval_query, "improve silica dispersion")
        self.assertFalse(result.used)
        self.assertEqual(result.validation_status, "disabled")
        self.assertEqual(fake.calls, 0)

    def test_type_aware_disabled_keeps_preclassification_and_rule_expansion(self) -> None:
        fake = _FakeLLM(['{"rewritten_query": "should not be used"}'])
        plan = {
            "question_type": "numeric_evidence",
            "required_fields": ["tensile strength"],
            "source_policy": {"mode": "any"},
            "missing_constraints": [],
        }

        with _Env(RAG_QUERY_REWRITE_ENABLED="false"):
            result = QuestionRewriter(fake).rewrite(
                "What tensile strength is reported?",
                question_type="numeric_evidence",
                plan=plan,
                task_type="answer",
            )

        self.assertFalse(result.used)
        self.assertEqual(result.validation_status, "disabled")
        self.assertEqual(result.question_type, "numeric_evidence")
        self.assertEqual(result.locked_question_type, "numeric_evidence")
        self.assertEqual(result.rewrite_strategy, "numeric_metric_expansion")
        self.assertIn("tensile strength", result.expanded_query)
        self.assertNotIn("16 MPa", result.retrieval_query)
        self.assertEqual(fake.calls, 0)

    def test_deterministic_retrieval_plan_skips_remote_rewriter_but_keeps_expansion(self) -> None:
        fake = _FakeLLM(['{"rewritten_query": "should not be called"}'])
        plan = {
            "question_type": "condition_extraction",
            "required_fields": ["temperature", "time"],
            "source_policy": {"mode": "any"},
            "missing_constraints": [],
        }

        with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
            result = QuestionRewriter(fake).rewrite(
                "What conditions does Thesis-014 recommend?",
                question_type="condition_extraction",
                plan=plan,
                task_type="answer",
                constraints={"deterministic_retrieval_plan": True},
            )

        self.assertEqual(fake.calls, 0)
        self.assertFalse(result.used)
        self.assertEqual(result.validation_status, "deterministic_type_plan")
        self.assertIn("temperature", result.retrieval_query)
        self.assertIn("time", result.retrieval_query)

    def test_type_aware_llm_failure_uses_fallback_type_expansion(self) -> None:
        fake = _FakeLLM(["not json"])
        plan = {
            "question_type": "formula_design",
            "required_fields": ["Payne effect"],
            "source_policy": {"mode": "any"},
            "missing_constraints": [],
        }

        with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
            result = QuestionRewriter(fake).rewrite(
                "Design a low rolling resistance and high wet grip SSBR formula",
                question_type="formula_design",
                plan=plan,
                task_type="design_formula",
            )

        self.assertFalse(result.used)
        self.assertEqual(result.validation_status, "fallback_type_expansion")
        self.assertEqual(result.rewrite_strategy, "formula_design_four_group_expansion")
        self.assertIn("structure modification", result.retrieval_focus)
        self.assertIn("Design a low rolling resistance", result.retrieval_query)

    def test_type_aware_comparison_rejects_missing_arm(self) -> None:
        fake = _FakeLLM(
            [
                """{
                    "rewritten_query": "Retrieve epoxy functionalization evidence for SSBR.",
                    "preserved_terms": ["SSBR"],
                    "retrieval_focus": ["epoxy"],
                    "confidence": 0.8
                }"""
            ]
        )
        with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
            result = QuestionRewriter(fake).rewrite(
                "Compare epoxy and hydroxyl functionalization in SSBR",
                question_type="comparison",
                plan={
                    "question_type": "comparison",
                    "required_fields": [],
                    "source_policy": {"mode": "any"},
                    "missing_constraints": [],
                },
                task_type="compare",
                constraints={"scheme_names": ["epoxy", "hydroxyl"]},
            )

        self.assertFalse(result.used)
        self.assertEqual(result.validation_status, "fallback_type_expansion")
        self.assertIn("missing comparison arms", result.fallback_reason)

    def test_source_only_rewrite_rejects_cross_source_terms(self) -> None:
        fake = _FakeLLM(
            [
                """{
                    "rewritten_query": "Retrieve journal and thesis evidence for SSBR.",
                    "preserved_terms": ["SSBR"],
                    "retrieval_focus": ["journal", "thesis"],
                    "confidence": 0.8
                }"""
            ]
        )
        with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
            result = QuestionRewriter(fake).rewrite(
                "Find journal evidence for SSBR",
                question_type="journal_only",
                plan={
                    "question_type": "journal_only",
                    "required_fields": [],
                    "source_policy": {"mode": "journal_only", "require_journal": True},
                    "missing_constraints": [],
                },
                task_type="answer",
            )

        self.assertFalse(result.used)
        self.assertEqual(result.validation_status, "fallback_type_expansion")
        self.assertIn("source scope expanded", result.fallback_reason)

    def test_valid_json_uses_rewritten_query(self) -> None:
        fake = _FakeLLM(
            [
                """{
                    "rewritten_query": "In SSBR silica composite systems, retrieve functionalization and silane coupling strategies that improve filler dispersion, Payne effect, mechanical properties, dynamic mechanical properties, wet grip, and rolling resistance evidence.",
                    "preserved_terms": ["SSBR"],
                    "retrieval_focus": ["silica dispersion"],
                    "confidence": 0.9
                }"""
            ]
        )
        with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
            result = QuestionRewriter(fake).rewrite("improve silica dispersion in SSBR")

        self.assertTrue(result.used)
        self.assertEqual(result.provider, "fake")
        self.assertEqual(result.model, "fake-rewriter")
        self.assertIn("functionalization", result.retrieval_query)

    def test_preserves_sample_thesis_doi_abbreviations_and_numeric_units(self) -> None:
        fake = _FakeLLM(
            [
                """{
                    "rewritten_query": "For SSBR-001 and THESIS-ABC123 with DOI 10.1000/test.doi, retrieve whether MPTES at 5 phr improves SSBR silica dispersion while preserving the original constraints.",
                    "preserved_terms": ["SSBR-001", "THESIS-ABC123", "10.1000/test.doi", "MPTES", "5 phr"],
                    "retrieval_focus": ["preserved evidence"],
                    "confidence": 0.9
                }"""
            ]
        )
        query = "Does SSBR-001 or THESIS-ABC123 DOI 10.1000/test.doi show MPTES at 5 phr?"
        with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
            result = QuestionRewriter(fake).rewrite(query)

        self.assertTrue(result.used)
        for term in ["SSBR-001", "THESIS-ABC123", "10.1000/test.doi", "MPTES", "5 phr"]:
            self.assertIn(term, result.retrieval_query)

    def test_rejects_new_sample_doi_or_numeric_value(self) -> None:
        cases = [
            ('{"rewritten_query": "Retrieve SSBR-999 silica dispersion evidence."}', "rejected_new_identifier"),
            ('{"rewritten_query": "Retrieve silica dispersion evidence from DOI 10.2000/new.doi."}', "rejected_new_doi"),
            ('{"rewritten_query": "Retrieve silica dispersion evidence with tensile strength 16 MPa."}', "rejected_new_numeric_value"),
        ]
        for response, expected_status in cases:
            with self.subTest(expected_status=expected_status):
                fake = _FakeLLM([response])
                with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
                    result = QuestionRewriter(fake).rewrite("improve silica dispersion")
                self.assertFalse(result.used)
                self.assertEqual(result.retrieval_query, "improve silica dispersion")
                self.assertEqual(result.validation_status, expected_status)

    def test_llm_exception_invalid_json_and_empty_output_fall_back(self) -> None:
        for response in [RuntimeError("timeout"), "not json", ""]:
            with self.subTest(response=repr(response)):
                fake = _FakeLLM([response])
                with _Env(RAG_QUERY_REWRITE_ENABLED="true"):
                    result = QuestionRewriter(fake).rewrite("improve silica dispersion")
                self.assertFalse(result.used)
                self.assertEqual(result.retrieval_query, "improve silica dispersion")
                self.assertEqual(result.validation_status, "fallback")

    def test_cache_hit_does_not_call_llm_again(self) -> None:
        fake = _FakeLLM(
            [
                """{
                    "rewritten_query": "In SSBR silica composite systems, retrieve functionalization and silane coupling evidence for improved filler dispersion and Payne effect.",
                    "preserved_terms": ["SSBR"],
                    "retrieval_focus": ["silica dispersion"],
                    "confidence": 0.9
                }"""
            ]
        )
        rewriter = QuestionRewriter(fake)
        with _Env(RAG_QUERY_REWRITE_ENABLED="true", RAG_QUERY_REWRITE_CACHE_SIZE="512"):
            first = rewriter.rewrite("improve silica dispersion in SSBR")
            second = rewriter.rewrite("improve silica dispersion in SSBR")

        self.assertTrue(first.used)
        self.assertEqual(second.retrieval_query, first.retrieval_query)
        self.assertEqual(fake.calls, 1)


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


class _SearchOnlyEngine:
    last_stage_timings_ms = {}
    last_diagnostics = {}
    last_v2_index_versions = {}

    def __init__(self):
        self.queries: list[str] = []
        self.last_v2_field_records = []

    def search_v2(self, plan):
        self.queries.append(plan.normalized_query)
        return []


class QueryRewriteQAIntegrationTests(unittest.TestCase):
    def test_search_only_uses_retrieval_query(self) -> None:
        search_engine = _SearchOnlyEngine()
        engine = QAEngine(
            config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
            search_engine=search_engine,
        )
        engine._question_rewriter = _StaticRewriter("expanded SSBR silica dispersion retrieval query")

        results = engine.search_only("improve dispersion", top_k=1)

        self.assertEqual(results, [])
        self.assertEqual(search_engine.queries, ["expanded ssbr silica dispersion retrieval query"])
        self.assertTrue(engine.last_query_rewrite.used)
        self.assertEqual(engine.last_query_rewrite.question_type, "mechanism_explanation")


if __name__ == "__main__":
    unittest.main()
