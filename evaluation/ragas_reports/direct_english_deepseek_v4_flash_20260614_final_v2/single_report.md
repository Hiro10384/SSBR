# RAGAS Evaluation Report

**Generated At**: 2026-06-14T15:10:27.348798  
**Evaluation Mode**: single  
**Sample Count**: 8

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.811 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.538 | Whether answers directly address the question |
| **Context Precision** | 0.875 | Ranking quality of retrieved contexts |
| **Context Recall** | 1.000 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.312 | Completeness of recommendation fields |
| **Average Response Time** | 1 ms | End-to-end response latency |

---

## 2. Detailed Results

### Sample 1: What reagent and functional group are reported for...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 3815 ms
- **Faithfulness**: 0.769
- **Answer Relevancy**: 0.591
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: For the candidate, the reported functionalization reagent is **3-mercaptopropanol (MPL)** and the core functional group is **hydroxyl (-OH)** [Candidate 1].

This information comes from a single relev...

---

### Sample 2: What performance balance is reported for carboxyl-...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 7416 ms
- **Faithfulness**: 0.810
- **Answer Relevancy**: 0.590
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: For **the candidate**, the reported performance balance is achieved through in-chain carboxyl (–COOH) functionalization via grafting of approximately 70 molecules of **11-mercaptoundecanoic acid (MUA)...

---

### Sample 3: What dDeltaG' values are reported for SSBR-003, SS...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 8321 ms
- **Faithfulness**: 0.684
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: **Reported dΔG' Values for the candidate, the candidate, and the candidate**

- **the candidate**: dΔG' (silica flocculation) = **398.85 kPa** [Candidate 3, Feature 3]. 
- **the candidate**: dΔG' = **...

---

### Sample 4: What does the direct-English knowledge base report...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5082 ms
- **Faithfulness**: 0.962
- **Answer Relevancy**: 0.497
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.750

**Answer Preview**: The direct-English knowledge base reports that **the candidate** is an **in-chain amino-functionalized solution-polymerized styrene–butadiene rubber (IC-SSBR)** designed for tire tread compounds. Key ...

---

### Sample 5: What tire-performance values are reported for epox...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5151 ms
- **Faithfulness**: 0.824
- **Answer Relevancy**: 0.793
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: For epoxy-functionalized the candidate (20% epoxidation degree), the following tire-performance values are reported:

- **Wet-skid resistance**: tanδ at 0 °C = **0.467** (improved over TESPD reference...

---

### Sample 6: What bio-based modification and filler are studied...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5369 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.634
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.500

**Answer Preview**: In the candidate, the bio-based modification is the incorporation of **β-myrcene (a bio-based monoterpene)** via anionic copolymerization, which introduces an **isopropylidene-containing long nonpolar...

---

### Sample 7: What modifier is used for nanosilica in SSBR-043?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 5104 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.738
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: The modifier used for nanosilica in the candidate is **[3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO)** [Candidate 1]. According to the literature source (DOI: 10.1002/app.28621), this silane...

---

### Sample 8: Why is SSBR-100 marked as rejected?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 7754 ms
- **Faithfulness**: 0.538
- **Answer Relevancy**: 0.462
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: the candidate is marked as **rejected** because the paper associated with this sample ID (DOI: 10.1002/app.52682) does **not contain any SSBR formulations or experimental data** on solution-polymerize...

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
