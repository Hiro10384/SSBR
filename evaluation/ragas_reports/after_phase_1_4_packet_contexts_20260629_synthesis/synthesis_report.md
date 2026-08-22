# RAGAS Evaluation Report

**Generated At**: 2026-06-29T16:10:24.680747  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.762 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.666 | Whether answers directly address the question |
| **Context Precision** | 0.448 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.646 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 44561 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3141 | 16991 | 39190 | 0 | True |
| 2 | 5 | 732 | 181 | 46880 | 0 | True |
| 3 | 5 | 465 | 311 | 23901 | 0 | True |
| 4 | 5 | 488 | 263 | 30254 | 0 | True |
| 5 | 5 | 327 | 288 | 41958 | 1 | True |
| 6 | 5 | 421 | 288 | 33027 | 0 | True |
| 7 | 5 | 525 | 78 | 56669 | 0 | True |
| 8 | 5 | 1056 | 48 | 51664 | 1 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 60760 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 3, 'embedding_query': 13, 'chroma_literature_search': 140, 'chroma_thesis_search': 149, 'chroma_total_search': 2896, 'lexical_search': 74, 'source_fusion': 0, 'search_total': 2999, 'search_candidates': 3141, 'quality_scoring': 1291, 'reranker_total': 16991, 'synthesis_prompt_and_aggregation': 39231, 'llm_response': 39190, 'post_generation_validation': 0, 'synthesis_total': 60760}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-018', 'SSBR-021', 'SSBR-061'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.750
- **Answer Relevancy**: 0.787
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited evidence supports silica-dispersion improvement through polymer-filler interaction and aggregate-size or Payne-effect evidence [SSBR-021][SSBR-018].

Evidence:
* Improved sili...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 48898 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 13, 'embedding_query': 22, 'chroma_literature_search': 290, 'chroma_thesis_search': 174, 'chroma_total_search': 477, 'lexical_search': 61, 'source_fusion': 0, 'search_total': 580, 'search_candidates': 732, 'quality_scoring': 1027, 'reranker_total': 181, 'synthesis_prompt_and_aggregation': 46900, 'llm_response': 46880, 'post_generation_validation': 0, 'synthesis_total': 48898}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.667
- **Answer Relevancy**: 0.700
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited MPTES evidence supports a trade-off between stronger dispersion/dynamic benefits and mechanical-strength limits at higher functionalization [SSBR-005][SSBR-003].

Evidence:
* ...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 25341 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 133, 'chroma_thesis_search': 120, 'chroma_total_search': 261, 'lexical_search': 58, 'source_fusion': 0, 'search_total': 327, 'search_candidates': 465, 'quality_scoring': 586, 'reranker_total': 311, 'synthesis_prompt_and_aggregation': 23916, 'llm_response': 23901, 'post_generation_validation': 0, 'synthesis_total': 25341}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-004', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.273
- **Answer Relevancy**: 0.702
- **Context Precision**: 0.250
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited packets support the comparison through source-specific functional group, reagent, and performance evidence [SSBR-004][SSBR-002].

Evidence:
* improved compared to SSBR-g-MPTES...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 31852 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 119, 'chroma_thesis_search': 147, 'chroma_total_search': 276, 'lexical_search': 66, 'source_fusion': 0, 'search_total': 352, 'search_candidates': 488, 'quality_scoring': 768, 'reranker_total': 263, 'synthesis_prompt_and_aggregation': 30269, 'llm_response': 30254, 'post_generation_validation': 0, 'synthesis_total': 31852}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.664
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited evidence links wet-grip and rolling-resistance balance to reported tan delta and dispersion findings [SSBR-062][SSBR-076].

Evidence:
* ESSBR with 20% epoxy degree used as mac...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 43262 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 101, 'chroma_thesis_search': 81, 'chroma_total_search': 190, 'lexical_search': 42, 'source_fusion': 0, 'search_total': 239, 'search_candidates': 327, 'quality_scoring': 622, 'reranker_total': 288, 'synthesis_prompt_and_aggregation': 41974, 'llm_response': 41958, 'post_generation_validation': 1, 'synthesis_total': 43262}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021', 'SSBR-052'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.710
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited evidence compares chain-end and in-chain amino routes through DPE/NMe2 placement, aggregate-size, Payne-effect, and Tg evidence [SSBR-021][SSBR-018].

Evidence:
* Improved sil...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 34506 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 111, 'chroma_thesis_search': 102, 'chroma_total_search': 222, 'lexical_search': 55, 'source_fusion': 0, 'search_total': 285, 'search_candidates': 421, 'quality_scoring': 604, 'reranker_total': 288, 'synthesis_prompt_and_aggregation': 33061, 'llm_response': 33027, 'post_generation_validation': 0, 'synthesis_total': 34506}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['SSBR-052', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.643
- **Answer Relevancy**: 0.435
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited thesis packets extend the journal evidence with dissertation-level mechanisms, processing variables, and tire-performance context [THESIS-4E18519220FC][THESIS-FDB583170EF8].

...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 58168 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 4, 'embedding_query': 5, 'chroma_literature_search': 141, 'chroma_thesis_search': 194, 'chroma_total_search': 346, 'lexical_search': 131, 'source_fusion': 0, 'search_total': 491, 'search_candidates': 525, 'quality_scoring': 712, 'reranker_total': 78, 'synthesis_prompt_and_aggregation': 56717, 'llm_response': 56669, 'post_generation_validation': 0, 'synthesis_total': 58168}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The cited thesis evidence supports processing guidance on dump temperature, silanization time, and zinc oxide/additive handling [THESIS-201642CB237B][THESIS-1C8B676440CE].

Evidence:
* ...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 53704 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 13, 'embedding_query': 3, 'chroma_literature_search': 402, 'chroma_thesis_search': 180, 'chroma_total_search': 647, 'lexical_search': 198, 'source_fusion': 0, 'search_total': 869, 'search_candidates': 1056, 'quality_scoring': 802, 'reranker_total': 48, 'synthesis_prompt_and_aggregation': 51697, 'llm_response': 51664, 'post_generation_validation': 1, 'synthesis_total': 53704}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100', 'THESIS-1C8B676440CE', 'THESIS-73BD0D3B5E67'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Validity should be decided from the cited source-status evidence rather than inferred from formulation experience [SSBR-100][THESIS-73BD0D3B5E67].

Evidence:
* The paper studies ENR33 a...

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
