# RAGAS Evaluation Report

**Generated At**: 2026-06-29T22:04:06.570156  
**Evaluation Mode**: synthesis  
**Sample Count**: 4  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.908 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.780 | Whether answers directly address the question |
| **Context Precision** | 0.500 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.729 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 34487 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3085 | 18609 | 19649 | 0 | True |
| 2 | 5 | 509 | 417 | 33513 | 0 | True |
| 3 | 5 | 799 | 68 | 42641 | 0 | True |
| 4 | 5 | 348 | 34 | 13651 | 0 | True |

---

## 3. Detailed Results

### Sample 1: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 43389 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 4, 'embedding_query': 7, 'chroma_literature_search': 104, 'chroma_thesis_search': 132, 'chroma_total_search': 2794, 'lexical_search': 99, 'source_fusion': 0, 'search_total': 2921, 'search_candidates': 3085, 'quality_scoring': 1874, 'reranker_total': 18609, 'synthesis_prompt_and_aggregation': 19707, 'llm_response': 19649, 'post_generation_validation': 0, 'synthesis_total': 43389}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.800
- **Answer Relevancy**: 0.737
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Chain-end and in-chain amino functionalization differ by DPE/NMe2 placement, functionalization degree, aggregate-size reduction, Payne-effect behavior, and Tg evidence [SSBR-018][SSBR-0...

---

### Sample 2: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 35373 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 133, 'chroma_thesis_search': 169, 'chroma_total_search': 313, 'lexical_search': 73, 'source_fusion': 0, 'search_total': 395, 'search_candidates': 509, 'quality_scoring': 735, 'reranker_total': 417, 'synthesis_prompt_and_aggregation': 33543, 'llm_response': 33513, 'post_generation_validation': 0, 'synthesis_total': 35373}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.867
- **Answer Relevancy**: 0.709
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records add dissertation-scale evidence for functionalized S-SBR, silica/silane interactions, processing variables, and tire performance [THESIS-4E18519220FC][THESIS-FDB58317...

---

### Sample 3: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 44374 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 32, 'chroma_literature_search': 238, 'chroma_thesis_search': 342, 'chroma_total_search': 609, 'lexical_search': 93, 'source_fusion': 0, 'search_total': 765, 'search_candidates': 799, 'quality_scoring': 703, 'reranker_total': 68, 'synthesis_prompt_and_aggregation': 42680, 'llm_response': 42641, 'post_generation_validation': 0, 'synthesis_total': 44374}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-1C8B676440CE', 'THESIS-201642CB237B'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.964
- **Answer Relevancy**: 0.788
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Silica-silane-rubber mixing guidance centers on dump-temperature control, silanization time, and delayed zinc oxide or additive handling [THESIS-201642CB237B][THESIS-1C8B676440CE].

Evi...

---

### Sample 4: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 14813 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 10, 'chroma_literature_search': 105, 'chroma_thesis_search': 87, 'chroma_total_search': 203, 'lexical_search': 41, 'source_fusion': 0, 'search_total': 261, 'search_candidates': 348, 'quality_scoring': 672, 'reranker_total': 34, 'synthesis_prompt_and_aggregation': 13677, 'llm_response': 13651, 'post_generation_validation': 0, 'synthesis_total': 14813}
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
