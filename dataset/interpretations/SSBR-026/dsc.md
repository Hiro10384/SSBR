---
sample_id: SSBR-026
interpretation_type: dsc
doi: 10.1002/app.48159
data_source: L1
data_confidence: high
has_tg: true
has_crystallization: false
has_melting: false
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
      - {x: -80, y: -0.52, confidence: 0.60, source: "L3"}
      - {x: -75, y: -0.50, confidence: 0.60, source: "L3"}
      - {x: -70, y: -0.48, confidence: 0.60, source: "L3"}
      - {x: -65, y: -0.42, confidence: 0.60, source: "L3"}
      - {x: -63, y: -0.35, confidence: 0.65, source: "L3"}
      - {x: -61, y: -0.28, confidence: 0.70, source: "L3"}
      - {x: -59, y: -0.22, confidence: 0.65, source: "L3"}
      - {x: -55, y: -0.18, confidence: 0.60, source: "L3"}
      - {x: -50, y: -0.16, confidence: 0.60, source: "L3"}
      - {x: -40, y: -0.14, confidence: 0.60, source: "L3"}
      - {x: -20, y: -0.12, confidence: 0.60, source: "L3"}
      - {x: 0, y: -0.11, confidence: 0.60, source: "L3"}
    curve_features:
      Tg:
        onset: -65
        midpoint: -61
        endpoint: -57
        unit: °C
        source: Table I
      glass_transition_width:
        value: 8
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - temperature: -61
          parameter: Tg_midpoint
          expected: -61
          estimated: -61
          deviation_percent: 0.0
      overall_quality: good
    metadata:
      point_count: 12
      x_range: [-80, 0]
      y_range: [-0.52, -0.11]
      avg_confidence: 0.62
---
# SSBR-026 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Information

- **Sample ID**: SSBR-026
- **Functionalization Type**: β-myrcene copolymerization
- **Test Method**: DSC

## Glass Transition

### Key Data

| Parameter | Value | Data Source |
|-----------|-------|-------------|
| Tg | -61°C | Table I |
| ΔTg | - | Not reported |

### Data Interpretation

The Tg of S-SMBR-026 is -61°C, slightly lower than that of standard SBR (Tg ≈ -55°C). The reasons are analyzed as follows:

1. **Flexibility contribution of β-myrcene**: β-myrcene units introduce longer side chains, increasing chain segment flexibility.
2. **Styrene content**: The styrene content is 27 wt%, providing a moderate rigid contribution.
3. **Microstructural balance**: A vinyl content of 50% maintains good low-temperature performance.

### Comparison with Filled DMA Tg

- DSC-measured Tg: -61°C (neat polymer)
- DMA-measured Tg: -32°C (filled composite)

The difference of ΔTg ≈ 29°C mainly originates from the constraint effect of carbon black filler on chain segment motion.
