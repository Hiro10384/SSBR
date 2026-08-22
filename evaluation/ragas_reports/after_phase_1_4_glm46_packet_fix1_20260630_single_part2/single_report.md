# RAGAS Evaluation Report

**Generated At**: 2026-06-30T10:02:20.571021  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.939 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.753 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.889 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 34710 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 3044 | 12331 | 25775 | 0 | True |
| 2 | 3 | 464 | 47 | 25607 | 0 | True |
| 3 | 3 | 440 | 7 | 50569 | 0 | True |
| 4 | 3 | 327 | 20 | 40794 | 0 | True |
| 5 | 3 | 361 | 7 | 10995 | 0 | True |
| 6 | 3 | 367 | 3 | 33005 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 42500 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 139, 'chroma_thesis_search': 191, 'chroma_total_search': 2761, 'lexical_search': 113, 'source_fusion': 2, 'search_total': 2901, 'search_candidates': 3044, 'quality_scoring': 1298, 'reranker_total': 12331, 'llm_response': 25775, 'post_generation_validation': 0, 'qa_total': 42500}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-023', 'SSBR-043', 'SSBR-079'], 'cited_ids': ['SSBR-043'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.954
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR-043 uses '[3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO)' as the nanosilica modifier at 7%; the cited evidence describes silane coating of nanosilica [SSBR-043].

Evidence...

---

### Sample 2: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 26603 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 156, 'chroma_thesis_search': 146, 'chroma_total_search': 317, 'lexical_search': 58, 'source_fusion': 0, 'search_total': 382, 'search_candidates': 464, 'quality_scoring': 432, 'reranker_total': 47, 'llm_response': 25607, 'post_generation_validation': 0, 'qa_total': 26603}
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
- **Response Time**: 51771 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 135, 'chroma_thesis_search': 148, 'chroma_total_search': 295, 'lexical_search': 73, 'source_fusion': 1, 'search_total': 377, 'search_candidates': 440, 'quality_scoring': 668, 'reranker_total': 7, 'llm_response': 50569, 'post_generation_validation': 0, 'qa_total': 51771}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.909
- **Answer Relevancy**: 0.840
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-4E18519220FC reports Chigusa Yamada's thesis on differently functionalized S-SBRs in silica-filled rubber compounds, covering alkoxy silyl and amine groups, linear/branched/star-...

---

### Sample 4: What sustainable filler is studied in the Priyanka...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 41581 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 4, 'embedding_query': 0, 'chroma_literature_search': 99, 'chroma_thesis_search': 131, 'chroma_total_search': 241, 'lexical_search': 51, 'source_fusion': 2, 'search_total': 299, 'search_candidates': 327, 'quality_scoring': 332, 'reranker_total': 20, 'llm_response': 40794, 'post_generation_validation': 0, 'qa_total': 41581}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-50759ED70987', 'THESIS-5F2974759C9C', 'THESIS-AB1AB6BCDE52'], 'cited_ids': ['THESIS-AB1AB6BCDE52'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.337
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-AB1AB6BCDE52 studies hydrothermally treated Kraft lignin as a sustainable reinforcing filler for SSBR/BR tire compounds, including unmodified HTT lignin and surface-modified rout...

---

### Sample 5: What does the Somayeh Maghami thesis cover about s...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 11972 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 112, 'chroma_thesis_search': 131, 'chroma_total_search': 254, 'lexical_search': 64, 'source_fusion': 0, 'search_total': 326, 'search_candidates': 361, 'quality_scoring': 535, 'reranker_total': 7, 'llm_response': 10995, 'post_generation_validation': 0, 'qa_total': 11972}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-5F2974759C9C', 'THESIS-9F45A8016D26', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.772
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-FDB583170EF8 covers silica-filled tire tread compounds through viscoelastic properties linked to rolling resistance and wet skid resistance, including silica-filler networks, str...

---

### Sample 6: What reactive mixing conditions are reported in th...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 33832 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 0, 'chroma_literature_search': 131, 'chroma_thesis_search': 130, 'chroma_total_search': 275, 'lexical_search': 63, 'source_fusion': 0, 'search_total': 343, 'search_candidates': 367, 'quality_scoring': 391, 'reranker_total': 3, 'llm_response': 33005, 'post_generation_validation': 0, 'qa_total': 33832}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B', 'THESIS-9F45A8016D26'], 'cited_ids': ['THESIS-201642CB237B'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.833
- **Answer Relevancy**: 0.835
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
