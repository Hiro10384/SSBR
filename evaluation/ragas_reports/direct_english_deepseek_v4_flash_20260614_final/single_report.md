# RAGAS Evaluation Report

**Generated At**: 2026-06-14T14:56:34.301116  
**Evaluation Mode**: single  
**Sample Count**: 8

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.860 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.679 | Whether answers directly address the question |
| **Context Precision** | 0.875 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.344 | Completeness of recommendation fields |
| **Average Response Time** | 1 ms | End-to-end response latency |

---

## 2. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 3505 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.621
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: For the candidate, the reported functionalization reagent is **3-mercaptopropanol (MPL)**, and the introduced functional group is **-OH (hydroxyl)** [Candidate 1].

The modification is achieved via th...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 7352 ms
- **Faithfulness**: 0.680
- **Answer Relevancy**: 0.666
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: For carboxyl-functionalized the candidate, the reported performance balance is an **optimal trade-off among mechanical properties, rolling resistance, and wet skid resistance**, enabled by dual hydrog...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 6306 ms
- **Faithfulness**: 0.765
- **Answer Relevancy**: 0.554
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: Based on the retrieved sample information, the reported dΔG' (silica flocculation) values are as follows:

- **the candidate**: **398.85 kPa** [Candidate 3].
- **the candidate**: **285.96 kPa** [Candi...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5658 ms
- **Faithfulness**: 0.786
- **Answer Relevancy**: 0.758
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: ## Direct Answer

The direct-English knowledge base reports that **the candidate** is an in-chain amino-functionalized solution-polymerized styrene-butadiene rubber (IC-SSBR) synthesized via living an...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 6808 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.805
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: For **epoxy-functionalized the candidate** (20% epoxy degree, produced with hydrogen peroxide/formic acid), the directly reported tire-performance values are:

- **Wet-skid resistance**: tanδ at 0 °C ...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 6052 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.695
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: In the candidate, the bio-based modification involves the incorporation of **β-myrcene** (a bio-based monoterpene) as a comonomer via anionic copolymerization, which introduces an **isopropylidene-con...

---

### Sample 7: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 6828 ms
- **Faithfulness**: 0.750
- **Answer Relevancy**: 0.783
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: The modifier used for nanosilica in the candidate is **[3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO)** [Candidate 1]. This silane coupling agent is applied as a coating on the nanosilica fil...

---

### Sample 8: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5287 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.547
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: **the candidate is marked as rejected because it does not map to an actual SSBR formulation in its source paper.** The paper—DOI 10.1002/app.52682—investigates epoxidized natural rubber (ENR)/NR/silic...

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
