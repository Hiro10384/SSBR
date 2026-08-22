from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from models import Candidate, RankedResult
from rag_search import RAGSearchEngine
from rag_v2.models import RAGWorkflowRequest
from rag_v2.query_planner import SSBRQueryPlanner
from reranker import Reranker
from utils.evidence_packer import EvidencePacker
from utils.retrieval_constraints import (
    extract_explicit_entities,
    select_constraint_aware_results,
)


def _ranked(
    sample_id: str,
    source_type: str,
    score: float,
    *,
    required_source: bool = False,
) -> RankedResult:
    return RankedResult(
        sample_id=sample_id,
        original_rank=1,
        rerank_score=score,
        final_rank=0,
        similarity=score,
        quality_score=0.5,
        content=f"evidence for {sample_id}",
        source_type=source_type,
        metadata={"rerank_required_source": required_source},
    )


def test_extracts_current_document_ids_in_user_order_and_canonical_form() -> None:
    entities = extract_explicit_entities(
        "综合 JOURNAL-71、thesis::Thesis-038 与 Patent-001；再次参考 Journal-071。"
    )

    assert entities == [
        "journal::Journal-071",
        "thesis::Thesis-038",
        "patent::Patent-001",
    ]


def test_selector_keeps_real_explicit_documents_after_full_score_sort() -> None:
    ranked = [
        _ranked("Journal-002", "journal", 0.99),
        _ranked("Thesis-014", "thesis", 0.80),
        _ranked("Journal-071", "journal", 0.10),
    ]

    selected, diagnostics = select_constraint_aware_results(
        ranked,
        "Use Journal-071 and Thesis-014",
        top_k=2,
    )

    assert [item.qualified_id for item in selected] == [
        "thesis::Thesis-014",
        "journal::Journal-071",
    ]
    assert diagnostics["fulfilled_explicit_entities"] == [
        "journal::Journal-071",
        "thesis::Thesis-014",
    ]
    assert diagnostics["unfulfilled_explicit_entities"] == []


def test_selector_reserves_required_source_slots_without_fabricating_results() -> None:
    ranked = [
        _ranked("Journal-001", "journal", 0.99, required_source=True),
        _ranked("Journal-002", "journal", 0.98, required_source=True),
        _ranked("Thesis-014", "thesis", 0.50, required_source=True),
        _ranked("Patent-001", "patent", 0.20, required_source=True),
    ]

    selected, diagnostics = select_constraint_aware_results(ranked, "SSBR evidence", top_k=3)

    assert {item.source_type for item in selected} == {"journal", "thesis", "patent"}
    assert diagnostics["required_sources"] == ["journal", "thesis", "patent"]
    assert diagnostics["unfulfilled_required_sources"] == []


def test_selector_is_identity_for_unconstrained_queries_and_reports_missing_ids() -> None:
    ranked = [
        _ranked("Journal-001", "journal", 0.9),
        _ranked("Thesis-001", "thesis", 0.8),
        _ranked("Patent-001", "patent", 0.7),
    ]

    unchanged, diagnostics = select_constraint_aware_results(ranked, "silica dispersion", top_k=2)
    missing, missing_diagnostics = select_constraint_aware_results(
        ranked, "Journal-999", top_k=2
    )

    assert unchanged == ranked[:2]
    assert diagnostics["constraint_applied"] is False
    assert [item.qualified_id for item in missing] == [
        "journal::Journal-001",
        "thesis::Thesis-001",
    ]
    assert missing_diagnostics["unfulfilled_explicit_entities"] == [
        "journal::Journal-999"
    ]


def test_reranker_scores_every_candidate_before_constraint_selection(monkeypatch) -> None:
    candidates = [
        Candidate("Journal-001", 0.9, "a", "", source_type="journal"),
        Candidate("Thesis-014", 0.8, "b", "", source_type="thesis"),
        Candidate("Journal-071", 0.1, "c", "", source_type="journal"),
    ]
    seen: dict[str, int] = {}
    reranker = Reranker.__new__(Reranker)

    def fake_rerank(_query, incoming, top_k):
        seen["candidate_count"] = len(incoming)
        seen["top_k"] = top_k
        return [
            _ranked("Journal-001", "journal", 0.9),
            _ranked("Thesis-014", "thesis", 0.8),
            _ranked("Journal-071", "journal", 0.1),
        ]

    monkeypatch.setattr(reranker, "rerank", fake_rerank)

    selected = reranker.rerank_with_quality(
        "Use Journal-071 and Thesis-014", candidates, {}, top_k=2
    )

    assert seen == {"candidate_count": 3, "top_k": 3}
    assert {item.qualified_id for item in selected} == {
        "journal::Journal-071",
        "thesis::Thesis-014",
    }


def test_strict_plan_and_legacy_adapter_preserve_explicit_entity_contract() -> None:
    strict = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="Journal-071 Thesis-038 Patent-001 interface evidence",
            original_query="Journal-071 Thesis-038 Patent-001 interface evidence",
            task_type="synthesize",
            top_k=8,
        )
    )
    engine = RAGSearchEngine.__new__(RAGSearchEngine)
    engine.source_types = ["journal", "thesis", "patent"]
    legacy = engine._legacy_plan_from_strict(strict)

    assert strict.explicit_entities == [
        "journal::Journal-071",
        "thesis::Thesis-038",
        "patent::Patent-001",
    ]
    assert strict.source_policy.mode == "balanced"
    assert legacy.explicit_entities == strict.explicit_entities
    assert legacy.source_policy.expected_sources == ["journal", "thesis", "patent"]


def test_cross_encoder_evidence_contains_qualified_document_id() -> None:
    candidate = Candidate(
        "Journal-071",
        0.8,
        "amino functionalization evidence",
        "",
        source_type="journal",
        document_title="Amino-functional SSBR",
    )

    evidence = EvidencePacker().pack([candidate])[0].to_rerank_text()

    assert "journal::Journal-071" in evidence

