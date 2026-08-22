# RAGAS Evaluation Report

**Generated At**: 2026-06-28T12:47:12.199436  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.913 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.891 | Whether answers directly address the question |
| **Context Precision** | 0.431 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.787 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 52877 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 1416 | 6410 | 52223 | 0 | True |
| 2 | 5 | 304 | 88 | 46084 | 0 | True |
| 3 | 5 | 238 | 8177 | 53317 | 0 | True |
| 4 | 5 | 309 | 2077 | 61821 | 0 | False |
| 5 | 5 | 217 | 2156 | 55291 | 0 | True |
| 6 | 5 | 244 | 135 | 50816 | 0 | True |
| 7 | 5 | 149 | 1008 | 34588 | 0 | False |
| 8 | 5 | 248 | 29 | 41154 | 1 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 61047 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 83, 'chroma_thesis_search': 96, 'chroma_total_search': 1248, 'lexical_search': 45, 'source_fusion': 1, 'search_total': 1308, 'search_candidates': 1416, 'quality_scoring': 955, 'reranker_total': 6410, 'synthesis_prompt_and_aggregation': 52241, 'llm_response': 52223, 'post_generation_validation': 0, 'synthesis_total': 61047}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.875
- **Answer Relevancy**: 0.920
- **Context Precision**: 0.200
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds primarily by introducing polar groups that facilitate specific interfacial interactions, thereby reducing filler aggregation and enhancin...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 47206 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 75, 'chroma_thesis_search': 75, 'chroma_total_search': 160, 'lexical_search': 42, 'source_fusion': 0, 'search_total': 209, 'search_candidates': 304, 'quality_scoring': 704, 'reranker_total': 88, 'synthesis_prompt_and_aggregation': 46096, 'llm_response': 46084, 'post_generation_validation': 0, 'synthesis_total': 47206}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.794
- **Answer Relevancy**: 0.924
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series creates a distinct trade-off between superior filler dispersion and dynamic mechanical performance versus compromised mechanical s...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 62110 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 1, 'chroma_literature_search': 57, 'chroma_thesis_search': 64, 'chroma_total_search': 129, 'lexical_search': 39, 'source_fusion': 0, 'search_total': 173, 'search_candidates': 238, 'quality_scoring': 353, 'reranker_total': 8177, 'synthesis_prompt_and_aggregation': 53328, 'llm_response': 53317, 'post_generation_validation': 0, 'synthesis_total': 62110}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-023', 'SSBR-052', 'SSBR-076', 'SSBR-109'], 'cited_ids': ['SSBR-005', 'SSBR-023', 'SSBR-052'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.764
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: High-level alkoxysilane functionalization generally yields superior filler dispersion and dynamic performance compared to carboxyl groups, though mechanical outcomes depend heavily on the functionaliz...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 64826 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 80, 'chroma_thesis_search': 82, 'chroma_total_search': 171, 'lexical_search': 45, 'source_fusion': 0, 'search_total': 223, 'search_candidates': 309, 'quality_scoring': 592, 'reranker_total': 2077, 'synthesis_prompt_and_aggregation': 61833, 'llm_response': 61821, 'post_generation_validation': 0, 'synthesis_total': 64826}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended functional group', 'recommended reagent', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.892
- **Answer Relevancy**: 0.930
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance primarily through controlled epoxy functionalization and optimized filler dispersion strategies. Evidence indicates that increasing epoxy ...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 58084 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 1, 'chroma_literature_search': 54, 'chroma_thesis_search': 57, 'chroma_total_search': 118, 'lexical_search': 32, 'source_fusion': 0, 'search_total': 156, 'search_candidates': 217, 'quality_scoring': 393, 'reranker_total': 2156, 'synthesis_prompt_and_aggregation': 55302, 'llm_response': 55291, 'post_generation_validation': 0, 'synthesis_total': 58084}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.881
- **Answer Relevancy**: 0.930
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end and in-chain amino functionalization both enhance silica-filled solution polymerized styrene-butadiene rubber (SSBR) performance, though they differ significantly in functionalization degree...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 51648 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 0, 'chroma_literature_search': 62, 'chroma_thesis_search': 55, 'chroma_total_search': 126, 'lexical_search': 41, 'source_fusion': 0, 'search_total': 172, 'search_candidates': 244, 'quality_scoring': 411, 'reranker_total': 135, 'synthesis_prompt_and_aggregation': 50840, 'llm_response': 50816, 'post_generation_validation': 0, 'synthesis_total': 51648}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.957
- **Answer Relevancy**: 0.837
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: English thesis records extend the evidence on functionalized S-SBR in silica-filled tire compounds by systematically evaluating diverse chemical modification strategies and their quantitative impacts ...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 36101 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 1, 'chroma_literature_search': 45, 'chroma_thesis_search': 45, 'chroma_total_search': 94, 'lexical_search': 36, 'source_fusion': 0, 'search_total': 136, 'search_candidates': 149, 'quality_scoring': 309, 'reranker_total': 1008, 'synthesis_prompt_and_aggregation': 34617, 'llm_response': 34588, 'post_generation_validation': 0, 'synthesis_total': 36101}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': ['20min'], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.958
- **Answer Relevancy**: 0.820
- **Context Precision**: 0.583
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Based on the available samples, processing guidance for silica-silane-rubber mixing emphasizes reactive mixing protocols with specific attention to mixing duration, ingredient loading, and stage seque...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 41993 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 62, 'chroma_thesis_search': 67, 'chroma_total_search': 135, 'lexical_search': 33, 'source_fusion': 0, 'search_total': 174, 'search_candidates': 248, 'quality_scoring': 518, 'reranker_total': 29, 'synthesis_prompt_and_aggregation': 41182, 'llm_response': 41154, 'post_generation_validation': 1, 'synthesis_total': 41993}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.946
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR-100 is not valid evidence for an SSBR formulation recommendation. The source is explicitly flagged with a knowledge-base status of "rejected" due to a fundamental mismatch between the sample iden...

---


## 4. Evaluation Notes

### 4.1 RAGAS Metrics

- **Faithfulness**: Measures whether an answer is grounded in the retrieved contexts. Range: [0,1].
- **Answer Relevancy**: Measures whether an answer directly addresses the user question. Range: [0,1].
- **Context Precision**: Measures the ranking quality of relevant retrieved documents. Range: [0,1].
- **Context Recall**: Measures how much required reference evidence is covered by retrieved contexts. Range: [0,1].

### 4.2 Custom Metrics

- **Citation Accuracy**: Checks whether sample citations such as SSBR-XXX or THESIS-XXXXXXXXXXXX are traceable.
- **Recommendation Completeness**: Checks whether recommendation outputs include functional group, reagent, degree, and expected effect.

---

*Generated automatically by the SSBR English RAGAS evaluator.*
