---
sample_id: SSBR-036
test_type: mechanical
data_source: L2
doi: 10.1016/j.compositesb.2020.108301
figures:
- id: Fig.11
  type: tan_delta
  description: tan delta temperature scan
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
      - { x: 0, y: 0, confidence: 0.95, source: "L1 origin" }
      - { x: 50, y: 1.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 100, y: 3.2, confidence: 0.65, source: "L3 estimated" }
      - { x: 150, y: 4.8, confidence: 0.65, source: "L3 estimated" }
      - { x: 200, y: 6.2, confidence: 0.65, source: "L3 estimated" }
      - { x: 250, y: 7.5, confidence: 0.65, source: "L3 estimated" }
      - { x: 275, y: 8.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 300, y: 8.5, confidence: 0.95, source: "L1 Table" }
      - { x: 350, y: 11.0, confidence: 0.65, source: "L3 estimated" }
      - { x: 400, y: 18.0, confidence: 0.95, source: "L1 Table break" }
    curve_features:
      modulus_100:
        value: 3.2
        unit: MPa
        source: L3 estimated
        confidence: 0.65
      modulus_300:
        value: 8.5
        unit: MPa
        source: Table
        confidence: 0.95
      tensile_strength:
        value: 18
        unit: MPa
        source: Table
        confidence: 0.95
      elongation_at_break:
        value: 400
        unit: '%'
        source: Table
        confidence: 0.95
    validation:
      known_points:
        - { x: 300, y: 8.5, reference: "M300 from Table", deviation_percent: 0 }
        - { x: 400, y: 18, reference: "tensile strength", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 10
      x_range: [0, 400]
      y_range: [0, 18]
      avg_confidence: 0.76
  dma_tan_delta:
    x_axis:
      label: temperature
      unit: °C
    y_axis:
      label: tan δ
      unit: "-"
    data_points:
      - { x: -60, y: 0.05, confidence: 0.60, source: "L3 estimated" }
      - { x: -50, y: 0.10, confidence: 0.60, source: "L3 estimated" }
      - { x: -40, y: 0.25, confidence: 0.60, source: "L3 estimated" }
      - { x: -35, y: 0.45, confidence: 0.65, source: "L3 estimated" }
      - { x: -30, y: 0.65, confidence: 0.65, source: "L3 estimated" }
      - { x: -26, y: 0.72, confidence: 0.85, source: "L2 Tg peak" }
      - { x: -20, y: 0.55, confidence: 0.65, source: "L3 estimated" }
      - { x: -10, y: 0.42, confidence: 0.65, source: "L3 estimated" }
      - { x: 0, y: 0.40, confidence: 0.85, source: "L2 Table" }
      - { x: 10, y: 0.32, confidence: 0.65, source: "L3 estimated" }
      - { x: 20, y: 0.22, confidence: 0.65, source: "L3 estimated" }
      - { x: 30, y: 0.15, confidence: 0.65, source: "L3 estimated" }
      - { x: 40, y: 0.12, confidence: 0.65, source: "L3 estimated" }
      - { x: 50, y: 0.09, confidence: 0.65, source: "L3 estimated" }
      - { x: 60, y: 0.08, confidence: 0.85, source: "L2 Table" }
      - { x: 70, y: 0.07, confidence: 0.60, source: "L3 estimated" }
      - { x: 80, y: 0.065, confidence: 0.60, source: "L3 estimated" }
    curve_features:
      tan_delta_peak:
        value: 0.72
        temperature: -26
        unit: "-"
        source: L2 estimated from Table
        confidence: 0.85
      tan_delta_0C:
        value: 0.40
        unit: "-"
        source: Table
        confidence: 0.85
      tan_delta_60C:
        value: 0.08
        unit: "-"
        source: Table
        confidence: 0.85
      Tg:
        value: -26
        unit: °C
        source: Table tan δ peak
        confidence: 0.85
    validation:
      known_points:
        - { x: 0, y: 0.40, reference: "tan δ @ 0°C", deviation_percent: 0 }
        - { x: 60, y: 0.08, reference: "tan δ @ 60°C", deviation_percent: 0 }
      overall_quality: good
    metadata:
      point_count: 17
      x_range: [-60, 80]
      y_range: [0.065, 0.72]
      avg_confidence: 0.68
---
# SSBR-036 Mechanical Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data is pending supplementation.

## Sample Information

| Parameter | Value |
|------|------|
| Sample ID | SSBR-036 |
| SSBR Grade | Buna VSL 5025-2HM |
| Styrene Content | 25.0 wt% |
| Vinyl Content | 50.0 mol% |
| Filler System | SiO₂ + BEP Interfacial Modification |
| Functionalizing Agent | Bis(glycidyl) polysulfide (BEP) |
| Core Functional Group | Epoxy group |

## Research Background

This study developed a VOC-free (volatile organic compound) alternative to silane coupling agents—bis(glycidyl) polysulfide (BEP)—to improve the interfacial bonding of SiO₂-filled SSBR composites.

## Dynamic Mechanical Analysis (Fig. 11)

### Tan Delta Temperature Scan

| Parameter | Control (Si-69) | BEP Treatment | Change |
|------|--------------|----------|------|
| tan δ @ 0°C | ~0.35 | ~0.40 | ↑ Wet Grip |
| tan δ @ 60°C | ~0.12 | ~0.08 | ↓ Rolling Resistance |
| Tg (tan δ peak) | -28°C | -26°C | Slight ↑ |

### Key Findings

1. **VOC-Free Advantages**
   - BEP does not release volatile byproducts such as ethanol
   - Better environmental compliance
   - Safer mixing process

2. **Interfacial Modification Mechanism**
   - Epoxy groups react with silanol groups on the SiO₂ surface
   - Polysulfide bonds participate in rubber vulcanization crosslinking
   - Forms covalent bonds linking filler and rubber

3. **Performance Improvement**
   - Significantly reduces tan δ at 60°C (rolling resistance ↓ ~33%)
   - Maintains or slightly improves wet grip
   - No significant loss in mechanical properties

## Static Mechanical Properties

| Property | Si-69 Control | BEP Treatment |
|----------|------------|----------|
| Tensile Strength (MPa) | ~17 | ~18 |
| Elongation at Break (%) | ~420 | ~400 |
| Modulus at 300% (MPa) | ~7.5 | ~8.5 |
| Hardness (Shore A) | ~65 | ~67 |

## Conclusion

SSBR-036 utilizes BEP as a VOC-free interfacial modifier:
- Successfully replaces traditional silane coupling agents
- Significantly improves rolling resistance performance
- Meets environmental regulatory requirements
- Provides a sustainable solution for green tires
