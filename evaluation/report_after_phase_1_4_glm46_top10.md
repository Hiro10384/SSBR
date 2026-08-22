# RAG Retrieval Evaluation Report

**Generated At**: 2026-06-30 11:37:00  
**Evaluation Parameter**: Top-K = 10  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@10** | 100.0% (12/12) | Share of queries whose Top-10 results include at least one relevant sample |
| **Avg Precision@10** | 20.8% | Average share of relevant or acceptable samples in Top-10 results |
| **MRR** | 0.903 | Mean Reciprocal Rank of the first relevant result |
| **Expected Sample Recall@10** | 97.9% | Average share of expected relevant samples retrieved |
| **MAP@10** | 0.875 | Mean average precision over expected relevant samples |
| **nDCG@10** | 0.914 | Ranking quality for expected relevant samples |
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
| functionalization_degree | 1 | 100.0% | 30.0% |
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
- **AP@10 / nDCG@10**: 0.500 / 0.703
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-005, SSBR-018, SSBR-062, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-048, SSBR-021, SSBR-001, SSBR-023, SSBR-003, SSBR-071, SSBR-047, SSBR-005, SSBR-114
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 153, 'chroma_thesis_search': 122, 'chroma_total_search': 2167, 'lexical_search': 78, 'source_fusion': 1, 'search_total': 2259}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=77, lexical=80, fused=85

### Q002: What trade-off is observed as MPTES functionalization increases in the SSBR-003 to SSBR-005 series?

- **Category**: functionalization_degree
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 30.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-005, SSBR-003, SSBR-004
- **Retrieved Results**: SSBR-003, SSBR-004, SSBR-005, SSBR-084, SSBR-025, SSBR-018, SSBR-114, SSBR-024, SSBR-001, SSBR-031
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 0, 'embedding_query': 3, 'chroma_literature_search': 126, 'chroma_thesis_search': 166, 'chroma_total_search': 302, 'lexical_search': 122, 'source_fusion': 0, 'search_total': 431}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=82, lexical=85, fused=87

### Q003: Compare carboxyl and high-level alkoxysilane functionalization for silica-filled SSBR.

- **Category**: comparison
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@10**: 40.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 0.583 / 0.693
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-005, SSBR-002
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-002, SSBR-018, SSBR-048, SSBR-001, SSBR-071, SSBR-061, SSBR-111, SSBR-041
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 5, 'embedding_query': 3, 'chroma_literature_search': 122, 'chroma_thesis_search': 124, 'chroma_total_search': 256, 'lexical_search': 57, 'source_fusion': 0, 'search_total': 325}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=80, lexical=75, fused=84

### Q004: Compare chain-end and in-chain amino functionalization for silica-filled SSBR.

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 20.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-018, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-021, SSBR-003, SSBR-001, SSBR-061, SSBR-005, SSBR-031, SSBR-004, SSBR-048, SSBR-052
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 3, 'embedding_query': 6, 'chroma_literature_search': 125, 'chroma_thesis_search': 113, 'chroma_total_search': 247, 'lexical_search': 50, 'source_fusion': 0, 'search_total': 312}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=82, lexical=76, fused=84

### Q005: What tire-performance values are reported for epoxy-functionalized SSBR-062?

- **Category**: epoxy_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-062, SSBR-114, SSBR-088, SSBR-106, SSBR-040, SSBR-115, SSBR-025, SSBR-022, SSBR-092, SSBR-093
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 130, 'chroma_thesis_search': 111, 'chroma_total_search': 251, 'lexical_search': 87, 'source_fusion': 0, 'search_total': 346}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=78, lexical=73, fused=86

### Q006: What bio-based modification and filler are studied in SSBR-026?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-025, SSBR-084, SSBR-047, SSBR-017, SSBR-031, SSBR-048, SSBR-018, SSBR-106, SSBR-068
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 17, 'embedding_query': 6, 'chroma_literature_search': 138, 'chroma_thesis_search': 117, 'chroma_total_search': 271, 'lexical_search': 60, 'source_fusion': 0, 'search_total': 360}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=81, lexical=78, fused=84

### Q007: What modifier is used for nanosilica in SSBR-043?

- **Category**: filler_modification
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-043, SSBR-031, SSBR-002, SSBR-042, SSBR-107, SSBR-025, SSBR-044, SSBR-048, SSBR-024, SSBR-040
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 3, 'embedding_query': 3, 'chroma_literature_search': 158, 'chroma_thesis_search': 174, 'chroma_total_search': 386, 'lexical_search': 117, 'source_fusion': 0, 'search_total': 513}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=79, lexical=81, fused=86

### Q008: Why is SSBR-100 marked as rejected?

- **Category**: evidence_validity
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-100
- **Retrieved Results**: SSBR-100, SSBR-101, SSBR-108, SSBR-104, SSBR-107, SSBR-017, SSBR-109, SSBR-106, SSBR-018, SSBR-015
- **Stage Timings (ms)**: {'query_preprocess': 5, 'sample_content_load': 3, 'embedding_query': 7, 'chroma_literature_search': 165, 'chroma_thesis_search': 112, 'chroma_total_search': 289, 'lexical_search': 45, 'source_fusion': 0, 'search_total': 354}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=87, lexical=78, fused=87

### Q009: What does the Chigusa Yamada thesis report about functionalized S-SBR with silica?

- **Category**: thesis_functionalized_ssbr
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-4E18519220FC
- **Retrieved Results**: THESIS-4E18519220FC, THESIS-9F45A8016D26, THESIS-201642CB237B, THESIS-D3542CB6ACCD, THESIS-DCA143CB08BC, THESIS-A55981728C8E, THESIS-5DA8869DEC83, THESIS-50759ED70987, THESIS-FDB583170EF8, THESIS-10598DF05486
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 4, 'embedding_query': 5, 'chroma_literature_search': 120, 'chroma_thesis_search': 121, 'chroma_total_search': 251, 'lexical_search': 49, 'source_fusion': 0, 'search_total': 316}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=80, lexical=76, fused=86

### Q010: What reactive mixing conditions are reported in the Reuvekamp thesis for silica/TESPT/S-SBR/BR compounds?

- **Category**: thesis_reactive_mixing
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 30.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-201642CB237B
- **Retrieved Results**: THESIS-201642CB237B, THESIS-DCA143CB08BC, THESIS-10598DF05486, THESIS-D3542CB6ACCD, THESIS-4E18519220FC, THESIS-C9C1C2CB9272, THESIS-1C8B676440CE, THESIS-1F7BC2E16FAE, THESIS-9F45A8016D26, THESIS-A55981728C8E
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 102, 'chroma_thesis_search': 90, 'chroma_total_search': 201, 'lexical_search': 47, 'source_fusion': 0, 'search_total': 256}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=79, lexical=58, fused=84

### Q011: Which thesis evidence discusses silica-filled tire tread compounds and the balance of wet grip and rolling resistance?

- **Category**: thesis_tire_performance
- **Hit**: ✅ (first relevant rank: 3)
- **Precision@10**: 20.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 0.417 / 0.571
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-B2C2C4A1A05A, THESIS-FDB583170EF8
- **Retrieved Results**: THESIS-9F45A8016D26, THESIS-5F2974759C9C, THESIS-FDB583170EF8, THESIS-B2C2C4A1A05A, THESIS-1F7BC2E16FAE, THESIS-50759ED70987, THESIS-1C8B676440CE, THESIS-DCA143CB08BC, THESIS-201642CB237B, THESIS-A55981728C8E
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 128, 'chroma_thesis_search': 146, 'chroma_total_search': 285, 'lexical_search': 89, 'source_fusion': 0, 'search_total': 381}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=72, lexical=74, fused=79

### Q012: What sustainable reinforcing filler is studied with SSBR/BR in the Priyanka Sekar thesis?

- **Category**: thesis_sustainable_filler
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-AB1AB6BCDE52
- **Retrieved Results**: THESIS-AB1AB6BCDE52, THESIS-5F2974759C9C, THESIS-201642CB237B, THESIS-4E18519220FC, THESIS-49E10D0F6433, THESIS-A55981728C8E, THESIS-2995C6866D07, THESIS-FDB583170EF8, THESIS-50759ED70987, THESIS-1C8B676440CE
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 8, 'chroma_literature_search': 132, 'chroma_thesis_search': 98, 'chroma_total_search': 240, 'lexical_search': 40, 'source_fusion': 0, 'search_total': 294}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=84, lexical=60, fused=85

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
