"""Curated bilingual evaluation contract for the active three-library SSBR corpus.

This module is intentionally independent from the production QA implementation.
It provides one auditable set of semantic cases to both the RAGAS runner and the
system-performance benchmark.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Literal

try:  # Package import in tests.
    from scripts.canonical_library import (
        FORMAL_LIBRARIES,
        load_active_batch_pointer,
        resolve_active_batch_root,
        resolve_active_index_paths,
    )
except ImportError:  # Direct execution from scripts/evaluation.
    from canonical_library import (  # type: ignore
        FORMAL_LIBRARIES,
        load_active_batch_pointer,
        resolve_active_batch_root,
        resolve_active_index_paths,
    )


Language = Literal["zh", "en"]

DATASET_VERSION = "2026-08-06.current-three-library.v1"
EXPECTED_BATCH_ID = "20260723_unified_three_library_v1"
EXPECTED_DOCUMENT_COUNTS = {"journal": 76, "thesis": 77, "patent": 26}
EXPECTED_CHUNK_COUNT = 12664
CURRENT_CASE_COUNT = 10

CATEGORY_ORDER = (
    "journal_pure",
    "thesis_pure",
    "patent_pure",
    "journal_thesis",
    "journal_patent",
    "thesis_patent",
    "three_library",
)

SYSTEM_ANSWER_CASE_IDS = ("CUR-001", "CUR-003", "CUR-005")
SYSTEM_SYNTHESIS_CASE_IDS = ("CUR-007", "CUR-009", "CUR-010")


@dataclass(frozen=True)
class CurrentEvaluationCase:
    """One locale-specific view of a language-independent evaluation case."""

    case_id: str
    language: Language
    question: str
    ground_truth: str
    ground_truth_context: tuple[str, ...]
    expected_samples: tuple[str, ...]
    expected_sources: tuple[str, ...]
    category: str
    task_type: Literal["answer", "synthesize"]
    difficulty: Literal["easy", "medium", "hard"]

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


@dataclass(frozen=True)
class SystemEvaluationCases:
    search: tuple[CurrentEvaluationCase, ...]
    answer: tuple[CurrentEvaluationCase, ...]
    synthesis: tuple[CurrentEvaluationCase, ...]


@dataclass(frozen=True)
class CorpusSnapshot:
    batch_id: str
    index_generation_id: str
    batch_root: str
    document_counts: dict[str, int]
    document_count: int
    chunk_counts: dict[str, int]
    chunk_count: int
    missing_expected_samples: tuple[str, ...]

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _case(
    case_id: str,
    *,
    category: str,
    task_type: Literal["answer", "synthesize"],
    difficulty: Literal["easy", "medium", "hard"],
    expected_samples: tuple[str, ...],
    expected_sources: tuple[str, ...],
    zh: tuple[str, str, tuple[str, ...]],
    en: tuple[str, str, tuple[str, ...]],
) -> dict[Language, CurrentEvaluationCase]:
    common = {
        "case_id": case_id,
        "category": category,
        "task_type": task_type,
        "difficulty": difficulty,
        "expected_samples": expected_samples,
        "expected_sources": expected_sources,
    }
    return {
        "zh": CurrentEvaluationCase(
            language="zh",
            question=zh[0],
            ground_truth=zh[1],
            ground_truth_context=zh[2],
            **common,
        ),
        "en": CurrentEvaluationCase(
            language="en",
            question=en[0],
            ground_truth=en[1],
            ground_truth_context=en[2],
            **common,
        ),
    }


_PAIRED_CASES = (
    _case(
        "CUR-001",
        category="journal_pure",
        task_type="answer",
        difficulty="medium",
        expected_samples=("journal::Journal-071",),
        expected_sources=("journal",),
        zh=(
            "Journal-071 中氨基官能化如何改变白炭黑分散和轮胎动态性能？",
            "Journal-071 通过活性阴离子聚合把含氨基的 DPE 衍生物引入 SSBR 链中或链端。氨基与白炭黑表面羟基形成氢键，使聚集体尺寸由约 200 nm 降至 90–125 nm。官能化复合材料在 60°C 的 tan δ 降低，而链端氨基官能化 α-SSBR 在 0°C 的 tan δ 较高，分别对应更低滚动阻力和更好的抗湿滑性。",
            (
                "Journal-071：含氨基 DPE 衍生物通过活性阴离子聚合进入 SSBR 链中或链端，氨基与白炭黑表面羟基形成强氢键。",
                "引入氨基后，白炭黑聚集体尺寸由约 200 nm 降至 90–125 nm，3D TXM 和 SEM 均证实分散改善。",
                "F-SSBR 复合材料在 60°C 下 tan δ 降低；链端氨基官能化 α-SSBR 在 0°C 下 tan δ 较高。",
            ),
        ),
        en=(
            "How does amino functionalization in Journal-071 change silica dispersion and tire dynamic performance?",
            "Journal-071 introduces amino-containing DPE derivatives into the SSBR chain or chain ends by living anionic polymerization. Hydrogen bonding between the amino groups and silica surface hydroxyls reduces aggregate size from about 200 nm to 90–125 nm. The functionalized composites show lower tan delta at 60°C, while chain-end amino-functionalized alpha-SSBR shows higher tan delta at 0°C, indicating lower rolling resistance and better wet skid resistance, respectively.",
            (
                "Journal-071: amino-containing DPE derivatives are introduced into the SSBR chain or chain ends by living anionic polymerization, and amino groups form strong hydrogen bonds with silica surface hydroxyls.",
                "After amino introduction, silica aggregate size decreases from about 200 nm to 90–125 nm, as confirmed by 3D TXM and SEM.",
                "F-SSBR composites have lower tan delta at 60°C; chain-end amino-functionalized alpha-SSBR has higher tan delta at 0°C.",
            ),
        ),
    ),
    _case(
        "CUR-002",
        category="journal_pure",
        task_type="answer",
        difficulty="easy",
        expected_samples=("journal::Journal-029",),
        expected_sources=("journal",),
        zh=(
            "Journal-029 的 BEP 无 VOC 偶联剂相对 Si-69 有哪些机理和动态性能优势？",
            "BEP 的环氧基与白炭黑硅羟基发生开环反应，多硫键参与硫化，并且不释放乙醇等 VOC。与 Si-69 相比，BEP 使 60°C tan δ 从 0.12 降至 0.08（约降低 33%），同时使 0°C tan δ 从 0.35 升至 0.40（约提高 14%），兼顾低滚阻与湿抓。",
            (
                "Journal-029：BEP 不释放乙醇等挥发性副产物，环氧基与 SiO2 表面硅羟基开环反应，多硫键参与硫化。",
                "60°C tan δ：Si-69 为 0.12，BEP 为 0.08，降低约 33%。",
                "0°C tan δ：Si-69 为 0.35，BEP 为 0.40，提高约 14%。",
            ),
        ),
        en=(
            "What mechanism and dynamic-performance advantages does the VOC-free BEP coupling agent in Journal-029 have over Si-69?",
            "BEP reacts with silica silanols through epoxy ring opening, its polysulfide bonds participate in vulcanization, and it releases no ethanol or similar VOC by-products. Relative to Si-69, BEP reduces tan delta at 60°C from 0.12 to 0.08, about 33%, while increasing tan delta at 0°C from 0.35 to 0.40, about 14%, balancing lower rolling resistance with wet grip.",
            (
                "Journal-029: BEP releases no volatile by-products such as ethanol; its epoxy groups react with silica silanols and its polysulfide bonds participate in vulcanization.",
                "Tan delta at 60°C is 0.12 for Si-69 and 0.08 for BEP, an improvement of about 33%.",
                "Tan delta at 0°C is 0.35 for Si-69 and 0.40 for BEP, an improvement of about 14%.",
            ),
        ),
    ),
    _case(
        "CUR-003",
        category="thesis_pure",
        task_type="answer",
        difficulty="medium",
        expected_samples=("thesis::Thesis-014",),
        expected_sources=("thesis",),
        zh=(
            "Thesis-014 中 POSS 双端基官能化 SSBR 的推荐封端条件和封端效率是多少？",
            "推荐条件为 THF/Li 摩尔比大于 5、POSS/Li 摩尔比 1.1、60°C 反应 50 min，并将 POSS 粉末直接加入聚合液。对 SSBR，封端前加入 DPE（DPE/Li=1.2）的封端效率为 75.3%，加入 PS 时为 63.8%；DPE 或 PS 用于改变链端结构并抑制副反应。",
            (
                "Thesis-014：最佳封端条件为 THF/Li>5、POSS/Li=1.1、60°C、50 min，POSS 粉末直接加入聚合液。",
                "POSS-SSBR-POSS 封端前加入 DPE（DPE/Li=1.2）时，封端效率为 75.3%。",
                "POSS-SSBR-POSS 封端前加入 PS 时，封端效率为 63.8%；两种预处理均用于抑制副反应。",
            ),
        ),
        en=(
            "What end-capping conditions and efficiencies are recommended for POSS dual-end functionalized SSBR in Thesis-014?",
            "The recommended conditions are THF/Li greater than 5, POSS/Li of 1.1, 60°C for 50 min, with POSS powder added directly to the polymerization solution. For SSBR, adding DPE at DPE/Li=1.2 before end-capping gives 75.3% efficiency, while adding PS gives 63.8%; DPE or PS changes the chain-end structure and suppresses side reactions.",
            (
                "Thesis-014: the optimal end-capping conditions are THF/Li>5, POSS/Li=1.1, 60°C, 50 min, with POSS powder added directly to the polymerization solution.",
                "For POSS-SSBR-POSS, adding DPE at DPE/Li=1.2 before end-capping gives 75.3% end-capping efficiency.",
                "Adding PS before POSS-SSBR-POSS end-capping gives 63.8% efficiency; both pretreatments suppress side reactions.",
            ),
        ),
    ),
    _case(
        "CUR-004",
        category="thesis_pure",
        task_type="answer",
        difficulty="medium",
        expected_samples=("thesis::Thesis-035",),
        expected_sources=("thesis",),
        zh=(
            "Thesis-035 如何评价 ESSBR 作为无 VOC 大分子偶联剂的收益和局限？",
            "ESSBR 的环氧基与白炭黑硅羟基发生开环反应且不产生 VOC，可作为大分子偶联剂部分取代 SSBR，并有望替代传统 TESPD。相关 SiO2/ESSBR/SSBR/BR 复合材料拉伸强度最高达到 22.8 MPa，兼具良好抗湿滑和低滚阻；但环氧度升高会使门尼黏度从基胶 54.2 持续上升，因此高环氧度 ESSBR 加工性较差，只适合作为偶联剂而非基体胶。",
            (
                "Thesis-035：ESSBR 环氧基与白炭黑硅羟基开环反应，制造过程没有 VOC 排放，可作为大分子偶联剂替代 TESPD。",
                "SiO2/ESSBR/SSBR/BR 复合材料的拉伸强度最高达到 22.8 MPa，并具有良好抗湿滑和低滚阻性能。",
                "门尼黏度随环氧度由 SSBR2557 的 54.2 上升至 ESSBR 7% 的 61.1；高环氧度材料只适合作为偶联剂，不能作为基体胶。",
            ),
        ),
        en=(
            "How does Thesis-035 assess the benefits and limitations of ESSBR as a VOC-free macromolecular coupling agent?",
            "ESSBR epoxy groups undergo ring opening with silica silanols without producing VOCs. ESSBR can partly replace SSBR as a macromolecular coupling agent and may replace conventional TESPD. The related silica/ESSBR/SSBR/BR composites reach a maximum tensile strength of 22.8 MPa with good wet-skid and low-rolling-resistance behavior. However, Mooney viscosity rises from 54.2 for the base rubber as epoxy degree increases, so high-epoxy ESSBR has poor processability and is suitable only as a coupling agent, not as the matrix rubber.",
            (
                "Thesis-035: ESSBR epoxy groups react with silica silanols without VOC emissions, allowing ESSBR to act as a macromolecular replacement for TESPD.",
                "Silica/ESSBR/SSBR/BR composites reach a maximum tensile strength of 22.8 MPa and show good wet-skid and low-rolling-resistance performance.",
                "Mooney viscosity rises from 54.2 for SSBR2557 to 61.1 for ESSBR at 7% epoxy degree; high-epoxy material is a coupling agent rather than a matrix rubber.",
            ),
        ),
    ),
    _case(
        "CUR-005",
        category="patent_pure",
        task_type="answer",
        difficulty="hard",
        expected_samples=("patent::Patent-001",),
        expected_sources=("patent",),
        zh=(
            "Patent-001 对端基官能化 SSBR/白炭黑复合材料限定了哪些关键工艺窗口，实施例 1 的动态性能如何？",
            "Patent-001 要求双锂引发的苯乙烯/丁二烯体系在 50°C 聚合 3 h，随后于 65–75°C 用卤代硅烷封端 0.5–2 h；纳米白炭黑占端基官能化 SSBR 质量的 3–10 wt%，在 70–100°C 回流 2–5 h，脱溶剂后再于 60–120°C 反应 0.5–6 h。实施例 1 的 0°C tan δ 为 0.417（非官能化对照 0.269），60°C tan δ 为 0.069（对照 0.076），表明抗湿滑提高且滚阻降低。",
            (
                "Patent-001 权利要求：50°C 聚合 3 h；65–75°C 卤代硅烷封端 0.5–2 h；纳米白炭黑为橡胶质量的 3–10 wt%。",
                "加入白炭黑后在 70–100°C 回流 2–5 h，脱溶剂后于 60–120°C 再反应 0.5–6 h。",
                "实施例 1：0°C tan δ 为 0.417，对照为 0.269；60°C tan δ 为 0.069，对照为 0.076。",
            ),
        ),
        en=(
            "Which key process windows does Patent-001 claim for an end-functionalized SSBR/silica composite, and what dynamic performance is reported for Example 1?",
            "Patent-001 requires dilithium-initiated styrene/butadiene polymerization at 50°C for 3 h, followed by halosilane end-capping at 65–75°C for 0.5–2 h. Nanosilica is 3–10 wt% of the end-functionalized SSBR, refluxed at 70–100°C for 2–5 h, then reacted after solvent removal at 60–120°C for 0.5–6 h. Example 1 reports tan delta at 0°C of 0.417 versus 0.269 for the nonfunctional control, and tan delta at 60°C of 0.069 versus 0.076, indicating better wet skid and lower rolling resistance.",
            (
                "Patent-001 claim: polymerize at 50°C for 3 h; end-cap with a halosilane at 65–75°C for 0.5–2 h; use nanosilica at 3–10 wt% of rubber.",
                "After silica addition, reflux at 70–100°C for 2–5 h and react after solvent removal at 60–120°C for 0.5–6 h.",
                "Example 1: tan delta at 0°C is 0.417 versus 0.269 for the control; tan delta at 60°C is 0.069 versus 0.076.",
            ),
        ),
    ),
    _case(
        "CUR-006",
        category="patent_pure",
        task_type="answer",
        difficulty="hard",
        expected_samples=("patent::Patent-026",),
        expected_sources=("patent",),
        zh=(
            "Patent-026 的低 Tg 官能化 SBR 胎面配方边界是什么，实施例 W1 是否改善了制动与滚阻平衡？",
            "Patent-026 的权利要求包括大于 80 phr 的链内含胺官能团烷氧基硅烷基团的改性 SBR、0–20 phr 额外高不饱和二烯弹性体、80–150 phr 无机增强填料和增塑体系，并要求 60°C 的 G* 为 0.7–1.1 MPa。实施例 W1 的 G* 为 0.87 MPa，湿制动、干制动和滚动阻力指数均为 100；相对对比例 C1 的湿制动 88.1 和滚阻 107.7，W1 在保持制动的同时降低了滚阻。",
            (
                "Patent-026：大于 80 phr 改性 SBR，链内具有带胺官能团的烷氧基硅烷部分；0–20 phr 额外高不饱和二烯弹性体；80–150 phr 无机填料。",
                "权利要求的 60°C 剪切模量 G* 范围为 0.7–1.1 MPa；实施例 W1 为 0.87 MPa。",
                "W1 的湿制动、干制动、滚动阻力指数均为 100；对比例 C1 分别为 88.1、96.4、107.7。",
            ),
        ),
        en=(
            "What are the formulation boundaries of the low-Tg functionalized SBR tread in Patent-026, and does Example W1 improve the braking/rolling-resistance balance?",
            "Patent-026 claims more than 80 phr modified SBR containing an in-chain amino-functional alkoxysilane moiety, 0–20 phr additional highly unsaturated diene elastomer, 80–150 phr inorganic reinforcing filler, and a plasticizer system that gives G* at 60°C of 0.7–1.1 MPa. Example W1 has G*=0.87 MPa and wet braking, dry braking, and rolling-resistance indices all equal to 100. Relative to control C1 at 88.1 wet braking and 107.7 rolling resistance, W1 preserves braking while reducing rolling resistance.",
            (
                "Patent-026: more than 80 phr modified SBR with an in-chain amino-functional alkoxysilane moiety, 0–20 phr additional highly unsaturated diene elastomer, and 80–150 phr inorganic filler.",
                "The claimed G* range at 60°C is 0.7–1.1 MPa; Example W1 has G*=0.87 MPa.",
                "W1 wet braking, dry braking, and rolling-resistance indices are all 100; control C1 gives 88.1, 96.4, and 107.7, respectively.",
            ),
        ),
    ),
    _case(
        "CUR-007",
        category="journal_thesis",
        task_type="synthesize",
        difficulty="hard",
        expected_samples=("journal::Journal-029", "thesis::Thesis-035"),
        expected_sources=("journal", "thesis"),
        zh=(
            "请综合 Journal-029 的 BEP 与 Thesis-035 的 ESSBR 两种无 VOC 白炭黑界面改性路线。",
            "BEP 是小分子环氧基多硫偶联剂：环氧基与硅羟基开环，多硫键参与硫化，不释放乙醇；Journal-029 给出 tan δ@60°C 0.08、tan δ@0°C 0.40。ESSBR 是大分子偶联剂，通过环氧基与硅羟基反应且无 VOC，Thesis-035 报告复合材料拉伸强度最高 22.8 MPa。两者均避免传统硅烷 VOC，但高环氧度 ESSBR 门尼黏度升高，只宜作为偶联剂。",
            (
                "Journal-029：BEP 为环氧基多硫无 VOC 偶联剂，tan δ@60°C=0.08，tan δ@0°C=0.40。",
                "Thesis-035：ESSBR 作为大分子偶联剂与白炭黑硅羟基反应，制造过程无 VOC，复合材料拉伸强度最高 22.8 MPa。",
                "Thesis-035 同时指出高环氧度 ESSBR 门尼黏度上升、加工性变差，只适合作为偶联剂。",
            ),
        ),
        en=(
            "Synthesize the Journal-029 BEP route and the Thesis-035 ESSBR route for VOC-free silica interface modification.",
            "BEP is a small-molecule epoxy polysulfide coupling agent: its epoxy groups react with silanols, its polysulfide bonds participate in vulcanization, and it emits no ethanol. Journal-029 reports tan delta at 60°C of 0.08 and at 0°C of 0.40. ESSBR is a macromolecular coupling agent whose epoxy groups react with silanols without VOC emissions; Thesis-035 reports a maximum composite tensile strength of 22.8 MPa. Both avoid conventional-silane VOCs, but high-epoxy ESSBR has rising Mooney viscosity and should be used only as a coupling agent.",
            (
                "Journal-029: BEP is a VOC-free epoxy polysulfide coupling agent with tan delta at 60°C of 0.08 and at 0°C of 0.40.",
                "Thesis-035: ESSBR acts as a macromolecular coupling agent with silica silanols without VOC emissions; composite tensile strength reaches 22.8 MPa.",
                "Thesis-035 also states that high-epoxy ESSBR has higher Mooney viscosity and poorer processability and is suitable only as a coupling agent.",
            ),
        ),
    ),
    _case(
        "CUR-008",
        category="journal_patent",
        task_type="synthesize",
        difficulty="hard",
        expected_samples=("journal::Journal-071", "patent::Patent-026"),
        expected_sources=("journal", "patent"),
        zh=(
            "请综合 Journal-071 与 Patent-026 的含氨基官能化路线：它们如何作用于白炭黑体系，又分别提供了什么证据？",
            "Journal-071 采用含氨基 DPE 衍生物做链中或链端官能化，氢键使白炭黑聚集体由约 200 nm 降至 90–125 nm，并给出 0°C/60°C tan δ 的趋势证据。Patent-026 则限定链内含胺官能团的烷氧基硅烷改性 SBR 及 80–150 phr 无机填料的胎面配方，实施例 W1 给出 G*@60°C=0.87 MPa 和制动/滚阻指数。前者提供微观分散机理，后者提供配方权利要求与轮胎级性能边界。",
            (
                "Journal-071：DPE 氨基链中/链端官能化通过氢键使白炭黑聚集体由约 200 nm 降至 90–125 nm。",
                "Patent-026：改性 SBR 链内含胺官能团烷氧基硅烷部分，胎面含 80–150 phr 无机填料。",
                "Patent-026 的 W1 在 60°C 的 G* 为 0.87 MPa，湿制动、干制动和滚动阻力指数均为 100。",
            ),
        ),
        en=(
            "Synthesize the amino-functional routes in Journal-071 and Patent-026: how do they act in silica systems, and what evidence does each provide?",
            "Journal-071 uses amino-containing DPE derivatives for in-chain or chain-end functionalization; hydrogen bonding reduces silica aggregates from about 200 nm to 90–125 nm and the paper provides trends for tan delta at 0°C and 60°C. Patent-026 instead claims a tread formulation with in-chain amino-functional alkoxysilane-modified SBR and 80–150 phr inorganic filler; Example W1 provides G* at 60°C of 0.87 MPa and braking/rolling-resistance indices. The journal supplies microscopic dispersion mechanism evidence, while the patent supplies claim boundaries and tire-level performance evidence.",
            (
                "Journal-071: in-chain or chain-end DPE amino functionalization reduces silica aggregates from about 200 nm to 90–125 nm through hydrogen bonding.",
                "Patent-026: modified SBR contains an in-chain amino-functional alkoxysilane moiety and the tread uses 80–150 phr inorganic filler.",
                "Patent-026 W1 has G*=0.87 MPa at 60°C and wet braking, dry braking, and rolling-resistance indices all equal to 100.",
            ),
        ),
    ),
    _case(
        "CUR-009",
        category="thesis_patent",
        task_type="synthesize",
        difficulty="hard",
        expected_samples=("thesis::Thesis-035", "patent::Patent-002"),
        expected_sources=("thesis", "patent"),
        zh=(
            "Patent-002 的 ESSBR 制备证据与 Thesis-035 的复合材料应用证据如何互补？",
            "Patent-002 用 H2O2/甲酸原位生成过氧甲酸，对 SSBR 双键进行环氧化；其实施例在 40–50°C 反应 2 h，得到 6.87%、14.73% 和 32.68% 等环氧度，证明可调的制备路线。Thesis-035 进一步把 ESSBR 用作无 VOC 大分子偶联剂，报告白炭黑复合材料拉伸强度最高 22.8 MPa，并指出高环氧度会提高门尼黏度、只宜作为偶联剂。专利回答“如何制备”，论文回答“如何应用及其性能边界”。",
            (
                "Patent-002：H2O2 与甲酸原位生成过氧甲酸，在 40–50°C 对 SSBR 反应 2 h。",
                "Patent-002 实施例报告环氧度 6.87%、14.73% 和 32.68%，表明环氧程度可调。",
                "Thesis-035：ESSBR 作为无 VOC 大分子偶联剂，复合材料拉伸强度最高 22.8 MPa；高环氧度会提高门尼黏度且不宜作基体胶。",
            ),
        ),
        en=(
            "How does the ESSBR preparation evidence in Patent-002 complement the composite-application evidence in Thesis-035?",
            "Patent-002 uses hydrogen peroxide and formic acid to generate performic acid in situ and epoxidize SSBR double bonds. Its examples react for 2 h at 40–50°C and obtain epoxy degrees including 6.87%, 14.73%, and 32.68%, demonstrating a tunable preparation route. Thesis-035 then uses ESSBR as a VOC-free macromolecular coupling agent, reports maximum silica-composite tensile strength of 22.8 MPa, and notes that high epoxy degree raises Mooney viscosity and limits ESSBR to coupling-agent use. The patent answers how to prepare ESSBR; the thesis answers how to use it and where its performance boundary lies.",
            (
                "Patent-002: hydrogen peroxide and formic acid generate performic acid in situ and react with SSBR for 2 h at 40–50°C.",
                "Patent-002 examples report epoxy degrees of 6.87%, 14.73%, and 32.68%, showing tunable epoxidation.",
                "Thesis-035: ESSBR is a VOC-free macromolecular coupling agent with composite tensile strength up to 22.8 MPa; high epoxy degree raises Mooney viscosity and is unsuitable for matrix-rubber use.",
            ),
        ),
    ),
    _case(
        "CUR-010",
        category="three_library",
        task_type="synthesize",
        difficulty="hard",
        expected_samples=(
            "journal::Journal-071",
            "thesis::Thesis-038",
            "patent::Patent-001",
        ),
        expected_sources=("journal", "thesis", "patent"),
        zh=(
            "综合 Journal-071、Thesis-038 和 Patent-001 的证据，说明氨基官能化、硅氧烷添加剂和卤代硅烷端封路线改善 SSBR/白炭黑界面的机理与量化效果。",
            "期刊路线中，氨基与硅羟基形成氢键，使白炭黑聚集体由约 200 nm 降至 90–125 nm。学位论文路线用 TMPB、VTPH、VTFS 的甲氧基改善界面：TMPB 接枝率 3.8% 时综合性能最佳，VTPH1 的 0°C/60°C tan δ 为 0.877/0.079，VTFS3 磨耗体积 0.431 cm3、较对照下降 47%。专利路线用卤代硅烷端封后与 3–10 wt% 纳米白炭黑定向反应；实施例 1 的 0°C/60°C tan δ 为 0.417/0.069。三类证据分别强调氢键锚定、甲氧基硅氧烷添加和共价端封工艺，均通过增强橡胶–填料作用、抑制填料聚集改善动态性能。",
            (
                "Journal-071：氨基与白炭黑表面羟基氢键作用，使聚集体由约 200 nm 降至 90–125 nm。",
                "Thesis-038：TMPB 接枝率 3.8% 时综合性能最佳；VTPH1 的 tan δ@0°C=0.877、tan δ@60°C=0.079；VTFS3 磨耗体积 0.431 cm3，较对照下降 47%。",
                "Patent-001：卤代硅烷端封 SSBR 与 3–10 wt% 纳米白炭黑定向反应；实施例 1 的 tan δ@0°C=0.417、tan δ@60°C=0.069。",
            ),
        ),
        en=(
            "Synthesize evidence from Journal-071, Thesis-038, and Patent-001 on the mechanisms and quantitative effects of amino functionalization, siloxane additives, and halosilane end-capping for improving the SSBR/silica interface.",
            "In the journal route, amino groups hydrogen-bond to silanols and reduce silica aggregates from about 200 nm to 90–125 nm. The thesis route uses methoxy-bearing TMPB, VTPH, and VTFS additives: TMPB performs best at 3.8% grafting, VTPH1 gives tan delta at 0°C/60°C of 0.877/0.079, and VTFS3 gives abrasion volume of 0.431 cm3, 47% below the control. The patent route end-caps SSBR with halosilane and reacts it with 3–10 wt% nanosilica; Example 1 gives tan delta at 0°C/60°C of 0.417/0.069. These sources emphasize hydrogen-bond anchoring, methoxy-siloxane addition, and covalent end-capping, respectively, while all strengthen rubber–filler interaction and suppress filler aggregation.",
            (
                "Journal-071: amino/silanol hydrogen bonding reduces silica aggregates from about 200 nm to 90–125 nm.",
                "Thesis-038: TMPB performs best at 3.8% grafting; VTPH1 has tan delta at 0°C=0.877 and at 60°C=0.079; VTFS3 abrasion volume is 0.431 cm3, 47% below control.",
                "Patent-001: halosilane-end-capped SSBR reacts with 3–10 wt% nanosilica; Example 1 has tan delta at 0°C=0.417 and at 60°C=0.069.",
            ),
        ),
    ),
)


def normalize_language(language: str) -> Language:
    normalized = str(language or "").strip().lower()
    if normalized.startswith("zh"):
        return "zh"
    if normalized.startswith("en"):
        return "en"
    raise ValueError("language must be 'zh' or 'en'")


def get_current_cases(language: str) -> tuple[CurrentEvaluationCase, ...]:
    locale = normalize_language(language)
    return tuple(pair[locale] for pair in _PAIRED_CASES)


def get_system_cases(language: str) -> SystemEvaluationCases:
    cases = get_current_cases(language)
    by_id = {case.case_id: case for case in cases}
    return SystemEvaluationCases(
        search=cases,
        answer=tuple(by_id[case_id] for case_id in SYSTEM_ANSWER_CASE_IDS),
        synthesis=tuple(by_id[case_id] for case_id in SYSTEM_SYNTHESIS_CASE_IDS),
    )


def validate_bilingual_parity() -> list[str]:
    errors: list[str] = []
    zh_cases = get_current_cases("zh")
    en_cases = get_current_cases("en")
    if len(zh_cases) != CURRENT_CASE_COUNT or len(en_cases) != CURRENT_CASE_COUNT:
        errors.append(
            f"case_count_mismatch: zh={len(zh_cases)} en={len(en_cases)} "
            f"expected={CURRENT_CASE_COUNT}"
        )
    structural_fields = (
        "case_id",
        "category",
        "task_type",
        "difficulty",
        "expected_samples",
        "expected_sources",
    )
    for index, (zh_case, en_case) in enumerate(zip(zh_cases, en_cases), start=1):
        for field_name in structural_fields:
            if getattr(zh_case, field_name) != getattr(en_case, field_name):
                errors.append(f"case_{index}_{field_name}_mismatch")
        for locale, case in (("zh", zh_case), ("en", en_case)):
            if not case.question.strip():
                errors.append(f"{case.case_id}_{locale}_missing_question")
            if not case.ground_truth.strip():
                errors.append(f"{case.case_id}_{locale}_missing_ground_truth")
            if not case.ground_truth_context:
                errors.append(f"{case.case_id}_{locale}_missing_context")
    return errors


def _qualified_id_exists(batch_root: Path, qualified_id: str) -> bool:
    try:
        library, visible_id = qualified_id.split("::", 1)
    except ValueError:
        return False
    record_path = batch_root / library / visible_id / "record.json"
    if not record_path.is_file():
        return False
    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return (
        record.get("library") == library
        and record.get("visible_id") == visible_id
        and record.get("quality_status") == "accepted"
    )


def _all_expected_samples(cases: Iterable[CurrentEvaluationCase]) -> tuple[str, ...]:
    return tuple(
        dict.fromkeys(
            sample_id
            for case in cases
            for sample_id in case.expected_samples
        )
    )


def validate_current_corpus(*, strict_snapshot: bool = True) -> CorpusSnapshot:
    parity_errors = validate_bilingual_parity()
    if parity_errors:
        raise ValueError("Bilingual evaluation dataset is not aligned: " + ", ".join(parity_errors))

    pointer = load_active_batch_pointer()
    batch_root = resolve_active_batch_root(require_exists=True)
    index_paths = resolve_active_index_paths(
        pointer=pointer,
        batch_root=batch_root,
        require_exists=True,
    )
    manifest_path = Path(index_paths["index_manifest"])
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    document_counts = {
        library: len(list((batch_root / library).glob("*/record.json")))
        for library in FORMAL_LIBRARIES
    }
    indexed_document_counts = {
        str(key): int(value)
        for key, value in dict(manifest.get("document_counts") or {}).items()
    }
    if indexed_document_counts and indexed_document_counts != document_counts:
        raise RuntimeError(
            "Active corpus/index document counts disagree: "
            f"files={document_counts}, index={indexed_document_counts}"
        )
    chunk_counts = {
        str(key): int(value)
        for key, value in dict(manifest.get("chunk_counts") or {}).items()
    }
    missing = tuple(
        sample_id
        for sample_id in _all_expected_samples(get_current_cases("zh"))
        if not _qualified_id_exists(batch_root, sample_id)
    )
    snapshot = CorpusSnapshot(
        batch_id=str(pointer.get("batch_id") or batch_root.name),
        index_generation_id=str(index_paths["generation_id"]),
        batch_root=str(batch_root),
        document_counts=document_counts,
        document_count=sum(document_counts.values()),
        chunk_counts=chunk_counts,
        chunk_count=int(manifest.get("chunk_count") or sum(chunk_counts.values())),
        missing_expected_samples=missing,
    )
    if missing:
        raise RuntimeError(
            "Current evaluation dataset refers to missing/non-accepted records: "
            + ", ".join(missing)
        )
    if strict_snapshot:
        mismatches: list[str] = []
        if snapshot.batch_id != EXPECTED_BATCH_ID:
            mismatches.append(f"batch_id={snapshot.batch_id!r}")
        if snapshot.document_counts != EXPECTED_DOCUMENT_COUNTS:
            mismatches.append(f"document_counts={snapshot.document_counts!r}")
        if snapshot.chunk_count != EXPECTED_CHUNK_COUNT:
            mismatches.append(f"chunk_count={snapshot.chunk_count}")
        if mismatches:
            raise RuntimeError(
                "The active corpus changed after this evaluation set was curated; "
                "refresh both language variants before a formal run: "
                + ", ".join(mismatches)
            )
    return snapshot


if len(_PAIRED_CASES) != CURRENT_CASE_COUNT:  # Import-time authoring guard.
    raise RuntimeError(
        f"Current evaluation dataset must contain {CURRENT_CASE_COUNT} cases, "
        f"found {len(_PAIRED_CASES)}"
    )
