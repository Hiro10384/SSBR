from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from models import Candidate
from reranker import Reranker, RerankScoreCache
from utils.embedding import EmbeddingService
from utils.evidence_packer import EvidencePacker, validate_answer_against_packets
from utils.lexical_index import LexicalIndex
from utils.query_expansion import detect_query_intent, expand_query


def test_domain_query_expansion_keeps_original_and_adds_ssbr_terms():
    expanded = expand_query("DPHL 星形 SSBR 如何降低滚阻并提高湿抓")
    assert "DPHL" in expanded
    assert "1,1-二苯基己基锂" in expanded
    assert "低滚动阻力" in expanded
    assert "抗湿滑" in expanded


def test_query_intent_detects_cross_kb_comparison():
    intent = detect_query_intent("综合期刊和学位论文，比较 BEP 与环氧化 SSBR")
    assert intent.name == "cross_kb"
    assert intent.is_cross_kb is True
    assert set(intent.expected_sources) == {
        "journal",
        "thesis",
        "patent",
    }


def test_lexical_index_finds_expanded_domain_terms(tmp_path):
    index = LexicalIndex(tmp_path / "lexical.sqlite")
    chunks = [
        {
            "id": "thesis::THESIS-65508BF7C110::chunk-000",
            "sample_id": "THESIS-65508BF7C110",
            "path": "thesis.md",
            "content": "1,1-二苯基己基锂 DPHL 引发星形 SSBR，0℃tanδ高且60℃tanδ低。",
            "hash": "a",
            "metadata": {
                "source_type": "thesis",
                "source_label": "中文学位论文",
                "source_file": "thesis.md",
                "entity_id": "THESIS-65508BF7C110",
                "document_title": "1,1-二苯基己基锂引发合成星形溶聚丁苯橡胶的研究",
                "section_heading": "跨体系结论",
            },
        }
    ]
    index.rebuild_source("thesis", chunks)
    hits = index.search("DPHL 如何兼顾高湿抓和低滚阻", "thesis", top_k=5)
    assert hits
    assert hits[0][0].startswith("thesis::THESIS-65508BF7C110")


def test_evidence_packer_marks_thesis_without_page_as_qualitative():
    candidate = Candidate(
        sample_id="THESIS-X",
        similarity=0.9,
        content="拉伸强度提高 37.9%，但没有明确 PDF 页码。",
        summary_path="",
        source_type="thesis",
        source_label="中文学位论文",
        document_title="测试论文",
        metadata={"hit_chunk": "拉伸强度提高 37.9%，但没有明确 PDF 页码。"},
    )
    packet = EvidencePacker().pack([candidate])[0]
    assert packet.numeric_evidence_eligible is False


def test_evidence_validator_flags_unsupported_numbers():
    candidate = Candidate(
        sample_id="SSBR-021",
        similarity=0.9,
        content="拉伸强度 22.1 MPa，tanδ@60°C = 0.08。",
        summary_path="",
        source_type="journal",
        source_label="期刊文献",
        document_title="测试期刊",
        metadata={"hit_chunk": "拉伸强度 22.1 MPa，tanδ@60°C = 0.08。"},
    )
    packet = EvidencePacker().pack([candidate])[0]
    assert validate_answer_against_packets("拉伸强度为 22.1 MPa。", [packet])["valid"]
    assert not validate_answer_against_packets("拉伸强度为 99.9 MPa。", [packet])["valid"]


def test_evidence_validator_ignores_tan_delta_temperature_labels():
    candidate = Candidate(
        sample_id="SSBR-021",
        similarity=0.9,
        content="tanδ@0℃ 为 0.42，tanδ@60℃ 为 0.08，拉伸强度 22.1 MPa。",
        summary_path="",
        source_type="journal",
        source_label="期刊文献",
        document_title="测试期刊",
        metadata={"hit_chunk": "tanδ@0℃ 为 0.42，tanδ@60℃ 为 0.08，拉伸强度 22.1 MPa。"},
    )
    packet = EvidencePacker().pack([candidate])[0]
    validation = validate_answer_against_packets("tanδ@60℃ 为 0.08。", [packet])
    assert validation["valid"]
    assert "60℃" not in validation["unsupported_numbers"]


def test_evidence_validator_ignores_doi_numbers():
    candidate = Candidate(
        sample_id="SSBR-001",
        similarity=0.9,
        content="DOI: 10.1002/example，拉伸强度 14.2 MPa。",
        summary_path="",
        source_type="journal",
        source_label="期刊文献",
        document_title="测试期刊",
        metadata={"hit_chunk": "DOI: 10.1002/example，拉伸强度 14.2 MPa。"},
    )
    packet = EvidencePacker().pack([candidate])[0]
    validation = validate_answer_against_packets("参考 DOI: 10.1002/example。", [packet])
    assert validation["valid"]
    assert "10.1002" not in validation["unsupported_numbers"]


def test_sqlite_rerank_score_cache_bulk_roundtrip(tmp_path):
    cache = RerankScoreCache(tmp_path / "rerank.sqlite", enabled=True)
    candidate = Candidate(
        sample_id="SSBR-021",
        similarity=0.9,
        content="白炭黑分散改善，tanδ@60℃ 下降。",
        summary_path="",
        chunk_id="journal::SSBR-021::chunk-003",
    )
    key = cache.key_for("如何降低滚阻", candidate, "BAAI/bge-reranker-base", candidate.content, "golden_set_v1")

    assert cache.get_many([key]) == {}
    cache.put_many({key: 2.75})

    assert cache.get_many([key]) == {key: 2.75}
    assert cache.last_hits == 1
    assert cache.last_misses == 0


def test_rerank_cache_key_is_chunk_and_evidence_aware(tmp_path):
    cache = RerankScoreCache(tmp_path / "rerank.sqlite", enabled=True)
    first = Candidate(
        sample_id="SSBR-021",
        similarity=0.9,
        content="片段 A",
        summary_path="",
        chunk_id="journal::SSBR-021::chunk-001",
    )
    second = Candidate(
        sample_id="SSBR-021",
        similarity=0.9,
        content="片段 B",
        summary_path="",
        chunk_id="journal::SSBR-021::chunk-002",
    )

    key_a = cache.key_for("白炭黑分散", first, "model", first.content, "v1")
    key_b = cache.key_for("白炭黑分散", second, "model", second.content, "v1")

    assert key_a != key_b


def test_reranker_compacts_long_evidence_without_loading_model(monkeypatch):
    monkeypatch.setenv("RERANK_MAX_DOCUMENT_CHARS", "1200")
    reranker = Reranker(lazy_load=True)
    content = "\n\n".join([
        "## 检索命中片段\n白炭黑 分散 滚阻 " + ("关键证据 " * 120),
        "## 低相关章节\n" + ("背景材料 " * 1000),
        "## 核心性能\n" + ("tanδ@60℃ 下降 " * 120),
    ])
    candidate = Candidate(
        sample_id="SSBR-LONG",
        similarity=0.8,
        content=content,
        summary_path="",
        metadata={"hit_chunk": "白炭黑 分散 滚阻"},
        evidence_view=content,
    )

    evidence_text = reranker._candidate_evidence_text(candidate)

    assert len(evidence_text) <= reranker.max_document_chars
    assert "检索命中片段" in evidence_text or "核心性能" in evidence_text


def test_embedding_service_accepts_rag_query_cache_alias(monkeypatch, tmp_path):
    cache_path = tmp_path / "query_embeddings.json"
    monkeypatch.setenv("RAG_QUERY_EMBEDDING_CACHE", "false")
    monkeypatch.setenv("RAG_QUERY_EMBEDDING_CACHE_PATH", str(cache_path))

    service = EmbeddingService(backend="local")

    assert service.enable_query_cache is False
    assert service.query_cache_path == cache_path


def test_local_hashing_embeddings_are_deterministic_and_normalized(monkeypatch):
    monkeypatch.setenv("RAG_QUERY_EMBEDDING_CACHE", "false")
    service = EmbeddingService(backend="local_hashing")

    first = service.embed_batch(["SSBR silica 橡胶", "solution polymerized rubber"])
    second = service.embed_batch(["SSBR silica 橡胶", "solution polymerized rubber"])

    assert first == second
    assert len(first) == 2
    assert len(first[0]) == 1024
    assert abs(sum(value * value for value in first[0]) - 1.0) < 1e-6
    assert service.embedding_signature() == (
        "local_hashing|ssbr-hashing-char-word-v1|"
    )


def test_active_canonical_index_overrides_incompatible_environment(monkeypatch):
    import utils.embedding as embedding_module

    monkeypatch.setenv("EMBEDDING_BACKEND", "dashscope")
    monkeypatch.setattr(
        embedding_module,
        "_active_canonical_embedding_config",
        lambda: {
            "backend": "local_hashing",
            "model": "ssbr-hashing-char-word-v1",
        },
    )

    service = embedding_module.EmbeddingService()

    assert service.backend == "local_hashing"
    assert service.model == "ssbr-hashing-char-word-v1"
