---
# SSBR-046 Morphology Interpretation
sample_id: SSBR-046
test_type: tem
data_source: "10.1002/app.32372"
data_quality: L2

# TEM Testing Conditions
tem_conditions:
  instrument: "H800-1 TEM (Hitachi, Japan)"
  acceleration_voltage: "200 kV"
  sample_preparation: "Ultrathin sectioning, cryo-sectioning at -100°C, collected on copper grids"

# Filler Dimensions
filler_morphology:
  CB_N234:
    particle_size: "~30 nm"
    shape: "Spherical"
    aggregation: "Prone to forming filler networks"
  SiO2_Tixosil_383:
    particle_size: "20-40 nm"
    shape: "Irregular"
    aggregation: "Prone to forming filler networks"

# Morphological Observations (Fig. 2)
morphology_observations:
  SiO2_CB_0_70:
    description: "CB particles aggregate to form distinct filler networks"
    dispersion: "Moderate"
    figure: "Fig. 2(a1)"
    conductivity: "Conductive"
  SiO2_CB_20_50:
    description: "Irregular SiO₂ particles embedded in CB network"
    dispersion: "Optimal"
    figure: "Fig. 2(a2)"
    feature: "Synergistic dispersion of biphasic fillers"
  SiO2_CB_35_35:
    description: "SiO₂ and CB form an interwoven network"
    dispersion: "Good"
    figure: "Fig. 2(a3)"
    feature: "CB separated by SiO₂ at a certain distance"
  SiO2_CB_70_0:
    description: "20-40 nm irregular SiO₂ particles form filler networks"
    dispersion: "Moderate"
    figure: "Fig. 2(a4)"
    conductivity: "Insulating, prone to static accumulation"
---

## Morphology Interpretation

### Overview

This study employed TEM to investigate the dispersion state and network structure of fillers in SSBR/SiO₂/CB composites. TEM observations revealed the mechanism by which different SiO₂/CB ratios affect filler dispersion and performance.

### TEM Testing Conditions

- **Equipment**: Hitachi H800-1 Transmission Electron Microscope
- **Acceleration Voltage**: 200 kV
- **Sample Preparation**: Ultrathin sectioning at -100°C using a cryo-microtome, collected on copper grids

### Image Contrast

In TEM images:
- **Light areas**: Rubber matrix (SSBR)
- **Translucent dark areas**: Carbon black (CB) particles
- **Opaque dark areas**: Silica (SiO₂) particles

### Morphological Observations

#### Fig. 2(a1): SSBR/CB (0/70) - Pure Carbon Black System

| Feature | Description |
|---------|-------------|
| CB Particle Size | ~30 nm spherical particles |
| Aggregation State | Forms distinct filler networks |
| Dispersion Evaluation | Agglomeration present, large Payne effect |
| Conductivity | Excellent, suitable for antistatic applications |

**Analysis**: Electrons can move freely across the hexagonal basal planes of CB particles, thereby forming a conductive network. However, filler agglomeration leads to a high Payne effect and high internal friction.

#### Fig. 2(a2): SSBR/SiO₂/CB (20/50) - Optimal Ratio

| Feature | Description |
|---------|-------------|
| Structural Characteristics | Irregular SiO₂ embedded in CB network |
| Dispersion Evaluation | **Optimal**, superior to pure CB or pure SiO₂ systems |
| Network Structure | CB network partially disrupted by SiO₂ |
| Performance Impact | Highest mechanical properties, lowest Payne effect |

**Analysis**: The addition of an appropriate amount of SiO₂ weakens the CB filler network and improves nanoscale dispersion. Si-75 coupling agent enhances the interfacial bonding between SiO₂ and the rubber.

#### Fig. 2(a3): SSBR/SiO₂/CB (35/35) - Percolation Threshold

| Feature | Description |
|---------|-------------|
| Structural Characteristics | SiO₂ and CB form an interwoven network |
| Dispersion Evaluation | Good |
| CB Spacing | CB particles are separated by SiO₂ at a certain distance |
| Conductivity | Percolation threshold for antistatic performance |

**Analysis**: At an SiO₂/CB ratio of 35/35, the isolation distance between CB particles reaches a critical value, representing the percolation threshold for antistatic performance.

#### Fig. 2(a4): SSBR/SiO₂ (70/0) - Pure Silica System

| Feature | Description |
|---------|-------------|
| SiO₂ Particle Size | 20-40 nm irregular particles |
| Aggregation State | Forms filler networks |
| Dispersion Evaluation | Agglomeration present |
| Conductivity | Insulating, prone to static accumulation |

**Analysis**: The surface of SiO₂ consists of Si-O tetrahedra, making electron flow difficult and resulting in insulating behavior. A pure SiO₂ system leads to static accumulation issues.

### Filler Dispersion Mechanism

#### Synergistic Effect of Biphasic Fillers

1. **Physical Mechanism**: 
   - The irregular shape of SiO₂ disrupts the chain-like aggregation of CB
   - The size difference between the two fillers promotes mutual interpenetration

2. **Chemical Mechanism**:
   - Si-75 coupling agent improves the compatibility between SiO₂ and SSBR
   - Pre-mixing process (initial mixing of SiO₂/Si-75) enhances subsequent CB dispersion

3. **Processing Mechanism**:
   - Pre-mixed SiO₂ increases the compound viscosity
   - Under high viscosity, CB experiences stronger shear forces, leading to better dispersion

### Morphology-Performance Correlation

| Formulation | Filler Dispersion | Payne Effect | Mechanical Properties | Conductivity |
|-------------|-------------------|--------------|-----------------------|--------------|
| 0/70 | Moderate | Largest | Moderate | Excellent |
| 20/50 | **Optimal** | **Smallest** | **Optimal** | Good |
| 35/35 | Good | Smaller | Good | Percolation Threshold |
| 70/0 | Moderate | Larger | Good | Insulating |

### Antistatic Percolation Threshold

According to the tunneling conduction theory:
- Isolation distance between CB particles < 10 nm: Electrons can tunnel through, providing antistatic properties
- Isolation distance between CB particles > 10 nm: Insulating behavior

The literature identifies an SiO₂/CB ratio of 35/35 as the antistatic percolation threshold for a total filler loading of 70 phr.

### Data Sources

- Fig. 2: TEM micrographs of SSBR/SiO₂/CB composites
  - (a1): 0/70
  - (a2): 20/50
  - (a3): 35/35
  - (a4): 70/0
