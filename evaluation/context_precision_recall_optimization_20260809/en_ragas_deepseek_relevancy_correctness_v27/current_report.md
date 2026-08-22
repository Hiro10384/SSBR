# RAGAS Evaluation Report

**Generated at**: 2026-08-14T21:13:09.987296<br>
**Evaluation mode**: current<br>
**Language**: en<br>
**Dataset version**: 2026-08-06.current-three-library.v1<br>
**Custom metric schema**: continuous-v2 (N/A excluded)<br>
**Samples**: 10<br>
**Report status**: VALID<br>
**Scoring mode**: Strict RAGAS

---

## 1. Aggregate metrics

| Metric | Value | Meaning |
|---|---:|---|
| Faithfulness | 0.948 | Claims supported by retrieved context |
| Answer Relevancy | 0.986 | Response relevance to the question |
| Context Precision | 0.933 | Ranking quality of retrieved evidence |
| Context Recall | 0.858 | Coverage of reference evidence |
| Answer Correctness | 0.664 | Agreement with the reference answer |
| Citation Accuracy | 0.950 | Traceability of cited records |
| Recommendation Completeness | 1.000 | Completeness of recommendation fields |
| Expected Sample Recall | 1.000 | Recall of manually expected records |
| Source Coverage | 1.000 | Coverage of expected libraries |
| Mean response time | 78782 ms | End-to-end system latency |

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
- **Response time**: 149958 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.862
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## 直接回答
针对“How does amino functionalization in Journal-071 change silica dispersion and tire dynamic performance?”，基于证据的结论如下：
- Journal-071：机理: Amino-containing 1,1-diphenylethylene (DPE) derivatives were introduced into the SSBR chain or c

---

### Case 2: What mechanism and dynamic-performance advantages does the VOC-free BE

- **Case ID**: CUR-002
- **Task type**: answer
- **Mode**: current
- **Category**: journal_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 148957 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.389
- **Citation Accuracy**: 0.500
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## 直接回答
针对“What mechanism and dynamic-performance advantages does the VOC-free BEP coupling agent in Journal-029 have over Si-69?”，基于证据的结论如下：
- Journal-029：机理: Interfacial Modification Mechanism - Epoxy ring-opening reaction with silanol gr

---

### Case 3: What end-capping conditions and efficiencies are recommended for POSS 

- **Case ID**: CUR-003
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **Response time**: 27383 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.784
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## 直接回答
针对“What end-capping conditions and efficiencies are recommended for POSS dual-end functionalized SSBR in Thesis-014?”，基于证据的结论如下：
- Thesis-014：工艺条件: Key Process Conditions: Optimal conditions: THF/Li molar ratio greater than 5, POSS/

---

### Case 4: How does Thesis-035 assess the benefits and limitations of ESSBR as a 

- **Case ID**: CUR-004
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 14341 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.595
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## 直接回答
针对“How does Thesis-035 assess the benefits and limitations of ESSBR as a VOC-free macromolecular coupling agent?”，基于证据的结论如下：
- Thesis-035：机理: the ring-opening reaction between epoxy groups and silanol groups does not produce volatil

---

### Case 5: Which key process windows does Patent-001 claim for an end-functionali

- **Case ID**: CUR-005
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **Response time**: 75354 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.856
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## 直接回答
针对“Which key process windows does Patent-001 claim for an end-functionalized SSBR/silica composite, and what dynamic performance is reported for Example 1?”，基于证据的结论如下：
- Patent-001：工艺条件: The invention provides a preparation method f

---

### Case 6: What are the formulation boundaries of the low-Tg functionalized SBR t

- **Case ID**: CUR-006
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **Response time**: 45835 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.823
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## 直接回答
针对“What are the formulation boundaries of the low-Tg functionalized SBR tread in Patent-026, and does Example W1 improve the braking/rolling-resistance balance?”，基于证据的结论如下：
- Patent-026：动态性能: Example W1 exhibits a shear modulus G* o

---

### Case 7: Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route fo

- **Case ID**: CUR-007
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_thesis
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal
- **Retrieved samples**: thesis::Thesis-035, journal::Journal-029, journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 31225 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.954
- **Context Precision**: 0.500
- **Context Recall**: 0.500
- **Answer Correctness**: 0.364
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Direct answer
For the question “Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route for VOC-free silica interface modification.”, the evidence-based answer is:
- Common ground: Both routes modify the silica interface with

---

### Case 8: Synthesize the amino-functional routes in Journal-071 and Patent-026: 

- **Case ID**: CUR-008
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_patent
- **Retrieved records**: 5
- **Retrieved sources**: journal, patent
- **Retrieved samples**: journal::Journal-071, journal::Journal-071, journal::Journal-071, journal::Journal-071, patent::Patent-026
- **Response time**: 45435 ms
- **Faithfulness**: 0.615
- **Answer Relevancy**: 0.945
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.585
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Direct answer
For the question “Synthesize the amino-functional routes in Journal-071 and Patent-026: how do they act in silica systems, and what evidence does each provide?”, the evidence-based answer is:
- Common ground: All routes use

---

### Case 9: How does the ESSBR preparation evidence in Patent-002 complement the c

- **Case ID**: CUR-009
- **Task type**: synthesize
- **Mode**: current
- **Category**: thesis_patent
- **Retrieved records**: 5
- **Retrieved sources**: thesis, patent
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 176512 ms
- **Faithfulness**: 0.870
- **Answer Relevancy**: 1.000
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.667
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Direct answer
For the question “How does the ESSBR preparation evidence in Patent-002 complement the composite-application evidence in Thesis-035?”, the evidence-based answer is:
- Common ground: Both sources concern ESSBR, linking its c

---

### Case 10: Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on th

- **Case ID**: CUR-010
- **Task type**: synthesize
- **Mode**: current
- **Category**: three_library
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal, patent
- **Retrieved samples**: thesis::Thesis-038, thesis::Thesis-038, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **Response time**: 72820 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.964
- **Context Precision**: 0.833
- **Context Recall**: 0.750
- **Answer Correctness**: 0.714
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: N/A
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Direct answer
For the question “Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on the mechanisms and quantitative effects of amino functionalization, siloxane additives, and halosilane end-capping for improving the SSBR

---

## 3. Metric notes

RAGAS metrics are bounded to [0, 1]. Citation Accuracy, Recommendation Completeness, Expected Sample Recall, and Source Coverage are SSBR-specific companion metrics. Missing formal RAGAS values are reported as N/A; strict runs never replace them with rule scores.

*Generated automatically by the SSBR RAGAS evaluator.*
