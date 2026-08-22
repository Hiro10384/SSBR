# RAG Retrieval Evaluation Report

**Generated At**: 2026-06-28 12:34:38  
**Evaluation Parameter**: Top-K = 5  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@5** | 100.0% (12/12) | Share of queries whose Top-5 results include at least one relevant sample |
| **Avg Precision@5** | 36.7% | Average share of relevant or acceptable samples in Top-5 results |
| **MRR** | 0.903 | Mean Reciprocal Rank of the first relevant result |
| **Expected Sample Recall@5** | 95.8% | Average share of expected relevant samples retrieved |
| **MAP@5** | 0.868 | Mean average precision over expected relevant samples |
| **nDCG@5** | 0.904 | Ranking quality for expected relevant samples |
| **Source Coverage@5** | 100.0% | Required journal/thesis source coverage |

---

## 2. Metrics By Category

| Category | Query Count | Hit Rate | Avg Precision |
|------|--------|----------|---------------|
| amino_functionalization | 1 | 100.0% | 40.0% |
| comparison | 1 | 100.0% | 60.0% |
| dispersion | 1 | 100.0% | 60.0% |
| epoxy_functionalization | 1 | 100.0% | 20.0% |
| evidence_validity | 1 | 100.0% | 20.0% |
| filler_modification | 1 | 100.0% | 20.0% |
| functionalization_degree | 1 | 100.0% | 60.0% |
| sustainable_formulation | 1 | 100.0% | 20.0% |
| thesis_functionalized_ssbr | 1 | 100.0% | 20.0% |
| thesis_reactive_mixing | 1 | 100.0% | 60.0% |
| thesis_sustainable_filler | 1 | 100.0% | 20.0% |
| thesis_tire_performance | 1 | 100.0% | 40.0% |

---

## 3. Detailed Results

### Q001: How can functionalization improve silica dispersion in SSBR compounds?

- **Category**: dispersion
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 60.0%
- **Expected Sample Recall@5**: 50.0%
- **AP@5 / nDCG@5**: 0.417 / 0.586
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-062, SSBR-018, SSBR-005, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-048, SSBR-021, SSBR-001, SSBR-023
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 127, 'chroma_thesis_search': 143, 'chroma_total_search': 1947, 'lexical_search': 58, 'source_fusion': 0, 'search_total': 2020}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=73, lexical=75, fused=85

### Q002: What trade-off is observed as MPTES functionalization increases in the SSBR-003 to SSBR-005 series?

- **Category**: functionalization_degree
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 60.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-003, SSBR-005, SSBR-004
- **Retrieved Results**: SSBR-003, SSBR-004, SSBR-005, SSBR-084, SSBR-025
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 7, 'chroma_literature_search': 134, 'chroma_thesis_search': 130, 'chroma_total_search': 273, 'lexical_search': 98, 'source_fusion': 0, 'search_total': 386}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=78, lexical=69, fused=85

### Q003: Compare carboxyl and high-level alkoxysilane functionalization for silica-filled SSBR.

- **Category**: comparison
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@5**: 60.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 0.583 / 0.693
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-002, SSBR-005
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-002, SSBR-018, SSBR-048
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 15, 'embedding_query': 2, 'chroma_literature_search': 95, 'chroma_thesis_search': 162, 'chroma_total_search': 271, 'lexical_search': 92, 'source_fusion': 0, 'search_total': 386}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=74, lexical=71, fused=81

### Q004: Compare chain-end and in-chain amino functionalization for silica-filled SSBR.

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 40.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-018, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-021, SSBR-003, SSBR-001, SSBR-061
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 4, 'chroma_literature_search': 94, 'chroma_thesis_search': 124, 'chroma_total_search': 227, 'lexical_search': 62, 'source_fusion': 0, 'search_total': 301}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=75, lexical=72, fused=82

### Q005: What tire-performance values are reported for epoxy-functionalized SSBR-062?

- **Category**: epoxy_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-062, SSBR-114, SSBR-088, SSBR-106, SSBR-040
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 7, 'embedding_query': 8, 'chroma_literature_search': 149, 'chroma_thesis_search': 163, 'chroma_total_search': 323, 'lexical_search': 80, 'source_fusion': 1, 'search_total': 425}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=73, lexical=59, fused=84

### Q006: What bio-based modification and filler are studied in SSBR-026?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-025, SSBR-084, SSBR-047, SSBR-017
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 4, 'chroma_literature_search': 204, 'chroma_thesis_search': 234, 'chroma_total_search': 451, 'lexical_search': 212, 'source_fusion': 5, 'search_total': 680}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=78, lexical=66, fused=82

### Q007: What modifier is used for nanosilica in SSBR-043?

- **Category**: filler_modification
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-043, SSBR-031, SSBR-002, SSBR-042, SSBR-107
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 3, 'embedding_query': 27, 'chroma_literature_search': 156, 'chroma_thesis_search': 198, 'chroma_total_search': 370, 'lexical_search': 101, 'source_fusion': 1, 'search_total': 507}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=76, lexical=75, fused=84

### Q008: Why is SSBR-100 marked as rejected?

- **Category**: evidence_validity
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-100
- **Retrieved Results**: SSBR-100, SSBR-101, SSBR-108, SSBR-104, SSBR-107
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 15, 'embedding_query': 3, 'chroma_literature_search': 124, 'chroma_thesis_search': 131, 'chroma_total_search': 271, 'lexical_search': 63, 'source_fusion': 0, 'search_total': 357}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=87, lexical=72, fused=87

### Q009: What does the Chigusa Yamada thesis report about functionalized S-SBR with silica?

- **Category**: thesis_functionalized_ssbr
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-4E18519220FC
- **Retrieved Results**: THESIS-4E18519220FC, THESIS-9F45A8016D26, THESIS-201642CB237B, THESIS-D3542CB6ACCD, THESIS-DCA143CB08BC
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 121, 'chroma_thesis_search': 104, 'chroma_total_search': 238, 'lexical_search': 46, 'source_fusion': 0, 'search_total': 292}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=77, lexical=69, fused=86

### Q010: What reactive mixing conditions are reported in the Reuvekamp thesis for silica/TESPT/S-SBR/BR compounds?

- **Category**: thesis_reactive_mixing
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 60.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-201642CB237B
- **Retrieved Results**: THESIS-201642CB237B, THESIS-DCA143CB08BC, THESIS-10598DF05486, THESIS-D3542CB6ACCD, THESIS-4E18519220FC
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 101, 'chroma_thesis_search': 87, 'chroma_total_search': 200, 'lexical_search': 58, 'source_fusion': 0, 'search_total': 267}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=74, lexical=51, fused=80

### Q011: Which thesis evidence discusses silica-filled tire tread compounds and the balance of wet grip and rolling resistance?

- **Category**: thesis_tire_performance
- **Hit**: ✅ (first relevant rank: 3)
- **Precision@5**: 40.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 0.417 / 0.571
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-B2C2C4A1A05A, THESIS-FDB583170EF8
- **Retrieved Results**: THESIS-9F45A8016D26, THESIS-5F2974759C9C, THESIS-FDB583170EF8, THESIS-B2C2C4A1A05A, THESIS-1F7BC2E16FAE
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 116, 'chroma_thesis_search': 98, 'chroma_total_search': 223, 'lexical_search': 58, 'source_fusion': 0, 'search_total': 291}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=70, lexical=68, fused=76

### Q012: What sustainable reinforcing filler is studied with SSBR/BR in the Priyanka Sekar thesis?

- **Category**: thesis_sustainable_filler
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-AB1AB6BCDE52
- **Retrieved Results**: THESIS-AB1AB6BCDE52, THESIS-5F2974759C9C, THESIS-201642CB237B, THESIS-4E18519220FC, THESIS-49E10D0F6433
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 95, 'chroma_thesis_search': 84, 'chroma_total_search': 189, 'lexical_search': 90, 'source_fusion': 0, 'search_total': 286}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=78, lexical=53, fused=81

---

## 4. Evaluation Method

### 4.1 Metric Definitions

- **Hit Rate@K**: Whether the system returns at least one relevant sample in Top-K results.
- **Precision@K**: Share of relevant or acceptable samples in Top-K results.
- **MRR (Mean Reciprocal Rank)**: How early the first relevant sample appears.
- **Expected Sample Recall@K**: Share of expected relevant samples retrieved in Top-K.
- **MAP/nDCG@K**: Ranking-sensitive quality metrics over expected relevant samples.
- **Source Coverage@K**: Whether required journal/thesis source classes appear in Top-K.

### 4.2 Labels

- **relevant**: Directly relevant samples; at least one is required for a hit.
- **acceptable**: Related samples that improve Precision but do not affect Hit.

### 4.3 Limitations

- The test set is intentionally compact and is best used as a regression check.
- Labels include expert judgment and may be refined as the corpus evolves.
- Retrieval difficulty is constrained by the current local knowledge-base size.

---

*Generated automatically by `scripts/evaluate_rag.py` for the SSBR English project.*
