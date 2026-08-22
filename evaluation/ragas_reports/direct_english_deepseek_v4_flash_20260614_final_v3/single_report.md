# RAGAS Evaluation Report

**Generated At**: 2026-06-14T15:22:44.122309  
**Evaluation Mode**: single  
**Sample Count**: 8

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.874 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.945 | Whether answers directly address the question |
| **Context Precision** | 0.875 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 0.875 | Traceability of cited samples |
| **Recommendation Completeness** | 0.281 | Completeness of recommendation fields |
| **Average Response Time** | 1 ms | End-to-end response latency |

---

## 2. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 3351 ms
- **Faithfulness**: 0.867
- **Answer Relevancy**: 0.948
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: For SSBR-001, the reported functionalization reagent is **3-mercaptopropanol (MPL)**, and the introduced functional group is **hydroxyl (–OH)** [SSBR-001]. The reagent is grafted onto the SSBR backbon...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5107 ms
- **Faithfulness**: 0.789
- **Answer Relevancy**: 0.957
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: For carboxyl-functionalized SSBR-002, the reported performance balance is an **optimal trade-off among mechanical strength, rolling resistance, and wet skid resistance**, achieved through dual hydroge...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5650 ms
- **Faithfulness**: 0.944
- **Answer Relevancy**: 0.935
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: The dΔG' values reported for the three samples are as follows: SSBR-003: **398.85 kPa** [SSBR-003]; SSBR-004: **285.96 kPa** [SSBR-004]; SSBR-005: **51.14 kPa** [SSBR-005].

These values quantify sili...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5522 ms
- **Faithfulness**: 0.870
- **Answer Relevancy**: 0.843
- **Context Precision**: 1.000
- **Citation Accuracy**: 0.000
- **Recommendation**: 0.750

**Answer Preview**: The direct‑English knowledge base reports that **SSBR‑021** is an in‑chain amino‑functionalized SSBR synthesized via living anionic polymerization using **DPE‑NMe₂ (1‑(4‑dimethylaminophenyl)‑1‑phenyle...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 3989 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.995
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: Based on the retrieved information for epoxy-functionalized SSBR-062, the following tire-performance values are reported. The SSBR-062 sample is an epoxidized SSBR (ESSBR) with a 20% epoxy degree, use...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 4700 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.934
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: The bio-based modification studied in SSBR-026 is the incorporation of **β-myrcene** (a bio-based monoterpene) via anionic copolymerization, yielding a polymer designated as solution-polymerized styre...

---

### Sample 7: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 6078 ms
- **Faithfulness**: 0.741
- **Answer Relevancy**: 0.982
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: The modifier used for nanosilica in SSBR-043 is **[3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO)** [SSBR-043]. This silane coupling agent is applied as a coating on the nanosilica surface at ...

---

### Sample 8: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 6877 ms
- **Faithfulness**: 0.778
- **Answer Relevancy**: 0.971
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: SSBR-100 is marked as **rejected** because the paper associated with that sample ID (DOI: 10.1002/app.52682) does **not** contain any experimental SSBR formulations. The study investigates epoxidized ...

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
