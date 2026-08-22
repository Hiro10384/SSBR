# RAGAS Evaluation Report

**Generated At**: 2026-06-29T17:29:14.199549  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.783 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.787 | Whether answers directly address the question |
| **Context Precision** | 0.494 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.677 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 49091 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3341 | 14109 | 46523 | 0 | True |
| 2 | 5 | 565 | 176 | 48995 | 0 | True |
| 3 | 5 | 552 | 324 | 35215 | 0 | True |
| 4 | 5 | 509 | 277 | 34446 | 0 | True |
| 5 | 5 | 504 | 343 | 36030 | 0 | True |
| 6 | 5 | 524 | 271 | 45776 | 0 | True |
| 7 | 5 | 442 | 85 | 62806 | 0 | True |
| 8 | 5 | 638 | 126 | 51615 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 65361 ms
- **Stage Timings (ms)**: {'query_preprocess': 3, 'sample_content_load': 3, 'embedding_query': 17, 'chroma_literature_search': 141, 'chroma_thesis_search': 144, 'chroma_total_search': 2991, 'lexical_search': 106, 'source_fusion': 0, 'search_total': 3130, 'search_candidates': 3341, 'quality_scoring': 1258, 'reranker_total': 14109, 'synthesis_prompt_and_aggregation': 46555, 'llm_response': 46523, 'post_generation_validation': 0, 'synthesis_total': 65361}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-018', 'SSBR-021', 'SSBR-061'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.800
- **Answer Relevancy**: 0.939
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Silica dispersion can be improved by introducing functional groups that strengthen polymer-silica interactions and reduce aggregate size or Payne effect [SSBR-021][SSBR-018].

Evidence:...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 50846 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 11, 'embedding_query': 3, 'chroma_literature_search': 175, 'chroma_thesis_search': 183, 'chroma_total_search': 369, 'lexical_search': 61, 'source_fusion': 0, 'search_total': 448, 'search_candidates': 565, 'quality_scoring': 1024, 'reranker_total': 176, 'synthesis_prompt_and_aggregation': 49013, 'llm_response': 48995, 'post_generation_validation': 0, 'synthesis_total': 50846}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.680
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Higher MPTES functionalization improves silica dispersion and dynamic tire-performance indicators, but the highest levels can create mechanical-strength trade-offs [SSBR-005][SSBR-003]....

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 37033 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 237, 'chroma_thesis_search': 121, 'chroma_total_search': 368, 'lexical_search': 65, 'source_fusion': 0, 'search_total': 441, 'search_candidates': 552, 'quality_scoring': 847, 'reranker_total': 324, 'synthesis_prompt_and_aggregation': 35237, 'llm_response': 35215, 'post_generation_validation': 0, 'synthesis_total': 37033}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.643
- **Answer Relevancy**: 0.843
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The comparison should use each source's functional group, reagent, functionalization degree, dispersion, and performance trade-off evidence [SSBR-005][SSBR-002].

Evidence:
* In-chain f...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 36200 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 162, 'chroma_thesis_search': 137, 'chroma_total_search': 309, 'lexical_search': 59, 'source_fusion': 0, 'search_total': 376, 'search_candidates': 509, 'quality_scoring': 859, 'reranker_total': 277, 'synthesis_prompt_and_aggregation': 34458, 'llm_response': 34446, 'post_generation_validation': 0, 'synthesis_total': 36200}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-046', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.875
- **Answer Relevancy**: 0.708
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Wet grip and low rolling resistance are balanced by systems with stronger dispersion and favorable low-/high-temperature tan delta evidence [SSBR-046][SSBR-062].

Evidence:
* SSBR fille...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 37835 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 127, 'chroma_thesis_search': 131, 'chroma_total_search': 269, 'lexical_search': 66, 'source_fusion': 1, 'search_total': 345, 'search_candidates': 504, 'quality_scoring': 869, 'reranker_total': 343, 'synthesis_prompt_and_aggregation': 36046, 'llm_response': 36030, 'post_generation_validation': 0, 'synthesis_total': 37835}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.727
- **Answer Relevancy**: 0.717
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Chain-end and in-chain amino functionalization differ by DPE/NMe2 placement, functionalization degree, aggregate-size reduction, Payne-effect behavior, and Tg evidence [SSBR-021][SSBR-0...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 47486 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 112, 'chroma_thesis_search': 117, 'chroma_total_search': 239, 'lexical_search': 68, 'source_fusion': 0, 'search_total': 341, 'search_candidates': 524, 'quality_scoring': 776, 'reranker_total': 271, 'synthesis_prompt_and_aggregation': 45802, 'llm_response': 45776, 'post_generation_validation': 0, 'synthesis_total': 47486}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.733
- **Answer Relevancy**: 0.747
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records extend journal evidence with dissertation-scale mechanisms for functionalized S-SBR, silica/silane interactions, processing variables, and tire performance [THESIS-4E...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 64379 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 3, 'embedding_query': 3, 'chroma_literature_search': 137, 'chroma_thesis_search': 126, 'chroma_total_search': 273, 'lexical_search': 123, 'source_fusion': 0, 'search_total': 407, 'search_candidates': 442, 'quality_scoring': 857, 'reranker_total': 85, 'synthesis_prompt_and_aggregation': 62859, 'llm_response': 62806, 'post_generation_validation': 0, 'synthesis_total': 64379}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-1C8B676440CE', 'THESIS-201642CB237B'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.882
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Silica-silane-rubber mixing guidance centers on dump-temperature control, silanization time, and delayed zinc oxide or additive handling [THESIS-201642CB237B][THESIS-1C8B676440CE].

Evi...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 53585 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 180, 'chroma_thesis_search': 232, 'chroma_total_search': 425, 'lexical_search': 74, 'source_fusion': 2, 'search_total': 511, 'search_candidates': 638, 'quality_scoring': 1091, 'reranker_total': 126, 'synthesis_prompt_and_aggregation': 51644, 'llm_response': 51615, 'post_generation_validation': 0, 'synthesis_total': 53585}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.600
- **Answer Relevancy**: 0.874
- **Context Precision**: 0.950
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR evidence validity should be accepted or rejected from the source-status and formulation-scope evidence, not inferred from formulation experience [SSBR-100].

Evidence:
* The paper ...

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
