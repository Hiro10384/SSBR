# RAG Retrieval Evaluation Report

**Generated At**: 2026-06-01 16:10:32  
**Evaluation Parameter**: Top-K = 5  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@5** | 100.0% (12/12) | Share of queries whose Top-5 results include at least one relevant sample |
| **Avg Precision@5** | 31.7% | Average share of relevant or acceptable samples in Top-5 results |
| **MRR** | 0.743 | Mean Reciprocal Rank of the first relevant result |

---

## 2. Metrics By Category

| Category | Query Count | Hit Rate | Avg Precision |
|------|--------|----------|---------------|
| amino_functionalization | 1 | 100.0% | 20.0% |
| dispersion | 1 | 100.0% | 40.0% |
| dynamic_performance | 1 | 100.0% | 60.0% |
| epoxy_functionalization | 1 | 100.0% | 20.0% |
| mechanical_performance | 1 | 100.0% | 20.0% |
| microstructure | 1 | 100.0% | 20.0% |
| molecular_architecture | 1 | 100.0% | 20.0% |
| reagent_selection | 1 | 100.0% | 20.0% |
| rolling_resistance | 1 | 100.0% | 40.0% |
| silane_functionalization | 1 | 100.0% | 60.0% |
| sustainable_formulation | 1 | 100.0% | 20.0% |
| thermal_performance | 1 | 100.0% | 40.0% |

---

## 3. Detailed Results

### Q001: How can silica dispersion be improved in SSBR compounds?

- **Category**: dispersion
- **Hit**: ✅ (first relevant rank: 3)
- **Precision@5**: 40.0%
- **Labeled Relevant**: SSBR-018, SSBR-005, SSBR-001, SSBR-002
- **Retrieved Results**: SSBR-040, SSBR-116, SSBR-018, SSBR-005, SSBR-052

### Q002: Which MPTES silane-functionalized SSBR samples report wet-grip tan delta at 0 C?

- **Category**: dynamic_performance
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 60.0%
- **Labeled Relevant**: SSBR-005, SSBR-004, SSBR-003
- **Retrieved Results**: SSBR-004, SSBR-005, SSBR-047, SSBR-003, SSBR-049

### Q003: Which samples provide low rolling resistance around tan delta at 60 C of 0.08?

- **Category**: rolling_resistance
- **Hit**: ✅ (first relevant rank: 4)
- **Precision@5**: 40.0%
- **Labeled Relevant**: SSBR-021, SSBR-062, SSBR-005
- **Retrieved Results**: SSBR-025, SSBR-036, SSBR-046, SSBR-062, SSBR-021

### Q004: What carboxyl-functionalized SSBR has the highest tensile strength?

- **Category**: mechanical_performance
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-002
- **Retrieved Results**: SSBR-002, SSBR-043, SSBR-005, SSBR-044, SSBR-003

### Q005: What tensile strength is reported for MPTES silane-functionalized SSBR?

- **Category**: silane_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 60.0%
- **Labeled Relevant**: SSBR-005, SSBR-004, SSBR-003
- **Retrieved Results**: SSBR-004, SSBR-005, SSBR-003, SSBR-047, SSBR-040

### Q006: How does amino functionalization improve silica dispersion and tire performance?

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-018, SSBR-021
- **Retrieved Results**: SSBR-018, SSBR-064, SSBR-048, SSBR-045, SSBR-061

### Q007: What epoxy group functionalization sample is suitable for high-performance green tire tread compound?

- **Category**: epoxy_functionalization
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-036, SSBR-062, SSBR-076, SSBR-048, SSBR-046

### Q008: How does functionalization influence Tg in SSBR composites?

- **Category**: thermal_performance
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 40.0%
- **Labeled Relevant**: SSBR-005, SSBR-001, SSBR-002, SSBR-003, SSBR-004
- **Retrieved Results**: SSBR-001, SSBR-052, SSBR-017, SSBR-002, SSBR-047

### Q009: What are the advantages of star-shaped SSBR nanocomposites?

- **Category**: molecular_architecture
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-044, SSBR-043, SSBR-048, SSBR-042, SSBR-040

### Q010: What bio-based beta-myrcene S-SMBR sample reports tensile strength of 24.7 MPa?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-003, SSBR-005, SSBR-004, SSBR-078

### Q011: How should functionalization reagents be selected for high strength and low Payne effect?

- **Category**: reagent_selection
- **Hit**: ✅ (first relevant rank: 3)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-005, SSBR-002
- **Retrieved Results**: SSBR-069, SSBR-042, SSBR-005, SSBR-025, SSBR-021

### Q012: How do styrene content and vinyl content affect SSBR performance?

- **Category**: microstructure
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@5**: 20.0%
- **Labeled Relevant**: SSBR-043, SSBR-001, SSBR-026
- **Retrieved Results**: SSBR-043, SSBR-044, SSBR-042, SSBR-018, SSBR-002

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
