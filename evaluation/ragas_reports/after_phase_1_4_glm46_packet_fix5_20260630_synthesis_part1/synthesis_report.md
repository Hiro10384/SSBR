# RAGAS Evaluation Report

**Generated At**: 2026-06-30T11:13:48.943578  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.964 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.857 | Whether answers directly address the question |
| **Context Precision** | 0.958 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 27913 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 1914 | 8732 | 43296 | 0 | True |
| 2 | 5 | 328 | 112 | 11469 | 0 | True |
| 3 | 5 | 367 | 286 | 18743 | 0 | True |
| 4 | 5 | 295 | 272 | 22297 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 55247 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 2, 'embedding_query': 11, 'chroma_literature_search': 82, 'chroma_thesis_search': 84, 'chroma_total_search': 1729, 'lexical_search': 56, 'source_fusion': 0, 'search_total': 1810, 'search_candidates': 1914, 'quality_scoring': 1153, 'reranker_total': 8732, 'synthesis_prompt_and_aggregation': 43343, 'llm_response': 43296, 'post_generation_validation': 0, 'synthesis_total': 55247}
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
- **Response Time**: 12753 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 85, 'chroma_thesis_search': 89, 'chroma_total_search': 181, 'lexical_search': 47, 'source_fusion': 1, 'search_total': 235, 'search_candidates': 328, 'quality_scoring': 782, 'reranker_total': 112, 'synthesis_prompt_and_aggregation': 11486, 'llm_response': 11469, 'post_generation_validation': 0, 'synthesis_total': 12753}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.669
- **Context Precision**: 0.833
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Increasing MPTES functionalization improves silica dispersion, bound-rubber evidence, and silica-flocculation indicators, but high grafting can create a mechanical-strength trade-off [S...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 20097 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 114, 'chroma_thesis_search': 89, 'chroma_total_search': 211, 'lexical_search': 57, 'source_fusion': 2, 'search_total': 277, 'search_candidates': 367, 'quality_scoring': 586, 'reranker_total': 286, 'synthesis_prompt_and_aggregation': 18757, 'llm_response': 18743, 'post_generation_validation': 0, 'synthesis_total': 20097}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.820
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Carboxyl functionalization provides a broader overall performance balance, whereas high-level alkoxysilane functionalization gives stronger dispersion and dynamic-performance evidence w...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 23556 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 9, 'embedding_query': 0, 'chroma_literature_search': 75, 'chroma_thesis_search': 67, 'chroma_total_search': 152, 'lexical_search': 43, 'source_fusion': 4, 'search_total': 210, 'search_candidates': 295, 'quality_scoring': 602, 'reranker_total': 272, 'synthesis_prompt_and_aggregation': 22312, 'llm_response': 22297, 'post_generation_validation': 0, 'synthesis_total': 23556}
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
