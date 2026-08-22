---
schema_version: 1
visible_id: Journal-034
internal_id: f4e2d201-d511-5441-9218-3b2a8d404560
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: en
availability: available
evidence_status: direct_text
source_sha256: 03e5c385be7f3ee5ae06c11ab718a92c08bf7c5e6956a9c8b6304f802c86f89b
full_text_sha256: ae3297f7b6316315a292f66ba4b6bae5b9084ba557d67a875b81e691bd2e28cf
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-034 Mechanical, DMA, and Payne Interpretation

## Document Identity and Scope

- **Canonical document ID:** Journal-034
- **Library:** journal
- **Scope:** static mechanical, dynamic mechanical, and Payne-effect evidence with reported test conditions
- **Evidence status:** available

## Professional Summary

Dynamic and static mechanical tests evaluated HTSSBR-PUs. Styrene side-group rigidity and hard segment (HS) content enhance tensile strength, though S35-45 exhibits anomalous strength due to oversized HS disrupting optimal crosslinking. DMTA indicates superior damping and a wide effective temperature range, driven by pronounced microphase separation.

## Methods and Conditions

| Method | Conditions | Evidence |
|---|---|---|
| Static Tensile Testing | CMT4104 electrical tensile tester, stretching rate 100 mm min−1 | M01@PDF_PAGE:6 |

## Structured Results and Comparisons

| Metric | Sample/System | Value | Unit | Comparison/Condition | Evidence |
|---|---|---|---|---|---|
| Storage modulus and tan δ vs temperature | - | - | - | Temperature increase triggers glass-to-rubber transition with sharp storage modulus drop | M12@PDF_PAGE:3 |
| Effective damping-temperature range definition | - | - | - | Temperature range where tan δ > 0.3 | M06@PDF_PAGE:4 |
| S35-45 tensile strength anomaly | S35-45 | - | - | Oversized HS causes uneven stress on crosslink network, breaking before large HS functions | M02@PDF_PAGE:4, M03@PDF_PAGE:4 |
| HS content effect on mechanical properties | - | - | - | Increased HS content promotes microphase separation, raising tensile strength and reducing elongation at break | M03@PDF_PAGE:4, M09@PDF_PAGE:3 |

## Evidence-Bounded Professional Interpretation

- High rigidity and steric hindrance of styrene side groups limit relative molecular chain slip, thereby increasing tensile strength. (M03@PDF_PAGE:4, M05@PDF_PAGE:4)
- HTSSBR-PUs feature self-reinforcing hard segments without additional fillers, exhibiting superior damping compared to common polyurethanes and unfilled SSBR composites. (M11@PDF_PAGE:4, M12@PDF_PAGE:3)
- Polyurethane microphase separation structures improve damping performance, driven by polarity differences between soft and hard segments. (M08@PDF_PAGE:4)

## Professional Boundaries and Limitations

- Values are included only when explicitly reported in text or tables; curves were not digitized. Tan delta remains a source-defined proxy and is not a direct tire test.
- Sample S35-45 exceeds optimal crosslink density due to oversized hard segments, weakening nanoscale reinforcement effects.
- Unfilled SSBR inherently possesses poor mechanical properties, relying on hard-segment self-reinforcement designs to compensate.
- This file uses only the current canonical package and does not inherit facts from legacy sample interpretations.

## Source Traceability

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:6 | The dynamic mechanical properties of the samples were investigated using Q800 (TA Instruments, America). The test was conducted at a strain, frequency, heating rate, starting temperature, and ending temperature of 0.1%, 1 Hz, 3 °C min−1, −100 °C, 100 °C, respectively. The static mechanical properties of the samples were obtained using a CMT4104 Electrical Tensile Tester (SANS) at a rate of 100 mm min−1 | ca317cb5f3147677162411c4874fccbcd34360aad0eabcdb40a8a69d9e125120 |
| PDF_PAGE:4 | Thus, samples showed increas- ing mechanical properties except S35-45 with a signiﬁcantly vis- ible increase in hard segment size (Figure 4). Although the aver- age hard segment size of S35-45 is large, there are actually many smaller hard segments scattered in the soft segment matrix, re- sulting in uneven forces on the crosslink network and break- age before the large size hard segment comes into function (Fig- ure 4a).[45] It may be caused by HTSSBR-PUs exceeding its opti- mal crosslink density.[46] This also explains the anomaly of S35-45 in tensile strength. Therefore, the uniformity of the cross-linking | 95fb059dacc44918f6ba973cc3fd67e6896fd4df418d172fcaef189835d5fd52 |
| PDF_PAGE:4 | This is mainly due to the high rigidity and steric hindrance of the styrene side group, which limits the relative slip between the molecular chains during the tensile process and consequently increases tensile strength. On the other hand, the crosslinking density of HTSSBR-PUs increases with the increase in the HS content, re- sulting in the increase in tensile strength and the decrease in elongation at break. However, sample S35-45 exhibited abnor- mal tensile-strength results, which may be attributed to the large size of HS, which weakened the reinforcing eﬀect of HS at the nanoscale.[32,33] HTSSBR-PUs exhibited a high loss factor, wide damping-temperature range, tunable damping, and good me- chanical performance, suggesting its potential to be used as a damping material under diﬀerent industrial conditions. | d6b7fa77bace7c53fa0880de3d3d42224919c421cb6e4a317c17d0c9b19a504f |
| PDF_PAGE:3 | Thus, the increase in the HS content promotes the degree of microphase separation by reduc- ing mutual dissolution, leading to a reduction in Tg.[26,27] The eﬀects of phenyl and HS contents on Tg were further veriﬁed by dynamic mechanical thermal analysis (DMTA) measurements (Figure 2b). Figure 2c shows X-ray diﬀraction (XRD) results for HTSSBR-PUs. The dispersion peak was observed near the peak at 2𝜃≈20°. | f0090672902236b5a21efe4bfd4e3c1ac04388523f1c2c02b8e1122cf64993a0 |
| PDF_PAGE:4 | Figure 2d shows the representative stress–strain curves of HTSSBR-PUs with diﬀerent structures (the test details are listed in Table S6, Supporting Information). Both the phenyl and HS contribute to promoting tensile strength. This is mainly due to the high rigidity and steric hindrance of the styrene side group, which limits the relative slip between the molecular chains during the tensile process and consequently increases tensile strength. | 6a432eba4a05e3fd79324c81a150b05f41c7d8e3875a709ed5dde9f25da8d849 |
| PDF_PAGE:4 | Damping materials dissipate energy through molecular-chain motion.[1] Tan 𝛿and eﬀective damping-temperature range (the temperature range at tan 𝛿> 0.3) are the commonly used pa- rameters to evaluate damping performance, and DMTA is the most commonly used test method to measure them.[28,29] Fig- ure 2b shows the eﬀects of phenyl and HS contents on the damp- ing properties and storage modulus of HTSSBR-PUs. The HS eﬀect on ΔT is similar to its eﬀect on the storage modulus. | cd8112e7005255223682f6d62012361f42569d074cd185551b71ac45a3813c0b |
| PDF_PAGE:4 | The size of the hard segment is closely related to the me- chanical properties. Large hard segments can withstand greater stress and produce stronger physical crosslinking networks (with chemical crosslinking networks). Thus, samples showed increas- ing mechanical properties except S35-45 with a signiﬁcantly vis- ible increase in hard segment size (Figure 4). | 2a42b8105363dbcc72c4e412429d915642906aa98afa57765acfcecd418646fd |
| PDF_PAGE:4 | The HS eﬀect on ΔT is similar to its eﬀect on the storage modulus. How- ever, HS has an opposite eﬀect on tan 𝛿. Compared to com- mon polyurethane materials, HTSSBR-PUs have superior damp- ing performance.[17,30,31] Previous studies suggested that the mi- crophase separation of polyurethane may improve its damping properties.[8] Polyoleﬁn-based polyurethanes usually have an ob- vious microphase-separation structure because of the great polar- ity diﬀerence between SS and HS and the absence of hydrogen bond between them. | 7716436f4b27ba701a9d17f1a52d546a7ba1558380edd0c04e65b9d040badae6 |
| PDF_PAGE:3 | The Tg of HTSSBR-PUs decreased with the increase in the HS content, which can be attributed to the increase in the phase separation (Figure 4). HTSSBRs are a nonpolar polyol, and there is no hy- drogen bond between SS and HS. Thus, the increase in the HS content promotes the degree of microphase separation by reduc- ing mutual dissolution, leading to a reduction in Tg.[26,27] The eﬀects of phenyl and HS contents on Tg were further veriﬁed by dynamic mechanical thermal analysis (DMTA) measurements (Figure 2b). | 28baa09c3ce8f5dfd1dd72e9ec3ceb8d0161bff7ae271c1cb25db25f5c27d7aa |
| PDF_PAGE:4 | HTSSBR-PUs with diﬀerent HS content. The area with high modulus corresponding to HS is shown as a bright area, and that with a low modulus corresponding to SS is shown as a dark area.[43,44] The prepared HTSSBR-PUs exhibited a clear phase separation and incompatibility between SS and HS due to the high HS content. | 8a5af608a3305489823db43ecc3f9919fef3cebbd701fb5197bde0011af4c5ec |
| PDF_PAGE:4 | We compare the damping properties of HTSSBR-PUs with those of polyurethane and SSBR composites in previous lit- eratures as displayed in Figure 3.[2,30,31,34-42] It is obvious that HTSSBR-PUs are superior to the common SSBR composites and polyurethane materials in terms of damping performance. Com- pared to SSBR composites, the hard segments of HTSSBR-PUs are self-reinforcing and require no additional curing process or ﬁller reinforcement. Moreover, the mechanical properties of un- reinforced SSBR are poor.[39] The soft segments of HTSSBR-PUs are highly designable and can be adapted to diﬀerent working en- vironments by changing the glass transition temperature com- pared to common polyurethane elastomers. | de86977bdbc21614e381f647c00d4cdc1acf96280407f5b0e0ab911446c2aa45 |
| PDF_PAGE:3 | Figure 2b shows the change in the storage modulus and tan 𝛿(loss factor) with the temperature, and the damping data are summarized in Table S5 in the Supporting Information. Increas- ing the temperature resulted in a transition from the glass state to the rubber state with a sharp drop in the storage modulus dur- ing the transition. | f36ab5d5b333d691022fce1b34bf36b237491e1c805b19156e17a7901b244de8 |
