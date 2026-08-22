# RAGAS Evaluation Report

**Generated At**: 2026-06-29T21:52:13.043361  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.972 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.930 | Whether answers directly address the question |
| **Context Precision** | 0.833 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 29746 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3996 | 13605 | 23020 | 0 | True |
| 2 | 5 | 769 | 168 | 34766 | 0 | True |
| 3 | 5 | 484 | 234 | 18580 | 0 | True |
| 4 | 5 | 416 | 335 | 18310 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 42324 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 12, 'embedding_query': 7, 'chroma_literature_search': 292, 'chroma_thesis_search': 287, 'chroma_total_search': 3682, 'lexical_search': 70, 'source_fusion': 1, 'search_total': 3784, 'search_candidates': 3996, 'quality_scoring': 1516, 'reranker_total': 13605, 'synthesis_prompt_and_aggregation': 23070, 'llm_response': 23020, 'post_generation_validation': 0, 'synthesis_total': 42324}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.997
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: In SSBR compounds, functionalization improves silica dispersion with alkoxysilane, amino, or epoxy functionality when the packet evidence shows stronger polymer-silica interaction, smal...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 36791 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 24, 'embedding_query': 9, 'chroma_literature_search': 261, 'chroma_thesis_search': 251, 'chroma_total_search': 524, 'lexical_search': 47, 'source_fusion': 2, 'search_total': 612, 'search_candidates': 769, 'quality_scoring': 979, 'reranker_total': 168, 'synthesis_prompt_and_aggregation': 34779, 'llm_response': 34766, 'post_generation_validation': 0, 'synthesis_total': 36791}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.837
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Increasing MPTES functionalization improves silica dispersion, bound-rubber evidence, and silica-flocculation indicators, but high grafting can create a mechanical-strength trade-off [S...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 19867 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 163, 'chroma_thesis_search': 123, 'chroma_total_search': 297, 'lexical_search': 63, 'source_fusion': 0, 'search_total': 370, 'search_candidates': 484, 'quality_scoring': 487, 'reranker_total': 234, 'synthesis_prompt_and_aggregation': 18597, 'llm_response': 18580, 'post_generation_validation': 0, 'synthesis_total': 19867}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.941
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Carboxyl functionalization provides a broader overall performance balance, whereas high-level alkoxysilane functionalization gives stronger dispersion and dynamic-performance evidence w...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 20003 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 4, 'chroma_literature_search': 103, 'chroma_thesis_search': 91, 'chroma_total_search': 209, 'lexical_search': 52, 'source_fusion': 1, 'search_total': 275, 'search_candidates': 416, 'quality_scoring': 850, 'reranker_total': 335, 'synthesis_prompt_and_aggregation': 18332, 'llm_response': 18310, 'post_generation_validation': 0, 'synthesis_total': 20003}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-046', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.944
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR formulations can balance wet grip and low rolling resistance by selecting evidence with high low-temperature tan delta, low high-temperature tan delta, and good filler dispersion [...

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
