# RAG Retrieval Evaluation Report

**Generated At**: 2026-06-04 21:58:21  
**Evaluation Parameter**: Top-K = 5  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@5** | 41.7% (5/12) | Share of queries whose Top-5 results include at least one relevant sample |
| **Avg Precision@5** | 13.3% | Average share of relevant or acceptable samples in Top-5 results |
| **MRR** | 0.294 | Mean Reciprocal Rank of the first relevant result |

---

## 2. Metrics By Category

| Category | Query Count | Hit Rate | Avg Precision |
|------|--------|----------|---------------|
| amino_functionalization | 1 | 100.0% | 40.0% |
| dispersion | 1 | 100.0% | 40.0% |
| dynamic_performance | 1 | 0.0% | 0.0% |
| epoxy_functionalization | 1 | 0.0% | 20.0% |
| mechanical_performance | 1 | 0.0% | 0.0% |
| microstructure | 1 | 0.0% | 0.0% |
| molecular_architecture | 1 | 0.0% | 0.0% |
| reagent_selection | 1 | 0.0% | 0.0% |
| rolling_resistance | 1 | 0.0% | 0.0% |
| silane_functionalization | 1 | 100.0% | 20.0% |
| sustainable_formulation | 1 | 100.0% | 20.0% |
| thermal_performance | 1 | 100.0% | 20.0% |

---

## 3. Detailed Results

### Q001: How can silica dispersion be improved in SSBR compounds?

- **Category**: dispersion
- **Hit**: ✅ (first relevant rank: 3)
- **Precision@5**: 40.0%
- **Labeled Relevant**: SSBR-005, SSBR-018, SSBR-002, SSBR-001
- **Retrieved Results**: SSBR-023, SSBR-021, SSBR-018, SSBR-003, SSBR-114

### Q002: Which MPTES silane-functionalized SSBR samples report wet-grip tan delta at 0 C?

- **Category**: dynamic_performance
- **Hit**: ❌ (first relevant rank: N/A)
- **Precision@5**: 0.0%
- **Labeled Relevant**: SSBR-004, SSBR-005, SSBR-003
- **Retrieved Results**: SSBR-025, SSBR-111, SSBR-115, SSBR-040, SSBR-064

### Q003: Which samples provide low rolling resistance around tan delta at 60 C of 0.08?

- **Category**: rolling_resistance
- **Hit**: ❌ (first relevant rank: N/A)
- **Precision@5**: 0.0%
- **Labeled Relevant**: SSBR-062, SSBR-005, SSBR-021
- **Retrieved Results**: SSBR-052, SSBR-023, SSBR-086, SSBR-017, SSBR-112

### Q004: What carboxyl-functionalized SSBR has the highest tensile strength?

- **Category**: mechanical_performance
- **Hit**: ❌ (first relevant rank: N/A)
- **Precision@5**: 0.0%
- **Labeled Relevant**: SSBR-002
- **Retrieved Results**: SSBR-114, SSBR-084, SSBR-068, SSBR-041, SSBR-025

### Q005: What tensile strength is reported for MPTES silane-functionalized SSBR?

- **Category**: silane_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-004, SSBR-005, SSBR-003
- **Retrieved Results**: SSBR-005, SSBR-114, SSBR-002, SSBR-047, SSBR-041

### Q006: How does amino functionalization improve silica dispersion and tire performance?

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 40.0%
- **Labeled Relevant**: SSBR-018, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-021, SSBR-025, SSBR-030, SSBR-041

### Q007: What epoxy group functionalization sample is suitable for high-performance green tire tread compound?

- **Category**: epoxy_functionalization
- **Hit**: ❌ (first relevant rank: N/A)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-106, SSBR-115, SSBR-052, SSBR-088, SSBR-036

### Q008: How does functionalization influence Tg in SSBR composites?

- **Category**: thermal_performance
- **Hit**: ✅ (first relevant rank: 5)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-003, SSBR-005, SSBR-004, SSBR-002, SSBR-001
- **Retrieved Results**: SSBR-084, SSBR-038, SSBR-025, SSBR-041, SSBR-001

### Q009: What are the advantages of star-shaped SSBR nanocomposites?

- **Category**: molecular_architecture
- **Hit**: ❌ (first relevant rank: N/A)
- **Precision@5**: 0.0%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-048, SSBR-078, SSBR-044, SSBR-107, SSBR-031

### Q010: What bio-based beta-myrcene S-SMBR sample reports tensile strength of 24.7 MPa?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-068, SSBR-021, SSBR-114, SSBR-088

### Q011: How should functionalization reagents be selected for high strength and low Payne effect?

- **Category**: reagent_selection
- **Hit**: ❌ (first relevant rank: N/A)
- **Precision@5**: 0.0%
- **Labeled Relevant**: SSBR-005, SSBR-002
- **Retrieved Results**: SSBR-081, SSBR-111, SSBR-090, SSBR-088, SSBR-021

### Q012: How do styrene content and vinyl content affect SSBR performance?

- **Category**: microstructure
- **Hit**: ❌ (first relevant rank: N/A)
- **Precision@5**: 0.0%
- **Labeled Relevant**: SSBR-043, SSBR-026, SSBR-001
- **Retrieved Results**: SSBR-093, SSBR-107, SSBR-025, SSBR-106, SSBR-079

---

## 4. Evaluation Method

### 4.1 Metric Definitions

- **Hit Rate@K**: Whether the system returns at least one relevant sample in Top-K results.
- **Precision@K**: Share of relevant or acceptable samples in Top-K results.
- **MRR (Mean Reciprocal Rank)**: How early the first relevant sample appears.

### 4.2 Labels

- **relevant**: Directly relevant samples; at least one is required for a hit.
- **acceptable**: Related samples that improve Precision but do not affect Hit.

### 4.3 Limitations

- The test set is intentionally compact and is best used as a regression check.
- Labels include expert judgment and may be refined as the corpus evolves.
- Retrieval difficulty is constrained by the current local knowledge-base size.

---

*Generated automatically by `scripts/evaluate_rag.py` for the SSBR English project.*
