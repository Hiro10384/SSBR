# RAGAS Evaluation Report

**Generated At**: 2026-06-30T10:44:46.954305  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.957 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.746 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.944 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 25753 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 3268 | 9920 | 26966 | 0 | True |
| 2 | 3 | 279 | 33 | 7595 | 2 | True |
| 3 | 3 | 327 | 32 | 21249 | 0 | True |
| 4 | 3 | 401 | 6 | 21313 | 0 | True |
| 5 | 3 | 247 | 4 | 11361 | 0 | True |
| 6 | 3 | 354 | 6 | 47129 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 41758 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 7, 'embedding_query': 1, 'chroma_literature_search': 132, 'chroma_thesis_search': 110, 'chroma_total_search': 3014, 'lexical_search': 74, 'source_fusion': 0, 'search_total': 3105, 'search_candidates': 3268, 'quality_scoring': 1553, 'reranker_total': 9920, 'llm_response': 26966, 'post_generation_validation': 0, 'qa_total': 41758}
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
- **Response Time**: 8170 ms
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 95, 'chroma_thesis_search': 91, 'chroma_total_search': 196, 'lexical_search': 19, 'source_fusion': 4, 'search_total': 226, 'search_candidates': 279, 'quality_scoring': 227, 'reranker_total': 33, 'llm_response': 7595, 'post_generation_validation': 2, 'qa_total': 8170}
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
- **Response Time**: 22235 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 100, 'chroma_thesis_search': 115, 'chroma_total_search': 230, 'lexical_search': 54, 'source_fusion': 0, 'search_total': 292, 'search_candidates': 327, 'quality_scoring': 526, 'reranker_total': 32, 'llm_response': 21249, 'post_generation_validation': 0, 'qa_total': 22235}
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
- **Response Time**: 22186 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 100, 'chroma_thesis_search': 122, 'chroma_total_search': 236, 'lexical_search': 99, 'source_fusion': 0, 'search_total': 340, 'search_candidates': 401, 'quality_scoring': 396, 'reranker_total': 6, 'llm_response': 21313, 'post_generation_validation': 0, 'qa_total': 22186}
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
- **Response Time**: 12119 ms
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 0, 'embedding_query': 3, 'chroma_literature_search': 84, 'chroma_thesis_search': 79, 'chroma_total_search': 179, 'lexical_search': 36, 'source_fusion': 0, 'search_total': 228, 'search_candidates': 247, 'quality_scoring': 450, 'reranker_total': 4, 'llm_response': 11361, 'post_generation_validation': 0, 'qa_total': 12119}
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
- **Response Time**: 48049 ms
- **Stage Timings (ms)**: {'query_preprocess': 3, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 95, 'chroma_thesis_search': 104, 'chroma_total_search': 210, 'lexical_search': 72, 'source_fusion': 0, 'search_total': 287, 'search_candidates': 354, 'quality_scoring': 489, 'reranker_total': 6, 'llm_response': 47129, 'post_generation_validation': 0, 'qa_total': 48049}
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
