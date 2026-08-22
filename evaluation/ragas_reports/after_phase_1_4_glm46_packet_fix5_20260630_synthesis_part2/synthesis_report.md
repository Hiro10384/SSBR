# RAGAS Evaluation Report

**Generated At**: 2026-06-30T11:17:48.496446  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.865 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.827 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 20125 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2677 | 9444 | 19404 | 1 | True |
| 2 | 5 | 544 | 298 | 16686 | 0 | True |
| 3 | 5 | 187 | 54 | 17530 | 0 | True |
| 4 | 5 | 399 | 60 | 8746 | 0 | True |

---

## 3. Detailed Results

### Sample 1: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 33414 ms
- **Stage Timings (ms)**: {'query_preprocess': 3, 'sample_content_load': 2, 'embedding_query': 7, 'chroma_literature_search': 95, 'chroma_thesis_search': 110, 'chroma_total_search': 2426, 'lexical_search': 68, 'source_fusion': 0, 'search_total': 2518, 'search_candidates': 2677, 'quality_scoring': 1792, 'reranker_total': 9444, 'synthesis_prompt_and_aggregation': 19427, 'llm_response': 19404, 'post_generation_validation': 1, 'synthesis_total': 33414}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.870
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Chain-end amino SSBR is represented by low DPE content and end-capping evidence, whereas in-chain amino SSBR is represented by higher DPE content, aggregate-size reduction, and Tg evide...

---

### Sample 2: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 18301 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 158, 'chroma_thesis_search': 159, 'chroma_total_search': 330, 'lexical_search': 72, 'source_fusion': 1, 'search_total': 413, 'search_candidates': 544, 'quality_scoring': 611, 'reranker_total': 298, 'synthesis_prompt_and_aggregation': 16713, 'llm_response': 16686, 'post_generation_validation': 0, 'synthesis_total': 18301}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.462
- **Answer Relevancy**: 0.872
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records extend the journal evidence by adding long-form studies of functionalized S-SBR architectures, silica/silane interactions, viscoelastic tire behavior, zinc oxide effe...

---

### Sample 3: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 18319 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 69, 'chroma_thesis_search': 62, 'chroma_total_search': 142, 'lexical_search': 24, 'source_fusion': 0, 'search_total': 172, 'search_candidates': 187, 'quality_scoring': 422, 'reranker_total': 54, 'synthesis_prompt_and_aggregation': 17562, 'llm_response': 17530, 'post_generation_validation': 0, 'synthesis_total': 18319}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.697
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records recommend controlling TESPT-silica mixing around 130-160 C, allowing sufficient silanization time, delaying zinc oxide when needed, and using high-pKa amine chemistry...

---

### Sample 4: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 10465 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 3, 'chroma_literature_search': 96, 'chroma_thesis_search': 102, 'chroma_total_search': 207, 'lexical_search': 60, 'source_fusion': 0, 'search_total': 277, 'search_candidates': 399, 'quality_scoring': 1074, 'reranker_total': 60, 'synthesis_prompt_and_aggregation': 8773, 'llm_response': 8746, 'post_generation_validation': 0, 'synthesis_total': 10465}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.870
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: No. The cited source is rejected for SSBR formulation recommendations because it studies ENR/NR/silica composites, contains no experimental SSBR formulation, and mentions SSBR only as t...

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
