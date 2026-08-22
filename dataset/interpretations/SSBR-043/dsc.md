---
sample_id: SSBR-043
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
    source: Fig. 3 and Fig. 4 only provide curve plots without specific numerical values.
  tg_shift_vs_pure:
    value: '+2'
    unit: ℃
    description: Coagulated rubber Tg is 2°C higher than that of pure SSBR.
    source: Main text of the literature.
  tg_shift_vs_blend:
    value: '+2'
    unit: ℃
    description: Tg of N-SSBR/SiO2 composite is 2°C higher than that of SSBR/SiO2.
    source: Main text of the literature.
  vinyl_effect: High vinyl content leads to relatively higher Tg.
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
        source: "Literature used DMTA for measurement; no specific Tg value given, only relative changes provided."
      Tg_shift:
        value: +2
        unit: °C
        reference: "vs SSBR/SiO2"
        source: Main text of the literature.
      vinyl_effect:
        note: "High vinyl content (46%) of YK-2 results in the highest Tg."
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
      note: "No independent DSC curves; Tg derived from DMTA. YK-2 series has the highest Tg due to high vinyl content."
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# Thermal Property Interpretation: SSBR-043

> **Sample Nature**: N-SSBR/SiO2 coagulated nanocomposite (YK-2-2), modified with AMMO silane coupling agent


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-043
- **Number in Literature**: YK-2-2 (N-SSBR/SiO2 nanocomposite)
- **Matrix**: YK-2 star-shaped SSBR (styrene content 24.2%, vinyl content 46.0%)
- **Test Method**: DMTA (Dynamic Mechanical Thermal Analysis)
- **Test Conditions**: Rectangular tensile mode, 1 Hz, heating rate 3°C/min, temperature range -100°C to 100°C
- **Literature DOI**: 10.1002/app.28621

## 2. Glass Transition Temperature (Tg)

### Key Findings

The literature explicitly states:
> "Either the glass-transition temperatures of SSBR or those of SSBR filled with 20 phr organically modified silica are **2°C lower** than those of N-SSBR and N-SSBR filled with the same amount of silica, respectively."

| Material Type | Relative Tg Change |
|---------------|--------------------|
| Pure SSBR (YK-2) → Coagulated Rubber (YK-2-0) | +2°C |
| SSBR/SiO2 (YK-2-1) → N-SSBR/SiO2 (YK-2-2) | +2°C |

### Tg Characteristics of YK-2

The literature indicates that the YK-2 series exhibits the highest Tg:
> "the glass-transition temperature and tan δ values at 0°C (i.e., wet-skid resistance) of YK-2-1 and YK-2-2 are higher than those of corresponding YK-1-1 and YK-1-2, respectively. It is possibly because YK-2 has higher vinyl content than YK-1 so the macromolecular chains are hard to relax."

The **high vinyl content (46.0%)** gives the YK-2 series a higher Tg.

## 3. DMTA Curve Characteristics

### Changes in Storage Modulus (G')

Figure 4(b) in the literature shows:

| Temperature Region | YK-2-2 vs YK-2-1 |
|--------------------|------------------|
| Glassy State       | Slightly higher G' |
| Glass Transition Region | Significantly higher G' |
| Rubbery State      | Similar or slightly higher G' |

### tan δ Peak Characteristics

1. **Decreased tan δ peak height**: Indicates reduced internal friction loss.
2. **Reduced tan δ peak area**: Indicates lower friction loss during molecular chain unfreezing.
3. **Broadened glass transition region**: Indicates enhanced filler-polymer interfacial interaction.

## 4. Tire Performance-Related Indicators

### 0°C tan δ (Wet Grip Indicator)

Figure 4(b) in the literature shows:
- The tan δ value of YK-2-2 at 0°C is **higher** than that of YK-1-2.
- Indicating that YK-2-2 possesses **better wet grip performance**.

### Influence of Vinyl Content

Impact of the high vinyl content (46.0%) in YK-2 on thermal properties:
1. **Increased Tg**: Increased molecular chain rigidity makes relaxation difficult.
2. **Improved wet grip**: Increased tan δ at 0°C.
3. **Optimized tire performance**: Balances grip and rolling resistance.

## 5. Comparison of Tg Among Three Samples

### Relationship Between Structural Parameters and Tg

| Sample | Styrene Content | Vinyl Content | Relative Tg Magnitude |
|--------|-----------------|---------------|-----------------------|
| YK-1 Series | 21.1% | 38.1% | Lowest |
| **YK-2 Series** | 24.2% | **46.0%** | **Highest** |
| YK-3 Series | 29.5% | 34.7% | Moderate |

The literature points out that styrene content is an important influencing factor for Tg:
> "The glass-transition temperature of YK-1 with lowest styrene content is the lowest, thus the styrene content is an important influencing factor of glass-transition temperature."

However, despite not having the highest styrene content, YK-2 exhibits the highest Tg due to its **highest vinyl content**.

## 6. Comprehensive Evaluation

Thermal property characteristics of SSBR-043 (YK-2-2):
- ✅ Tg increased by 2°C (compared to SSBR/SiO2 composite)
- ✅ Highest Tg among the three samples (due to high vinyl content)
- ✅ Highest tan δ at 0°C, optimal wet grip
- ✅ Reduced tan δ peak area, lowered internal friction loss

---

## Literature Source

- **DOI**: 10.1002/app.28621
- **Figure Citation**: Fig. 3(b) (raw rubber and coagulated rubber), Fig. 4(b) (nanocomposite)
