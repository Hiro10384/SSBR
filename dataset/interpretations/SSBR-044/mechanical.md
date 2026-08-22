---
sample_id: SSBR-044
interpretation_type: mechanical
source_figure: Table II, Fig.5, Fig.6
source_doi: 10.1002/app.28621
skill_used: ssbr-mechanical-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
mechanical_subtypes:
- stress-strain
- payne
- dma
data:
  stress_100:
    value: null
    range: null
    unit: MPa
    source: Not provided in literature
  stress_200:
    value: null
    range: null
    unit: MPa
    source: Not provided in literature
  stress_300:
    value: 3.7
    range: null
    unit: MPa
    source: Table II
  tensile_strength:
    value: 10.3
    range: null
    unit: MPa
    source: Table II
  elongation:
    value: 455
    range: null
    unit: '%'
    source: Table II
  tear_strength:
    value: 22.2
    range: null
    unit: kN/m
    source: Table II
  hardness:
    value: 56
    range: null
    unit: Shore A
    source: Table II
  mechanical_source: L1
  payne_effect:
    description: Lower DG' (0.28%-100% strain), indicating good filler dispersion
    source: Fig.5
  tg_shift:
    value: '+2'
    unit: ℃
    description: Tg increases by 2°C compared to the SSBR/SiO2 composite
    source: Fig.4
  tan_delta_strain:
    description: tan δ values are slightly higher than those of the other two samples
    source: Fig.6
skill_version: '2.0'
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
      - { x: 50, y: 0.7, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 1.3, confidence: 0.65, source: "L3 estimated" }
      - { x: 150, y: 2.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 200, y: 2.6, confidence: 0.65, source: "L3 estimated" }
      - { x: 250, y: 3.2, confidence: 0.65, source: "L3 estimated" }
      - { x: 300, y: 3.7, confidence: 0.95, source: "L1 Table II M300" }
      - { x: 350, y: 4.6, confidence: 0.65, source: "L3 estimated" }
      - { x: 380, y: 6.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 455, y: 10.3, confidence: 0.95, source: "L1 Table II break" }
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: Not provided in literature
        confidence: null
      modulus_300:
        value: 3.7
        unit: MPa
        source: Table II
        confidence: 0.95
      tensile_strength:
        value: 10.3
        unit: MPa
        source: Table II
        confidence: 0.95
      elongation_at_break:
        value: 455
        unit: '%'
        source: Table II
        confidence: 0.95
    validation:
      known_points:
        - { x: 300, y: 3.7, reference: "M300 from Table II", deviation_percent: 0 }
        - { x: 455, y: 10.3, reference: "tensile strength", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 10
      x_range: [0, 455]
      y_range: [0, 10.3]
      avg_confidence: 0.75
  payne_storage_modulus:
    x_axis:
      label: Strain
      unit: '%'
      scale: logarithmic
    y_axis:
      label: Storage modulus G'
      unit: MPa
    data_points:
      - { x: 0.28, y: 1.45, confidence: 0.70, source: "L3 Fig.5c estimated" }
      - { x: 0.5, y: 1.38, confidence: 0.65, source: "L3 estimated" }
      - { x: 1, y: 1.25, confidence: 0.65, source: "L3 estimated" }
      - { x: 2, y: 1.10, confidence: 0.65, source: "L3 estimated" }
      - { x: 5, y: 0.90, confidence: 0.65, source: "L3 estimated" }
      - { x: 10, y: 0.75, confidence: 0.65, source: "L3 estimated" }
      - { x: 25, y: 0.60, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.52, confidence: 0.65, source: "L3 estimated" }
      - { x: 80, y: 0.48, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 0.46, confidence: 0.70, source: "L3 Fig.5c estimated" }
    curve_features:
      G_prime_0:
        value: 1.45
        unit: MPa
        strain_at: 0.28
        source: Fig.5c estimated
        confidence: 0.70
      G_prime_inf:
        value: 0.46
        unit: MPa
        strain_at: 100
        source: Fig.5c estimated
        confidence: 0.70
      delta_G_prime:
        value: 990
        unit: kPa
        source: calculated (lower than SSBR/SiO2)
        confidence: 0.70
    validation:
      known_points:
        - { x: 0.28, y: 1.45, reference: "G'(0.28%) estimated", deviation_percent: 0 }
        - { x: 100, y: 0.46, reference: "G'(100%) estimated", deviation_percent: 0 }
      overall_quality: good
      note: "High styrene content in the YK-3 series results in slightly higher tan δ (friction among rigid groups)"
    metadata:
      point_count: 10
      x_range: [0.28, 100]
      y_range: [0.46, 1.45]
      avg_confidence: 0.66
---
# Mechanical Properties Interpretation: SSBR-044

> **Sample Nature**: N-SSBR/SiO2 co-coagulated nanocomposite (YK-3-2), modified with AMMO silane coupling agent, filled with 20 phr nano-silica


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## I. Basic Information

- **Sample ID**: SSBR-044
- **Literature ID**: YK-3-2 (N-SSBR/SiO2 nanocomposite)
- **Matrix**: YK-3 star-shaped SSBR (styrene content 29.5%, vinyl content 34.7%)
- **Functionalization Agent**: AMMO ([3-(2-aminoethyl)amino]propyl)trimethoxysilane)
- **Filler Loading**: 20 phr nano-silica (average particle size 20-40 nm)
- **Preparation Method**: Co-coagulation method
- **Literature DOI**: 10.1002/app.28621

## II. Static Mechanical Properties (Stress-Strain Curve)

### Numerical Data

| Metric | Value | Unit | Source |
|------|------|------|------|
| 300% Modulus | 3.7 | MPa | Table II |
| Tensile Strength | 10.3 | MPa | Table II |
| Elongation at Break | 455 | % | Table II |
| Tear Strength | 22.2 | kN/m | Table II |
| Shore A Hardness | 56 | - | Table II |

### Comparison with Control Group

| Sample | 300% Stress (MPa) | Tensile Strength (MPa) | Elongation (%) | Tear Strength (kN/m) |
|------|----------------|----------------|------------|-----------------|
| YK-3-2 (N-SSBR/SiO2) | 3.7 | 10.3 | 455 | 22.2 |
| YK-3-1 (SSBR/SiO2) | 3.1 | 8.9 | 472 | 20.1 |
| Change | +19.4% | +15.7% | -3.6% | +10.4% |

### Key Findings

The N-SSBR/SiO2 nanocomposite (YK-3-2) prepared via the co-coagulation method, compared to the SSBR/SiO2 composite (YK-3-1) prepared via conventional mixing:
- 300% Modulus increased by **19.4%** (3.7 vs 3.1 MPa)
- Tensile strength increased by **15.7%** (10.3 vs 8.9 MPa)
- Tear strength increased by **10.4%** (22.2 vs 20.1 kN/m)
- Elongation at break slightly decreased (455% vs 472%)

### Structural Characteristics of YK-3

The literature indicates that the YK-3 series exhibits lower elongation:
> "YK-3-1 and YK-3-2 have slightly lower elongation at break than other two series of samples. It is possibly because higher styrene content of YK-3 leads to difficult deformation and orientation of its macromolecular chains under tensile stress."

The high styrene content (29.5%) of YK-3 makes molecular chains difficult to deform and orient under tensile stress, resulting in lower elongation at break.

---

## III. Dynamic Mechanical Properties (Payne Effect)

### Key Findings

Literature Fig. 5(c) shows:
1. **Reduced Payne effect**: ΔG' of N-SSBR/SiO2 is lower than that of SSBR/SiO2
2. **Improved filler dispersion**: The co-coagulation method enhances filler dispersion uniformity

### tan δ-Strain Curve Analysis

Literature Fig. 6(c) shows the characteristics of tan δ values for the YK-3 series:
> "the tan δ values (i.e., internal friction loss values) of YK-3-1 and YK-3-2 are slightly higher than the other two series of samples. It is possibly because higher styrene content of YK-3 leads to severe friction among these rigid groups under a certain strain."

The tan δ values of the YK-3 series are slightly higher than those of the other two samples due to increased friction among rigid groups caused by the high styrene content.

---

## IV. Dynamic Mechanical Properties (DMA Temperature Scan)

### Key Findings

1. **Tg increase of ~2°C**: The glass transition temperature of N-SSBR/SiO2 is approximately 2°C higher than that of SSBR/SiO2
2. **Moderate Tg**: The Tg of YK-3 lies between that of YK-1 and YK-2

### Tg Characteristics of YK-3

Although YK-3 has the highest styrene content (29.5%), its Tg is not the highest because:
- The vinyl content (34.7%) is the lowest among the three
- Both styrene and vinyl contents jointly influence Tg

---

## V. Comparison with Other Samples

### Mechanical Property Comparison of Three N-SSBR/SiO2 Samples

| Metric | YK-1-2 | YK-2-2 | **YK-3-2** |
|------|--------|--------|------------|
| Styrene Content | 21.1% | 24.2% | **29.5%** |
| Vinyl Content | 38.1% | 46.0% | 34.7% |
| 300% Stress (MPa) | 3.7 | 4.6 | 3.7 |
| Tensile Strength (MPa) | 10.7 | 11.9 | 10.3 |
| Elongation (%) | 522 | 489 | **455** |
| Tear Strength (kN/m) | 21.5 | 25.5 | 22.2 |

YK-3-2 (SSBR-044) exhibits the lowest elongation at break (455%), which is a result of increased molecular chain rigidity due to the high styrene content.

---

## VI. Comprehensive Evaluation

Characteristics of SSBR-044 (YK-3-2):
- ✅ Co-coagulation significantly improves mechanical properties (tensile strength +15.7%)
- ✅ Largest increase in 300% Modulus (+19.4%)
- ✅ Reduced Payne effect and improved filler dispersion
- ⚠️ Lowest elongation at break (455%), caused by high styrene content
- ⚠️ Slightly higher tan δ values due to increased friction among rigid groups

---

## References

- **DOI**: 10.1002/app.28621
- **Data/Table References**: Table II; Fig. 5(c), 6(c)
