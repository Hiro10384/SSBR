from scripts.models import ConfidenceLevel, SampleSummary, SynthesizedAnswer


def _summary(source_type: str, sample_id: str, doi: str = "") -> SampleSummary:
    return SampleSummary(
        sample_id=sample_id,
        functional_group="amino",
        functionalization_degree="reported",
        reagent="reported",
        method="reported",
        source_type=source_type,
        document_title=sample_id,
        doi=doi,
    )


def test_unique_literature_count_uses_canonical_document_identity_without_doi() -> None:
    answer = SynthesizedAnswer(
        answer_text="Grounded synthesis.",
        answer_type=None,
        confidence=ConfidenceLevel.HIGH,
        query="Compare three documents",
        generation_time_ms=1,
        model_used="deepseek-v4-flash-0731",
        synthesis_mode=None,
        source_samples=[
            _summary("journal", "Journal-071"),
            _summary("journal", "Journal-071"),
            _summary("thesis", "Thesis-038"),
            _summary("patent", "Patent-001"),
        ],
        literature_citations=[],
    )

    assert answer.get_unique_literature_count() == 3
