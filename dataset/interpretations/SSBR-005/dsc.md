---
sample_id: SSBR-005
interpretation_type: dsc
source_doi: 10.1039/c9ra02783a
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-17
data:
  tg:
    value: -1.1
    unit: ℃
    source: SI Table S6
  tg_pure_polymer:
    value: -24.5
    unit: ℃
    source: Fig. 2 (estimated)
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
      # Estimated based on the SSBR-g-MPTES70 curve in Fig. 2
      # Feature: Pure polymer Tg ~ -24.5°C, composite Tg shifts up to -1.1°C (highest)
      - {x: -80, y: -0.35, confidence: 0.60, source: "L3"}
      - {x: -60, y: -0.32, confidence: 0.60, source: "L3"}
      - {x: -40, y: -0.27, confidence: 0.65, source: "L3"}
      - {x: -30, y: -0.18, confidence: 0.70, source: "L3"}
      - {x: -24.5, y: -0.10, confidence: 0.85, source: "L2"}  # Tg onset (pure polymer)
      - {x: -20, y: -0.02, confidence: 0.70, source: "L3"}
      - {x: -15, y: 0.08, confidence: 0.70, source: "L3"}
      - {x: -10, y: 0.14, confidence: 0.70, source: "L3"}
      - {x: 0, y: 0.18, confidence: 0.65, source: "L3"}
      - {x: 20, y: 0.20, confidence: 0.60, source: "L3"}
      - {x: 40, y: 0.22, confidence: 0.60, source: "L3"}
      - {x: 60, y: 0.24, confidence: 0.60, source: "L3"}
    curve_features:
      Tg:
        onset: -30
        midpoint: -24.5
        endpoint: -15
        unit: °C
        source: "Fig. 2 (estimated)"
        confidence: 0.85
        note: "Pure SSBR-g-MPTES70 polymer Tg"
      Tg_composite:
        value: -1.1
        unit: °C
        source: "SI Table S6 (DMA)"
        confidence: 0.95
        note: "Largest Tg shift upward in composite due to strongest interfacial constraint"
      glass_transition_width:
        value: 15
        unit: °C
        confidence: 0.70
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - temperature: -24.5
          note: "Tg midpoint from Fig. 2"
      overall_quality: "acceptable"
    metadata:
      point_count: 12
      x_range: [-80, 60]
      y_range: [-0.35, 0.24]
      avg_confidence: 0.67
---
# DSC Thermal Analysis Interpretation: SSBR-005

Tg = -1.1℃ (DMA). The high degree of functionalization leads to the largest Tg shift upward, indicating the strongest interfacial constraint effect.


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Literature Source
- **DOI**: 10.1039/c9ra02783a
