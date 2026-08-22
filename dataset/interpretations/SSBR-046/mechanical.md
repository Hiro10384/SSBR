---
sample_id: SSBR-046
test_type: mechanical
data_source: 10.1002/app.32372
data_quality: L1
composite_system:
  matrix: SSBR (YL950)
  filler_type: SiO₂/CB dual-phase filler
  total_filler_loading: 70 phr
  filler_ratios:
  - 0/70 (pure CB)
  - 20/50
  - 35/35
  - 50/20
  - 70/0 (pure silica)
  coupling_agent: Si-75 (7% of SiO₂ mass)
  processing: reactive blending (Haake, 150°C, 4 min)
tensile_properties:
  SiO2_CB_0_70:
    modulus_300:
      value: 11.6
      unit: MPa
    tensile_strength:
      value: 17.3
      unit: MPa
    elongation_at_break:
      value: 356
      unit: '%'
    hardness:
      value: 68
      unit: Shore A
    tear_strength:
      value: 46.6
      unit: kN/m
  SiO2_CB_20_50:
    modulus_300:
      value: 18.3
      unit: MPa
    tensile_strength:
      value: 22.8
      unit: MPa
    elongation_at_break:
      value: 378
      unit: '%'
    hardness:
      value: 68
      unit: Shore A
    tear_strength:
      value: 48.1
      unit: kN/m
  SiO2_CB_35_35:
    modulus_300:
      value: 15.6
      unit: MPa
    tensile_strength:
      value: 22.2
      unit: MPa
    elongation_at_break:
      value: 409
      unit: '%'
    hardness:
      value: 65
      unit: Shore A
    tear_strength:
      value: 57.9
      unit: kN/m
  SiO2_CB_50_20:
    modulus_300:
      value: 15.1
      unit: MPa
    tensile_strength:
      value: 21.5
      unit: MPa
    elongation_at_break:
      value: 454
      unit: '%'
    hardness:
      value: 65
      unit: Shore A
    tear_strength:
      value: 50.7
      unit: kN/m
  SiO2_CB_70_0:
    modulus_300:
      value: 12.8
      unit: MPa
    tensile_strength:
      value: 20.3
      unit: MPa
    elongation_at_break:
      value: 402
      unit: '%'
    hardness:
      value: 64
      unit: Shore A
    tear_strength:
      value: 46.9
      unit: kN/m
abrasion_properties:
  test_method: Akron abrasion
  SiO2_CB_0_70: 0.3695 cm³/1.61km
  SiO2_CB_20_50: 0.2560 cm³/1.61km (best)
  SiO2_CB_35_35: 0.2783 cm³/1.61km
  SiO2_CB_50_20: 0.2946 cm³/1.61km
  SiO2_CB_70_0: 0.3576 cm³/1.61km
heat_buildup:
  SiO2_CB_0_70: 20.1°C
  SiO2_CB_20_50: 16.9°C
  SiO2_CB_35_35: 16.7°C
  SiO2_CB_50_20: 15.5°C
  SiO2_CB_70_0: 10.7°C (lowest)
rolling_power_loss:
  SiO2_CB_0_70: 4.26 J/r
  SiO2_CB_20_50: 2.62 J/r (lowest)
  SiO2_CB_35_35: 2.97 J/r
  SiO2_CB_50_20: 3.70 J/r
  SiO2_CB_70_0: 3.23 J/r
payne_effect:
  test_conditions:
    temperature: 60°C
    strain_range: 0.28-42%
    frequency: 10 Hz
  observation: The SiO₂/CB dual-phase filler composite exhibits the lowest Payne effect, with the 20/50 ratio being optimal.
  DG_trend: 0/70 > 70/0 > 35/35 > 50/20 > 20/50
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points:
      - { x: 0, y: 0, confidence: 0.95, source: "L1 origin" }
      - { x: 50, y: 3.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 6.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 150, y: 9.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 200, y: 12.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 250, y: 15.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 300, y: 18.3, confidence: 0.95, source: "L1 Table II M300 (20/50)" }
      - { x: 330, y: 20.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 360, y: 21.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 378, y: 22.8, confidence: 0.95, source: "L1 Table II break (20/50)" }
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: M100 not provided in literature
        confidence: null
      modulus_300:
        value: 18.3
        unit: MPa
        source: Table II (SiO2/CB=20/50)
        confidence: 0.95
      tensile_strength:
        value: 22.8
        unit: MPa
        source: Table II (SiO2/CB=20/50)
        confidence: 0.95
      elongation_at_break:
        value: 378
        unit: '%'
        source: Table II (SiO2/CB=20/50)
        confidence: 0.95
    validation:
      known_points:
        - { x: 300, y: 18.3, reference: "M300 from Table II", deviation_percent: 0 }
        - { x: 378, y: 22.8, reference: "tensile strength", deviation_percent: 0 }
      overall_quality: good
      note: "SiO2/CB=20/50 optimal ratio achieves magic triangle balance"
    metadata:
      point_count: 10
      x_range: [0, 378]
      y_range: [0, 22.8]
      avg_confidence: 0.77
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: "-"
    data_points:
      - { x: -60, y: 0.04, confidence: 0.60, source: "L3 estimated" }
      - { x: -50, y: 0.08, confidence: 0.60, source: "L3 estimated" }
      - { x: -40, y: 0.22, confidence: 0.65, source: "L3 estimated" }
      - { x: -35, y: 0.40, confidence: 0.65, source: "L3 estimated" }
      - { x: -30, y: 0.55, confidence: 0.65, source: "L3 estimated" }
      - { x: -29, y: 0.58, confidence: 0.85, source: "L2 Tg peak (20/50)" }
      - { x: -25, y: 0.52, confidence: 0.65, source: "L3 estimated" }
      - { x: -20, y: 0.42, confidence: 0.65, source: "L3 estimated" }
      - { x: -10, y: 0.32, confidence: 0.65, source: "L3 estimated" }
      - { x: 0, y: 0.23, confidence: 0.95, source: "L1 Table III (20/50)" }
      - { x: 10, y: 0.19, confidence: 0.65, source: "L3 estimated" }
      - { x: 20, y: 0.16, confidence: 0.65, source: "L3 estimated" }
      - { x: 30, y: 0.14, confidence: 0.65, source: "L3 estimated" }
      - { x: 40, y: 0.125, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.115, confidence: 0.65, source: "L3 estimated" }
      - { x: 60, y: 0.11, confidence: 0.95, source: "L1 Table III (20/50)" }
      - { x: 80, y: 0.10, confidence: 0.60, source: "L3 estimated" }
    curve_features:
      tan_delta_peak:
        value: 0.58
        temperature: -29
        unit: "-"
        source: Fig.4
        confidence: 0.85
      tan_delta_0C:
        value: 0.23
        unit: "-"
        source: Table III (optimal wet grip)
        confidence: 0.95
      tan_delta_60C:
        value: 0.11
        unit: "-"
        source: Table III (lowest rolling resistance)
        confidence: 0.95
      Tg:
        value: -29.1
        unit: °C
        source: Table III (20/50)
        confidence: 0.95
    validation:
      known_points:
        - { x: 0, y: 0.23, reference: "tan δ @ 0°C from Table III", deviation_percent: 0 }
        - { x: 60, y: 0.11, reference: "tan δ @ 60°C from Table III", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-60, 80]
      y_range: [0.04, 0.58]
      avg_confidence: 0.70
---

> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Mechanical Properties Interpretation

### Overview

SSBR-046 originates from a study on the structure-property relationships of SSBR/SiO₂/CB composites. The research utilized Yanshan Petrochemical YL950 grade SSBR (27.5 wt% styrene, 25.4 mol% vinyl) and prepared composites with varying SiO₂/CB ratios via reactive blending technology. It systematically investigated the balance of the "magic triangle" (rolling resistance, wet grip, and abrasion resistance).

### Tensile Properties Analysis

#### Optimal Formulation: SiO₂/CB = 20/50

| Property | Pure CB (0/70) | **20/50** | 35/35 | Pure Silica (70/0) |
|----------|-------------|-----------|-------|----------------|
| 300% Modulus (MPa) | 11.6 | **18.3** | 15.6 | 12.8 |
| Tensile Strength (MPa) | 17.3 | **22.8** | 22.2 | 20.3 |
| Elongation at Break (%) | 356 | 378 | 409 | 402 |
| Tear Strength (kN/m) | 46.6 | 48.1 | **57.9** | 46.9 |

**Key Finding**: The SiO₂/CB dual-phase filler composite exhibits a "synergistic effect," with comprehensive mechanical properties peaking at the 20/50 ratio.

#### Synergistic Reinforcement Mechanism

1. **Nano-scale Dispersion**: The dual-phase filler significantly weakens the network formed by single fillers.
2. **Enhanced Filler-Rubber Interaction**: Si-75 coupling agent improves the compatibility between silica and SSBR.
3. **Shear Field Enhancement**: Premixing a small amount of silica increases mixing viscosity, enhancing CB dispersion.

### Payne Effect Analysis

The Payne effect (decrease in G' with increasing strain) reflects the filler dispersion state:

| System | ΔG' Magnitude | Dispersion Evaluation |
|--------|---------------|-----------------------|
| 0/70 (Pure CB) | **Maximum** | Poor (severe aggregation) |
| 70/0 (Pure Silica) | Large | Fair |
| 35/35 | Moderate | Good |
| 50/20 | Small | Good |
| 20/50 | **Minimum** | **Optimal** |

### Dynamic Mechanical Properties

The tan δ - strain curve indicates:
- The pure silica system exhibits the lowest tan δ at low strains (<10%).
- At high strains, tan δ for pure silica increases sharply (filler network breakdown).
- The dual-phase filler system maintains lower and more stable tan δ across the entire strain range.

### Tire Performance Prediction

| Property | Evaluation Metric | Optimal Formulation |
|----------|-------------------|---------------------|
| Low Rolling Resistance | Low tan δ (60°C) | 20/50 (0.11) |
| High Wet Grip | High tan δ (0°C) | 20/50 (0.23) |
| High Abrasion Resistance | Low Wear Volume | 20/50 (0.256 cm³/1.61km) |
| Low Heat Buildup | Low compression heat buildup | 70/0 (10.7°C) |

**Conclusion**: The SiO₂/CB = 20/50 formulation achieves the optimal balance of "magic triangle" performance.

### Rolling Power Loss

Rolling power loss simulates energy dissipation when a tire moves on the road surface:

- Pure CB system: 4.26 J/r (highest)
- 20/50 formulation: **2.62 J/r** (lowest, reduced by 38%)
- Pure silica system: 3.23 J/r

This aligns with the trend of tan δ in the 15–30% strain range.

### Data Sources

- Table II: Vulcanization and mechanical properties
- Table IV: Rolling process power loss
- Fig. 3: G'-strain and tan δ-strain curves
- Fig. 4: tan δ-temperature curve
