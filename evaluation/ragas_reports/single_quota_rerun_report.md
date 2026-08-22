# RAGAS Evaluation Report

**Generated At**: 2026-06-01T21:04:42.640429  
**Evaluation Mode**: single_quota_rerun  
**Sample Count**: 4

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Faithfulness** | 0.754 | Whether answers are grounded in retrieved contexts |
| **Answer Relevancy** | 0.682 | Whether answers directly address the question |
| **Context Precision** | 0.750 | Ranking quality of retrieved contexts |
| **Context Recall** | 0.542 | Coverage of reference evidence |
| **Citation Accuracy** | 1.000 | Traceability of cited samples |
| **Recommendation Completeness** | 0.125 | Completeness of recommendation fields |
| **Average Response Time** | 1 ms | End-to-end response latency |

---

## 2. Detailed Results

### Sample 1: What tan delta at 60 C level is desirable for low ...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 20666 ms
- **Faithfulness**: 0.553
- **Answer Relevancy**: 0.740
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: ## Direct Answer

For low rolling resistance in SSBR tire applications, a **lower tan δ at 60°C is desirable**, with values around **0.078–0.079** representing excellent performance based on the retri...

---

### Sample 2: What tensile strength is reported for carboxyl-fun...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 12724 ms
- **Faithfulness**: 0.857
- **Answer Relevancy**: 0.993
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: **Direct Answer:** The carboxyl-functionalized SSBR reports a tensile strength of **26 MPa**.

**Supporting Details:**

This value comes from SSBR functionalized with **11-mercaptoundecanoic acid (MUA...

---

### Sample 3: How does vinyl content affect SSBR properties?...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 21608 ms
- **Faithfulness**: 0.816
- **Answer Relevancy**: 0.993
- **Context Precision**: 1.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.000

**Answer Preview**: ## Effect of Vinyl Content on SSBR Properties

Vinyl content significantly influences SSBR properties by affecting glass transition temperature (Tg), mechanical performance, and dynamic properties cri...

---

### Sample 4: What performance profile is reported for beta-myrc...

- **Mode**: single
- **Retrieved Samples**: 3
- **Response Time**: 16259 ms
- **Faithfulness**: 0.789
- **Answer Relevancy**: 0.000
- **Context Precision**: 0.000
- **Citation Accuracy**: 1.000
- **Recommendation**: 0.250

**Answer Preview**: ## Answer

**No information is available for beta-myrcene-copolymerized the candidate in the retrieved samples.**

The retrieved sample information does not contain any data on the candidate or any SS...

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
