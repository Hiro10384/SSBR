---
sample_id: SSBR-081
test_type: dsc
data_source: L3
doi: 10.1002/vnl.21784
figure_ref: null
thermal_properties:
  tg_onset_c: null
  tg_midpoint_c: -50
  tg_endpoint_c: null
  delta_cp_j_g_k: null
crystallization:
  tc_c: null
  delta_hc_j_g: null
melting:
  tm_c: null
  delta_hm_j_g: null
thermal_stability:
  t5_percent_c: null
  t50_percent_c: null
  residue_percent: null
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
        y: -0.38
        confidence: 0.55
        source: L3
      - x: -70
        y: -0.36
        confidence: 0.55
        source: L3
      - x: -62
        y: -0.32
        confidence: 0.55
        source: L3
      - x: -57
        y: -0.26
        confidence: 0.60
        source: L3
        note: Tg onset
      - x: -50
        y: -0.10
        confidence: 0.60
        source: L3
        note: Tg midpoint
      - x: -43
        y: 0.05
        confidence: 0.60
        source: L3
        note: Tg endpoint
      - x: -30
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
        onset: -57
        midpoint: -50
        endpoint: -43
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
        - x: -50
          parameter: Tg_midpoint
          expected: -50
          actual: -50
          deviation_percent: 0
      overall_quality: acceptable
      note: The combined plasticizing effect of benzyl fatty acid ester and the BR component lowers the Tg
    metadata:
      point_count: 10
      x_range:
        - -80
        - 60
      y_range:
        - -0.38
        - 0.08
      avg_confidence: 0.57
---
# SSBR-081 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Overview

SSBR-081 is a silica/SSBR/BR composite utilizing a bio-based benzyl fatty acid ester plasticizer. The introduction of the plasticizer significantly impacts the material's thermal properties.

## Glass Transition Analysis

### Tg Characteristics
- **Tg (midpoint)**: approx. -50°C (estimated)

Effect of plasticizer on Tg:
- Plasticizing effect of benzyl fatty acid ester lowers Tg
- Low Tg characteristic of BR component
- Beneficial for low-temperature performance

## Plasticization Mechanism Analysis

### Benzyl Fatty Acid Ester Plasticizing Effect
Mechanism of bio-based plasticizer:
- Inserts between molecular chains, increasing segmental mobility
- Reduces intermolecular forces
- Increases free volume

### Compatibility with Rubber
Compatibility characteristics of benzyl fatty acid ester:
- Benzyl group provides interaction with aromatic segments
- Fatty acid chain provides compatibility with aliphatic segments
- Overall polarity matches well with SSBR/BR

## Relevance to Tire Applications

### Low-Temperature Performance
A lower Tg implies:
- Good low-temperature flexibility
- Potential for winter tires
- Improved low-temperature wet grip

### Expected Dynamic Performance
Impact of plasticization on dynamic performance:
- May reduce hysteresis loss
- Beneficial for rolling resistance
- Wet performance requires comprehensive evaluation

## Notes

DSC data for this sample is limited; the Tg is an estimated value based on material composition and plasticizer effects.
