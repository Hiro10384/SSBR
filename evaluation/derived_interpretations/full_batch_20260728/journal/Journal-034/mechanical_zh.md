---
schema_version: 1
visible_id: Journal-034
internal_id: f4e2d201-d511-5441-9218-3b2a8d404560
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: 03e5c385be7f3ee5ae06c11ab718a92c08bf7c5e6956a9c8b6304f802c86f89b
full_text_sha256: ae3297f7b6316315a292f66ba4b6bae5b9084ba557d67a875b81e691bd2e28cf
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-034 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-034
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过动态与静态力学测试评估HTSSBR-PUs性能。苯乙烯侧基刚性与硬段（HS）含量提升拉伸强度，但S35-45因HS尺寸过大导致交联网络受力不均而强度反常。DMTA表明其具备优异阻尼特性与宽有效温域，微相分离结构是核心机制。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 静态拉伸测试 | CMT4104电子拉力机，拉伸速率100 mm min−1 | M01@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 储能模量与tan δ随温度变化 | - | - | - | 温度升高引发玻璃态向橡胶态转变，储能模量急剧下降 | M12@PDF_PAGE:3 |
| 有效阻尼温域定义 | - | - | - | tan δ > 0.3对应的温度区间 | M06@PDF_PAGE:4 |
| S35-45拉伸强度异常 | S35-45 | - | - | HS尺寸过大导致交联网络受力不均，大尺寸HS未及发挥作用即断裂 | M02@PDF_PAGE:4, M03@PDF_PAGE:4 |
| HS含量对力学性能影响 | - | - | - | HS含量增加促进微相分离，提高拉伸强度并降低断裂伸长率 | M03@PDF_PAGE:4, M09@PDF_PAGE:3 |

## 证据约束下的专业解释

- 苯乙烯侧基的高刚性和空间位阻限制分子链相对滑移，从而提升拉伸强度。 （M03@PDF_PAGE:4, M05@PDF_PAGE:4）
- HTSSBR-PUs的硬段自增强且无需额外填料，阻尼性能优于普通聚氨酯和未填充SSBR复合材料。 （M11@PDF_PAGE:4, M12@PDF_PAGE:3）
- 聚氨酯的微相分离结构可改善阻尼性能，极性差异驱动软硬段分离。 （M08@PDF_PAGE:4）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- S35-45样品因硬段尺寸过大超出最佳交联密度，导致纳米尺度增强效应减弱。
- 未填充SSBR本身机械性能较差，依赖硬段自增强设计弥补。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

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
