---
schema_version: 1
visible_id: Journal-031
internal_id: 366d2256-fc17-5e4a-a064-a09e8d30ea07
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: df18c556e340f9aa6ee2058181e799d4f12dd063340455d139a50642b4869efb
full_text_sha256: 99b875cee7899a341e16b4120a0a280582f6c24262bb52b2c51d19f448616917
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-031 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-031
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

This study evaluates the effects of silanization temperature and time on bound rubber content, Payne effect, filler flocculation rate (FFR), and marching modulus intensity (MMI) in silica-filled SSBR tread compounds. Higher silanization temperature proves more effective than longer time for increasing chemically bound rubber; once chemically bound rubber exceeds approximately 35%, the Payne effect plateaus. Chemically bound rubber is the primary driver for FFR reduction, and its increase lowers free silane concentration, slowing filler-polymer coupling during vulcanization and reducing the marching modulus phenomenon.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| - | - | - |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Reference Condition Bound Rubber Content | - | - | % | Mixing Procedure A vs Mixing Procedure B | M02@PDF_PAGE:7 |
| Maximum Chemically Bound Rubber Content | - | ~40% / ~35% | % | Highest temperature 170°C (Procedure A) vs longest time 200 s (Procedure B) | M01@PDF_PAGE:7 |
| Payne Effect Plateau Threshold | - | ~35% | % | Corresponds to ≥160°C (Procedure A) or ≥200 s (Procedure B), beyond which filler-filler interaction no longer reduces | M03@PDF_PAGE:8 |
| FFR Reduction Threshold | - | >~20% / >~15% | % | FFR begins to decrease when total and chemically bound rubber contents exceed these values respectively | M09@PDF_PAGE:8, M10@PDF_PAGE:8 |
| Bound Rubber Testing Accuracy Tolerance | - | ±5% | % | Inherent accuracy limitation of bound rubber evaluation | M01@PDF_PAGE:7 |

## Evidence-Bounded Professional Interpretation

- Silanization temperature is more effective than time for bound rubber formation; higher polymer-filler coupling established during mixing may result in pre-scorch. (M01@PDF_PAGE:7)
- Once chemically bound rubber exceeds approximately 35%, further increases do not reduce filler-filler interaction, causing the Payne effect to plateau. (M03@PDF_PAGE:8)
- Chemically bound rubber strongly dictates silica flocculation behavior and FFR reduction, whereas physically bound rubber shows no correlation. (M09@PDF_PAGE:8, M10@PDF_PAGE:8)
- Higher bound rubber reduces free silane concentration, which may enhance filler-polymer coupling during vulcanization, slowing the coupling rate and resulting in a reduction of the marching modulus phenomenon. (M08@PDF_PAGE:13)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Bound rubber testing has a ±5% measurement tolerance, limiting data precision
- Payne effect reduction plateaus once chemically bound rubber reaches approximately 35%, preventing further filler network improvement by simply increasing bound rubber
- No direct tire road tests were conducted; MMI serves only as a rheological proxy for rolling resistance tendency
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:7 | Figure 4 shows the amount of bound rubber as a function of silanization temperature (mixing procedure A) and silanization time (mixing procedure B). Mixing condition (150 ◦C and 150 s) in both mixing procedures A and B was used as a reference silanization step. The bound rubber values corresponding to the reference silanization condition in Figure 4a,b show some diﬀerences. However, admittedly, the accuracy of the values of bound rubber tests is limited. When the actual values (Table 4) and the possible tolerance scale of the bound rubber evaluation (±5%) are taken into account, it can be stated that the values of the bound rubber corresponding to the reference silanization condition in Figure 4a,b are within the tolerance range. A higher amount of chemically bound rubber is observed when the compounds were mixed at a higher silanization temperature and a longer silanization time. It is well known that, already during mixing, some polymer–ﬁller coupling via the silane may occur, in the worst case resulting in pre-scorch. Thus, a higher degree of polymer–ﬁller coupling is already established during mixing at a higher silanization temperature or with a longer silanization time. For mixing procedure A, the amount of chemically bound rubber gradually increased along with silanization temperature, and a maximum value (~40%) was obtained at the highest silanization temperature employed, namely 170 ◦C. However, the maximum chemically bound rubber content (~35%) for mixing procedure B was observed after 200 s of silanization time and leveled oﬀfrom this point onwards. This indicates that the silanization temperature is more eﬀective for bound rubber formation than the silanization time. The physically bound rubber did not change, irrespective of the silanization conditions in e | 00bde5b67185b5bebab779172bcc0d36554f6f3579ecdeb71aceb1b56978b577 |
| PDF_PAGE:7 | Table 4. Amount of bound rubber of mixing procedures A and B corresponding to the reference silanization condition (150 ◦C and 150 s). Bound Rubbers Mixing Procedure A Mixing Procedure B Chemically 27% 29% Physically 8% 11% Total 35% 40% All the Payne eﬀect values of compounds mixed according to mixing procedures A and B and their chemically bound rubber content values show a good correlation, as shown in Figure 5, namely | 7904284f779fd79e1d0f7835820fa71a5ad42e03183a39e760c90c2b615ef90a |
| PDF_PAGE:8 | Another interesting point can be found in this ﬁgure. As was already stated based on Figure 3, from 160 ◦C onwards in mixing procedure A or 200 s in mixing procedure B, the Payne eﬀects level oﬀ, and at these points both mixing procedures reach the same chemically bound rubber content of approximately 35%, see Figure 4. This indicates that a further reduction of ﬁller–ﬁller interaction with increasing chemically bound rubber content does not occur when the amount exceeds 35%. | 4ab90b95d967510fd788d3ba91f1b49e0a663a60b0d03752ec007daea8b90789 |
| PDF_PAGE:4 | RPA Elite, TA Instruments, New Castle, DE, USA). The storage shear moduli (G’) were measured at a temperature of 100 ◦C, a frequency of 0.5 Hz, and varying strains in the range of 0.56%–200%. The Payne eﬀects were calculated from the diﬀerence in storage shear moduli at low strain (0.56%) and high strain (100%), that is, G’(0.56%)–G’(100%). | b10dcae7aa9ea8cc3b76dd4521d91f04fd9db9f6188cc36d54df82bd810835e1 |
| PDF_PAGE:10 | The maximum diﬀerence of MMI 0.5◦of the compounds in mixing procedure B is about 40% of mixing procedure A, and the MMI values in the range of 50 to 200 s of silanization time are almost the same. The MMI at 3◦plotted as a function of both silanization temperature and time, as shown in Figure 12, show good correlations, except for the compounds mixed at a very low silanization temperature of 120 ◦C or silanization time of 0 s. These exceptional MMI 3◦values can be explained by the intensity of ﬁller–ﬁller interaction still present at the early stage of silanization, as seen in Figure 3 with the high Payne eﬀects. | faff16c0d3787ab31c0f3a198a0bd62a0866907fefbed867989fe778249b215f |
| PDF_PAGE:6 | Then, the samples were removed from the toluene, dried at 105 ◦C for 24 h, and weighed. The chemically bound rubber content was also calculated according to Equation (5). The physically bound rubber content was calculated by subtraction of the chemically bound rubber content from the total bound rubber content. | cd8c4a19ba6d0fada837e7816451f2509579977f70c009bd78779637272151ec |
| PDF_PAGE:1 | For the present work, the eﬀect of silanization temperature and time on the marching modulus of silica-ﬁlled rubber was evaluated. The correlations between these mixing parameters and their eﬀect on the factors that have a strong relation with marching modulus intensity (MMI) were investigated: the amount of bound rubber, the ﬁller ﬂocculation rate (FFR), and the ﬁller–polymer coupling rate (CR). The MMI was monitored by measuring the vulcanization rheograms using a rubber process analyzer (RPA) at small (approximately 7%) and large (approximately 42%) strain in order to discriminate the eﬀects of ﬁller–ﬁller and ﬁller–polymer interactions on the marching modulus of silica-ﬁlled rubber compounds. | bcc73a6ace5c00bd750a71d1015a5d9028d15ebba782b363e37adfce2590fd35 |
| PDF_PAGE:13 | high amount of chemically bound rubber no longer aﬀects the silica ﬂocculation rate, indicating that the FFR has an upper and a lower limit. The consequence of a higher amount of chemically bound rubber is a lower concentration of free silane which may enhance the ﬁller–polymer coupling reaction during vulcanization. Therefore, as the amount of bound rubber increases, a slower ﬁller–polymer coupling rate is obtained during vulcanization and results in a reduction of the marching modulus phenomenon of silica compounds. | b82f1a5416c496e86247aedb6858ff33ade3422c5272783b28e6363dd61e6426 |
| PDF_PAGE:8 | FFR values of all mixing series are plotted against total and chemically bound rubber content of these compounds in Figure 7. The FFR values start to decrease when the total and chemically bound rubber contents exceed approximately 20% and 15%, respectively. No correlation was observed between FFR and physically bound rubber. | defb3ad39481105691bed6b0f3d85b157f0b6a798c33daa21c6019223ce6a181 |
| PDF_PAGE:8 | The FFR values start to decrease when the total and chemically bound rubber contents exceed approximately 20% and 15%, respectively. No correlation was observed between FFR and physically bound rubber. This means that it is only the chemically bound rubber that strongly inﬂuences the silica ﬂocculation behavior, and thus the degree of silanization is the key for FFR reduction. | 1868b1664820cb74d122dbe482b70bc81518b4aeb87a82249be1e5260db4a28a |
| PDF_PAGE:6 | Besides silanization temperature, the silanization time is also a major factor that enhances the degree of silanization. Even though the mixing temperature of all compounds in mixing procedure B reached 150 ◦C, a higher Payne eﬀect value is observed when a relatively short or no silanization time was applied. The compound according to mixing procedure B with no silanization time shows even a 7% higher Payne eﬀect level compared to the compound which was mixed at 120 ◦C | a9db8d1e03e3004b82d4c8eec5e38bbdd69fab61f92b4293d6a459fd8d168fd1 |
| PDF_PAGE:4 | In particular, silica ﬁllers have many -OH groups on their surface and thus form a strong ﬁller network in the rubber matrix via hydrogen bonding [28]. In general, the storage modulus of such ﬁlled rubber compounds decreases with increasing strain amplitude due to the breakdown of the ﬁller network. This eﬀect is commonly known as the Payne eﬀect, which is obtained from the diﬀerence in storage moduli between low strain and high strain amplitude [26,27]. | ab76743ac6e6cac4ee778e71ef0ddf682009343eb9c1498de7b1b3007dbc2ae9 |
