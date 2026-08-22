# RAGAS Evaluation Report

**Generated at**: 2026-08-14T02:55:41.949421<br>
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
| Faithfulness | 0.931 | Claims supported by retrieved context |
| Answer Relevancy | 0.642 | Response relevance to the question |
| Context Precision | 0.950 | Ranking quality of retrieved evidence |
| Context Recall | 0.842 | Coverage of reference evidence |
| Answer Correctness | 0.717 | Agreement with the reference answer |
| Citation Accuracy | 1.000 | Traceability of cited records |
| Recommendation Completeness | 1.000 | Completeness of recommendation fields |
| Expected Sample Recall | 1.000 | Recall of manually expected records |
| Source Coverage | 1.000 | Coverage of expected libraries |
| Mean response time | 46278 ms | End-to-end system latency |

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
- **Response time**: 28676 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.771
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.736
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: Dispersion

Amino functionalization significantly improved silica dispersion: the silica aggregate size was reduced from approximately 200 nm to 90–125 nm, and both 3D transmission X-ray microscopy (TXM) and SEM confirmed a substantial disp

---

### Case 2: What mechanism and dynamic-performance advantages does the VOC-free BE

- **Case ID**: CUR-002
- **Task type**: answer
- **Mode**: current
- **Category**: journal_pure
- **Retrieved records**: 3
- **Retrieved sources**: journal
- **Retrieved samples**: journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 33346 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.650
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.573
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Performance enhancement of rubber composites using VOC-Free interfacial silica coupling agent
- Mechanism: [2.] Interfacial Modification Mechanism - Epoxy ring-opening reaction with silanol groups on SiO2 - Pol

---

### Case 3: What end-capping conditions and efficiencies are recommended for POSS 

- **Case ID**: CUR-003
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-014, thesis::Thesis-014, thesis::Thesis-014
- **Response time**: 27435 ms
- **Faithfulness**: 0.500
- **Answer Relevancy**: 0.867
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.761
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Synthesis Study of POSS Dual End-Group Functionalized SSBR
- Process conditions: [SYS-01: POSS Dual End-Group Functionalized Polystyrene (POSS-PS-POSS)] - Key Process Conditions: Optimal conditions: THF/Li mola

---

### Case 4: How does Thesis-035 assess the benefits and limitations of ESSBR as a 

- **Case ID**: CUR-004
- **Task type**: answer
- **Mode**: current
- **Category**: thesis_pure
- **Retrieved records**: 3
- **Retrieved sources**: thesis
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 37470 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.416
- **Context Precision**: 1.000
- **Context Recall**: 0.500
- **Answer Correctness**: 0.704
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Preparation and Properties of Epoxidized Solution-Polymerized Styrene-Butadiene Rubber/Nanofiller Composites
- Mechanism: [Structure-Property Relationships and Mechanisms] the ring-opening reaction between epox

---

### Case 5: Which key process windows does Patent-001 claim for an end-functionali

- **Case ID**: CUR-005
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-001, patent::Patent-001, patent::Patent-001
- **Response time**: 11341 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.739
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.831
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: For Patent-001, the claimed key process windows are:

- Polymerization: styrene/butadiene with a dilithium initiator at 50°C for 3 hours under nitrogen; then raise to 65–75°C and add a halosilane coupling agent for end-capping for 0.5–2 hou

---

### Case 6: What are the formulation boundaries of the low-Tg functionalized SBR t

- **Case ID**: CUR-006
- **Task type**: answer
- **Mode**: current
- **Category**: patent_pure
- **Retrieved records**: 3
- **Retrieved sources**: patent
- **Retrieved samples**: patent::Patent-026, patent::Patent-026, patent::Patent-026
- **Response time**: 23480 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.805
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.631
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Tire Tread with Low Tg Functionalized SBR
- Dynamic performance: [Example W1] In tire tests normalized to Control C1 as 100, the wet braking index is 100, the dry braking index is 100, and the rolling resistanc

---

### Case 7: Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route fo

- **Case ID**: CUR-007
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_thesis
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal
- **Retrieved samples**: thesis::Thesis-035, journal::Journal-029, journal::Journal-029, journal::Journal-029, journal::Journal-029
- **Response time**: 58568 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.485
- **Context Precision**: 0.500
- **Context Recall**: 0.500
- **Answer Correctness**: 0.707
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Preparation and Properties of Epoxidized Solution-Polymerized Styrene-Butadiene Rubber/Nanofiller Composites
- Mechanism: [Structure-Property Relationships and Mechanisms] the ring-opening reaction between epox

---

### Case 8: Synthesize the amino-functional routes in Journal-071 and Patent-026: 

- **Case ID**: CUR-008
- **Task type**: synthesize
- **Mode**: current
- **Category**: journal_patent
- **Retrieved records**: 5
- **Retrieved sources**: journal, patent
- **Retrieved samples**: journal::Journal-071, journal::Journal-071, journal::Journal-071, journal::Journal-071, patent::Patent-026
- **Response time**: 90566 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.594
- **Context Precision**: 1.000
- **Context Recall**: 0.667
- **Answer Correctness**: 0.630
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Improvement of silica dispersion in solution polymerized styrene-butadiene rubber via introducing amino functional groups
- Mechanism / Quantitative effect: Hydrogen bonds formed between amino groups and surfac

---

### Case 9: How does the ESSBR preparation evidence in Patent-002 complement the c

- **Case ID**: CUR-009
- **Task type**: synthesize
- **Mode**: current
- **Category**: thesis_patent
- **Retrieved records**: 5
- **Retrieved sources**: thesis, patent
- **Retrieved samples**: thesis::Thesis-035, thesis::Thesis-035, patent::Patent-002, thesis::Thesis-035, thesis::Thesis-035
- **Response time**: 85550 ms
- **Faithfulness**: 0.810
- **Answer Relevancy**: 0.449
- **Context Precision**: 1.000
- **Context Recall**: 1.000
- **Answer Correctness**: 0.891
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Preparation and Properties of Epoxidized Solution-Polymerized Styrene-Butadiene Rubber/Nanofiller Composites
- Mechanism / Application: [Structure-Property Relationships and Mechanisms] the ring-opening reactio

---

### Case 10: Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on th

- **Case ID**: CUR-010
- **Task type**: synthesize
- **Mode**: current
- **Category**: three_library
- **Retrieved records**: 5
- **Retrieved sources**: thesis, journal, patent
- **Retrieved samples**: thesis::Thesis-038, thesis::Thesis-038, journal::Journal-071, thesis::Thesis-038, patent::Patent-001
- **Response time**: 66345 ms
- **Faithfulness**: 1.000
- **Answer Relevancy**: 0.640
- **Context Precision**: 1.000
- **Context Recall**: 0.750
- **Answer Correctness**: 0.709
- **Citation Accuracy**: 1.000
- **Recommendation Completeness**: 1.000
- **Expected Sample Recall**: 1.000
- **Source Coverage**: 1.000

**Answer preview**: ## Evidence-bound answer

### Preparation of Siloxane-Functionalized Polymers and Study on Their Modification of Silica-Reinforced SSBR Performance
- Mechanism / Benefit: The mechanism by which siloxane groups react with silanol groups on t

---

## 3. Metric notes

RAGAS metrics are bounded to [0, 1]. Citation Accuracy, Recommendation Completeness, Expected Sample Recall, and Source Coverage are SSBR-specific companion metrics. Missing formal RAGAS values are reported as N/A; strict runs never replace them with rule scores.

*Generated automatically by the SSBR RAGAS evaluator.*
