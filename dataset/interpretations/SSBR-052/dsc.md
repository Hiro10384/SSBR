---
sample_id: SSBR-052
test_type: dsc
data_source_level: L3
literature_doi: 10.1016/j.polymer.2014.02.067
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
      - { x: -70, y: -0.35, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -60, y: -0.35, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -50, y: -0.36, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -42, y: -0.38, confidence: 0.60, source: "L3 Tg onset estimation" }
      - { x: -36, y: -0.45, confidence: 0.60, source: "L3 Tg range estimation" }
      - { x: -30, y: -0.52, confidence: 0.65, source: "L3 Tg midpoint based on microstructure" }
      - { x: -24, y: -0.47, confidence: 0.60, source: "L3 Tg range estimation" }
      - { x: -18, y: -0.40, confidence: 0.60, source: "L3 Tg endpoint estimation" }
      - { x: -10, y: -0.37, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: 0, y: -0.37, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: 20, y: -0.37, confidence: 0.55, source: "L3 typical curve estimation" }
    curve_features:
      Tg:
        onset: -42
        midpoint: -30
        endpoint: -18
        unit: °C
        source: L3 estimated based on 48.5 mol% vinyl + 19.4 wt% styrene
      glass_transition_width:
        value: 24
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -30, y: null, reference: "Tg ~-30°C estimated based on microstructure", deviation_percent: 0 }
      overall_quality: acceptable
    metadata:
      point_count: 11
      x_range: [-70, 20]
      y_range: [-0.52, -0.35]
      avg_confidence: 0.58
---
# SSBR-052 DSC Analysis Interpretation


> **v2.0 Version Update**: This document has been updated to v2.0 format; curve data remains to be added.

## Glass Transition

| Indicator | Value | Data Source |
|------|------|----------|
| Tg | ~-30°C | Estimated value |

## Analysis Notes

The referenced literature primarily focuses on synthesis and mechanical property studies, without providing detailed DSC data.

### Thermal Property Estimation

Based on SSBR microstructure parameters:
- 19.4 wt% styrene content (relatively low)
- 48.5 mol% vinyl content (relatively high)
- High vinyl content typically elevates Tg
- Low styrene content reduces Tg
- Overall estimation places Tg at approximately -30°C

### Effect of End-Group Functionalization

Impact of alkoxy silane end groups on thermal properties:
- The quantity of end groups is minimal relative to the polymer backbone
- Limited effect on the overall Tg
- Interfacial interactions may slightly influence relaxation behavior
