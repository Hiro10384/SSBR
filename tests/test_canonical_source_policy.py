import sys
import json
from pathlib import Path


SCRIPTS_ROOT = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_ROOT))

from rag_v2.models import RAGWorkflowRequest, SourcePolicy as StrictSourcePolicy
from rag_v2.query_planner import SSBRQueryPlanner as StrictQueryPlanner
from utils.query_planner import SSBRQueryPlanner


CANONICAL_SOURCES = {"journal", "thesis", "patent"}


def test_legacy_planner_emits_only_canonical_library_names():
    planner = SSBRQueryPlanner()

    all_sources = planner.plan("silica reinforcement evidence").source_policy.allowed_sources
    patents = planner.plan("patent evidence only").source_policy
    theses = planner.plan("thesis evidence only").source_policy

    assert set(all_sources) == CANONICAL_SOURCES
    assert patents.allowed_sources == ["patent"]
    assert theses.allowed_sources == ["thesis"]
    assert not (set(all_sources) | set(theses.allowed_sources)) & {
        "extended",
        "cn_thesis",
        "en_thesis",
    }


def test_preclassified_legacy_sources_are_translated_at_input_boundary():
    planner = SSBRQueryPlanner()
    plan = planner.plan(
        "legacy source compatibility",
        constraints={
            "locked_question_type": "direct_lookup",
            "query_rewrite": {
                "pre_plan": {
                    "source_policy": {
                        "allowed_sources": ["thesis", "extended"],
                        "expected_sources": ["thesis"],
                    }
                }
            },
        },
    )

    assert set(plan.source_policy.allowed_sources) == CANONICAL_SOURCES
    assert plan.source_policy.expected_sources == ["thesis"]


def test_strict_planner_and_policy_use_canonical_source_types():
    planner = StrictQueryPlanner()
    plan = planner.plan(
        RAGWorkflowRequest(
            query="patent evidence only",
            task_type="answer",
            top_k=5,
        )
    )

    assert plan.question_type == "patent_only"
    assert plan.source_policy.mode == "patent_only"
    assert plan.subqueries[0].source_scope == "patent"
    assert plan.source_policy.allows("patent")
    assert not plan.source_policy.allows("cn_thesis")
    assert not StrictSourcePolicy().allows("extended")


def test_cross_library_plan_has_one_subquery_per_canonical_library():
    plan = StrictQueryPlanner().plan(
        RAGWorkflowRequest(
            query="combine journal, thesis, and patent evidence",
            task_type="synthesize",
            top_k=5,
        )
    )

    assert plan.question_type == "cross_kb_synthesis"
    assert {item.source_scope for item in plan.subqueries} == CANONICAL_SOURCES


def test_publication_number_resolves_and_routes_to_patent(monkeypatch, tmp_path):
    from scripts.canonical_library import clear_identifier_cache

    for library in ("journal", "thesis", "patent"):
        (tmp_path / library).mkdir()
    package = tmp_path / "patent" / "Patent-001"
    package.mkdir()
    (package / "record.json").write_text(
        json.dumps(
            {
                "visible_id": "Patent-001",
                "library": "patent",
                "patent": {"publication_number": "US20230038987A1"},
                "aliases": [],
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setenv("SSBR_CANONICAL_BATCH_ROOT", str(tmp_path))
    clear_identifier_cache()

    legacy_plan = SSBRQueryPlanner().plan(
        "Summarize US20230038987A1", task_type="answer"
    )
    strict_plan = StrictQueryPlanner().plan(
        RAGWorkflowRequest(
            query="Summarize US20230038987A1",
            task_type="answer",
            top_k=5,
        )
    )

    assert legacy_plan.question_type == "patent_only"
    assert legacy_plan.explicit_entities == ["patent::Patent-001"]
    assert legacy_plan.source_policy.allowed_sources == ["patent"]
    assert strict_plan.question_type == "patent_only"
    assert strict_plan.source_policy.mode == "patent_only"
