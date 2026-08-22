---
schema_version: 1
visible_id: Journal-066
internal_id: db9d2949-a5f5-5046-919a-54626b57b0ca
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 4c4aed5945942506c08d4a20c4ba12e9908b9f7536ee48015a6e5c43d2d505a6
full_text_sha256: f495eb97e2eedd66ff7d4ecd38507ac44f568a9d139c9f8b415b366e4332ea77
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 8
---
# Journal-066 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-066
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Molecular dynamics simulations were employed to investigate mechanical parameters, interfacial shear behavior, and compatibility between elastomers and resins. Elastic moduli and Poisson ratios were derived from small-strain simulations, while interfacial interactions were analyzed via pull-out processes. Compatibility between F-SSBR/oil-sucked SSBR and various resins was evaluated using solubility parameters and the interaction parameter R. Simulated mechanical parameters are primarily used for qualitative optimization, while thermodynamic and compatibility trends align well with experimental observations.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Small-strain molecular dynamics simulation | Apply small strain to simulation cell, perform sufficient minimization, calculate Young's modulus E, bulk modulus B, shear modulus G, and Poisson ratio y from stress and strain tensors | M01@PDF_PAGE:2 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Solubility parameter of 5# resin vs chain number | 5# resin | Chain 5: 18.77; Chain 10: 19.25; Chain 20: 19.01; Chain 30: 18.88; Chain 40: 18.82 | (J cm-3)0.5 | Increases then decreases with chain number, peaking at chain number 10 | M02@PDF_PAGE:9 |
| Construction and equilibrium density of 5# resin | 5# resin | Construction: 1.0; Equilibrium: 1.010, 1.013, 1.009, 1.009, 1.010 | g cm-3 | Equilibrium densities corresponding to chain numbers 5 through 40 are slightly higher than the constant construction density | M02@PDF_PAGE:9 |
| Compatibility order of resins with F-SSBR | F-SSBR/resin blends | 1# ± 4# > 2# > 5# > 3# | - | 1# and 4# show best and equivalent compatibility, 3# shows poorest compatibility | M03@PDF_PAGE:10 |
| Compatibility order of resins with oil sucked SSBR | Oil sucked SSBR/resin blends | 1# > 4# > 2# ± 5# > 3# | - | 1# shows best compatibility, 2# and 5# are equivalent, 3# shows poorest compatibility | M03@PDF_PAGE:10 |

## Evidence-Bounded Professional Interpretation

- Simulated mechanical parameters have not been quantitatively compared with experimental results, meaning they can only be used to qualitatively decide the most optimum results within simulative systems. (M01@PDF_PAGE:2)
- The compatibility order obtained from molecular dynamics simulation agrees well with experimental results except for the order of 2# and 5# resins. Considering that experimental tests depend highly on solvent properties while simulation focuses on the nature of polymers themselves, the simulation-derived compatibility order is inferred to be more reliable. (M03@PDF_PAGE:10)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Simulated mechanical parameters lack quantitative comparison with experimental data and are restricted to qualitative optimization within simulation systems.
- Experimental compatibility testing is highly dependent on the physicochemical properties of the solvents used.
- Solubility parameter calculations rely on specific force fields (COMPASS) and empirical expressions without comprehensive correction for all complex non-bonding interactions.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:2 | The most commonly used method to simulate the Young's modulus E, bulk modulus B, shear modulus G, and Poisson ratio y of polymers is to rst apply a small strain to the simu- lation cell, then carry out enough minimization, and nally with the obtained stress and strain tensors, these four mechanical parameters can be calculated. Another approach to investigate the shear properties is to perform a pull-out process and by recording the force distribution, interfacial shear stress, and deformation morphology, the interfacial interaction can also be easily studied. One thing that needs to be claried is that the simulated mechanical properties have not yet been quantita- tively compared with experimental results, which means that these mechanical parameters can only be used to qualitatively decide the most optimum results within simulative systems.6–10 | 9ad0dce4d6c5c17afc28553717320672499c21eace080a36bb44f0457c879262 |
| PDF_PAGE:9 | Table 9 Simulated solubility parameters of 5# resin with the increase of chain number d-simu/ (J cm-3)0.5 Construction density/(g cm-3) Equilibrium density/(g cm-3) Chain number 5 1.0 1.010 18.77 10 1.0 1.013 19.25 20 1.0 1.009 19.01 30 1.0 1.009 18.88 40 1.0 1.010 18.82 understand: solubility parameter represents the square root value of cohesive energy density (CED); when the distance between molecules becomes farther, the macroscopic density and CED value will drop accordingly. Hildebrand also put forward an empirical expression which is more convenient in real use: DHmix z ðdT;A dT;BÞ2Øð1 ØÞ (9) Comparing eqn (8) and (9), we can obtain a formula repre- senting the parameter c which plays a signicant role in mixing: c z V0 kTðdT;A dT;BÞ2 z V0 ðdD;A dD;BÞ2 þ ðdP;A dP;BÞ2 kT þ ðdH;A dH;BÞ2i (10) As mentioned before, in COMPASS force eld, the non- bonding interaction includes the van der Waals force energy Evdw and the electrostatic force energy Eele, then the CED can be represented as: | 25fbf6068c6bd17dedd9428beaec74e9a4650234f1774e920dfceb0ccbf7a681 |
| PDF_PAGE:10 | The smaller the R value, the more compatible will be the two components. The total solubility parameter dtol, van der Waals component dvdw, and electrostatic component dele of the two rubbers and ve resins are listed in Table 10, and the R values between resins and rubbers are also illustrated in Fig. 9. According to these results, we nd that the compatibility order of resins with F-SSBR is: 1# ± 4# > 2# > 5# > 3#, and the compatibility order of resins with oil sucked SSBR is: 1# > 4# > 2# ± 5# > 3#. Comparing the simulative results with experimental ones, we nd these two compatibility orders are in good agreement except for the order of the 2# resin and 5# resin. Considering the fact that the experi- mental test depends highly on the properties of solvents, while the simulative calculation focuses on the nature of the polymers themselves. Therefore, we infer that the compatibility order ob- tained from molecular dynamics simulation is more reliable. Here we also point out that there exists a relatively large diﬀerence between simulative absolute solubility parameters and 3.5. Non-bond interactions between resin chains and rubber units To further understand which repeating unit on a rubber chain has the strongest interaction with resins, we nd the elementary units that make up the rubber chain and then build a series of simulation cells to study the interaction between those resin chains and rubber units. The four elementary units of rubber chain are illustrated in Fig. 10. In all simulation cells, a single resin chain and a certain number of rubber units with the same | 7157c79d5323f493c61b7497e65024cc8f2721645d7f8f8966df6f378335800a |
| PDF_PAGE:2 | The simulation results always show great consistency with experimental ones.6,11 Here, we indicate that nearly all atomistic molecular simulations mentioned above were carried out by Materials Studio on account of the fact that precise atomistic force eld parameters are diﬃcult to nd and using other soware to compute all-atom systems will require much more time and eﬀort. explored a novel approach to generate atomistic models of cross-linked phenolic resin with LAMMPS (large scale atomic molecular massively parallel simulator) soware and the resulting glass transition temperature, thermal conductivity, coeﬃcient of thermal expansion, and elastic modulus are in good agreement with experimental values.12 By using multi-scale simulations with LAMMPS soware, Gokhan Kacar et al. found similar results.13 According to previous studies, there are two methods to get the glass transition temperatures of polymers: one is to | e167fc1cdb3a42b069b941240d7a7e70578769a249978b4f04fcaa41a7a4f0d8 |
| PDF_PAGE:2 | the other is by tting the non-bond energy (Enon-bond)–T curve. The Tg results obtained from both means t well with the experimental data.7,14,15 From the elaboration above, we found that diﬀerent from mechanical properties, thermal properties calculated from the simulation are well in line with experimental ones. | d4c1b0aad811cccead8d942d85f5e9bfeab8b56ce0f4c026f67691551e4da885 |
| PDF_PAGE:2 | During the past few years, Materials Studio has been widely used in the polymer materials eld and many atomistic molecular dynamics simulations have been carried out to study cross-linked epoxy resin systems and nanoparticle lled rubber composites. There are four aspects that researchers mainly focus on: mechanical properties and thermal properties of a polymer, diﬀusion behavior of gas in a polymer matrix, and compatibility between blend components. Apart from those studies, previous researchers used one structure parameter, radial distribution function (RDF), to characterize a great many properties and the obtained ndings are satisfying.4–6 In addi- tion, Materials Studio can perform some quantum-mechanical simulations, which contributes greatly to the judgment of reactivity between diﬀerent reactants. | b1543c5a29f90cae310b3ee47f5c77d1fca62165d8cf0065d3ec8b3198703766 |
| PDF_PAGE:4 | 2 Construction process of the F-SSBR/2# resin cell. Pink and gray atoms stand for carbon and hydrogen, respectively. | 14b39b6e6a031704eba4391b95fe11ddb3423e321d6c40c2f97f65cfe8d4336c |
| PDF_PAGE:5 | where hsp, hr, k0, and b stand for specic viscosity, relative viscosity, Huggins parameter, and Kraemer parameter, respec- tively. For one specic polymer, at a certain temperature and a determined concentration, both k0 and b are constants. | f8591671117bc515f4f1bd8f7d30abd167bb9fd52a02dfcc3351dddf8f6ea215 |
