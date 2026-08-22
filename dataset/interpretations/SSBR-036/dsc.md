---
sample_id: SSBR-036
test_type: dsc
data_source: null
doi: 10.1016/j.compositesb.2020.108301
figures: []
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
    data_points: []
    curve_features:
      Tg:
        onset: -30
        midpoint: -26
        endpoint: -22
        unit: °C
        source: DMA tan δ peak (no DSC data)
      glass_transition_width:
        value: 8
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: acceptable
      note: "No independent DSC curve; Tg derived from DMA data"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-036 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data to be supplemented.

## Data Availability

DSC curve data are not provided in this reference.

## Expected Thermal Properties

Based on SSBR molecular structure parameters:
- Styrene content: 25.0 wt%
- Vinyl content: 50.0 mol%

### Expected Glass Transition Temperature

| Parameter | Expected Range | Remarks |
|-----------|----------------|---------|
| Tg (SSBR) | -25 ~ -30°C | DMA tan δ peak at approximately -26°C |

### Effect of BEP Modification on Tg

According to DMA data, BEP treatment slightly increases Tg (~2°C), possibly due to:
- Enhanced filler-rubber interfacial interaction restricting segmental motion
- Possible slight variation in crosslinking density
