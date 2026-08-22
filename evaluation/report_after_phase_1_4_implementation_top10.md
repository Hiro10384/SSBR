# RAG Retrieval Evaluation Report

**Generated At**: 2026-06-27 22:19:45  
**Evaluation Parameter**: Top-K = 10  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@10** | 100.0% (12/12) | Share of queries whose Top-10 results include at least one relevant sample |
| **Avg Precision@10** | 21.7% | Average share of relevant or acceptable samples in Top-10 results |
| **MRR** | 0.917 | Mean Reciprocal Rank of the first relevant result |
| **Expected Sample Recall@10** | 97.9% | Average share of expected relevant samples retrieved |
| **MAP@10** | 0.864 | Mean average precision over expected relevant samples |
| **nDCG@10** | 0.910 | Ranking quality for expected relevant samples |
| **Source Coverage@10** | 100.0% | Required journal/thesis source coverage |

---

## 2. Metrics By Category

| Category | Query Count | Hit Rate | Avg Precision |
|------|--------|----------|---------------|
| amino_functionalization | 1 | 100.0% | 20.0% |
| comparison | 1 | 100.0% | 40.0% |
| dispersion | 1 | 100.0% | 50.0% |
| epoxy_functionalization | 1 | 100.0% | 10.0% |
| evidence_validity | 1 | 100.0% | 10.0% |
| filler_modification | 1 | 100.0% | 10.0% |
| functionalization_degree | 1 | 100.0% | 40.0% |
| sustainable_formulation | 1 | 100.0% | 10.0% |
| thesis_functionalized_ssbr | 1 | 100.0% | 10.0% |
| thesis_reactive_mixing | 1 | 100.0% | 30.0% |
| thesis_sustainable_filler | 1 | 100.0% | 10.0% |
| thesis_tire_performance | 1 | 100.0% | 20.0% |

---

## 3. Detailed Results

### Q001: How can functionalization improve silica dispersion in SSBR compounds?

- **Category**: dispersion
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 50.0%
- **Expected Sample Recall@10**: 75.0%
- **AP@10 / nDCG@10**: 0.417 / 0.647
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-005, SSBR-018, SSBR-062, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-048, SSBR-023, SSBR-003, SSBR-001, SSBR-021, SSBR-071, SSBR-047, SSBR-005, SSBR-114
- **Stage Timings (ms)**: {'query_preprocess': 22, 'sample_content_load': 95, 'embedding_query': 7, 'chroma_literature_search': 162, 'chroma_thesis_search': 164, 'chroma_total_search': 5541, 'lexical_search': 166, 'source_fusion': 0, 'search_total': 5842}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=77, lexical=86, fused=87

### Q002: What trade-off is observed as MPTES functionalization increases in the SSBR-003 to SSBR-005 series?

- **Category**: functionalization_degree
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 40.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-005, SSBR-003, SSBR-004
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-004, SSBR-001, SSBR-002, SSBR-084, SSBR-025, SSBR-018, SSBR-114, SSBR-024
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 67, 'embedding_query': 18, 'chroma_literature_search': 144, 'chroma_thesis_search': 170, 'chroma_total_search': 325, 'lexical_search': 99, 'source_fusion': 3, 'search_total': 565}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=81, lexical=85, fused=87

### Q003: Compare carboxyl and high-level alkoxysilane functionalization for silica-filled SSBR.

- **Category**: comparison
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@10**: 40.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 0.450 / 0.624
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-002, SSBR-005
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-030, SSBR-004, SSBR-002, THESIS-4E18519220FC, THESIS-10598DF05486, SSBR-048, SSBR-071, SSBR-061
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 72, 'embedding_query': 22, 'chroma_literature_search': 206, 'chroma_thesis_search': 216, 'chroma_total_search': 443, 'lexical_search': 83, 'source_fusion': 0, 'search_total': 783}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=80, lexical=82, fused=86

### Q004: Compare chain-end and in-chain amino functionalization for silica-filled SSBR.

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 20.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-018, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-021, SSBR-061, SSBR-048, SSBR-001, SSBR-003, SSBR-005, SSBR-031, SSBR-101, SSBR-043
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 180, 'embedding_query': 4, 'chroma_literature_search': 131, 'chroma_thesis_search': 155, 'chroma_total_search': 296, 'lexical_search': 73, 'source_fusion': 0, 'search_total': 595}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=82, lexical=83, fused=86

### Q005: What tire-performance values are reported for epoxy-functionalized SSBR-062?

- **Category**: epoxy_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-062, SSBR-116, SSBR-099, SSBR-115, SSBR-106, SSBR-088, SSBR-076, SSBR-114, SSBR-109, SSBR-101
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 102, 'embedding_query': 4, 'chroma_literature_search': 126, 'chroma_thesis_search': 122, 'chroma_total_search': 259, 'lexical_search': 146, 'source_fusion': 1, 'search_total': 573}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=78, lexical=73, fused=86

### Q006: What bio-based modification and filler are studied in SSBR-026?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-025, SSBR-084, SSBR-017, SSBR-047, SSBR-031, SSBR-048, SSBR-106, SSBR-018, SSBR-068
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 83, 'embedding_query': 14, 'chroma_literature_search': 117, 'chroma_thesis_search': 132, 'chroma_total_search': 260, 'lexical_search': 119, 'source_fusion': 0, 'search_total': 486}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=81, lexical=78, fused=84

### Q007: What modifier is used for nanosilica in SSBR-043?

- **Category**: filler_modification
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-043, SSBR-031, SSBR-002, SSBR-025, SSBR-024, SSBR-048, SSBR-107, SSBR-115, SSBR-040, SSBR-111
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 122, 'embedding_query': 3, 'chroma_literature_search': 190, 'chroma_thesis_search': 183, 'chroma_total_search': 385, 'lexical_search': 82, 'source_fusion': 0, 'search_total': 598}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=79, lexical=80, fused=85

### Q008: Why is SSBR-100 marked as rejected?

- **Category**: evidence_validity
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-100
- **Retrieved Results**: SSBR-100, SSBR-101, SSBR-104, SSBR-108, SSBR-017, SSBR-107, SSBR-109, SSBR-106, SSBR-015, SSBR-018
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 110, 'embedding_query': 19, 'chroma_literature_search': 182, 'chroma_thesis_search': 152, 'chroma_total_search': 350, 'lexical_search': 79, 'source_fusion': 0, 'search_total': 565}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=87, lexical=78, fused=87

### Q009: What does the Chigusa Yamada thesis report about functionalized S-SBR with silica?

- **Category**: thesis_functionalized_ssbr
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-4E18519220FC
- **Retrieved Results**: THESIS-4E18519220FC, THESIS-9F45A8016D26, THESIS-201642CB237B, THESIS-D3542CB6ACCD, THESIS-DCA143CB08BC, THESIS-A55981728C8E, THESIS-5DA8869DEC83, THESIS-50759ED70987, THESIS-10598DF05486, THESIS-FDB583170EF8
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 67, 'embedding_query': 16, 'chroma_literature_search': 150, 'chroma_thesis_search': 222, 'chroma_total_search': 384, 'lexical_search': 177, 'source_fusion': 0, 'search_total': 648}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=80, lexical=76, fused=82

### Q010: What reactive mixing conditions are reported in the Reuvekamp thesis for silica/TESPT/S-SBR/BR compounds?

- **Category**: thesis_reactive_mixing
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 30.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-201642CB237B
- **Retrieved Results**: THESIS-201642CB237B, THESIS-DCA143CB08BC, THESIS-10598DF05486, THESIS-D3542CB6ACCD, THESIS-C9C1C2CB9272, THESIS-1C8B676440CE, THESIS-1F7BC2E16FAE, THESIS-4E18519220FC, THESIS-9F45A8016D26, THESIS-A55981728C8E
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 99, 'embedding_query': 23, 'chroma_literature_search': 197, 'chroma_thesis_search': 158, 'chroma_total_search': 403, 'lexical_search': 226, 'source_fusion': 0, 'search_total': 758}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=79, lexical=47, fused=83

### Q011: Which thesis evidence discusses silica-filled tire tread compounds and the balance of wet grip and rolling resistance?

- **Category**: thesis_tire_performance
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@10**: 20.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 0.500 / 0.651
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-B2C2C4A1A05A, THESIS-FDB583170EF8
- **Retrieved Results**: THESIS-9F45A8016D26, THESIS-FDB583170EF8, THESIS-5F2974759C9C, THESIS-B2C2C4A1A05A, THESIS-50759ED70987, THESIS-1F7BC2E16FAE, THESIS-1C8B676440CE, THESIS-DCA143CB08BC, THESIS-201642CB237B, THESIS-A55981728C8E
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 141, 'embedding_query': 2, 'chroma_literature_search': 146, 'chroma_thesis_search': 144, 'chroma_total_search': 303, 'lexical_search': 130, 'source_fusion': 0, 'search_total': 582}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=72, lexical=74, fused=79

### Q012: What sustainable reinforcing filler is studied with SSBR/BR in the Priyanka Sekar thesis?

- **Category**: thesis_sustainable_filler
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-AB1AB6BCDE52
- **Retrieved Results**: THESIS-AB1AB6BCDE52, THESIS-5F2974759C9C, THESIS-201642CB237B, THESIS-4E18519220FC, THESIS-49E10D0F6433, THESIS-A55981728C8E, THESIS-2995C6866D07, THESIS-FDB583170EF8, THESIS-1C8B676440CE, THESIS-C9C1C2CB9272
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 118, 'embedding_query': 15, 'chroma_literature_search': 188, 'chroma_thesis_search': 203, 'chroma_total_search': 402, 'lexical_search': 154, 'source_fusion': 0, 'search_total': 695}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=84, lexical=59, fused=85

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
