---
sample_id: SSBR-049
test_type: thermal
data_source: L2
doi: 10.1002/app.43342
figure_ref: Fig.6
extraction_date: 2026-03-18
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
    note: "The literature uses DMA instead of standard DSC; DMA temperature scan data is recorded here."
    data_points:
      - { x: -60, y: 0.05, confidence: 0.70, source: "L2 Fig.6 estimated reading (150°C silanization)" }
      - { x: -50, y: 0.08, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: -40, y: 0.15, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: -30, y: 0.40, confidence: 0.75, source: "L2 Fig.6 estimated reading" }
      - { x: -25, y: 0.65, confidence: 0.75, source: "L2 Fig.6 estimated reading" }
      - { x: -20, y: 0.80, confidence: 0.80, source: "L2 Fig.6 Tg peak" }
      - { x: -15, y: 0.70, confidence: 0.75, source: "L2 Fig.6 estimated reading" }
      - { x: -10, y: 0.50, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 0, y: 0.30, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 10, y: 0.20, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 20, y: 0.15, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 30, y: 0.12, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 40, y: 0.10, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 50, y: 0.09, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 60, y: 0.08, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 70, y: 0.07, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
      - { x: 80, y: 0.06, confidence: 0.70, source: "L2 Fig.6 estimated reading" }
    curve_features:
      Tg:
        onset: -28
        midpoint: -20
        endpoint: -12
        unit: °C
        source: DMA tan δ peak
      glass_transition_width:
        value: 16
        unit: °C
      tan_delta_peak_height:
        value: 0.80
        unit: dimensionless
    validation:
      known_points:
        - { x: -20, y: 0.80, reference: "Tg ~-20°C (DMA)", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-60, 80]
      y_range: [0.05, 0.80]
      avg_confidence: 0.71
---
# SSBR-049 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Test Conditions

- **Test Method**: DMA temperature scan (non-standard DSC)
- **Temperature Range**: -80°C to 80°C
- **Frequency**: 10 Hz
- **Sample State**: Vulcanizate

## Dynamic Mechanical Analysis

### tan δ Temperature Scan Results

| Silanization Temperature | Tg (tan δ Peak) | tan δ Peak Height |
|--------------------------|-----------------|-------------------|
| 140°C                    | ~ -20°C         | High              |
| 150°C                    | ~ -20°C         | Moderate          |
| 160°C                    | ~ -20°C         | Low               |

### Key Findings

1. **Tg Position**: Silanization temperature has a minor effect on Tg
   - The inherent Tg of SSBR is primarily determined by styrene/vinyl content
   - The degree of coupling has limited influence on Tg

2. **Variation in tan δ Peak Height**:
   - 140°C: Incomplete coupling allows relatively free polymer chain segment motion
   - 160°C: More complete coupling results in strong interfacial constraints, reducing tan δ

3. **High-Temperature Region tan δ (60°C)**:
   - Directly related to rolling resistance
   - The 150°C silanized sample performs best

## Material Characteristics

- **Styrene Content**: 34.6 wt% (relatively high)
- **Vinyl Content**: 40.1 mol%
- The higher styrene content elevates Tg, which is beneficial for wet grip

## Data Reliability

- **Source Level**: L2 (estimated from figures)
- **Figure Reference**: Literature Fig.6 (tan δ-temperature curve)
- **Note**: The literature uses DMA rather than standard DSC
