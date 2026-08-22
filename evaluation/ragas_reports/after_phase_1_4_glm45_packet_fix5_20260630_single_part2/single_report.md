# RAGAS Evaluation Report

**Generated At**: 2026-06-30T09:42:16.578231  
**Evaluation Mode**: single  
**Sample Count**: 6  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.664 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.644 | Whether answers directly address the question |
| **Context Precision** | 0.611 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.722 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 21309 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 3 | 2505 | 8855 | 13650 | 0 | True |
| 2 | 3 | 283 | 43 | 12991 | 0 | True |
| 3 | 3 | 402 | 0 | 26296 | 0 | True |
| 4 | 3 | 275 | 25 | 16001 | 0 | True |
| 5 | 3 | 329 | 0 | 24485 | 0 | True |
| 6 | 3 | 339 | 15 | 18012 | 0 | True |

---

## 3. Detailed Results

### Sample 1: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 26024 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 101, 'chroma_thesis_search': 111, 'chroma_total_search': 2361, 'lexical_search': 46, 'source_fusion': 0, 'search_total': 2408, 'search_candidates': 2505, 'quality_scoring': 982, 'reranker_total': 8855, 'llm_response': 13650, 'post_generation_validation': 0, 'qa_total': 26024}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-023', 'SSBR-043', 'SSBR-079'], 'cited_ids': ['SSBR-043'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.667
- **Answer Relevancy**: 0.714
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: In SSBR compounds, functionalization improves silica dispersion with alkoxysilane, amino, or epoxy functionality when the packet evidence shows stronger polymer-silica interaction, smal...

---

### Sample 2: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 13611 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 88, 'chroma_thesis_search': 77, 'chroma_total_search': 182, 'lexical_search': 38, 'source_fusion': 0, 'search_total': 220, 'search_candidates': 283, 'quality_scoring': 255, 'reranker_total': 43, 'llm_response': 12991, 'post_generation_validation': 0, 'qa_total': 13611}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-100', 'SSBR-109'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.667
- **Answer Relevancy**: 0.703
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: No. The cited source is rejected for SSBR formulation recommendations when it lacks an experimental SSBR formulation [SSBR-100].

Evidence:
* Knowledge-base status: rejected [SSBR-100]
...

---

### Sample 3: What does the Chigusa Yamada thesis report about f...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 27358 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 122, 'chroma_thesis_search': 137, 'chroma_total_search': 269, 'lexical_search': 81, 'source_fusion': 0, 'search_total': 355, 'search_candidates': 402, 'quality_scoring': 550, 'reranker_total': 0, 'llm_response': 26296, 'post_generation_validation': 0, 'qa_total': 27358}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.615
- **Answer Relevancy**: 0.433
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: THESIS-201642CB237B is reported as insufficient evidence-functionalized SSBR using insufficient evidence; key reported values include 100-200 nm [THESIS-201642CB237B].

Evidence:
* Opti...

---

### Sample 4: What sustainable filler is studied in the Priyanka...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 16594 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 3, 'embedding_query': 0, 'chroma_literature_search': 115, 'chroma_thesis_search': 93, 'chroma_total_search': 209, 'lexical_search': 31, 'source_fusion': 0, 'search_total': 243, 'search_candidates': 275, 'quality_scoring': 232, 'reranker_total': 25, 'llm_response': 16001, 'post_generation_validation': 0, 'qa_total': 16594}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-50759ED70987', 'THESIS-5F2974759C9C', 'THESIS-AB1AB6BCDE52'], 'cited_ids': ['THESIS-50759ED70987', 'THESIS-5F2974759C9C', 'THESIS-AB1AB6BCDE52'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.652
- **Answer Relevancy**: 0.630
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records add dissertation-scale evidence for functionalized S-SBR, silica/silane interactions, processing variables, and tire performance [THESIS-AB1AB6BCDE52][THESIS-50759ED7...

---

### Sample 5: What does the Somayeh Maghami thesis cover about s...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 25360 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 24, 'chroma_literature_search': 107, 'chroma_thesis_search': 130, 'chroma_total_search': 242, 'lexical_search': 31, 'source_fusion': 0, 'search_total': 298, 'search_candidates': 329, 'quality_scoring': 470, 'reranker_total': 0, 'llm_response': 24485, 'post_generation_validation': 0, 'qa_total': 25360}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-5F2974759C9C', 'THESIS-9F45A8016D26', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-5F2974759C9C', 'THESIS-9F45A8016D26', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.429
- **Answer Relevancy**: 0.828
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The thesis records add dissertation-scale evidence for functionalized S-SBR, silica/silane interactions, processing variables, and tire performance [THESIS-9F45A8016D26][THESIS-FDB58317...

---

### Sample 6: What reactive mixing conditions are reported in th...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 18908 ms
- **Stage Timings (ms)**: {'query_preprocess': 6, 'sample_content_load': 2, 'embedding_query': 4, 'chroma_literature_search': 134, 'chroma_thesis_search': 101, 'chroma_total_search': 251, 'lexical_search': 48, 'source_fusion': 0, 'search_total': 316, 'search_candidates': 339, 'quality_scoring': 447, 'reranker_total': 15, 'llm_response': 18012, 'post_generation_validation': 0, 'qa_total': 18908}
- **Evidence Packets**: 3
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B', 'THESIS-9F45A8016D26'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-201642CB237B'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 3}
- **Faithfulness**: 0.952
- **Answer Relevancy**: 0.557
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Silica-silane-rubber mixing guidance centers on dump-temperature control, silanization time, and delayed zinc oxide or additive handling [THESIS-201642CB237B][THESIS-10598DF05486].

Evi...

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
