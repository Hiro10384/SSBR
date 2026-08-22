from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from rag_search import RAGSearchEngine, SearchResult
from synthesis.aggregator import SampleAggregator
from utils.vector_store import get_knowledge_sources, get_vector_cache


class FakeEmbedding:
    def embed(self, _text):
        return [1.0, 0.0]

    def is_available(self):
        return True


class FakeStore:
    def __init__(self, hits):
        self.hits = hits

    def count(self):
        return len(self.hits)

    def search(self, _query_embedding, top_k=5):
        return self.hits[:top_k]


class FakeCache:
    def __init__(self, source_label, hits):
        self.source_label = source_label
        self.store = FakeStore(hits)

    def load(self):
        return True

    def get_all_summaries(self):
        return []

    def check_updates(self, _chunks):
        return [], []

    def get_stats(self):
        return {
            "total_documents": self.store.count(),
            "source_documents": self.store.count(),
            "chunk_count": self.store.count(),
            "source_label": self.source_label,
        }

    def _source_summaries(self):
        return [{
            "sample_id": "placeholder",
            "path": "placeholder",
            "content": "placeholder content long enough for retrieval",
            "source_metadata": {},
        }]


def test_source_registry_uses_separate_collections():
    sources = get_knowledge_sources()
    assert set(sources) == {"journal", "thesis", "patent"}
    assert sources["journal"].collection_name == "ssbr_journal_canonical_v1"
    assert sources["thesis"].collection_name == "ssbr_thesis_canonical_v1"
    assert sources["patent"].collection_name == "ssbr_patent_canonical_v1"
    assert sources["journal"].root_dir != sources["thesis"].root_dir
    assert sources["patent"].root_dir != sources["journal"].root_dir
    assert sources["patent"].root_dir != sources["thesis"].root_dir
    assert sources["thesis"].source_label == "学位论文库"
    assert sources["patent"].source_label == "专利数据库"


def test_unified_thesis_vector_cache_uses_canonical_source_metadata():
    cache = get_vector_cache("thesis")
    assert cache.knowledge_base == "thesis"
    assert cache.source_type == "thesis"
    assert cache.source_label == "学位论文库"
    assert cache.store.collection_name == "ssbr_thesis_canonical_v1"


def test_global_ranking_and_source_qualified_deduplication():
    engine = RAGSearchEngine(
        embedding_service=FakeEmbedding(),
        source_types=["journal", "thesis"],
        fusion_mode="global",
    )
    engine.enable_hybrid = False
    journal_meta = {
        "entity_id": "SSBR-001",
        "source_type": "journal",
        "source_label": "期刊文献",
        "source_file": "journal.md",
        "document_title": "Journal result",
    }
    thesis_meta = {
        "entity_id": "Thesis-001",
        "source_type": "thesis",
        "source_label": "学位论文",
        "source_file": "thesis.md",
        "document_title": "Thesis result",
    }
    engine._vector_caches = {
        "journal": FakeCache(
            "期刊文献",
            [("journal::SSBR-001::chunk-000", 0.72, "journal", journal_meta)],
        ),
        "thesis": FakeCache(
            "学位论文",
            [
                ("Thesis-001::p0001::c00", 0.81, "best", thesis_meta),
                ("Thesis-001::p0001::c01", 0.77, "duplicate", thesis_meta),
            ],
        ),
    }
    engine._cache_initialized = {"journal", "thesis"}
    results = engine.search("test", k=5)
    assert [result.source_type for result in results] == ["thesis", "journal"]
    assert [result.sample_id for result in results].count("Thesis-001") == 1


def test_source_balanced_fusion_reserves_each_available_source():
    engine = RAGSearchEngine(
        embedding_service=FakeEmbedding(),
        source_types=["journal", "thesis"],
        fusion_mode="source_balanced",
        per_source_k=3,
    )
    engine.enable_hybrid = False
    journal_meta_1 = {
        "entity_id": "SSBR-001",
        "source_type": "journal",
        "source_label": "期刊文献",
        "source_file": "journal-1.md",
        "document_title": "Journal result 1",
    }
    journal_meta_2 = {
        "entity_id": "SSBR-002",
        "source_type": "journal",
        "source_label": "期刊文献",
        "source_file": "journal-2.md",
        "document_title": "Journal result 2",
    }
    thesis_meta = {
        "entity_id": "Thesis-001",
        "source_type": "thesis",
        "source_label": "学位论文",
        "source_file": "thesis.md",
        "document_title": "Thesis result",
    }
    engine._vector_caches = {
        "journal": FakeCache(
            "期刊文献",
            [
                ("journal::SSBR-001::chunk-000", 0.95, "journal 1", journal_meta_1),
                ("journal::SSBR-002::chunk-000", 0.93, "journal 2", journal_meta_2),
            ],
        ),
        "thesis": FakeCache(
            "学位论文",
            [("Thesis-001::p0001::c00", 0.80, "thesis", thesis_meta)],
        ),
    }
    engine._cache_initialized = {"journal", "thesis"}

    results = engine.search("test", k=2)

    assert {result.source_type for result in results} == {"journal", "thesis"}
    assert "SSBR-002" not in [result.sample_id for result in results]


def test_cross_kb_source_floor_keeps_multiple_results_per_source():
    engine = RAGSearchEngine(
        embedding_service=FakeEmbedding(),
        source_types=["journal", "thesis"],
        fusion_mode="source_balanced",
    )
    engine.cross_kb_min_per_source = 3

    def result(source_type, sample_id, score):
        return SearchResult(
            sample_id=sample_id,
            similarity=score,
            summary_path=f"{sample_id}.md",
            relevance="high",
            source_type=source_type,
            source_label="期刊文献" if source_type == "journal" else "中文学位论文",
            ranking_score=score,
        )

    results = engine._source_balanced_results_v2(
        {
            "journal": [
                result("journal", "SSBR-001", 0.99),
                result("journal", "SSBR-002", 0.98),
                result("journal", "SSBR-003", 0.97),
                result("journal", "SSBR-004", 0.96),
            ],
            "thesis": [
                result("thesis", "Thesis-001", 0.50),
                result("thesis", "Thesis-002", 0.49),
                result("thesis", "Thesis-003", 0.48),
                result("thesis", "Thesis-004", 0.47),
            ],
        },
        k=6,
        min_per_source=3,
    )

    assert [r.source_type for r in results].count("journal") == 3
    assert [r.source_type for r in results].count("thesis") == 3
    assert all(r.metadata.get("source_floor_selected") for r in results)


def test_cache_stats_are_aggregated_across_sources():
    engine = RAGSearchEngine(
        embedding_service=FakeEmbedding(),
        source_types=["journal", "thesis"],
    )
    engine._vector_caches = {
        "journal": FakeCache("期刊文献", [("j1", 0.9, "j", {})]),
        "thesis": FakeCache(
            "学位论文",
            [
                ("t1", 0.8, "t1", {}),
                ("t2", 0.7, "t2", {}),
            ],
        ),
    }

    stats = engine.get_cache_stats()

    assert stats["total_documents"] == 3
    assert stats["source_documents"] == 3
    assert stats["sources"]["journal"]["total_documents"] == 1
    assert stats["sources"]["thesis"]["total_documents"] == 2


def test_ragas_report_rejects_empty_results():
    from evaluation.ragas_evaluator import RAGASEvaluator

    evaluator = object.__new__(RAGASEvaluator)
    evaluator.strict_ragas = True
    try:
        evaluator.generate_report([], mode="synthesis")
    except RuntimeError as exc:
        assert "拒绝生成正式报告" in str(exc)
    else:
        raise AssertionError("empty RAGAS results should not generate a report")


def test_thesis_relative_improvement_is_not_absolute_numeric_evidence():
    content = """---
title: 测试论文
author: 张三
institution: 测试大学
degree: 硕士
year: 2024
---
## 实验体系
### SYS-01：测试
- **改性/官能化路线**：硅烷改性
| 性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 |
|---|---|---|---|---|
| 拉伸强度 | A vs B | 提高37.9% | B | PDF p.42，L1，reported |
"""
    summary = SampleAggregator().extract_summary(
        "THESIS-TEST",
        content,
        source_type="thesis",
        source_label="中文学位论文",
    )
    assert summary.tensile_strength is None
    assert summary.numeric_evidence_eligible is False


def test_thesis_absolute_value_with_page_is_numeric_evidence():
    content = """---
title: 测试论文
author: 张三
institution: 测试大学
degree: 硕士
year: 2024
---
## 实验体系
### SYS-01：测试
- **改性/官能化路线**：硅烷改性
| 性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 |
|---|---|---|---|---|
| 拉伸强度 | 样品A | 23.4 MPa | 样品B | PDF p.42，L1，reported |
"""
    summary = SampleAggregator().extract_summary(
        "THESIS-TEST",
        content,
        source_type="thesis",
        source_label="中文学位论文",
    )
    assert summary.tensile_strength == "23.4 MPa"
    assert summary.numeric_evidence_eligible is True
    assert summary.evidence_pages == ["PDF p.42"]


def test_thesis_citations_are_source_aware_and_deduplicated():
    from models import SampleSummary
    from synthesis.citation_validator import CitationValidator

    sample = SampleSummary(
        sample_id="THESIS-001",
        source_type="thesis",
        source_label="中文学位论文",
        document_title="溶聚丁苯橡胶结构与性能研究",
        first_author="张三",
        functional_group="硅烷官能化",
        functionalization_degree="数据不足",
        reagent="数据不足",
        method="阴离子聚合",
        institution="某大学",
        degree="硕士",
        year="2024",
        evidence_pages=["p.12", "p.38"],
    )
    validator = CitationValidator()
    converted, citations = validator.validate_and_convert(
        "方案 1 给出路线，方案 1 提供验证。",
        [sample],
    )
    references = validator.generate_reference_list(citations)
    models = validator.extract_citations_to_models(citations)

    assert "学位论文" in converted
    assert references.count("溶聚丁苯橡胶结构与性能研究") == 1
    assert "某大学" in references
    assert "p.12" in references
    assert len(models) == 1
    assert models[0].source_type == "thesis"


def test_formula_designer_does_not_invent_default_filler():
    from synthesis.formula_designer import FormulaDesigner

    recommendation = FormulaDesigner().design_formula(
        {"拉伸强度": "高"},
        [],
    )

    assert recommendation.recommended_functional_group == "数据不足"
    assert recommendation.recommended_degree == "数据不足"
    assert recommendation.recommended_filler == "数据不足"


def test_aggregator_loads_thesis_content_from_its_own_knowledge_base():
    content = SampleAggregator().load_sample_content(
        "THESIS-0C33BC6C19C3",
        source_type="thesis",
    )

    assert "# POSS 双端基官能化 SSBR 合成研究" in content
    assert "knowledge_base: thesis" in content


if __name__ == "__main__":
    tests = [
        test_source_registry_uses_separate_collections,
        test_thesis_chunks_include_source_metadata,
        test_global_ranking_and_source_qualified_deduplication,
        test_source_balanced_fusion_reserves_each_available_source,
        test_cache_stats_are_aggregated_across_sources,
        test_ragas_report_rejects_empty_results,
        test_thesis_relative_improvement_is_not_absolute_numeric_evidence,
        test_thesis_absolute_value_with_page_is_numeric_evidence,
        test_thesis_citations_are_source_aware_and_deduplicated,
        test_formula_designer_does_not_invent_default_filler,
        test_aggregator_loads_thesis_content_from_its_own_knowledge_base,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
