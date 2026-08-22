# RAGAS Evaluation Report

**Generated At**: 2026-06-30T10:26:47.995245  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 1.000 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.641 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.833 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 26236 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2256 | 7739 | 36741 | 0 | True |
| 2 | 3 | 331 | 49 | 26083 | 0 | True |
| 3 | 3 | 189 | 39 | 10797 | 0 | True |
| 4 | 3 | 345 | 24 | 9816 | 0 | True |
| 5 | 3 | 350 | 45 | 15375 | 0 | True |
| 6 | 3 | 356 | 48 | 44153 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 47639 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 2, 'embedding_query': 17, 'chroma_literature_search': 125, 'chroma_thesis_search': 119, 'chroma_total_search': 2082, 'lexical_search': 43, 'source_fusion': 0, 'search_total': 2156, 'search_candidates': 2256, 'quality_scoring': 871, 'reranker_total': 7739, 'llm_response': 36741, 'post_generation_validation': 0, 'qa_total': 47639}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-004'], 'cited_ids': ['SSBR-001'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.619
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
- **Response Time**: 27132 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 97, 'chroma_thesis_search': 85, 'chroma_total_search': 192, 'lexical_search': 41, 'source_fusion': 0, 'search_total': 237, 'search_candidates': 331, 'quality_scoring': 635, 'reranker_total': 49, 'llm_response': 26083, 'post_generation_validation': 0, 'qa_total': 27132}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-025', 'SSBR-084'], 'cited_ids': ['SSBR-002'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.510
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-002 uses MUA-derived carboxyl (-COOH) functionalization and is reported to provide the best overall balance of high strength, low rolling resistance, and high wet-skid resistance; ...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 11201 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 61, 'chroma_thesis_search': 48, 'chroma_total_search': 115, 'lexical_search': 31, 'source_fusion': 0, 'search_total': 149, 'search_candidates': 189, 'quality_scoring': 148, 'reranker_total': 39, 'llm_response': 10797, 'post_generation_validation': 0, 'qa_total': 11201}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.657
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
- **Response Time**: 10473 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 6, 'chroma_literature_search': 113, 'chroma_thesis_search': 107, 'chroma_total_search': 229, 'lexical_search': 53, 'source_fusion': 0, 'search_total': 289, 'search_candidates': 345, 'quality_scoring': 252, 'reranker_total': 24, 'llm_response': 9816, 'post_generation_validation': 0, 'qa_total': 10473}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-021', 'SSBR-031'], 'cited_ids': ['SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.734
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-021 is reported as dimethylamino (amino)-functionalized SSBR using DPE-NMe2 (1-(4-dimethylaminophenyl)-1-phenylethylene); key reported values include 4.8 wt%, 200 nm, 90-125 nm, -2...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 16065 ms
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 0, 'embedding_query': 14, 'chroma_literature_search': 94, 'chroma_thesis_search': 99, 'chroma_total_search': 200, 'lexical_search': 54, 'source_fusion': 0, 'search_total': 275, 'search_candidates': 350, 'quality_scoring': 260, 'reranker_total': 45, 'llm_response': 15375, 'post_generation_validation': 0, 'qa_total': 16065}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-062', 'SSBR-099', 'SSBR-101'], 'cited_ids': ['SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.696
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
- **Response Time**: 44908 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 100, 'chroma_thesis_search': 107, 'chroma_total_search': 228, 'lexical_search': 49, 'source_fusion': 0, 'search_total': 282, 'search_candidates': 356, 'quality_scoring': 304, 'reranker_total': 48, 'llm_response': 44153, 'post_generation_validation': 0, 'qa_total': 44908}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-026', 'SSBR-036', 'SSBR-081'], 'cited_ids': ['SSBR-026'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.631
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
