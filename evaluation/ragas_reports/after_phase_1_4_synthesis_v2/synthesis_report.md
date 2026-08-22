# RAGAS Evaluation Report

**Generated At**: 2026-06-28T11:00:22.688701  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.883 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.902 | Whether answers directly address the question |
| **Context Precision** | 0.437 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.887 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.812 | Completeness of recommendation fields |
| **Average Response Time** | 52266 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 2631 | 36900 | 45756 | 0 | False |
| 2 | 5 | 450 | 10077 | 42304 | 0 | True |
| 3 | 5 | 315 | 8 | 37535 | 0 | True |
| 4 | 5 | 325 | 10206 | 35605 | 0 | True |
| 5 | 5 | 354 | 11053 | 39681 | 0 | True |
| 6 | 5 | 386 | 9260 | 36269 | 0 | True |
| 7 | 5 | 370 | 7983 | 43821 | 0 | False |
| 8 | 5 | 497 | 9615 | 34440 | 0 | True |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 85541 ms
- **Stage Timings (ms)**: {'query_preprocess': 2, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 211, 'chroma_thesis_search': 203, 'chroma_total_search': 2539, 'lexical_search': 43, 'source_fusion': 0, 'search_total': 2602, 'search_candidates': 2631, 'quality_scoring': 189, 'reranker_total': 36900, 'synthesis_prompt_and_aggregation': 45785, 'llm_response': 45756, 'post_generation_validation': 0, 'synthesis_total': 85541}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-041'], 'cited_ids': ['SSBR-001', 'SSBR-003', 'SSBR-018', 'SSBR-021', 'SSBR-041'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': ['recommended reagent'], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.962
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds by establishing strong interfacial interactions, specifically hydrogen bonding or covalent bonding, between the polymer chains and silica...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 53186 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 184, 'chroma_thesis_search': 166, 'chroma_total_search': 362, 'lexical_search': 53, 'source_fusion': 0, 'search_total': 424, 'search_candidates': 450, 'quality_scoring': 320, 'reranker_total': 10077, 'synthesis_prompt_and_aggregation': 42323, 'llm_response': 42304, 'post_generation_validation': 0, 'synthesis_total': 53186}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-084', 'THESIS-A55981728C8E'], 'cited_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.962
- **Answer Relevancy**: 0.899
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series creates a distinct trade-off between enhanced filler dispersion and dynamic mechanical properties versus compromised mechanical st...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 38004 ms
- **Stage Timings (ms)**: {'query_preprocess': 1, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 100, 'chroma_thesis_search': 115, 'chroma_total_search': 227, 'lexical_search': 58, 'source_fusion': 0, 'search_total': 293, 'search_candidates': 315, 'quality_scoring': 113, 'reranker_total': 8, 'synthesis_prompt_and_aggregation': 37553, 'llm_response': 37535, 'post_generation_validation': 0, 'synthesis_total': 38004}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-002', 'SSBR-003', 'SSBR-005', 'THESIS-4E18519220FC'], 'cited_ids': ['SSBR-002', 'SSBR-003', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.973
- **Answer Relevancy**: 0.843
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl functionalization offers a superior balance of mechanical and dynamic properties compared to high-level alkoxysilane functionalization in silica-filled SSBR, although high-level alkoxysilane ...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 46430 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 105, 'chroma_thesis_search': 133, 'chroma_total_search': 250, 'lexical_search': 43, 'source_fusion': 0, 'search_total': 301, 'search_candidates': 325, 'quality_scoring': 270, 'reranker_total': 10206, 'synthesis_prompt_and_aggregation': 35616, 'llm_response': 35605, 'post_generation_validation': 0, 'synthesis_total': 46430}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-002', 'SSBR-026', 'SSBR-046', 'SSBR-049', 'SSBR-116'], 'cited_ids': ['SSBR-002', 'SSBR-026', 'SSBR-046', 'SSBR-049', 'SSBR-116'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.933
- **Answer Relevancy**: 0.944
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: SSBR formulations balance wet grip and low rolling resistance through targeted polymer functionalization, filler surface modification, and optimized filler ratios that maximize interfacial interaction...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 51140 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 128, 'chroma_thesis_search': 133, 'chroma_total_search': 272, 'lexical_search': 48, 'source_fusion': 0, 'search_total': 328, 'search_candidates': 354, 'quality_scoring': 27, 'reranker_total': 11053, 'synthesis_prompt_and_aggregation': 39693, 'llm_response': 39681, 'post_generation_validation': 0, 'synthesis_total': 51140}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-003', 'SSBR-005', 'SSBR-018', 'SSBR-021'], 'cited_ids': ['SSBR-018', 'SSBR-021'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.690
- **Answer Relevancy**: 0.931
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end and in-chain amino functionalization both significantly improve silica-filled SSBR performance, yet they exhibit distinct thermal and dynamic property profiles. Chain-end functionalization g...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 46226 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 2, 'chroma_literature_search': 110, 'chroma_thesis_search': 154, 'chroma_total_search': 274, 'lexical_search': 65, 'source_fusion': 2, 'search_total': 347, 'search_candidates': 386, 'quality_scoring': 260, 'reranker_total': 9260, 'synthesis_prompt_and_aggregation': 36301, 'llm_response': 36269, 'post_generation_validation': 0, 'synthesis_total': 46226}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-201642CB237B', 'THESIS-2995C6866D07', 'THESIS-4E18519220FC', 'THESIS-5F2974759C9C', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.889
- **Answer Relevancy**: 0.995
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: English thesis records extend evidence on functionalized S-SBR in silica-filled tire compounds by validating diverse functionalization chemistries, refining reactive mixing protocols, and correlating ...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 52736 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1, 'embedding_query': 2, 'chroma_literature_search': 138, 'chroma_thesis_search': 108, 'chroma_total_search': 254, 'lexical_search': 76, 'source_fusion': 0, 'search_total': 339, 'search_candidates': 370, 'quality_scoring': 515, 'reranker_total': 7983, 'synthesis_prompt_and_aggregation': 43850, 'llm_response': 43821, 'post_generation_validation': 0, 'synthesis_total': 52736}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'invalid_citations': [], 'unsupported_numbers': ['20min'], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.870
- **Answer Relevancy**: 0.640
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Thesis records provide processing guidance centered on reactive mixing kinetics and parameter optimization, although significant portions explicitly target Natural Rubber (NR) rather than SSBR. Based ...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 44867 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 0, 'embedding_query': 4, 'chroma_literature_search': 122, 'chroma_thesis_search': 190, 'chroma_total_search': 323, 'lexical_search': 139, 'source_fusion': 1, 'search_total': 471, 'search_candidates': 497, 'quality_scoring': 282, 'reranker_total': 9615, 'synthesis_prompt_and_aggregation': 34458, 'llm_response': 34440, 'post_generation_validation': 0, 'synthesis_total': 44867}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-031', 'SSBR-086', 'SSBR-100', 'THESIS-73BD0D3B5E67', 'THESIS-DCA143CB08BC'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.750
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: SSBR-100 is not valid evidence for an SSBR formulation recommendation. The source is explicitly flagged with a knowledge-base status of "rejected" due to fundamental mismatches between the sample ID a...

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
