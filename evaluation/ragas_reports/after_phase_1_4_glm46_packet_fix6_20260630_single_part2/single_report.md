# RAGAS Evaluation Report

**Generated At**: 2026-06-30T11:07:57.049000  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.870 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.836 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 24639 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2719 | 7237 | 39523 | 0 | True |
| 2 | 3 | 364 | 42 | 6929 | 0 | True |
| 3 | 3 | 639 | 8 | 9855 | 0 | True |
| 4 | 3 | 380 | 6 | 15515 | 0 | True |
| 5 | 3 | 261 | 14 | 9882 | 0 | True |
| 6 | 3 | 520 | 18 | 49771 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 50626 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 171, 'chroma_thesis_search': 148, 'chroma_total_search': 2560, 'lexical_search': 44, 'source_fusion': 0, 'search_total': 2616, 'search_candidates': 2719, 'quality_scoring': 1093, 'reranker_total': 7237, 'llm_response': 39523, 'post_generation_validation': 0, 'qa_total': 50626}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-023', 'SSBR-043', 'SSBR-079'], 'cited_ids': ['SSBR-043'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.939
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-043 uses '[3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO)' as the nanosilica modifier at 7%; the cited evidence describes silane coating of nanosilica [SSBR-043].

Evidence...

---

### Sample 2: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 7786 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 108, 'chroma_thesis_search': 108, 'chroma_total_search': 225, 'lexical_search': 55, 'source_fusion': 0, 'search_total': 287, 'search_candidates': 364, 'quality_scoring': 421, 'reranker_total': 42, 'llm_response': 6929, 'post_generation_validation': 0, 'qa_total': 7786}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-100', 'SSBR-109'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.775
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: No. The cited source is rejected for SSBR formulation recommendations because it studies ENR/NR/silica composites, contains no experimental SSBR formulation, and mentions SSBR only as t...

---

### Sample 3: What does the Chigusa Yamada thesis report about f...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 11143 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 135, 'chroma_thesis_search': 213, 'chroma_total_search': 364, 'lexical_search': 202, 'source_fusion': 2, 'search_total': 574, 'search_candidates': 639, 'quality_scoring': 559, 'reranker_total': 8, 'llm_response': 9855, 'post_generation_validation': 0, 'qa_total': 11143}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.851
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-4E18519220FC reports Chigusa Yamada's thesis on differently functionalized S-SBRs in silica-filled rubber compounds, covering alkoxy silyl and amine groups, linear/branched/star-...

---

### Sample 4: What sustainable filler is studied in the Priyanka...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 16385 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 145, 'chroma_thesis_search': 111, 'chroma_total_search': 272, 'lexical_search': 65, 'source_fusion': 2, 'search_total': 344, 'search_candidates': 380, 'quality_scoring': 406, 'reranker_total': 6, 'llm_response': 15515, 'post_generation_validation': 0, 'qa_total': 16385}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-50759ED70987', 'THESIS-5F2974759C9C', 'THESIS-AB1AB6BCDE52'], 'cited_ids': ['THESIS-AB1AB6BCDE52'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.500
- **Answer Relevancy**: 0.708
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-AB1AB6BCDE52 studies hydrothermally treated Kraft lignin as the sustainable reinforcing filler for SSBR/BR tire compounds [THESIS-AB1AB6BCDE52].

Evidence:
* THESIS-AB1AB6BCDE52:...

---

### Sample 5: What does the Somayeh Maghami thesis cover about s...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 10836 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 1, 'chroma_literature_search': 87, 'chroma_thesis_search': 93, 'chroma_total_search': 192, 'lexical_search': 41, 'source_fusion': 0, 'search_total': 240, 'search_candidates': 261, 'quality_scoring': 564, 'reranker_total': 14, 'llm_response': 9882, 'post_generation_validation': 0, 'qa_total': 10836}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-5F2974759C9C', 'THESIS-9F45A8016D26', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.844
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-FDB583170EF8 covers silica-filled tire tread compounds through viscoelastic properties linked to rolling resistance and wet skid resistance, including silica-filler networks, str...

---

### Sample 6: What reactive mixing conditions are reported in th...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 51057 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 276, 'chroma_thesis_search': 144, 'chroma_total_search': 437, 'lexical_search': 54, 'source_fusion': 0, 'search_total': 498, 'search_candidates': 520, 'quality_scoring': 660, 'reranker_total': 18, 'llm_response': 49771, 'post_generation_validation': 0, 'qa_total': 51057}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B', 'THESIS-9F45A8016D26'], 'cited_ids': ['THESIS-201642CB237B'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.897
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-201642CB237B reports silica/TESPT/S-SBR/BR reactive mixing with a 130-160 C dump-temperature window, at least 10 minutes at 150 C for complete coupling, and later zinc oxide addi...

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
