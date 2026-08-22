---
sample_id: SSBR-034
test_type: dsc
data_source: L2
literature_doi: 10.1016/j.cej.2019.04.215
thermal:
  Tg_C: null
  Tg_method: null
  crystallization_temp_C: null
  melting_temp_C: null
notes: 'No DSC thermal analysis data for the TMPMP/SBR coating is reported in this literature.

  The research focuses on the surface properties of superhydrophobic coatings.'
skill_version: '2.0'
updated_at: '2026-03-31'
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
        source: "Superhydrophobic coating study, no thermal analysis data"
      glass_transition_width:
        value: null
        unit: °C
      crystallization_peak:
        exists: false
      melting_peak:
        exists: false
    validation:
      known_points: []
      overall_quality: poor
      quality_note: "Literature 10.1016/j.cej.2019.04.215 focuses on the surface properties of superhydrophobic coatings and did not perform DSC thermal analysis characterization"
    metadata:
      point_count: 0
      x_range: [-80, 100]
      y_range: [-1, 1]
      avg_confidence: 0
---
# SSBR-034 Thermal Properties Interpretation


> **v2.0 Upgrade Note**: This document has been upgraded to v2.0 format; curve data remains to be supplemented.

## Test Overview

Sample SSBR-034 undergoes UV curing reaction with SBR using TMPMP as a crosslinker; the literature does not contain DSC thermal analysis data.

## Inferred Thermal Properties of the Material

Based on the chemical structural characteristics of the SBR matrix and TMPMP crosslinker:

### Matrix SBR Characteristics
- The glass transition temperature (Tg) of SBR typically ranges from -50°C to -20°C
- An increase in styrene content raises the Tg

### TMPMP Crosslinking Effects
- TMPMP introduces additional crosslinking points as a trifunctional crosslinker
- An increase in crosslink density typically shifts the Tg toward higher temperatures
- Molecular chain segment mobility is restricted, reducing free volume

## Coating Curing Conditions

According to the literature report:
- **UV Curing**: 365 nm ultraviolet light
- **Curing Time**: Several minutes
- **Initiator**: Photoinitiator (e.g., Irgacure series)

## Notes

This literature focuses on the study of surface properties of superhydrophobic coatings and did not conduct systematic thermal analysis characterization. For DSC data, it is recommended to refer to related literature on other TMPMP crosslinking systems.
