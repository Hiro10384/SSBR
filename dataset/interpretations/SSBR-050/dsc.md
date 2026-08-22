---
sample_id: SSBR-050
test_type: dsc
data_source: L2
doi: 10.1016/j.nanoen.2018.03.038
figures:
- id: Fig.15
  type: dsc
  description: DSC curve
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
      - { x: -60, y: -0.40, confidence: 0.70, source: "L2 Fig.15 Estimated (functionalized SSBR)" }
      - { x: -50, y: -0.40, confidence: 0.70, source: "L2 Fig.15 Estimated" }
      - { x: -45, y: -0.41, confidence: 0.70, source: "L2 Fig.15 Estimated" }
      - { x: -38, y: -0.43, confidence: 0.75, source: "L2 Fig.15 Tg onset" }
      - { x: -33, y: -0.50, confidence: 0.75, source: "L2 Fig.15 Tg range" }
      - { x: -28, y: -0.58, confidence: 0.80, source: "L2 Fig.15 Tg midpoint ~-28°C" }
      - { x: -23, y: -0.52, confidence: 0.75, source: "L2 Fig.15 Tg range" }
      - { x: -18, y: -0.46, confidence: 0.75, source: "L2 Fig.15 Tg endpoint" }
      - { x: -10, y: -0.42, confidence: 0.70, source: "L2 Fig.15 Estimated" }
      - { x: 0, y: -0.42, confidence: 0.70, source: "L2 Fig.15 Estimated" }
      - { x: 20, y: -0.42, confidence: 0.70, source: "L2 Fig.15 Estimated" }
      - { x: 50, y: -0.42, confidence: 0.70, source: "L2 Fig.15 Estimated" }
    curve_features:
      Tg:
        onset: -38
        midpoint: -28
        endpoint: -18
        unit: °C
        source: Fig.15 Functionalized SSBR ~-28°C
      glass_transition_width:
        value: 20
        unit: °C
      delta_Cp_change:
        description: ΔCp slightly decreases, interfacial layer thickens
        source: Fig.15
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -28, y: -0.58, reference: "Tg ~-28°C (functionalized)", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 12
      x_range: [-60, 50]
      y_range: [-0.58, -0.40]
      avg_confidence: 0.72
---
# SSBR-050 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## DSC Analysis (Fig.15)

### Glass Transition Temperature

| Sample | Tg (°C) | ΔCp |
|--------|---------|-----|
| Control SSBR | ~-30 | Baseline |
| Hydroxyl-functionalized SSBR | ~-28 | Slightly ↓ |

### Key Findings

1. **Slight Upward Shift in Tg**
   - Hydroxyl functionalization causes a slight increase in Tg (~2°C)
   - Possible cause: Polar groups enhance intermolecular interactions
   - The magnitude of change is within acceptable limits

2. **Thermal Stability**
   - Functionalization does not affect overall thermal stability
   - No additional thermal transition peaks

3. **Interfacial Layer Thickness**
   - Decreased ΔCp indicates thickening of the interfacial layer
   - Increased "bound rubber" content
   - Consistent with low rolling resistance performance

## Structure-Thermal Property Correlation

Mechanism of hydroxyl functionalization on thermal properties:
- -OH forms hydrogen bonds with the SiO₂ surface
- Restricts segmental motion in the interfacial region
- Reduces energy dissipation (low tan δ)
