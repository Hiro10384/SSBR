---
schema_version: 1
visible_id: Journal-054
internal_id: 36250727-1482-56f1-af42-cf24cc7f09ac
library: journal
document_type: journal_article
interpretation_type: mechanical
locale: zh
availability: available
evidence_status: direct_text
source_sha256: e4d60a1c5ae7a2bd848ee7f4eefb3b2f5df69511e7730d3b23db8d79bfdde644
full_text_sha256: 1d9fa3d79181776e4fb312bc46b666abc2363cdb6f5117a7b783d5e701d2d1d7
skill_name: ssbr-canonical-mechanical
skill_version: 1.0.1
pipeline_version: ssbr-derived-v1.1
evidence_count: 12
---
# Journal-054 力学、DMA 与 Payne 效应专业解读

## 文献身份与分析范围

- **规范文献 ID：** Journal-054
- **文献库：** journal
- **分析范围：** 静态力学、动态力学、Payne 效应及其明确报告的测试条件
- **证据状态：** available

## 专业摘要

通过硅烷偶联剂APTES与环氧化改性，显著改善了二氧化硅在SSBR/ESSBR基体中的分散性与界面相互作用。APTES预分散（ESSBR/APTES/silica）表现出最优的力学性能与动态力学响应，而后再添加法（ESSBR/silica/APTES）分散性略逊。损耗因子在0°C和7%应变下分别作为湿地抓地力与滚动阻力的代理指标，显示改性体系在保持低滚阻的同时提升了湿地安全性。交联密度提升与填料网络破坏共同驱动了模量与硬度的优化，但牺牲了部分断裂伸长率。

## 方法与条件

| 方法 | 条件 | 证据 |
|---|---|---|
| 拉伸与硬度测试 | 标准单轴拉伸与邵氏硬度计测量 | M02@PDF_PAGE:8 |
| 动态热机械分析(DMA) | 应变/温度扫描测定储能模量(E')、损耗因子(tan δ)与动态剪切模量变化(ΔG') | M01@PDF_PAGE:9, M03@PDF_PAGE:6, M04@PDF_PAGE:8, M07@PDF_PAGE:5, M08@PDF_PAGE:6, M09@PDF_PAGE:6, M10@PDF_PAGE:6 |

## 结构化结果与比较

| 指标 | 样品/体系 | 数值 | 单位 | 比较与条件 | 证据 |
|---|---|---|---|---|---|
| 拉伸强度 | SSBR/TESPD/silica | 17.1 ± 0.6 | MPa | - | M02@PDF_PAGE:8 |
| 拉伸强度 | ESSBR/silica | 16.8 ± 0.5 | MPa | - | M02@PDF_PAGE:8 |
| 拉伸强度 | ESSBR/APTES/silica | 15.4 ± 0.9 | MPa | - | M02@PDF_PAGE:8 |
| 拉伸强度 | ESSBR/silica/APTES | 18.7 ± 0.6 | MPa | - | M02@PDF_PAGE:8 |
| 断裂伸长率 | SSBR/TESPD/silica | 388 ± 22 | % | - | M02@PDF_PAGE:8 |
| 断裂伸长率 | ESSBR/silica | 304 ± 10 | % | - | M02@PDF_PAGE:8 |
| 断裂伸长率 | ESSBR/APTES/silica | 253 ± 21 | % | - | M02@PDF_PAGE:8 |
| 断裂伸长率 | ESSBR/silica/APTES | 255 ± 22 | % | - | M02@PDF_PAGE:8 |
| 0°C下损耗因子 | ESSBR/APTES/silica | 1.329 | - | 较SSBR/TESPD/silica提升133%，较ESSBR/silica提升15% | M01@PDF_PAGE:9 |
| 7%应变下损耗因子 | ESSBR/APTES/silica | - | - | 较SSBR/TESPD/silica与ESSBR/silica降低14% | M03@PDF_PAGE:6 |
| Payne效应(ΔG') | SSBR/TESPD/silica | Highest | - | 填料-橡胶界面作用弱，分散差 | M07@PDF_PAGE:5 |
| Payne效应(ΔG') | ESSBR/silica | Lowest | - | 分散较好，填料-橡胶相互作用增强 | M07@PDF_PAGE:5 |

## 证据约束下的专业解释

- 二氧化硅羟基与ESSBR环氧基的开环反应有效破坏填料聚集体并增强界面相互作用，限制全应变范围内橡胶分子链滑移，从而降低能量耗散。 （M05@PDF_PAGE:8, M09@PDF_PAGE:6, M10@PDF_PAGE:6）
- APTES的引入进一步改善二氧化硅分散并提高交联密度，使力学性能达到最优，但导致断裂伸长率下降。 （M05@PDF_PAGE:8, M09@PDF_PAGE:6）
- 0°C下的tan δ作为轮胎湿地抓地力的代理指标，数值越高表明湿地安全性越好；7%应变下的tan δ作为滚动阻力的代理指标，数值越低意味着滚阻与油耗更低。 （M01@PDF_PAGE:9, M03@PDF_PAGE:6）
- SSBR/TESPD/silica中弱界面作用与差分散导致应变增加时填料-填料摩擦加剧，表现为高tan δ；而强界面作用抑制了低应变下的能量损失。 （M08@PDF_PAGE:6, M09@PDF_PAGE:6）

## 专业边界与限制

- 数值只在正文或表格明确报告时收录；未进行曲线数字化。tan δ 仅作为文献所述的性能代理，不能替代直接轮胎测试。
- tan δ数据仅作为湿地抓地力与滚动阻力的代理指标，未进行全尺寸轮胎直接路试验证。
- 交联密度仅通过动态力学趋势与tan δ峰高推断，未通过溶胀法或滴定法直接定量。
- 仅评估四种特定配方变体，更广泛的组分空间尚未探索。
- 本文件只使用同一规范文献包内的全文证据，不继承旧样本解读事实。

## 来源追溯

| Page | Evidence | SHA-256 |
|---|---|---|
| PDF_PAGE:9 | TABLE 3 Tan δ values at 0 C and Tg of the nanocomposites. Material Tan δ@0 C Tg/ C SSBR/TESPD/silica 0.570 -8.5 ESSBR/silica 1.151 1.9 ESSBR/APTES/silica 1.329 4.5 ESSBR/silica/APTES 1.230 3.8 attributed to higher cross-linking density.50,51 In general, the tan δ at 0 C is associated with the wet-skid resistance of the tires, with a higher tan δ indicating better wet-skid resistance.52,53 Compared with SSBR/TESPD/silica and ESSBR/silica, the tan δ at 0 C of ESSBR/APTES/silica enhances by 133% and 15%, respectively, which demon- strates excellent wet-skid resistance. | 3d1d6d08350ce1a170c59f12ddba18afdd7449cc8371a73cf49540e67774bf9b |
| PDF_PAGE:8 | TABLE 2 Mechanical properties of the nanocomposites. Tensile strength (MPa) Material SSBR/TESPD/silica 17.1 ± 0.6 388 ± 22 2.2 ± 0.2 12.2 ± 0.8 62.0 ± 0.3 ESSBR/silica 16.8 ± 0.5 304 ± 10 3.1 ± 0.4 16.5 ± 0.5 57.0 ± 0.7 ESSBR/APTES/silica 15.4 ± 0.9 253 ± 21 2.8 ± 0.1 / 57.9 ± 0.3 ESSBR/silica/APTES 18.7 ± 0.6 255 ± 22 3.2 ± 0.2 / 58.7 ± 0.9 Elongation at break (%) M100% (MPa) M300% (MPa) Hardness (HA) | 39b63d933adf167fac6b97bdc854c62afd834c1fbecd9194a62a1ae2f02526ca |
| PDF_PAGE:6 | ESSBR/silica/APTES has a higher tan δ than ESSBR/APTES/silica owing to inferior dispersion of silica. Tan δ of 7% strain is employed to characterize the rolling resistance of tires. Usually a lower tan δ, means that the tire has a lower rolling resistance.2,4,18 ESSBR/APTES/silica exhibits a 14% reduction in tan δ at 7% strain compared to SSBR/ TESPD/silica and ESSBR/silica, implying a lower roll- ing resistance and lower fuel consumption. | ee65279c255022e164329284bcc423fe64e4e5372939ebbf41aa3b194834a8ce |
| PDF_PAGE:8 | The dynamic mechanical properties of SSBR/TESPD/ silica, ESSBR/silica, ESSBR/APTES/silica and ESSBR/ silica/APTES nanocomposites are depicted in Figure 9, and Table 3 presents the data. Figure 9A reveals storage modulus (E') of the nanocomposites as a functional rela- tionship with temperature. Above the glass transition temperature, the filler network makes the rubber molec- ular chains less mobile, so the more serious filler aggre- gate, the higher E'.15,47,48 The SSBR/TESPD/silica has the highest E', and E' of ESSBR/silica obviously decreases. After the addition of APTES, ESSBR/APTES/silica and ESSBR/silica/APTES exhibit lower E' values compared to ESSBR/silica, demonstrating a better silica dispersion. This result is in agreement with the results of TEM and RPA. | 2ce7ca4db43d978c777c01ea002aea3641bbd04ccd76fd8fe2fb0c58077fb464 |
| PDF_PAGE:8 | Figure 8 depicts the stress–strain curves of the SSBR/ TESPD/silica, ESSBR/silica, ESSBR/APTES/silica, and ESSBR/silica/APTES nanocomposites and the related data are summarized in Table 2. The SSBR/TESPD/ silica exhibits the lowest modulus at 300% strain and the highest hardness owing to poor silica dispersion. After epoxidation modification, the ring-opening reac- tion of the hydroxyl groups on silica with epoxy groups of ESSBR effectively damages the filler aggre- gates and enhances the interfacial interaction. ESSBR/ silica has significantly higher modulus at 300% strain and lower hardness compared with SSBR/ TESPD/silica. When APTES is added, the hardness and mechanical properties of the nanocomposites are enhanced. But better silica dispersion and increased cross-linking density lead to a decrease in elongation at break. The highest cross-linking density of ESSBR/silica/APTES results in the better mechani- cal properties. | 9091c61d1ff785d892b138d1626addda352565617c738d64a28e17f81abba54b |
| PDF_PAGE:8 | For SSBR/TESPD/silica, more rubber molecular chains are embedded in the filler aggregates and fewer free chain segments result in lower tan δ peak. After epoxi- dation modification, the quantity of rubber chains embedded in the filler aggregates decreases, more rub- ber chains are involved in relaxation, so the tan δ peak of ESSBR/silica increases.5 After the introduction of APTES, the silica dispersion is further improved, and the tan δ peak of ESSBR/APTES/silica reaches the maximum. The tan δ peak of ESSBR/silica/APTES is slightly reduced compared to ESSBR/APTES/silica, which is probably FIGURE 8 Stress–strain curves of the nanocomposites. | 1614910a78603479fed68296e615c51fdb909de4177d25f3b0fafd671b044699 |
| PDF_PAGE:5 | The filler-filler network in composites is disrupted with increasing strain, resulting in a sharp decrease in G', which is known as the “Payne effect” and generally defined with the difference (ΔG') from initial G0' and G' at maximum strain.4,40–42 Figure 5A illustrates the effect of strain amplitude on G'. SSBR/TESPD/silica has the highest ΔG' and decreases quickly with the increasing strain, indicating weak filler-rubber interfacial interac- tion and poor silica dispersion. The ESSBR/silica shows the lowest ΔG' and a more stable plateau, demonstrating better silica dispersion and increased filler-rubber inter- action because of ring-opening reaction of silica with ESSBR. | 586ff5059dab833108efb1c59d898d794e7a6949eec5c9a364ac636e8dc0ec75 |
| PDF_PAGE:6 | At low strains, external forces are not sufficient to destruct the filler-filler networks, the viscosity between the macromolecular chains of the nanocomposites causes tan δ of the nanocompo- sites.18,45,46 The filler-filler network is disrupted with gradually increasing strain, the frictions of filler-filler and filler-rubber contribute to tan δ. In SSBR/TESPD/ silica, the rubber molecular chains encased in clusters of silica are difficult to move at low strain, which results in a low tan δ. The weak filler-rubber interfacial interaction and poor dispersion of silica form a high tan δ as the strain increases. | b050bdba57a5f2324e7653a944f5e7e88eb46a2efe4e557ec4e59988c8dbe394 |
| PDF_PAGE:6 | After epoxidation modifi- cation, the strong interfacial interaction of the silica- ESSBR limits the slip of the rubber molecular chains on the silica surface over the entire strain range, thus reducing energy dissipation.30 ESSBR/silica has a higher tan δ at low strain and a lower tan δ at high strain. ESSBR/APTES/silica has a lower tan δ com- pared to ESSBR/silica, which is mainly attributed to the incorporation of APTES, which further improves silica dispersion and enhances the cross-linking density of the nanocomposites. ESSBR/silica/APTES has a higher tan δ than ESSBR/APTES/silica owing to inferior dispersion of silica. | c9a961cd1aa64bbdeee607f4c1cb30b0a65255d506f72161e55b110f3e92d837 |
| PDF_PAGE:6 | In SSBR/TESPD/ silica, the rubber molecular chains encased in clusters of silica are difficult to move at low strain, which results in a low tan δ. The weak filler-rubber interfacial interaction and poor dispersion of silica form a high tan δ as the strain increases. After epoxidation modifi- cation, the strong interfacial interaction of the silica- ESSBR limits the slip of the rubber molecular chains on the silica surface over the entire strain range, thus reducing energy dissipation.30 ESSBR/silica has a higher tan δ at low strain and a lower tan δ at high strain. | b2bac82f819b4046a880e2056286d5d81ea69198e0b5493633e8260c82c7a3df |
| PDF_PAGE:11 | 2002;27(4):627-687. doi:10.1016/S0079-6700(01)00040-5 32. Influence of storage time and temperature and silane coupling agent on bound rubber formation in filled styrene- butadiene rubber compounds. | 75f4d57a49875d0e00b1eb25550368117cb72e122618922b9071a5b3ac936125 |
| PDF_PAGE:11 | Influence of storage time and temperature and silane coupling agent on bound rubber formation in filled styrene- butadiene rubber compounds. 2002;21(2):201-208. doi:10.1016/S0142-9418(01)00071-X 33. | 53bca3479a38cd14e0e5a5bff9b3022723967ae5266393ce59c979c129e745ec |
