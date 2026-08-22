---
sample_id: SSBR-048
test_type: dsc
data_source_level: L3
literature_doi: 10.1002/app.40348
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
      - { x: -60, y: -0.35, confidence: 0.50, source: "L3 typical curve estimation" }
      - { x: -50, y: -0.35, confidence: 0.50, source: "L3 typical curve estimation" }
      - { x: -40, y: -0.36, confidence: 0.50, source: "L3 typical curve estimation" }
      - { x: -32, y: -0.38, confidence: 0.55, source: "L3 Tg onset estimation" }
      - { x: -28, y: -0.45, confidence: 0.55, source: "L3 Tg range estimation" }
      - { x: -25, y: -0.52, confidence: 0.60, source: "L3 Tg midpoint based on vinyl content" }
      - { x: -22, y: -0.48, confidence: 0.55, source: "L3 Tg range estimation" }
      - { x: -18, y: -0.42, confidence: 0.55, source: "L3 Tg endpoint estimation" }
      - { x: -10, y: -0.40, confidence: 0.50, source: "L3 typical curve estimation" }
      - { x: 0, y: -0.40, confidence: 0.50, source: "L3 typical curve estimation" }
      - { x: 20, y: -0.40, confidence: 0.50, source: "L3 typical curve estimation" }
    curve_features:
      Tg:
        onset: -32
        midpoint: -25
        endpoint: -18
        unit: °C
        source: L3 estimated based on 34.7 mol% vinyl + 29.5 wt% styrene
      glass_transition_width:
        value: 14
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -25, y: null, reference: "Tg ~-25°C estimated based on microstructure", deviation_percent: 0 }
      overall_quality: acceptable
    metadata:
      point_count: 11
      x_range: [-60, 20]
      y_range: [-0.52, -0.35]
      avg_confidence: 0.53
---
# SSBR-048 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Glass Transition

| Indicator | Value | Data Source |
|------|------|----------|
| Tg | ~-25°C | Estimated value (based on vinyl content) |

## Analysis Notes

The literature primarily focuses on dynamic performance and dispersion studies, without providing detailed DSC or DMA temperature sweep data.

### Thermal Properties Description

Estimation based on SSBR microstructure parameters:
- 34.7 mol% vinyl content provides a moderate Tg
- 29.5 wt% styrene content slightly increases Tg
- Comprehensive estimation yields a Tg of approximately -25°C

### Impact of Star-Shaped Structure

Effects of the star-shaped structure on thermal properties:
- Motion of the star arms may affect relaxation behavior
- High molecular weight (351,000) may slightly influence Tg
- Hydrogen bonding of amino functional groups may increase Tg
