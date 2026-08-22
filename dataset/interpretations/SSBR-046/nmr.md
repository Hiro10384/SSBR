---
# SSBR-046 NMR Interpretation
sample_id: SSBR-046
test_type: nmr
data_source: "10.1002/app.32372"
data_quality: N/A

# NMR Data Status
nmr_data:
  available: false
  reason: "NMR test data not provided in the literature"

# Known Composition Information
composition_info:
  polymer:
    trade_name: "YL950"
    supplier: "Beijing Yanshan Petrochemical Research Institute"
    Mn: 123000
    Mn_unit: "g/mol"
    Mw: 258000
    Mw_unit: "g/mol"
    MWD: 2.1
    styrene_content: 27.5
    styrene_unit: "wt%"
    vinyl_content: 25.4
    vinyl_unit: "mol%"
  coupling_agent:
    name: "Si-75"
    full_name: "Bis[γ-(triethoxysilyl)propyl]disulfide"
    chemical_formula: "C18H42O6S2Si2"
    SMILES: "CCO[Si](CCCSSCCC[Si](OCC)(OCC)OCC)(OCC)OCC"
    dosage: "7% of SiO₂ mass"
    supplier: "Jingzhou Jianghan Fine Chemical"
---

## NMR Interpretation

### Data Availability

This literature (DOI: 10.1002/app.32372) does not provide NMR (nuclear magnetic resonance) test data. The study primarily focuses on the mechanical properties, dynamic mechanical properties, and antistatic characteristics of SSBR/SiO₂/CB composites, without conducting molecular structure characterization.

### Known Composition Information

#### SSBR (YL950) Composition

| Parameter | Value | Unit | Source |
|-----------|-------|------|--------|
| Number-average molecular weight (Mn) | 123,000 | g/mol | Literature Materials section |
| Weight-average molecular weight (Mw) | 258,000 | g/mol | Literature Materials section |
| Molecular weight distribution (MWD) | 2.1 | - | Literature Materials section |
| Styrene content | 27.5 | wt% | Literature Materials section |
| Vinyl content | 25.4 | mol% | Literature Materials section |
| Supplier | Beijing Yanshan Petrochemical Research Institute | - | Beijing |

#### Microstructure Estimation

Based on the styrene content (27.5 wt%) and vinyl content (25.4 mol%), the following can be estimated:
- Butadiene units: ~72.5 wt%
- Within butadiene units:
  - 1,2-structure (vinyl): ~25.4 mol%
  - 1,4-structure: ~74.6 mol% (cis/trans ratio unknown)

#### Si-75 Coupling Agent

| Parameter | Information |
|-----------|-------------|
| Chemical name | Bis[γ-(triethoxysilyl)propyl] disulfide |
| SMILES | CCO[Si](CCCSSCCC[Si](OCC)(OCC)OCC)(OCC)OCC |
| Function | Improves affinity between SiO₂ and SSBR |
| Dosage | 7% of SiO₂ mass |
| Mechanism | Ethoxy groups react with hydroxyl groups on the SiO₂ surface; disulfide bonds participate in crosslinking during vulcanization |

### Coupling Reaction Mechanism

Principle of Si-75 action:

1. **Hydrolysis and Condensation**: Ethoxy groups (-OC₂H₅) react with Si-OH on the SiO₂ surface
   ```
   Si-75-Si-OC₂H₅ + HO-Si-SiO₂ → Si-75-Si-O-Si-SiO₂ + C₂H₅OH
   ```

2. **Vulcanization Crosslinking**: Disulfide bonds (-S-S-) break during vulcanization and form chemical bonds with rubber polymer chains
   ```
   Si-75-S-S-Si-75 + 橡胶 → Si-75-S-橡胶-S-Si-75
   ```

### Reactive Blending Process

The literature employs a Haake rheometer for reactive blending (150°C, 4 min):
1. First, mix SSBR with SiO₂/Si-75 on an open mill
2. Let stand at room temperature for 1 day
3. Perform reactive blending in the Haake rheometer at 150°C for 4 min
4. Subsequently add CB and other additives

This process ensures sufficient reaction between Si-75, SiO₂, and SSBR.

### Recommendations

To obtain detailed microstructural information for YL950 SSBR (e.g., cis/trans-1,4 ratio, block/random distribution, etc.), it is recommended to:
1. Contact the Beijing Yanshan Petrochemical Research Institute to obtain the product technical data sheet
2. Conduct ¹H NMR and ¹³C NMR characterization
