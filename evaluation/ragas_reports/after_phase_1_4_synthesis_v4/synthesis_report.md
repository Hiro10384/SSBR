# RAGAS Evaluation Report

**Generated At**: 2026-06-28T11:32:33.274698  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.913 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.811 | Whether answers directly address the question |
| **Context Precision** | 0.250 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.887 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.812 | Completeness of recommendation fields |
| **Average Response Time** | 47099 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2353 | 20516 | 40326 | 0 | True |
| 2 | 5 | 396 | 10 | 33738 | 1 | True |
| 3 | 5 | 414 | 8 | 33461 | 0 | True |
| 4 | 5 | 346 | 9 | 45923 | 0 | False |
| 5 | 5 | 367 | 14 | 46440 | 0 | True |
| 6 | 5 | 293 | 9 | 50999 | 0 | True |
| 7 | 5 | 306 | 19 | 43818 | 0 | True |
| 8 | 5 | 309 | 7 | 54582 | 0 | False |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 63431 ms
- **Stage Timings (ms)**: {'query_preprocess': 8, 'sample_content_load': 4, 'embedding_query': 6, 'chroma_literature_search': 100, 'chroma_thesis_search': 166, 'chroma_total_search': 2240, 'lexical_search': 57, 'source_fusion': 0, 'search_total': 2325, 'search_candidates': 2353, 'quality_scoring': 178, 'reranker_total': 20516, 'synthesis_prompt_and_aggregation': 40352, 'llm_response': 40326, 'post_generation_validation': 0, 'synthesis_total': 63431}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-041'], 'cited_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-041'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.919
- **Answer Relevancy**: 0.997
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds by introducing polar groups that establish strong interfacial interactions, such as hydrogen or covalent bonds, with silica surfaces, the...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 34373 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 124, 'chroma_thesis_search': 155, 'chroma_total_search': 291, 'lexical_search': 61, 'source_fusion': 0, 'search_total': 361, 'search_candidates': 396, 'quality_scoring': 189, 'reranker_total': 10, 'synthesis_prompt_and_aggregation': 33760, 'llm_response': 33738, 'post_generation_validation': 1, 'synthesis_total': 34373}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-084', 'THESIS-A55981728C8E'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.963
- **Answer Relevancy**: 0.894
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series creates a distinct trade-off where improved filler dispersion and dynamic mechanical properties are offset by compromised mechanic...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 34044 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 88, 'chroma_thesis_search': 214, 'chroma_total_search': 318, 'lexical_search': 56, 'source_fusion': 0, 'search_total': 382, 'search_candidates': 414, 'quality_scoring': 124, 'reranker_total': 8, 'synthesis_prompt_and_aggregation': 33480, 'llm_response': 33461, 'post_generation_validation': 0, 'synthesis_total': 34044}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-002', 'SSBR-003', 'SSBR-005', 'THESIS-4E18519220FC'], 'cited_ids': ['SSBR-001', 'SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.966
- **Answer Relevancy**: 0.944
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl functionalization offers a superior overall balance of mechanical and dynamic properties compared to high-level alkoxysilane functionalization for silica-filled SSBR. While high-level alkoxys...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 46594 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 134, 'chroma_total_search': 251, 'lexical_search': 59, 'source_fusion': 2, 'search_total': 320, 'search_candidates': 346, 'quality_scoring': 280, 'reranker_total': 9, 'synthesis_prompt_and_aggregation': 45944, 'llm_response': 45923, 'post_generation_validation': 0, 'synthesis_total': 46594}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-002', 'SSBR-026', 'SSBR-046', 'SSBR-049', 'SSBR-116'], 'cited_ids': ['SSBR-002', 'SSBR-026', 'SSBR-046', 'SSBR-049', 'SSBR-116'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended functional group', 'recommended reagent', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.903
- **Answer Relevancy**: 0.934
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance by optimizing interfacial interactions between rubber chains and fillers through specific chemical functionalization and processing adjust...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 46893 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 85, 'chroma_thesis_search': 123, 'chroma_total_search': 221, 'lexical_search': 120, 'source_fusion': 0, 'search_total': 348, 'search_candidates': 367, 'quality_scoring': 26, 'reranker_total': 14, 'synthesis_prompt_and_aggregation': 46467, 'llm_response': 46440, 'post_generation_validation': 0, 'synthesis_total': 46893}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-005', 'SSBR-018', 'SSBR-021'], 'cited_ids': ['SSBR-001', 'SSBR-005', 'SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.886
- **Answer Relevancy**: 0.851
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end amino-functionalized SSBR generally exhibits enhanced mechanical properties and lower rolling resistance, whereas in-chain amino-functionalized variants demonstrate superior wet-skid resista...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 51625 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 90, 'chroma_thesis_search': 98, 'chroma_total_search': 199, 'lexical_search': 61, 'source_fusion': 1, 'search_total': 270, 'search_candidates': 293, 'quality_scoring': 259, 'reranker_total': 9, 'synthesis_prompt_and_aggregation': 51039, 'llm_response': 50999, 'post_generation_validation': 0, 'synthesis_total': 51625}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.758
- **Answer Relevancy**: 0.868
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The English thesis records extend evidence by defining specific functionalization chemistries, optimizing silica dispersion protocols, and correlating structural modifications to dynamic mechanical pe...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 44670 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 3, 'chroma_literature_search': 105, 'chroma_thesis_search': 102, 'chroma_total_search': 218, 'lexical_search': 52, 'source_fusion': 0, 'search_total': 280, 'search_candidates': 306, 'quality_scoring': 442, 'reranker_total': 19, 'synthesis_prompt_and_aggregation': 43872, 'llm_response': 43818, 'post_generation_validation': 0, 'synthesis_total': 44670}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.909
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Thesis records indicate that silica-silane-rubber mixing requires balancing reaction chemistry with mixing physics, though specific guidance often targets Natural Rubber (NR) rather than SSBR. Optimal...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 55165 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 101, 'chroma_thesis_search': 104, 'chroma_total_search': 214, 'lexical_search': 57, 'source_fusion': 0, 'search_total': 279, 'search_candidates': 309, 'quality_scoring': 229, 'reranker_total': 7, 'synthesis_prompt_and_aggregation': 54603, 'llm_response': 54582, 'post_generation_validation': 0, 'synthesis_total': 55165}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-031', 'SSBR-086', 'SSBR-100', 'THESIS-73BD0D3B5E67', 'THESIS-DCA143CB08BC'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended functional group', 'recommended reagent', 'functionalization degree', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation. The knowledge-base status for this source is explicitly recorded as "rejected" due to a fundamental mismatch between the samp...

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
