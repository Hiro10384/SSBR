# RAGAS Evaluation Report

**Generated At**: 2026-06-30T08:34:47.910219  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.641 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.730 | Whether answers directly address the question |
| **Context Precision** | 0.833 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.778 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 18008 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2662 | 10999 | 12869 | 0 | True |
| 2 | 3 | 541 | 47 | 16528 | 0 | True |
| 3 | 3 | 562 | 62 | 16248 | 0 | True |
| 4 | 3 | 261 | 28 | 14998 | 0 | True |
| 5 | 3 | 714 | 53 | 12837 | 0 | True |
| 6 | 3 | 447 | 57 | 14437 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 27901 ms
- **Stage Timings (ms)**: {'query_preprocess': 3, 'sample_content_load': 1, 'embedding_query': 5, 'chroma_literature_search': 170, 'chroma_thesis_search': 128, 'chroma_total_search': 2431, 'lexical_search': 52, 'source_fusion': 0, 'search_total': 2504, 'search_candidates': 2662, 'quality_scoring': 1335, 'reranker_total': 10999, 'llm_response': 12869, 'post_generation_validation': 0, 'qa_total': 27901}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-004'], 'cited_ids': ['SSBR-001'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.706
- **Answer Relevancy**: 0.877
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: For SSBR-001, the reported functionalization reagent is 3-mercaptopropanol (MPL), and the functional group introduced is -OH (hydroxyl) [SSBR-001].

The functionalization was achieved through thiol-en...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 17871 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 169, 'chroma_thesis_search': 137, 'chroma_total_search': 323, 'lexical_search': 61, 'source_fusion': 0, 'search_total': 393, 'search_candidates': 541, 'quality_scoring': 728, 'reranker_total': 47, 'llm_response': 16528, 'post_generation_validation': 0, 'qa_total': 17871}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-025', 'SSBR-084'], 'cited_ids': ['SSBR-002'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.364
- **Answer Relevancy**: 0.884
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl-functionalized SSBR-002 demonstrates an optimal performance balance across key tire tread properties. According to the reported data, SSBR-002 functionalized with 11-mercaptoundecanoic acid (...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 17289 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 166, 'chroma_thesis_search': 173, 'chroma_total_search': 353, 'lexical_search': 79, 'source_fusion': 0, 'search_total': 442, 'search_candidates': 562, 'quality_scoring': 386, 'reranker_total': 62, 'llm_response': 16248, 'post_generation_validation': 0, 'qa_total': 17289}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.824
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The dDeltaG' values are not reported for SSBR-003, SSBR-004, or SSBR-005 in the retrieved sample information. The evidence limits specifically state that "Specific DMA values for this sample not expli...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 15506 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 1, 'chroma_literature_search': 89, 'chroma_thesis_search': 83, 'chroma_total_search': 181, 'lexical_search': 28, 'source_fusion': 0, 'search_total': 216, 'search_candidates': 261, 'quality_scoring': 192, 'reranker_total': 28, 'llm_response': 14998, 'post_generation_validation': 0, 'qa_total': 15506}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-021', 'SSBR-031'], 'cited_ids': ['SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.450
- **Answer Relevancy**: 0.776
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR-021 is an in-chain amino-functionalized SSBR synthesized using DPE-NMe2 (1-(4-dimethylaminophenyl)-1-phenylethylene) as the functionalization reagent via living anionic polymerization [SSBR-021]....

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 14027 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 28, 'chroma_literature_search': 153, 'chroma_thesis_search': 225, 'chroma_total_search': 393, 'lexical_search': 140, 'source_fusion': 5, 'search_total': 575, 'search_candidates': 714, 'quality_scoring': 369, 'reranker_total': 53, 'llm_response': 12837, 'post_generation_validation': 0, 'qa_total': 14027}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-062', 'SSBR-099', 'SSBR-101'], 'cited_ids': ['SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.682
- **Answer Relevancy**: 0.972
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: For epoxy-functionalized SSBR-062, the reported tire-performance values focus on dynamic mechanical properties critical for tire applications. The key performance indicators are tanδ values at 0°C and...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 15452 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 138, 'chroma_thesis_search': 117, 'chroma_total_search': 269, 'lexical_search': 57, 'source_fusion': 0, 'search_total': 337, 'search_candidates': 447, 'quality_scoring': 458, 'reranker_total': 57, 'llm_response': 14437, 'post_generation_validation': 0, 'qa_total': 15452}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-026', 'SSBR-036', 'SSBR-081'], 'cited_ids': ['SSBR-026'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.824
- **Answer Relevancy**: 0.874
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: In SSBR-026, the bio-based modification studied is β-myrcene, a bio-based monoterpene, and the filler investigated is carbon black [SSBR-026]. 

The β-myrcene was incorporated via anionic copolymeriza...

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
