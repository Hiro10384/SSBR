# RAGAS Evaluation Report

**Generated at**: 2026-08-14T01:32:55.448323<br>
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
| Faithfulness | 0.986 | Claims supported by retrieved context |
| Answer Relevancy | 0.651 | Response relevance to the question |
| Context Precision | 0.833 | Ranking quality of retrieved evidence |
| Context Recall | 0.708 | Coverage of reference evidence |
| Answer Correctness | 0.664 | Agreement with the reference answer |
| Citation Accuracy | 1.000 | Traceability of cited records |
| Recommendation Completeness | 1.000 | Completeness of recommendation fields |
| Expected Sample Recall | 1.000 | Recall of manually expected records |
| Source Coverage | 1.000 | Coverage of expected libraries |
| Mean response time | 60317 ms | End-to-end system latency |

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
- **Response time**: 31055 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.681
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
- **Response time**: 33573 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.743
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.726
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
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **Response time**: 17628 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.807
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.760
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

###
- Process conditions: [SYS-01: POSS Dual End-Group Functionalized Polystyrene (POSS-PS-POSS)] - Key Process Conditions: Optimal conditions: THF/Li molar ratio greater than 5, POSS/Li molar ratio equal to 1.1, r

---

### Case 4: How does Thesis-035 assess the benefits and limitations of ESSBR as a 

- **Case ID**: CUR-004
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 26118 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.601
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.581
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

###
- Mechanism: [Structure-Property Relationships and Mechanisms] the ring-opening reaction between epoxy groups and silanol groups does not produce volatile organic compounds. (PDF p.70, L4, reported)
- Benefit: 

---

### Case 5: Which key process windows does Patent-001 claim for an end-functionali

- **Case ID**: CUR-005
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **Response time**: 83298 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.792
- **Context Precision**: 1.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.905
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Patent-001
- Process conditions: molar ratio of the halosilane coupling agent to the dilithium initiator is 0.5~5:1 - Mixing nano-silica powder having a mass of 3~10 wt% of the end-group functionalized... zed s

---

### Case 6: What are the formulation boundaries of the low-Tg functionalized SBR t

- **Case ID**: CUR-006
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **Response time**: 77927 ms
- **Faithfulness**: 0.882
- **Answer Relevancy**: 0.548
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.621
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Patent-026
- Dynamic performance: [Example W1] In tire tests normalized to Control C1 as 100, the wet braking index is 100, the dry braking index is 100, and the rolling resistance index is 100 [PDF p.17].
- Dy

---

### Case 7: Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route fo

- **Case ID**: CUR-007
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_thesis
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal
- **Retrieved samples**: thesis::Thesis-035, journal::Journal-029, journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 41920 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.523
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.489
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

###
- Mechanism: [Structure-Property Relationships and Mechanisms] the ring-opening reaction between epoxy groups and silanol groups d... roduce volatile organic compounds. (PDF p.70, L4, reported)
- Quantitative e

---

### Case 8: Synthesize the amino-functional routes in Journal-071 and Patent-026: 

- **Case ID**: CUR-008
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_patent
- **Retrieved records**: 5
- **Retrieved sources**: journal, patent
- **Retrieved samples**: journal::Journal-071, journal::Journal-071, journal::Journal-071, journal::Journal-071, patent::Patent-026
- **Response time**: 45253 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.480
- **Context Precision**: 0.000
- **Context Recall**: 0.333
- **Answer Correctness**: 0.625
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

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
- **Retrieved sources**: thesis, patent
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 179968 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.575
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.503
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

###
- Mechanism: [Structure-Property Relationships and Mechanisms] the ring-opening reaction between epoxy groups and silanol groups d... roduce volatile organic compounds. (PDF p.70, L4, reported)
- Process condit

---

### Case 10: Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on th

- **Case ID**: CUR-010
- **Task type**: synthesize
- **Mode**: current
- **Category**: three_library
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal, patent
- **Retrieved samples**: thesis::Thesis-038, thesis::Thesis-038, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **Response time**: 66434 ms
- **Faithfulness**: 0.974
- **Answer Relevancy**: 0.762
- **Context Precision**: 0.333
- **Context Recall**: 0.750
- **Answer Correctness**: 0.719
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

###
- Mechanism / Benefit: The mechanism by which siloxane groups react with silanol groups on the silica surface to improve dispersion and dynamic mechanical properties was elucidated (PDF p.18, Medium (curated or

---

## 3. Metric notes

RAGAS metrics are bounded to [0, 1]. Citation Accuracy, Recommendation Completeness, Expected Sample Recall, and Source Coverage are SSBR-specific companion metrics. Missing formal RAGAS values are reported as N/A; strict runs never replace them with rule scores.

*Generated automatically by the SSBR RAGAS evaluator.*
