# RAG Retrieval Evaluation Report

**Generated At**: 2026-06-27 15:41:08  
**Evaluation Parameter**: Top-K = 3  
**Test Case Count**: 12

---

## 1. Overall Metrics

| Metric | Value | Description |
|------|------|------|
| **Hit Rate@3** | 100.0% (12/12) | Share of queries whose Top-3 results include at least one relevant sample |
| **Avg Precision@3** | 47.2% | Average share of relevant or acceptable samples in Top-3 results |
| **MRR** | 0.917 | Mean Reciprocal Rank of the first relevant result |

---

## 2. Metrics By Category

| Category | Query Count | Hit Rate | Avg Precision |
|------|--------|----------|---------------|
| amino_functionalization | 1 | 100.0% | 66.7% |
| comparison | 1 | 100.0% | 66.7% |
| dispersion | 1 | 100.0% | 33.3% |
| epoxy_functionalization | 1 | 100.0% | 33.3% |
| evidence_validity | 1 | 100.0% | 33.3% |
| filler_modification | 1 | 100.0% | 33.3% |
| functionalization_degree | 1 | 100.0% | 100.0% |
| sustainable_formulation | 1 | 100.0% | 33.3% |
| thesis_functionalized_ssbr | 1 | 100.0% | 33.3% |
| thesis_reactive_mixing | 1 | 100.0% | 66.7% |
| thesis_sustainable_filler | 1 | 100.0% | 33.3% |
| thesis_tire_performance | 1 | 100.0% | 33.3% |

---

## 3. Detailed Results

### Q001: How can functionalization improve silica dispersion in SSBR compounds?

- **Category**: dispersion
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 33.3%
- **Labeled Relevant**: SSBR-005, SSBR-062, SSBR-021, SSBR-018
- **Retrieved Results**: SSBR-018, SSBR-048, SSBR-023

### Q002: What trade-off is observed as MPTES functionalization increases in the SSBR-003 to SSBR-005 series?

- **Category**: functionalization_degree
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 100.0%
- **Labeled Relevant**: SSBR-004, SSBR-005, SSBR-003
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-004

### Q003: Compare carboxyl and high-level alkoxysilane functionalization for silica-filled SSBR.

- **Category**: comparison
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@3**: 66.7%
- **Labeled Relevant**: SSBR-005, SSBR-002
- **Retrieved Results**: SSBR-003, SSBR-005, SSBR-030

### Q004: Compare chain-end and in-chain amino functionalization for silica-filled SSBR.

- **Category**: amino_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 66.7%
- **Labeled Relevant**: SSBR-021, SSBR-018
- **Retrieved Results**: SSBR-018, SSBR-021, SSBR-061

### Q005: What tire-performance values are reported for epoxy-functionalized SSBR-062?

- **Category**: epoxy_functionalization
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 33.3%
- **Labeled Relevant**: SSBR-062
- **Retrieved Results**: SSBR-062, SSBR-116, SSBR-099

### Q006: What bio-based modification and filler are studied in SSBR-026?

- **Category**: sustainable_formulation
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 33.3%
- **Labeled Relevant**: SSBR-026
- **Retrieved Results**: SSBR-026, SSBR-025, SSBR-084

### Q007: What modifier is used for nanosilica in SSBR-043?

- **Category**: filler_modification
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 33.3%
- **Labeled Relevant**: SSBR-043
- **Retrieved Results**: SSBR-043, SSBR-031, SSBR-002

### Q008: Why is SSBR-100 marked as rejected?

- **Category**: evidence_validity
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 33.3%
- **Labeled Relevant**: SSBR-100
- **Retrieved Results**: SSBR-100, SSBR-101, SSBR-104

### Q009: What does the Chigusa Yamada thesis report about functionalized S-SBR with silica?

- **Category**: thesis_functionalized_ssbr
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 33.3%
- **Labeled Relevant**: THESIS-4E18519220FC
- **Retrieved Results**: THESIS-4E18519220FC, THESIS-9F45A8016D26, THESIS-201642CB237B

### Q010: What reactive mixing conditions are reported in the Reuvekamp thesis for silica/TESPT/S-SBR/BR compounds?

- **Category**: thesis_reactive_mixing
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 66.7%
- **Labeled Relevant**: THESIS-201642CB237B
- **Retrieved Results**: THESIS-201642CB237B, THESIS-DCA143CB08BC, THESIS-10598DF05486

### Q011: Which thesis evidence discusses silica-filled tire tread compounds and the balance of wet grip and rolling resistance?

- **Category**: thesis_tire_performance
- **Hit**: ✅ (first relevant rank: 2)
- **Precision@3**: 33.3%
- **Labeled Relevant**: THESIS-FDB583170EF8, THESIS-B2C2C4A1A05A
- **Retrieved Results**: THESIS-9F45A8016D26, THESIS-FDB583170EF8, THESIS-5F2974759C9C

### Q012: What sustainable reinforcing filler is studied with SSBR/BR in the Priyanka Sekar thesis?

- **Category**: thesis_sustainable_filler
- **Hit**: ✅ (first relevant rank: 1)
- **Precision@3**: 33.3%
- **Labeled Relevant**: THESIS-AB1AB6BCDE52
- **Retrieved Results**: THESIS-AB1AB6BCDE52, THESIS-5F2974759C9C, THESIS-201642CB237B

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
