from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from utils.question_rewriter import QuestionRewriter


class FakeClient:
    def __init__(self, response: str):
        self.response = response
        self.calls = 0

    def chat(self, system_prompt: str, user_prompt: str):
        self.calls += 1
        assert "不要回答问题" in system_prompt
        assert "用户原始问题" in user_prompt
        return self.response, "fake"

    def get_model_name(self):
        return "fake-rewriter"


def test_disabled_rewriter_returns_original_query():
    rewriter = QuestionRewriter(enabled=False)

    result = rewriter.rewrite("改善白炭黑分散性")

    assert result.used is False
    assert result.validation_status == "disabled"
    assert result.original_query == "改善白炭黑分散性"
    assert result.retrieval_query == "改善白炭黑分散性"


def test_type_aware_disabled_rewriter_keeps_preclassification_and_expands_rules():
    rewriter = QuestionRewriter(enabled=False)
    plan = {
        "question_type": "numeric_evidence",
        "required_fields": ["tensile strength"],
        "source_policy": {"mode": "any"},
        "missing_constraints": [],
    }

    result = rewriter.rewrite(
        "What tensile strength is reported?",
        question_type="numeric_evidence",
        plan=plan,
        task_type="answer",
    )

    assert result.used is False
    assert result.validation_status == "disabled"
    assert result.question_type == "numeric_evidence"
    assert result.locked_question_type == "numeric_evidence"
    assert result.rewrite_strategy == "numeric_metric_expansion"
    assert "tensile strength" in result.expanded_query
    assert "16 MPa" not in result.retrieval_query


def test_deterministic_retrieval_plan_skips_remote_rewriter_but_keeps_expansion():
    client = FakeClient('{"rewritten_query": "should not be called"}')
    rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda: client)
    plan = {
        "question_type": "condition_extraction",
        "required_fields": ["temperature", "time"],
        "source_policy": {"mode": "any"},
        "missing_constraints": [],
    }

    result = rewriter.rewrite(
        "What conditions does Thesis-014 recommend?",
        question_type="condition_extraction",
        plan=plan,
        task_type="answer",
        constraints={"deterministic_retrieval_plan": True},
    )

    assert client.calls == 0
    assert result.used is False
    assert result.validation_status == "deterministic_type_plan"
    assert "temperature" in result.retrieval_query
    assert "time" in result.retrieval_query


def test_type_aware_llm_failure_uses_fallback_type_expansion():
    client = FakeClient("not json")
    rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda: client)
    plan = {
        "question_type": "formula_design",
        "required_fields": ["Payne effect"],
        "source_policy": {"mode": "any"},
        "missing_constraints": [],
    }

    result = rewriter.rewrite(
        "Design SSBR formula",
        question_type="formula_design",
        plan=plan,
        task_type="design_formula",
    )

    assert result.used is False
    assert result.validation_status == "fallback_type_expansion"
    assert result.rewrite_strategy == "formula_design_four_group_expansion"
    assert "结构改性" in result.retrieval_focus
    assert "Design SSBR formula" in result.retrieval_query


def test_type_aware_comparison_rejects_missing_arm():
    client = FakeClient(
        """{
          "rewritten_query": "Retrieve epoxy functionalization evidence for SSBR.",
          "preserved_terms": ["SSBR"],
          "retrieval_focus": ["epoxy"],
          "confidence": 0.8
        }"""
    )
    rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda: client)

    result = rewriter.rewrite(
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

    assert result.used is False
    assert result.validation_status == "fallback_type_expansion"
    assert "missing_comparison_arms" in result.fallback_reason


def test_source_only_rewrite_rejects_cross_source_terms():
    client = FakeClient(
        """{
          "rewritten_query": "Retrieve journal and thesis evidence for SSBR.",
          "preserved_terms": ["SSBR"],
          "retrieval_focus": ["journal", "thesis"],
          "confidence": 0.8
        }"""
    )
    rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda: client)

    result = rewriter.rewrite(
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

    assert result.used is False
    assert result.validation_status == "fallback_type_expansion"
    assert "source_scope_expanded" in result.fallback_reason


def test_valid_json_rewrite_builds_retrieval_query_and_caches_result():
    client = FakeClient(
        """
        {
          "rewritten_query": "在 SSBR/白炭黑复合体系中，检索能够改善白炭黑分散性的官能化方式、偶联剂、Payne 效应和填料-聚合物相互作用证据。",
          "preserved_terms": ["SSBR", "白炭黑", "分散"],
          "retrieval_focus": ["官能化", "偶联剂", "Payne 效应"],
          "confidence": 0.91
        }
        """
    )
    rewriter = QuestionRewriter(
        enabled=True,
        llm_client_factory=lambda: client,
        cache_size=8,
    )

    first = rewriter.rewrite("改善白炭黑分散性")
    second = rewriter.rewrite("改善白炭黑分散性")

    assert first.used is True
    assert first.validation_status == "accepted"
    assert first.original_query in first.retrieval_query
    assert first.rewritten_query in first.retrieval_query
    assert first.provider == "fake"
    assert first.model == "fake-rewriter"
    assert second == first
    assert client.calls == 1


def test_detailed_query_skips_rewrite_even_when_under_trigger_limit():
    client = FakeClient(
        '{"rewritten_query":"should not be used","preserved_terms":[],"retrieval_focus":[],"confidence":0.1}'
    )
    rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda: client)

    result = rewriter.rewrite(
        "How do methoxysilane functional polymers improve silica-filled SSBR performance?"
    )

    assert result.used is False
    assert result.validation_status == "skipped"
    assert result.fallback_reason == "trigger_not_matched"
    assert client.calls == 0


def test_rewrite_preserves_sample_ids_doi_abbreviations_and_measurements():
    client = FakeClient(
        """
        {
          "rewritten_query": "围绕 SSBR-001 和 DOI 10.1002/app.46653，检索 MPTES 官能化 SSBR 在 22.1 MPa 拉伸强度证据中的材料体系、白炭黑分散和性能指标。",
          "preserved_terms": ["SSBR-001", "10.1002/app.46653", "MPTES", "22.1 MPa"],
          "retrieval_focus": ["材料体系", "性能指标"],
          "confidence": 0.88
        }
        """
    )
    rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda: client)

    result = rewriter.rewrite("SSBR-001 DOI 10.1002/app.46653 中 MPTES 的 22.1 MPa 拉伸强度证据是什么？")

    assert result.used is True
    assert "SSBR-001" in result.rewritten_query
    assert "10.1002/app.46653" in result.rewritten_query
    assert "MPTES" in result.rewritten_query
    assert "22.1 MPa" in result.rewritten_query


def test_rejects_added_sample_id_doi_or_experimental_measurement():
    cases = [
        "在 SSBR/白炭黑体系中，检索改善白炭黑分散性的 SSBR-999 证据。",
        "在 SSBR/白炭黑体系中，检索改善白炭黑分散性的 DOI 10.1000/fake 证据。",
        "在 SSBR/白炭黑体系中，检索改善白炭黑分散性并达到 22.1 MPa 的证据。",
    ]

    for rewritten in cases:
        client = FakeClient(
            f"""{{
              "rewritten_query": "{rewritten}",
              "preserved_terms": ["SSBR", "白炭黑", "分散"],
              "retrieval_focus": ["证据"],
              "confidence": 0.9
            }}"""
        )
        rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda client=client: client)

        result = rewriter.rewrite("改善白炭黑分散性")

        assert result.used is False
        assert result.validation_status == "fallback"
        assert result.retrieval_query == "改善白炭黑分散性"
        assert result.fallback_reason


def test_rewrite_falls_back_on_non_json_output():
    client = FakeClient("我认为应该从官能化角度回答。")
    rewriter = QuestionRewriter(enabled=True, llm_client_factory=lambda: client)

    result = rewriter.rewrite("提高湿抓")

    assert result.used is False
    assert result.validation_status == "fallback"
    assert result.retrieval_query == "提高湿抓"
    assert "rewrite_error" in result.fallback_reason
