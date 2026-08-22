---
sample_id: SSBR-076
test_type: dsc
data_completeness:
  tg: true
  crystallization: false
  melting: false
data_source: L2
key_findings:
- m-CPBA epoxidation leads to increased Tg
- Introduction of epoxy groups increases molecular chain polarity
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
        confidence: 0.70
        source: L2
      - x: -65
        y: -0.33
        confidence: 0.70
        source: L2
      - x: -50
        y: -0.30
        confidence: 0.70
        source: L2
      - x: -40
        y: -0.25
        confidence: 0.75
        source: L2
        note: Tg onset
      - x: -32
        y: -0.10
        confidence: 0.75
        source: L2
        note: Tg midpoint
      - x: -24
        y: 0.05
        confidence: 0.75
        source: L2
        note: Tg endpoint
      - x: -10
        y: 0.08
        confidence: 0.70
        source: L2
      - x: 10
        y: 0.06
        confidence: 0.70
        source: L2
      - x: 40
        y: 0.04
        confidence: 0.70
        source: L2
      - x: 70
        y: 0.03
        confidence: 0.70
        source: L2
    curve_features:
      Tg:
        onset: -40
        midpoint: -32
        endpoint: -24
        unit: °C
        source: L2
      glass_transition_width:
        value: 16
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - x: -32
          parameter: Tg_midpoint
          note: Epoxidation causes Tg increase
      overall_quality: good
      note: m-CPBA epoxidation exhibits the same epoxidation effect as the formic acid/H₂O₂ system
    metadata:
      point_count: 10
      x_range:
        - -80
        - 70
      y_range:
        - -0.35
        - 0.08
      avg_confidence: 0.72
---
# SSBR-076 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Overview

SSBR-076 is an SSBR sample epoxidized using meta-chloroperoxybenzoic acid (m-CPBA).

## Glass Transition Temperature

### Mechanism of Tg Variation

m-CPBA epoxidation yields the same epoxidation effect as the formic acid/H₂O₂ system:

1. **Enhanced Polarity**: Introduction of epoxy groups increases molecular chain polarity
2. **Steric Hindrance Effect**: Three-membered epoxy ring structure increases steric hindrance to internal rotation
3. **Increased Chain Rigidity**: Reduced mobility of molecular chains

### Expected Tg Changes

| Epoxidation Degree | Tg Change |
|--------------------|-----------|
| 0% (Unmodified)    | Baseline  |
| 7%                 | Slight increase |
| 15%                | Noticeable increase |
| 25%                | Significant increase |

## Thermal Properties and Tire Performance

Positive impacts of increased Tg on tire performance:
- Increased tanδ@0°C → Improved wet grip
- Improved filler dispersion in compounding → Controllable rolling resistance

## Data Sources

- Literature: Polymers 2020, 12, 1257
- DOI: 10.3390/polym12061257
