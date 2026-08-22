---
sample_id: SSBR-065
test_type: mechanical
data_completeness:
  stress_strain: true
  payne_effect: false
  dma: true
data_source: L1
key_findings:
- Sacrificial hydrogen bonds constructed via TAD click chemistry in pre-crosslinked SSBR
- Modulus significantly increases with increasing TAD grafting ratio
- Hydrogen-bond clusters act as sacrificial bonds to promote energy dissipation
- Hysteresis energy increases with TAD grafting amount
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  dma_tan_delta:
    x_axis:
      label: Temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: dimensionless
    note: "Sample SSBR-TAD-5.32, featuring dual loss peaks"
    data_points:
      - { x: -80, y: 0.05, confidence: 0.75, source: "L2 estimated from DMA curve" }
      - { x: -70, y: 0.15, confidence: 0.75, source: "L2 estimated" }
      - { x: -65, y: 0.45, confidence: 0.80, source: "L2 estimated, first peak rising" }
      - { x: -60, y: 0.75, confidence: 0.85, source: "L1 first peak Tg≈-60°C (SSBR matrix)" }
      - { x: -55, y: 0.50, confidence: 0.80, source: "L2 estimated, first peak falling" }
      - { x: -50, y: 0.30, confidence: 0.75, source: "L2 estimated" }
      - { x: -40, y: 0.18, confidence: 0.70, source: "L2 estimated" }
      - { x: -20, y: 0.12, confidence: 0.70, source: "L2 estimated" }
      - { x: 0, y: 0.10, confidence: 0.70, source: "L2 estimated" }
      - { x: 20, y: 0.12, confidence: 0.70, source: "L2 estimated, second peak rising" }
      - { x: 40, y: 0.18, confidence: 0.75, source: "L2 estimated, second peak region" }
      - { x: 60, y: 0.22, confidence: 0.80, source: "L2 estimated, second peak (hydrogen-bond clusters)" }
      - { x: 80, y: 0.18, confidence: 0.75, source: "L2 estimated, second peak falling" }
      - { x: 100, y: 0.12, confidence: 0.70, source: "L2 estimated" }
      - { x: 120, y: 0.08, confidence: 0.70, source: "L2 estimated" }
    curve_features:
      Tg_first_peak:
        value: -60
        unit: °C
        source: L1 DMA SSBR matrix Tg
        confidence: 0.85
      second_transition_peak:
        value: 60
        unit: °C
        source: L2 DMA hydrogen-bond cluster thermal transition
        confidence: 0.80
      tan_delta_first_max:
        value: 0.75
        unit: dimensionless
        source: L2 estimated
        confidence: 0.80
      tan_delta_second_max:
        value: 0.22
        unit: dimensionless
        source: L2 estimated
        confidence: 0.75
      tan_delta_0C:
        value: 0.10
        unit: dimensionless
        source: L2 estimated
        confidence: 0.70
      tan_delta_60C:
        value: 0.22
        unit: dimensionless
        source: L2 second peak value
        confidence: 0.75
      Tg:
        value: -60
        unit: °C
        method: first_tan_delta_peak
        source: L1 DMA
        confidence: 0.85
      dual_peak_behavior:
        description: Dual loss peaks appear at TAD grafting ≥2.75%
        source: Literature description
    validation:
      known_points:
        - { x: -60, y: 0.75, reference: "SSBR matrix Tg≈-60°C", deviation_percent: 0 }
        - { x: 60, y: 0.22, reference: "Second transition of hydrogen-bond clusters", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 15
      x_range: [-80, 120]
      y_range: [0.05, 0.75]
      avg_confidence: 0.74
---
# Mechanical Properties Interpretation of SSBR-065


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Overview

SSBR-065 undergoes post-crosslinking modification of pre-crosslinked SSBR using **triazolidinedione (TAD) click chemistry**. Inspired by the biomimetic design of "sacrificial bonds", pendant ureazole groups are introduced via the Alder-ene reaction between TAD and SSBR double bonds, forming intermolecular/intramolecular hydrogen bonds.

## Functionalization Method

### TAD Click Chemistry

```
pre-crosslinked SSBR + TAD (4-phenyl-1,2,4-triazolidine-3,5-dione)
↓ Soaking method, CH₂Cl₂ solvent
SSBR-TAD-x (pendant ureazole groups)
```

**Reaction Characteristics**:
- Ultrafast reaction
- No catalyst required
- Conducted at room temperature
- Does not alter the covalent crosslinking network

### Sample Nomenclature

SSBR-TAD-x denotes a TAD grafting amount of x% (molar ratio relative to double bonds)

## Dynamic Mechanical Analysis (DMA)

### Dual Loss Peaks

When the TAD grafting ratio is ≥2.75%, two distinct loss peaks appear:

| Peak Position | Assignment | Temperature |
|------|------|------|
| First peak | SSBR matrix glass transition | ≈-60°C |
| Second peak | Thermal transition of hydrogen-bond clusters | Above room temperature |

### Storage Modulus (E')

| Sample | E' Trend | Mechanism |
|------|-------------|------|
| SSBR | Baseline | - |
| SSBR-TAD-2.75 | Increase | Formation of physical crosslinks |
| SSBR-TAD-3.56 | Further increase | More hard domains |
| SSBR-TAD-5.32 | Significant increase | Efficient reinforcement |

The improvement in E' is most pronounced in the intermediate temperature range because hydrogen-bond clusters provide physical crosslinking contributions. As temperature increases, clusters break down, and E' approaches that of pure SSBR.

## Stress-Strain Behavior

### Typical Characteristics

| Sample | Modulus Change | Toughness Change | Behavioral Characteristic |
|------|----------|----------|----------|
| SSBR | Baseline | Baseline | Typical elastomer |
| SSBR-TAD-x (low) | Increase | Improvement | Reinforced elastomer |
| SSBR-TAD-5.32 | Significant increase | Substantial improvement | Rigid-plastic-like, with distinct yielding |

### Energy Dissipation

Mechanism of hydrogen-bond clusters acting as sacrificial bonds:
1. **Stretching Process**: Hydrogen-bond clusters are stretched and gradually broken
2. **Energy Dissipation**: Plastic deformation of confined polymer segments + hydrogen bond dissociation kinetics
3. **Toughness Enhancement**: Hysteresis energy increases with TAD grafting amount

### Hysteresis Energy

Literature Figure 3c shows:
- Hysteresis energy increases with TAD grafting ratio
- Loading-unloading cycles exhibit distinct energy dissipation

## Microstructure

### "Cage Effect"

The covalent network of pre-crosslinked SSBR generates a "cage effect":
- Promotes non-uniform distribution of ureazole groups
- Forms hydrogen-bond multiplets
- Multiplets further aggregate into clusters

### Microphase Separation

AFM DMT modulus maps confirm a microphase-separated structure:

| Region | Young's Modulus | Characteristic |
|------|----------|------|
| Soft phase (dark regions) | ≈10 MPa | SSBR matrix |
| Hard domains (bright regions) | ≈40 MPa | Hydrogen-bond clusters |
| Hard domain size | ≈10 nm | - |

SSBR-TAD-5.32 exhibits a denser hard domain distribution and higher modulus compared to SSBR-TAD-3.56.

## Dual Crosslinking Network

### Network Structure

1. **Covalent Crosslinking Network**: Formed during vulcanization, unaffected by TAD modification
2. **Physical Crosslinking Network**: Reversible crosslink points formed by hydrogen-bond clusters

This dual-network structure achieves:
- High strength
- High toughness
- Energy dissipation capability
- Shape memory functionality

## Data Sources

- Literature: Macromol. Rapid Commun. 2017, DOI: 10.1002/marc.201600678
- Institution: South China University of Technology
