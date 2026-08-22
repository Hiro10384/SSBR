from scripts.models import Candidate
from scripts.reranker import Reranker


def test_reranker_preserves_non_journal_source_provenance(monkeypatch) -> None:
    candidate = Candidate(
        sample_id="Thesis-038",
        similarity=0.9,
        content="Siloxane-additive evidence.",
        summary_path="thesis/Thesis-038/summary_en.md",
        source_type="thesis",
        source_label="Thesis Database",
        document_title="Siloxane thesis",
        chunk_id="thesis::Thesis-038::chunk-001",
    )
    reranker = Reranker(lazy_load=True)
    model = type("M", (), {"predict": lambda *_a, **_k: [0.8]})()
    monkeypatch.setattr(reranker, "_load_model", lambda: setattr(reranker, "_model", model))

    result = reranker.rerank("siloxane mechanism", [candidate], top_k=1)[0]

    assert result.source_type == "thesis"
    assert result.source_label == "Thesis Database"
    assert result.document_title == "Siloxane thesis"
