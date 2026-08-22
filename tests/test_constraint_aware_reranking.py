from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from rag_v2.models import RAGWorkflowRequest
from rag_v2.query_planner import SSBRQueryPlanner
from utils.retrieval_constraints import (
    extract_explicit_entities,
    select_constraint_aware_results,
)


def _result(
    qualified_id: str,
    source_type: str,
    score: float,
    *,
    required_source: bool = False,
):
    return SimpleNamespace(
        sample_id=qualified_id,
        final_score=score,
        metadata={
            "qualified_id": qualified_id,
            "source_type": source_type,
            "rerank_required_source": required_source,
        },
    )


def test_english_project_uses_the_same_current_document_id_contract() -> None:
    assert extract_explicit_entities(
        "Use Journal-071, Thesis-038, and Patent-001."
    ) == [
        "journal::Journal-071",
        "thesis::Thesis-038",
        "patent::Patent-001",
    ]


def test_english_selector_keeps_explicit_documents_and_required_sources() -> None:
    ranked = [
        _result("journal::Journal-002", "journal", 0.99, required_source=True),
        _result("thesis::Thesis-038", "thesis", 0.40, required_source=True),
        _result("journal::Journal-071", "journal", 0.10, required_source=True),
    ]

    selected, diagnostics = select_constraint_aware_results(
        ranked,
        "Use Journal-071 and Thesis-038",
        top_k=2,
    )

    assert [item.metadata["qualified_id"] for item in selected] == [
        "thesis::Thesis-038",
        "journal::Journal-071",
    ]
    assert diagnostics["unfulfilled_explicit_entities"] == []


def test_english_strict_plan_carries_explicit_documents() -> None:
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="Use SSBR-001 and THESIS-ABCDEF12",
            original_query="Use SSBR-001 and THESIS-ABCDEF12",
            task_type="synthesize",
            top_k=8,
        )
    )

    assert plan.explicit_entities == [
        "journal::SSBR-001",
        "thesis::THESIS-ABCDEF12",
    ]
    assert plan.source_policy.mode == "balanced"


def test_unconstrained_english_selection_keeps_existing_score_order() -> None:
    ranked = [
        _result("journal::SSBR-001", "journal", 0.9),
        _result("thesis::THESIS-ABCDEF12", "thesis", 0.8),
    ]

    selected, diagnostics = select_constraint_aware_results(
        ranked, "silica dispersion", top_k=1
    )

    assert selected == ranked[:1]
    assert diagnostics["constraint_applied"] is False
