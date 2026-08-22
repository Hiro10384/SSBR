from __future__ import annotations

import sys
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from rag_v2.bilingual import canonicalize_query
from rag_v2.domain_ontology import resolve_scheme
from rag_v2.models import RAGWorkflowRequest
from rag_v2.query_planner import SSBRQueryPlanner
from qa_engine import QAEngine, QAEngineConfig
from utils.question_rewriter import QuestionRewriter
from evaluation.current_dataset import get_current_cases


QUERY_PAIRS = (
    (
        "改善白炭黑分散性",
        "Improve the dispersibility of white carbon black",
        "answer",
    ),
    (
        "如何同时改善白炭黑分散性和湿地抓地力？",
        "How can both the dispersion of silica and the adhesion to wet surfaces be improved simultaneously?",
        "synthesize",
    ),
    (
        "羟基官能化 vs 环氧官能化",
        "Hydroxyl functionalization vs Epoxy functionalization",
        "compare",
    ),
    (
        "设计一个高湿地抓地力、低滚动阻力的配方",
        "Design a formulation with high wetland traction and low rolling resistance.",
        "design_formula",
    ),
    (
        "白碳黑的 Payne 效应和玻璃化转变温度",
        "Silica Payne effect and glass transition temperature",
        "answer",
    ),
)

INFERRED_TASK_QUERY_PAIRS = (
    (
        "同时提高湿地抓地力和降低滚动阻力",
        "Improve wet grip while reducing rolling resistance",
    ),
    (
        "对比羟基官能化与环氧官能化",
        "Compare hydroxyl functionalization with epoxy functionalization",
    ),
)


def test_formula_decision_module_is_identical_in_both_language_projects() -> None:
    chinese = SCRIPTS_DIR / "rag_v2" / "formula_analysis.py"
    english = SCRIPTS_DIR.parents[1] / "SSBR（英文版）" / "scripts" / "rag_v2" / "formula_analysis.py"

    assert chinese.read_text(encoding="utf-8") == english.read_text(encoding="utf-8")


@pytest.mark.parametrize(("query_zh", "query_en", "task_type"), QUERY_PAIRS)
def test_equivalent_queries_have_identical_language_independent_objects(
    query_zh: str,
    query_en: str,
    task_type: str,
) -> None:
    left = canonicalize_query(query_zh, task_type=task_type)
    right = canonicalize_query(query_en, task_type=task_type)

    assert left.to_dict() == right.to_dict()
    assert left.retrieval_query == right.retrieval_query
    assert left.semantic_key == right.semantic_key


@pytest.mark.parametrize(("query_zh", "query_en", "task_type"), QUERY_PAIRS)
def test_equivalent_queries_build_identical_plans(
    query_zh: str,
    query_en: str,
    task_type: str,
) -> None:
    planner = SSBRQueryPlanner()

    def plan(query: str):
        canonical = canonicalize_query(query, task_type=task_type)
        constraints = {}
        if task_type == "compare":
            constraints["scheme_names"] = list(canonical.comparison_entities)
        return planner.plan(
            RAGWorkflowRequest(
                query=canonical.retrieval_query,
                original_query=canonical.retrieval_query,
                task_type=task_type,
                top_k=5,
                constraints=constraints,
            )
        )

    left = plan(query_zh)
    right = plan(query_en)

    assert left.normalized_query == right.normalized_query
    assert left.question_type == right.question_type
    assert left.required_fields == right.required_fields
    assert [item.to_dict() for item in left.subqueries] == [
        item.to_dict() for item in right.subqueries
    ]


def test_wet_surface_adhesion_is_tire_wet_grip_not_generic_adhesion() -> None:
    canonical = canonicalize_query(
        "How can silica dispersion and adhesion to wet surfaces be improved?",
        task_type="synthesize",
    )

    assert "wet_grip" in canonical.target_properties
    assert "adhesion" not in canonical.retrieval_query


def test_white_carbon_black_typo_maps_to_silica() -> None:
    assert canonicalize_query("改善白碳黑分散性").filler == "silica"


@pytest.mark.parametrize(("query_zh", "query_en"), INFERRED_TASK_QUERY_PAIRS)
def test_search_only_infers_the_same_semantics_without_a_task_hint(
    query_zh: str,
    query_en: str,
) -> None:
    left = canonicalize_query(query_zh, task_type="search_only")
    right = canonicalize_query(query_en, task_type="search_only")

    assert left.to_dict() == right.to_dict()


def test_short_tg_alias_does_not_match_across_wet_grip_word_boundary() -> None:
    canonical = canonicalize_query("Improve wet grip while reducing rolling resistance")

    assert "glass_transition_temperature" not in canonical.target_properties


def test_normal_unicode_chinese_comparison_names_share_the_english_contract() -> None:
    zh = canonicalize_query("羟基官能化 / 环氧官能化", task_type="compare")
    en = canonicalize_query(
        "Hydroxyl functionalization / Epoxy functionalization",
        task_type="compare",
    )

    assert zh.to_dict() == en.to_dict()
    assert zh.comparison_entities == (
        "hydroxyl_functionalization",
        "epoxy_functionalization",
    )
    assert resolve_scheme("羟基官能化").entity_id == "functionalization:hydroxyl"
    assert resolve_scheme("环氧官能化").entity_id == "functionalization:epoxy"


def test_enhanced_canonical_comparison_skips_free_form_llm_rewrite() -> None:
    class ExplodingRewriter:
        def rewrite(self, *args, **kwargs):
            raise AssertionError("comparison must not call the free-form rewriter")

    engine = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        question_rewriter=ExplodingRewriter(),
    )
    result = engine.prepare_query_for_retrieval(
        "羟基官能化 / 环氧官能化",
        task_type="compare",
        top_k=10,
    )

    assert result.provider == "deterministic-comparison"
    assert result.retrieval_query == "ssbr compare hydroxyl functionalization epoxy"


@pytest.mark.parametrize(("query_zh", "query_en", "task_type"), QUERY_PAIRS)
def test_real_qa_entry_builds_the_same_retrieval_query(
    query_zh: str,
    query_en: str,
    task_type: str,
) -> None:
    engine = QAEngine(
        config=QAEngineConfig(enable_rerank=False, enable_quality_scoring=False),
        question_rewriter=QuestionRewriter(enabled=False),
    )

    left = engine.prepare_query_for_retrieval(query_zh, task_type=task_type, top_k=5)
    right = engine.prepare_query_for_retrieval(query_en, task_type=task_type, top_k=5)

    assert left.retrieval_query == right.retrieval_query
    assert left.question_type == right.question_type
    assert left.pre_plan == right.pre_plan


def test_current_evaluation_pairs_preserve_identical_explicit_documents() -> None:
    zh_cases = get_current_cases("zh")
    en_cases = get_current_cases("en")

    for zh_case, en_case in zip(zh_cases, en_cases):
        zh = canonicalize_query(zh_case.question, task_type=zh_case.task_type)
        en = canonicalize_query(en_case.question, task_type=en_case.task_type)

        assert zh.retrieval_query == en.retrieval_query
        assert zh.explicit_entities == en.explicit_entities
        assert set(zh.explicit_entities) == set(zh_case.expected_samples)
        assert set(en.explicit_entities) == set(en_case.expected_samples)


def test_current_evaluation_pairs_preserve_identical_request_facets() -> None:
    zh_cases = get_current_cases("zh")
    en_cases = get_current_cases("en")

    expected_by_case = {
        "CUR-003": {"process_conditions", "efficiency"},
        "CUR-004": {"benefits", "limitations"},
        "CUR-005": {"process_conditions", "formulation_boundaries", "dynamic_performance"},
        "CUR-008": {"mechanism", "evidence_roles"},
        "CUR-009": {"preparation", "application", "evidence_roles"},
        "CUR-010": {"mechanism", "quantitative_effect"},
    }

    for zh_case, en_case in zip(zh_cases, en_cases):
        zh = canonicalize_query(zh_case.question, task_type=zh_case.task_type)
        en = canonicalize_query(en_case.question, task_type=en_case.task_type)

        assert zh.request_facets == en.request_facets
        required = expected_by_case.get(zh_case.case_id, set())
        assert required.issubset(set(zh.request_facets))
