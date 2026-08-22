# RAGAS Evaluation Report

**Generated At**: 2026-06-28T10:40:38.162720  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.777 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.810 | Whether answers directly address the question |
| **Context Precision** | 0.510 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.825 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.688 | Completeness of recommendation fields |
| **Average Response Time** | 44959 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 3454 | 13999 | 25077 | 0 | False |
| 2 | 5 | 406 | 20806 | 37857 | 0 | False |
| 3 | 5 | 392 | 10719 | 39688 | 0 | False |
| 4 | 5 | 453 | 6 | 29640 | 0 | False |
| 5 | 5 | 449 | 8 | 32014 | 0 | False |
| 6 | 5 | 390 | 39 | 41523 | 0 | False |
| 7 | 5 | 295 | 7215 | 30778 | 0 | False |
| 8 | 5 | 289 | 8 | 62565 | 0 | False |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 42834 ms
- **Stage Timings (ms)**: {'query_preprocess': 4, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 293, 'chroma_thesis_search': 212, 'chroma_total_search': 3350, 'lexical_search': 46, 'source_fusion': 1, 'search_total': 3418, 'search_candidates': 3454, 'quality_scoring': 248, 'reranker_total': 13999, 'synthesis_prompt_and_aggregation': 25111, 'llm_response': 25077, 'post_generation_validation': 0, 'synthesis_total': 42834}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-047'], 'cited_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-047'], 'invalid_citations': [], 'unsupported_numbers': ['0.09wt%', '0.8%', '1.7%', '10wt%', '3.6%', '4.8wt%', '4.9%', '83%'], 'recommendation_missing_fields': ['recommended reagent', 'functionalization degree'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.862
- **Answer Relevancy**: 0.969
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization enhances silica dispersion in SSBR compounds by establishing strong interfacial interactions that prevent filler aggregation and reduce aggregate size. Chain-end or in-chain amino fu...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 59203 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 120, 'chroma_thesis_search': 168, 'chroma_total_search': 302, 'lexical_search': 81, 'source_fusion': 1, 'search_total': 392, 'search_candidates': 406, 'quality_scoring': 108, 'reranker_total': 20806, 'synthesis_prompt_and_aggregation': 37874, 'llm_response': 37857, 'post_generation_validation': 0, 'synthesis_total': 59203}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-018', 'SSBR-084'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': ['0.8%', '1.7%', '120.6%', '2.7%', '4.8%', '5.8%', '9.5%'], 'recommendation_missing_fields': ['recommended functional group'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.880
- **Answer Relevancy**: 0.894
- **Context Precision**: 0.583
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series yields a distinct trade-off where enhanced silica dispersion and superior dynamic mechanical properties are achieved at the expens...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 50881 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 143, 'chroma_thesis_search': 156, 'chroma_total_search': 318, 'lexical_search': 51, 'source_fusion': 0, 'search_total': 378, 'search_candidates': 392, 'quality_scoring': 61, 'reranker_total': 10719, 'synthesis_prompt_and_aggregation': 39701, 'llm_response': 39688, 'post_generation_validation': 0, 'synthesis_total': 50881}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-005', 'SSBR-048', 'SSBR-111'], 'cited_ids': ['SSBR-001', 'SSBR-003', 'SSBR-005', 'SSBR-111'], 'invalid_citations': [], 'unsupported_numbers': ['0.8%', '1.7%', '10%', '120.6%', '3.6%', '4.8%', '4.9%', '40nm', '9.5%'], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.667
- **Answer Relevancy**: 0.919
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: Based on the available samples, direct quantitative comparison between carboxyl and alkoxysilane functionalization is limited as no carboxyl-functionalized SSBR samples were fully characterized with e...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 30324 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 113, 'chroma_thesis_search': 144, 'chroma_total_search': 267, 'lexical_search': 161, 'source_fusion': 0, 'search_total': 436, 'search_candidates': 453, 'quality_scoring': 203, 'reranker_total': 6, 'synthesis_prompt_and_aggregation': 29655, 'llm_response': 29640, 'post_generation_validation': 0, 'synthesis_total': 30324}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-002', 'SSBR-025', 'SSBR-046', 'SSBR-064', 'SSBR-116'], 'cited_ids': ['SSBR-002', 'SSBR-025', 'SSBR-046', 'SSBR-064', 'SSBR-116'], 'invalid_citations': [], 'unsupported_numbers': ['+40%', '-21%', '13%', '4.8%', '6.5%', '7%', '8.7%'], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.769
- **Answer Relevancy**: 0.897
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance by introducing functional groups that enhance silica-rubber interfacial interactions, thereby increasing tan δ at 0°C while decreasing tan...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 32537 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 147, 'chroma_thesis_search': 184, 'chroma_total_search': 341, 'lexical_search': 60, 'source_fusion': 1, 'search_total': 409, 'search_candidates': 449, 'quality_scoring': 21, 'reranker_total': 8, 'synthesis_prompt_and_aggregation': 32027, 'llm_response': 32014, 'post_generation_validation': 0, 'synthesis_total': 32537}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-005', 'SSBR-018', 'SSBR-021'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': ['0.09wt%', '4.8wt%', '83%'], 'recommendation_missing_fields': ['recommended reagent', 'functionalization degree'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.912
- **Answer Relevancy**: 0.831
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: Both chain-end and in-chain amino functionalizations significantly enhance silica-filled SSBR performance, with in-chain variants demonstrating superior wet-skid resistance while maintaining low rolli...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 42281 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 161, 'chroma_total_search': 280, 'lexical_search': 84, 'source_fusion': 1, 'search_total': 374, 'search_candidates': 390, 'quality_scoring': 249, 'reranker_total': 39, 'synthesis_prompt_and_aggregation': 41594, 'llm_response': 41523, 'post_generation_validation': 0, 'synthesis_total': 42281}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended reagent', 'functionalization degree'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.912
- **Answer Relevancy**: 0.968
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: The English thesis records extend evidence on functionalized S-SBR in silica-filled tire compounds primarily by establishing processing protocols and formulation strategies rather than providing quant...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 38606 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 2, 'embedding_query': 1, 'chroma_literature_search': 90, 'chroma_thesis_search': 111, 'chroma_total_search': 221, 'lexical_search': 49, 'source_fusion': 0, 'search_total': 279, 'search_candidates': 295, 'quality_scoring': 280, 'reranker_total': 7215, 'synthesis_prompt_and_aggregation': 30808, 'llm_response': 30778, 'post_generation_validation': 0, 'synthesis_total': 38606}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended functional group', 'functionalization degree', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.696
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: Based on the available samples, processing guidance for silica-silane-rubber mixing is primarily qualitative, emphasizing the interaction between reaction chemistry and mixing physics rather than prov...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 63007 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 115, 'chroma_thesis_search': 92, 'chroma_total_search': 218, 'lexical_search': 46, 'source_fusion': 2, 'search_total': 274, 'search_candidates': 289, 'quality_scoring': 120, 'reranker_total': 8, 'synthesis_prompt_and_aggregation': 62582, 'llm_response': 62565, 'post_generation_validation': 0, 'synthesis_total': 63007}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-031', 'SSBR-086', 'SSBR-100', 'SSBR-101', 'SSBR-107'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended functional group', 'recommended reagent', 'expected improvement'], 'evidence_packet_count': 5}
- **Faithfulness**: 0.520
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation. This conclusion is based on the explicit classification of the source within the knowledge base, which assigns a knowledge-ba...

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
