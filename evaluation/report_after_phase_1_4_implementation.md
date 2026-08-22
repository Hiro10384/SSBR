# RAG Retrieval Evaluation Report

**Generated At**: 2026-06-27 22:19:44  
**Evaluation Parameter**: Top-K = 5  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@5** | 100.0% (12/12) | Share of queries whose Top-5 results include at least one relevant sample |
| **Avg Precision@5** | 40.0% | Average share of relevant or acceptable samples in Top-5 results |
| **MRR** | 0.917 | Mean Reciprocal Rank of the first relevant result |
| **Expected Sample Recall@5** | 93.8% | Average share of expected relevant samples retrieved |
| **MAP@5** | 0.850 | Mean average precision over expected relevant samples |
| **nDCG@5** | 0.889 | Ranking quality for expected relevant samples |
| **Source Coverage@5** | 100.0% | Required journal/thesis source coverage |

---

## 2. Metrics By Category

| Category | Query Count | Hit Rate | Avg Precision |
|------|--------|----------|---------------|
| amino_functionalization | 1 | 100.0% | 40.0% |
| comparison | 1 | 100.0% | 80.0% |
| dispersion | 1 | 100.0% | 60.0% |
| epoxy_functionalization | 1 | 100.0% | 20.0% |
| evidence_validity | 1 | 100.0% | 20.0% |
| filler_modification | 1 | 100.0% | 20.0% |
| functionalization_degree | 1 | 100.0% | 80.0% |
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
- **Expected Sample Recall@5**: 25.0%
- **AP@5 / nDCG@5**: 0.250 / 0.390
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-021, SSBR-018, SSBR-062, SSBR-005
- **Retrieved Results**: SSBR-018, SSBR-048, SSBR-023, SSBR-003, SSBR-001
- **Stage Timings (ms)**: {'query_preprocess': 5, 'sample_content_load': 107, 'embedding_query': 3, 'chroma_literature_search': 211, 'chroma_thesis_search': 101, 'chroma_total_search': 5746, 'lexical_search': 86, 'source_fusion': 0, 'search_total': 5961}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=73, lexical=80, fused=85

### Q002: What trade-off is observed as MPTES functionalization increases in the SSBR-003 to SSBR-005 series?

- **Category**: functionalization_degree
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 80.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-005, SSBR-003, SSBR-004
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-004, SSBR-001, SSBR-002
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 101, 'embedding_query': 12, 'chroma_literature_search': 156, 'chroma_thesis_search': 124, 'chroma_total_search': 303, 'lexical_search': 138, 'source_fusion': 0, 'search_total': 638}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=78, lexical=69, fused=85

### Q003: Compare carboxyl and high-level alkoxysilane functionalization for silica-filled SSBR.

- **Category**: comparison
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@5**: 80.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 0.450 / 0.624
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-005, SSBR-002
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-030, SSBR-004, SSBR-002
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 91, 'embedding_query': 3, 'chroma_literature_search': 105, 'chroma_thesis_search': 128, 'chroma_total_search': 243, 'lexical_search': 125, 'source_fusion': 0, 'search_total': 609}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=74, lexical=67, fused=78

### Q004: Compare chain-end and in-chain amino functionalization for silica-filled SSBR.

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 40.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-021, SSBR-018
- **Retrieved Results**: SSBR-018, SSBR-021, SSBR-061, SSBR-048, SSBR-001
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 177, 'embedding_query': 2, 'chroma_literature_search': 121, 'chroma_thesis_search': 135, 'chroma_total_search': 267, 'lexical_search': 139, 'source_fusion': 0, 'search_total': 643}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=75, lexical=68, fused=82

### Q005: What tire-performance values are reported for epoxy-functionalized SSBR-062?

- **Category**: epoxy_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-062, SSBR-116, SSBR-099, SSBR-115, SSBR-106
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 71, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 114, 'chroma_total_search': 234, 'lexical_search': 96, 'source_fusion': 6, 'search_total': 442}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=73, lexical=59, fused=84

### Q006: What bio-based modification and filler are studied in SSBR-026?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-025, SSBR-084, SSBR-017, SSBR-047
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 92, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 96, 'chroma_total_search': 216, 'lexical_search': 67, 'source_fusion': 1, 'search_total': 399}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=78, lexical=66, fused=82

### Q007: What modifier is used for nanosilica in SSBR-043?

- **Category**: filler_modification
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-043, SSBR-031, SSBR-002, SSBR-025, SSBR-024
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 62, 'embedding_query': 24, 'chroma_literature_search': 119, 'chroma_thesis_search': 99, 'chroma_total_search': 244, 'lexical_search': 112, 'source_fusion': 0, 'search_total': 448}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=76, lexical=76, fused=84

### Q008: Why is SSBR-100 marked as rejected?

- **Category**: evidence_validity
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: SSBR-100
- **Retrieved Results**: SSBR-100, SSBR-101, SSBR-104, SSBR-108, SSBR-017
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 63, 'embedding_query': 24, 'chroma_literature_search': 172, 'chroma_thesis_search': 119, 'chroma_total_search': 299, 'lexical_search': 106, 'source_fusion': 0, 'search_total': 498}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=87, lexical=71, fused=87

### Q009: What does the Chigusa Yamada thesis report about functionalized S-SBR with silica?

- **Category**: thesis_functionalized_ssbr
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-4E18519220FC
- **Retrieved Results**: THESIS-4E18519220FC, THESIS-9F45A8016D26, THESIS-201642CB237B, THESIS-D3542CB6ACCD, THESIS-DCA143CB08BC
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 121, 'embedding_query': 34, 'chroma_literature_search': 160, 'chroma_thesis_search': 152, 'chroma_total_search': 321, 'lexical_search': 128, 'source_fusion': 0, 'search_total': 611}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=77, lexical=63, fused=82

### Q010: What reactive mixing conditions are reported in the Reuvekamp thesis for silica/TESPT/S-SBR/BR compounds?

- **Category**: thesis_reactive_mixing
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 60.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-201642CB237B
- **Retrieved Results**: THESIS-201642CB237B, THESIS-DCA143CB08BC, THESIS-10598DF05486, THESIS-D3542CB6ACCD, THESIS-C9C1C2CB9272
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 159, 'embedding_query': 63, 'chroma_literature_search': 126, 'chroma_thesis_search': 146, 'chroma_total_search': 280, 'lexical_search': 181, 'source_fusion': 0, 'search_total': 692}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=74, lexical=43, fused=79

### Q011: Which thesis evidence discusses silica-filled tire tread compounds and the balance of wet grip and rolling resistance?

- **Category**: thesis_tire_performance
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@5**: 40.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 0.500 / 0.651
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-B2C2C4A1A05A, THESIS-FDB583170EF8
- **Retrieved Results**: THESIS-9F45A8016D26, THESIS-FDB583170EF8, THESIS-5F2974759C9C, THESIS-B2C2C4A1A05A, THESIS-50759ED70987
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 94, 'embedding_query': 10, 'chroma_literature_search': 193, 'chroma_thesis_search': 130, 'chroma_total_search': 333, 'lexical_search': 103, 'source_fusion': 0, 'search_total': 544}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=70, lexical=67, fused=75

### Q012: What sustainable reinforcing filler is studied with SSBR/BR in the Priyanka Sekar thesis?

- **Category**: thesis_sustainable_filler
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Expected Sample Recall@5**: 100.0%
- **AP@5 / nDCG@5**: 1.000 / 1.000
- **Source Coverage@5**: 100.0%
- **Labeled Relevant**: THESIS-AB1AB6BCDE52
- **Retrieved Results**: THESIS-AB1AB6BCDE52, THESIS-5F2974759C9C, THESIS-201642CB237B, THESIS-4E18519220FC, THESIS-49E10D0F6433
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 123, 'embedding_query': 32, 'chroma_literature_search': 148, 'chroma_thesis_search': 104, 'chroma_total_search': 264, 'lexical_search': 130, 'source_fusion': 0, 'search_total': 554}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=78, lexical=50, fused=80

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
