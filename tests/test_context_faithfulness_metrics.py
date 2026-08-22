from __future__ import annotations

from scripts.evaluation.ragas_evaluator import RAGASEvaluator, contexts_from_evidence_packets


def test_ragas_contexts_keep_source_and_facts_without_internal_dimensions() -> None:
    contexts = contexts_from_evidence_packets([
        {
            "evidence_id": "ev-journal",
            "document_title": "Journal-029",
            "evidence_text": "BEP reacts with silica without ethanol release.",
            "metadata": {"question_evidence_dimensions": ["mechanism", "benefits"]},
        }
    ])

    assert contexts[0].startswith("Source: Journal-029")
    assert "BEP reacts with silica without ethanol release." in contexts[0]
    assert "Question-relevant evidence dimensions" not in contexts[0]
    assert "Exact evidence:" not in contexts[0]


def test_metrics_honor_claim_grounding_and_condition_recommendations() -> None:
    evaluator = object.__new__(RAGASEvaluator)

    assert evaluator._evaluate_citation_accuracy(
        {
            "answer": "A rendered title happens to contain SSBR-999.",
            "contexts": ["Real selected evidence."],
            "post_generation_validation": {
                "claim_grounding": {
                    "valid": True,
                    "claim_count": 1,
                    "cited_claim_count": 1,
                    "invalid_citations": [],
                    "numeric_validation": {"valid": True, "unsupported_numbers": []},
                }
            },
        }
    ) == 1.0
    assert evaluator._evaluate_recommendation(
        {"question": "How does the amino group improve dispersion?", "answer": "Mechanistic answer."}
    ) is None
    assert evaluator._evaluate_recommendation(
        {
            "question": "What end-capping conditions and efficiency are recommended?",
            "answer": "Use POSS/Li = 1.1 at 60 °C for 50 min; efficiency is 75.3%.",
        }
    ) == 1.0
