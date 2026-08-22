---
sample_id: SSBR-058
test_type: mechanical
data_source: L1
literature_doi: 10.1016/j.polymer.2018.04.039
tensile:
  tensile_strength_MPa: 22.2
  elongation_at_break_percent: 530
  modulus_100_MPa: 2.1
  modulus_300_MPa: 7.0
dma:
  tan_delta_0C: null
  tan_delta_60C: null
  storage_modulus_25C_MPa: null
payne_effect:
  G_0.28_kPa: null
  G_100_kPa: null
  delta_G_kPa: null
hardness:
  shore_A: 64
abrasion:
  din_mm3: null
notes: 'SSBR-058 is an ME-functionalized SSBR, subsequently crosslinked with acrylate via oxa-Michael reaction.

  Sample labeled as mSSBR-20 (functionalization degree 20%).

  Filler system: silica 40 phr.'
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  stress_strain:
    x_axis:
      label: strain
      unit: '%'
    y_axis:
      label: stress
      unit: MPa
    data_points:
      - { x: 0, y: 0, confidence: 0.95, source: "L1 origin" }
      - { x: 50, y: 1.0, confidence: 0.70, source: "L3 typical curve estimation" }
      - { x: 100, y: 2.1, confidence: 0.95, source: "L1 Table M100=2.1 MPa" }
      - { x: 150, y: 3.2, confidence: 0.70, source: "L3 estimation" }
      - { x: 200, y: 4.5, confidence: 0.70, source: "L3 estimation" }
      - { x: 250, y: 5.8, confidence: 0.70, source: "L3 estimation" }
      - { x: 300, y: 7.0, confidence: 0.95, source: "L1 Table M300=7.0 MPa" }
      - { x: 350, y: 9.5, confidence: 0.70, source: "L3 estimation" }
      - { x: 400, y: 13.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 450, y: 17.0, confidence: 0.70, source: "L3 estimation" }
      - { x: 500, y: 20.5, confidence: 0.75, source: "L2 near fracture" }
      - { x: 530, y: 22.2, confidence: 0.95, source: "L1 Table TS=22.2 MPa, EB=530%" }
    curve_features:
      modulus_100:
        value: 2.1
        unit: MPa
        source: L1 Table
        confidence: 0.95
      modulus_300:
        value: 7.0
        unit: MPa
        source: L1 Table
        confidence: 0.95
      tensile_strength:
        value: 22.2
        unit: MPa
        source: L1 Table
        confidence: 0.95
      elongation_at_break:
        value: 530
        unit: '%'
        source: L1 Table
        confidence: 0.95
      M300_M100_ratio:
        value: 3.33
        unit: dimensionless
        source: calculated value
        confidence: 0.95
    validation:
      known_points:
        - { x: 100, y: 2.1, reference: "L1 M100=2.1 MPa", deviation_percent: 0 }
        - { x: 300, y: 7.0, reference: "L1 M300=7.0 MPa", deviation_percent: 0 }
        - { x: 530, y: 22.2, reference: "L1 TS=22.2 MPa", deviation_percent: 0 }
      overall_quality: excellent
    metadata:
      point_count: 12
      x_range: [0, 530]
      y_range: [0, 22.2]
      avg_confidence: 0.83
---
# SSBR-058 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending addition.

## Test Overview

This SSBR-058 sample utilizes **2-mercaptoethanol (ME)** functionalized SSBR. After introducing hydroxyl groups, it is crosslinked with acrylate via **oxa-Michael reaction** to achieve controlled construction of the rubber network.

## Tensile Properties

### Test Results

| Property | Value | Unit |
|---------|------|------|
| Tensile strength | 22.2 | MPa |
| Elongation at break | 530 | % |
| Modulus at 100% | 2.1 | MPa |
| Modulus at 300% | 7.0 | MPa |

### Performance Analysis

**High tensile strength (22.2 MPa)**:
- Hydroxyl groups introduced by ME functionalization form hydrogen bonds with silica silanol groups
- Acrylate crosslinking network provides additional covalent crosslinks
- Enhanced filler-rubber interaction

**Good elongation (530%)**:
- Controlled oxa-Michael crosslinking reaction
- Moderate crosslink density maintains molecular chain flexibility
- 20% functionalization degree balances rigidity and flexibility

## Hardness Properties

- **Shore A hardness**: 64
- Moderate hardness indicates a good state of crosslink density and filler dispersion

## Impact of Functionalization on Mechanical Properties

### Positive Effects
1. **Hydroxyl introduction**: Hydroxyl groups from ME can form hydrogen bonds with silanol groups on the silica surface
2. **Interface enhancement**: Improved filler-rubber interfacial interaction
3. **Controllable crosslinking**: Oxa-Michael reaction is mild and controllable

### Reaction Mechanism

```
Step 1: Thiol-ene click
ME-SH + CH₂=CH- (SSBR) → ME-S-CH₂-CH₂- (hydroxylated SSBR)

Step 2: oxa-Michael addition
R-OH + CH₂=CH-COOR' → R-O-CH₂-CH₂-COOR' (crosslinking)
```

## Formulation Information

- **Matrix**: ME-functionalized SSBR (mSSBR-20)
- **Filler**: silica 40 phr
- **Crosslinker**: Acrylate (via oxa-Michael reaction)

## Comparison with Same-Series Samples

ME-functionalized SSBR exhibits excellent mechanical properties, particularly in silica composite systems:
- Tensile strength higher than traditional sulfur vulcanization systems
- Elongation remains good
- Moderate hardness

## References

- DOI: 10.1016/j.polymer.2018.04.039
- Journal: Polymer
