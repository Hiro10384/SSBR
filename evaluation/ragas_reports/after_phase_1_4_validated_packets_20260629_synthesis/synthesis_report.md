# RAGAS Evaluation Report

**Generated At**: 2026-06-29T16:57:05.151587  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.708 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.741 | Whether answers directly address the question |
| **Context Precision** | 0.473 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.646 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 46049 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 4417 | 15687 | 43915 | 0 | True |
| 2 | 5 | 514 | 157 | 29727 | 0 | True |
| 3 | 5 | 382 | 295 | 34044 | 0 | True |
| 4 | 5 | 881 | 377 | 33811 | 1 | True |
| 5 | 5 | 484 | 308 | 45484 | 1 | True |
| 6 | 5 | 437 | 281 | 30984 | 0 | True |
| 7 | 5 | 428 | 68 | 57850 | 0 | True |
| 8 | 5 | 468 | 79 | 59060 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 65777 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 2, 'embedding_query': 17, 'chroma_literature_search': 154, 'chroma_thesis_search': 121, 'chroma_total_search': 4089, 'lexical_search': 104, 'source_fusion': 0, 'search_total': 4241, 'search_candidates': 4417, 'quality_scoring': 1642, 'reranker_total': 15687, 'synthesis_prompt_and_aggregation': 43938, 'llm_response': 43915, 'post_generation_validation': 0, 'synthesis_total': 65777}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-018', 'SSBR-021', 'SSBR-061'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.800
- **Answer Relevancy**: 0.858
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Silica dispersion can be improved by introducing functional groups that strengthen polymer-silica interactions and reduce aggregate size or Payne effect [SSBR-021][SSBR-018].

Evidence:...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 31539 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 2, 'chroma_literature_search': 165, 'chroma_thesis_search': 145, 'chroma_total_search': 321, 'lexical_search': 66, 'source_fusion': 0, 'search_total': 398, 'search_candidates': 514, 'quality_scoring': 1082, 'reranker_total': 157, 'synthesis_prompt_and_aggregation': 29739, 'llm_response': 29727, 'post_generation_validation': 0, 'synthesis_total': 31539}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.909
- **Answer Relevancy**: 0.658
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Higher MPTES functionalization improves silica dispersion and dynamic tire-performance indicators, but the highest levels can create mechanical-strength trade-offs [SSBR-005][SSBR-003]....

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 35514 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 92, 'chroma_total_search': 210, 'lexical_search': 55, 'source_fusion': 0, 'search_total': 274, 'search_candidates': 382, 'quality_scoring': 720, 'reranker_total': 295, 'synthesis_prompt_and_aggregation': 34059, 'llm_response': 34044, 'post_generation_validation': 0, 'synthesis_total': 35514}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.625
- **Answer Relevancy**: 0.772
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The comparison should use each source's functional group, reagent, functionalization degree, dispersion, and performance trade-off evidence [SSBR-005][SSBR-002].

Evidence:
* In-chain f...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 36102 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 18, 'embedding_query': 25, 'chroma_literature_search': 221, 'chroma_thesis_search': 238, 'chroma_total_search': 577, 'lexical_search': 117, 'source_fusion': 0, 'search_total': 740, 'search_candidates': 881, 'quality_scoring': 880, 'reranker_total': 377, 'synthesis_prompt_and_aggregation': 33838, 'llm_response': 33811, 'post_generation_validation': 1, 'synthesis_total': 36102}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.933
- **Answer Relevancy**: 0.667
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Wet grip and low rolling resistance are balanced by systems with stronger dispersion and favorable tan delta evidence at non-eligible numeric detail and non-eligible numeric detail [SSB...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 47173 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 105, 'chroma_thesis_search': 165, 'chroma_total_search': 283, 'lexical_search': 68, 'source_fusion': 1, 'search_total': 361, 'search_candidates': 484, 'quality_scoring': 815, 'reranker_total': 308, 'synthesis_prompt_and_aggregation': 45499, 'llm_response': 45484, 'post_generation_validation': 1, 'synthesis_total': 47173}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021', 'SSBR-052'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.333
- **Answer Relevancy**: 0.753
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Chain-end and in-chain amino functionalization differ by DPE/NMe2 placement, functionalization degree, aggregate-size reduction, Payne-effect behavior, and Tg evidence [SSBR-021][SSBR-0...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 32461 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 135, 'chroma_thesis_search': 94, 'chroma_total_search': 238, 'lexical_search': 75, 'source_fusion': 2, 'search_total': 323, 'search_candidates': 437, 'quality_scoring': 616, 'reranker_total': 281, 'synthesis_prompt_and_aggregation': 31018, 'llm_response': 30984, 'post_generation_validation': 0, 'synthesis_total': 32461}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['SSBR-052', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.333
- **Answer Relevancy**: N/A
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records extend journal evidence with dissertation-scale mechanisms for functionalized S-SBR, silica/silane interactions, processing variables, and tire performance [THESIS-4E...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 59251 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 2, 'embedding_query': 28, 'chroma_literature_search': 142, 'chroma_thesis_search': 105, 'chroma_total_search': 257, 'lexical_search': 109, 'source_fusion': 0, 'search_total': 402, 'search_candidates': 428, 'quality_scoring': 740, 'reranker_total': 68, 'synthesis_prompt_and_aggregation': 57886, 'llm_response': 57850, 'post_generation_validation': 0, 'synthesis_total': 59251}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.895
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
- **Response Time**: 60572 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 23, 'chroma_literature_search': 134, 'chroma_thesis_search': 102, 'chroma_total_search': 248, 'lexical_search': 62, 'source_fusion': 0, 'search_total': 338, 'search_candidates': 468, 'quality_scoring': 852, 'reranker_total': 79, 'synthesis_prompt_and_aggregation': 59088, 'llm_response': 59060, 'post_generation_validation': 0, 'synthesis_total': 60572}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100', 'THESIS-1C8B676440CE', 'THESIS-73BD0D3B5E67'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.833
- **Answer Relevancy**: N/A
- **Context Precision**: 0.950
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR evidence validity should be accepted or rejected from the source-status and formulation-scope evidence, not inferred from formulation experience [SSBR-100][THESIS-73BD0D3B5E67].

E...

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
