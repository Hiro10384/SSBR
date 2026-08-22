# RAGAS Evaluation Report

**Generated At**: 2026-06-14T14:38:44.504675  
**Evaluation Mode**: single  
**Sample Count**: 8

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.791 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.601 | Whether answers directly address the question |
| **Context Precision** | 0.917 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.312 | Completeness of recommendation fields |
| **Average Response Time** | 1 ms | End-to-end response latency |

---

## 2. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 3987 ms
- **Faithfulness**: 0.952
- **Answer Relevancy**: 0.820
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: For the candidate (in-chain functionalized SSBR), the reported functionalization reagent is **3-mercaptopropanol (MPL)** and the core functional group introduced is **-OH (hydroxyl)** [Candidate 1].

...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 7789 ms
- **Faithfulness**: 0.632
- **Answer Relevancy**: 0.984
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: For carboxyl-functionalized SSBR‑002, the reported performance balance is an **optimal combination of improved wet skid resistance, reduced rolling resistance, and enhanced tensile strength** when com...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 4751 ms
- **Faithfulness**: 0.571
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.333
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: Based on the retrieved sample information, the dΔG' (silica flocculation) values are reported for the candidate and the candidate, but not for the candidate.

**the candidate** has a dΔG' value of **3...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 11242 ms
- **Faithfulness**: 0.750
- **Answer Relevancy**: 0.269
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: The direct-English knowledge base provides a comprehensive profile for **the candidate**, which is an **in-chain amino-functionalized SSBR** synthesized via **DPE-NMe2 (1-(4-dimethylaminophenyl)-1-phe...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5639 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.846
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: For epoxy-functionalized the candidate (20% epoxy degree), two key tire-performance values are reported from dynamic mechanical analysis (DMA) of a silica/SSBR/BR composite where ESSBR acts as a macro...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 4004 ms
- **Faithfulness**: 0.933
- **Answer Relevancy**: 0.629
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: In the candidate, the bio-based modification is the introduction of β-myrcene (a bio-based monoterpene) via anionic copolymerization, and the filler system is carbon black [the candidate Comprehensive...

---

### Sample 7: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 3508 ms
- **Faithfulness**: 0.778
- **Answer Relevancy**: 0.783
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: The modifier used for nanosilica in the candidate is **[3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO)**, a silane coupling agent applied at a loading of **7% of the nanosilica mass** [Candida...

---

### Sample 8: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 7012 ms
- **Faithfulness**: 0.714
- **Answer Relevancy**: 0.477
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: the candidate is rejected because the paper assigned to that sample ID does not contain any SSBR formulation. The comprehensive profile for the candidate explicitly states: “This paper does not contai...

---


## 3. Evaluation Notes

### 3.1 RAGAS Metrics

- **Faithfulness**: Measures whether an answer is grounded in the retrieved contexts. Range: [0,1].
- **Answer Relevancy**: Measures whether an answer directly addresses the user question. Range: [0,1].
- **Context Precision**: Measures the ranking quality of relevant retrieved documents. Range: [0,1].
- **Context Recall**: Measures how much required reference evidence is covered by retrieved contexts. Range: [0,1].

### 3.2 Custom Metrics

- **Citation Accuracy**: Checks whether sample citations such as SSBR-XXX are traceable.
- **Recommendation Completeness**: Checks whether recommendation outputs include functional group, reagent, degree, and expected effect.

---

*Generated automatically by the SSBR English RAGAS evaluator.*
