---
sample_id: SSBR-021
interpretation_type: dsc
doi: 10.1021/acs.iecr.8b05738
data_source: L1/L2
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
      - {x: -70, y: -0.45, confidence: 0.60, source: "L3"}
      - {x: -60, y: -0.44, confidence: 0.60, source: "L3"}
      - {x: -55, y: -0.42, confidence: 0.60, source: "L3"}
      - {x: -50, y: -0.38, confidence: 0.60, source: "L3"}
      - {x: -48, y: -0.32, confidence: 0.65, source: "L3"}
      - {x: -46, y: -0.25, confidence: 0.70, source: "L3"}
      - {x: -44, y: -0.18, confidence: 0.65, source: "L3"}
      - {x: -42, y: -0.14, confidence: 0.60, source: "L3"}
      - {x: -38, y: -0.12, confidence: 0.60, source: "L3"}
      - {x: -30, y: -0.11, confidence: 0.60, source: "L3"}
      - {x: -20, y: -0.10, confidence: 0.60, source: "L3"}
      - {x: 0, y: -0.09, confidence: 0.60, source: "L3"}
    curve_features:
      Tg:
        onset: -50
        midpoint: -46
        endpoint: -42
        unit: °C
        source: Table 2
      glass_transition_width:
        value: 8
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - temperature: -46
          parameter: Tg_midpoint
          expected: -46
          estimated: -46
          deviation_percent: 0.0
      overall_quality: good
    metadata:
      point_count: 12
      x_range: [-70, 0]
      y_range: [-0.45, -0.09]
      avg_confidence: 0.62
---
# SSBR-021 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Sample Information

- **Sample ID**: SSBR-021
- **Functionalization Type**: α,ω-difunctionalization (DPE-NMe₂)
- **Test Method**: DSC

## Glass Transition

### Key Data

| Parameter | Value | Data Source |
|-----------|-------|-------------|
| Tg | -46°C | Table 2 |
| ΔTg | - | Not reported |

### Data Interpretation

The Tg of α,ω-SSBR-021 is -46°C, which is essentially identical to that of α-SSBR-018 (-47°C). This indicates that:

1. **Chain-end functionalization has limited impact on Tg**: Regardless of mono- or difunctionalization, the main-chain microstructure remains consistent
2. **Amino group effects are confined to chain ends**: The DPE-NMe₂ groups are introduced only at the chain termini and do not alter the segmental motion of the main chain

### Comparison with Filled DMA Tg

- Tg measured by DSC: -46°C (neat polymer)
- Tg measured by DMA: -22°C (filled composite)

The ~24°C difference in ΔTg reflects the constraint effect of silica filler on rubber chain segmental motion.
