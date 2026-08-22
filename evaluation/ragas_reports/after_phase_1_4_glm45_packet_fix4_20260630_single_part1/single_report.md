# RAGAS Evaluation Report

**Generated At**: 2026-06-30T08:57:48.010861  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.785 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.832 | Whether answers directly address the question |
| **Context Precision** | 0.833 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.778 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 18684 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2904 | 15097 | 14883 | 0 | True |
| 2 | 3 | 751 | 60 | 14837 | 0 | True |
| 3 | 3 | 774 | 61 | 15027 | 0 | True |
| 4 | 3 | 797 | 43 | 15488 | 1 | True |
| 5 | 3 | 579 | 46 | 12181 | 0 | True |
| 6 | 3 | 409 | 67 | 13210 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 34941 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 299, 'chroma_thesis_search': 164, 'chroma_total_search': 2637, 'lexical_search': 85, 'source_fusion': 0, 'search_total': 2740, 'search_candidates': 2904, 'quality_scoring': 2008, 'reranker_total': 15097, 'llm_response': 14883, 'post_generation_validation': 0, 'qa_total': 34941}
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
- **Response Time**: 16558 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 5, 'chroma_literature_search': 215, 'chroma_thesis_search': 223, 'chroma_total_search': 470, 'lexical_search': 74, 'source_fusion': 0, 'search_total': 555, 'search_candidates': 751, 'quality_scoring': 858, 'reranker_total': 60, 'llm_response': 14837, 'post_generation_validation': 0, 'qa_total': 16558}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-025', 'SSBR-084'], 'cited_ids': ['SSBR-002'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.742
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
- **Response Time**: 16274 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 5, 'chroma_literature_search': 224, 'chroma_thesis_search': 253, 'chroma_total_search': 492, 'lexical_search': 140, 'source_fusion': 0, 'search_total': 646, 'search_candidates': 774, 'quality_scoring': 366, 'reranker_total': 61, 'llm_response': 15027, 'post_generation_validation': 0, 'qa_total': 16274}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.917
- **Answer Relevancy**: 0.965
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The reported dDeltaG' values are SSBR-003: 398.85 kPa; SSBR-004: 285.96 kPa; SSBR-005: 51.14 kPa [SSBR-003][SSBR-004][SSBR-005].

Evidence:
* -Si-(OCH2CH3)3 (alkoxysilane); 3-mercaptopr...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 16845 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 3, 'chroma_literature_search': 270, 'chroma_thesis_search': 199, 'chroma_total_search': 489, 'lexical_search': 129, 'source_fusion': 0, 'search_total': 629, 'search_candidates': 797, 'quality_scoring': 471, 'reranker_total': 43, 'llm_response': 15488, 'post_generation_validation': 1, 'qa_total': 16845}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-021', 'SSBR-031'], 'cited_ids': ['SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.625
- **Answer Relevancy**: 0.888
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-021 is reported as dimethylamino (amino)-functionalized SSBR using DPE-NMe2 (1-(4-dimethylaminophenyl)-1-phenylethylene); key reported values include 4.8 wt%, 200 nm, 90-125 nm, 0....

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 13360 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 165, 'chroma_thesis_search': 179, 'chroma_total_search': 375, 'lexical_search': 70, 'source_fusion': 0, 'search_total': 455, 'search_candidates': 579, 'quality_scoring': 481, 'reranker_total': 46, 'llm_response': 12181, 'post_generation_validation': 0, 'qa_total': 13360}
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
- **Response Time**: 14128 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 3, 'chroma_literature_search': 136, 'chroma_thesis_search': 104, 'chroma_total_search': 252, 'lexical_search': 46, 'source_fusion': 0, 'search_total': 307, 'search_candidates': 409, 'quality_scoring': 361, 'reranker_total': 67, 'llm_response': 13210, 'post_generation_validation': 0, 'qa_total': 14128}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-026', 'SSBR-036', 'SSBR-081'], 'cited_ids': ['SSBR-026'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.333
- **Answer Relevancy**: 0.655
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: In SSBR compounds, functionalization improves silica dispersion with alkoxysilane, amino, or epoxy functionality when the packet evidence shows stronger polymer-silica interaction, smal...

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
