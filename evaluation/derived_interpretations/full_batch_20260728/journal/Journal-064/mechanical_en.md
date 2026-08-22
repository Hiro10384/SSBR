---
schema_version: 1
visible_id: Journal-064
internal_id: 74112100-d7c9-5570-811d-ebe30b11a54c
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 3cb7a22915589eba782a8a142fc5a655b8ebaa9150686001b6a3874985790b6d
full_text_sha256: 66be04963066c10c13fae6c5fd1baf622d777c3cb8a56fe2e7563cf2835c663f
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-064 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-064
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Chemical grafting of ITPB onto silica-filled SBR composites significantly improved filler dispersion and interfacial interaction, optimizing crosslink density and static mechanical properties. However, ITPB introduction increased free end chains, raising rolling resistance (tanδ at 60 °C), while direct physical blending of ITPB reduced tensile strength and modulus.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Tensile testing | Dumbbell-shaped strips (gauge length 25 mm, width 6 mm, thickness 2 mm), universal testing machine, rate 500 mm/min | M01@PDF_PAGE:10, M06@PDF_PAGE:4 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Tensile Strength | P0-SBR | 11.3 | MPa | Control baseline | M02@PDF_PAGE:11 |
| Tensile Strength | ITPB-SBR | 10.8 | MPa | Lower than P0-SBR | M02@PDF_PAGE:11 |
| Tensile Strength | P5-SBR | 12.6 | MPa | Highest value | M02@PDF_PAGE:11 |
| Tensile Strength | P10-SBR | 10.5 | MPa | Decreased | M02@PDF_PAGE:11 |
| Fracture Strength | P0-SBR | 169.2 | N | Control baseline | M02@PDF_PAGE:11 |
| Fracture Strength | ITPB-SBR | 135.6 | N | Reduced | M02@PDF_PAGE:11 |
| Fracture Strength | P5-SBR | 185.0 | N | Highest value | M02@PDF_PAGE:11 |
| Elongation at Break | P0-SBR | 412.1 | % | Control baseline | M02@PDF_PAGE:11 |
| Elongation at Break | ITPB-SBR | 469.5 | % | Increased | M02@PDF_PAGE:11 |

## Evidence-Bounded Professional Interpretation

- Shore hardness progressively increased with liquid rubber addition, attributed to a higher degree of vulcanization forming a denser cross-linking network. (M01@PDF_PAGE:10)
- Direct physical addition of ITPB reduced tensile modulus and tensile strength, attributed to plasticizing effects during processing and reduced rubber-filler interactions. (M01@PDF_PAGE:10)
- Chemical grafting concentrates ITPB at the silica-rubber interface, enhancing interfacial interaction and cross-link strength, yielding optimal reinforcement for P5-SBR. (M08@PDF_PAGE:13, M10@PDF_PAGE:11)
- tanδ at 0 °C serves as a proxy for wet skid resistance; P0-SBR shows the highest value, indicating ITPB does not enhance wet skid resistance. (M03@PDF_PAGE:14)
- tanδ at 60 °C serves as a proxy for rolling resistance; values increase with ITPB modification due to an increase in free end chains. (M03@PDF_PAGE:14, M04@PDF_PAGE:14)
- Peak height of tan δ indirectly indicates filler dispersion; uniform dispersion minimizes restriction on rubber chain motion caused by filler-filler interactions. (M08@PDF_PAGE:13)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- tanδ is used solely as a proxy for tire wet skid resistance and rolling resistance, without direct tire testing validation.
- Only a limited number of ITPB loading levels were evaluated, not covering the full concentration range.
- Crosslink density calculations are derived from DMA data rather than direct chemical titration methods.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:10 | Based on the characteristics of the rubber vulcanization process observed, we devel- oped corresponding vulcanization parameters for each formulation. Rubber compounds with varying compositions were placed into a hot-press molding machine and vulcanized at 160 ◦C, with the vulcanization time controlled to t90 + 3 min. Rubber samples with different performances were produced. The samples were subjected to stress–strain testing using a universal testing machine at a rate of 500 mm/min, and Shore hardness was measured with a Shore hardness tester, as detailed in Table 5. The hardness test results indicate that the Shore hardness of the rubber progressively increased with the addition of liquid rubber, which was attributed to the increased degree of vulcanization upon the addition of liquid rubber. A higher vulcanization degree generally leads to a denser cross-linking network and a consequently higher hardness. The results of the rubber tensile modulus and elon- gation at break indicate that the tensile modulus of the ITPB-modified silica-filled rubber exhibits little variation. In contrast, the direct addition of ITPB reduced the tensile modulus of the rubber. This was attributed to the plasticizing effect of ITPB during processing, which enhances the elasticity of the resulting rubber. Figure 6 presents the stress–strain curve of the rubber during tensile testing. Tensile testing revealed that the tensile strength of rubber that directly incorporated ITPB decreased compared to the control sample without ITPB. This reduction was due to the reduced interaction between rubber and filler in the ITPB-SBR sample, suggesting that direct addition of ITPB does not enhance tensile performance. In the case of rubber modified with precipitated silica, the tensile strength of P10-SBR | 3967fc88ea4cd77dba980ce00a3e9f4f71a8bfcdd84a130a0d13c8389533c66c |
| PDF_PAGE:11 | Sample Tensile Strength/MPa Fracture Strength/N Elongation at Break/% P0-SBR 11.3 169.2 412.1 0.027 62 2.01 ITPB-SBR 10.8 135.6 469.5 0.023 64 1.70 P2-SBR 11.2 157.3 420.9 0.027 64 2.08 P5-SBR 12.6 185.0 441.5 0.028 65 2.15 P10-SBR 10.5 154.80 374.9 0.028 66 2.23 Table 5. Mechanical properties and crosslink density of the rubber. Crosslink Density/10−4 Tensile Modulus/MPa Shore Hardness mol/cm3 | a3c5324918580831f022f700896c4bfe6c890f1d45f889cc669a88cb0387bd64 |
| PDF_PAGE:14 | A higher tanδ (0 ◦C) indicates better wet skid resistance [38,39], while a higher tanδ (60 ◦C) reflects greater rolling resistance [40,41]. P0-SBR rubber shows the highest tanδ (0 ◦C), suggesting that the use of ITPB does not enhance the wet skid resistance. Conversely, the tanδ (60 ◦C) of rubber modified with ITPB increases relative to P0-SBR, indicating that while ITPB improves silica dispersion, it also introduces numerous free end chains, thereby increasing the rolling resistance of the rubber. | 6c8e5d45339c1edbe1ecddc6cfc2f234b732744ff3828aab4d2a3dd4e82d8fac |
| PDF_PAGE:14 | As illustrated in Figure 9, the addition of ITPB leads to an increase in the glass transition temperature of the rubber products owing to the increased number of cross-linking points. tanδ values also serve to evaluate the wet skid resistance and rolling resistance of rubber composites. A higher tanδ (0 ◦C) indicates better wet skid resistance [38,39], while a higher tanδ (60 ◦C) reflects greater rolling resistance [40,41]. | 473e31867319a37b28b2c79ba035e84dbbd315557b2226b9d56a9ad0be5db0d4 |
| PDF_PAGE:5 | In this study, the dynamic thermomechanical properties of the rubber strips were measured using a DMA (Q800, TA Instruments, New Castle, DE, USA). The testing was conducted over a temperature range of −60 ◦C to 60 ◦C, with a heating rate of 3 ◦C/min and a tensile strain of 0.1%. The frequency of the test was set at 10 Hz. | 81f15048c38d27913c9282754ddaa1bdebfbb396d5b700e176a28a6e66795198 |
| PDF_PAGE:4 | The samples were cut into dumbbell-shaped strips with a gauge length of 25 mm, a width of 6 mm, and a thickness of 2 mm. A computer-controlled Universal Testing Machine was used to perform tensile testing at a rate of 500 mm/min. The tensile strength, breaking force, tensile modulus, and elongation at break of the rubber strips were measured and recorded. | 1294f15dfcec35d58e71c4d58ee3690e6e0882bbd5169ee7d58363fd072cf0e2 |
| PDF_PAGE:1 | Compared to the widely used carbon black, silica can mitigate adverse environmental impacts [10,11]. For rubber composites, the dispersion of fillers and their interaction with the rubber matrix are critical determinants of both dynamic and static mechanical properties [12–15]. The surface of silica, bearing hydroxyl groups, ex- hibits a degree of polarity, which adversely affects its compatibility with non-polar rubbers such as styrene–butadiene rubber (SBR) [16–18]. | 4ade595b076770174685e398509c4e00d348dfc66685b1a20a6f74b8b2f92391 |
| PDF_PAGE:13 | 3.2.4. Dynamic Mechanical Thermal Performance Analysis The results of the cross-link density calculations are presented in Table 5. It is evident that using liquid rubber to modify silica increases the rubber’s cross-link density, and this density increases according to the amount of liquid rubber that is added, indicating that more cross-linking points are formed. Although the direct addition of liquid rubber to physically blended silica-filled rubber improves flowability, the shorter molecular chains of the liquid rubber are not conducive to the formation of cross-linking networks, resulting in a lower cross-link density compared to P0-SBR. In contrast, for chemically modified fillers, functionalized liquid rubber that is pre-grafted onto the silica surface is mainly concentrated at the interface between silica and the rubber matrix. This approach does not disrupt the intrinsic cross-linking but enhances the compatibility and interaction between silica and rubber, thereby improving both cross-link strength and density. Figure 9 depicts the temperature-dependent tanδ curves of vulcanized rubber under 0.1% strain, allowing for an investigation of the interfacial effects of silica on the movement of rubber chains. Generally, the peak value of tanδ reflects the mobility of rubber’s molec- ular chains. After the formation of a filler network, the aggregation of fillers restricts the motion of rubber chains. The decrease in the peak height corresponds to the reduction in the amount of rubber that does not participate in the glass transition process. Thus, the peak value of tan δ also indirectly indicates the dispersion of fillers within the rubber matrix. When fillers are uniformly dispersed, the restriction on rubber chains caused by filler–filler interactions is minimized | d9dcfd8f022158a4732cf3a811e522f97d0621741d817eece597de05f668fadb |
| PDF_PAGE:3 | After mixing, the rubber sheet produced with the desired thickness was allowed to stand for 24 h. The curing characteristics of the compounded rubber were assessed using a rheometer to determine the optimal cure time, t90. The vulcanized rubber compound was molded on a flat vulcanizing machine at 160 ◦C and 15 MPa for t90 + 3 min. | 68cec9247228a40715a98b68c9d10cb418c1fb1307e8b637a5ff8fd522aa28ca |
| PDF_PAGE:11 | zones due to the reduced chemical interface interactions between silica particles enhances the reinforcing efficiency of silica, yielding the best reinforcement effect for the rubber. Table 5. Mechanical properties and crosslink density of the rubber. Crosslink Density/10−4 Tensile Modulus/MPa Shore Hardness mol/cm3 As illustrated in Figure 2, the physical shielding effect of the long polymer chains effectively prevents grafted silica particles from agglomerating with other silica particles, thereby enhancing their dispersion. However, the flexible and elastic nature of ITPB molecules can also lead to the formation of a silica network, where some grafted silica particles may connect, resulting in slightly larger agglomerate sizes. Additionally, as shown in Figure 7, the double bonds present in the grafted ITPB on silica participate in the rubber vulcanization process. This involvement strengthens the chemical interactions between the silica and SBR rubber, ultimately improving the mechanical strength of the composite [28]. | 9e052bcc9b1546525487846c55d33d146c5fad55db60ef944e586ae5bde5c87f |
| PDF_PAGE:14 | These composites were compared with unmodified silica-filled rubber and physically blended silica-filled rubber to investigate the impact of different modification methods and ITPB quantities on the dispersion of silica in butadiene–styrene rubber, the silica–rubber interface structure, and the rubber’s overall properties. Compared to physical blending modifications, chemical modifications significantly enhance the dispersion of silica and the strength of the interface interaction, resulting in superior static and dynamic mechanical properties for the rubber composites. When using chemically modified silica, the tensile strength first increases and then decreases with increasing ITPB content. | 280bbbe48d4c1bf0c8bb2b3aa75514b03afc72cd13552400474a3620f2a67b2e |
| PDF_PAGE:5 | Dynamic Mechanical Analysis (DMA) was utilized to assess the relationship between the mechanical properties of viscoelastic materials and time, temperature, or frequency. In this study, the dynamic thermomechanical properties of the rubber strips were measured using a DMA (Q800, TA Instruments, New Castle, DE, USA). | 1e1620ef9b99e7c6a3a02c450da5d94b6eedbb7504ce670e13ed942ee9ee6c30 |
