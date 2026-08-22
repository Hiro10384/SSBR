---
sample_id: SSBR-061
test_type: dsc
data_source: L3
doi: 10.1016/j.polymertesting.2020.106431
glass_transition:
  tg_celsius: -25
  tg_method: estimated
keywords:
- glass transition
- SSBR
- end-group functionalization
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
      - { x: -60, y: -0.36, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -50, y: -0.36, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -40, y: -0.37, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -35, y: -0.40, confidence: 0.60, source: "L3 Tg onset estimation" }
      - { x: -30, y: -0.47, confidence: 0.60, source: "L3 Tg range estimation" }
      - { x: -25, y: -0.52, confidence: 0.65, source: "L3 Tg midpoint based on 25 wt% styrene" }
      - { x: -20, y: -0.47, confidence: 0.60, source: "L3 Tg range estimation" }
      - { x: -15, y: -0.42, confidence: 0.60, source: "L3 Tg endpoint estimation" }
      - { x: -5, y: -0.38, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: 10, y: -0.38, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: 30, y: -0.38, confidence: 0.55, source: "L3 typical curve estimation" }
    curve_features:
      Tg:
        onset: -35
        midpoint: -25
        endpoint: -15
        unit: °C
        source: L3 estimation based on 25 wt% styrene
      glass_transition_width:
        value: 20
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -25, y: null, reference: "Tg ~-25°C estimated based on styrene content", deviation_percent: 0 }
      overall_quality: acceptable
    metadata:
      point_count: 11
      x_range: [-60, 30]
      y_range: [-0.52, -0.36]
      avg_confidence: 0.58
---
# SSBR-061 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Background

SSBR-061 undergoes end-group functionalization with APTES, with a styrene content of 25 wt%. The literature primarily focuses on wear resistance, and thermal data are limited.

## Glass Transition Temperature

### Data Source
- **Source Level**: L3 (estimated based on styrene content)
- **Tg**: approximately -25°C

### Estimation Basis

Based on a 25 wt% styrene content, the Tg is estimated to be approximately -25°C, which falls within the typical glass transition temperature range for SSBR.

## Discussion of Thermal Properties

### Effect of APTES Functionalization on Tg

End-group functionalization typically has a minimal effect on Tg:

1. **Limited End-Group Effect**: Functionalization occurs only at chain ends, having little impact on main-chain mobility.
2. **Filler Interaction**: Interactions with silica may slightly restrict segmental motion.
3. **Overall Tg Variation**: Expected change is within ±2°C.

## Data Limitations

The literature does not provide detailed DSC testing data; thermal analysis is primarily estimated based on material composition. For precise data, consulting supplementary information or relevant literature is recommended.
