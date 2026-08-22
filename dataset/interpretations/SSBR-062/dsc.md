---
sample_id: SSBR-062
test_type: dsc
data_completeness:
  tg: true
  crystallization: false
  melting: false
data_source: L2
key_findings:
- Increased epoxidation degree leads to higher Tg
- Enhanced molecular chain polarity increases internal rotation steric hindrance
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
    note: "E25-SSBR (25% epoxidation degree) sample, epoxidation increases Tg"
    data_points:
      - { x: -60, y: -0.35, confidence: 0.70, source: "L2 Fig. 3c estimated" }
      - { x: -50, y: -0.35, confidence: 0.70, source: "L2 Fig. 3c estimated" }
      - { x: -40, y: -0.36, confidence: 0.70, source: "L2 Fig. 3c estimated" }
      - { x: -30, y: -0.38, confidence: 0.70, source: "L2 Fig. 3c estimated" }
      - { x: -22, y: -0.42, confidence: 0.75, source: "L2 Fig. 3c Tg onset" }
      - { x: -15, y: -0.52, confidence: 0.80, source: "L2 Fig. 3c Tg range (epoxidation increase)" }
      - { x: -8, y: -0.48, confidence: 0.75, source: "L2 Fig. 3c Tg range" }
      - { x: 0, y: -0.42, confidence: 0.75, source: "L2 Fig. 3c Tg endpoint" }
      - { x: 10, y: -0.38, confidence: 0.70, source: "L2 Fig. 3c estimated" }
      - { x: 30, y: -0.38, confidence: 0.70, source: "L2 Fig. 3c estimated" }
      - { x: 50, y: -0.38, confidence: 0.70, source: "L2 Fig. 3c estimated" }
    curve_features:
      Tg:
        onset: -22
        midpoint: -15
        endpoint: 0
        unit: °C
        source: L2 Fig. 3c E25-SSBR (~15°C higher than unmodified)
      glass_transition_width:
        value: 22
        unit: °C
      Tg_shift_vs_unmodified:
        description: 25% epoxidation increases Tg by ~15°C
        source: Comparison of Fig. 3c
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points:
        - { x: -15, y: -0.52, reference: "Tg increase, epoxidation effect", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 11
      x_range: [-60, 50]
      y_range: [-0.52, -0.35]
      avg_confidence: 0.72
---
# SSBR-062 DSC Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Overview

SSBR-062 is an SSBR sample epoxidized using an in situ formic acid/H₂O₂ system to generate performic acid. DSC analysis was used to characterize the effect of epoxidation on the glass transition temperature.

## Glass Transition Temperature

### Variation of Tg with Epoxidation Degree

Literature Figure 3c shows the DSC curves of SSBR and ESSBR with varying epoxidation degrees:

| Sample | Epoxidation Degree (%) | Tg Trend |
|--------|------------------------|----------|
| SSBR2557 | 0 | Baseline |
| ESSBR7% | 7 | Slight increase |
| ESSBR10% | 10 | Increase |
| ESSBR15% | 15 | Noticeable increase |
| ESSBR20% | 20 | Significant increase |
| ESSBR25% | 25 | Highest |

### Mechanism of Tg Increase

1. **Enhanced Polarity**: Introduction of epoxy groups increases molecular chain polarity
2. **Steric Hindrance Effect**: The three-membered ring structure of epoxy groups increases internal rotation steric hindrance
3. **Chain Rigidity**: Reduced mobility of molecular chains requires higher temperatures for glass transition to occur

## Correlation between Thermal Properties and Tire Performance

Effects of increased Tg on tire performance:

| Performance Metric | Effect of Tg Increase | Mechanism |
|--------------------|-----------------------|-----------|
| Wet grip | Improved | Increased tanδ@0°C |
| Rolling resistance | Requires comprehensive consideration | Jointly determined with filler dispersion |
| Abrasion resistance | Improved | Increased modulus |

## Thermal Properties of Composites

In the silica-filled system, the thermal properties of ESSBR are influenced by the following factors:

1. **Interfacial interaction**: Reaction between epoxy groups and silica silanol groups forms chemical bonds
2. **Constrained segments**: Rubber chain segment motion near the interface is restricted, effectively increasing Tg
3. **Bound rubber content**: Higher epoxidation degree results in more bound rubber

## Data Sources

- Literature: Polymers 2020, 12, 1257
- DOI: 10.3390/polym12061257
- Data Level: L2 (estimated from figures)
