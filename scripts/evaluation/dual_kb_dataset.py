"""Curated evaluation set for the journal + Thesis SSBR knowledge bases."""

from ragas_evaluator import EvalSample


DUAL_KB_TEST_SAMPLES = [
    EvalSample(
        question="POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？",
        ground_truth=(
            "POSS 双端基官能化采用双锂引发的活性阴离子聚合。推荐条件包括 "
            "THF/Li 大于 5、POSS/Li 为 1.1、60℃反应 50 min。SSBR 封端前加入 "
            "DPE（DPE/Li=1.2）时封端效率为 75.3%，加入 PS 时为 63.8%。"
        ),
        ground_truth_context=[
            "POSS 双端基官能化 SSBR 的最佳条件为 THF/Li>5、POSS/Li=1.1、60℃、50 min。",
            "SSBR 封端前加入 DPE（DPE/Li=1.2）时封端效率为 75.3%，证据为 PDF p.62。",
            "SSBR 封端前加入 PS 时封端效率为 63.8%，证据为 PDF p.64。",
        ],
        expected_samples=[
            "thesis::THESIS-0C33BC6C19C3",
            "thesis::THESIS-D9E9C6264743",
        ],
        expected_sources=["thesis"],
        category="thesis_pure",
        difficulty="medium",
    ),
    EvalSample(
        question="硅氧烷官能化聚合物如何改善白炭黑补强 SSBR 的性能？",
        ground_truth=(
            "含甲氧基的 TMPB、VTPH 和 VTFS 可与白炭黑表面硅羟基反应并改善分散。"
            "TMPB 接枝率 3.8% 时综合性能最佳；VTPH1 的耐磨和动态性能优于 VTPH2；"
            "VTFS3 的耐磨、抗湿滑和低生热性能最佳。"
        ),
        ground_truth_context=[
            "TMPB 接枝率 3.8% 时综合性能最佳，添加 TMPB 可将门尼粘度从 136 降至 85，并将拉伸强度从 13.0 MPa 提升至 16.7 MPa。",
            "VTPH1 改性样品阿克隆磨耗体积为 0.511 cm3，较对照下降 37%，tanδ(0℃)=0.877。",
            "VTFS3 改性样品阿克隆磨耗体积为 0.431 cm3，较对照下降 47%，并具有较好的抗湿滑和低滚阻性能。",
        ],
        expected_samples=["thesis::THESIS-FD8D6F1D8835"],
        expected_sources=["thesis"],
        category="thesis_pure",
        difficulty="hard",
    ),
    EvalSample(
        question="环氧化 SSBR 能否替代传统硅烷偶联剂并降低 VOC 排放？",
        ground_truth=(
            "环氧化 SSBR 可作为大分子偶联剂，环氧基与白炭黑硅羟基反应且不释放 "
            "VOC。其抗湿滑和低滚阻性能可达到传统硅烷偶联剂水平，复合材料拉伸强度"
            "最高达到 22.8 MPa；高环氧度材料加工性变差，更适合作为偶联剂而非基体胶。"
        ),
        ground_truth_context=[
            "ESSBR 环氧基与白炭黑硅羟基发生开环反应，不产生挥发性有机化合物。",
            "ESSBR/SSBR/BR/二氧化硅复合材料拉伸强度最高达到 22.8 MPa，制造过程无 VOC 排放。",
            "高环氧度橡胶门尼粘度升高、加工性变差，因此适合作为大分子偶联剂而不是基体胶。",
        ],
        expected_samples=["thesis::THESIS-71BBF4C6A6BB"],
        expected_sources=["thesis"],
        category="thesis_pure",
        difficulty="medium",
    ),
    EvalSample(
        question="DPHL 引发的星形 SSBR 如何兼顾抗湿滑性和低滚动阻力？",
        ground_truth=(
            "DPHL 由正丁基锂与 1,1-二苯基乙烯加成制备，再通过 SnCl4 偶联形成星形 "
            "SSBR。大体积苯环端基钝化自由链端，使 0℃ tanδ 升高、60℃ tanδ 降低。"
            "在分子量 10万至20万、50℃偶联至少2小时的条件下，偶联效率最高可达90%。"
        ),
        ground_truth_context=[
            "DPHL 由正丁基锂与 1,1-二苯基乙烯加成制备，引发活性与正丁基锂相当。",
            "SnCl4 偶联温度 50℃、时间 2 h 以上，分子量 10万至20万时偶联效率最高可达 90%。",
            "DPHL 引发的硫化胶具有更高的 0℃ tanδ 和更低的 60℃ tanδ。",
        ],
        expected_samples=["thesis::THESIS-65508BF7C110"],
        expected_sources=["thesis"],
        category="thesis_pure",
        difficulty="hard",
    ),
    EvalSample(
        question="α,ω-双端氨基官能化 SSBR 的力学和动态性能如何？",
        ground_truth=(
            "双端 DPE-NMe2 官能化 SSBR 的拉伸强度为 22.1 MPa、300%模量为 "
            "11.9 MPa、断裂伸长率为 498%。其 tanδ@0℃ 为 0.42，tanδ@60℃ "
            "为 0.08，可改善白炭黑分散并平衡湿抓与滚阻。"
        ),
        ground_truth_context=[
            "SSBR-021 为 α,ω-双端 DPE-NMe2 官能化，官能化程度 4.8 wt%，PDI=1.08。",
            "拉伸强度 22.1 MPa，300%模量 11.9 MPa，断裂伸长率 498%。",
            "tanδ@0℃=0.42，tanδ@60℃=0.08，双端胺基提供双重锚定作用。",
        ],
        expected_samples=["journal::SSBR-021"],
        expected_sources=["journal"],
        category="journal_pure",
        difficulty="easy",
    ),
    EvalSample(
        question="BEP 无 VOC 偶联剂相对 Si-69 的动态性能优势是什么？",
        ground_truth=(
            "BEP 的环氧基与白炭黑硅羟基反应，多硫键参与硫化且不释放乙醇。相对 "
            "Si-69，tanδ@60℃ 从 0.12 降至 0.08，tanδ@0℃ 从 0.35 升至 "
            "0.40，兼顾低滚阻与湿抓。"
        ),
        ground_truth_context=[
            "SSBR-036 使用双环氧丙基多硫化物 BEP 作为无 VOC 界面偶联剂。",
            "BEP 的 tanδ@60℃ 为 0.08，Si-69 为 0.12，滚动阻力指标降低 33%。",
            "BEP 的 tanδ@0℃ 为 0.40，Si-69 为 0.35，湿抓指标提高 14%。",
        ],
        expected_samples=["journal::SSBR-036"],
        expected_sources=["journal"],
        category="journal_pure",
        difficulty="easy",
    ),
    EvalSample(
        question="高乙烯基星形 SSBR 共凝聚纳米复合材料的主要性能是什么？",
        ground_truth=(
            "SSBR-043 的乙烯基含量为 46.0 mol%，拉伸强度 11.9 MPa、断裂伸长率 "
            "489%、撕裂强度 25.5 kN/m。其白炭黑粒径约 20至30 nm、Payne 效应"
            "降低，并在该系列中具有最高的 0℃ tanδ。"
        ),
        ground_truth_context=[
            "SSBR-043 是 4 支链星形 SSBR，苯乙烯含量 24.2 wt%，乙烯基含量 46.0 mol%。",
            "拉伸强度 11.9 MPa，断裂伸长率 489%，撕裂强度 25.5 kN/m。",
            "白炭黑粒径 20至30 nm，Payne 效应降低，tanδ(0℃) 在该系列中最高。",
        ],
        expected_samples=["journal::SSBR-043"],
        expected_sources=["journal"],
        category="journal_pure",
        difficulty="medium",
    ),
    EvalSample(
        question="比较 BEP 与环氧化 SSBR 两种无 VOC 白炭黑界面改性路线。",
        ground_truth=(
            "BEP 是小分子环氧基多硫偶联剂，兼具环氧开环和硫化交联作用；ESSBR "
            "是可与橡胶基体共交联的大分子偶联剂。两者都避免传统硅烷的 VOC 排放。"
            "BEP 有明确的 tanδ@0℃=0.40、tanδ@60℃=0.08；ESSBR 最高拉伸强度"
            "达到 22.8 MPa，但高环氧度会提高门尼粘度。"
        ),
        ground_truth_context=[
            "期刊 SSBR-036：BEP 为无 VOC 环氧基多硫偶联剂，tanδ@0℃=0.40，tanδ@60℃=0.08。",
            "学位论文 THESIS-71BBF4C6A6BB：ESSBR 作为大分子偶联剂可完全消除 VOC，复合材料拉伸强度最高 22.8 MPa。",
            "ESSBR 高环氧度会提高门尼粘度和加工难度。",
        ],
        expected_samples=[
            "journal::SSBR-036",
            "thesis::THESIS-71BBF4C6A6BB",
        ],
        expected_sources=["journal", "thesis"],
        category="cross_kb",
        difficulty="hard",
    ),
    EvalSample(
        question="综合期刊和学位论文，哪些硅氧烷或氨基路线可以改善白炭黑分散？",
        ground_truth=(
            "期刊中的双端 DPE-NMe2 氨基官能化通过双重锚定改善白炭黑分散，"
            "拉伸强度 22.1 MPa、tanδ@60℃ 0.08。学位论文中的 TMPB、VTPH、"
            "VTFS 则通过甲氧基与硅羟基反应改善分散，其中 TMPB 接枝率 3.8% "
            "综合性能最佳，VTFS3 耐磨和动态性能突出。"
        ),
        ground_truth_context=[
            "期刊 SSBR-021：双端 DPE-NMe2 氨基提供双重锚定，拉伸强度 22.1 MPa，tanδ@60℃=0.08。",
            "学位论文 THESIS-FD8D6F1D8835：TMPB、VTPH、VTFS 的甲氧基与白炭黑硅羟基反应。",
            "TMPB 接枝率 3.8% 综合性能最佳，VTFS3 的耐磨、抗湿滑和低生热性能突出。",
        ],
        expected_samples=[
            "journal::SSBR-021",
            "thesis::THESIS-FD8D6F1D8835",
        ],
        expected_sources=["journal", "thesis"],
        category="cross_kb",
        difficulty="hard",
    ),
    EvalSample(
        question="综合两类文献，星形或双端改性 SSBR 如何实现低滚阻和高湿抓平衡？",
        ground_truth=(
            "期刊双端氨基官能化通过两端锚定白炭黑，使 tanδ@0℃ 保持 0.42、"
            "tanδ@60℃ 降至 0.08。学位论文 DPHL 引发并经 SnCl4 偶联的星形 "
            "SSBR 通过大体积苯环钝化自由链端，使 0℃ tanδ 升高、60℃ tanδ "
            "降低。两类路线都通过减少自由链端损耗并增强填料界面实现平衡。"
        ),
        ground_truth_context=[
            "期刊 SSBR-021：双端氨基官能化的 tanδ@0℃=0.42、tanδ@60℃=0.08。",
            "学位论文 THESIS-65508BF7C110：DPHL 引发的星形 SSBR 具有更高的 0℃ tanδ 和更低的 60℃ tanδ。",
            "DPHL 体系通过大体积苯环端基钝化自由链端，双端氨基体系通过白炭黑双重锚定降低滞后。",
        ],
        expected_samples=[
            "journal::SSBR-021",
            "thesis::THESIS-65508BF7C110",
        ],
        expected_sources=["journal", "thesis"],
        category="cross_kb",
        difficulty="hard",
    ),
]
