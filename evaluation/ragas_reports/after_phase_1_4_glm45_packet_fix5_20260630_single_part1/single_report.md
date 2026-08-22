# RAGAS Evaluation Report

**Generated At**: 2026-06-30T09:26:45.275914  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.972 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.852 | Whether answers directly address the question |
| **Context Precision** | 0.917 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.833 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 16346 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2433 | 7795 | 12665 | 0 | True |
| 2 | 3 | 279 | 56 | 14897 | 0 | True |
| 3 | 3 | 335 | 31 | 15058 | 0 | True |
| 4 | 3 | 242 | 37 | 14563 | 0 | True |
| 5 | 3 | 275 | 31 | 13053 | 0 | True |
| 6 | 3 | 267 | 53 | 13212 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 23978 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 100, 'chroma_thesis_search': 101, 'chroma_total_search': 2200, 'lexical_search': 84, 'source_fusion': 0, 'search_total': 2291, 'search_candidates': 2433, 'quality_scoring': 1062, 'reranker_total': 7795, 'llm_response': 12665, 'post_generation_validation': 0, 'qa_total': 23978}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-004'], 'cited_ids': ['SSBR-001'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.862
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
- **Response Time**: 15858 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 102, 'chroma_thesis_search': 77, 'chroma_total_search': 179, 'lexical_search': 31, 'source_fusion': 0, 'search_total': 211, 'search_candidates': 279, 'quality_scoring': 579, 'reranker_total': 56, 'llm_response': 14897, 'post_generation_validation': 0, 'qa_total': 15858}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-025', 'SSBR-084'], 'cited_ids': ['SSBR-002'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.696
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited evidence packets support the source-specific findings below [SSBR-002].

Evidence:
* In-chain functionalized SSBR with carboxyl groups (-COOH) from MUA grafting provides dual ...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 15699 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 103, 'chroma_thesis_search': 95, 'chroma_total_search': 214, 'lexical_search': 38, 'source_fusion': 0, 'search_total': 252, 'search_candidates': 335, 'quality_scoring': 258, 'reranker_total': 31, 'llm_response': 15058, 'post_generation_validation': 0, 'qa_total': 15699}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.989
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The reported dDeltaG' values are SSBR-003: 398.85 kPa; SSBR-004: 285.96 kPa; SSBR-005: 51.14 kPa [SSBR-003][SSBR-004][SSBR-005].

Evidence:
* SSBR-003: dDeltaG' (silica flocculation) 39...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 15091 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 95, 'chroma_thesis_search': 78, 'chroma_total_search': 173, 'lexical_search': 22, 'source_fusion': 0, 'search_total': 211, 'search_candidates': 242, 'quality_scoring': 216, 'reranker_total': 37, 'llm_response': 14563, 'post_generation_validation': 0, 'qa_total': 15091}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-021', 'SSBR-031'], 'cited_ids': ['SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.796
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-021 is reported as dimethylamino (amino)-functionalized SSBR using DPE-NMe2 (1-(4-dimethylaminophenyl)-1-phenylethylene); key reported values include 4.8 wt%, 200 nm, 90-125 nm, -2...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 13653 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 91, 'chroma_thesis_search': 84, 'chroma_total_search': 175, 'lexical_search': 31, 'source_fusion': 15, 'search_total': 222, 'search_candidates': 275, 'quality_scoring': 252, 'reranker_total': 31, 'llm_response': 13053, 'post_generation_validation': 0, 'qa_total': 13653}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-062', 'SSBR-099', 'SSBR-101'], 'cited_ids': ['SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.878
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
- **Response Time**: 13800 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 78, 'chroma_thesis_search': 85, 'chroma_total_search': 163, 'lexical_search': 31, 'source_fusion': 0, 'search_total': 194, 'search_candidates': 267, 'quality_scoring': 228, 'reranker_total': 53, 'llm_response': 13212, 'post_generation_validation': 0, 'qa_total': 13800}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-026', 'SSBR-036', 'SSBR-081'], 'cited_ids': ['SSBR-026'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.893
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
