---
sample_id: SSBR-034
test_type: mechanical
data_source: L2
literature_doi: 10.1016/j.cej.2019.04.215
tensile:
  tensile_strength_MPa: null
  elongation_at_break_percent: null
  modulus_100_MPa: null
  modulus_300_MPa: null
dma:
  tan_delta_0C: null
  tan_delta_60C: null
  storage_modulus_25C_MPa: null
payne_effect:
  G_0.28_kPa: null
  G_100_kPa: null
  delta_G_kPa: null
hardness:
  shore_A: null
abrasion:
  din_mm3: null
notes: 'This literature primarily investigates the surface properties of TMPMP/SBR superhydrophobic coatings, rather than traditional mechanical property testing.

  The coating thickness is approximately 5 μm, applied on paper substrates.'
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
    data_points: []
    curve_features:
      modulus_100:
        value: null
        unit: MPa
        source: "Superhydrophobic coating study, no traditional mechanical testing"
        confidence: null
      modulus_300:
        value: null
        unit: MPa
        source: "Superhydrophobic coating study, no traditional mechanical testing"
        confidence: null
      tensile_strength:
        value: null
        unit: MPa
        source: "Superhydrophobic coating study, no traditional mechanical testing"
        confidence: null
      elongation_at_break:
        value: null
        unit: '%'
        source: "Superhydrophobic coating study, no traditional mechanical testing"
        confidence: null
    validation:
      known_points: []
      overall_quality: poor
      quality_note: "Literature 10.1016/j.cej.2019.04.215 focuses on superhydrophobic coating technology and did not conduct traditional mechanical property tests such as tensile or DMA."
    metadata:
      point_count: 0
      x_range: [0, 0]
      y_range: [0, 0]
      avg_confidence: 0
---
# SSBR-034 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Test Overview

Sample SSBR-034 utilizes **trimethylolpropane tris(3-mercaptopropionate) (TMPMP)** to undergo crosslinking reactions with SBR via thiol-ene click chemistry, primarily intended for the preparation of superhydrophobic coatings.

## Research Background

The focus of this study is to utilize TMPMP as a **trifunctional crosslinker** to form a superhydrophobic surface coating on the SBR substrate via UV curing. Unlike studies on the mechanical properties of traditional rubber composites, this literature primarily focuses on the surface properties and durability of the coating.

## Reaction Mechanism

TMPMP contains three mercapto (-SH) groups that can undergo thiol-ene click reactions with the vinyl double bonds on the SBR molecular chains:

```
TMPMP-SH + CH₂=CH- (SBR) → TMPMP-S-CH₂-CH₂- (crosslinking site)
```

## Coating Characteristics

According to the literature report:
- **Coating Thickness**: Approximately 5 μm
- **Crosslinking Density**: Regulated by the TMPMP/SBR ratio
- **Curing Method**: UV radiation-induced radical reaction

## Notes

The research direction for this sample focuses on superhydrophobic coating technology, and no traditional mechanical property tests such as tensile or DMA were conducted. Subsequent analysis will focus on the surface characteristics and wettability of the coating.
