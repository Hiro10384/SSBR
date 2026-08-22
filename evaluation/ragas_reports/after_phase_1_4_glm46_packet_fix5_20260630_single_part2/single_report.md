# RAGAS Evaluation Report

**Generated At**: 2026-06-30T10:59:20.455375  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.972 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.748 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 32560 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2455 | 7011 | 40906 | 0 | True |
| 2 | 3 | 343 | 36 | 7967 | 0 | True |
| 3 | 3 | 237 | 4 | 38120 | 0 | True |
| 4 | 3 | 258 | 5 | 35959 | 0 | True |
| 5 | 3 | 271 | 6 | 13309 | 0 | True |
| 6 | 3 | 251 | 6 | 44772 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 51584 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 169, 'chroma_thesis_search': 104, 'chroma_total_search': 2262, 'lexical_search': 44, 'source_fusion': 0, 'search_total': 2324, 'search_candidates': 2455, 'quality_scoring': 1172, 'reranker_total': 7011, 'llm_response': 40906, 'post_generation_validation': 0, 'qa_total': 51584}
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
- **Response Time**: 8661 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 99, 'chroma_thesis_search': 100, 'chroma_total_search': 211, 'lexical_search': 33, 'source_fusion': 4, 'search_total': 253, 'search_candidates': 343, 'quality_scoring': 290, 'reranker_total': 36, 'llm_response': 7967, 'post_generation_validation': 0, 'qa_total': 8661}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-100', 'SSBR-109'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.782
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: No. The cited source is rejected for SSBR formulation recommendations because it studies ENR/NR/silica composites, contains no experimental SSBR formulation, and mentions SSBR only as t...

---

### Sample 3: What does the Chigusa Yamada thesis report about f...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 38802 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 82, 'chroma_thesis_search': 80, 'chroma_total_search': 167, 'lexical_search': 39, 'source_fusion': 0, 'search_total': 212, 'search_candidates': 237, 'quality_scoring': 373, 'reranker_total': 4, 'llm_response': 38120, 'post_generation_validation': 0, 'qa_total': 38802}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.840
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-4E18519220FC reports Chigusa Yamada's thesis on differently functionalized S-SBRs in silica-filled rubber compounds, covering alkoxy silyl and amine groups, linear/branched/star-...

---

### Sample 4: What sustainable filler is studied in the Priyanka...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 36711 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 91, 'chroma_thesis_search': 79, 'chroma_total_search': 182, 'lexical_search': 43, 'source_fusion': 4, 'search_total': 236, 'search_candidates': 258, 'quality_scoring': 388, 'reranker_total': 5, 'llm_response': 35959, 'post_generation_validation': 0, 'qa_total': 36711}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-50759ED70987', 'THESIS-5F2974759C9C', 'THESIS-AB1AB6BCDE52'], 'cited_ids': ['THESIS-AB1AB6BCDE52'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.337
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
- **Response Time**: 14111 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 109, 'chroma_thesis_search': 85, 'chroma_total_search': 205, 'lexical_search': 38, 'source_fusion': 0, 'search_total': 251, 'search_candidates': 271, 'quality_scoring': 461, 'reranker_total': 6, 'llm_response': 13309, 'post_generation_validation': 0, 'qa_total': 14111}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-5F2974759C9C', 'THESIS-9F45A8016D26', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.772
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-FDB583170EF8 covers silica-filled tire tread compounds through viscoelastic properties linked to rolling resistance and wet skid resistance, including silica-filler networks, str...

---

### Sample 6: What reactive mixing conditions are reported in th...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 45493 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 82, 'chroma_thesis_search': 82, 'chroma_total_search': 175, 'lexical_search': 46, 'source_fusion': 0, 'search_total': 228, 'search_candidates': 251, 'quality_scoring': 398, 'reranker_total': 6, 'llm_response': 44772, 'post_generation_validation': 0, 'qa_total': 45493}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B', 'THESIS-9F45A8016D26'], 'cited_ids': ['THESIS-201642CB237B'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.816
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
