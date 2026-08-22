# RAGAS Evaluation Report

**Generated At**: 2026-06-28T16:48:03.785661  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.891 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.881 | Whether answers directly address the question |
| **Context Precision** | 0.406 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.850 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.938 | Completeness of recommendation fields |
| **Average Response Time** | 49881 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 7066 | 17516 | 38183 | 0 | False |
| 2 | 5 | 1368 | 9927 | 42332 | 0 | True |
| 3 | 5 | 1310 | 7237 | 39003 | 0 | True |
| 4 | 5 | 1306 | 252 | 35325 | 0 | False |
| 5 | 5 | 1307 | 258 | 43716 | 0 | True |
| 6 | 5 | 1172 | 231 | 46613 | 0 | True |
| 7 | 5 | 1771 | 6827 | 46707 | 0 | True |
| 8 | 5 | 1274 | 42 | 41712 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 64420 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1662, 'embedding_query': 3, 'chroma_literature_search': 137, 'chroma_thesis_search': 106, 'chroma_total_search': 5200, 'lexical_search': 87, 'source_fusion': 0, 'search_total': 6964, 'search_candidates': 7066, 'quality_scoring': 1577, 'reranker_total': 17516, 'synthesis_prompt_and_aggregation': 38208, 'llm_response': 38183, 'post_generation_validation': 0, 'synthesis_total': 64420}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-061', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': ['300min'], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.969
- **Context Precision**: 0.917
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds by introducing polar functional groups that establish chemical interactions with silica surface hydroxyls, reducing aggregate size and in...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 54519 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 931, 'embedding_query': 2, 'chroma_literature_search': 96, 'chroma_thesis_search': 89, 'chroma_total_search': 208, 'lexical_search': 82, 'source_fusion': 0, 'search_total': 1269, 'search_candidates': 1368, 'quality_scoring': 868, 'reranker_total': 9927, 'synthesis_prompt_and_aggregation': 42343, 'llm_response': 42332, 'post_generation_validation': 0, 'synthesis_total': 54519}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.967
- **Answer Relevancy**: 0.912
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series creates a distinct trade-off between enhanced filler dispersion and dynamic mechanical properties versus compromised mechanical st...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 48141 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 817, 'embedding_query': 2, 'chroma_literature_search': 106, 'chroma_thesis_search': 83, 'chroma_total_search': 211, 'lexical_search': 74, 'source_fusion': 0, 'search_total': 1211, 'search_candidates': 1310, 'quality_scoring': 550, 'reranker_total': 7237, 'synthesis_prompt_and_aggregation': 39026, 'llm_response': 39003, 'post_generation_validation': 0, 'synthesis_total': 48141}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-002', 'SSBR-005', 'SSBR-076', 'THESIS-4E18519220FC'], 'cited_ids': ['SSBR-002', 'SSBR-005', 'THESIS-4E18519220FC'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.898
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl functionalization provides a superior balance of mechanical strength and dynamic properties, whereas high-level alkoxysilane functionalization achieves the best filler dispersion and dynamic ...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 37451 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 953, 'embedding_query': 2, 'chroma_literature_search': 88, 'chroma_thesis_search': 72, 'chroma_total_search': 168, 'lexical_search': 81, 'source_fusion': 1, 'search_total': 1221, 'search_candidates': 1306, 'quality_scoring': 542, 'reranker_total': 252, 'synthesis_prompt_and_aggregation': 35337, 'llm_response': 35325, 'post_generation_validation': 0, 'synthesis_total': 37451}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-018', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended functional group', 'recommended reagent', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.941
- **Answer Relevancy**: 0.883
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance by optimizing functionalization degrees and filler interactions to maximize tanδ@0°C while minimizing tanδ@60°C. Epoxidized SSBR serves as...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 45935 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 890, 'embedding_query': 2, 'chroma_literature_search': 99, 'chroma_thesis_search': 92, 'chroma_total_search': 211, 'lexical_search': 67, 'source_fusion': 0, 'search_total': 1211, 'search_candidates': 1307, 'quality_scoring': 611, 'reranker_total': 258, 'synthesis_prompt_and_aggregation': 43731, 'llm_response': 43716, 'post_generation_validation': 0, 'synthesis_total': 45935}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.767
- **Answer Relevancy**: 0.885
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end amino functionalization achieves high reaction efficiency with minimal additive loading, while in-chain amino functionalization introduces a higher density of functional groups into the poly...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 48557 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 811, 'embedding_query': 2, 'chroma_literature_search': 83, 'chroma_thesis_search': 101, 'chroma_total_search': 193, 'lexical_search': 72, 'source_fusion': 0, 'search_total': 1084, 'search_candidates': 1172, 'quality_scoring': 498, 'reranker_total': 231, 'synthesis_prompt_and_aggregation': 46634, 'llm_response': 46613, 'post_generation_validation': 0, 'synthesis_total': 48557}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.912
- **Answer Relevancy**: 0.778
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: English thesis records extend evidence on functionalized S-SBR by broadening the scope of investigated functionalities and processing conditions beyond standard end-group modifications found in litera...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 56321 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1194, 'embedding_query': 1, 'chroma_literature_search': 171, 'chroma_thesis_search': 168, 'chroma_total_search': 351, 'lexical_search': 124, 'source_fusion': 0, 'search_total': 1744, 'search_candidates': 1771, 'quality_scoring': 969, 'reranker_total': 6827, 'synthesis_prompt_and_aggregation': 46735, 'llm_response': 46707, 'post_generation_validation': 0, 'synthesis_total': 56321}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.725
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Thesis records indicate that optimal silica-silane-rubber mixing requires controlled mixing intervals and specific ingredient addition sequences to balance silanization kinetics with dispersion physic...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 43705 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 916, 'embedding_query': 2, 'chroma_literature_search': 100, 'chroma_thesis_search': 95, 'chroma_total_search': 203, 'lexical_search': 60, 'source_fusion': 0, 'search_total': 1187, 'search_candidates': 1274, 'quality_scoring': 628, 'reranker_total': 42, 'synthesis_prompt_and_aggregation': 41738, 'llm_response': 41712, 'post_generation_validation': 0, 'synthesis_total': 43705}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100', 'THESIS-73BD0D3B5E67'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.655
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation. The sample is explicitly marked with a `rejected` knowledge-base status because the associated literature does not contain SS...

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
