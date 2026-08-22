from __future__ import annotations

from types import SimpleNamespace

from scripts.models import RankedResult
from scripts.qa_engine import QAEngine
from scripts.utils.derived_index import DerivedSearchHit


def _engine(locale: str = "en") -> QAEngine:
    engine = object.__new__(QAEngine)
    engine.config = SimpleNamespace(locale=locale)
    return engine


def _result() -> RankedResult:
    return RankedResult(
        sample_id="Journal-008",
        original_rank=2,
        rerank_score=0.87,
        final_rank=1,
        similarity=0.81,
        quality_score=0.95,
        content="# Accepted summary\nPrimary summary content.",
        source_type="journal",
        source_label="Journal literature",
        document_title="Canonical title",
        summary_path="journal/Journal-008/summary_en.md",
        metadata={"generation_context": "localized_canonical_summary"},
        chunk_id="chunk-8",
        section_heading="Results",
        evidence_view="Primary evidence view.",
        final_score=0.91,
        final_score_components={"rerank": 0.87},
        diagnostics={"primary": "unchanged"},
    )


def test_derived_enrichment_preserves_primary_rank_and_identity(
    monkeypatch,
) -> None:
    result = _result()
    hit = DerivedSearchHit(
        visible_id="Journal-008",
        library="journal",
        domain="nmr",
        locale="en",
        section="Structured results",
        content="The 1H NMR signal at 3.562 ppm disappeared after silica addition.",
        relative_path="journal/Journal-008/nmr_en.md",
        source_pages=(6,),
        evidence_hashes=("a" * 64,),
        score=2.0,
    )

    monkeypatch.setattr(
        "scripts.qa_engine.resolve_active_batch_root",
        lambda require_exists=True: "C:/canonical-batch",
    )
    monkeypatch.setattr(
        "scripts.qa_engine.resolve_active_derived_generation",
        lambda _root: ("derived-generation-1", "C:/derived-generation-1"),
    )

    class FakeIndex:
        def __init__(self, _root):
            pass

        def search(self, *_args, **_kwargs):
            return [hit]

    monkeypatch.setattr("scripts.qa_engine.DerivedIndex", FakeIndex)
    enriched = _engine("en")._generation_results_from_derived_index(
        [result],
        "What does the NMR evidence show?",
    )

    assert len(enriched) == 1
    value = enriched[0]
    assert value.sample_id == result.sample_id
    assert value.source_type == result.source_type
    assert value.document_title == result.document_title
    assert value.summary_path == result.summary_path
    assert value.original_rank == result.original_rank
    assert value.final_rank == result.final_rank
    assert value.rerank_score == result.rerank_score
    assert value.similarity == result.similarity
    assert value.final_score == result.final_score
    assert value.final_score_components == result.final_score_components
    assert "Primary summary content." in value.content
    assert "3.562 ppm" in value.content
    assert value.metadata["derived_generation_id"] == "derived-generation-1"
    assert value.metadata["derived_domains"] == ["nmr"]
    assert value.metadata["derived_evidence"][0]["source_pages"] == [6]
    assert value.diagnostics["primary"] == "unchanged"
    assert value.diagnostics["derived_index"]["hit_count"] == 1


def test_missing_derived_generation_is_exact_fail_open(monkeypatch) -> None:
    result = _result()
    values = [result]
    monkeypatch.setattr(
        "scripts.qa_engine.resolve_active_batch_root",
        lambda require_exists=True: "C:/canonical-batch",
    )
    monkeypatch.setattr(
        "scripts.qa_engine.resolve_active_derived_generation",
        lambda _root: None,
    )

    output = _engine("en")._generation_results_from_derived_index(
        values,
        "NMR evidence",
    )

    assert output is values
    assert output[0] is result


def test_strict_prompt_includes_validated_derived_context(monkeypatch) -> None:
    engine = _engine("en")
    result = _result()
    result.metadata["derived_evidence_blocks"] = [
        "### NMR — Results\nValidated NMR evidence."
    ]
    workflow = SimpleNamespace(
        ranked_results=[result],
        sufficiency=SimpleNamespace(
            status="sufficient",
            missing_requirements=[],
            blocked_claim_types=[],
        ),
        answer_context=SimpleNamespace(
            structured_evidence_summary="Primary fused evidence."
        ),
    )
    monkeypatch.setattr(
        engine,
        "_output_language_instruction",
        lambda: "Answer in English.",
    )

    prompt = engine._with_rag_v2_prompt_context("Question", workflow)

    assert "Primary fused evidence." in prompt
    assert "Validated NMR evidence." in prompt
    assert "validated package-local derived characterization evidence" in prompt

