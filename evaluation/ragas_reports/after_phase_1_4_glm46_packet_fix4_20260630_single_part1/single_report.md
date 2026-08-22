# RAGAS Evaluation Report

**Generated At**: 2026-06-30T10:34:44.749176  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 1.000 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.890 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 22854 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2429 | 7714 | 31957 | 0 | True |
| 2 | 3 | 400 | 50 | 27659 | 0 | True |
| 3 | 3 | 542 | 53 | 10276 | 0 | True |
| 4 | 3 | 259 | 21 | 23072 | 4 | True |
| 5 | 3 | 295 | 41 | 18805 | 0 | True |
| 6 | 3 | 293 | 40 | 10096 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 43285 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 103, 'chroma_thesis_search': 107, 'chroma_total_search': 2247, 'lexical_search': 50, 'source_fusion': 0, 'search_total': 2309, 'search_candidates': 2429, 'quality_scoring': 1151, 'reranker_total': 7714, 'llm_response': 31957, 'post_generation_validation': 0, 'qa_total': 43285}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-004'], 'cited_ids': ['SSBR-001'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.864
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-001 reports 3-mercaptopropanol (MPL) as the functionalization reagent and -OH (hydroxyl) as the functional group [SSBR-001].

Evidence:
* Functionalization degree: approximately 70...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 28808 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 5, 'chroma_literature_search': 125, 'chroma_thesis_search': 95, 'chroma_total_search': 238, 'lexical_search': 41, 'source_fusion': 0, 'search_total': 285, 'search_candidates': 400, 'quality_scoring': 664, 'reranker_total': 50, 'llm_response': 27659, 'post_generation_validation': 0, 'qa_total': 28808}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-025', 'SSBR-084'], 'cited_ids': ['SSBR-002'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.749
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-002 uses MUA-derived carboxyl (-COOH) functionalization and is reported to provide the best overall balance of high strength, low rolling resistance, and high wet-skid resistance; ...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 11188 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 208, 'chroma_thesis_search': 165, 'chroma_total_search': 383, 'lexical_search': 55, 'source_fusion': 0, 'search_total': 443, 'search_candidates': 542, 'quality_scoring': 281, 'reranker_total': 53, 'llm_response': 10276, 'post_generation_validation': 0, 'qa_total': 11188}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.989
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The reported dDeltaG' values are SSBR-003: 398.85 kPa; SSBR-004: 285.96 kPa; SSBR-005: 51.14 kPa [SSBR-003][SSBR-004][SSBR-005].

Evidence:
* SSBR-003: dDeltaG' (silica flocculation) 39...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 23604 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 5, 'chroma_literature_search': 79, 'chroma_thesis_search': 78, 'chroma_total_search': 166, 'lexical_search': 32, 'source_fusion': 0, 'search_total': 210, 'search_candidates': 259, 'quality_scoring': 224, 'reranker_total': 21, 'llm_response': 23072, 'post_generation_validation': 4, 'qa_total': 23604}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-021', 'SSBR-031'], 'cited_ids': ['SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.890
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-021 is reported as dimethylamino (amino)-functionalized SSBR using DPE-NMe2 (1-(4-dimethylaminophenyl)-1-phenylethylene); key reported values include 4.8 wt%, 200 nm, 90-125 nm, -2...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 19484 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 3, 'embedding_query': 2, 'chroma_literature_search': 114, 'chroma_thesis_search': 76, 'chroma_total_search': 196, 'lexical_search': 38, 'source_fusion': 0, 'search_total': 240, 'search_candidates': 295, 'quality_scoring': 295, 'reranker_total': 41, 'llm_response': 18805, 'post_generation_validation': 0, 'qa_total': 19484}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-062', 'SSBR-099', 'SSBR-101'], 'cited_ids': ['SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.911
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The reported tire-performance values are SSBR-062: tan delta at 0 C 0.467, tan delta at 60 C 0.103 [SSBR-062].

Evidence:
* tanδ@60°C=0.103 similar to TESPD reference (0.105) Source: Ta...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 10752 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 90, 'chroma_thesis_search': 80, 'chroma_total_search': 180, 'lexical_search': 39, 'source_fusion': 0, 'search_total': 225, 'search_candidates': 293, 'quality_scoring': 284, 'reranker_total': 40, 'llm_response': 10096, 'post_generation_validation': 0, 'qa_total': 10752}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-026', 'SSBR-036', 'SSBR-081'], 'cited_ids': ['SSBR-026'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.939
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-026 studies β-myrcene (bio-based monoterpene) as the bio-based modification and carbon black as the filler system; the cited evidence links this route to improved carbon black disp...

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
