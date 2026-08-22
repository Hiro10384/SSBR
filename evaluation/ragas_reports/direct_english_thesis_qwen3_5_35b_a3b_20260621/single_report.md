# RAGAS Evaluation Report

**Generated At**: 2026-06-21T11:46:51.480365  
**Evaluation Mode**: single  
**Sample Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.835 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.794 | Whether answers directly address the question |
| **Context Precision** | 0.917 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.479 | Completeness of recommendation fields |
| **Average Response Time** | 27446 ms | End-to-end response latency |

---

## 2. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 27521 ms
- **Faithfulness**: 0.923
- **Answer Relevancy**: 0.855
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: For SSBR-001, the reported functionalization reagent is 3-mercaptopropanol (MPL), and the resulting ...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 24643 ms
- **Faithfulness**: 0.905
- **Answer Relevancy**: 0.921
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: Carboxyl-functionalized SSBR-002 reports an optimal balance of mechanical properties, rolling resist...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 26956 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.911
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: The reported dΔG' values representing silica flocculation for the specified solution-polymerized sty...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 25040 ms
- **Faithfulness**: 0.724
- **Answer Relevancy**: 0.845
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The direct-English knowledge base reports SSBR-021 as an in-chain amino-functionalized solution-poly...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 26727 ms
- **Faithfulness**: 0.962
- **Answer Relevancy**: 0.971
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: For epoxy-functionalized SSBR-062, the reported tire-performance values indicate enhanced wet-skid r...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 39195 ms
- **Faithfulness**: 0.950
- **Answer Relevancy**: 0.927
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: In SSBR-026, the bio-based modification utilizes β-myrcene, a bio-based monoterpene, as the function...

---

### Sample 7: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 31462 ms
- **Faithfulness**: 0.818
- **Answer Relevancy**: 0.961
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: The modifier utilized for nanosilica in the SSBR-043 formulation is [3-(2-aminoethyl) aminopropyl] t...

---

### Sample 8: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 20289 ms
- **Faithfulness**: 0.688
- **Answer Relevancy**: 0.900
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: SSBR-100 is marked as rejected because the sample ID does not map to any actual SSBR formulation wit...

---

### Sample 9: What does the Chigusa Yamada thesis report about f...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 26448 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.582
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 1.000

**Answer Preview**: The Chigusa Yamada thesis reports an investigation into the influence of differently functionalized ...

---

### Sample 10: What sustainable filler is studied in the Priyanka...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 29660 ms
- **Faithfulness**: 0.864
- **Answer Relevancy**: 0.997
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: The sustainable filler studied in the Priyanka Sekar thesis for SSBR/BR tire compounds is hydrotherm...

---

### Sample 11: What does the Somayeh Maghami thesis cover about s...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 20870 ms
- **Faithfulness**: 0.838
- **Answer Relevancy**: 0.654
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: The Somayeh Maghami thesis primarily investigates the viscoelastic properties of silica-filled tire ...

---

### Sample 12: What reactive mixing conditions are reported in th...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 30537 ms
- **Faithfulness**: 0.450
- **Answer Relevancy**: 0.000
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: **Reference only: the retrieved evidence has medium relevance.**

Based on the retrieved samples, sp...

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
