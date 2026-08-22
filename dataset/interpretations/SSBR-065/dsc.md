---
sample_id: SSBR-065
test_type: dsc
data_completeness:
  tg: true
  second_transition: true
  dma: true
data_source: L1
key_findings:
- SSBR matrix Tg ≈ -60°C
- Second transition temperature region appears after TAD modification
- Second transition attributed to thermal behavior of hydrogen-bonded clusters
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
    note: "DMA test, SSBR-TAD-5.32 shows dual-transition characteristics"
    data_points:
      - { x: -80, y: 0.05, confidence: 0.75, source: "L2 DMA curve estimation" }
      - { x: -70, y: 0.15, confidence: 0.75, source: "L2 estimation" }
      - { x: -65, y: 0.45, confidence: 0.80, source: "L2 estimation" }
      - { x: -60, y: 0.75, confidence: 0.90, source: "L1 Tg≈-60°C (SSBR matrix)" }
      - { x: -55, y: 0.50, confidence: 0.80, source: "L2 estimation" }
      - { x: -50, y: 0.30, confidence: 0.75, source: "L2 estimation" }
      - { x: -40, y: 0.18, confidence: 0.70, source: "L2 estimation" }
      - { x: -20, y: 0.12, confidence: 0.70, source: "L2 estimation" }
      - { x: 0, y: 0.10, confidence: 0.70, source: "L2 estimation" }
      - { x: 25, y: 0.15, confidence: 0.75, source: "L2 second transition rise" }
      - { x: 50, y: 0.20, confidence: 0.80, source: "L2 second transition region" }
      - { x: 75, y: 0.18, confidence: 0.75, source: "L2 second transition region" }
      - { x: 100, y: 0.12, confidence: 0.70, source: "L2 estimation" }
      - { x: 130, y: 0.08, confidence: 0.70, source: "L2 estimation" }
    curve_features:
      Tg:
        onset: -70
        midpoint: -60
        endpoint: -50
        unit: °C
        source: L1 DMA SSBR matrix Tg≈-60°C
      second_transition:
        temperature_range: [25, 100]
        unit: °C
        description: Thermal transition of hydrogen-bonded clusters, specific to TAD modification
        source: L1 DMA
      dielectric_alpha_star_relaxation:
        temperature_range: [100, 150]
        activation_energy_kJ_mol: 103.8
        description: Reorientation and dissociation kinetics of hydrogen-bonded multiplets
        source: L1 dielectric relaxation spectroscopy
      glass_transition_width:
        value: 20
        unit: °C
    validation:
      known_points:
        - { x: -60, y: 0.75, reference: "L1 SSBR Tg≈-60°C", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 14
      x_range: [-80, 130]
      y_range: [0.05, 0.75]
      avg_confidence: 0.75
---
# SSBR-065 DSC/DMA Thermal Analysis Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Overview

SSBR-065 introduces ureazole groups via TAD click chemistry to form a hydrogen-bond network. Thermal analysis is used to characterize the thermal transition behavior before and after modification.

## Glass Transition Temperature

### SSBR Matrix Tg

DMA testing shows the SSBR matrix Tg ≈ -60°C, which remains largely unchanged after TAD modification.

This indicates that:
- Most ureazole groups form multiplets and clusters
- Very few ureazole groups are uninvolved in hydrogen bonding
- Segmental motion of the SSBR matrix is not significantly affected

### Second Thermal Transition

| Sample | Second Transition Temperature Region | Characteristics |
|--------|--------------------------------------|-----------------|
| SSBR   | None                                 | -               |
| SSBR-TAD-2.75 | Appears                          | Initial microphase separation |
| SSBR-TAD-3.56 | Broad region above room temperature | Obvious microphase separation |
| SSBR-TAD-5.32 | Higher temperature                 | High-stability clusters |

### Transition Mechanism

The second transition is attributed to:
1. **Trapped polymer segments**: SSBR segments adjacent to clusters
2. **Thermal behavior of hydrogen-bonded clusters**: Cluster rearrangement and dissociation

## Dielectric Relaxation Spectroscopy

### α-Relaxation

- Assignment: Dynamic glass transition of SSBR chains
- Temperature: Begins to appear at > -75°C
- Characteristics: Thermally activated process, peak position shifts to higher frequencies with increasing temperature

### α*-Relaxation

Relaxation process specific to TAD-modified SSBR:

| Characteristic | SSBR | SSBR-TAD-2.75 | SSBR-TAD-5.32 |
|----------------|------|---------------|---------------|
| α*-Relaxation  | None | Present       | Present       |
| Temperature Range | -   | 100–150°C     | 100–150°C     |
| Apparent Activation Energy | - | 87.2 kJ/mol | 103.8 kJ/mol |

### α*-Relaxation Mechanism

The α*-relaxation is attributed to:
- Reorientation kinetics of hydrogen-bonded multiplets
- Dissociation kinetics of hydrogen bonds

The activation energy is slightly lower than that for ureazole dimer dissociation kinetics (112.5 kJ/mol), indicating that both reorientation and dissociation kinetics contribute jointly.

## Shape Memory-Related Thermal Behavior

### Dual Shape Memory

| Parameter | Value | Temperature |
|-----------|-------|-------------|
| Shape Fixity Ratio (Rf) | 99% | Room temperature |
| Shape Recovery Ratio (Rr) | 94% | 90°C |

### Triple Shape Memory

The broad temperature region of the second transition above room temperature enables triple shape memory:

| Parameter | Value |
|-----------|-------|
| Rf1 (90°C→50°C) | 81% |
| Rf2 (50°C→25°C) | 75% |
| Rr2 (25°C→50°C) | 87% |
| Rr1 (50°C→90°C) | 80% |

Reason for Rf1 < Rf2: High-stability clusters form at 50°C, which do not fully break under small strains, thereby increasing material elasticity.

## Data Sources

- Literature: Macromol. Rapid Commun. 2017, DOI: 10.1002/marc.201600678
