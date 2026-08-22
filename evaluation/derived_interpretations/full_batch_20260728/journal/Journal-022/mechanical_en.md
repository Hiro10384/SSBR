---
schema_version: 1
visible_id: Journal-022
internal_id: 93191a56-9e7e-586d-ae57-2c5da51f735c
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 10aa7c17ec469c978c536f247a81c31badd353ed8cfc51bfe341a8ff514292dc
full_text_sha256: fdb2ab1734a703dbb14bca424e6d71e086a6ba4d07b4289139ba26aa4b507690
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-022 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-022
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Modulating interfacial interaction modes from single hydrogen bonds to dual hydrogen/covalent bonds and finally to single covalent bonds enhances the filler-rubber interface, significantly increasing bound rubber content, crosslink density, and filler network strength. Mechanical and rheological tests demonstrate that modified composites exhibit superior comprehensive performance in wet skid resistance, rolling resistance, and dynamic modulus compared to conventional systems.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile mechanical properties testing | CMT4104 Electrical Tensile Tester according to ASTM D638 with a tensile rate of 500 mm min⁻¹ | M04@PDF_PAGE:3 |
| Dynamic mechanical thermal analysis (DMTA) | VA3000 DMTA in tension mode at 10 Hz with a heating rate of 3 °C min⁻¹ from 80 to 100 °C | M04@PDF_PAGE:3 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Bound rubber content | Silica/SSBR-g-MPL70 | 20.56 | % | Lower than other modified systems | M02@PDF_PAGE:5 |
| Bound rubber content | Silica/SSBR-g-MUA70 | 39.32 | % | Higher than MPL70, lower than MPTES series | M02@PDF_PAGE:5 |
| Bound rubber content | Silica/SSBR-g-MPTES13 | 55.28 | % | - | M02@PDF_PAGE:5 |
| Bound rubber content | Silica/SSBR-g-MPTES42 | 67.82 | % | - | M02@PDF_PAGE:5 |
| Bound rubber content | Silica/SSBR-g-MPTES70 | 46.23, 57.61, 80.20 | % | Maximum value reaches 80.20% | M02@PDF_PAGE:5 |
| Tensile strength increase | Silica/SSBR-g-MUA70 | 73.3 | % | Compared with silica/SSBR | M03@PDF_PAGE:7 |
| Tensile strength increase | Silica/SSBR-g-MUA70 | 23.8 | % | Compared with silica/SSBR/Si69 | M03@PDF_PAGE:7 |
| tan δ at 0 °C ordering (proxy for wet skid resistance) | All silica/F-SSBR vulcanizates | - | - | silica/SSBR < silica/SSBR/Si69 < silica/SSBR-g-MPL70 < silica/SSBR-g-MUA70 < silica/SSBR-g-MPTES70 | M06@PDF_PAGE:8 |
| tan δ at 7% strain ordering (proxy for rolling resistance) | All silica/F-SSBR vulcanizates | - | - | silica/SSBR > silica/SSBR/Si69 > silica/SSBR-g-MPL70 > silica/SSBR-g-MUA70 > silica/SSBR-g-MPTES70 | M08@PDF_PAGE:6 |
| Storage modulus G0 ordering at high-elastic state | All silica/F-SSBR vulcanizates | - | - | silica/SSBR > silica/SSBR/Si69 > silica/SSBR-g-MPL70 > silica/SSBR-g-MUA70 > silica/SSBR-g-MPTES70 | M07@PDF_PAGE:6, M02@PDF_PAGE:5 |

## Evidence-Bounded Professional Interpretation

- Interfacial interaction modes follow an order of single hydrogen bonds to dual hydrogen/covalent bonds to single covalent bonds, directly causing gradual increases in bound rubber content and filler-rubber bridging networks. (M01@PDF_PAGE:4)
- Destruction of filler-filler networks can be ignored at low DMTA strains; macromolecular chain segment relaxation is the main source of internal friction loss in the glass-transition zone. Enhanced interfacial interactions restrict trapped rubber chains, thereby decreasing tan δmax. (M05@PDF_PAGE:7)
- The tan δ curve divides into two zones: below 3.6% strain, viscous properties of effective deformable polymer dominate; above 3.6% strain, gradual destruction of filler-filler networks dominates internal friction changes. (M11@PDF_PAGE:6)
- Strong covalent bond-derived filler-rubber networks in MPTES70 improve dispersion but significantly restrict chain movement, leading to elevated G0 and the lowest tan δ values across the entire strain range. (M07@PDF_PAGE:6, M12@PDF_PAGE:6)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- DMTA temperature range is limited to 80–100 °C, failing to cover the wide temperature spectrum of actual tire service conditions.
- tan δ serves only as a proxy for wet skid resistance and rolling resistance without direct tire bench testing validation.
- Crosslink density determined via static equilibrium swelling may not fully capture dynamic network behavior under deformation.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:4 | In ller-lled rubber composites, the rubber that is chemi- cally or physically bound to the silica surface is called bound rubber.16 The ller–rubber interfacial interaction can aﬀect the bound rubber content.35 Therefore, the measurement of bound rubber content is usually used to study the interfacial interac- tion between the ller and rubber.36,37 As the interfacial inter- action modes between silica and F-SSBRs followed the order single hydrogen bonds to dual hydrogen/covalent bonds to single covalent bonds, the compounds were ordered as follows with respect to the bound rubber contents: silica/SSBR-g-MPL70 < silica/SSBR-g-MUA70 < silica/SSBR-g-MPTES70, as listed in Table 1. The results indicated that the ller–rubber networks, which were formed through rubber chain bridges anchored onto adjacent llers,38–40 increased gradually with the improving interfacial interactions. | 3d38bc60830e1e0943f8969fc745dd1d024c257fd04c3223cdae3cb009ad16c6 |
| PDF_PAGE:5 | Table 1 Bound rubber contents of silica/SSBR, silica/SSBR/Si69, and silica/F-SSBR compounds Silica/ SSBR Silica/SSBR/ Si69 Silica/SSBR-g- MPL70 Silica/SSBR-g- MUA70 Samples Bound rubber content (%) 18892 \| RSC Adv., 2019, 9, 18888–18897 This journal is © The Royal Society of Chemistry 2019 Silica/SSBR-g- MPTES13 Silica/SSBR-g- MPTES42 Silica/SSBR-g- MPTES70 20.56 39.32 55.28 67.82 46.23 57.61 80.20 | ba6f1a79262b6db67e5edb1cbfc8dcef142ae70d74a91519212b9261b71b6b44 |
| PDF_PAGE:7 | In addition, the improved crosslink densities of the silica/F-SSBR vulcanizates were also responsible for the decrease in elongation at break. The mechanical properties of the silica/SSBR-g-MUA70 vulca- nizates were superior to those of silica/SSBR-g-MPL70 and silica/SSBR-g-MPTES70 vulcanizates. Moreover, the tensile strength of the silica/SSBR-g-MUA70 vulcanizates increased by 73.3% and 23.8% compared with those of the silica/SSBR and silica/SSBR/Si69 vulcanizates. | 344b1255e0e1d15bd1ef43c9fd1d3858a2829028f97536e29365877b97a6027e |
| PDF_PAGE:3 | The crosslink densities of silica/F-SSBR vulcanizates were measured by swelling experiments with toluene as the solvent according to the reported method21 (see ESI†). The mechanical properties of the composites were carried out by a CMT4104 Electrical Tensile Tester according to ASTM D638 with the tensile rate of 500 mm min 1. The viscoelastic properties of the silica/SSBR vulcanizates were measured on a VA3000 DMTA at 10 Hz using a tension mode with a heating rate of 3 °C min 1 from 80 to 100 °C. | 2d3096b69e2e9c7bf971cf73347bebc62fc6203ca09335b1b0529f9ab7f7001d |
| PDF_PAGE:7 | The crosslink densities of all vulcanizates were determined by means of equilibrium swelling measurement, and the results are listed in Table 3. The crosslink densities of the silica/F-SSBR vulcanizates increased gradually with improving interfacial The destruction of the ller–ller networks can be ignored owing to the rather low strain in DMTA experiments;12 there- fore, the macromolecular chain segment relaxation is the main source of internal friction loss in the glass-transition zone. The decreased ller–ller networks reduced the number of rubber chains trapped in them, enhancing the eﬀective volume of the rubber chains and leading to a high value of tan d at Tg (tan dmax).7,9,50–52 However, the tan dmax value will decrease when enhanced interfacial interactions exist in the vulcanizates.21,43 | 96cf415466d97e3a57878a49ce48f83d27b4164dd377b63adba017874a953fc5 |
| PDF_PAGE:8 | In the tire industry, it is well known that a high tan d value at 0 °C (tan d (0 °C)) implies excellent wet skid resistance.55 As presented in Fig. 8(C) and Table S6,† the vulcanizates were ordered as follows with respect to the wet skid resistances: silica/SSBR < silica/SSBR/Si69 < silica/SSBR-g-MPL70 < silica/ SSBR-g-MUA70 < silica/SSBR-g-MPTES70, indicating that the gradually improving interfacial interaction was benecial to improving the wet skid resistance. | 7e8f2b45e87318870e0d91f128f140e205f27d528fdb181f24b994ecba88b2dc |
| PDF_PAGE:6 | As observed above in the TEM micrographs, the dispersion of silica in the silica/SSBR-g-MPTES70 composite was better than that in the silica/SSBR-g-MUA70 composite. However, why did the Payne eﬀect of the silica/SSBR-g-MPTES70 composite increase? This was because not only the ller–ller networks but also the ller–rubber networks can lead to the improvement of G0 in the ller-lled rubber compos- ites.21,38–40,43,46 For the silica/SSBR-g-MPTES70 composite, the strong ller–rubber networks resulting from the covalent bond interactions improved the amount and the extent of F-SSBR chains that were restricted to movement. | ee7c139a4426e9cd8a08e865f3f0ba9d5ce8db3560155d100a5be57ce434857f |
| PDF_PAGE:6 | The lower tan d value at 7% strain is favorable for rolling resistance in the tire industry.43,47 As observed in Fig. 6(D) and Table S4,† the composites were ordered as follows with respect to the rolling resistances: silica/SSBR > silica/SSBR/Si69 > silica/ SSBR-g-MPL70 > silica/SSBR-g-MUA70 > silica/SSBR-g-MPTES70. | 53a55be365adc802b1eb700af20d772ad1bf447b11915d6df5ab9cffc6144d64 |
| PDF_PAGE:3 | The compounds were analyzed over the strain range of 0.28–400% at 1 Hz. The vulcanizates were measured over the strain range of 0.28–41.99% at 10 Hz. The silica occulation extent during vulcanization was calculated by measuring the change of storage modulus of the composite before and aer vulcanization using RPA 2000 instrument (Alpha, USA). | 305e61fa92d53108b3a06d02fa29769d5e1fbf971204b783ed56deb256d612ec |
| PDF_PAGE:2 | The weight loss values of silica/F-SSBR compounds were measured using a Q5000-TA instrument from 40 to 750 °C under nitrogen atmosphere. The heating rate was 10 °C min 1. The bound rubber content was measured according to the re- ported method.20 Filler networks were analyzed using an RPA | bafcca09f2626f71a43d663122332245c6ea04fd8eb2edf80c99cdebb02b2e67 |
| PDF_PAGE:6 | The tan d–3% curves in Fig. 6(D) could be divided into two zones. In the rst zone (3% < 3.6%), the viscous property of the eﬀective deformable polymer is the main source of internal friction loss because ller–ller networks are not easily destroyed at low strains.9,43,45 In the second zone (3% > 3.6%), the ller–ller networks are gradually destroyed with increasing strain. | 5b71b469f0e99dedbd5e9c4b8bddff0f926bb47db831b5358489f048ce6e6200 |
| PDF_PAGE:6 | Moreover, the tan d values decreased gradually in the order of silica/SSBR-g-MPL70, silica/SSBR-g-MUA70, and silica/SSBR-g- MPTES70 owing to the gradually improving interfacial interac- tion; the tan d values in the silica/SSBR-g-MPTES composites decreased gradually with increasing MPTES contents. The quite strong interfacial interaction in the silica/SSBR-g-MPTES70 composite led to the lowest tan d values among all of the vulcanizates within the entire strain range. | 44465b885cab2f10b51791f37afa33f36b91de512f4196c3dd3e46d4a1c9fcd8 |
