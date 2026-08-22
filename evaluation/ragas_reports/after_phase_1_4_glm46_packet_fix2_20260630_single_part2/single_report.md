# RAGAS Evaluation Report

**Generated At**: 2026-06-30T10:12:40.168642  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.961 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.737 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.889 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 29480 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2771 | 7852 | 34309 | 0 | True |
| 2 | 3 | 336 | 37 | 7811 | 0 | True |
| 3 | 3 | 234 | 6 | 23012 | 0 | True |
| 4 | 3 | 221 | 9 | 40929 | 0 | True |
| 5 | 3 | 305 | 4 | 14480 | 0 | True |
| 6 | 3 | 291 | 11 | 40471 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 46396 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 4, 'embedding_query': 3, 'chroma_literature_search': 122, 'chroma_thesis_search': 138, 'chroma_total_search': 2543, 'lexical_search': 95, 'source_fusion': 0, 'search_total': 2657, 'search_candidates': 2771, 'quality_scoring': 1414, 'reranker_total': 7852, 'llm_response': 34309, 'post_generation_validation': 0, 'qa_total': 46396}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-023', 'SSBR-043', 'SSBR-079'], 'cited_ids': ['SSBR-043'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.731
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-043 uses '[3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO)' as the nanosilica modifier at 7%; the cited evidence describes silane coating of nanosilica [SSBR-043].

Evidence...

---

### Sample 2: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 8513 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 93, 'chroma_thesis_search': 110, 'chroma_total_search': 214, 'lexical_search': 43, 'source_fusion': 3, 'search_total': 263, 'search_candidates': 336, 'quality_scoring': 293, 'reranker_total': 37, 'llm_response': 7811, 'post_generation_validation': 0, 'qa_total': 8513}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-100', 'SSBR-109'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.729
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: No. The cited source is rejected for SSBR formulation recommendations because it studies ENR/NR/silica composites, contains no experimental SSBR formulation, and mentions SSBR only as t...

---

### Sample 3: What does the Chigusa Yamada thesis report about f...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 23729 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 5, 'chroma_literature_search': 81, 'chroma_thesis_search': 70, 'chroma_total_search': 160, 'lexical_search': 32, 'source_fusion': 0, 'search_total': 202, 'search_candidates': 234, 'quality_scoring': 413, 'reranker_total': 6, 'llm_response': 23012, 'post_generation_validation': 0, 'qa_total': 23729}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.875
- **Answer Relevancy**: 0.851
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-4E18519220FC reports Chigusa Yamada's thesis on differently functionalized S-SBRs in silica-filled rubber compounds, covering alkoxy silyl and amine groups, linear/branched/star-...

---

### Sample 4: What sustainable filler is studied in the Priyanka...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 41515 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 6, 'chroma_literature_search': 77, 'chroma_thesis_search': 73, 'chroma_total_search': 163, 'lexical_search': 31, 'source_fusion': 0, 'search_total': 201, 'search_candidates': 221, 'quality_scoring': 288, 'reranker_total': 9, 'llm_response': 40929, 'post_generation_validation': 0, 'qa_total': 41515}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-50759ED70987', 'THESIS-5F2974759C9C', 'THESIS-AB1AB6BCDE52'], 'cited_ids': ['THESIS-AB1AB6BCDE52'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.413
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-AB1AB6BCDE52 studies hydrothermally treated Kraft lignin as a sustainable reinforcing filler for SSBR/BR tire compounds, including unmodified HTT lignin and surface-modified rout...

---

### Sample 5: What does the Somayeh Maghami thesis cover about s...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 15360 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 124, 'chroma_thesis_search': 95, 'chroma_total_search': 230, 'lexical_search': 47, 'source_fusion': 1, 'search_total': 284, 'search_candidates': 305, 'quality_scoring': 484, 'reranker_total': 4, 'llm_response': 14480, 'post_generation_validation': 0, 'qa_total': 15360}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-5F2974759C9C', 'THESIS-9F45A8016D26', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.824
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-FDB583170EF8 covers silica-filled tire tread compounds through viscoelastic properties linked to rolling resistance and wet skid resistance, including silica-filler networks, str...

---

### Sample 6: What reactive mixing conditions are reported in th...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 41364 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 97, 'chroma_thesis_search': 107, 'chroma_total_search': 216, 'lexical_search': 47, 'source_fusion': 0, 'search_total': 269, 'search_candidates': 291, 'quality_scoring': 513, 'reranker_total': 11, 'llm_response': 40471, 'post_generation_validation': 0, 'qa_total': 41364}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B', 'THESIS-9F45A8016D26'], 'cited_ids': ['THESIS-201642CB237B'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.872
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
