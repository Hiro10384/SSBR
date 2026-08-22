# 2026-07-28 期刊 DOI 与旧版解读错配终审

## 结论

- `Journal-067` 不是无 DOI 文献。现有 PDF 首页、PDF 元数据和出版商记录均给出
  `10.3390/polym13050698`。其原始 PDF SHA-256
  `3c1c5f22ae7b7ada08aacbeeee4a7a1a5b0330de421b050143664de6486f82a7`
  保持不变；中文、英文摘要及正式记录已经统一到该 DOI。
- 旧版与规范库的 16 行 DOI 差异不等于 16 篇缺失论文。这 16 行包含 15 个旧 DOI
  字符串，其中 `SSBR-018` 与 `SSBR-021` 指向同一篇论文。
- 最终分类为：7 篇应补论文、3 篇已存在论文、5 条错误 DOI 写法。
- 7 篇应补论文当前已成为 `Journal-070` 至 `Journal-076`，均具备独立 PDF、
  中英文摘要、页码化全文、唯一哈希、注册表记录和主索引分块。
- 旧版 `mechanical.md`、`dsc.md`、`nmr.md`、`tem.md` 未复制进错误的正式论文包，
  也未进入规范主索引。

## Journal-067

| 项目 | 结果 |
|---|---|
| 正式编号 | Journal-067 |
| DOI | 10.3390/polym13050698 |
| 英文题名 | Influence of Treated Distillate Aromatic Extract (TDAE) Content and Addition Time on Rubber-Filler Interactions in Silica Filled SBR/BR Blends |
| 中文题名 | 处理馏分芳香提取物（TDAE）用量与添加时间对白炭黑填充SBR/BR共混物中橡胶-填料相互作用的影响 |
| 年份 | 2021 |
| PDF 页数 | 15 |
| PDF SHA-256 | 3c1c5f22ae7b7ada08aacbeeee4a7a1a5b0330de421b050143664de6486f82a7 |
| 主索引分块 | 17 |
| 身份审计 | pass / consistent |

原问题不是 PDF 没有 DOI，而是旧记录没有把 PDF 首页中的 DOI 写回规范元数据。
重新生成摘要本身不能证明 DOI；正确修复由“PDF 首页提取、出版商核验、元数据写回、
双语摘要同步、索引一致性验证”组成。

## 16 行差异的最终分类

### A. 7 篇已补入的独立论文（8 行旧编号）

| 旧编号 | 正式编号 | DOI | 主索引分块 |
|---|---|---|---:|
| SSBR-017 | Journal-070 | 10.1021/acs.iecr.6b04146 | 10 |
| SSBR-018 | Journal-071 | 10.1021/acs.iecr.8b05738 | 29 |
| SSBR-021 | Journal-071 | 10.1021/acs.iecr.8b05738 | 29 |
| SSBR-024 | Journal-072 | 10.1002/app.48243 | 13 |
| SSBR-061 | Journal-073 | 10.1016/j.polymertesting.2020.106431 | 42 |
| SSBR-099 | Journal-074 | 10.1002/app.52432 | 57 |
| SSBR-106 | Journal-075 | 10.1021/acs.iecr.3c00046 | 16 |
| SSBR-203 | Journal-076 | 10.1186/s42252-022-00034-8 | 16 |

### B. 3 篇原本已经存在的论文

| 旧编号 | 正式编号 | DOI |
|---|---|---|
| SSBR-030 | Journal-065 | 10.1039/c4ra09492a |
| SSBR-109 | Journal-054 | 10.1002/pc.27610 |
| SSBR-210 | Journal-059 | 10.3390/polym13060850 |

### C. 5 条错误 DOI 写法，论文无需重复入库

| 旧编号 | 旧 DOI | 核实后的 DOI | 正式编号 |
|---|---|---|---|
| SSBR-084 | 10.1016/j.europolj.2024.113653 | 10.1016/j.eurpolymj.2024.113653 | Journal-049 |
| SSBR-090 | 10.1016/j.polymer.2024.128729 | 10.1016/j.polymer.2025.128729 | Journal-047 |
| SSBR-095 | 10.1016/j.reactfunctpolym.2024.106258 | 10.1016/j.reactfunctpolym.2025.106258 | Journal-048 |
| SSBR-104 | 10.1002/marc.202200366 | 10.1002/marc.202100692 | Journal-034 |
| SSBR-115 | 10.1021/acs.iecr.1c04519 | 10.1021/acs.iecr.1c03702 | Journal-040 |

## “旧版四类解读文件与正式论文历史错配”的含义

旧版以 `SSBR-xxx` 实验样本/配方目录为单位。目录内的摘要和四类解读有时依据论文 A
生成，但旧清单的 `source_pdf` 字段却被复用为论文 B。迁移阶段若仅按 PDF 路径或哈希
聚类，就会把论文 A 的旧编号和解读内容暂时挂到论文 B 的正式包上。

典型例子：

- `SSBR-018` 与 `SSBR-021` 的旧摘要和解读内容指向
  `10.1021/acs.iecr.8b05738`；
- 旧清单中两者的 `source_pdf` 却是 2023 年 APTES/环氧化 SSBR 论文
  `10.1002/pc.27610`；
- 前一篇现在是 `Journal-071`，后一篇是 `Journal-054`。

因此，旧四类文件只能作为历史线索，不能作为当前规范论文的证据资产。当前规则是：

1. 旧编号只作为检索别名；
2. 正式论文身份由规范包内的 `source.pdf`、首页题名、DOI 和 SHA-256 决定；
3. 四类专业解读必须从该正式包自己的 PDF 重新生成；
4. 未经逐页证据校验的旧四类文件不得复制到正式包或进入索引。

## 验证结果

- 规范包身份审计：179/179 通过；期刊 76、学位论文 77、专利 26。
- 中英文一致性审计：179/179 通过。
- 主索引总分块：12664；期刊分块 1562，期刊正式文献 76。
- `Journal-067`、`Journal-070` 至 `Journal-076` 的 DOI、题名、首页、全文、页数和
  PDF 哈希均一致。
- 中文文档列表可见 76 篇期刊，新增记录显示中文题名。
- 英文文档列表可见 76 篇期刊，新增记录显示英文题名且英文摘要中文字符数为 0。
- 中文与英文数据库 HTTP 入口均返回 200。

## 审计产物

- `evaluation/canonical_alignment/20260728_journal_doi_followup.json`
- `evaluation/canonical_alignment/20260728_journal_doi_followup.csv`
- `evaluation/canonical_alignment/20260728_bilingual_followup_fixed.json`
