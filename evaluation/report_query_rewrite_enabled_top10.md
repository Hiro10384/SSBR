# RAG Retrieval Evaluation Report

**Generated At**: 2026-07-05 19:33:41  
**Evaluation Parameter**: Top-K = 10  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@10** | 100.0% (12/12) | Share of queries whose Top-10 results include at least one relevant sample |
| **Avg Precision@10** | 21.7% | Average share of relevant or acceptable samples in Top-10 results |
| **MRR** | 0.903 | Mean Reciprocal Rank of the first relevant result |
| **Expected Sample Recall@10** | 97.9% | Average share of expected relevant samples retrieved |
| **MAP@10** | 0.868 | Mean average precision over expected relevant samples |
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
- **AP@10 / nDCG@10**: 0.500 / 0.703
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-062, SSBR-018, SSBR-021, SSBR-005
- **Retrieved Results**: SSBR-018, SSBR-048, SSBR-021, SSBR-023, SSBR-001, SSBR-003, SSBR-071, SSBR-047, SSBR-005, SSBR-114
- **Stage Timings (ms)**: {'query_preprocess': 3, 'sample_content_load': 934, 'embedding_query': 4, 'chroma_literature_search': 136, 'chroma_thesis_search': 121, 'chroma_extended_journal_search': 112, 'chroma_total_search': 6715, 'lexical_search': 332, 'source_fusion': 0, 'search_total': 8000}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=99, lexical=82, fused=104

### Q002: What trade-off is observed as MPTES functionalization increases in the SSBR-003 to SSBR-005 series?

- **Category**: functionalization_degree
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 40.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-004, SSBR-003, SSBR-005
- **Retrieved Results**: SSBR-003, SSBR-004, SSBR-005, SSBR-001, SSBR-002, SSBR-084, SSBR-201, SSBR-025, SSBR-018, SSBR-114
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 918, 'embedding_query': 56, 'chroma_literature_search': 172, 'chroma_thesis_search': 176, 'chroma_extended_journal_search': 140, 'chroma_total_search': 507, 'lexical_search': 220, 'source_fusion': 0, 'search_total': 1770}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=104, lexical=72, fused=106

### Q003: Compare carboxyl and high-level alkoxysilane functionalization for silica-filled SSBR.

- **Category**: comparison
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@10**: 40.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 0.583 / 0.693
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-002, SSBR-005
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-002, SSBR-004, SSBR-030, THESIS-4E18519220FC, THESIS-10598DF05486, SSBR-048, SSBR-071, SSBR-061
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 936, 'embedding_query': 2, 'chroma_literature_search': 122, 'chroma_thesis_search': 133, 'chroma_extended_journal_search': 239, 'chroma_total_search': 537, 'lexical_search': 193, 'source_fusion': 0, 'search_total': 1839}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=99, lexical=78, fused=102

### Q004: Compare chain-end and in-chain amino functionalization for silica-filled SSBR.

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 20.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-018, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-021, SSBR-061, SSBR-048, SSBR-003, SSBR-001, SSBR-005, SSBR-031, SSBR-101, SSBR-043
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1053, 'embedding_query': 4, 'chroma_literature_search': 146, 'chroma_thesis_search': 120, 'chroma_extended_journal_search': 129, 'chroma_total_search': 426, 'lexical_search': 148, 'source_fusion': 0, 'search_total': 1680}
- **Retrieval Diagnostics**: intent=comparison, embedding_cache_hit=True, dense=102, lexical=80, fused=104

### Q005: What tire-performance values are reported for epoxy-functionalized SSBR-062?

- **Category**: epoxy_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-062, SSBR-116, SSBR-099, SSBR-115, SSBR-106, SSBR-088, SSBR-076, SSBR-114, SSBR-109, SSBR-101
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1027, 'embedding_query': 102, 'chroma_literature_search': 236, 'chroma_thesis_search': 397, 'chroma_extended_journal_search': 228, 'chroma_total_search': 880, 'lexical_search': 246, 'source_fusion': 0, 'search_total': 2324}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=98, lexical=57, fused=101

### Q006: What bio-based modification and filler are studied in SSBR-026?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-025, SSBR-084, SSBR-047, SSBR-017, SSBR-031, SSBR-048, SSBR-106, SSBR-018, SSBR-068
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 901, 'embedding_query': 2, 'chroma_literature_search': 101, 'chroma_thesis_search': 111, 'chroma_extended_journal_search': 163, 'chroma_total_search': 395, 'lexical_search': 126, 'source_fusion': 0, 'search_total': 1429}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=103, lexical=57, fused=105

### Q007: What modifier is used for nanosilica in SSBR-043?

- **Category**: filler_modification
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-043, SSBR-031, SSBR-002, SSBR-042, SSBR-025, SSBR-107, SSBR-044, SSBR-048, SSBR-024, SSBR-040
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 795, 'embedding_query': 10, 'chroma_literature_search': 119, 'chroma_thesis_search': 137, 'chroma_extended_journal_search': 95, 'chroma_total_search': 368, 'lexical_search': 155, 'source_fusion': 0, 'search_total': 1334}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=101, lexical=66, fused=105

### Q008: Why is SSBR-100 marked as rejected?

- **Category**: evidence_validity
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: SSBR-100
- **Retrieved Results**: SSBR-100, SSBR-101, SSBR-104, SSBR-107, SSBR-108, SSBR-017, SSBR-109, SSBR-106, SSBR-018, SSBR-015
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 926, 'embedding_query': 3, 'chroma_literature_search': 133, 'chroma_thesis_search': 154, 'chroma_extended_journal_search': 161, 'chroma_total_search': 467, 'lexical_search': 135, 'source_fusion': 0, 'search_total': 1539}
- **Retrieval Diagnostics**: intent=journal_pure, embedding_cache_hit=True, dense=109, lexical=56, fused=109

### Q009: What does the Chigusa Yamada thesis report about functionalized S-SBR with silica?

- **Category**: thesis_functionalized_ssbr
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-4E18519220FC
- **Retrieved Results**: THESIS-4E18519220FC, THESIS-9F45A8016D26, THESIS-CE3C68DB5A38, THESIS-201642CB237B, THESIS-D3542CB6ACCD, THESIS-DCA143CB08BC, THESIS-B2258B52F3F4, THESIS-A55981728C8E, THESIS-5DA8869DEC83, THESIS-50759ED70987
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 873, 'embedding_query': 2, 'chroma_literature_search': 130, 'chroma_thesis_search': 101, 'chroma_extended_journal_search': 111, 'chroma_total_search': 358, 'lexical_search': 224, 'source_fusion': 0, 'search_total': 1464}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=102, lexical=67, fused=106

### Q010: What reactive mixing conditions are reported in the Reuvekamp thesis for silica/TESPT/S-SBR/BR compounds?

- **Category**: thesis_reactive_mixing
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 30.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-201642CB237B
- **Retrieved Results**: THESIS-201642CB237B, THESIS-DCA143CB08BC, THESIS-10598DF05486, THESIS-D3542CB6ACCD, THESIS-AE5BE3A5DA9F, THESIS-C9C1C2CB9272, THESIS-4E18519220FC, THESIS-1C8B676440CE, THESIS-1F7BC2E16FAE, THESIS-9F45A8016D26
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 941, 'embedding_query': 3, 'chroma_literature_search': 148, 'chroma_thesis_search': 113, 'chroma_extended_journal_search': 147, 'chroma_total_search': 425, 'lexical_search': 150, 'source_fusion': 0, 'search_total': 1524}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=100, lexical=50, fused=105

### Q011: Which thesis evidence discusses silica-filled tire tread compounds and the balance of wet grip and rolling resistance?

- **Category**: thesis_tire_performance
- **Hit**: ✅ (first relevant rank: 3)
- **Precision@10**: 20.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 0.333 / 0.525
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-B2C2C4A1A05A, THESIS-FDB583170EF8
- **Retrieved Results**: THESIS-5F2974759C9C, THESIS-9F45A8016D26, THESIS-FDB583170EF8, THESIS-CE3C68DB5A38, THESIS-B2258B52F3F4, THESIS-B2C2C4A1A05A, THESIS-AAFF0D3EE75A, THESIS-AE5BE3A5DA9F, THESIS-50759ED70987, THESIS-1F7BC2E16FAE
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1057, 'embedding_query': 11, 'chroma_literature_search': 199, 'chroma_thesis_search': 196, 'chroma_extended_journal_search': 186, 'chroma_total_search': 596, 'lexical_search': 232, 'source_fusion': 0, 'search_total': 1902}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=94, lexical=77, fused=94

### Q012: What sustainable reinforcing filler is studied with SSBR/BR in the Priyanka Sekar thesis?

- **Category**: thesis_sustainable_filler
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@10**: 10.0%
- **Expected Sample Recall@10**: 100.0%
- **AP@10 / nDCG@10**: 1.000 / 1.000
- **Source Coverage@10**: 100.0%
- **Labeled Relevant**: THESIS-AB1AB6BCDE52
- **Retrieved Results**: THESIS-AB1AB6BCDE52, THESIS-5F2974759C9C, THESIS-201642CB237B, THESIS-4E18519220FC, THESIS-49E10D0F6433, THESIS-B2258B52F3F4, THESIS-A55981728C8E, THESIS-2995C6866D07, THESIS-FDB583170EF8, THESIS-AE5BE3A5DA9F
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1413, 'embedding_query': 15, 'chroma_literature_search': 194, 'chroma_thesis_search': 197, 'chroma_extended_journal_search': 185, 'chroma_total_search': 593, 'lexical_search': 151, 'source_fusion': 2, 'search_total': 2182}
- **Retrieval Diagnostics**: intent=thesis_pure, embedding_cache_hit=True, dense=106, lexical=51, fused=107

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
