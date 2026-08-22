---
schema_version: 1
visible_id: Journal-008
internal_id: 6a29a230-7160-5944-a514-9749cebb18dd
library: journal
document_type: journal_article
interpretation_type: nmr
locale: en
availability: available
evidence_status: direct_text
source_sha256: 2844b7b3706927466bb4e53fa4849d80d3d44ce6cd12e6dfa17118bdbd5a9e72
full_text_sha256: 559805bbd868b1ccf4fb60e597922b46de29b39ecb10a9dd7f02d854598004f5
skill_name: ssbr-canonical-nmr
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-008 NMR Structure and Relaxation Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-008
- **Library:** journal
- **Scope:** NMR conditions, spectral assignments, quantitative composition, and relaxation or crosslink evidence
- **Evidence status:** available

## Professional Summary

1H NMR spectroscopy confirmed random styrene distribution and characteristic peaks of terminal alkoxysilane groups, verifying condensation reactions between end-groups and silica surfaces. NMR relaxation measurements determined the molecular weight between crosslinking points (Mc), showing that end-group functionalization significantly increased chemical crosslink density and restricted macromolecular chain end mobility.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| 1H nuclear magnetic resonance (1H NMR) spectroscopy | Bruker AV600 spectrometer, 600 MHz, room temperature (25°C), CDCl3 solvent. Monitoring benzene ring protons (6.85-7.40 ppm) and eSi-O(CH3)3 protons (3.40-3.60 ppm). | N01@PDF_PAGE:3, N09@PDF_PAGE:6, N03@PDF_PAGE:9, N10@PDF_PAGE:3, N08@PDF_PAGE:6 |
| Crosslink density (NMR relaxation method) | XLDS-15 crosslink density analyzer, magnetic field intensity 15 MHz, testing temperature 80°C. 64 relaxation time measurements collected, fitted according to a Gaussian-exponential function. | N03@PDF_PAGE:9, N04@PDF_PAGE:6, N06@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Physical crosslink density ×10⁻⁵ | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 7.64/4.57/6.54/3.18/7.43/4.03 | mol/cm³ | Explicit source NMR-relaxation table values | N03@PDF_PAGE:9 |
| Chemical crosslink density ×10⁻⁵ | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | -/4.11/-/5.68/-/4.84 | mol/cm³ | Explicit source NMR-relaxation table values | N03@PDF_PAGE:9 |
| Molecular weight between crosslinking points (Mc) | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 12.43/10.95/14.53/10.72/12.78/10.97 | kg/mol | Explicit source NMR-relaxation table values | N03@PDF_PAGE:9 |
| Crosslinking fraction A(Mc) | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 35.49/57.78/46.51/60.08/44.39/58.24 | % | Explicit source NMR-relaxation table values | N03@PDF_PAGE:9 |
| Relaxation time T2 | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 2.12/1.60/2.00/1.44/2.02/1.52 | ms | Explicit source NMR-relaxation table values | N03@PDF_PAGE:9 |
| High-mobile fraction A(T2) | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 64.50/41.70/53.30/39.55/55.30/41.78 | % | Explicit source NMR-relaxation table values | N03@PDF_PAGE:9 |
| Residual dipolar interaction qM2 ×10⁴ | 1# rubber compound/1# vulcanizate/2# rubber compound/2# vulcanizate/3# rubber compound/3# vulcanizate | 62.43/80.49/45.70/84.06/59.12/80.25 | s² | Explicit source NMR-relaxation table values | N03@PDF_PAGE:9 |
| End-functionalized efficiency | A-SSBR-1/A-SSBR-2 | 71-76 | % | Both modified rubbers achieved high functionalization levels | N10@PDF_PAGE:3, N07@PDF_PAGE:6, N11@PDF_PAGE:12 |
| Disappearance of 3.562 ppm characteristic peak | SiO2/A-SSBR-1 | - | ppm | Completely disappeared compared to the spectrum before co-coagulation | N08@PDF_PAGE:6, N01@PDF_PAGE:3 |
| Relaxation parameters A(Mc) and A(T2) | 2# | - | - | 2# exhibits highest A(Mc) and lowest A(T2), corresponding to maximum chemical bonding and minimum mobile fraction | N12@PDF_PAGE:12, N03@PDF_PAGE:9 |

## Evidence-Bounded Professional Interpretation

- The disappearance of the alkoxysilane peak at 3.562 ppm in the 1H NMR spectrum confirms that eSi(OCH3)3 groups of A-SSBR-1 underwent condensation reactions with eSi-OH groups on silica surfaces, forming direct silica-rubber chemical bonds. (N08@PDF_PAGE:6, N01@PDF_PAGE:3, N03@PDF_PAGE:9)
- End-group functionalization and condensation with silica restrict the free movement of macromolecular chain ends, resulting in increased crosslink density and enhanced interfacial bonding, consistent with bound rubber content data. (N12@PDF_PAGE:12)

## Professional Boundaries and Limitations

- Peak assignments and functionalization degrees are retained only when the source states them; missing integrals or conversions were not reconstructed.
- NMR relaxation testing was conducted at 80°C (above Tg), neglecting intermolecular dipole interactions, which may underestimate the overall contribution of filler-rubber dynamic constraints.
- End-functionalized efficiency was calculated indirectly via peak area ratios, relying on specific stoichiometric assumptions and integration accuracy.
- GPC-derived molecular weight distributions were not reported; only Mc estimated via relaxation method limits comprehensive characterization of polydispersity effects on network structure.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:3 | 1H nuclear magnetic resonance (1H NMR) The characteristic groups including functionalized end-groups of polymers were tested by 1H NMR measurement carried out on a Bruker AV600 high-resolution NMR spectrometer (Bruker Cor- poration, Bremen, Germany) with a frequency of 600 MHz at room temperature (25 °C). The polymer samples were dissolved in CDCl3 in a 5 mm NMR tube. | b6ae5721dc434d8a1d78dca8582a8251bd4217a5c8d73da82118120d25306f6d |
| PDF_PAGE:8 | Crosslink density To further study the ﬁller-polymer interaction, the data of 1H NMR relaxation parameters measured by a NMR crosslink density analyzer are listed in Table 6. 1H NMR relaxation is produced by intermolecular and intramolecular magnetized-dipole interaction [49]. | c4e721ce9c2f905c6e1f853c80d9c91df969c62779e1ec36921905410920138d |
| PDF_PAGE:9 | Table 6 Relaxation parameters of rubbers. Sample no Parameter Physical XLD × 10-5a Chemical XLD × 10-5b (mol/cm3) (mol/cm3) 1# rubber compound 7.64 e 12.43 35.49 2.12 64.50 62.43 1# vulcanizate 4.57 4.11 10.95 57.78 1.60 41.70 80.49 2# rubber compound 6.54 e 14.53 46.51 2.00 53.30 45.70 2# vulcanizate 3.18 5.68 10.72 60.08 1.44 39.55 84.06 3# rubber compound 7.43 e 12.78 44.39 2.02 55.30 59.12 3# vulcanizate 4.03 4.84 10.97 58.24 1.52 41.78 80.25 a Physical crosslink density. b Chemical crosslink density. c Molecular weight between crosslinking points. d Percentage of crosslinking fractions. e Relaxation time. f Percentage of high-mobile fractions. g Residual dipolar interaction. A(Mc)d A(T2)f qM2 × 10⁴g Mc T2 (s2) (kg/mol) (%) (ms) (%) | 26c53ed2764dc2ca9363fa8fbcd4bd767278f4420d60fd8e56db18d8188648b5 |
| PDF_PAGE:6 | In addition, 1H NMR spectrum of SiO2/A-SSBR-1 co-coagulated rubber is depicted in Fig. 2 (d) to investigate whether the Table 2 Structural parameters of SSBR and A-SSBR. Parameter Compound no. SSBR A-SSBR-1 A-SSBR-2 Mn g/mola 140,852 180,685 173,457 Mw g/molb 199,189 255,700 235,843 Polydispersity index ac 1.41 1.42 1.36 Styrene content (%) 19.4 20.7 18.5 Vinyl contentd (%) 48.5 49.0 50.7 a Number-average molecular weight. b Weight-average molecular weight. c Ratio of weight-average molecular weight to number-average molecular weight. d Content of 1, 2-butadiene structure. | 4fa5acba2af5af4c0f880e70f4b612017f3cc6596e80e06709f81fb64a2690ca |
| PDF_PAGE:6 | SBenzene-H, SAlkoxysilane-H, St%, Mn, MS, and E represent the peak area of hydrogen atoms of benzene, peak area of hydrogen atoms of alkoxysilane, styrene content, number-average molecular weight of polymer, molecular weight of styrene, and end-functionalized ef- ﬁciency, respectively. Moreover, “5” and “9” are respectively the hydrogen atom numbers of benzene and alkoxysilane, i.e., eSie (OCH3)3, and “2” implies the two functionalized ends of macro- molecular chains. The calculated values of end-functionalized ef- ﬁciency are shown in Table 3. In addition, 1H NMR spectrum of SiO2/A-SSBR-1 co-coagulated rubber is depicted in Fig. 2 (d) to investigate whether the | 7418e53beafa96748092b9ba10ad8304c2c0ec3f25fc92ad1ed381d05cce869c |
| PDF_PAGE:4 | Crosslink density (XLD) XLD measurements were carried out on a XLDS-15 crosslink density analyzer and NMR spectrometer (IIC Innovative Imaging Corporation, Blieskastel, Germany) with a magnetic ﬁeld intensity of 15 MHz at 80 °C. Rubber sample with a length of 8 mm and a diameter of approximately 5 mm was placed into a glass tube for the measurement. Totally 64 measurements at different values were carried out for determining the relaxation time. | fb0bf29c2b36320dba2ff5a1d0b6e4bd2df1a3f8fd2cc240aea66b96d6d7a14e |
| PDF_PAGE:6 | functionalized polymer macromolecular chains are chemically bounded to the silica particles through eSieOeSie bonds, which in turn decrease the amount of macromolecular chains’ free ends. In this way, there are chemical bondings rather than conventional physical adsorption between A-SSBR and silica after adding silica to rubber matrix and condensation reaction at high temperature. The eSieOeSie(CH2)3e bonds herein play a role in linking silica and rubber matrix. This particular kind of ﬁller-polymer interaction can be beneﬁcial to the improvements of A-SSBR/SiO2 composites’ comprehensive performances. 3.1.2. 1H NMR characterization and end-functionalized efﬁciency of A-SSBR After extracted by boiling ethanol solvent for 72 h, SSBR, A- SSBR-1, and A-SSBR-2 rubber samples were measured by 1H NMR, which spectra are shown in Fig. 2 (a)e(c) respectively. Table 3 End-functionalized efﬁciency values of SSBR and A-SSBR. Sample no. SSBR A-SSBR-1 A-SSBR-2 End-functionalized 0 75.5 71.0 efﬁciency (%) condensation reaction between A-SSBR-1 and silica is carried out. Compared NMR spectrum of A-SSBR-1 (Fig. 2 (b)) with that of SiO2/ A-SSBR-1 (Fig. 2 (d)), it can be seen that the two curves are similar except for the peak at 3.562 ppm in Fig. 2 (b), indicating that the e Sie(OCH3)3 groups of A-SSBR-1 disappear after the addition of silica powder. This only is caused by the condensation reaction between eSie(OCH3)3 groups of A-SSBR-1 and eSieOH groups of silica un- der the condition as described in Section 2.3.2, similarly according to the reported mechanism [40]. Thus, it demonstrates that the condensation reaction occurs and the silica-rubber chemical bondings are achieved. | 8a56e1e37d1512469875a8dcc858c508e00786d85d93cabc0b559d5da79ab528 |
| PDF_PAGE:6 | 2 (a)e(c) spectra exhibit no signal peak in the chemical shift of 6.20-6.85 ppm, indicating that the styrene units are randomly distributed rather than block-copolymerization for these three rubbers [39]. Also from Fig. 2 (a)e(c) spectra, in the chemical shift of about 3.562 ppm, i.e. | ca8110bdc4a886843d3b1df72b6c6b6ba6af80cb465fcd9a5c89b0b4cb8467c3 |
| PDF_PAGE:6 | For each group in 1H NMR spectra, the ratio of its signal peak area to its hydrogen atom number is equivalent. According to this principle, the ratio of the number of chain ends containing trimethoxyl-silylpropyl to total chain ends namely the end- functionalized efﬁciency therefore can be calculated by the ratio of the peak areas of benzene-H to alkoxysilane-H from the 1H NMR spectra, and the related equation is listed as follows: SBenzene-H=SAlkoxysilane-H ¼ ð5 × St% × Mn=MSÞ=ð9 × 2 × EÞ (2) 3.1.4. EDS characterization SSBR, A-SSBR-1 and A-SSBR-2 samples were heated in an alumina crucible at 600 °C for 6 h, and then the residues were measured by EDS characterization. The data for Si element content are listed in Table 4. From Table 4, the Si element contents of the two A-SSBR samples are much higher than that of SSBR sample; the Si element contents of A-SSBR-1 sample is slightly higher than that of A-SSBR-2 sample. This result is in accordance with the end- functionalized efﬁciency calculated by 1H NMR. The high Si element content of A-SSBR sample implies that it can only be derived from CPTMO-functionalized end groups, but low Si element content of SSBR sample can only be from impurities, conﬁrming the grafting reaction of CPTMO onto the ends of macromolecular chains of A-SSBR. | 16cdd573420e808b756d02cb1fcb9595c538035b8f4f90f1aea68e9805593f4a |
| PDF_PAGE:3 | 1H NMR (CDCl3): d ¼ 6.85-7.40 (aromatic proton in each random-copolymerized styrene unit), 6.20-6.85 (aromatic proton in each block-copolymerized styrene unit), 5.50-5.60 (aCHe pro- ton in each 1, 2-butadiene structural unit), 5.37-5.50 (eCHa and aCHe proton in each 1, 4-butadiene structural unit), 4.79-4.99 (aCH2 proton in each 1, 2-butadiene structural unit), and 3.40-3.60 ppm (proton in eSie(OCH3)3) [33-36]. FTIR (KBr): 3080-3020 (CeH stretching vibration peak of ben- zene), 1495-1453 (skeleton vibration peak of benzene ring), 968 (CeH bending vibration peaks of polybutadiene’s trans-1,4 struc- tures), 910 (CeH bending vibration peaks of polybutadiene’s vinyl structures), 728 (CeH bending vibration peaks of polybutadiene’s cis-1,4 structures), 1178 and 1090-1020 cm-1 (eSieOeC stretching vibration peaks) [37]. Thereafter, co-coagulated SiO2/A-SSBR-1 was prepared through a successive process of adding 5 hr (parts per hundred of rubber) silica powder to rubber solution, stirring and reﬂux at 85 °C for 3 h, Table 1 Amounts of all the used chemicals. Chemical Compound no. | 50fe8feadc809ad530e0319bf9121f0770b4b48b6edcf3e41954fa8dab196b06 |
| PDF_PAGE:12 | SSBRs with alkoxysilane-functionalization at two ends of macromolecular chains (A-SSBRs) were successfully synthesized, and were characterized by 1H NMR, FTIR, and EDS, respectively. The end-functionalized efﬁciency reaches 71-76%. | 55ad934539cb29b44d4f701fd033e7b8988265bd24728f99d09dcc3f557d9543 |
| PDF_PAGE:12 | The end-functionalized efﬁciency reaches 71-76%. The ﬁller-polymer interaction and silica dispersion can be signiﬁcantly improved by using A-SSBR as matrix. As a result, SiO2/A-SSBR composites exhibit low viscosities, good ﬂowabilities, low energy consumptions in process, high bound rubber contents, good mechanical properties, short relaxation times, low internal friction loss and heat build-up, as well as high wet skid resistance and low rolling resistance. | 5e45684ff6939e3b855b1ba1d86f57adb946ac0cb0b73afd680d8a317786e8bd |
