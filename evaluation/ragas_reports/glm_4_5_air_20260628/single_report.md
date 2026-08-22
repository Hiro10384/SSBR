# RAGAS Evaluation Report

**Generated At**: 2026-06-29T10:50:11.046382  
**Evaluation Mode**: single  
**Sample Count**: 12  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.847 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.360 | Whether answers directly address the question |
| **Context Precision** | 0.875 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.956 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 97724 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 7739 | 233973 | 7395 | 0 | True |
| 2 | 3 | 1741 | 158242 | 7607 | 0 | True |
| 3 | 3 | 2108 | 138512 | 10224 | 0 | True |
| 4 | 3 | 2747 | 49358 | 7902 | 0 | True |
| 5 | 3 | 1431 | 78173 | 6942 | 0 | True |
| 6 | 3 | 1345 | 72685 | 6237 | 0 | True |
| 7 | 3 | 1596 | 88841 | 6379 | 0 | True |
| 8 | 3 | 1336 | 123705 | 6105 | 0 | True |
| 9 | 3 | 2161 | 33699 | 7476 | 0 | True |
| 10 | 3 | 1569 | 19077 | 9099 | 0 | True |
| 11 | 3 | 1739 | 28537 | 7737 | 0 | True |
| 12 | 3 | 1250 | 22104 | 9749 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 250248 ms
- **Stage Timings (ms)**: {'query_preprocess': 5, 'sample_content_load': 1655, 'embedding_query': 847, 'chroma_literature_search': 107, 'chroma_thesis_search': 89, 'chroma_total_search': 5002, 'lexical_search': 82, 'source_fusion': 1, 'search_total': 7600, 'search_candidates': 7739, 'quality_scoring': 1129, 'reranker_total': 233973, 'llm_response': 7395, 'post_generation_validation': 0, 'qa_total': 250248}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-004'], 'cited_ids': ['SSBR-001'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.939
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: For SSBR-001, the functionalization reagent is 3-mercaptopropanol (MPL) and the core functional group is -OH (hydroxyl) [SSBR-001]. The functionalization was achieved through thiol-ene click addition ...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 168343 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 828, 'embedding_query': 350, 'chroma_literature_search': 185, 'chroma_thesis_search': 138, 'chroma_total_search': 334, 'lexical_search': 76, 'source_fusion': 0, 'search_total': 1635, 'search_candidates': 1741, 'quality_scoring': 745, 'reranker_total': 158242, 'llm_response': 7607, 'post_generation_validation': 0, 'qa_total': 168343}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-030', 'SSBR-084'], 'cited_ids': ['SSBR-002'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The retrieved information for carboxyl-functionalized SSBR-002 [SSBR-002] reports a specific performance enhancement rather than a comprehensive performance balance. The sample shows a 73.3% increase ...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 151141 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 948, 'embedding_query': 530, 'chroma_literature_search': 170, 'chroma_thesis_search': 160, 'chroma_total_search': 342, 'lexical_search': 115, 'source_fusion': 1, 'search_total': 2005, 'search_candidates': 2108, 'quality_scoring': 289, 'reranker_total': 138512, 'llm_response': 10224, 'post_generation_validation': 0, 'qa_total': 151141}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The dDeltaG' values are not reported for SSBR-003, SSBR-004, and SSBR-005 in the retrieved sample information. While all three samples have DMA (Dynamic Mechanical Analysis) data listed as complete in...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 60393 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1098, 'embedding_query': 1105, 'chroma_literature_search': 179, 'chroma_thesis_search': 144, 'chroma_total_search': 338, 'lexical_search': 94, 'source_fusion': 0, 'search_total': 2660, 'search_candidates': 2747, 'quality_scoring': 378, 'reranker_total': 49358, 'llm_response': 7902, 'post_generation_validation': 0, 'qa_total': 60393}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-021', 'SSBR-031'], 'cited_ids': ['SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.859
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The direct-English knowledge base reports that SSBR-021 is an amino-functionalized solution-polymerized styrene-butadiene rubber with in-chain modification [SSBR-021]. This material was functionalized...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 86851 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 947, 'embedding_query': 4, 'chroma_literature_search': 133, 'chroma_thesis_search': 130, 'chroma_total_search': 272, 'lexical_search': 75, 'source_fusion': 19, 'search_total': 1351, 'search_candidates': 1431, 'quality_scoring': 297, 'reranker_total': 78173, 'llm_response': 6942, 'post_generation_validation': 0, 'qa_total': 86851}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-062', 'SSBR-076', 'SSBR-099'], 'cited_ids': ['SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: N/A
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: For epoxy-functionalized SSBR-062, the reported tire performance values include wet-skid resistance (tanδ@0°C = 0.467) and rolling resistance (tanδ@60°C = 0.103) [SSBR-062]. This material, with 20% ep...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 80583 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 837, 'embedding_query': 2, 'chroma_literature_search': 183, 'chroma_thesis_search': 127, 'chroma_total_search': 323, 'lexical_search': 103, 'source_fusion': 0, 'search_total': 1272, 'search_candidates': 1345, 'quality_scoring': 308, 'reranker_total': 72685, 'llm_response': 6237, 'post_generation_validation': 0, 'qa_total': 80583}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-026', 'SSBR-036', 'SSBR-081'], 'cited_ids': ['SSBR-026'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR-026 utilizes β-myrcene as a bio-based modification and carbon black as the filler [SSBR-026]. The β-myrcene is a bio-based monoterpene that introduces isopropylidene-containing long nonpolar pend...

---

### Sample 7: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 97152 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1048, 'embedding_query': 10, 'chroma_literature_search': 187, 'chroma_thesis_search': 184, 'chroma_total_search': 381, 'lexical_search': 79, 'source_fusion': 1, 'search_total': 1525, 'search_candidates': 1596, 'quality_scoring': 326, 'reranker_total': 88841, 'llm_response': 6379, 'post_generation_validation': 0, 'qa_total': 97152}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-023', 'SSBR-043', 'SSBR-079'], 'cited_ids': ['SSBR-043'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.818
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The modifier used for nanosilica in SSBR-043 is [3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO) at a functionalization degree of 7% of nanosilica mass [SSBR-043]. This information is directly ...

---

### Sample 8: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 131525 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 881, 'embedding_query': 2, 'chroma_literature_search': 139, 'chroma_thesis_search': 156, 'chroma_total_search': 306, 'lexical_search': 75, 'source_fusion': 1, 'search_total': 1270, 'search_candidates': 1336, 'quality_scoring': 373, 'reranker_total': 123705, 'llm_response': 6105, 'post_generation_validation': 0, 'qa_total': 131525}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-100', 'SSBR-109'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.857
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR-100 is marked as rejected because it does not represent a valid SSBR formulation in the referenced paper [SSBR-100]. The evidence clearly indicates that the paper "Performance enhancement of bio-...

---

### Sample 9: What does the Chigusa Yamada thesis report about f...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 43912 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1575, 'embedding_query': 9, 'chroma_literature_search': 151, 'chroma_thesis_search': 204, 'chroma_total_search': 370, 'lexical_search': 167, 'source_fusion': 1, 'search_total': 2132, 'search_candidates': 2161, 'quality_scoring': 563, 'reranker_total': 33699, 'llm_response': 7476, 'post_generation_validation': 0, 'qa_total': 43912}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.905
- **Answer Relevancy**: 0.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The Chigusa Yamada thesis titled "INFLUENCE OF FUNCTIONALIZED S–SBR ON SILICA–FILLED RUBBER COMPOUND PROPERTIES" [THESIS-4E18519220FC] was completed in 2023 at the University of Twente under the super...

---

### Sample 10: What sustainable filler is studied in the Priyanka...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 30215 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 767, 'embedding_query': 340, 'chroma_literature_search': 98, 'chroma_thesis_search': 203, 'chroma_total_search': 312, 'lexical_search': 120, 'source_fusion': 0, 'search_total': 1544, 'search_candidates': 1569, 'quality_scoring': 458, 'reranker_total': 19077, 'llm_response': 9099, 'post_generation_validation': 0, 'qa_total': 30215}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-50759ED70987', 'THESIS-5F2974759C9C', 'THESIS-AB1AB6BCDE52'], 'cited_ids': ['THESIS-AB1AB6BCDE52'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.750
- **Answer Relevancy**: N/A
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Based on the retrieved samples, I cannot definitively identify a thesis by Priyanka Sekar, as none of the retrieved samples explicitly mention this author name. However, I can identify the sustainable...

---

### Sample 11: What does the Somayeh Maghami thesis cover about s...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 38764 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 829, 'embedding_query': 374, 'chroma_literature_search': 181, 'chroma_thesis_search': 167, 'chroma_total_search': 360, 'lexical_search': 134, 'source_fusion': 0, 'search_total': 1702, 'search_candidates': 1739, 'quality_scoring': 741, 'reranker_total': 28537, 'llm_response': 7737, 'post_generation_validation': 0, 'qa_total': 38764}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-5F2974759C9C', 'THESIS-9F45A8016D26', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.714
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Somayeh Maghami's thesis focuses on silica-filled tire tread compounds, specifically investigating the viscoelastic properties of rubber compounds and their relationship to tire performance [THESIS-FD...

---

### Sample 12: What reactive mixing conditions are reported in th...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 33563 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 903, 'embedding_query': 2, 'chroma_literature_search': 119, 'chroma_thesis_search': 96, 'chroma_total_search': 226, 'lexical_search': 90, 'source_fusion': 0, 'search_total': 1227, 'search_candidates': 1250, 'quality_scoring': 449, 'reranker_total': 22104, 'llm_response': 9749, 'post_generation_validation': 0, 'qa_total': 33563}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B', 'THESIS-9F45A8016D26'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B', 'THESIS-9F45A8016D26'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.882
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: **Reference only: the retrieved evidence has medium relevance.**

Based on the retrieved evidence, the specific reactive mixing conditions for silica/TESPT/S-SBR/BR compounds in the Reuvekamp thesis a...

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
