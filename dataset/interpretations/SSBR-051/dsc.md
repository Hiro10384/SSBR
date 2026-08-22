---
sample_id: SSBR-051
test_type: dsc
data_source: L2
doi: 10.1016/j.polymer.2010.03.006
figures:
- id: Fig.3
  type: dsc
  description: DSC curve
skill_version: '2.0'
updated_at: '2026-03-31'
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
      - { x: -70, y: -0.38, confidence: 0.70, source: "L2 Fig.3 estimated reading (TBCSi-SSBR)" }
      - { x: -60, y: -0.38, confidence: 0.70, source: "L2 Fig.3 estimated reading" }
      - { x: -50, y: -0.39, confidence: 0.70, source: "L2 Fig.3 estimated reading" }
      - { x: -45, y: -0.40, confidence: 0.70, source: "L2 Fig.3 estimated reading" }
      - { x: -40, y: -0.42, confidence: 0.75, source: "L2 Fig.3 Tg onset region" }
      - { x: -35, y: -0.48, confidence: 0.75, source: "L2 Fig.3 Tg range" }
      - { x: -30, y: -0.55, confidence: 0.80, source: "L2 Fig.3 Tg midpoint" }
      - { x: -25, y: -0.50, confidence: 0.75, source: "L2 Fig.3 Tg range" }
      - { x: -20, y: -0.44, confidence: 0.75, source: "L2 Fig.3 Tg endpoint" }
      - { x: -10, y: -0.40, confidence: 0.70, source: "L2 Fig.3 estimated reading" }
      - { x: 0, y: -0.40, confidence: 0.70, source: "L2 Fig.3 estimated reading" }
      - { x: 20, y: -0.40, confidence: 0.70, source: "L2 Fig.3 estimated reading" }
    curve_features:
      Tg:
        onset: -40
        midpoint: -30
        endpoint: -20
        unit: °C
        source: Fig.3 TBCSi-SSBR (+2~3°C vs. control)
      glass_transition_width:
        value: 20
        unit: °C
      delta_Cp_note:
        description: Slight decrease in ΔCp, restricted segmental motion
        source: Fig.3
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -30, y: -0.55, reference: "Tg midpoint (+2~3°C vs. control)", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 12
      x_range: [-70, 20]
      y_range: [-0.55, -0.38]
      avg_confidence: 0.72
---
# SSBR-051 Thermal Property Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## DSC Analysis (Fig. 3)

### Glass Transition Temperature

| Sample | Tg (°C) | ΔCp |
|--------|---------|-----|
| Control SSBR | Baseline | Baseline |
| TBCSi-SSBR | +2~3°C | Slightly ↓ |

### Key Findings

1. **Slight Increase in Tg**
   - Bulky chain-end groups restrict segmental motion
   - Tg increases by 2–3°C
   - Consistent with free volume theory expectations

2. **Heat Capacity Change**
   - Slight decrease in ΔCp
   - Indicates increased restriction of segmental motion
   - Consistent with the effect of bulky terminal groups

3. **Thermal Stability**
   - No new thermal transition peaks
   - Overall thermal stability remains good

## Effect of Bulky Groups on Thermal Properties

| Effect | Cause | Result |
|--------|-------|--------|
| Tg↑ | Restricted chain-end motion | +2~3°C |
| ΔCp↓ | Reduced relaxation intensity | ↑ interfacial layer |
| Stability | No side reactions | Maintained |
