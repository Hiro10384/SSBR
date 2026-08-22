---
sample_id: SSBR-042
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
    source: Literature used DMTA to measure Tg; DSC data not provided.
  tg_dmta:
    value: null
    unit: ℃
    source: Figs. 3 and 4 only provide curve plots; specific numerical values are not given.
  tg_shift_vs_pure:
    value: '+2'
    unit: ℃
    description: Co-coagulated rubber Tg is 2℃ higher than that of pure SSBR.
    source: Main text of the literature
  tg_shift_vs_blend:
    value: '+2'
    unit: ℃
    description: N-SSBR/SiO2 composite Tg is 2℃ higher than that of SSBR/SiO2.
    source: Main text of the literature
skill_version: '2.0'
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
        onset: null
        midpoint: null
        endpoint: null
        unit: °C
        source: "Literature used DMTA for measurement; specific Tg values not given, only relative changes provided."
      Tg_shift:
        value: +2
        unit: °C
        reference: "vs SSBR/SiO2"
        source: Main text of the literature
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
      note: "No independent DSC curves; Tg data from DMTA; literature only provides relative changes (+2°C vs SSBR/SiO2)"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# Thermal Property Interpretation: SSBR-042

> **Sample Nature**: N-SSBR/SiO2 co-coagulated nanocomposite (YK-1-2), modified with AMMO silane coupling agent


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-042
- **Literature ID**: YK-1-2 (N-SSBR/SiO2 nanocomposite)
- **Matrix**: YK-1 star-shaped SSBR (styrene content 21.1%, vinyl content 38.1%)
- **Test Method**: DMTA (Dynamic Mechanical Thermal Analysis)
- **Test Conditions**: Rectangular tensile mode, 1 Hz, heating rate 3℃/min, temperature range -100℃ ~ 100℃
- **Literature DOI**: 10.1002/app.28621

## 2. Glass Transition Temperature (Tg)

### Key Findings

The literature explicitly states:
> "Either the glass-transition temperatures of SSBR or those of SSBR filled with 20 phr organically modified silica are **2°C lower** than those of N-SSBR and N-SSBR filled with the same amount of silica, respectively."

| Material Type | Relative Tg Change |
|---------------|--------------------|
| Pure SSBR (YK-1) → Co-coagulated Rubber (YK-1-0) | +2℃ |
| SSBR/SiO2 (YK-1-1) → N-SSBR/SiO2 (YK-1-2) | +2℃ |

### Mechanism Analysis

Reasons for the Tg increase:
> "The stronger adsorption between the organically modified nanosilica particles and macromolecular chains results in the lower flexibility of the macromolecular chains and higher glass-transition temperature of rubber."

1. **Strong adsorption between nano-silica and polymer chains**
2. **Reduced flexibility of molecular chains**
3. **Restricted segmental motion**

## 3. DMTA Curve Characteristics

### Storage Modulus (G') Variation

Figure 4 in the literature shows:
> "N-SSBR filled with the same amount of silica exhibit slightly higher G' values in glassy state"

| Temperature Region | N-SSBR/SiO2 vs SSBR/SiO2 |
|--------------------|--------------------------|
| Glassy State       | Slightly higher G'       |
| Glass Transition Region | G' significantly increased by 20–120% |
| Rubbery State      | Similar or slightly higher G' |

### tan δ Peak Characteristics

The literature points out:
> "compared with the corresponding pure rubbers, the values of tan δ peak height of the co-coagulated rubbers in the region of glass-transition all drop and the values of peak area reduce."

1. **Decreased tan δ peak height**: Indicates reduced internal friction loss
2. **Reduced tan δ peak area**: Indicates lower friction loss during molecular chain unfreezing
3. **Broadened glass transition region**: Indicates enhanced filler-polymer interfacial interaction

## 4. Tire Performance Related Indicators

### 0°C tan δ (Wet Grip Indicator)

Figure 4 in the literature indicates:
> "tan δ values of N-SSBR/SiO2 nanocomposites are higher to some extent than those of corresponding SSBR/SiO2 nanocomposites at 0°C, thus the N-SSBR/SiO2 nanocomposites exhibit the better performance of wet-skid resistance."

The tan δ value of N-SSBR/SiO2 at 0°C is slightly higher than that of SSBR/SiO2, indicating:
- ✅ **Improved wet grip performance**

### 60°C tan δ (Rolling Resistance Indicator)

Figure 6 in the literature shows that N-SSBR/SiO2 exhibits lower tan δ values under high strain, indicating:
- ✅ **Lower internal friction loss**
- ✅ **Conducive to reducing rolling resistance**

## 5. Factors Influencing Tg of YK-1 Series Samples

### Structural Parameters

| Parameter | YK-1 | Effect on Tg |
|-----------|------|--------------|
| Styrene Content | 21.1% | Lowest, relatively lower Tg |
| Vinyl Content | 38.1% | Moderate |
| Molecular Weight (Mn) | 25.8×10⁴ | Lowest |

The literature also notes:
> "The glass-transition temperature of YK-1 with lowest styrene content is the lowest, thus the styrene content is an important influencing factor of glass-transition temperature."

Styrene content is a significant factor influencing Tg; YK-1 possesses the lowest Tg due to its minimum styrene content.

## 6. Comprehensive Evaluation

Thermal property characteristics of the YK-1-2 sample prepared by co-coagulation:
- ✅ Tg increased by 2℃, indicating enhanced filler-polymer interfacial interaction
- ✅ Reduced tan δ peak area, indicating lower internal friction loss
- ✅ Slightly higher 0°C tan δ, indicating improved wet grip performance
- ✅ Increased glassy state G', indicating enhanced rigidity

---

## Literature Source

- **DOI**: 10.1002/app.28621
- **Figure Citation**: Fig. 3 (raw rubber and co-coagulated rubber), Fig. 4 (nanocomposites)
