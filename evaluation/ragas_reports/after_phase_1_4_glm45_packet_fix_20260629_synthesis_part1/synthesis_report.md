# RAGAS Evaluation Report

**Generated At**: 2026-06-29T21:35:28.428118  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.971 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.795 | Whether answers directly address the question |
| **Context Precision** | 0.667 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.750 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 32189 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 8841 | 29640 | 22109 | 1 | True |
| 2 | 5 | 734 | 268 | 21783 | 0 | True |
| 3 | 5 | 453 | 315 | 21354 | 0 | True |
| 4 | 5 | 456 | 246 | 17011 | 1 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 63044 ms
- **Stage Timings (ms)**: {'query_preprocess': 17, 'sample_content_load': 16, 'embedding_query': 7, 'chroma_literature_search': 385, 'chroma_thesis_search': 209, 'chroma_total_search': 8246, 'lexical_search': 181, 'source_fusion': 0, 'search_total': 8508, 'search_candidates': 8841, 'quality_scoring': 2285, 'reranker_total': 29640, 'synthesis_prompt_and_aggregation': 22148, 'llm_response': 22109, 'post_generation_validation': 1, 'synthesis_total': 63044}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.692
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Silica dispersion can be improved with alkoxysilane, amino, or epoxy functionality when the packet evidence shows stronger polymer-silica interaction, smaller aggregates, or lower Payne...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 24239 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 7, 'embedding_query': 10, 'chroma_literature_search': 237, 'chroma_thesis_search': 212, 'chroma_total_search': 469, 'lexical_search': 74, 'source_fusion': 1, 'search_total': 568, 'search_candidates': 734, 'quality_scoring': 1341, 'reranker_total': 268, 'synthesis_prompt_and_aggregation': 21803, 'llm_response': 21783, 'post_generation_validation': 0, 'synthesis_total': 24239}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.882
- **Answer Relevancy**: 0.837
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Increasing MPTES functionalization improves silica dispersion, bound-rubber evidence, and silica-flocculation indicators, but high grafting can create a mechanical-strength trade-off [S...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 23010 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 110, 'chroma_thesis_search': 119, 'chroma_total_search': 239, 'lexical_search': 99, 'source_fusion': 0, 'search_total': 346, 'search_candidates': 453, 'quality_scoring': 801, 'reranker_total': 315, 'synthesis_prompt_and_aggregation': 21376, 'llm_response': 21354, 'post_generation_validation': 0, 'synthesis_total': 23010}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.941
- **Context Precision**: 0.833
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Carboxyl functionalization provides a broader overall performance balance, whereas high-level alkoxysilane functionalization gives stronger dispersion and dynamic-performance evidence w...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 18464 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 14, 'chroma_literature_search': 123, 'chroma_thesis_search': 104, 'chroma_total_search': 245, 'lexical_search': 77, 'source_fusion': 1, 'search_total': 344, 'search_candidates': 456, 'quality_scoring': 660, 'reranker_total': 246, 'synthesis_prompt_and_aggregation': 17036, 'llm_response': 17011, 'post_generation_validation': 1, 'synthesis_total': 18464}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.709
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Wet grip and low rolling resistance should be balanced with evidence that combines high tan delta at low temperature, low tan delta at high temperature, and good filler dispersion [SSBR...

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
