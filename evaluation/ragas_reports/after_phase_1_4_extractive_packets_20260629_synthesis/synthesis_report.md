# RAGAS Evaluation Report

**Generated At**: 2026-06-29T15:33:26.330317  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.729 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.714 | Whether answers directly address the question |
| **Context Precision** | 0.317 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.646 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 43650 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3196 | 17039 | 45379 | 1 | True |
| 2 | 5 | 531 | 176 | 36895 | 0 | True |
| 3 | 5 | 532 | 362 | 18268 | 0 | True |
| 4 | 5 | 607 | 336 | 55563 | 1 | True |
| 5 | 5 | 829 | 372 | 30772 | 0 | True |
| 6 | 5 | 1347 | 546 | 36705 | 1 | True |
| 7 | 5 | 515 | 118 | 54287 | 0 | True |
| 8 | 5 | 969 | 63 | 35155 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 67001 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 136, 'chroma_thesis_search': 138, 'chroma_total_search': 2999, 'lexical_search': 64, 'source_fusion': 0, 'search_total': 3082, 'search_candidates': 3196, 'quality_scoring': 1213, 'reranker_total': 17039, 'synthesis_prompt_and_aggregation': 45406, 'llm_response': 45379, 'post_generation_validation': 1, 'synthesis_total': 67001}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-018', 'SSBR-021', 'SSBR-061'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.643
- **Answer Relevancy**: 0.751
- **Context Precision**: 0.750
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Functionalization improves silica dispersion in SSBR compounds by reducing aggregate size and enhancing interfacial interaction through specific functional groups [SSBR-018].

Evidence:...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 38659 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 181, 'chroma_thesis_search': 119, 'chroma_total_search': 309, 'lexical_search': 59, 'source_fusion': 0, 'search_total': 374, 'search_candidates': 531, 'quality_scoring': 994, 'reranker_total': 176, 'synthesis_prompt_and_aggregation': 36909, 'llm_response': 36895, 'post_generation_validation': 0, 'synthesis_total': 38659}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.700
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series enhances dynamic mechanical properties and filler dispersion but compromises mechanical strength at high grafting l...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 19878 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 193, 'chroma_thesis_search': 95, 'chroma_total_search': 295, 'lexical_search': 80, 'source_fusion': 0, 'search_total': 384, 'search_candidates': 532, 'quality_scoring': 593, 'reranker_total': 362, 'synthesis_prompt_and_aggregation': 18314, 'llm_response': 18268, 'post_generation_validation': 0, 'synthesis_total': 19878}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005', 'SSBR-052', 'SSBR-076'], 'cited_ids': ['SSBR-002', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.764
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: High-level alkoxysilane functionalization provides superior dynamic mechanical performance metrics but compromises mechanical strength compared to carboxyl functionalization which offer...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 57653 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 13, 'chroma_literature_search': 181, 'chroma_thesis_search': 111, 'chroma_total_search': 339, 'lexical_search': 94, 'source_fusion': 0, 'search_total': 454, 'search_candidates': 607, 'quality_scoring': 1055, 'reranker_total': 336, 'synthesis_prompt_and_aggregation': 55584, 'llm_response': 55563, 'post_generation_validation': 1, 'synthesis_total': 57653}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.640
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: SSBR formulations balance wet grip and low rolling resistance primarily through epoxy functionalization reacting with silica surfaces or dual-phase fillers [SSBR-076][SSBR-046].

Eviden...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 32913 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 3, 'chroma_literature_search': 263, 'chroma_thesis_search': 217, 'chroma_total_search': 490, 'lexical_search': 148, 'source_fusion': 1, 'search_total': 647, 'search_candidates': 829, 'quality_scoring': 841, 'reranker_total': 372, 'synthesis_prompt_and_aggregation': 30812, 'llm_response': 30772, 'post_generation_validation': 0, 'synthesis_total': 32913}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': ['SSBR-018', 'SSBR-021', 'SSBR-052'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.444
- **Answer Relevancy**: 0.785
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Chain-end amino functionalization achieves high end-capping efficiency at low loading, whereas in-chain amino functionalization yields higher functionalization degrees and enhanced wet-...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 39892 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 2, 'embedding_query': 3, 'chroma_literature_search': 268, 'chroma_thesis_search': 684, 'chroma_total_search': 990, 'lexical_search': 126, 'source_fusion': 1, 'search_total': 1129, 'search_candidates': 1347, 'quality_scoring': 1094, 'reranker_total': 546, 'synthesis_prompt_and_aggregation': 36767, 'llm_response': 36705, 'post_generation_validation': 1, 'synthesis_total': 39892}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.474
- **Answer Relevancy**: N/A
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: English thesis records extend evidence by reporting reduced rolling resistance with late-stage ZnO addition and clarifying covalent bond formation limits with silica fillers [THESIS-FDB...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 55836 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 32, 'embedding_query': 5, 'chroma_literature_search': 248, 'chroma_thesis_search': 98, 'chroma_total_search': 361, 'lexical_search': 60, 'source_fusion': 1, 'search_total': 463, 'search_candidates': 515, 'quality_scoring': 735, 'reranker_total': 118, 'synthesis_prompt_and_aggregation': 54333, 'llm_response': 54287, 'post_generation_validation': 0, 'synthesis_total': 55836}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-C9C1C2CB9272'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.923
- **Answer Relevancy**: 0.708
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: Thesis records emphasize controlled mixing duration and silane loading to ensure proper silica-silane-rubber interaction.

Evidence:
* Optimal silica-rubber compounding requires: (1) du...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 37365 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 33, 'chroma_literature_search': 291, 'chroma_thesis_search': 238, 'chroma_total_search': 548, 'lexical_search': 255, 'source_fusion': 2, 'search_total': 843, 'search_candidates': 969, 'quality_scoring': 964, 'reranker_total': 63, 'synthesis_prompt_and_aggregation': 35187, 'llm_response': 35155, 'post_generation_validation': 0, 'synthesis_total': 37365}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100', 'THESIS-1C8B676440CE', 'THESIS-73BD0D3B5E67'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.651
- **Context Precision**: 0.950
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Direct answer: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation because the source status is rejected.

Evidence:
* Non-transferable scope**: Equations valid only within same ...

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
