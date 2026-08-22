---
sample_id: SSBR-071
test_type: dsc
data_source: L3
doi: 10.5254/rct.16.84812
glass_transition:
  tg_celsius: -28
  tg_method: estimated
keywords:
- glass transition
- SSBR
- silica-filled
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
        y: -0.30
        confidence: 0.55
        source: L3
      - x: -65
        y: -0.28
        confidence: 0.55
        source: L3
      - x: -50
        y: -0.26
        confidence: 0.55
        source: L3
      - x: -38
        y: -0.20
        confidence: 0.60
        source: L3
        note: Tg onset
      - x: -28
        y: -0.05
        confidence: 0.60
        source: L3
        note: Tg midpoint
      - x: -20
        y: 0.08
        confidence: 0.60
        source: L3
        note: Tg endpoint
      - x: -10
        y: 0.10
        confidence: 0.55
        source: L3
      - x: 10
        y: 0.08
        confidence: 0.55
        source: L3
      - x: 40
        y: 0.05
        confidence: 0.55
        source: L3
      - x: 70
        y: 0.04
        confidence: 0.55
        source: L3
    curve_features:
      Tg:
        onset: -38
        midpoint: -28
        endpoint: -20
        unit: °C
        source: L3
      glass_transition_width:
        value: 18
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - x: -28
          parameter: Tg_midpoint
          expected: -28
          actual: -28
          deviation_percent: 0
      overall_quality: acceptable
    metadata:
      point_count: 10
      x_range:
        - -80
        - 70
      y_range:
        - -0.30
        - 0.10
      avg_confidence: 0.57
---
# SSBR-071 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format, with curve data to be supplemented.

## Sample Background

SSBR-071 investigates the role of Si747 silane coupling agent in the silica/SSBR system.

## Glass Transition Temperature

### Data Source
- **Source Level**: L3 (estimated based on material system)
- **Tg**: approx. -28°C

### Effect of Coupling Agent on Tg

Effect of Si747 coupling on Tg:

1. **Interfacial Interaction**: Enhanced interfacial bonding after coupling may slightly restrict segmental motion
2. **Filler Dispersion**: Improved dispersion may alter Tg behavior
3. **Overall Impact**: Tg variations typically fall within ±2°C

## Discussion of Thermal Properties

### Curing Reaction Kinetics

Si747 may influence the curing reaction:

| Parameter | Potential Effect |
|-----------|------------------|
| Scorch time | May be prolonged |
| Optimum cure time | May be altered |
| Crosslink density | May be increased |

### Dynamic Thermal Behavior

Effect of coupling agent on dynamic properties:
- May reduce high-temperature tan δ (rolling resistance)
- May maintain low-temperature tan δ (wet grip)

## Data Limitations

Literature primarily focuses on interfacial chemistry and mechanical properties; DSC data are not reported in detail.
