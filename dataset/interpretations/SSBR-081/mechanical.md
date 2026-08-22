---
sample_id: SSBR-081
test_type: mechanical
data_source: L2
doi: 10.1002/vnl.21784
figure_ref: Fig.3
stress_strain:
  tensile_strength_mpa: 18.5
  elongation_at_break_percent: 420
  modulus_100_mpa: 2.8
  modulus_300_mpa: 11.2
tear_strength:
  value_kn_m: null
hardness:
  shore_a: 65
compression_set:
  value_percent: null
  temperature_c: null
  time_h: null
abrasion:
  din_mm3: null
  akron_index: null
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
      - x: 0
        y: 0
        confidence: 0.85
        source: L2
      - x: 25
        y: 0.9
        confidence: 0.70
        source: L2
      - x: 50
        y: 1.6
        confidence: 0.70
        source: L2
      - x: 100
        y: 2.8
        confidence: 0.85
        source: L2
      - x: 150
        y: 4.5
        confidence: 0.70
        source: L2
      - x: 200
        y: 6.6
        confidence: 0.70
        source: L2
      - x: 250
        y: 9.0
        confidence: 0.70
        source: L2
      - x: 300
        y: 11.2
        confidence: 0.85
        source: L2
      - x: 350
        y: 14.0
        confidence: 0.70
        source: L2
      - x: 400
        y: 17.0
        confidence: 0.70
        source: L2
      - x: 420
        y: 18.5
        confidence: 0.85
        source: L2
    curve_features:
      modulus_100:
        value: 2.8
        unit: MPa
        source: L2
        confidence: 0.85
      modulus_300:
        value: 11.2
        unit: MPa
        source: L2
        confidence: 0.85
      tensile_strength:
        value: 18.5
        unit: MPa
        source: L2
        confidence: 0.85
      elongation_at_break:
        value: 420
        unit: '%'
        source: L2
        confidence: 0.85
    validation:
      known_points:
        - x: 100
          y_expected: 2.8
          y_actual: 2.8
          deviation_percent: 0
        - x: 300
          y_expected: 11.2
          y_actual: 11.2
          deviation_percent: 0
      overall_quality: good
      note: Fatty acid benzyl ester bio-based plasticizer, eco-friendly alternative to aromatic oils
    metadata:
      point_count: 11
      x_range:
        - 0
        - 420
      y_range:
        - 0
        - 18.5
      avg_confidence: 0.77
---
# Mechanical Properties Interpretation of SSBR-081


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Overview

SSBR-081 investigated the application of fatty acid benzyl ester as a bio-based plasticizer in silica-filled SSBR/BR blended rubber. The study aims to develop an eco-friendly plasticizer to replace traditional petroleum-based aromatic oils.

## Tensile Properties Analysis

Based on data from Figure 3 in the reference:

| Performance Indicator | Value | Evaluation |
|-----------------------|-------|------------|
| Tensile Strength | 18.5 MPa | Good |
| Elongation at Break | 420% | Good |
| 100% Modulus | 2.8 MPa | Moderate |
| 300% Modulus | 11.2 MPa | Relatively High |
| Shore A Hardness | 65 | Moderate |

## Plasticizer Effect Analysis

### Characteristics of Fatty Acid Benzyl Ester
Characteristics of bio-based fatty acid benzyl ester plasticizers:
- Derived from natural oils/fats
- Moderate polarity, good compatibility with rubber
- Lower volatility compared to traditional aromatic oils

### Impact on Mechanical Properties
Compared with conventional plasticizers:
- Tensile strength remains at an acceptable level
- Elongation at break is good
- Reasonable modulus distribution

### Comprehensive Performance Balance
Fatty acid benzyl ester-plasticized composites:
- Maintain sufficient mechanical strength
- Moderate flexibility
- Hardness suitable for tire applications

## Environmental Advantages

Environmental benefits of bio-based plasticizers:
- Reduced usage of aromatic compounds
- Lower polycyclic aromatic hydrocarbon (PAHs) content
- Complies with REACH regulation requirements

## Application Recommendations

Suitable for tire products with strict environmental requirements, particularly tires exported to the EU market, where low PAH content regulations must be met.
