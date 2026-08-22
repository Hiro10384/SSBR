---
sample_id: SSBR-030
interpretation_type: dsc
source_figure: Table 6, Fig. 11
source_doi: 10.1039/c4ra09492a
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg:
    value: -23.9
    unit: ℃
    source: Table 6 (DSC)
  tg_pure_polymer:
    value: -24.4
    unit: ℃
    source: Table 6
  heat_capacity:
    value: 0.29
    unit: J/(g·K)
    source: Table 7
  thermal_source: DSC measurement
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
    data_points:
      - { x: -60, y: -0.42, confidence: 0.60, source: L3 }
      - { x: -50, y: -0.41, confidence: 0.60, source: L3 }
      - { x: -40, y: -0.40, confidence: 0.60, source: L3 }
      - { x: -32, y: -0.38, confidence: 0.65, source: L3 }
      - { x: -28, y: -0.32, confidence: 0.70, source: L3 }
      - { x: -25, y: -0.25, confidence: 0.75, source: L3 }
      - { x: -23.9, y: -0.20, confidence: 0.95, source: L1 }
      - { x: -22, y: -0.15, confidence: 0.75, source: L3 }
      - { x: -18, y: -0.08, confidence: 0.70, source: L3 }
      - { x: -10, y: -0.04, confidence: 0.60, source: L3 }
      - { x: 0, y: -0.02, confidence: 0.60, source: L3 }
      - { x: 20, y: 0.00, confidence: 0.60, source: L3 }
    curve_features:
      Tg:
        onset: -28
        midpoint: -23.9
        endpoint: -18
        unit: °C
        source: Table 6 + L3 estimation
      glass_transition_width:
        value: 10
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -23.9, y: -0.20, reference: "Table 6 Tg midpoint", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 12
      x_range: [-60, 20]
      y_range: [-0.42, 0.00]
      avg_confidence: 0.67
---
# SSBR-030 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## 1. Glass Transition

### Numerical Data

| Sample State | Tg (℃) | Source |
|--------------|--------|--------|
| Pure F-SSBR (M3) | -24.4 | Table 6 |
| Composite | -23.9 | Table 6 |
| ΔTg (Filler Effect) | +0.5 | Calculated |

### Measurement Conditions

- **Heating Rate**: 10 ℃/min
- **Atmosphere**: N₂
- **Temperature Range**: -100℃ to 50℃

### Key Findings

1. **Slight Increase in Tg**: The composite Tg is 0.5℃ higher than that of the pure polymer.
2. **Significant Increase in Heat Capacity**: ΔCp increased from 0.23 (M0) to 0.29 J/(g·K).
3. **Physical Significance**: A higher heat capacity indicates that more polymer chain segments participate in the glass transition.

### Comparison with DMA Results

| Measurement Method | Tg (℃) | Notes |
|--------------------|--------|-------|
| DSC | -23.9 | Heat capacity change |
| DMA | 0.1 | tan δ peak |
| Difference | ~24℃ | Frequency effect |

The difference in Tg measured by DSC and DMA is normal, primarily due to the frequency effect caused by the DMA measurement frequency (10 Hz).

### Analytical Conclusion

3-MPA functionalization significantly improved filler dispersion, resulting in:
- Reduced "occluded rubber" trapped within filler agglomerates
- More polymer chain segments available to participate in the glass transition
- An increase in heat capacity reflecting an increase in the degrees of freedom of molecular motion
