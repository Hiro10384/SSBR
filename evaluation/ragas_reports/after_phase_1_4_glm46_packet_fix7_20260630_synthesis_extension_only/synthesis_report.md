# RAGAS Evaluation Report

**Generated At**: 2026-06-30T11:30:57.529126  
**Evaluation Mode**: synthesis  
**Sample Count**: 1  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 1.000 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.987 | Whether answers directly address the question |
| **Context Precision** | 1.000 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 29678 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2020 | 8443 | 17667 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 29678 ms
- **Stage Timings (ms)**: {'query_preprocess': 3, 'sample_content_load': 0, 'embedding_query': 0, 'chroma_literature_search': 99, 'chroma_thesis_search': 84, 'chroma_total_search': 1840, 'lexical_search': 48, 'source_fusion': 1, 'search_total': 1898, 'search_candidates': 2020, 'quality_scoring': 1436, 'reranker_total': 8443, 'synthesis_prompt_and_aggregation': 17695, 'llm_response': 17667, 'post_generation_validation': 0, 'synthesis_total': 29678}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.987
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: The English thesis records add dissertation-scale evidence on functionalized S-SBR in silica-filled tire compounds: Chigusa Yamada covers alkoxy-silyl and amine functionalization, linea...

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
