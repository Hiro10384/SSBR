---
sample_id: SSBR-093
interpretation_type: mechanical
source_figure: Fig.8
source_doi: 10.1016/j.compscitech.2022.109907
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-19
updated_at: '2026-03-31'
mechanical_subtypes:
- dma
data:
  mechanical_source: Fig. 8 Loss factor
skill_version: '2.0'
curves:
  stress_strain:
    x_axis:
      label: Strain
      unit: '%'
    y_axis:
      label: Stress
      unit: MPa
    data_points: []
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: no_data
        confidence: null
      modulus_300:
        value: null
        unit: MPa
        source: no_data
        confidence: null
      tensile_strength:
        value: null
        unit: MPa
        source: no_data
        confidence: null
      elongation_at_break:
        value: null
        unit: '%'
        source: no_data
        confidence: null
    validation:
      known_points: []
      overall_quality: no_data
      note: "The literature only provides DMA loss factor data (Fig. 8), without stress-strain curves."
    metadata:
      point_count: 0
      x_range:
        - 0
        - 0
      y_range:
        - 0
        - 0
      avg_confidence: 0
---
# Mechanical Properties Interpretation: SSBR-093

> **Sample Nature**: Thiol-functionalized graphene oxide/SSBR composite, used for energy-saving tires


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## 1. Basic Information

- **Sample ID**: SSBR-093
- **Sample Name**: Thiol-GO/SSBR Composite
- **Functionalization Reagent**: Thiol-functionalized graphene oxide
- **Core Functional Group**: Mercapto group
- **Application Scenario**: Energy-saving tires, low rolling resistance composites
- **Literature DOI**: 10.1016/j.compscitech.2022.109907

## 2. Research Background

### Technical Strategy

Utilizing thiol-ene click chemistry, thiol-functionalized graphene oxide (SH-GO) is covalently linked to the SSBR main chain.

### Key Findings

1. **Mercapto-Ene Click**: The mercapto groups on SH-GO undergo an addition reaction with the vinyl groups on SSBR.
2. **Chemical Interface**: Formation of a strong covalent bond interface.
3. **Low Hysteresis Loss**: Strong interfacial bonding reduces energy dissipation.

## 3. Dynamic Mechanical Properties

### Data Source

Figure 8 in the literature provides loss factor data.

### Energy-Saving Tire Performance

- **tan δ (60 °C)**: Low values are beneficial for reducing rolling resistance.
- **Energy Savings**: Reduced hysteresis loss through strong interfacial bonding.

---

## Literature Source

- **DOI**: 10.1016/j.compscitech.2022.109907
- **Figure Caption Reference**: Fig. 8 Loss factor
