# RAGAS Evaluation Report

**Generated At**: 2026-06-30T11:26:34.721067  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.762 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.855 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 25355 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2667 | 9751 | 14295 | 0 | True |
| 2 | 5 | 241 | 188 | 16494 | 0 | True |
| 3 | 5 | 200 | 65 | 43703 | 0 | True |
| 4 | 5 | 348 | 35 | 9657 | 0 | True |

---

## 3. Detailed Results

### Sample 1: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 28441 ms
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 125, 'chroma_thesis_search': 101, 'chroma_total_search': 2384, 'lexical_search': 40, 'source_fusion': 0, 'search_total': 2442, 'search_candidates': 2667, 'quality_scoring': 1649, 'reranker_total': 9751, 'synthesis_prompt_and_aggregation': 14314, 'llm_response': 14295, 'post_generation_validation': 0, 'synthesis_total': 28441}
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
- **Response Time**: 17444 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 5, 'embedding_query': 0, 'chroma_literature_search': 64, 'chroma_thesis_search': 59, 'chroma_total_search': 132, 'lexical_search': 28, 'source_fusion': 0, 'search_total': 165, 'search_candidates': 241, 'quality_scoring': 428, 'reranker_total': 188, 'synthesis_prompt_and_aggregation': 16516, 'llm_response': 16494, 'post_generation_validation': 0, 'synthesis_total': 17444}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.050
- **Answer Relevancy**: 0.987
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The English thesis records add dissertation-scale evidence on functionalized S-SBR in silica-filled tire compounds: Chigusa Yamada covers alkoxy-silyl and amine functionalization, linea...

---

### Sample 3: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 44581 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 60, 'chroma_thesis_search': 70, 'chroma_total_search': 140, 'lexical_search': 23, 'source_fusion': 0, 'search_total': 168, 'search_candidates': 200, 'quality_scoring': 417, 'reranker_total': 65, 'synthesis_prompt_and_aggregation': 43764, 'llm_response': 43703, 'post_generation_validation': 0, 'synthesis_total': 44581}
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
- **Response Time**: 10955 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 5, 'embedding_query': 3, 'chroma_literature_search': 82, 'chroma_thesis_search': 78, 'chroma_total_search': 167, 'lexical_search': 41, 'source_fusion': 2, 'search_total': 221, 'search_candidates': 348, 'quality_scoring': 772, 'reranker_total': 35, 'synthesis_prompt_and_aggregation': 9707, 'llm_response': 9657, 'post_generation_validation': 0, 'synthesis_total': 10955}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.865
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
