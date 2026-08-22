from scripts.synthesis.aggregator import SampleAggregator


def test_aggregator_accepts_source_aware_contract(tmp_path) -> None:
    summary_path = tmp_path / "summary.md"
    summary_path.write_text("---\ntitle: Test evidence\n---\n# Evidence", encoding="utf-8")
    aggregator = SampleAggregator()

    content = aggregator.load_sample_content(
        "Journal-999", summary_path=str(summary_path), source_type="journal"
    )
    summary = aggregator.extract_summary(
        "Journal-999",
        content,
        source_type="journal",
        source_label="Journal Literature",
        document_title="Test evidence",
        summary_path=str(summary_path),
        metadata={"author": "A. Author"},
    )

    assert summary.qualified_id == "journal::Journal-999"
    assert summary.document_title == "Test evidence"
    assert summary.summary_path == str(summary_path)
