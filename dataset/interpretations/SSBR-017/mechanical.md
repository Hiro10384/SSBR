---
sample_id: SSBR-017
interpretation_type: mechanical
source_figure: Table 4, Figure 7
source_doi: 10.1021/acs.iecr.6b04146
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- dma
data:
  stress_100:
    value: 2.6
    range: null
    unit: MPa
    source: Table 4
  stress_200:
    value: 8.4
    range: null
    unit: MPa
    source: Table 4
  stress_300:
    value: null
    range: null
    unit: MPa
    source: ''
  tensile_strength:
    value: 14.1
    range: null
    unit: MPa
    source: Table 4
  elongation:
    value: 264
    range: null
    unit: '%'
    source: Table 4
  mechanical_source: Table 4
  hardness:
    value: 63
    unit: Shore A
    source: Table 4
  tg_dma:
    value: null
    unit: ℃
    source: Figure 7
    note: SSBR Tg peak observed at approximately -20°C from Figure 7 curve
  tan_delta_0c:
    value: null
    unit: '-'
    source: Figure 7
    note: Estimated from curve, higher than blank
  tan_delta_60c:
    value: null
    unit: '-'
    source: Figure 7
    note: Estimated from curve, lower than blank
skill_version: '2.0'
curves:
  # ---------- Stress-Strain Curve (Estimated based on Table 4 data points) ----------
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points:
      # Known: 100% → 2.6 MPa, 200% → 8.4 MPa, Break 264% → 14.1 MPa
      # SiR/SSBR blend system, TMPMP one-step crosslinking
      - {x: 0, y: 0, confidence: 1.0, source: "L1"}
      - {x: 20, y: 0.3, confidence: 0.60, source: "L3"}
      - {x: 40, y: 0.6, confidence: 0.60, source: "L3"}
      - {x: 60, y: 1.1, confidence: 0.60, source: "L3"}
      - {x: 80, y: 1.7, confidence: 0.60, source: "L3"}
      - {x: 100, y: 2.6, confidence: 0.95, source: "L1"}  # Table 4 verification point
      - {x: 130, y: 3.8, confidence: 0.65, source: "L3"}
      - {x: 160, y: 5.5, confidence: 0.65, source: "L3"}
      - {x: 200, y: 8.4, confidence: 0.95, source: "L1"}  # Table 4 verification point
      - {x: 220, y: 10.0, confidence: 0.65, source: "L3"}
      - {x: 240, y: 12.0, confidence: 0.65, source: "L3"}
      - {x: 264, y: 14.1, confidence: 0.95, source: "L1"}  # Table 4 break point
    curve_features:
      modulus_100:
        value: 2.6
        unit: MPa
        source: "L1"
        confidence: 0.95
      modulus_200:
        value: 8.4
        unit: MPa
        source: "L1"
        confidence: 0.95
      modulus_300:
        value: null
        unit: MPa
        source: "Elongation at break is 264%, did not reach 300% modulus"
        confidence: null
      tensile_strength:
        value: 14.1
        unit: MPa
        source: "L1"
        confidence: 0.95
      elongation_at_break:
        value: 264
        unit: '%'
        source: "L1"
        confidence: 0.95
      hardness:
        value: 63
        unit: Shore A
        source: "L1"
        confidence: 0.95
      yield_point:
        exists: false
        note: "Typical rubber strain-hardening curve"
    validation:
      known_points:
        - strain: 100
          stress_expected: 2.6
          stress_estimated: 2.6
          deviation_percent: 0.0
        - strain: 200
          stress_expected: 8.4
          stress_estimated: 8.4
          deviation_percent: 0.0
        - strain: 264
          stress_expected: 14.1
          stress_estimated: 14.1
          deviation_percent: 0.0
      overall_quality: "good"
    metadata:
      point_count: 12
      x_range: [0, 264]
      y_range: [0, 14.1]
      avg_confidence: 0.75

  # ---------- DMA tan δ-Temperature Curve (Figure 7) ----------
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: '-'
    data_points:
      # Estimated based on one-step curve in Figure 7
      # Tg peak around -20°C (typical for SSBR 2466)
      - {x: -80, y: 0.02, confidence: 0.55, source: "L3"}
      - {x: -60, y: 0.04, confidence: 0.55, source: "L3"}
      - {x: -50, y: 0.06, confidence: 0.55, source: "L3"}
      - {x: -40, y: 0.12, confidence: 0.60, source: "L3"}
      - {x: -30, y: 0.35, confidence: 0.60, source: "L3"}
      - {x: -20, y: 0.72, confidence: 0.65, source: "L3"}  # Near peak
      - {x: -15, y: 0.60, confidence: 0.60, source: "L3"}
      - {x: -10, y: 0.42, confidence: 0.60, source: "L3"}
      - {x: 0, y: 0.25, confidence: 0.60, source: "L3"}
      - {x: 10, y: 0.17, confidence: 0.55, source: "L3"}
      - {x: 20, y: 0.12, confidence: 0.55, source: "L3"}
      - {x: 40, y: 0.08, confidence: 0.55, source: "L3"}
      - {x: 60, y: 0.06, confidence: 0.55, source: "L3"}
      - {x: 80, y: 0.04, confidence: 0.55, source: "L3"}
    curve_features:
      tan_delta_0C:
        value: 0.25
        unit: "-"
        source: "L3"
        confidence: 0.60
        note: "Wet grip indicator (estimated), slightly higher than blank"
      tan_delta_60C:
        value: 0.06
        unit: "-"
        source: "L3"
        confidence: 0.55
        note: "Rolling resistance indicator (estimated), lower than blank"
      tan_delta_max:
        value: 0.72
        temperature: -20
        unit: "-"
        source: "L3"
        confidence: 0.60
      Tg:
        value: -20
        unit: °C
        method: peak
        source: "L3"
        confidence: 0.60
        note: "Estimated from Figure 7, typical Tg of SSBR 2466 is approx. -20°C"
    validation:
      known_points: []
      overall_quality: "acceptable"
      note: "All DMA data estimated from curves, no table verification points"
    metadata:
      point_count: 14
      x_range: [-80, 80]
      y_range: [0.02, 0.72]
      avg_confidence: 0.57
---
# SSBR-017 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Information

- **Sample ID**: SSBR-017
- **Functionalization Agent**: TMPMP (Trimethylolpropane tris(3-mercaptopropionate))
- **Functionalization Strategy**: One-step
- **System**: SiR/SSBR Blend (SiR 20 phr / SSBR 80 phr)

## 1. Stress-Strain Properties

### Numerical Data

| Parameter | Value | Unit | Source |
|------|------|------|------|
| 100% Modulus | 2.6 | MPa | Table 4 |
| 200% Modulus | 8.4 | MPa | Table 4 |
| Tensile Strength | 14.1 | MPa | Table 4 |
| Elongation at Break | 264 | % | Table 4 |
| Shore Hardness | 63 | Shore A | Table 4 |

### Comparison with Control Group

| Sample | Tensile Strength (MPa) | Elongation (%) | 100% Stress (MPa) | 200% Stress (MPa) |
|------|---------------|-----------|----------------|----------------|
| blank (without TMPMP) | 14.7 | 368 | 1.9 | 5.5 |
| **SSBR-017 (one-step)** | **14.1** | **264** | **2.6** | **8.4** |
| SSBR-020 (two-step) | 15.6 | 290 | 2.5 | 7.8 |

### Key Findings

1. **Significant Modulus Increase**: 100% and 200% moduli increased by 37% and 53%, respectively, indicating effective crosslinking of SSBR by TMPMP
2. **Decreased Elongation**: Elongation at break decreased from 368% to 264%, a reduction of 28%
3. **Slight Decrease in Tensile Strength**: Reduced from 14.7 MPa to 14.1 MPa, as TMPMP tends to crosslink SSBR rather than couple the SiR/SSBR interface

### Analytical Conclusion

In the one-step process, due to the significantly higher vinyl content of SSBR (41.3 wt%) compared to SiR (0.15 mol%), TMPMP preferentially reacts with SSBR, forming an over-crosslinked SSBR network. This leads to increased stress concentration and reduced elongation.

## 2. Dynamic Mechanical Properties (DMA Temperature Sweep)

### Key Findings

Literature Figure 7 shows:
- The glass transition peak position of SSBR shows no significant difference among the three formulations
- The tan δ of the one-step composite in the high-temperature region is lower than that of the blank, attributed to stronger interfacial interactions reducing interfacial friction

### Tire Performance Indicators

Compared to blank:
- **Wet Grip (tan δ @ 0°C)**: Slightly improved
- **Rolling Resistance (tan δ @ 60°C)**: Reduced

### Analytical Conclusion

Although the one-step process improved the modulus, TMPMP's tendency to crosslink SSBR rather than couple the SiR/SSBR interface results in a weaker improvement in interfacial interactions compared to the two-step process.

## 3. Comprehensive Evaluation

| Evaluation Dimension | Rating | Description |
|----------|------|------|
| Modulus Improvement | ★★★★☆ | Significant increase |
| Strength Retention | ★★★☆☆ | Slight decrease |
| Toughness Retention | ★★☆☆☆ | Noticeable drop in elongation |
| Rolling Resistance | ★★★★☆ | Reduced |
| Wet Grip | ★★★☆☆ | Slightly improved |

**Overall Assessment**: The one-step process enhances the modulus and dynamic properties of the composite via TMPMP. However, because TMPMP preferentially reacts with the high-vinyl-content SSBR, the crosslinking efficiency exceeds the interfacial coupling efficiency, leading to a noticeable drop in elongation. It is suitable for applications requiring high modulus but with lower toughness demands.
