# RAGAS Evaluation Report

**Generated At**: 2026-06-29T10:14:40.171040  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.807 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.914 | Whether answers directly address the question |
| **Context Precision** | 0.553 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.802 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 52066 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2644 | 21242 | 35156 | 0 | True |
| 2 | 5 | 503 | 178 | 45247 | 0 | True |
| 3 | 5 | 405 | 234 | 43743 | 0 | True |
| 4 | 5 | 281 | 206 | 51881 | 0 | True |
| 5 | 5 | 503 | 283 | 52910 | 0 | True |
| 6 | 5 | 442 | 273 | 52928 | 0 | True |
| 7 | 5 | 521 | 84 | 48234 | 0 | True |
| 8 | 5 | 363 | 53 | 51636 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 60420 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 103, 'chroma_thesis_search': 116, 'chroma_total_search': 2438, 'lexical_search': 46, 'source_fusion': 0, 'search_total': 2501, 'search_candidates': 2644, 'quality_scoring': 1326, 'reranker_total': 21242, 'synthesis_prompt_and_aggregation': 35177, 'llm_response': 35156, 'post_generation_validation': 0, 'synthesis_total': 60420}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-061', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.879
- **Answer Relevancy**: 0.968
- **Context Precision**: 0.806
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds primarily by introducing polar functional groups that form chemical or physical bonds with silica surfaces, thereby reducing aggregate si...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 46786 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 124, 'chroma_thesis_search': 161, 'chroma_total_search': 310, 'lexical_search': 62, 'source_fusion': 0, 'search_total': 380, 'search_candidates': 503, 'quality_scoring': 825, 'reranker_total': 178, 'synthesis_prompt_and_aggregation': 45261, 'llm_response': 45247, 'post_generation_validation': 0, 'synthesis_total': 46786}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.988
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: As MPTES functionalization increases across the SSBR-003 to SSBR-005 series, the primary trade-off observed is between enhanced filler dispersion and dynamic mechanical properties versus compromised m...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 44881 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 101, 'chroma_thesis_search': 116, 'chroma_total_search': 248, 'lexical_search': 52, 'source_fusion': 0, 'search_total': 309, 'search_candidates': 405, 'quality_scoring': 465, 'reranker_total': 234, 'synthesis_prompt_and_aggregation': 43758, 'llm_response': 43743, 'post_generation_validation': 0, 'synthesis_total': 44881}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.806
- **Answer Relevancy**: 0.804
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl functionalization yields a more balanced performance profile for silica-filled SSBR composites compared to high-level alkoxysilane functionalization, particularly regarding mechanical strengt...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 52987 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 1, 'chroma_literature_search': 70, 'chroma_thesis_search': 72, 'chroma_total_search': 161, 'lexical_search': 37, 'source_fusion': 0, 'search_total': 205, 'search_candidates': 281, 'quality_scoring': 595, 'reranker_total': 206, 'synthesis_prompt_and_aggregation': 51892, 'llm_response': 51881, 'post_generation_validation': 0, 'synthesis_total': 52987}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.898
- **Context Precision**: 0.250
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance primarily through epoxy functionalization acting as a macromolecular coupling agent or by modifying filler surfaces with silane coupling a...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 54402 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 138, 'chroma_thesis_search': 152, 'chroma_total_search': 316, 'lexical_search': 65, 'source_fusion': 0, 'search_total': 387, 'search_candidates': 503, 'quality_scoring': 673, 'reranker_total': 283, 'synthesis_prompt_and_aggregation': 52926, 'llm_response': 52910, 'post_generation_validation': 0, 'synthesis_total': 54402}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.969
- **Answer Relevancy**: N/A
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end amino functionalization yields lower functionalization degrees but maintains favorable dynamic properties, whereas in-chain amino functionalization achieves significantly higher grafting lev...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 54292 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 88, 'chroma_thesis_search': 112, 'chroma_total_search': 270, 'lexical_search': 63, 'source_fusion': 1, 'search_total': 341, 'search_candidates': 442, 'quality_scoring': 589, 'reranker_total': 273, 'synthesis_prompt_and_aggregation': 52964, 'llm_response': 52928, 'post_generation_validation': 0, 'synthesis_total': 54292}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.769
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: English thesis records extend the evidence on functionalized S-SBR in silica-filled tire compounds by providing systematic, multi-year investigations into diverse functionalization chemistries and the...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 49679 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 3, 'chroma_literature_search': 124, 'chroma_thesis_search': 282, 'chroma_total_search': 426, 'lexical_search': 54, 'source_fusion': 2, 'search_total': 492, 'search_candidates': 521, 'quality_scoring': 746, 'reranker_total': 84, 'synthesis_prompt_and_aggregation': 48285, 'llm_response': 48234, 'post_generation_validation': 0, 'synthesis_total': 49679}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.727
- **Answer Relevancy**: N/A
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Thesis records indicate that effective silica-silane-rubber mixing utilizes reactive mixing protocols centered on TESPT coupling agents within internal mixers. The primary guidance focuses on optimizi...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 53083 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 3, 'chroma_literature_search': 96, 'chroma_thesis_search': 97, 'chroma_total_search': 226, 'lexical_search': 46, 'source_fusion': 1, 'search_total': 281, 'search_candidates': 363, 'quality_scoring': 936, 'reranker_total': 53, 'synthesis_prompt_and_aggregation': 51677, 'llm_response': 51636, 'post_generation_validation': 0, 'synthesis_total': 53083}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100', 'THESIS-73BD0D3B5E67'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.500
- **Answer Relevancy**: N/A
- **Context Precision**: 0.867
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation. The source is explicitly assigned a knowledge-base status of rejected, rendering it unsuitable for technical guidance [SSBR-1...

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
