---
sample_id: SSBR-047
test_type: dsc
data_source_level: L2
literature_doi: 10.1002/app.36677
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
        onset: -39
        midpoint: -35
        endpoint: -31
        unit: °C
        source: DMA tan δ peak Fig.8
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
      note: "No independent DSC curve; Tg is derived from DMA Fig. 8; the low Tg (-35°C) results from the low vinyl content (9.7%)"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0.70
---
# SSBR-047 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Glass Transition

| Indicator | Value | Data Source |
|------|------|----------|
| Tg | ~-35°C | Fig. 8, estimated from DMA tan δ peak |

## DMA Temperature Sweep

| Indicator | Value | Data Source |
|------|------|----------|
| E' (glassy state) | ~3000 MPa | Estimated from Fig. 8 |
| E' (rubbery state) | ~10 MPa | Estimated from Fig. 8 |
| tan δ peak | ~0.6 | Estimated from Fig. 8 |

## Analysis Notes

The literature primarily investigated the thermo-mechanical properties of the composite via DMA, without providing standalone DSC data.

### Glass Transition Characteristics

1. **Tg Position**: ~-35°C; a lower Tg benefits low-temperature performance
2. **Vinyl Content Influence**: The 9.7% vinyl content is the primary reason for the lower Tg
3. **Filler Influence**: After silane modification, interfacial interactions have a limited effect on Tg

### Significance of Thermal Properties

- A low Tg benefits the tire's low-temperature wet grip performance
- Viscoelastic behavior over a wide temperature range influences the dynamic performance of tires
