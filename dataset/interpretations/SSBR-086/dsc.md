---
sample_id: SSBR-086
interpretation_type: dsc
source_figure: null
source_doi: 10.1016/j.compscitech.2024.110899
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
data:
  tg:
    value: null
    unit: ℃
    source: DSC data not reported in the literature
skill_version: '2.0'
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
        confidence: 0.50
        source: L3
      - x: -60
        y: -0.28
        confidence: 0.50
        source: L3
      - x: -45
        y: -0.24
        confidence: 0.50
        source: L3
      - x: -35
        y: -0.18
        confidence: 0.55
        source: L3
        note: Tg onset
      - x: -25
        y: -0.05
        confidence: 0.55
        source: L3
        note: Tg midpoint
      - x: -17
        y: 0.08
        confidence: 0.55
        source: L3
        note: Tg endpoint
      - x: 0
        y: 0.10
        confidence: 0.50
        source: L3
      - x: 30
        y: 0.07
        confidence: 0.50
        source: L3
      - x: 60
        y: 0.05
        confidence: 0.50
        source: L3
      - x: 100
        y: 0.03
        confidence: 0.50
        source: L3
    curve_features:
      Tg:
        onset: -35
        midpoint: -25
        endpoint: -17
        unit: °C
        source: L3
        note: Estimated based on styrene content of 24.6 wt% and vinyl content of 47.9 mol%
      glass_transition_width:
        value: 18
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: poor
      note: DSC data not provided in the literature; estimated based on composition
    metadata:
      point_count: 10
      x_range:
        - -80
        - 100
      y_range:
        - -0.30
        - 0.10
      avg_confidence: 0.52
---
# DSC Thermal Analysis Interpretation: SSBR-086

> **Sample Nature**: Amine-terminated TBIR-modified SSBR


> **v2.0 Update Note**: This document has been upgraded to v2.0 format; curve data to be supplemented.

## 1. Basic Information

- **Sample ID**: SSBR-086
- **Literature DOI**: 10.1016/j.compscitech.2024.110899

## 2. DSC Data

**DSC thermal analysis data were not provided in the literature.**

### Expected Tg Range

Based on the styrene content (24.6 wt%) and vinyl content (47.9 mol%), the expected Tg is approximately -30°C to -20°C.

---

## Literature Source

- **DOI**: 10.1016/j.compscitech.2024.110899
- **Data Status**: DSC data unavailable
