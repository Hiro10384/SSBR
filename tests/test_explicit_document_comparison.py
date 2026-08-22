from scripts.rag_search import RAGSearchEngine, SearchResult
from scripts.utils.query_planner import SSBRQueryPlanner


def _result(sample_id: str, source_type: str) -> SearchResult:
    return SearchResult(
        sample_id=sample_id,
        similarity=0.9,
        summary_path="",
        relevance="high",
        content="Mechanism and measured performance evidence for the named document.",
        chunk_id=f"{source_type}::{sample_id}::chunk-001",
        source_type=source_type,
        metadata={"comparison_arm": sample_id},
    )


def test_explicit_document_ids_become_distinct_comparison_arms() -> None:
    plan = SSBRQueryPlanner().plan(
        "Compare mechanism evidence in Journal-071 and Thesis-038.",
        task_type="answer",
    )

    assert [item.comparison_arm for item in plan.subqueries] == [
        "Journal-071",
        "Thesis-038",
    ]


def test_document_comparison_selector_accepts_matching_document_ids() -> None:
    engine = RAGSearchEngine(use_cache=False)
    rows = [
        _result("Journal-071", "journal"),
        _result("Thesis-038", "thesis"),
    ]

    selected = engine._comparison_balanced_results_v2(
        rows,
        4,
        ["Journal-071", "Thesis-038"],
    )

    assert {item.qualified_id for item in selected} == {
        "journal::Journal-071",
        "thesis::Thesis-038",
    }
