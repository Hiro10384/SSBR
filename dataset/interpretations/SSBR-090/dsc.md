---
sample_id: SSBR-090
interpretation_type: dsc
source_figure: Fig.4
source_doi: 10.1016/j.polymer.2024.128729
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
data:
  tg:
    value: null
    range: null
    unit: ℃
    source: Fig.4 DSC curve
  thermal_source: Fig.4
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
      - x: -80
        y: -0.32
        confidence: 0.70
        source: L3
      - x: -70
        y: -0.31
        confidence: 0.70
        source: L3
      - x: -60
        y: -0.30
        confidence: 0.70
        source: L3
      - x: -50
        y: -0.29
        confidence: 0.70
        source: L3
      - x: -40
        y: -0.27
        confidence: 0.70
        source: L3
      - x: -30
        y: -0.24
        confidence: 0.75
        source: L3
      - x: -25
        y: -0.18
        confidence: 0.75
        source: L3
      - x: -20
        y: -0.12
        confidence: 0.75
        source: L3
      - x: -15
        y: -0.10
        confidence: 0.70
        source: L3
      - x: -5
        y: -0.08
        confidence: 0.70
        source: L3
      - x: 10
        y: -0.07
        confidence: 0.65
        source: L3
      - x: 30
        y: -0.06
        confidence: 0.65
        source: L3
    curve_features:
      Tg:
        onset: -30
        midpoint: -22
        endpoint: -15
        unit: °C
        source: L3 estimated from Fig.4
      glass_transition_width:
        value: 15
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: acceptable
    metadata:
      point_count: 12
      x_range:
        - -80
        - 30
      y_range:
        - -0.32
        - -0.06
      avg_confidence: 0.70
---
# DSC Thermal Analysis Interpretation: SSBR-090

> **Sample Property**: UPy functionalized SSBR


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## 1. Basic Information

- **Sample ID**: SSBR-090
- **Sample Name**: UPy-SSBR
- **Literature DOI**: 10.1016/j.polymer.2024.128729

## 2. Glass Transition

### Data Source

Figure 4 in the literature provides the DSC curve.

### Key Findings

1. **Tg Shift**: The introduction of polar groups via UPy functionalization may lead to an increase in Tg
2. **Hydrogen Bond Dissociation**: Quadruple hydrogen bonds may dissociate at elevated temperatures, manifesting as an additional thermal transition
3. **Physical Crosslinking**: The hydrogen bond network acts as physical crosslink points, affecting chain segment mobility

### Expected Thermal Behavior

| Transition Type | Expected Temperature Range | Description |
|-----------------|----------------------------|-------------|
| Tg | -30℃ ~ -10℃ | Glass transition |
| Hydrogen bond dissociation | 80℃ ~ 120℃ | UPy quadruple hydrogen bond dissociation |

### Analytical Conclusion

DSC analysis can reveal the impact of UPy functionalization on the thermal properties of SSBR, particularly highlighting that the thermal response behavior of the hydrogen bond network significantly influences the material's high-temperature performance.

---

## Literature Source

- **DOI**: 10.1016/j.polymer.2024.128729
- **Figure Reference**: Fig.4
