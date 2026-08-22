---
sample_id: SSBR-018
interpretation_type: dsc
source_figure: null
source_doi: 10.1021/acs.iecr.8b05738
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg:
    value: -17.4
    range: null
    unit: ℃
    source: Table 1
  tg_pure_polymer:
    value: -17.4
    range: null
    unit: ℃
    source: Table 1
  thermal_source: Table 1
  working_temp_window:
    value: null
    unit: ℃
    source: ''
skill_version: '2.0'
curves:
  dsc_heat_flow:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: Heat flow
      unit: mW/mg
      direction: exo_up
    data_points: []
    curve_features:
      Tg:
        onset: null
        midpoint: -17.4
        endpoint: null
        unit: °C
        source: "Table 1"
        confidence: 0.95
        note: "Tg of α-SSBR pure polymer, DSC curve not provided in the literature"
      glass_transition_width:
        value: null
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - temperature: -17.4
          note: "Tg from Table 1 (L1 data)"
      overall_quality: "acceptable"
      note: "Tg value available (Table 1) but no DSC curve provided for visual estimation"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# DSC Thermal Analysis Interpretation: SSBR-018


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format, curve data to be supplemented.

## 1. Glass Transition

### Numerical Data

| Sample | Tg (℃) | Source |
|--------|--------|--------|
| α-SSBR | -17.4 | Table 1 |
| Original SSBR | -16.5 | Table 1 |
| α,ω-SSBR | -16.5 | Table 1 |
| IC-SSBR | -20.8 | Table 1 |

### Key Findings

1. **Tg Comparison**: The Tg of α-SSBR (-17.4°C) is very close to that of the original SSBR (-16.5°C)
2. **Impact of Functionalization**: The introduction of DPE derivatives has minimal effect on Tg
3. **Special Case**: IC-SSBR exhibits the lowest Tg (-20.8°C), which may be related to functional groups along the chain altering molecular chain mobility

### Analytical Conclusion

Chain-end amino functionalization of α-SSBR has almost no effect on the glass transition temperature, indicating that:
- The operating temperature range of the material remains largely unchanged
- Functionalization does not compromise low-temperature performance
- Suitable for applications such as tire treads that require a wide operating temperature range

---

## 2. High-Elasticity Operating Temperature Window

Estimated based on Tg data:

- **Lower limit**: -17.4 + 10 ≈ **-7°C**
- **Upper limit**: Depends on thermal stability and crosslink network
- **Recommended operating temperature**: Above -7°C

---

## References

- **DOI**: 10.1021/acs.iecr.8b05738
- **Figure/Table Reference**: Table 1
