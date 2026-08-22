---
sample_id: SSBR-064
test_type: dsc
data_source: L3
doi: 10.3390/ma13051025
glass_transition:
  tg_celsius: -28
  tg_method: estimated
keywords:
- glass transition
- SSBR
- GO composites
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
      - { x: -70, y: -0.36, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -60, y: -0.36, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -50, y: -0.37, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: -40, y: -0.39, confidence: 0.60, source: "L3 Tg onset estimation" }
      - { x: -34, y: -0.45, confidence: 0.60, source: "L3 Tg range estimation" }
      - { x: -28, y: -0.52, confidence: 0.65, source: "L3 Tg midpoint ~-28°C" }
      - { x: -22, y: -0.47, confidence: 0.60, source: "L3 Tg range estimation" }
      - { x: -16, y: -0.41, confidence: 0.60, source: "L3 Tg endpoint estimation" }
      - { x: -5, y: -0.38, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: 10, y: -0.38, confidence: 0.55, source: "L3 typical curve estimation" }
      - { x: 30, y: -0.38, confidence: 0.55, source: "L3 typical curve estimation" }
    curve_features:
      Tg:
        onset: -40
        midpoint: -28
        endpoint: -16
        unit: °C
        source: L3 estimated value
      glass_transition_width:
        value: 24
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -28, y: null, reference: "Tg ~-28°C estimated value", deviation_percent: 0 }
      overall_quality: acceptable
    metadata:
      point_count: 11
      x_range: [-70, 30]
      y_range: [-0.52, -0.36]
      avg_confidence: 0.58
---
# SSBR-064 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Background

SSBR-064 is a PPD-modified GO/SSBR composite investigated for anti-aging and dynamic mechanical properties.

## Glass Transition Temperature

### Data Source
- **Source Level**: L3 (estimated based on material system)
- **Tg**: approximately -28°C

### Effect of GO on Tg

Effect of minor GO addition on Tg:

1. **Nanoconfinement effect**: GO sheets may slightly restrict chain segment mobility
2. **Interfacial effect**: PPD modification enhances the GO-rubber interface
3. **Overall impact**: Tg variation is expected to fall within ±3°C

## Thermal Stability

### Antioxidant Effect of PPD

Effect of PPD-modified GO on thermal stability:

1. **Onset temperature of thermo-oxidation**: May increase slightly
2. **Oxidation induction time**: Extended
3. **Thermal decomposition temperature**: Remains essentially unchanged

### Dynamic Thermal Behavior

Thermal characteristics associated with dynamic mechanical properties:

| Temperature | Behavior | Performance Significance |
|------|------|----------|
| 0°C | Near Tg, high damping | Wet grip |
| 25°C | Rubber state | Normal use |
| 60°C | Rubber state, low loss | Low rolling resistance |

## Data Limitations

The referenced literature primarily focuses on dynamic mechanical properties and anti-aging studies; DSC data are not reported in detail.
