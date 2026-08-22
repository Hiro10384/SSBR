# RAGAS Evaluation Report

**Generated at**: 2026-08-20T16:33:52.966542<br>
**Evaluation mode**: current<br>
**Language**: en<br>
**Dataset version**: 2026-08-06.current-three-library.v1<br>
**Custom metric schema**: continuous-v2 (N/A excluded)<br>
**Samples**: 10<br>
**Report status**: VALID<br>
**Scoring mode**: Strict RAGAS<br>
**Generation model**: deepseek-v4-flash-0731<br>
**RAGAS judge**: deepseek-v4-flash-0731<br>
**Snapshot SHA-256**: 6e5082861e39a65a08b66dd8f32a750a46ac073d642437bee417c32941ff835a

---

## 1. Aggregate metrics

| Metric | Value | Meaning |
|---|---:|---|
| Faithfulness | 0.943 | Claims supported by retrieved context |
| Answer Relevancy | 0.986 | Response relevance to the question |
| Context Precision | 0.850 | Ranking quality of retrieved evidence |
| Context Recall | 0.942 | Coverage of reference evidence |
| Answer Correctness | 0.850 | Agreement with the reference answer |
| Citation Accuracy | 1.000 | Traceability of cited records |
| Recommendation Completeness | 1.000 | Completeness of recommendation fields |
| Expected Sample Recall | 1.000 | Recall of manually expected records |
| Source Coverage | 1.000 | Coverage of expected libraries |
| Mean response time | 24506 ms | End-to-end system latency |

---

## 2. Per-case results

### Case 1: How does amino functionalization in Journal-071 change silica dispersi

- **Case ID**: CUR-001
- **Task type**: answer
- **Mode**: current
- **Category**: journal_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Journal-071, journal::Journal-071, journal::Journal-071
- **Response time**: 11796 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.876
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: How does amino functionalization in Journal-071 change silica dispersion and tire dynamic performance
- Journal-071 — mechanism: Amino-containing 1,1-diphenylethylene (DPE) derivatives were introduced into the SSBR chain o

---

### Case 2: What mechanism and dynamic-performance advantages does the VOC-free BE

- **Case ID**: CUR-002
- **Task type**: answer
- **Mode**: current
- **Category**: journal_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 10096 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.830
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: What mechanism and dynamic-performance advantages does the VOC-free BEP coupling agent in Journal-029 have over Si-69
- Journal-029 — mechanism: Interfacial Modification Mechanism - Epoxy ring-opening reaction with silanol

---

### Case 3: What end-capping conditions and efficiencies are recommended for POSS 

- **Case ID**: CUR-003
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **Response time**: 10633 ms
- **Faithfulness**: 0.800
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.904
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: What end-capping conditions and efficiencies are recommended for POSS dual-end functionalized SSBR in Thesis-014
- Thesis-014 — process conditions: The recommended conditions are THF/Li > 5, POSS/Li = 1.1, 60°C for 50 min,

---

### Case 4: How does Thesis-035 assess the benefits and limitations of ESSBR as a 

- **Case ID**: CUR-004
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 20868 ms
- **Faithfulness**: 0.889
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.867
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: How does Thesis-035 assess the benefits and limitations of ESSBR as a VOC-free macromolecular coupling agent
- Thesis-035 — mechanism: ESSBR epoxy groups ring-open with silica silanols without VOC emissions, so ESSBR acts 

---

### Case 5: Which key process windows does Patent-001 claim for an end-functionali

- **Case ID**: CUR-005
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **Response time**: 12387 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.914
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: Which key process windows does Patent-001 claim for an end-functionalized SSBR/silica composite, and what dynamic performance is reported for Example 1
- Patent-001 — process conditions: The invention provides a preparatio

---

### Case 6: What are the formulation boundaries of the low-Tg functionalized SBR t

- **Case ID**: CUR-006
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **Response time**: 15373 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.791
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: What are the formulation boundaries of the low-Tg functionalized SBR tread in Patent-026, and does Example W1 improve the braking/rolling-resistance balance
- Patent-026 — dynamic performance: Example W1 exhibits a shear m

---

### Case 7: Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route fo

- **Case ID**: CUR-007
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_thesis
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal
- **Retrieved samples**: thesis::Thesis-035, journal::Journal-029, journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 28470 ms
- **Faithfulness**: 0.933
- **Answer Relevancy**: 0.950
- **Context Precision**: 0.500
- **Context Recall**: 1.000
- **Answer Correctness**: 0.881
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route for VOC-free silica interface modification
- Common ground: The sources address complementary routes for strengthening the SSBR/silica interface.
- Differ

---

### Case 8: Synthesize the amino-functional routes in Journal-071 and Patent-026: 

- **Case ID**: CUR-008
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_patent
- **Retrieved records**: 5
- **Retrieved sources**: journal, patent
- **Retrieved samples**: journal::Journal-071, journal::Journal-071, journal::Journal-071, journal::Journal-071, patent::Patent-026
- **Response time**: 29461 ms
- **Faithfulness**: 0.900
- **Answer Relevancy**: 0.944
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.899
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: Synthesize the amino-functional routes in Journal-071 and Patent-026: how do they act in silica systems, and what evidence does each provide
- Common ground: All routes use amino functionalization to strengthen the SSBR/si

---

### Case 9: How does the ESSBR preparation evidence in Patent-002 complement the c

- **Case ID**: CUR-009
- **Task type**: synthesize
- **Mode**: current
- **Category**: thesis_patent
- **Retrieved records**: 5
- **Retrieved sources**: thesis, patent
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 55865 ms
- **Faithfulness**: 0.909
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 0.750
- **Answer Correctness**: 0.735
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: None

**Answer preview**: ## Direct answer: How does the ESSBR preparation evidence in Patent-002 complement the composite-application evidence in Thesis-035
- Common ground: Both sources concern ESSBR, linking its controllable preparation to composite use.
- Differ

---

### Case 10: Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on th

- **Case ID**: CUR-010
- **Task type**: synthesize
- **Mode**: current
- **Category**: three_library
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal, patent
- **Retrieved samples**: thesis::Thesis-038, thesis::Thesis-038, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **Response time**: 50113 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.969
- **Context Precision**: 0.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.804
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000
- **Metric adjudication**: {"context_precision": {"reason": "exact_zero_conflicts_with_complete_relevant_context", "initial": 0.0, "rejudged": [0.5833333333041666, 0.0], "adjudicated": 0.0, "aggregation": "median_of_three", "semantic_reference_coverage": 0.75, "numeric_reference_coverage": 1.0, "judge_model": "deepseek-v4-flash-0731"}}

**Answer preview**: ## Direct answer: Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on the mechanisms and quantitative effects of amino functionalization, siloxane additives, and halosilane end-capping for improving the SSBR/silica interface

---

## 3. Metric notes

RAGAS metrics are bounded to [0, 1]. Citation Accuracy, Recommendation Completeness, Expected Sample Recall, and Source Coverage are SSBR-specific companion metrics. Missing formal RAGAS values are reported as N/A; strict runs never replace them with rule scores.

*Generated automatically by the SSBR RAGAS evaluator.*
