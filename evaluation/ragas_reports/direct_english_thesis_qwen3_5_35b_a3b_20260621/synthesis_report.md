# RAGAS Evaluation Report

**Generated At**: 2026-06-21T11:46:51.481363  
**Evaluation Mode**: synthesis  
**Sample Count**: 8

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.816 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.812 | Whether answers directly address the question |
| **Context Precision** | 0.479 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.863 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.844 | Completeness of recommendation fields |
| **Average Response Time** | 36049 ms | End-to-end response latency |

---

## 2. Detailed Results

### Sample 1: How can functionalization improve silica dispersio...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 55023 ms
- **Faithfulness**: 0.735
- **Answer Relevancy**: 0.966
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Functionalization improves silica dispersion in SSBR compounds by establishing specific chemical int...

---

### Sample 2: What trade-off is observed as MPTES functionalizat...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 28309 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.910
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: Increasing MPTES functionalization in the SSBR-003 to SSBR-005 series creates a trade-off between su...

---

### Sample 3: Compare carboxyl and high-level alkoxysilane funct...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 33983 ms
- **Faithfulness**: 0.964
- **Answer Relevancy**: 0.521
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Carboxyl functionalization provides the optimal balance of mechanical strength and dynamic performan...

---

### Sample 4: How can SSBR formulations balance wet grip and low...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 28622 ms
- **Faithfulness**: 0.600
- **Answer Relevancy**: 0.838
- **Context Precision**: 0.500
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: Based on the available samples, SSBR formulations can balance wet grip and low rolling resistance by...

---

### Sample 5: Compare chain-end and in-chain amino functionaliza...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 36858 ms
- **Faithfulness**: 0.923
- **Answer Relevancy**: 0.776
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Chain-end amino functionalization provides stronger interfacial bonding, whereas in-chain amino func...

---

### Sample 6: How do the English thesis records extend the evide...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 33546 ms
- **Faithfulness**: 0.763
- **Answer Relevancy**: 0.695
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Based on the available samples, English thesis records extend evidence on functionalized S-SBR by es...

---

### Sample 7: What processing guidance do the thesis records giv...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 31394 ms
- **Faithfulness**: 0.761
- **Answer Relevancy**: 0.790
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: Based on the available samples, the thesis records provide qualitative guidance on processing variab...

---

### Sample 8: Is SSBR-100 valid evidence for an SSBR formulation...

- **Mode**: synthesis
- **Retrieved Samples**: 5
- **Response Time**: 40658 ms
- **Faithfulness**: 0.882
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: No, SSBR-100 is not valid evidence for an SSBR formulation recommendation. The source paper for SSBR...

---


## 3. Evaluation Notes

### 3.1 RAGAS Metrics

- **Faithfulness**: Measures whether an answer is grounded in the retrieved contexts. Range: [0,1].
- **Answer Relevancy**: Measures whether an answer directly addresses the user question. Range: [0,1].
- **Context Precision**: Measures the ranking quality of relevant retrieved documents. Range: [0,1].
- **Context Recall**: Measures how much required reference evidence is covered by retrieved contexts. Range: [0,1].

### 3.2 Custom Metrics

- **Citation Accuracy**: Checks whether sample citations such as SSBR-XXX or THESIS-XXXXXXXXXXXX are traceable.
- **Recommendation Completeness**: Checks whether recommendation outputs include functional group, reagent, degree, and expected effect.

---

*Generated automatically by the SSBR English RAGAS evaluator.*
