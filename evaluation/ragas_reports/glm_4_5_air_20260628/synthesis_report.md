# RAGAS Evaluation Report

**Generated At**: 2026-06-28T16:56:14.873024  
**Evaluation Mode**: synthesis  
**Sample Count**: 8  
**Report Status**: VALID  
**Scoring Mode**: Strict RAGAS, no rule-based substitute scores

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.895 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.976 | Whether answers directly address the question |
| **Context Precision** | 0.798 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.852 | Coverage of reference evidence |
| **Citation Accuracy** | 0.943 | Traceability of cited samples |
| **Recommendation Completeness** | 1.000 | Completeness of recommendation fields |
| **Average Response Time** | 16011 ms | End-to-end response latency |

---

## 2. Pipeline Diagnostics

| Sample | Evidence Packets | Search ms | Rerank ms | Generation ms | Validation ms | Validation Passed |
|------|------:|------:|------:|------:|------:|------|
| 1 | 5 | 5913 | 11349 | 10541 | 0 | True |
| 2 | 5 | 1728 | 202 | 9528 | 0 | True |
| 3 | 5 | 1863 | 374 | 10329 | 0 | True |
| 4 | 5 | 1691 | 263 | 15323 | 0 | True |
| 5 | 5 | 1670 | 377 | 12182 | 1 | True |
| 6 | 5 | 1545 | 354 | 16173 | 1 | True |
| 7 | 5 | 2112 | 129 | 9303 | 0 | True |
| 8 | 5 | 2100 | 47 | 5900 | 0 | False |

---

## 3. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 29046 ms
- **Stage Timings (ms)**: {'query_preprocess': 13, 'sample_content_load': 1321, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 92, 'chroma_total_search': 4356, 'lexical_search': 102, 'source_fusion': 0, 'search_total': 5805, 'search_candidates': 5913, 'quality_scoring': 1141, 'reranker_total': 11349, 'synthesis_prompt_and_aggregation': 10603, 'llm_response': 10541, 'post_generation_validation': 0, 'synthesis_total': 29046}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-061', 'SSBR-062'], 'cited_ids': ['SSBR-005', 'SSBR-018', 'SSBR-062'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.997
- **Context Precision**: 1.000
- **Citation Accuracy**: 0.909
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds by creating chemical interactions between the polymer and silica filler, reducing aggregate size and enhancing interfacial adhesion. Amin...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 12541 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1118, 'embedding_query': 16, 'chroma_literature_search': 203, 'chroma_thesis_search': 99, 'chroma_total_search': 316, 'lexical_search': 94, 'source_fusion': 0, 'search_total': 1580, 'search_candidates': 1728, 'quality_scoring': 1050, 'reranker_total': 202, 'synthesis_prompt_and_aggregation': 9543, 'llm_response': 9528, 'post_generation_validation': 0, 'synthesis_total': 12541}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-003', 'SSBR-004', 'SSBR-005', 'SSBR-106', 'SSBR-109'], 'cited_ids': ['SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.750
- **Answer Relevancy**: 0.979
- **Context Precision**: 1.000
- **Citation Accuracy**: 0.636
- **Recommendation**: 1.000

**Answer Preview**: As MPTES functionalization increases from SSBR-003 to SSBR-005, a trade-off emerges between improved filler dispersion and dynamic mechanical properties versus compromised mechanical strength due to e...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 13300 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1194, 'embedding_query': 2, 'chroma_literature_search': 223, 'chroma_thesis_search': 90, 'chroma_total_search': 325, 'lexical_search': 119, 'source_fusion': 0, 'search_total': 1729, 'search_candidates': 1863, 'quality_scoring': 681, 'reranker_total': 374, 'synthesis_prompt_and_aggregation': 10353, 'llm_response': 10329, 'post_generation_validation': 0, 'synthesis_total': 13300}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-001', 'SSBR-002', 'SSBR-005', 'SSBR-076', 'THESIS-4E18519220FC'], 'cited_ids': ['SSBR-002', 'SSBR-005'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl functionalization provides a better balance of mechanical properties and dynamic performance, while high-level alkoxysilane functionalization offers superior filler dispersion but compromises...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 18029 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1190, 'embedding_query': 9, 'chroma_literature_search': 101, 'chroma_thesis_search': 91, 'chroma_total_search': 202, 'lexical_search': 116, 'source_fusion': 1, 'search_total': 1521, 'search_candidates': 1691, 'quality_scoring': 723, 'reranker_total': 263, 'synthesis_prompt_and_aggregation': 15336, 'llm_response': 15323, 'post_generation_validation': 0, 'synthesis_total': 18029}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-018', 'SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'cited_ids': ['SSBR-026', 'SSBR-046', 'SSBR-062', 'SSBR-076'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: 0.952
- **Context Precision**: 0.583
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR formulations can balance wet grip and low rolling resistance through specific functionalization approaches that optimize the polymer's interaction with fillers while maintaining the desired dynam...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 14953 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1091, 'embedding_query': 2, 'chroma_literature_search': 95, 'chroma_thesis_search': 153, 'chroma_total_search': 258, 'lexical_search': 140, 'source_fusion': 0, 'search_total': 1553, 'search_candidates': 1670, 'quality_scoring': 675, 'reranker_total': 377, 'synthesis_prompt_and_aggregation': 12210, 'llm_response': 12182, 'post_generation_validation': 1, 'synthesis_total': 14953}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-018', 'SSBR-021', 'SSBR-052', 'SSBR-115'], 'cited_ids': [], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: N/A
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end amino functionalization (α-SSBR) and in-chain amino functionalization (IC-SSBR) both improve silica dispersion and mechanical properties in SSBR composites, but with differences in functiona...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 18817 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1027, 'embedding_query': 2, 'chroma_literature_search': 108, 'chroma_thesis_search': 96, 'chroma_total_search': 215, 'lexical_search': 167, 'source_fusion': 1, 'search_total': 1418, 'search_candidates': 1545, 'quality_scoring': 694, 'reranker_total': 354, 'synthesis_prompt_and_aggregation': 16199, 'llm_response': 16173, 'post_generation_validation': 1, 'synthesis_total': 18817}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['SSBR-005', 'SSBR-052', 'SSBR-088', 'THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'cited_ids': ['THESIS-4E18519220FC', 'THESIS-FDB583170EF8'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: N/A
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: English thesis records extend the evidence on functionalized S-SBR in silica-filled tire compounds by providing comprehensive investigations into multiple functionalization approaches and their effect...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 12486 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1450, 'embedding_query': 19, 'chroma_literature_search': 205, 'chroma_thesis_search': 137, 'chroma_total_search': 390, 'lexical_search': 161, 'source_fusion': 0, 'search_total': 2077, 'search_candidates': 2112, 'quality_scoring': 879, 'reranker_total': 129, 'synthesis_prompt_and_aggregation': 9341, 'llm_response': 9303, 'post_generation_validation': 0, 'synthesis_total': 12486}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': True, 'source_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987', 'THESIS-D3542CB6ACCD'], 'cited_ids': ['THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-201642CB237B', 'THESIS-50759ED70987'], 'invalid_citations': [], 'unsupported_numbers': [], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 1.000
- **Answer Relevancy**: N/A
- **Context Precision**: N/A
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Thesis records provide specific guidance on silica-silane-rubber mixing parameters, focusing on temperature control, mixing time, and ingredient addition order [THESIS-1C8B676440CE]. Optimal processin...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 8913 ms
- **Stage Timings (ms)**: {'query_preprocess': 0, 'sample_content_load': 1510, 'embedding_query': 4, 'chroma_literature_search': 130, 'chroma_thesis_search': 192, 'chroma_total_search': 331, 'lexical_search': 112, 'source_fusion': 0, 'search_total': 1962, 'search_candidates': 2100, 'quality_scoring': 811, 'reranker_total': 47, 'synthesis_prompt_and_aggregation': 5929, 'llm_response': 5900, 'post_generation_validation': 0, 'synthesis_total': 8913}
- **Evidence Packets**: 5
- **Post-generation Validation**: {'passed': False, 'source_ids': ['SSBR-100', 'THESIS-10598DF05486', 'THESIS-1C8B676440CE', 'THESIS-5DA8869DEC83', 'THESIS-73BD0D3B5E67'], 'cited_ids': ['SSBR-100'], 'invalid_citations': [], 'unsupported_numbers': ['4%'], 'recommendation_missing_fields': [], 'evidence_packet_count': 5}
- **Faithfulness**: 0.727
- **Answer Relevancy**: N/A
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: SSBR-100 is not valid evidence for an SSBR formulation recommendation [SSBR-100]. The source has been rejected in the knowledge base and does not contain actual SSBR formulations. The paper investigat...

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
