# RAGAS Evaluation Report

**Generated At**: 2026-06-30T11:34:47.837748  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 1.000 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.856 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 20243 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 1685 | 6575 | 21530 | 0 | True |
| 2 | 5 | 263 | 235 | 19760 | 0 | True |
| 3 | 5 | 175 | 56 | 14753 | 0 | True |
| 4 | 5 | 440 | 33 | 11981 | 0 | True |

---

## 3. Detailed Results

### Sample 1: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 31209 ms
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 75, 'chroma_thesis_search': 82, 'chroma_total_search': 1527, 'lexical_search': 39, 'source_fusion': 0, 'search_total': 1577, 'search_candidates': 1685, 'quality_scoring': 1349, 'reranker_total': 6575, 'synthesis_prompt_and_aggregation': 21547, 'llm_response': 21530, 'post_generation_validation': 0, 'synthesis_total': 31209}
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
- **Response Time**: 20881 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 69, 'chroma_thesis_search': 70, 'chroma_total_search': 143, 'lexical_search': 34, 'source_fusion': 0, 'search_total': 188, 'search_candidates': 263, 'quality_scoring': 508, 'reranker_total': 235, 'synthesis_prompt_and_aggregation': 19788, 'llm_response': 19760, 'post_generation_validation': 0, 'synthesis_total': 20881}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.987
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The English thesis records add dissertation-scale evidence on functionalized S-SBR in silica-filled tire compounds: Chigusa Yamada covers alkoxy-silyl and amine functionalization, linea...

---

### Sample 3: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 15600 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 1, 'chroma_literature_search': 54, 'chroma_thesis_search': 59, 'chroma_total_search': 118, 'lexical_search': 30, 'source_fusion': 0, 'search_total': 153, 'search_candidates': 175, 'quality_scoring': 469, 'reranker_total': 56, 'synthesis_prompt_and_aggregation': 14786, 'llm_response': 14753, 'post_generation_validation': 0, 'synthesis_total': 15600}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.696
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records recommend controlling TESPT-silica mixing around 130-160 C, allowing sufficient silanization time, delaying zinc oxide when needed, and using high-pKa amine chemistry...

---

### Sample 4: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 13281 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 12, 'embedding_query': 13, 'chroma_literature_search': 90, 'chroma_thesis_search': 100, 'chroma_total_search': 200, 'lexical_search': 103, 'source_fusion': 2, 'search_total': 332, 'search_candidates': 440, 'quality_scoring': 724, 'reranker_total': 33, 'synthesis_prompt_and_aggregation': 12006, 'llm_response': 11981, 'post_generation_validation': 0, 'synthesis_total': 13281}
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
