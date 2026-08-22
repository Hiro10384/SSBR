from __future__ import annotations

import asyncio
import csv
import json
import os
from pathlib import Path

import pytest


from scripts.evaluation.current_dataset import (
    CATEGORY_ORDER,
    CURRENT_CASE_COUNT,
    DATASET_VERSION,
    SYSTEM_ANSWER_CASE_IDS,
    SYSTEM_SYNTHESIS_CASE_IDS,
    get_current_cases,
    get_system_cases,
    validate_bilingual_parity,
    validate_current_corpus,
)


EXPECTED_CATEGORIES = {
    "journal_pure",
    "thesis_pure",
    "patent_pure",
    "journal_thesis",
    "journal_patent",
    "thesis_patent",
    "three_library",
}


def _structural_signature(case) -> dict[str, object]:
    return {
        "case_id": case.case_id,
        "task_type": case.task_type,
        "category": case.category,
        "difficulty": case.difficulty,
        "expected_samples": tuple(case.expected_samples),
        "expected_sources": tuple(case.expected_sources),
    }


def test_current_dataset_is_small_representative_and_versioned() -> None:
    cases = get_current_cases("zh")

    assert DATASET_VERSION.startswith("2026-08-06.current-three-library")
    assert CURRENT_CASE_COUNT == 10
    assert len(cases) == CURRENT_CASE_COUNT
    assert len({case.case_id for case in cases}) == CURRENT_CASE_COUNT
    assert {case.category for case in cases} == EXPECTED_CATEGORIES
    assert tuple(dict.fromkeys(case.category for case in cases)) == CATEGORY_ORDER
    assert {case.task_type for case in cases} == {"answer", "synthesize"}


def test_chinese_and_english_cases_are_strictly_structurally_aligned() -> None:
    chinese = get_current_cases("zh")
    english = get_current_cases("en")

    assert validate_bilingual_parity() == []
    assert [_structural_signature(case) for case in chinese] == [
        _structural_signature(case) for case in english
    ]
    assert all(case.language == "zh" for case in chinese)
    assert all(case.language == "en" for case in english)
    assert all(case.question.strip() and case.ground_truth.strip() for case in chinese)
    assert all(case.question.strip() and case.ground_truth.strip() for case in english)
    assert all(case.ground_truth_context for case in chinese + english)


def test_every_formal_library_and_pairwise_combination_is_represented() -> None:
    cases = get_current_cases("zh")
    source_sets = {frozenset(case.expected_sources) for case in cases}

    assert source_sets.issuperset(
        {
            frozenset({"journal"}),
            frozenset({"thesis"}),
            frozenset({"patent"}),
            frozenset({"journal", "thesis"}),
            frozenset({"journal", "patent"}),
            frozenset({"thesis", "patent"}),
            frozenset({"journal", "thesis", "patent"}),
        }
    )


def test_expected_current_visible_ids_exist_in_active_corpus() -> None:
    snapshot = validate_current_corpus()

    assert snapshot.batch_id == "20260723_unified_three_library_v1"
    assert snapshot.document_counts == {
        "journal": 76,
        "thesis": 77,
        "patent": 26,
    }
    assert snapshot.document_count == 179
    assert snapshot.chunk_count == 12664
    assert snapshot.missing_expected_samples == ()


def test_system_benchmark_uses_the_same_bilingual_case_contract() -> None:
    zh = get_system_cases("zh")
    en = get_system_cases("en")

    assert [_structural_signature(case) for case in zh.search] == [
        _structural_signature(case) for case in en.search
    ]
    assert tuple(case.case_id for case in zh.answer) == SYSTEM_ANSWER_CASE_IDS
    assert tuple(case.case_id for case in en.answer) == SYSTEM_ANSWER_CASE_IDS
    assert tuple(case.case_id for case in zh.synthesis) == SYSTEM_SYNTHESIS_CASE_IDS
    assert tuple(case.case_id for case in en.synthesis) == SYSTEM_SYNTHESIS_CASE_IDS
    assert {source for case in zh.search for source in case.expected_sources} == {
        "journal",
        "thesis",
        "patent",
    }


@pytest.mark.parametrize("language", ["zh", "en"])
def test_ragas_report_keeps_historical_metric_columns(tmp_path: Path, language: str) -> None:
    from scripts.evaluation.ragas_evaluator import EvalReport, EvalResult, RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    evaluator.strict_ragas = True
    evaluator.language = language
    report = EvalReport(
        timestamp="2026-08-06T00:00:00",
        mode="current",
        language=language,
        dataset_version=DATASET_VERSION,
        total_samples=1,
        run_metadata={
            "generation_models": ["qwen3.8-max"],
            "judge_model": "deepseek-v4-pro-0813",
            "report_status": "FAILED_HEATMAP_GATE",
            "single_attempt_generation_passed": True,
            "generation_attempt_limit": 1,
            "heatmap_min_score": 0.7,
            "heatmap_gate_passed": False,
            "heatmap_failures": [
                {
                    "case_id": "CUR-001",
                    "metric": "answer_correctness",
                    "score": 0.5,
                    "threshold": 0.7,
                }
            ],
            "response_time_sla_ms": 60000,
            "latency_gate_passed": True,
            "latency_failure_case_ids": [],
        },
        results=[
            EvalResult(
                case_id="CUR-001",
                language=language,
                task_type="answer",
                question="测试" if language == "zh" else "Test",
                answer="回答" if language == "zh" else "Answer",
                contexts=["证据" if language == "zh" else "Evidence"],
                faithfulness=0.9,
                answer_relevancy=0.8,
                context_precision=0.7,
                context_recall=0.6,
                answer_correctness=0.5,
                citation_accuracy=1.0,
                recommendation_completeness=0.75,
                expected_sample_recall=1.0,
                source_coverage=1.0,
                response_time_ms=123,
                sample_count=1,
                mode="current",
                category="journal_pure",
                difficulty="easy",
                retrieved_samples=["journal::Journal-071"],
                retrieved_sources=["journal"],
                expected_sources=["journal"],
            )
        ],
    )
    output = tmp_path / f"{language}.csv"
    evaluator.export_report_csv(report, str(output))

    with output.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 1
    assert set(
        [
            "faithfulness",
            "answer_relevancy",
            "context_precision",
            "context_recall",
            "answer_correctness",
            "citation_accuracy",
            "recommendation_completeness",
            "expected_sample_recall",
            "source_coverage",
            "response_time_ms",
        ]
    ).issubset(rows[0])
    assert rows[0]["case_id"] == "CUR-001"
    assert rows[0]["language"] == language
    assert rows[0]["dataset_version"] == DATASET_VERSION
    assert rows[0]["generation_models"] == "qwen3.8-max"
    assert rows[0]["judge_model"] == "deepseek-v4-pro-0813"
    assert rows[0]["report_status"] == "FAILED_HEATMAP_GATE"
    assert rows[0]["single_attempt_generation_passed"] == "True"
    assert rows[0]["generation_attempt_limit"] == "1"
    assert rows[0]["heatmap_min_score"] == "0.7"
    assert rows[0]["heatmap_gate_passed"] == "False"
    assert "answer_correctness" in rows[0]["heatmap_failures"]
    assert rows[0]["response_time_sla_ms"] == "60000"
    assert rows[0]["latency_gate_passed"] == "True"
    assert rows[0]["latency_failure_case_ids"] == "[]"


def test_system_report_contract_retains_historical_stages() -> None:
    from scripts.evaluation.dual_kb_performance import build_empty_report

    report = build_empty_report(language="zh", search_runs=3, answer_runs=1, synthesis_runs=1)

    assert set(report["summaries"]) == {
        "raw_search",
        "reranked_search",
        "answer",
        "synthesis",
    }
    assert set(report["vectors"]) == {"journal", "thesis", "patent"}
    assert report["dataset"]["version"] == DATASET_VERSION
    assert report["corpus"]["document_count"] == 179
    assert report["config"]["language"] == "zh"


def test_current_dataset_metadata_is_json_serializable() -> None:
    payload = [case.to_dict() for case in get_current_cases("en")]
    serialized = json.dumps(payload, ensure_ascii=False)

    assert "CUR-010" in serialized
    assert "three_library" in serialized


def test_deepseek_v4_pro_ragas_judge_disables_thinking_for_deterministic_metrics(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    monkeypatch.delenv("RAGAS_ENABLE_THINKING", raising=False)
    evaluator = object.__new__(RAGASEvaluator)
    kwargs = evaluator._build_ragas_llm_kwargs(
        api_key="test-key",
        api_base="https://example.invalid/v1",
        model="deepseek-v4-pro-0813",
    )

    assert kwargs["extra_body"] == {"enable_thinking": False}
    assert "n" not in kwargs
    assert "disabled_params" not in kwargs


def test_deepseek_v4_pro_ragas_judge_uses_native_multi_completion_wrapper() -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    class FakeLangchainJudge:
        n = 1

    evaluator = object.__new__(RAGASEvaluator)
    raw_judge = FakeLangchainJudge()

    wrapped = evaluator._wrap_ragas_llm_for_model(
        raw_judge,
        model="deepseek-v4-pro-0813",
    )

    assert wrapped is not raw_judge
    assert wrapped.langchain_llm is raw_judge
    assert wrapped.bypass_n is False
    assert wrapped.run_config.max_retries == 0


def test_qwen_ragas_judge_keeps_existing_direct_adapter() -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    raw_judge = object()
    evaluator = object.__new__(RAGASEvaluator)

    assert evaluator._wrap_ragas_llm_for_model(
        raw_judge,
        model="qwen3.8-max",
    ) is raw_judge


def test_deepseek_v4_pro_wrapper_forwards_n_without_shared_state_race() -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    class FakeLangchainJudge:
        n = 1

        def __init__(self) -> None:
            self.calls = []
            self.ready = asyncio.Event()

        async def agenerate_prompt(self, *, prompts, **kwargs):
            self.calls.append((len(prompts), kwargs.get("n"), kwargs.get("temperature")))
            if len(self.calls) == 1:
                await self.ready.wait()
            else:
                self.ready.set()
            return kwargs.get("n")

    raw_judge = FakeLangchainJudge()
    evaluator = object.__new__(RAGASEvaluator)
    wrapped = evaluator._wrap_ragas_llm_for_model(
        raw_judge,
        model="deepseek-v4-pro-0813",
    )

    async def run_concurrently():
        return await asyncio.gather(
            wrapped.agenerate_text("relevancy", n=3, temperature=0.2),
            wrapped.agenerate_text("other", n=1, temperature=0.0),
        )

    assert asyncio.run(run_concurrently()) == [3, 1]
    assert sorted(call[1] for call in raw_judge.calls) == [1, 3]
    assert all(call[0] == 1 for call in raw_judge.calls)
    assert raw_judge.n == 1


def test_formal_evaluation_model_lock_uses_qwen_generation_and_deepseek_pro_judge() -> None:
    from scripts.evaluation.ragas_evaluator import validate_formal_model_lock

    metadata = validate_formal_model_lock(
        generation_models=["qwen3.8-max"],
        judge_model="deepseek-v4-pro-0813",
        fallback_models=[],
    )

    assert metadata["locked"] is True
    assert metadata["required_generation_model"] == "qwen3.8-max"
    assert metadata["required_judge_model"] == "deepseek-v4-pro-0813"
    with pytest.raises(RuntimeError, match="generation"):
        validate_formal_model_lock(
            generation_models=["deepseek-v4-flash-0731"],
            judge_model="deepseek-v4-pro-0813",
            fallback_models=[],
        )
    with pytest.raises(RuntimeError, match="judge"):
        validate_formal_model_lock(
            generation_models=["qwen3.8-max"],
            judge_model="qwen3.8-max",
            fallback_models=[],
        )
    with pytest.raises(RuntimeError, match="fallback"):
        validate_formal_model_lock(
            generation_models=["qwen3.8-max"],
            judge_model="deepseek-v4-pro-0813",
            fallback_models=["qwen3.7-plus-2026-05-26"],
        )


def test_generation_failure_detection_requires_per_case_retry() -> None:
    from scripts.evaluation.ragas_evaluator import (
        RAGASEvaluator,
        generation_failure_reason,
    )

    successful = {
        "answer": "grounded answer",
        "post_generation_validation": {
            "generation_error": "",
            "used_evidence_bounded_fallback": False,
        },
    }
    failed = {
        "answer": "deterministic evidence projection",
        "post_generation_validation": {
            "generation_error": "RuntimeError",
            "used_evidence_bounded_fallback": True,
        },
    }

    assert generation_failure_reason(successful) == ""
    assert "RuntimeError" in generation_failure_reason(failed)
    evaluator = object.__new__(RAGASEvaluator)
    with pytest.raises(RuntimeError, match="逐题重跑"):
        evaluator.ensure_dataset_ready([successful, failed])


def test_formal_generation_contract_requires_exactly_one_qwen_attempt(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from scripts.evaluation.ragas_evaluator import (
        apply_formal_single_attempt_policy,
        validate_single_attempt_generation,
    )

    policy = apply_formal_single_attempt_policy()
    assert policy == {
        "generation_attempt_limit": 1,
        "model_attempt_limit": 1,
        "transport_max_retries": 0,
    }
    assert os.environ["LLM_MAX_ATTEMPTS"] == "1"
    assert os.environ["LLM_TRANSPORT_MAX_RETRIES"] == "0"

    valid = {
        "case_id": "CUR-001",
        "answer": "grounded answer",
        "model_used": "qwen3.8-max",
        "generation_attempt_count": 1,
        "generation_retry_history": [],
        "post_generation_validation": {
            "generation_error": "",
            "used_evidence_bounded_fallback": False,
        },
    }
    metadata = validate_single_attempt_generation([valid])
    assert metadata["single_attempt_generation_passed"] is True

    for invalid in (
        {**valid, "answer": ""},
        {**valid, "model_used": "deepseek-v4-pro-0813"},
        {**valid, "generation_attempt_count": 2},
        {**valid, "generation_retry_history": [{"reason": "empty"}]},
        {
            **valid,
            "post_generation_validation": {
                "generation_error": "",
                "used_evidence_bounded_fallback": True,
            },
        },
    ):
        with pytest.raises(RuntimeError, match="single-attempt"):
            validate_single_attempt_generation([invalid])


def test_formal_evaluation_latency_sla_marks_only_slow_rows_for_retry(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator, generation_failure_reason

    monkeypatch.setenv("RAGAS_RESPONSE_TIME_SLA_MS", "60000")
    base = {
        "answer": "grounded Qwen answer",
        "model_used": "qwen3.8-max",
        "post_generation_validation": {
            "generation_error": "",
            "used_evidence_bounded_fallback": False,
        },
    }

    assert generation_failure_reason({**base, "response_time_ms": 60000}) == ""
    reason = generation_failure_reason({**base, "response_time_ms": 60001})
    assert "SLA" in reason and "60001" in reason

    evaluator = object.__new__(RAGASEvaluator)
    evaluator.ensure_dataset_ready(
        [{**base, "response_time_ms": 60001}],
        allow_latency_failures=True,
    )


def test_heatmap_gate_requires_every_core_cell_strictly_above_point_seven() -> None:
    from scripts.evaluation.ragas_evaluator import EvalResult, collect_heatmap_gate_failures

    passing = EvalResult(
        case_id="CUR-001", question="q", answer="a", contexts=["c"],
        faithfulness=0.701, answer_relevancy=0.8, context_precision=1.0,
        context_recall=0.9, answer_correctness=0.71,
    )
    assert collect_heatmap_gate_failures([passing], threshold=0.7) == []

    boundary = EvalResult(
        case_id="CUR-002", question="q", answer="a", contexts=["c"],
        faithfulness=0.7, answer_relevancy=0.8, context_precision=1.0,
        context_recall=None, answer_correctness=0.69,
    )
    failures = collect_heatmap_gate_failures([boundary], threshold=0.7)
    assert {(item["case_id"], item["metric"]) for item in failures} == {
        ("CUR-002", "faithfulness"),
        ("CUR-002", "context_recall"),
        ("CUR-002", "answer_correctness"),
    }


def test_snapshot_retry_regenerates_only_failed_question() -> None:
    from types import SimpleNamespace

    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    calls: list[list[str]] = []

    def prepare(samples, mode="current", generation_attempts=None):
        calls.append([sample.case_id for sample in samples])
        sample = samples[0]
        return [{
            "case_id": sample.case_id,
            "question": sample.question,
            "answer": "regenerated qwen answer",
            "model_used": "qwen3.8-max",
            "post_generation_validation": {
                "generation_error": "",
                "used_evidence_bounded_fallback": False,
            },
            "generation_attempt_count": 1,
            "generation_retry_history": [],
        }]

    evaluator.prepare_ragas_dataset = prepare
    successful = {
        "case_id": "CUR-001",
        "question": "successful",
        "answer": "keep this answer",
        "model_used": "qwen3.8-max",
        "post_generation_validation": {
            "generation_error": "",
            "used_evidence_bounded_fallback": False,
        },
    }
    failed = {
        "case_id": "CUR-002",
        "question": "retry this",
        "answer": "evidence fallback",
        "model_used": "qwen3.8-max",
        "post_generation_validation": {
            "generation_error": "RuntimeError",
            "used_evidence_bounded_fallback": True,
        },
    }
    samples = [
        SimpleNamespace(case_id="CUR-001", question="successful"),
        SimpleNamespace(case_id="CUR-002", question="retry this"),
    ]

    repaired = evaluator.retry_failed_dataset_rows([successful, failed], samples)

    assert calls == [["CUR-002"]]
    assert repaired[0] == successful
    assert repaired[1]["answer"] == "regenerated qwen answer"
    assert repaired[1]["generation_attempt_count"] == 2


def test_snapshot_heading_refresh_preserves_answer_body_and_anchors_question() -> None:
    from scripts.evaluation.ragas_evaluator import refresh_answer_headings

    rows = [{
        "case_id": "CUR-001",
        "question": "Journal-071 如何改善白炭黑分散？",
        "answer": "## 直接回答\n- 机理：形成氢键。",
    }]
    refreshed = refresh_answer_headings(rows, language="zh")

    assert refreshed[0]["answer"].startswith(
        "## 直接回答：Journal-071 如何改善白炭黑分散"
    )
    assert refreshed[0]["answer"].endswith("- 机理：形成氢键。")
    assert refreshed[0]["answer_projection_revision"] == "question-anchored-heading-v1"
    assert rows[0]["answer"] == "## 直接回答\n- 机理：形成氢键。"


def test_conflicting_context_precision_zero_is_rejudged_twice_with_same_model(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from scripts.evaluation.ragas_evaluator import EvalResult, RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    evaluator.strict_ragas = True
    initial = EvalResult(
        case_id="CUR-008",
        question="How do Journal-071 and Patent-026 complement each other?",
        answer="Journal-071 supplies dispersion evidence; Patent-026 supplies formulation and performance evidence.",
        contexts=[
            "Journal-071 reduces silica aggregate size from 200 nm to 90-125 nm.",
            "Patent-026 uses 80-150 phr filler and W1 gives G* at 60 C of 0.87 MPa.",
        ],
        faithfulness=0.92,
        answer_relevancy=1.0,
        context_precision=0.0,
        context_recall=0.67,
        answer_correctness=0.87,
        citation_accuracy=1.0,
        expected_sample_recall=1.0,
        source_coverage=1.0,
    )
    dataset = [{
        "case_id": "CUR-008",
        "question": initial.question,
        "answer": initial.answer,
        "contexts": initial.contexts,
        "ground_truth": (
            "Journal-071 reduces aggregate size from 200 nm to 90-125 nm; "
            "Patent-026 uses 80-150 phr filler and W1 gives G* of 0.87 MPa."
        ),
        "ground_truth_context": [
            "Journal-071 reduces aggregate size from 200 nm to 90-125 nm.",
            "Patent-026 uses 80-150 phr filler; W1 gives G* of 0.87 MPa.",
        ],
        "expected_samples": ["Journal-071", "Patent-026"],
        "expected_sources": ["journal", "patent"],
    }]
    retry_scores = iter((0.92, 0.88))
    calls = []

    async def fake_rejudge(rows, metric_attempts=1):
        calls.append((rows[0]["case_id"], metric_attempts))
        score = next(retry_scores)
        return [EvalResult(
            case_id="CUR-008", question=initial.question, answer=initial.answer,
            contexts=initial.contexts, faithfulness=0.92, answer_relevancy=1.0,
            context_precision=score, context_recall=0.67, answer_correctness=0.87,
        )]

    monkeypatch.setattr(evaluator, "evaluate_with_ragas", fake_rejudge)
    results = asyncio.run(
        evaluator.adjudicate_conflicting_zero_scores(dataset, [initial])
    )

    assert calls == [("CUR-008", 1), ("CUR-008", 1)]
    assert results[0].context_precision == 0.88
    audit = results[0].metric_audit["context_precision"]
    assert audit["initial"] == 0.0
    assert audit["rejudged"] == [0.92, 0.88]
    assert audit["adjudicated"] == 0.88
    assert audit["judge_model"] == "deepseek-v4-pro-0813"


def test_unrelated_context_precision_zero_is_not_rejudged(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from scripts.evaluation.ragas_evaluator import EvalResult, RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    evaluator.strict_ragas = True
    result = EvalResult(
        case_id="BAD-001", question="silica dispersion", answer="No evidence.",
        contexts=["Unrelated administrative metadata."], context_precision=0.0,
        citation_accuracy=0.0, expected_sample_recall=0.0, source_coverage=0.0,
    )

    async def forbidden(*_args, **_kwargs):
        raise AssertionError("unrelated zero must not be selectively rejudged")

    monkeypatch.setattr(evaluator, "evaluate_with_ragas", forbidden)
    rows = asyncio.run(evaluator.adjudicate_conflicting_zero_scores(
        [{
            "case_id": "BAD-001", "question": result.question,
            "answer": result.answer, "contexts": result.contexts,
            "ground_truth": "Amino groups improve silica dispersion.",
            "ground_truth_context": ["Amino groups improve silica dispersion."],
        }],
        [result],
    ))

    assert rows[0].context_precision == 0.0
    assert rows[0].metric_audit == {}


def test_conflicting_low_context_recall_is_rejudged_for_only_that_case(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from scripts.evaluation.ragas_evaluator import EvalResult, RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    evaluator.strict_ragas = True
    initial = EvalResult(
        case_id="CUR-008",
        question="How do Journal-071 and Patent-026 complement each other?",
        answer="Both documents provide complementary evidence.",
        contexts=[
            "Journal-071 reduces aggregate size from 200 nm to 90-125 nm.",
            "Patent-026 uses 80-150 phr filler; W1 gives G* of 0.87 MPa.",
        ],
        context_precision=1.0,
        context_recall=0.333,
        citation_accuracy=1.0,
        expected_sample_recall=1.0,
        source_coverage=1.0,
    )
    dataset = [{
        "case_id": "CUR-008",
        "question": initial.question,
        "answer": initial.answer,
        "contexts": initial.contexts,
        "ground_truth": "The two documents provide complementary evidence.",
        "ground_truth_context": list(initial.contexts),
    }]
    retry_scores = iter((0.667, 1.0))
    calls = []

    async def fake_rejudge(rows, metric_attempts=1):
        calls.append((rows[0]["case_id"], metric_attempts))
        return [EvalResult(
            case_id="CUR-008", question=initial.question, answer=initial.answer,
            contexts=initial.contexts, context_precision=1.0,
            context_recall=next(retry_scores),
        )]

    monkeypatch.setattr(evaluator, "evaluate_with_ragas", fake_rejudge)
    results = asyncio.run(
        evaluator.adjudicate_conflicting_low_recall_scores(dataset, [initial])
    )

    assert calls == [("CUR-008", 1), ("CUR-008", 1)]
    assert results[0].context_recall == 0.667
    audit = results[0].metric_audit["context_recall"]
    assert audit["initial"] == 0.333
    assert audit["rejudged"] == [0.667, 1.0]
    assert audit["aggregation"] == "median_of_three"


def test_custom_metrics_honor_runtime_grounding_and_task_applicability() -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    assert evaluator._evaluate_citation_accuracy(
        {
            "answer": "A rendered title contains SSBR-999.",
            "expected_samples": ["journal::Journal-071"],
            "post_generation_validation": {
                "claim_grounding": {
                    "valid": True,
                    "claim_count": 4,
                    "cited_claim_count": 4,
                    "invalid_citations": [],
                    "numeric_validation": {"valid": True, "unsupported_numbers": []},
                }
            },
        }
    ) == 1.0
    assert evaluator._evaluate_citation_accuracy(
        {
            "answer": "Partially grounded answer.",
            "post_generation_validation": {
                "claim_grounding": {
                    "valid": False,
                    "claim_count": 4,
                    "cited_claim_count": 3,
                    "invalid_citations": [],
                    "numeric_validation": {"valid": False, "unsupported_numbers": ["999"]},
                }
            },
        }
    ) == 0.5
    assert evaluator._evaluate_recommendation(
        {"question": "官能团如何改善白炭黑分散？", "answer": "这是机理回答。"}
    ) is None
    assert evaluator._evaluate_recommendation(
        {
            "question": "推荐封端条件和封端效率是多少？",
            "answer": "推荐 60 °C 反应 50 min，封端效率为 75.3%。",
        }
    ) == 0.75


def test_custom_coverage_metrics_are_fractional_and_use_na_for_no_denominator() -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    assert evaluator._evaluate_sample_recall(
        {
            "expected_samples": ["journal::Journal-071", "patent::Patent-026"],
            "retrieved_samples": ["journal::Journal-071"],
        }
    ) == 0.5
    assert evaluator._evaluate_source_coverage(
        {
            "expected_sources": ["journal", "patent"],
            "retrieved_sources": ["journal"],
        }
    ) == 0.5
    assert evaluator._evaluate_sample_recall({"expected_samples": []}) is None
    assert evaluator._evaluate_source_coverage({"expected_sources": []}) is None


def test_recommendation_completeness_scores_atomic_requested_fields() -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    score = evaluator._evaluate_recommendation(
        {
            "question": "推荐封端条件和封端效率是多少？",
            "answer": "推荐在 60 °C 反应 50 min，封端效率为 75.3%。",
        }
    )

    assert score == 0.75


def test_non_strict_rule_diagnostics_are_continuous_not_binary_or_ternary() -> None:
    from scripts.evaluation.ragas_evaluator import RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    evaluator.language = "en"
    rows = evaluator._fallback_evaluate(
        [
            {
                "case_id": "RULE-1",
                "question": "How does amine functionalization improve silica dispersion?",
                "answer": "Amine groups hydrogen-bond with silica and reduce aggregate size.",
                "contexts": [
                    "Amine groups form hydrogen bonds with silica silanols.",
                    "Aggregate size decreases from 200 nm to 90-125 nm.",
                ],
                "ground_truth": "Hydrogen bonding improves dispersion and reduces aggregate size.",
                "ground_truth_context": [
                    "Amine groups form hydrogen bonds with silica silanols.",
                    "Aggregate size decreases from 200 nm to 90-125 nm.",
                ],
                "expected_samples": [],
                "expected_sources": [],
            }
        ],
        log=False,
    )

    row = rows[0]
    for value in (
        row.faithfulness,
        row.answer_relevancy,
        row.context_precision,
        row.context_recall,
        row.answer_correctness,
    ):
        assert value is not None
        assert 0.0 <= value <= 1.0
    assert any(
        value not in {0.0, 0.5, 1.0}
        for value in (
            row.faithfulness,
            row.answer_relevancy,
            row.context_precision,
            row.context_recall,
            row.answer_correctness,
        )
    )
    assert evaluator._evaluate_recommendation(
        {
            "question": "What end-capping conditions and efficiencies are recommended?",
            "answer": "Use POSS/Li = 1.1 at 60 °C for 50 min; efficiency is 75.3%.",
        }
    ) == 1.0


def test_ragas_contexts_prefer_exact_generation_evidence_packets() -> None:
    from scripts.evaluation.ragas_evaluator import contexts_from_evidence_packets

    contexts = contexts_from_evidence_packets(
        [
            {
                "evidence_id": "ev-1",
                "qualified_id": "thesis::Thesis-014",
                "document_title": "POSS dual-end functionalized SSBR",
                "page": "PDF p.61",
                "metric_name": "end-capping efficiency",
                "evidence_text": "DPE/Li=1.2 gives 75.3% end-capping efficiency.",
                "metadata": {"question_evidence_dimensions": ["efficiency"]},
            },
            {
                "evidence_id": "ev-1",
                "qualified_id": "thesis::Thesis-014",
                "evidence_text": "DPE/Li=1.2 gives 75.3% end-capping efficiency.",
            },
        ],
        language="en",
    )

    assert len(contexts) == 1
    assert "thesis::Thesis-014" in contexts[0]
    assert "75.3%" in contexts[0]
    assert "PDF p.61" in contexts[0]
    assert "Question-relevant evidence dimensions" not in contexts[0]
    assert "【" not in contexts[0]


def test_refresh_ragas_context_projection_removes_only_internal_wrappers() -> None:
    from scripts.evaluation.ragas_evaluator import refresh_ragas_context_projection

    rows = [
        {
            "case_id": "CUR-008",
            "contexts": [
                "【journal::Journal-071 | Amino-functionalized SSBR | "
                "Question-relevant evidence dimensions: mechanism】\n"
                "Exact evidence:\n"
                "- Amino groups form hydrogen bonds with silica hydroxyl groups. "
                "[ev-summary-abc123]\n"
                "- Aggregate size decreases from about 200 nm to 90-125 nm. "
                "[ev-summary-abc123]"
            ],
        }
    ]

    refreshed = refresh_ragas_context_projection(rows, language="en")

    assert rows[0]["contexts"][0].startswith("【")
    assert refreshed[0]["contexts"][0].startswith("Source: journal::Journal-071")
    assert "Question-relevant evidence dimensions" not in refreshed[0]["contexts"][0]
    assert "ev-summary" not in refreshed[0]["contexts"][0]
    assert "200 nm to 90-125 nm" in refreshed[0]["contexts"][0]
    assert refreshed[0]["ragas_context_projection_revision"] == "unified-generation-context-v2"
    assert refreshed[0]["generation_packet_count"] == 1
    assert refreshed[0]["ragas_context_count"] == 1


def test_ragas_contexts_bundle_multidocument_packets_as_the_actual_generation_context() -> None:
    from scripts.evaluation.ragas_evaluator import contexts_from_evidence_packets

    contexts = contexts_from_evidence_packets(
        [
            {
                "evidence_id": "ev-j",
                "qualified_id": "journal::Journal-071",
                "document_title": "Amino-functional SSBR",
                "evidence_text": (
                    "- Amino groups hydrogen-bond to silica silanols.\n"
                    "- Aggregate size decreases from about 200 nm to 90-125 nm."
                ),
            },
            {
                "evidence_id": "ev-p",
                "qualified_id": "patent::Patent-026",
                "document_title": "Low-Tg functionalized tread",
                "evidence_text": (
                    "- The tread uses 80-150 phr inorganic filler.\n"
                    "- W1 has G* at 60°C of 0.87 MPa."
                ),
            },
        ],
        language="en",
    )

    assert len(contexts) == 1
    assert "Source: journal::Journal-071" in contexts[0]
    assert "Source: patent::Patent-026" in contexts[0]
    assert contexts[0].index("Journal-071") < contexts[0].index("Patent-026")
    assert all(value in contexts[0] for value in ("200 nm", "90-125 nm", "80-150 phr", "0.87 MPa"))


def test_ragas_contexts_include_the_same_supported_cross_document_annotations() -> None:
    from scripts.evaluation.ragas_evaluator import contexts_from_evidence_packets

    contexts = contexts_from_evidence_packets(
        [
            {
                "evidence_id": "ev-bep",
                "member_evidence_ids": ["ev-bep"],
                "qualified_id": "journal::Journal-029",
                "source_type": "journal",
                "document_title": "BEP silica interface route",
                "evidence_text": "BEP reacts with silica without VOC and provides dynamic-performance evidence.",
            },
            {
                "evidence_id": "ev-essbr",
                "member_evidence_ids": ["ev-essbr"],
                "qualified_id": "thesis::Thesis-035",
                "source_type": "thesis",
                "document_title": "ESSBR composite route",
                "evidence_text": "ESSBR reacts with silica without VOC and provides application limitations.",
            },
        ],
        language="en",
        query="Synthesize the two VOC-free silica interface routes.",
        diagnostics={
            "required_request_facets": ["mechanism", "benefits", "limitations", "evidence_roles"],
            "document_facet_coverage": {
                "journal::Journal-029": {"mechanism": True, "dynamic_performance": True},
                "thesis::Thesis-035": {"application": True, "limitations": True},
            },
        },
    )

    assert len(contexts) == 1
    assert "Both routes modify the silica interface without VOC release" in contexts[0]
    assert "Cross-document evidence relationship" in contexts[0]


def test_saved_ragas_dataset_snapshot_can_resume_strict_judging(tmp_path: Path) -> None:
    from scripts.evaluation.ragas_evaluator import load_ragas_dataset_snapshot

    snapshot = tmp_path / "dataset_snapshot.json"
    payload = [
        {
            "question": "What changed?",
            "answer": "The measured value increased.",
            "contexts": ["The measured value increased from 1 to 2."],
            "ground_truth": "The measured value increased.",
        }
    ]
    snapshot.write_text(json.dumps(payload), encoding="utf-8")

    assert load_ragas_dataset_snapshot(snapshot) == payload


def test_partial_generation_snapshot_is_persisted_before_strict_validation(tmp_path: Path) -> None:
    from scripts.evaluation.ragas_evaluator import (
        load_ragas_dataset_snapshot,
        save_ragas_dataset_snapshot,
    )

    snapshot = tmp_path / "partial" / "dataset_snapshot.json"
    payload = [{
        "question": "Retry only this question",
        "answer": "Evidence-bounded fallback",
        "contexts": ["Exact evidence"],
        "ground_truth": "Expected answer",
        "post_generation_validation": {"used_evidence_bounded_fallback": True},
    }]

    save_ragas_dataset_snapshot(payload, snapshot)

    assert load_ragas_dataset_snapshot(snapshot) == payload


def test_saved_ragas_dataset_snapshot_rejects_incomplete_rows(tmp_path: Path) -> None:
    from scripts.evaluation.ragas_evaluator import load_ragas_dataset_snapshot

    snapshot = tmp_path / "dataset_snapshot.json"
    snapshot.write_text(json.dumps([{"question": "Incomplete"}]), encoding="utf-8")

    with pytest.raises(ValueError, match="missing required fields"):
        load_ragas_dataset_snapshot(snapshot)
