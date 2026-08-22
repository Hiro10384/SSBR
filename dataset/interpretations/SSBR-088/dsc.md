---
sample_id: SSBR-088
interpretation_type: dsc
source_figure: Fig.12
source_doi: 10.1016/j.polymer.2023.126082
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
data:
  tg:
    value: null
    range: null
    unit: ℃
    source: Fig.12 DSC curve
  thermal_source: Fig.12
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
        y: -0.35
        confidence: 0.70
        source: L3
      - x: -70
        y: -0.34
        confidence: 0.70
        source: L3
      - x: -60
        y: -0.33
        confidence: 0.70
        source: L3
      - x: -50
        y: -0.32
        confidence: 0.70
        source: L3
      - x: -40
        y: -0.30
        confidence: 0.70
        source: L3
      - x: -35
        y: -0.28
        confidence: 0.75
        source: L3
      - x: -30
        y: -0.22
        confidence: 0.75
        source: L3
      - x: -25
        y: -0.15
        confidence: 0.75
        source: L3
      - x: -20
        y: -0.12
        confidence: 0.70
        source: L3
      - x: -10
        y: -0.10
        confidence: 0.70
        source: L3
      - x: 0
        y: -0.09
        confidence: 0.70
        source: L3
      - x: 20
        y: -0.08
        confidence: 0.65
        source: L3
    curve_features:
      Tg:
        onset: -35
        midpoint: -28
        endpoint: -22
        unit: °C
        source: L3 estimated from Fig.12
      glass_transition_width:
        value: 13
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
        - 20
      y_range:
        - -0.35
        - -0.08
      avg_confidence: 0.70
---
# DSC Thermal Analysis Interpretation: SSBR-088

> **Sample Property**: Epoxidized SSBR (ESSBR), 8% epoxidation degree


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-088
- **Sample Name**: Epoxidized SSBR/EBR nanocomposite
- **Epoxidation Degree**: 8%
- **Literature DOI**: 10.1016/j.polymer.2023.126082

## 2. Glass Transition

### Data Source

Figure 12 in the literature provides the DSC curve.

### Key Findings

1. **Tg Variation**: Epoxidation modification affects Tg
2. **Increased Polarity**: The introduction of epoxy groups increases chain polarity, which may cause a slight increase in Tg
3. **Blending Effect**: The ESSBR/EBR blend system may exhibit a single or dual Tg

### Expected Trends

| Sample | Expected Tg Range | Description |
|--------|-------------------|-------------|
| Unepoxidized SSBR | -35℃ ~ -25℃ | Baseline value |
| ESSBR (8%) | -30℃ ~ -20℃ | Epoxy groups slightly elevate Tg |
| Nanocomposite | Higher | Fillers restrict segmental motion |

### Analytical Conclusion

The polar epoxy groups introduced by epoxidation modification restrict segmental motion, leading to a slight increase in Tg. In silica-filled composites, this effect becomes more pronounced.

---

## Literature Source

- **DOI**: 10.1016/j.polymer.2023.126082
- **Figure Reference**: Fig.12
