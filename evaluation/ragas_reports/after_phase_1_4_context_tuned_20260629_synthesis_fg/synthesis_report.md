# RAGAS Evaluation Report

**Generated At**: 2026-06-29T11:10:12.734180  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.000 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.930 | Whether answers directly address the question |
| **Context Precision** | 0.407 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.677 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 53931 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3946 | 17395 | 47761 | 0 | True |
| 2 | 5 | 670 | 195 | 25313 | 0 | True |
| 3 | 5 | 521 | 317 | 40574 | 1 | True |
| 4 | 5 | 409 | 425 | 66284 | 0 | True |
| 5 | 5 | 697 | 297 | 45767 | 0 | True |
| 6 | 5 | 414 | 271 | 54520 | 1 | True |
| 7 | 5 | 315 | 70 | 69349 | 1 | True |
| 8 | 5 | 514 | 46 | 47551 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 70945 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 6, 'embedding_query': 2, 'chroma_literature_search': 149, 'chroma_thesis_search': 141, 'chroma_total_search': 3734, 'lexical_search': 53, 'source_fusion': 0, 'search_total': 3807, 'search_candidates': 3946, 'quality_scoring': 1733, 'reranker_total': 17395, 'synthesis_prompt_and_aggregation': 47792, 'llm_response': 47761, 'post_generation_validation': 0, 'synthesis_total': 70945}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-061', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.997
- **Context Precision**: 0.804
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization significantly improves silica dispersion in SSBR compounds by introducing polar functional groups that establish strong interfacial interactions with silica surface hydroxyls, thereb...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 27283 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 125, 'chroma_thesis_search': 136, 'chroma_total_search': 271, 'lexical_search': 62, 'source_fusion': 0, 'search_total': 342, 'search_candidates': 670, 'quality_scoring': 1024, 'reranker_total': 195, 'synthesis_prompt_and_aggregation': 25329, 'llm_response': 25313, 'post_generation_validation': 0, 'synthesis_total': 27283}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.908
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series creates a distinct trade-off where enhanced filler dispersion and dynamic mechanical properties are achieved at the expense of bul...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 42123 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 157, 'chroma_thesis_search': 121, 'chroma_total_search': 297, 'lexical_search': 96, 'source_fusion': 0, 'search_total': 401, 'search_candidates': 521, 'quality_scoring': 629, 'reranker_total': 317, 'synthesis_prompt_and_aggregation': 40592, 'llm_response': 40574, 'post_generation_validation': 1, 'synthesis_total': 42123}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.899
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: High-level alkoxysilane functionalization provides superior filler dispersion and dynamic mechanical properties compared to carboxyl functionalization, though it compromises mechanical strength due to...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 67988 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 104, 'chroma_thesis_search': 104, 'chroma_total_search': 219, 'lexical_search': 65, 'source_fusion': 1, 'search_total': 293, 'search_candidates': 409, 'quality_scoring': 794, 'reranker_total': 425, 'synthesis_prompt_and_aggregation': 66299, 'llm_response': 66284, 'post_generation_validation': 0, 'synthesis_total': 67988}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.889
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance primarily through macromolecular coupling agents that enhance silica dispersion and modify polymer-filler interactions. Specifically, epox...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 47637 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 116, 'chroma_thesis_search': 140, 'chroma_total_search': 267, 'lexical_search': 89, 'source_fusion': 1, 'search_total': 366, 'search_candidates': 697, 'quality_scoring': 803, 'reranker_total': 297, 'synthesis_prompt_and_aggregation': 45786, 'llm_response': 45767, 'post_generation_validation': 0, 'synthesis_total': 47637}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.902
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end and in-chain amino functionalization both enhance silica dispersion and mechanical properties in SSBR composites, but differ significantly in functionalization density and molecular architec...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 55961 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 98, 'chroma_thesis_search': 117, 'chroma_total_search': 224, 'lexical_search': 71, 'source_fusion': 3, 'search_total': 309, 'search_candidates': 414, 'quality_scoring': 638, 'reranker_total': 271, 'synthesis_prompt_and_aggregation': 54547, 'llm_response': 54520, 'post_generation_validation': 1, 'synthesis_total': 55961}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.995
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: English thesis records extend evidence on functionalized S-SBR in silica-filled tire compounds by providing systematic comparisons across multiple functional groups and polymer architectures, rather t...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 70499 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 2, 'embedding_query': 1, 'chroma_literature_search': 120, 'chroma_thesis_search': 93, 'chroma_total_search': 226, 'lexical_search': 45, 'source_fusion': 1, 'search_total': 282, 'search_candidates': 315, 'quality_scoring': 617, 'reranker_total': 70, 'synthesis_prompt_and_aggregation': 69386, 'llm_response': 69349, 'post_generation_validation': 1, 'synthesis_total': 70499}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.847
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Processing guidance for silica-silane-rubber mixing prioritizes controlled reaction times and specific mixer fill factors to ensure complete coupling without premature curing. Based on the available s...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 49010 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 7, 'chroma_literature_search': 136, 'chroma_thesis_search': 129, 'chroma_total_search': 281, 'lexical_search': 87, 'source_fusion': 0, 'search_total': 383, 'search_candidates': 514, 'quality_scoring': 799, 'reranker_total': 46, 'synthesis_prompt_and_aggregation': 47580, 'llm_response': 47551, 'post_generation_validation': 0, 'synthesis_total': 49010}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100', 'THESIS-1C8B676440CE', 'THESIS-73BD0D3B5E67'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 1.000
- **Context Precision**: 0.950
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR-100 is not valid evidence for an SSBR formulation recommendation. The source is explicitly marked as **rejected** within the knowledge base due to a fundamental mismatch between the sample ID and...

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
