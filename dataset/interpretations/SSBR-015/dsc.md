---
sample_id: SSBR-015
interpretation_type: dsc
source_figure: Fig.3, Fig.12
source_doi: 10.1021/acs.iecr.6b02259
skill_used: ssbr-dsc-interpretation
created_at: 2026-03-18
updated_at: '2026-03-31'
data:
  tg_dsc:
    value: null
    unit: ℃
    source: Fig. 3 shows the Tg curve but does not provide specific values
  tan_delta_0c:
    description: Increases with increasing DPES content
    source: Fig.12, Table S5
  tan_delta_60c:
    description: Decreases by 30.8% compared to SBDR-0
    source: Fig.12, Table S5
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
        source: "Fig. 3 (curve plot only, no specific values)"
        confidence: null
        note: "The Tg curves of the three SBDR samples are closely positioned with no significant differences"
      glass_transition_width:
        value: null
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: "poor"
      note: "Literature Fig. 3 provides a DSC curve plot but does not annotate specific Tg values"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# Thermal Property Interpretation: SSBR-015

> **Sample Nature**: DPES-functionalized SSBR/carbon black composite (SBDR-5), 5.1 wt% DPES content


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data awaits supplementation.

## 1. Basic Information

- **Sample ID**: SSBR-015
- **Literature Designation**: SBDR-5 / CB/SBDR-5 vulcanizate
- **Matrix**: Solution-polymerized styrene-butadiene-DPES copolymer
- **Testing Methods**: DSC (Fig.3) and DMTA (Fig.12)
- **Literature DOI**: 10.1021/acs.iecr.6b02259

## 2. Glass Transition Temperature (Tg)

### DSC Test Results (Fig.3)

Literature Fig. 3 displays the DSC curves of SBDR-0, SBDR-2, and SBDR-5:
> "the DSC curves of SBDR displayed in Figure 3 show only one glass transition temperature, providing further evidence of the random distribution of monomers along the SBDR chain."

Key Findings:
1. **Single Tg**: All SBDR samples exhibit only one glass transition temperature
2. **Random Distribution**: The single Tg confirms the random distribution of the three monomers (Bd, St, DPES) along the polymer chain
3. **No Phase Separation**: The introduction of DPES did not induce microphase separation

### Tg Trend

The literature does not provide specific Tg values, but from Fig. 3 it can be observed that the increase in DPES content has a minimal effect on Tg, with the Tg curves of the three samples being closely positioned.

## 3. Dynamic Mechanical Thermal Analysis (DMTA)

### Testing Conditions

- **Instrument**: VA 3000 Dynamic Mechanical Thermal Analyzer (01 dB-Metravib)
- **Mode**: Tensile mode
- **Frequency**: 1 Hz
- **Temperature Range**: -80℃ ~ 80℃
- **Heating Rate**: 3℃/min
- **Strain**: 0.02%

### tan δ Temperature Scan Results (Fig.12)

Literature Fig. 12 displays the tan δ-temperature curves of the CB/SBDR vulcanizates.

## 4. Tire Performance Indicators

### 0℃ tan δ (Wet Grip Indicator)

Literature states:
> "the value of the loss factor at 0 °C for SBDR vulcanizates increased with an increase in DPES content, indicating that the functionalization of a rubber matrix by introducing DPES groups along its backbone improves wet skid resistance."

The tan δ value of CB/SBDR-5 at 0℃ **increases**, indicating:
- ✅ **Improved wet grip**

### 60℃ tan δ (Rolling Resistance Indicator)

Literature states:
> "The values of the loss factor at 60 °C for SBDR-2 and SBDR-5 vulcanizates were lower than that of SBDR-0, suggesting lowered rolling resistance."

Specific data (Table S5):
> "1.9 wt % and 5.1 wt % DPES in SBDR led to **18.3%** and **30.8%** decreases in the value of tanδ at 60 °C, respectively."

| Sample | DPES Content | 60℃ tan δ Change |
|------|----------|----------------|
| CB/SBDR-0 | 0% | Baseline |
| CB/SBDR-2 | 1.9% | -18.3% |
| **CB/SBDR-5** | **5.1%** | **-30.8%** |

The 60℃ tan δ of CB/SBDR-5 decreases by **30.8%**, indicating:
- ✅ **Significantly reduced rolling resistance**

### Mechanism Analysis

Literature explains the mechanism behind the tan δ changes:
> "This observation can be attributed to the strengthened interaction between CB and the DPES-functionalized rubber matrix as a result of the formation of covalent bonds. The strong interaction between CB and the rubber matrix lowered the mobility of the rubber chain and improved CB dispersion."

1. **Covalent Bond Interface**: DPES forms covalent bonds with carbon black
2. **Restricted Polymer Chain Mobility**: Interfacial interactions restrict the mobility of rubber chains
3. **Improved Filler Dispersion**: Carbon black dispersion becomes more uniform

## 5. Summary of Tire Application Performance

| Performance Indicator | CB/SBDR-5 Performance | Significance for Tires |
|---------|---------------|--------------|
| 0℃ tan δ | ↑ Increased | ✅ Improved wet grip |
| 60℃ tan δ | ↓ Decreased by 30.8% | ✅ Reduced rolling resistance |

Literature conclusion:
> "In particular, the introduction of DPES into a rubber matrix will be favorable for higher wet skid resistance and lower rolling resistance, indicating great potential for application in the tread rubber of green tires."

DPES-functionalized SSBR simultaneously achieves **higher wet grip** and **lower rolling resistance**, making it an ideal tread material for green tires.

## 6. Comprehensive Evaluation

Thermal property characteristics of SSBR-015 (CB/SBDR-5):
- ✅ Single Tg, indicating a random copolymer structure
- ✅ Increased 0℃ tan δ, improved wet grip
- ✅ Decreased 60℃ tan δ by 30.8%, significantly reduced rolling resistance
- ✅ Suitable for green tire tread materials

---

## Literature Source

- **DOI**: 10.1021/acs.iecr.6b02259
- **Figure References**: Fig.3 (DSC), Fig.12 (DMTA); Table S5
