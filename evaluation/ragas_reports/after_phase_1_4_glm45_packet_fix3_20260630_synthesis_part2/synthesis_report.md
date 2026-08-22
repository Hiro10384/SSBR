# RAGAS Evaluation Report

**Generated At**: 2026-06-30T08:19:00.427567  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.983 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.853 | Whether answers directly address the question |
| **Context Precision** | 0.875 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 23729 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2036 | 8063 | 23944 | 0 | True |
| 2 | 5 | 321 | 198 | 21886 | 0 | True |
| 3 | 5 | 356 | 132 | 19836 | 0 | True |
| 4 | 5 | 488 | 45 | 13546 | 0 | True |

---

## 3. Detailed Results

### Sample 1: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 35626 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 98, 'chroma_thesis_search': 150, 'chroma_total_search': 1753, 'lexical_search': 80, 'source_fusion': 0, 'search_total': 1846, 'search_candidates': 2036, 'quality_scoring': 1443, 'reranker_total': 8063, 'synthesis_prompt_and_aggregation': 23968, 'llm_response': 23944, 'post_generation_validation': 0, 'synthesis_total': 35626}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.877
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Chain-end amino SSBR is represented by low DPE content and end-capping evidence, whereas in-chain amino SSBR is represented by higher DPE content, aggregate-size reduction, and Tg evide...

---

### Sample 2: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 22925 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 86, 'chroma_thesis_search': 81, 'chroma_total_search': 177, 'lexical_search': 39, 'source_fusion': 0, 'search_total': 224, 'search_candidates': 321, 'quality_scoring': 400, 'reranker_total': 198, 'synthesis_prompt_and_aggregation': 21911, 'llm_response': 21886, 'post_generation_validation': 0, 'synthesis_total': 22925}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.933
- **Answer Relevancy**: 0.870
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records extend the journal evidence by adding long-form studies of functionalized S-SBR architectures, silica/silane interactions, viscoelastic tire behavior, zinc oxide effe...

---

### Sample 3: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 21285 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 110, 'chroma_thesis_search': 135, 'chroma_total_search': 259, 'lexical_search': 57, 'source_fusion': 1, 'search_total': 327, 'search_candidates': 356, 'quality_scoring': 690, 'reranker_total': 132, 'synthesis_prompt_and_aggregation': 19881, 'llm_response': 19836, 'post_generation_validation': 0, 'synthesis_total': 21285}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.779
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records recommend controlling TESPT-silica mixing around 130-160 C, allowing sufficient silanization time, delaying zinc oxide when needed, and using high-pKa amine chemistry...

---

### Sample 4: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 15079 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 2, 'chroma_literature_search': 125, 'chroma_thesis_search': 101, 'chroma_total_search': 240, 'lexical_search': 52, 'source_fusion': 1, 'search_total': 304, 'search_candidates': 488, 'quality_scoring': 856, 'reranker_total': 45, 'synthesis_prompt_and_aggregation': 13575, 'llm_response': 13546, 'post_generation_validation': 0, 'synthesis_total': 15079}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.886
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: No. The cited source is rejected for SSBR formulation recommendations when it lacks an experimental SSBR formulation [SSBR-100].

Evidence:
* The paper studies ENR33 and ENR50 blended w...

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
