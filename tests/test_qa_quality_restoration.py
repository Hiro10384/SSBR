from __future__ import annotations

import sys
from pathlib import Path


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from models import AnswerType, Candidate, ConfidenceLevel, GeneratedAnswer
from qa_engine import (
    QAEngine,
    QAEngineConfig,
    canonical_summary_path,
    query_relevant_summary_excerpt,
)
from utils.document_semantic_index import (
    is_exact_document_query,
    rerank_document_candidates,
)
from utils.prompt_templates import AnswerType as PromptAnswerType
from utils.prompt_templates import _format_samples, get_system_prompt
from utils.question_rewriter import QuestionRewriter
from utils.question_rewriter import QueryRewriteResult


def _candidate(sample_id: str, score: float, *, chunk_id: str = "") -> Candidate:
    return Candidate(
        sample_id=sample_id,
        similarity=score,
        content=f"Evidence from {sample_id}",
        summary_path="",
        source_type="journal",
        source_label="期刊文献",
        document_title=f"Title {sample_id}",
        chunk_id=chunk_id,
    )


def test_document_semantic_rerank_promotes_relevance_and_removes_duplicate_documents() -> None:
    candidates = [
        _candidate("Journal-001", 0.91, chunk_id="a"),
        _candidate("Journal-001", 0.88, chunk_id="b"),
        _candidate("Journal-002", 0.60, chunk_id="c"),
        _candidate("Journal-003", 0.50, chunk_id="d"),
    ]

    ranked = rerank_document_candidates(
        candidates,
        {
            "journal::journal-001": 0.40,
            "journal::journal-002": 0.86,
            "journal::journal-003": 0.72,
        },
        limit=3,
    )

    assert [item.sample_id for item in ranked] == [
        "Journal-002",
        "Journal-003",
        "Journal-001",
    ]
    assert len({item.qualified_id for item in ranked}) == 3
    assert ranked[0].metadata["pre_document_semantic_score"] == 0.60
    assert ranked[0].similarity == 0.86
    assert ranked[0].metadata["score_breakdown"]["final_score"] == 0.86


def test_exact_document_id_query_is_detected_for_ranking_bypass() -> None:
    assert is_exact_document_query("请查看 CN_Thesis-029 的结论")
    assert is_exact_document_query("Details for Journal-054")
    assert not is_exact_document_query("如何改善白炭黑分散性")


def test_prepare_query_preserves_user_wording_but_keeps_bilingual_retrieval_parity() -> None:
    engine = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        question_rewriter=QuestionRewriter(enabled=False),
    )

    zh = engine.prepare_query_for_retrieval("改善白炭黑分散性")
    en = engine.prepare_query_for_retrieval("Improve the dispersibility of white carbon black")

    assert zh.original_query == "改善白炭黑分散性"
    assert en.original_query == "Improve the dispersibility of white carbon black"
    assert zh.retrieval_query == en.retrieval_query


class _VariableOrdinaryRewriter:
    def __init__(self, suffix: str) -> None:
        self.suffix = suffix

    def rewrite(self, query, **kwargs):
        return QueryRewriteResult(
            original_query=query,
            rewritten_query=f"{query} llm-{self.suffix}",
            retrieval_query=f"{query} nondeterministic-{self.suffix}",
            preserved_terms=[],
            validation_status="accepted",
            used=True,
            question_type="mechanism_explanation",
            rewrite_strategy="mechanism_evidence_expansion",
            expanded_query=f"{query} deterministic mechanism evidence",
            locked_question_type="mechanism_explanation",
        )


def test_ordinary_retrieval_ignores_variable_llm_wording_across_locales() -> None:
    left = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        question_rewriter=_VariableOrdinaryRewriter("zh"),
    ).prepare_query_for_retrieval("改善白炭黑分散性")
    right = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        question_rewriter=_VariableOrdinaryRewriter("en"),
    ).prepare_query_for_retrieval("Improve the dispersibility of white carbon black")

    assert left.retrieval_query == right.retrieval_query
    assert "nondeterministic" not in left.retrieval_query


def test_localized_canonical_summary_and_relevant_excerpt(tmp_path: Path) -> None:
    document_dir = tmp_path / "thesis" / "Thesis-029"
    document_dir.mkdir(parents=True)
    (document_dir / "summary_zh.md").write_text("中文摘要", encoding="utf-8")
    (document_dir / "summary_en.md").write_text("English summary", encoding="utf-8")
    result = Candidate(
        sample_id="Thesis-029",
        similarity=0.8,
        content="",
        summary_path="",
        source_type="thesis",
    )

    assert canonical_summary_path(result, locale="zh", batch_root=tmp_path).name == "summary_zh.md"
    assert canonical_summary_path(result, locale="en", batch_root=tmp_path).name == "summary_en.md"

    summary = """---
title: test
---
# 白炭黑分散剂研究

## 无关背景

这是一段很长的历史背景。

## SSBR 关键结果

DS 提高了白炭黑分散速率并降低填料网络，改善 Payne 效应。（PDF p.54，reported）

## 其他结果

另一项与问题无关的表征结果。
"""
    excerpt = query_relevant_summary_excerpt(summary, "改善白炭黑分散性", max_chars=500)

    assert "DS 提高了白炭黑分散速率" in excerpt
    assert "PDF p.54" in excerpt


def test_prompt_uses_real_thesis_title_and_omits_empty_parameter_placeholders() -> None:
    formatted = _format_samples(
        [
            {
                "sample_id": "Thesis-029",
                "content": "DS 改善 SSBR 中的白炭黑分散。（PDF p.54）",
                "similarity": 0.8,
                "quality_score": 1.0,
                "source_type": "thesis",
                "source_label": "学位论文",
                "document_title": "白炭黑分散剂在溶聚丁苯橡胶中的应用研究",
                "reagent": "-",
                "functionalization_degree": "-",
            }
        ]
    )

    assert "《白炭黑分散剂在溶聚丁苯橡胶中的应用研究》" in formatted
    assert "使用约束" in formatted
    assert "未知" not in formatted
    assert "N/A" not in formatted
    prompt = get_system_prompt(PromptAnswerType.DIRECT)
    assert "不生成“未知 / N/A / 待实验确定 / 无证据”" in prompt


class _OrdinarySearchEngine:
    last_v2_field_records = []
    last_v2_index_versions = {"test": True}
    last_stage_timings_ms = {}
    last_diagnostics = {}

    def search_v2(self, plan):
        return [
            Candidate(
                sample_id="Journal-001",
                similarity=0.82,
                content="A dispersion aid reduces silica agglomeration in SSBR.",
                summary_path="",
                source_type="journal",
                source_label="期刊文献",
                document_title="Useful silica dispersion study",
                chunk_id="chunk-1",
                evidence_view="A dispersion aid reduces silica agglomeration in SSBR.",
            )
        ]


class _OrdinaryGenerator:
    def __init__(self) -> None:
        self.generate_called = False
        self.context_called = False

    def generate(self, query, ranked_results, answer_type, evidence_packets=None, answer_context=None):
        self.generate_called = True
        assert answer_context is None
        return GeneratedAnswer(
            answer_text="采用有文献支持的分散助剂，并结合降低填料团聚的混炼策略。",
            answer_type=AnswerType.DIRECT,
            citations=[],
            confidence=ConfidenceLevel.HIGH,
            query=query,
            source_samples=["Journal-001"],
            generation_time_ms=1,
            model_used="fake",
        )

    def generate_from_context(self, context):
        self.context_called = True
        assert context.generation_evidence_ids
        packets = [
            item.to_dict()
            for item in context.evidence_pool.items
            if item.evidence_id in context.generation_evidence_ids
        ]
        return GeneratedAnswer(
            answer_text="采用有文献支持的分散助剂，并结合降低填料团聚的混炼策略。",
            answer_type=AnswerType.DIRECT,
            citations=[],
            confidence=ConfidenceLevel.HIGH,
            query=context.query,
            source_samples=["journal::Journal-001"],
            generation_time_ms=1,
            model_used="fake-context",
            evidence_packets=packets,
            post_generation_validation={"valid": True},
        )

    def generate_fallback(self, query, error):
        raise AssertionError("generation should not fall back")


def test_ordinary_answer_keeps_generated_useful_text_instead_of_static_empty_report() -> None:
    generator = _OrdinaryGenerator()
    engine = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        search_engine=_OrdinarySearchEngine(),
        answer_generator=generator,
        question_rewriter=QuestionRewriter(enabled=False),
    )

    response = engine.answer("改善白炭黑分散性", top_k=1)

    assert generator.generate_called is False
    assert generator.context_called is True
    assert response.answer.answer_text == "采用有文献支持的分散助剂，并结合降低填料团聚的混炼策略。"
    assert "待实验确定" not in response.answer.answer_text


def test_generation_context_adds_accepted_summary_without_changing_retrieval_pool(
    monkeypatch,
    tmp_path: Path,
) -> None:
    from types import SimpleNamespace

    from rag_v2.models import EvidenceItem, EvidencePool

    summary_path = tmp_path / "summary_zh.md"
    summary_path.write_text(
        "# Journal-029\n\n## 界面改性机制\n"
        "环氧基开环与 SiO2 硅羟基反应，多硫键参与硫化。\n\n"
        "## 动态性能优化\n"
        "60°C tan δ：Si-69 为 0.12，BEP 为 0.08；0°C tan δ：0.35 与 0.40。\n\n"
        "## 应用限制\n"
        "高环氧度 ESSBR 加工性变差，不能作为基体胶，仅适合作为偶联剂。\n",
        encoding="utf-8",
    )
    monkeypatch.setattr("qa_engine.canonical_summary_path", lambda *args, **kwargs: summary_path)
    raw = EvidenceItem(
        evidence_id="ev-raw",
        chunk_id="raw",
        qualified_id="journal::Journal-029",
        source_type="journal",
        claim_type="mechanism",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page="PDF p.6",
        citation_key="Journal-029 PDF p.6",
        evidence_text="Raw solvent page says that 100 mL toluene was used.",
        numeric_evidence_eligible=False,
        metadata={
            "document_title": "BEP study",
            "generation_evidence_text": "Raw solvent page says that 100 mL toluene was used.",
        },
    )
    original_pool = EvidencePool(items=[raw])
    context = SimpleNamespace(
        evidence_pool=original_pool,
        generation_evidence_ids=[raw.evidence_id],
        structured_evidence_summary="raw",
        citation_requirements={"selected_evidence_ids": [raw.evidence_id]},
        context_selection_diagnostics={
            "generation_request_facets": [
                "mechanism", "dynamic_performance", "quantitative_effect", "limitations"
            ],
        },
        query_plan=SimpleNamespace(
            request_facets=["mechanism"],
            required_fields=["solvent"],
        ),
    )
    workflow = SimpleNamespace(
        answer_context=context,
        trace=SimpleNamespace(candidate_counts={}),
    )
    result = _candidate("Journal-029", 0.9)
    result.document_title = "BEP study"
    engine = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        question_rewriter=QuestionRewriter(enabled=False),
    )

    engine._augment_generation_context_with_canonical_summaries(
        workflow,
        [result],
        "Journal-029 的 BEP 相对 Si-69 有哪些机理和动态性能优势？",
    )

    assert context.evidence_pool is not original_pool
    assert original_pool.items == [raw]
    assert context.context_selection_diagnostics["canonical_summary_evidence_count"] == 1
    assert context.generation_evidence_ids[0].startswith("ev-summary-")
    assert context.generation_evidence_ids == [context.generation_evidence_ids[0]]
    assert "0.12" in context.structured_evidence_summary
    assert "环氧基开环" in context.structured_evidence_summary
    assert "仅适合作为偶联剂" in context.structured_evidence_summary


def test_generation_context_keeps_primary_patent_window_without_distractor_example(
    monkeypatch,
    tmp_path: Path,
) -> None:
    from types import SimpleNamespace

    from rag_v2.models import EvidenceItem, EvidencePool

    summary_path = tmp_path / "summary_zh.md"
    summary_path.write_text(
        "# Patent-026\n\n"
        "## 权利要求与配方边界\n"
        "权利要求限定二烯橡胶中 SBR 超过 80 wt%，补强填料为 80–150 phr。\n\n"
        "## 实施例 W1\n"
        "W1 的复合模量 G* 为 0.87 MPa。\n"
        "W1 湿制动指数 100、干制动指数 100、滚动阻力指数 100。\n\n"
        "## 干扰实施例 F1\n"
        "F1 湿制动指数为 97，滚动阻力指数为 107.9。\n",
        encoding="utf-8",
    )
    monkeypatch.setattr("qa_engine.canonical_summary_path", lambda *args, **kwargs: summary_path)
    raw = EvidenceItem(
        evidence_id="ev-raw",
        chunk_id="raw",
        qualified_id="patent::Patent-026",
        source_type="patent",
        claim_type="formulation",
        metric_name=None,
        value=None,
        unit=None,
        condition=None,
        page="PDF p.20",
        citation_key="Patent-026 PDF p.20",
        evidence_text="Raw patent page.",
        numeric_evidence_eligible=False,
        metadata={
            "document_title": "Patent-026",
            "generation_evidence_text": "Raw patent page.",
        },
    )
    context = SimpleNamespace(
        evidence_pool=EvidencePool(items=[raw]),
        generation_evidence_ids=[raw.evidence_id],
        structured_evidence_summary="raw",
        citation_requirements={"selected_evidence_ids": [raw.evidence_id]},
        context_selection_diagnostics={
            "explicit_entities": ["patent::Patent-026"],
            "required_request_facets": ["mechanism", "evidence_roles"],
            "generation_request_facets": [
                "mechanism", "evidence_roles", "quantitative_effect",
                "benefits", "limitations",
            ],
            "request_facets": [
                "mechanism", "evidence_roles", "quantitative_effect",
                "benefits", "limitations",
            ],
            "optional_facets": ["quantitative_effect", "benefits", "limitations"],
            "required_fields": [],
        },
        query_plan=SimpleNamespace(
            request_facets=["mechanism", "evidence_roles"],
            required_fields=[],
        ),
    )
    workflow = SimpleNamespace(
        answer_context=context,
        trace=SimpleNamespace(candidate_counts={}),
    )
    result = _candidate("Patent-026", 0.9)
    result.source_type = "patent"
    result.document_title = "Patent-026"
    engine = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        question_rewriter=QuestionRewriter(enabled=False),
    )

    engine._augment_generation_context_with_canonical_summaries(
        workflow,
        [result],
        "Journal-006、Thesis-016 和 Patent-026 分别提供了什么互补证据？",
    )

    packet = context.structured_evidence_summary
    assert "80–150 phr" in packet
    assert "W1 的复合模量 G* 为 0.87 MPa" in packet
    assert "滚动阻力指数 100" in packet
    assert "F1" not in packet
