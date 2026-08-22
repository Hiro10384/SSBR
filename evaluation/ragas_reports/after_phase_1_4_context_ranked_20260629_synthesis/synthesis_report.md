# RAGAS Evaluation Report

**Generated At**: 2026-06-29T11:42:11.417946  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.500 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.841 | Whether answers directly address the question |
| **Context Precision** | 0.567 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.602 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 49352 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3210 | 13787 | 46392 | 0 | True |
| 2 | 5 | 717 | 199 | 31466 | 0 | True |
| 3 | 5 | 555 | 345 | 29675 | 1 | True |
| 4 | 5 | 456 | 296 | 47740 | 0 | True |
| 5 | 5 | 343 | 237 | 73036 | 0 | True |
| 6 | 5 | 333 | 219 | 54308 | 1 | True |
| 7 | 5 | 211 | 67 | 44336 | 0 | True |
| 8 | 5 | 392 | 57 | 39307 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 64735 ms
- **Stage Timings (ms)**: {'query_preprocess': 7, 'sample_content_load': 24, 'embedding_query': 6, 'chroma_literature_search': 97, 'chroma_thesis_search': 117, 'chroma_total_search': 2950, 'lexical_search': 70, 'source_fusion': 0, 'search_total': 3080, 'search_candidates': 3210, 'quality_scoring': 1254, 'reranker_total': 13787, 'synthesis_prompt_and_aggregation': 46419, 'llm_response': 46392, 'post_generation_validation': 0, 'synthesis_total': 64735}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-061', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.937
- **Context Precision**: 0.833
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds by introducing reactive groups that form chemical bonds with silica surfaces, thereby reducing aggregate size and increasing bound rubber...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 33410 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 162, 'chroma_thesis_search': 149, 'chroma_total_search': 321, 'lexical_search': 99, 'source_fusion': 0, 'search_total': 429, 'search_candidates': 717, 'quality_scoring': 944, 'reranker_total': 199, 'synthesis_prompt_and_aggregation': 31480, 'llm_response': 31466, 'post_generation_validation': 0, 'synthesis_total': 33410}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.517
- **Answer Relevancy**: 0.904
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: As MPTES functionalization increases across the SSBR-003 to SSBR-005 series, the primary trade-off observed is between enhanced dynamic mechanical properties and filler dispersion versus compromised m...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 31482 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 134, 'chroma_thesis_search': 158, 'chroma_total_search': 300, 'lexical_search': 85, 'source_fusion': 0, 'search_total': 392, 'search_candidates': 555, 'quality_scoring': 821, 'reranker_total': 345, 'synthesis_prompt_and_aggregation': 29695, 'llm_response': 29675, 'post_generation_validation': 1, 'synthesis_total': 31482}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.643
- **Answer Relevancy**: 0.548
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: High-level alkoxysilane functionalization yields superior dynamic mechanical properties but compromises mechanical strength, whereas carboxyl functionalization provides an optimal balance for green ti...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 49440 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 100, 'chroma_thesis_search': 144, 'chroma_total_search': 254, 'lexical_search': 53, 'source_fusion': 0, 'search_total': 318, 'search_candidates': 456, 'quality_scoring': 872, 'reranker_total': 296, 'synthesis_prompt_and_aggregation': 47762, 'llm_response': 47740, 'post_generation_validation': 0, 'synthesis_total': 49440}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-018', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.462
- **Answer Relevancy**: 0.852
- **Context Precision**: 0.750
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance primarily by utilizing functional groups that enhance silica dispersion and interfacial bonding while minimizing hysteresis losses at oper...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 74302 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 92, 'chroma_thesis_search': 91, 'chroma_total_search': 199, 'lexical_search': 46, 'source_fusion': 0, 'search_total': 253, 'search_candidates': 343, 'quality_scoring': 599, 'reranker_total': 237, 'synthesis_prompt_and_aggregation': 73056, 'llm_response': 73036, 'post_generation_validation': 0, 'synthesis_total': 74302}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.333
- **Answer Relevancy**: 0.806
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end amino functionalization achieves comparable silica dispersion to in-chain amino functionalization but with significantly lower reagent loading and higher end-capping efficiency, whereas in-c...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 55435 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 97, 'chroma_thesis_search': 85, 'chroma_total_search': 192, 'lexical_search': 47, 'source_fusion': 1, 'search_total': 247, 'search_candidates': 333, 'quality_scoring': 476, 'reranker_total': 219, 'synthesis_prompt_and_aggregation': 54335, 'llm_response': 54308, 'post_generation_validation': 1, 'synthesis_total': 55435}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.240
- **Answer Relevancy**: N/A
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: English thesis records extend the evidence on functionalized S-SBR in silica-filled tire compounds by providing critical system-level insights into processing parameters and chemical compatibility tha...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 45154 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 75, 'chroma_thesis_search': 71, 'chroma_total_search': 152, 'lexical_search': 34, 'source_fusion': 1, 'search_total': 194, 'search_candidates': 211, 'quality_scoring': 427, 'reranker_total': 67, 'synthesis_prompt_and_aggregation': 44369, 'llm_response': 44336, 'post_generation_validation': 0, 'synthesis_total': 45154}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.571
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Thesis records indicate that optimal silica-silane-rubber mixing requires controlled dumping temperatures, specific silane loadings, and sufficient reaction times to achieve proper silanization and di...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 40854 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 5, 'chroma_literature_search': 94, 'chroma_thesis_search': 95, 'chroma_total_search': 201, 'lexical_search': 45, 'source_fusion': 1, 'search_total': 261, 'search_candidates': 392, 'quality_scoring': 962, 'reranker_total': 57, 'synthesis_prompt_and_aggregation': 39364, 'llm_response': 39307, 'post_generation_validation': 0, 'synthesis_total': 40854}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100', 'THESIS-1C8B676440CE'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.735
- **Answer Relevancy**: 1.000
- **Context Precision**: 0.950
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation. The primary source associated with this identifier explicitly indicates that the requested sample ID does not map to any SSBR...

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
