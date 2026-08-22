---
sample_id: SSBR-048
test_type: mechanical
data_source_level: L2
literature_doi: 10.1002/app.40348
skill_version: '2.0'
updated_at: '2026-03-31'
curves:
  payne_effect:
    x_axis:
      label: strain
      unit: '%'
    y_axis:
      label: storage modulus
      unit: MPa
    data_points:
      - { x: 0.1, y: 2.0, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 0.2, y: 1.95, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 0.5, y: 1.85, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 1.0, y: 1.70, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 2.0, y: 1.50, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 5.0, y: 1.15, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 10.0, y: 0.85, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 20.0, y: 0.65, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 50.0, y: 0.50, confidence: 0.70, source: "L2 Fig.4 estimated" }
      - { x: 100.0, y: 0.50, confidence: 0.70, source: "L2 Fig.4 estimated" }
    curve_features:
      G_prime_low_strain:
        value: 2.0
        unit: MPa
        source: Fig.4 estimated
        confidence: 0.70
      G_prime_high_strain:
        value: 0.50
        unit: MPa
        source: Fig.4 estimated
        confidence: 0.70
      delta_G_prime:
        value: 1.5
        unit: MPa
        source: calculated value
        confidence: 0.70
      tan_delta_max:
        value: 0.18
        unit: dimensionless
        source: Fig.4 estimated
        confidence: 0.70
    validation:
      known_points:
        - { x: 0.1, y: 2.0, reference: "G' low strain ~2.0 MPa", deviation_percent: 0 }
        - { x: 100.0, y: 0.50, reference: "G' high strain ~0.5 MPa", deviation_percent: 0 }
      overall_quality: acceptable
    metadata:
      point_count: 10
      x_range: [0.1, 100.0]
      y_range: [0.50, 2.0]
      avg_confidence: 0.70
---
# Mechanical Properties Interpretation of SSBR-048


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Payne Effect

| Indicator | Value | Data Source |
|------|------|----------|
| G'(low strain) | ~2.0 MPa | Fig. 4 estimated |
| G'(high strain) | ~0.5 MPa | Fig. 4 estimated |
| ΔG' | ~1.5 MPa | Calculated value |
| tan δ (max) | ~0.18 | Fig. 4 estimated |

## Performance Analysis

SSBR-048 investigates the dynamic properties of a star-shaped, amino-functionalized N-SSBR within a silica/carbon black composite filler system.

### Star-Shaped Structure Characteristics

| Parameter | Value | Significance |
|------|------|------|
| Styrene content | 29.5 wt% | Relatively high |
| Vinyl content | 34.7 mol% | Moderate |
| Mn | 351,000 | High molecular weight |

### Dynamic Performance Characteristics

1. **Payne effect**: ΔG' ~1.5 MPa, amino functionalization effectively improves dispersion
2. **tan δ behavior**: Dynamic strain sweep shows good energy dissipation characteristics
3. **Filler network**: Interactions between amino groups and silica reduce filler-filler agglomeration

### Role of Amino Functionalization

Functions of amino functional groups (derived from [3-(2-aminoethyl)aminopropyl]trimethoxysilane):
- Forms hydrogen bonds with silanol groups on the silica surface
- Enhances rubber-filler interaction
- Improves dispersion in the composite filler system

## Composite Filler System

Silica/carbon black composite filler:
- Combines the low rolling resistance advantage of silica
- Combines the high strength and abrasion resistance advantages of carbon black
- Amino functionalization improves overall dispersion
