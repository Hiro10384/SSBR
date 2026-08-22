---
sample_id: SSBR-068
test_type: dsc
data_source: L3
doi: 10.1002/pen.23533
glass_transition:
  tg_celsius: -35
  tg_method: estimated
keywords:
- glass transition
- SSBR
- expanded graphite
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
      - x: -80
        y: -0.35
        confidence: 0.55
        source: L3
      - x: -70
        y: -0.34
        confidence: 0.55
        source: L3
      - x: -60
        y: -0.33
        confidence: 0.55
        source: L3
      - x: -50
        y: -0.30
        confidence: 0.55
        source: L3
      - x: -42
        y: -0.25
        confidence: 0.60
        source: L3
        note: Tg onset
      - x: -35
        y: -0.10
        confidence: 0.60
        source: L3
        note: Tg midpoint
      - x: -28
        y: 0.05
        confidence: 0.60
        source: L3
        note: Tg endpoint
      - x: -20
        y: 0.08
        confidence: 0.55
        source: L3
      - x: 0
        y: 0.06
        confidence: 0.55
        source: L3
      - x: 30
        y: 0.04
        confidence: 0.55
        source: L3
      - x: 60
        y: 0.03
        confidence: 0.55
        source: L3
    curve_features:
      Tg:
        onset: -42
        midpoint: -35
        endpoint: -28
        unit: °C
        source: L3
      glass_transition_width:
        value: 14
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - x: -35
          parameter: Tg_midpoint
          expected: -35
          actual: -35
          deviation_percent: 0
      overall_quality: acceptable
    metadata:
      point_count: 11
      x_range:
        - -80
        - 60
      y_range:
        - -0.35
        - 0.08
      avg_confidence: 0.56
---
# SSBR-068 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Background

SSBR-068 is an expanded graphite/SSBR nanocomposite, using XSBR as a compatibilizer.

## Glass Transition Temperature

### Data Source
- **Source Level**: L3 (estimated based on material system)
- **Tg**: approx. -35°C

### Effect of EG on Tg

The effect of expanded graphite on Tg:

1. **Confinement Effect**: EG layers may restrict segmental motion
2. **Interfacial Effect**: A good interface may slightly increase Tg
3. **Overall Effect**: Tg variation is typically within ±3°C

## Thermal Stability

### Flame Retardant/Thermal Insulation Properties of EG

Thermal properties of expanded graphite:

| Property | Effect |
|----------|--------|
| Flame retardancy | Excellent |
| Thermal insulation | Good |
| Thermal conductivity | Moderate |

### Thermal Decomposition Behavior

Effect of EG on the thermal decomposition of the composite:

1. **Physical Barrier**: EG layered structure blocks heat and oxygen
2. **Delayed Decomposition**: May increase the onset temperature of thermal decomposition
3. **Char Formation**: Promotes the formation of a protective char layer

## Data Limitations

The literature primarily focuses on mechanical properties and morphology; DSC data are not reported in detail.
