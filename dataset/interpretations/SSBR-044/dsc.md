---
sample_id: SSBR-044
interpretation_type: dsc
source_figure: Fig.3, Fig.4
source_doi: 10.1002/app.28621
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg_dsc:
    value: null
    unit: ℃
    source: Literature used DMTA to measure Tg; DSC data not provided
  tg_dmta:
    value: null
    unit: ℃
    source: Fig.3 and Fig.4 only provide curve plots without specific numerical values
  tg_shift_vs_pure:
    value: '+2'
    unit: ℃
    description: Coagulated rubber Tg is 2℃ higher than that of pure SSBR
    source: Main text of the literature
  tg_shift_vs_blend:
    value: '+2'
    unit: ℃
    description: N-SSBR/SiO2 composite Tg is 2℃ higher than that of SSBR/SiO2
    source: Main text of the literature
  styrene_effect: Highest styrene content, but Tg is not the highest
skill_version: '2.0'
curves:
  dsc_heat_flow:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: Heat Flow
      unit: mW/mg
      direction: exo_up
    data_points: []
    curve_features:
      Tg:
        onset: null
        midpoint: null
        endpoint: null
        unit: °C
        source: "Literature used DMTA for measurement; specific Tg values not given, only relative changes provided"
      Tg_shift:
        value: +2
        unit: °C
        reference: "vs SSBR/SiO2"
        source: Main text of the literature
      styrene_effect:
        note: "YK-3 has the highest styrene content (29.5%) but medium Tg, and the lowest vinyl content (34.7%)"
      glass_transition_width:
        value: null
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: acceptable
      note: "No independent DSC curves; Tg derived from DMTA"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# Thermal Property Interpretation: SSBR-044

> **Sample Nature**: N-SSBR/SiO2 coagulated nanocomposite (YK-3-2), modified with AMMO silane coupling agent


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data to be supplemented.

## 1. Basic Information

- **Sample ID**: SSBR-044
- **Literature ID**: YK-3-2 (N-SSBR/SiO2 nanocomposite)
- **Matrix**: YK-3 star-shaped SSBR (styrene content 29.5%, vinyl content 34.7%)
- **Test Method**: DMTA (Dynamic Mechanical Thermal Analysis)
- **Test Conditions**: Rectangular tensile mode, 1 Hz, heating rate 3℃/min, temperature range -100℃ ~ 100℃
- **Literature DOI**: 10.1002/app.28621

## 2. Glass Transition Temperature (Tg)

### Key Findings

The literature explicitly states:
> "Either the glass-transition temperatures of SSBR or those of SSBR filled with 20 phr organically modified silica are **2°C lower** than those of N-SSBR and N-SSBR filled with the same amount of silica, respectively."

| Material Type | Relative Tg Change |
|---------|-------------|
| Pure SSBR (YK-3) → Coagulated Rubber (YK-3-0) | +2℃ |
| SSBR/SiO2 (YK-3-1) → N-SSBR/SiO2 (YK-3-2) | +2℃ |

### Tg Characteristics of YK-3

YK-3 possesses the highest styrene content (29.5%), yet its Tg is not the highest among the three samples.

The literature indicates that styrene content is an important influencing factor for Tg:
> "The glass-transition temperature of YK-1 with lowest styrene content is the lowest, thus the styrene content is an important influencing factor of glass-transition temperature."

However, the Tg of YK-2 (styrene 24.2%, vinyl 46.0%) is higher than that of YK-3 (styrene 29.5%, vinyl 34.7%), indicating that **vinyl content** may have a more significant impact on Tg.

## 3. DMTA Curve Characteristics

### Storage Modulus (G') Changes

Figure 3(c) in the literature shows the G' characteristics of the YK-3 series:

In the coagulated rubber (YK-3-0):
> "For the composite (YK-3-0) which contains 7% silica, its G' value is larger than that of YK-3 with an increment of 22-26% in the region of glassy state, and with an increment of 21-32% in the region of high-elastic state."

The G' value of YK-3-0 is significantly higher than that of pure YK-3 rubber across all temperature regions:
- Glassy state: +22-26%
- High-elastic state: +21-32%

This is because the silica content (7 phr) in YK-3-0 is higher than that in YK-1-0 and YK-2-0 (3 phr).

### tan δ Peak Characteristics

1. **Decreased tan δ peak height**: Indicates reduced internal friction loss
2. **Reduced tan δ peak area**: Indicates lower friction loss during the molecular chain unfreezing process

## 4. Dynamic Friction Characteristics

### tan δ under High Strain

Figure 6 in the literature points out the special behavior of the YK-3 series:
> "the tan δ values (i.e., internal friction loss values) of YK-3-1 and YK-3-2 are slightly higher than the other two series of samples. It is possibly because higher styrene content of YK-3 leads to severe friction among these rigid groups under a certain strain."

The tan δ values for the YK-3 series during strain sweeps are slightly higher due to:
- High styrene content (29.5%)
- Increased friction among rigid styrene groups

## 5. Tg Comparison of the Three Samples

### Relationship Between Structural Parameters and Tg

| Sample | Styrene Content | Vinyl Content | Relative Tg Magnitude |
|------|-----------|-----------|-------------|
| YK-1 Series | 21.1% | 38.1% | Lowest |
| YK-2 Series | 24.2% | **46.0%** | **Highest** |
| **YK-3 Series** | **29.5%** | 34.7% | **Medium** |

### Combined Influence of Styrene and Vinyl

Although YK-3 has the highest styrene content, its Tg is not the highest, indicating that:
1. Vinyl content may contribute more significantly to Tg
2. The vinyl content of YK-3 (34.7%) is the lowest among the three
3. Tg is jointly determined by both styrene and vinyl contents

## 6. Specificity of Coagulated Rubber YK-3-0

Differences between YK-3-0 and the other two coagulated rubbers:
- **Higher silica content**: 7 phr (vs 3 phr)
- **More significant G' enhancement**: Glassy state +22-26%, high-elastic state +21-32%
- **Slightly lower randomness**: 91.5% (vs 100%)

Table I in the literature shows that the randomness of YK-3 is 91.5%, indicating the presence of some blocky styrene sequences.

## 7. Comprehensive Evaluation

Thermal property characteristics of SSBR-044 (YK-3-2):
- ✅ Tg increased by 2℃ (compared to SSBR/SiO2 composite)
- ⚠️ Tg is not the highest, despite having the highest styrene content
- ⚠️ Slightly higher tan δ under high strain (rigid group friction)
- ✅ Reduced tan δ peak area, indicating lower internal friction loss

---

## Literature Source

- **DOI**: 10.1002/app.28621
- **Figure Reference**: Fig.3(c) (raw rubber and coagulated rubber), Fig.4 (nanocomposites)
