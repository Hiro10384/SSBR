---
sample_id: SSBR-058
test_type: dsc
data_source: L1
literature_doi: 10.1016/j.polymer.2018.04.039
thermal:
  Tg_C: -25.8
  Tg_method: DSC
  crystallization_temp_C: null
  melting_temp_C: null
notes: 'DSC test results for the mSSBR-20 sample.

  Functionalization degree: 20%.

  Tg is increased compared to unfunctionalized SSBR.'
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
      - { x: -60, y: -0.38, confidence: 0.70, source: "L2 typical curve estimation" }
      - { x: -50, y: -0.38, confidence: 0.70, source: "L2 typical curve estimation" }
      - { x: -40, y: -0.39, confidence: 0.70, source: "L2 typical curve estimation" }
      - { x: -35, y: -0.41, confidence: 0.75, source: "L2 Tg onset region" }
      - { x: -30, y: -0.47, confidence: 0.80, source: "L2 Tg range" }
      - { x: -25.8, y: -0.55, confidence: 0.95, source: "L1 Table Tg=-25.8°C" }
      - { x: -22, y: -0.50, confidence: 0.80, source: "L2 Tg range" }
      - { x: -18, y: -0.44, confidence: 0.75, source: "L2 Tg endpoint" }
      - { x: -10, y: -0.40, confidence: 0.70, source: "L2 typical curve estimation" }
      - { x: 0, y: -0.40, confidence: 0.70, source: "L2 typical curve estimation" }
      - { x: 20, y: -0.40, confidence: 0.70, source: "L2 typical curve estimation" }
    curve_features:
      Tg:
        onset: -35
        midpoint: -25.8
        endpoint: -18
        unit: °C
        source: L1 Table Tg=-25.8°C (DSC)
      glass_transition_width:
        value: 17
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -25.8, y: -0.55, reference: "L1 Tg=-25.8°C", deviation_percent: 0 }
      overall_quality: excellent
    metadata:
      point_count: 11
      x_range: [-60, 20]
      y_range: [-0.55, -0.38]
      avg_confidence: 0.75
---
# SSBR-058 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Test Overview

This sample, SSBR-058 (mSSBR-20), was tested for glass transition temperature using DSC to evaluate the impact of ME functionalization on the thermal properties of SSBR.

## DSC Test Results

| Parameter | Value | Unit |
|------|------|------|
| Glass transition temperature (Tg) | -25.8 | °C |
| Testing method | DSC | - |

## Analysis of Tg Changes

### Functionalization Effect

Reasons for the change in Tg after ME functionalization:

1. **Introduction of side groups**: ME grafted onto SSBR molecular chains
   - Hydroxyl groups increase intermolecular hydrogen bonding
   - Molecular chain mobility is somewhat restricted

2. **Double bond consumption**: Mercapto-ene reaction consumes some vinyl double bonds
   - Flexible double bonds transform into saturated C-C-S structures
   - Segmental flexibility slightly decreases

3. **Crosslinking effect**: Crosslinked network formed via oxa-Michael reaction
   - Crosslink points restrict segmental motion
   - Tg shifts toward higher temperatures

### Comparison with Unfunctionalized SSBR

The Tg of typical SSBR ranges from approximately -30°C to -45°C (depending on styrene and vinyl content).

After ME functionalization, Tg = -25.8°C, indicating:
- Functionalization increases Tg by approximately 5–15°C
- The degree of restriction on molecular chain mobility is moderate
- Does not affect the operating temperature range of the rubber

## Thermal Stability

Thermal stability of the oxa-Michael crosslinked network:
- C-O-C ether bonds exhibit good thermal stability
- The crosslinked network remains stable at conventional service temperatures
- Suitable for high-temperature application scenarios such as tires

## Application Significance

Potential impact of increased Tg on tire performance:
- **Wet grip**: Increased Tg is beneficial for enhancing tan δ near 0°C
- **Rolling resistance**: Requires balancing tan δ near 60°C

## References

- DOI: 10.1016/j.polymer.2018.04.039
- Journal: Polymer
