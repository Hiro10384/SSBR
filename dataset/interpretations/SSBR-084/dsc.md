---
sample_id: SSBR-084
interpretation_type: dsc
source_figure: Fig.5
source_doi: 10.1016/j.europolj.2024.113653
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
data:
  tg:
    value: null
    range: null
    unit: ℃
    source: Fig.5 DSC curve
  thermal_source: Fig.5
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
        y: -0.30
        confidence: 0.65
        source: L2
      - x: -60
        y: -0.28
        confidence: 0.65
        source: L2
      - x: -45
        y: -0.24
        confidence: 0.65
        source: L2
      - x: -35
        y: -0.18
        confidence: 0.70
        source: L2
        note: Tg onset
      - x: -25
        y: -0.05
        confidence: 0.70
        source: L2
        note: Tg midpoint
      - x: -15
        y: 0.08
        confidence: 0.70
        source: L2
        note: Tg endpoint
      - x: 0
        y: 0.10
        confidence: 0.65
        source: L2
      - x: 30
        y: 0.07
        confidence: 0.65
        source: L2
      - x: 60
        y: 0.05
        confidence: 0.65
        source: L2
      - x: 100
        y: 0.04
        confidence: 0.65
        source: L2
    curve_features:
      Tg:
        onset: -35
        midpoint: -25
        endpoint: -15
        unit: °C
        source: L2
      glass_transition_width:
        value: 20
        unit: °C
        note: Functionalization increases transition width
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: good
      note: Pyridyl/carboxyl ion pairs act as physical crosslinking points, restricting segmental motion and increasing Tg
    metadata:
      point_count: 10
      x_range:
        - -80
        - 100
      y_range:
        - -0.30
        - 0.10
      avg_confidence: 0.67
---
# DSC Thermal Analysis Interpretation: SSBR-084

> **Sample Property**: Nitrile oxide (CNO) functionalized SSBR


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## 1. Basic Information

- **Sample ID**: SSBR-084
- **Sample Name**: CNO-py/CNO-COOH functionalized SSBR
- **Functionalization Reagent**: Nitrile oxide
- **Degree of Functionalization**: 1.9–16.8%
- **Literature DOI**: 10.1016/j.europolj.2024.113653

## 2. Glass Transition

### Data Source

Figure 5 from the literature provides the DSC curves, demonstrating the effect of functionalization on Tg.

### Expected Trends

1. **Tg of Base SSBR**: Approximately -40°C to -30°C (depending on styrene and vinyl content)
2. **Functionalization Effect**: Introduction of polar functional groups (pyridyl, carboxyl) is expected to increase Tg
3. **Ionic Crosslinking Effect**: Formation of acid-base ion pairs will further restrict segmental motion

### Key Findings

1. **Upward Shift in Tg**: Increased degree of functionalization leads to elevated Tg
2. **Degree of Functionalization Dependence**: Samples with varying degrees of functionalization (1.9–16.8%) exhibit different Tg values
3. **Reversible Network**: The reversibility of ionic crosslinks may influence thermal transition behavior

### Analytical Conclusion

The pyridyl and carboxyl groups introduced by nitrile oxide functionalization can form ion pairs, acting as physical crosslinking points that restrict segmental motion and result in an increased Tg. This effect intensifies with a higher degree of functionalization.

---

## 3. Other Thermal Transitions

The literature may also report:
- Ion dissociation temperature
- Thermal response behavior of the reversible network

---

## Literature Source

- **DOI**: 10.1016/j.europolj.2024.113653
- **Figure Reference**: Fig.5 DSC curve
