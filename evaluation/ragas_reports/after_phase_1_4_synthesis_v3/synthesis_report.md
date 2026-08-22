# RAGAS Evaluation Report

**Generated At**: 2026-06-28T11:15:08.070562  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.646 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.922 | Whether answers directly address the question |
| **Context Precision** | 0.437 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.477 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.844 | Completeness of recommendation fields |
| **Average Response Time** | 40772 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2305 | 11977 | 30481 | 1 | True |
| 2 | 5 | 591 | 12 | 33113 | 0 | True |
| 3 | 5 | 358 | 14 | 37825 | 0 | True |
| 4 | 5 | 405 | 26 | 45130 | 0 | False |
| 5 | 5 | 313 | 11 | 33540 | 0 | False |
| 6 | 5 | 402 | 9 | 44594 | 0 | True |
| 7 | 5 | 322 | 19 | 53703 | 0 | True |
| 8 | 5 | 336 | 8 | 28036 | 0 | False |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 45001 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 3, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 172, 'chroma_total_search': 2140, 'lexical_search': 77, 'source_fusion': 4, 'search_total': 2252, 'search_candidates': 2305, 'quality_scoring': 185, 'reranker_total': 11977, 'synthesis_prompt_and_aggregation': 30505, 'llm_response': 30481, 'post_generation_validation': 1, 'synthesis_total': 45001}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-041'], 'cited_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-041'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.417
- **Answer Relevancy**: 0.997
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds by establishing strong interfacial interactions, such as hydrogen bonding or covalent bonding, between the polymer chains and silica surf...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 34032 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 4, 'chroma_literature_search': 125, 'chroma_thesis_search': 358, 'chroma_total_search': 492, 'lexical_search': 65, 'source_fusion': 0, 'search_total': 566, 'search_candidates': 591, 'quality_scoring': 225, 'reranker_total': 12, 'synthesis_prompt_and_aggregation': 33187, 'llm_response': 33113, 'post_generation_validation': 0, 'synthesis_total': 34032}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-084', 'THESIS-A55981728C8E'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.577
- **Answer Relevancy**: 0.912
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series creates a distinct trade-off where enhanced filler dispersion and dynamic mechanical performance are achieved at the expense of re...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 38453 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 1, 'chroma_literature_search': 117, 'chroma_thesis_search': 116, 'chroma_total_search': 242, 'lexical_search': 70, 'source_fusion': 1, 'search_total': 321, 'search_candidates': 358, 'quality_scoring': 219, 'reranker_total': 14, 'synthesis_prompt_and_aggregation': 37844, 'llm_response': 37825, 'post_generation_validation': 0, 'synthesis_total': 38453}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-002', 'SSBR-003', 'SSBR-005', 'THESIS-4E18519220FC'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.581
- **Answer Relevancy**: 0.944
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl functionalization provides a superior overall balance of mechanical and dynamic properties compared to high-level alkoxysilane functionalization for silica-filled SSBR. While high-level alkox...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 45957 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 142, 'chroma_thesis_search': 160, 'chroma_total_search': 318, 'lexical_search': 56, 'source_fusion': 1, 'search_total': 383, 'search_candidates': 405, 'quality_scoring': 342, 'reranker_total': 26, 'synthesis_prompt_and_aggregation': 45167, 'llm_response': 45130, 'post_generation_validation': 0, 'synthesis_total': 45957}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-002', 'SSBR-026', 'SSBR-046', 'SSBR-049', 'SSBR-116'], 'cited_ids': ['SSBR-002', 'SSBR-026', 'SSBR-046', 'SSBR-049', 'SSBR-116'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended functional group', 'recommended reagent', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.861
- **Answer Relevancy**: 0.944
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance through targeted polymer functionalization, filler modification, and optimized processing conditions. Key strategies include introducing p...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 33930 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 118, 'chroma_thesis_search': 100, 'chroma_total_search': 227, 'lexical_search': 52, 'source_fusion': 0, 'search_total': 286, 'search_candidates': 313, 'quality_scoring': 29, 'reranker_total': 11, 'synthesis_prompt_and_aggregation': 33557, 'llm_response': 33540, 'post_generation_validation': 0, 'synthesis_total': 33930}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-005', 'SSBR-018', 'SSBR-021'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': ['5.6%', '59.4%'], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.545
- **Answer Relevancy**: 0.888
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end amino functionalization generally offers lower functionalization degrees with comparable dispersion improvements to in-chain amino variants, though in-chain variants demonstrate superior wet...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 45408 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 105, 'chroma_thesis_search': 114, 'chroma_total_search': 230, 'lexical_search': 137, 'source_fusion': 2, 'search_total': 378, 'search_candidates': 402, 'quality_scoring': 340, 'reranker_total': 9, 'synthesis_prompt_and_aggregation': 44634, 'llm_response': 44594, 'post_generation_validation': 0, 'synthesis_total': 45408}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.969
- **Answer Relevancy**: 0.871
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The English thesis records extend evidence on functionalized S-SBR in silica-filled tire compounds by documenting diverse functionalization chemistries, optimized mixing protocols, and their correlati...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 54617 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 2, 'chroma_literature_search': 87, 'chroma_thesis_search': 114, 'chroma_total_search': 211, 'lexical_search': 69, 'source_fusion': 0, 'search_total': 290, 'search_candidates': 322, 'quality_scoring': 509, 'reranker_total': 19, 'synthesis_prompt_and_aggregation': 53742, 'llm_response': 53703, 'post_generation_validation': 0, 'synthesis_total': 54617}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.773
- **Answer Relevancy**: 0.824
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Processing guidance for silica-silane-rubber mixing emphasizes balancing silanization reaction chemistry with mixing physics to optimize efficiency and properties. Records indicate that reactive mixin...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 28780 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 103, 'chroma_thesis_search': 99, 'chroma_total_search': 211, 'lexical_search': 52, 'source_fusion': 2, 'search_total': 272, 'search_candidates': 336, 'quality_scoring': 349, 'reranker_total': 8, 'synthesis_prompt_and_aggregation': 28068, 'llm_response': 28036, 'post_generation_validation': 0, 'synthesis_total': 28780}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-031', 'SSBR-086', 'SSBR-100', 'THESIS-73BD0D3B5E67', 'THESIS-DCA143CB08BC'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': ['4%'], 'recommendation_missing_fields': ['recommended functional group', 'recommended reagent', 'functionalization degree', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.444
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation. The knowledge-base status for this source is explicitly marked as "rejected," indicating it cannot support reliable formulati...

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
