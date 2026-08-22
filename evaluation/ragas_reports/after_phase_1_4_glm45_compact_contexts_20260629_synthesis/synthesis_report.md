# RAGAS Evaluation Report

**Generated At**: 2026-06-29T20:57:13.556234  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.624 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.695 | Whether answers directly address the question |
| **Context Precision** | 0.812 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.777 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 33312 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 6121 | 71109 | 23361 | 0 | True |
| 2 | 5 | 568 | 187 | 16240 | 1 | True |
| 3 | 5 | 616 | 382 | 19609 | 1 | True |
| 4 | 5 | 2213 | 621 | 16893 | 0 | True |
| 5 | 5 | 954 | 551 | 21897 | 0 | True |
| 6 | 5 | 1184 | 703 | 33916 | 0 | True |
| 7 | 5 | 634 | 149 | 21185 | 0 | True |
| 8 | 5 | 934 | 89 | 14477 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 103121 ms
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 12, 'embedding_query': 29, 'chroma_literature_search': 318, 'chroma_thesis_search': 254, 'chroma_total_search': 5596, 'lexical_search': 245, 'source_fusion': 0, 'search_total': 5908, 'search_candidates': 6121, 'quality_scoring': 2370, 'reranker_total': 71109, 'synthesis_prompt_and_aggregation': 23401, 'llm_response': 23361, 'post_generation_validation': 0, 'synthesis_total': 103121}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-021', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.713
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Silica dispersion can be improved by introducing functional groups that strengthen polymer-silica interactions and reduce aggregate size or Payne effect [SSBR-005][SSBR-021].

Evidence:...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 18246 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 3, 'embedding_query': 5, 'chroma_literature_search': 165, 'chroma_thesis_search': 119, 'chroma_total_search': 295, 'lexical_search': 124, 'source_fusion': 0, 'search_total': 433, 'search_candidates': 568, 'quality_scoring': 1160, 'reranker_total': 187, 'synthesis_prompt_and_aggregation': 16258, 'llm_response': 16240, 'post_generation_validation': 1, 'synthesis_total': 18246}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.667
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Higher MPTES functionalization improves silica dispersion and dynamic tire-performance indicators, but the highest levels can create mechanical-strength trade-offs [SSBR-005][SSBR-003]....

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 21449 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 169, 'chroma_thesis_search': 128, 'chroma_total_search': 316, 'lexical_search': 141, 'source_fusion': 0, 'search_total': 467, 'search_candidates': 616, 'quality_scoring': 747, 'reranker_total': 382, 'synthesis_prompt_and_aggregation': 19625, 'llm_response': 19609, 'post_generation_validation': 1, 'synthesis_total': 21449}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The comparison should use each source's functional group, reagent, functionalization degree, dispersion, and performance trade-off evidence [SSBR-005][SSBR-002].

Evidence:
* In-chain f...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 21712 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 16, 'chroma_literature_search': 1548, 'chroma_thesis_search': 294, 'chroma_total_search': 1864, 'lexical_search': 102, 'source_fusion': 2, 'search_total': 1991, 'search_candidates': 2213, 'quality_scoring': 1840, 'reranker_total': 621, 'synthesis_prompt_and_aggregation': 16914, 'llm_response': 16893, 'post_generation_validation': 0, 'synthesis_total': 21712}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-046', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.613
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
- **Response Time**: 24652 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 2, 'embedding_query': 3, 'chroma_literature_search': 471, 'chroma_thesis_search': 175, 'chroma_total_search': 663, 'lexical_search': 97, 'source_fusion': 1, 'search_total': 771, 'search_candidates': 954, 'quality_scoring': 1098, 'reranker_total': 551, 'synthesis_prompt_and_aggregation': 21920, 'llm_response': 21897, 'post_generation_validation': 0, 'synthesis_total': 24652}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.700
- **Answer Relevancy**: N/A
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Chain-end and in-chain amino functionalization differ by DPE/NMe2 placement, functionalization degree, aggregate-size reduction, Payne-effect behavior, and Tg evidence [SSBR-018][SSBR-0...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 37112 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 615, 'chroma_thesis_search': 237, 'chroma_total_search': 869, 'lexical_search': 104, 'source_fusion': 3, 'search_total': 989, 'search_candidates': 1184, 'quality_scoring': 1099, 'reranker_total': 703, 'synthesis_prompt_and_aggregation': 33965, 'llm_response': 33916, 'post_generation_validation': 0, 'synthesis_total': 37112}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.333
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records extend journal evidence with dissertation-scale mechanisms for functionalized S-SBR, silica/silane interactions, processing variables, and tire performance [THESIS-4E...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 23382 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 11, 'embedding_query': 5, 'chroma_literature_search': 240, 'chroma_thesis_search': 168, 'chroma_total_search': 421, 'lexical_search': 133, 'source_fusion': 1, 'search_total': 580, 'search_candidates': 634, 'quality_scoring': 1146, 'reranker_total': 149, 'synthesis_prompt_and_aggregation': 21260, 'llm_response': 21185, 'post_generation_validation': 0, 'synthesis_total': 23382}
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

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 16820 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 3, 'embedding_query': 2, 'chroma_literature_search': 519, 'chroma_thesis_search': 149, 'chroma_total_search': 681, 'lexical_search': 68, 'source_fusion': 0, 'search_total': 759, 'search_candidates': 934, 'quality_scoring': 1151, 'reranker_total': 89, 'synthesis_prompt_and_aggregation': 14521, 'llm_response': 14477, 'post_generation_validation': 0, 'synthesis_total': 16820}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.500
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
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
