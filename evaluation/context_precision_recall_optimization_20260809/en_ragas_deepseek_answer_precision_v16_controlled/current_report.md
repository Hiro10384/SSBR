# RAGAS Evaluation Report

**Generated at**: 2026-08-14T00:57:12.697128<br>
**Evaluation mode**: current<br>
**Language**: en<br>
**Dataset version**: 2026-08-06.current-three-library.v1<br>
**Samples**: 10<br>
**Report status**: VALID<br>
**Scoring mode**: Strict RAGAS

---

## 1. Aggregate metrics

| Metric | Value | Meaning |
|---|---:|---|
| Faithfulness | 0.929 | Claims supported by retrieved context |
| Answer Relevancy | 0.658 | Response relevance to the question |
| Context Precision | 1.000 | Ranking quality of retrieved evidence |
| Context Recall | 0.308 | Coverage of reference evidence |
| Answer Correctness | 0.515 | Agreement with the reference answer |
| Citation Accuracy | 1.000 | Traceability of cited records |
| Recommendation Completeness | 0.900 | Completeness of recommendation fields |
| Expected Sample Recall | 1.000 | Recall of manually expected records |
| Source Coverage | 0.333 | Coverage of expected libraries |
| Mean response time | 58085 ms | End-to-end system latency |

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
- **Response time**: 78625 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.713
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.712
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Journal-071
- Mechanism / Dispersion: Amino-containing 1,1-diphenylethylene (DPE) derivatives were introduced into the SSBR chain or chain ends via living anionic polymerization, significantly improving silica 

---

### Case 2: What mechanism and dynamic-performance advantages does the VOC-free BE

- **Case ID**: CUR-002
- **Task type**: answer
- **Mode**: current
- **Category**: journal_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 8947 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.731
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.742
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Journal-029
- Mechanism: [2.] Interfacial Modification Mechanism - Epoxy ring-opening reaction with silanol groups on SiO2 - Polysulfide bonds (-Sx-) participate in vulcanization crosslinking - Formation of a f

---

### Case 3: What end-capping conditions and efficiencies are recommended for POSS 

- **Case ID**: CUR-003
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Thesis-014, journal::Thesis-014, journal::Thesis-014
- **Response time**: 19360 ms
- **Faithfulness**: 0.875
- **Answer Relevancy**: 0.846
- **Context Precision**: 1.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.394
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 0.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.000

**Answer preview**: ## Evidence-bound answer

###
- Process conditions: (2)考察了结构调节剂用量 、 POSS用量 、 PS分子量 、 封端温度和封端反应 (Source: "Synthesis Study of POSS Dual End-Group Functionalized SSBR"; 李双珑; Thesis; 2017)
- Process conditions: 可识别符号,见原 PDF 第 9 页页图]POSS- PS-P O

---

### Case 4: How does Thesis-035 assess the benefits and limitations of ESSBR as a 

- **Case ID**: CUR-004
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Thesis-035, journal::Thesis-035, journal::Thesis-035
- **Response time**: 18851 ms
- **Faithfulness**: 0.875
- **Answer Relevancy**: 0.551
- **Context Precision**: 1.000
- **Context Recall**: 0.250
- **Answer Correctness**: 0.465
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.000

**Answer preview**: ## Evidence-bound answer

###
- With the help of the reaction between epoxy groups and silicon hydroxyl without any VOCs emission, nanosilica can be well dispersed in the rubber matrix when SSBR was partially replaced by ESSBR, which was pr

---

### Case 5: Which key process windows does Patent-001 claim for an end-functionali

- **Case ID**: CUR-005
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Patent-001, journal::Patent-001, journal::Patent-001
- **Response time**: 28312 ms
- **Faithfulness**: 0.920
- **Answer Relevancy**: 0.708
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.285
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.000

**Answer preview**: ## Evidence-bound answer

### Patent-001
- Process conditions: 表1 编号 0'°C tans 60°C tan8 白炭黑/the cited SSBR material 0.269 0.076 白炭黑/端基官能化the cited SSBR material 0.417 0.069 白炭黑/SSBR-1硫化胶的物机性能数据近似于实施例2。 (Source: "Preparation method of silic

---

### Case 6: What are the formulation boundaries of the low-Tg functionalized SBR t

- **Case ID**: CUR-006
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Patent-026, journal::Patent-026, journal::Patent-026
- **Response time**: 78604 ms
- **Faithfulness**: 0.929
- **Answer Relevancy**: 0.557
- **Context Precision**: 1.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.566
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.000

**Answer preview**: ## Evidence-bound answer

### Patent-026
- Dynamic performance: The shear modulus G* at 60° C was captured and the temperature at which the max tan delta occurred was recorded as the glass transition temperature, Tg. (Source: "Tire Tread wi

---

### Case 7: Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route fo

- **Case ID**: CUR-007
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_thesis
- **Retrieved records**: 5
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Thesis-035, journal::Journal-029, journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 57450 ms
- **Faithfulness**: 0.882
- **Answer Relevancy**: 0.538
- **Context Precision**: 1.000
- **Context Recall**: 0.250
- **Answer Correctness**: 0.518
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.500

**Answer preview**: ## Evidence-bound answer

### Journal-029
- Mechanism / Quantitative effect: [DMA tan δ-Temperature Curve] - Epoxy ring-opening reaction with silanol groups on SiO2 - Polysulfide bonds (-Sx-) participate in vulcanization crosslinking / 3. |

---

### Case 8: Synthesize the amino-functional routes in Journal-071 and Patent-026: 

- **Case ID**: CUR-008
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_patent
- **Retrieved records**: 5
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Journal-071, journal::Journal-071, journal::Journal-071, journal::Journal-071, journal::Patent-026
- **Response time**: 99929 ms
- **Faithfulness**: 0.941
- **Answer Relevancy**: 0.576
- **Context Precision**: 1.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.442
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.500

**Answer preview**: ## Evidence-bound answer

### Journal-071
- Mechanism / Quantitative effect: Hydrogen bonds formed between amino groups and surface hydroxyl groups of silica effectively reduced silica aggregate size and improved dispersion. - The α,ω-SSBR/

---

### Case 9: How does the ESSBR preparation evidence in Patent-002 complement the c

- **Case ID**: CUR-009
- **Task type**: synthesize
- **Mode**: current
- **Category**: thesis_patent
- **Retrieved records**: 5
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Thesis-035, journal::Thesis-035, journal::Patent-002, journal::Thesis-035, journal::Thesis-035
- **Response time**: 128494 ms
- **Faithfulness**: 0.944
- **Answer Relevancy**: 0.607
- **Context Precision**: 1.000
- **Context Recall**: 0.250
- **Answer Correctness**: 0.330
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.000

**Answer preview**: ## Evidence-bound answer

###
- Application / Quantitative effect: 表4-3 不同silica/SSBR/BR 复合材料的60°CTanδ:不同环氧度ESSBR 用作大分子偶联剂 (Source: "Preparation and Properties of Epoxidized Solution-Polymerized Styrene-Butadiene Rubber/Nanofiller Composite

---

### Case 10: Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on th

- **Case ID**: CUR-010
- **Task type**: synthesize
- **Mode**: current
- **Category**: three_library
- **Retrieved records**: 5
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Thesis-038, journal::Thesis-038, journal::Journal-071, journal::Thesis-038, journal::Patent-001
- **Response time**: 62275 ms
- **Faithfulness**: 0.926
- **Answer Relevancy**: 0.755
- **Context Precision**: 1.000
- **Context Recall**: 0.000
- **Answer Correctness**: 0.695
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 0.333

**Answer preview**: ## Evidence-bound answer

### Journal-071
- Mechanism / Quantitative effect: Hydrogen bonds formed between amino groups and surface hydroxyl groups of silica effectively reduced silica aggregate size and improved dispersion. - The α,ω-SSBR/

---

## 3. Metric notes

RAGAS metrics are bounded to [0, 1]. Citation Accuracy, Recommendation Completeness, Expected Sample Recall, and Source Coverage are SSBR-specific companion metrics. Missing formal RAGAS values are reported as N/A; strict runs never replace them with rule scores.

*Generated automatically by the SSBR RAGAS evaluator.*
