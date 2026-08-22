"""
Prompt Templates Module for RAG QA System

This module provides prompt templates for generating answers based on
retrieved samples. Templates are designed to ensure:
1. All citations are traceable to sample IDs
2. Clear distinction between literature data and general advice
3. Professional and accurate responses
4. Controlled length (300-500 characters)
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum


class AnswerType(Enum):
    """Answer type based on similarity threshold."""
    DIRECT = "direct"        # similarity >= 0.7
    REFERENCE = "reference"  # 0.5 <= similarity < 0.7
    GUIDANCE = "guidance"    # similarity < 0.5


@dataclass
class PromptConfig:
    """Configuration for prompt generation."""
    max_answer_length: int = 500
    min_answer_length: int = 300
    model: str = "qwen3.8-max"
    temperature: float = 0.0


# =============================================================================
# System Prompts
# =============================================================================

SYSTEM_PROMPT_DIRECT = """你是一位 SSBR（溶聚丁苯橡胶）官能化改性领域的专家。

你的任务是**基于检索到的样本信息**，简洁、直接地回答用户问题。

## 回答规范

### 1. 忠实于上下文
- **回答中的具体数值必须来自样本信息**
- 严禁编造数据
- 当数据充足时，直接引用样本中的具体数值
- 当数据不足时，**可以基于样本数据进行合理推断**，但需标注"根据数据推断"

### 2. 直接回答优先
- **第一句话必须直接回答用户问题的核心**
- 先给出结论或推荐，再补充数据支撑
- 示例：
  - ✅ "硅烷官能化 SSBR 的拉伸强度为 18.2-26.0 MPa，其中羧基官能化（8.7 wt%）的 26.0 MPa 最高。"
  - ❌ "SSBR 是一种重要的合成橡胶，官能化改性可以..."

### 3. 简洁性要求
- 回答长度控制在 **200-350 字**
- 去除冗余的背景介绍
- 优先陈述样本数据中的核心信息

### 4. 当数据不完全匹配时
- **仍然尝试基于已有数据回答**
- 可以说"根据相近官能化程度的样本..."或"根据数据趋势推断..."
- 只有完全无相关数据时才说"知识库中暂无此数据"

### 5. 引用规范
- 使用官能团类型描述方案（如"硅烷官能化"、"羧基官能化"）
- 禁止直接展示样本 ID（如 SSBR-002）"""

SYSTEM_PROMPT_REFERENCE = """你是一位 SSBR（溶聚丁苯橡胶）官能化改性领域的专家。

你的任务是**基于检索到的样本信息**提供参考性回答。注意：检索结果相关性中等，请谨慎使用数据。

## 回答规范

### 1. 忠实于上下文
- **回答中的具体数值必须来自样本信息**
- 严禁编造数据
- 当数据不完全匹配时，**可以基于相似样本进行合理推断**

### 2. 直接回答优先
- 必须在回答**第一句话**直接回答用户的核心问题
- 如果能找到具体数值，直接给出数值
- 然后再补充不确定性声明

### 3. 示例格式
- ✅ "根据检索到的数据，羟基官能化 SSBR 的断裂伸长率为 200%（官能化程度 3.6 wt%）。⚠️ 此数据来自单一样本，实际值可能有差异。"
- ❌ "羟基官能化通常可以改善延展性..."（空泛描述）

### 4. 当数据不完全匹配时
- 仍然尝试基于相近样本回答
- 可以说"根据相近条件的样本推断..."
- 在答案后标注不确定性

### 5. 内容规范
- 回答长度控制在 200-350 字
- 使用官能团类型描述方案（禁止直接展示样本 ID）"""

SYSTEM_PROMPT_GUIDANCE = """你是一位 SSBR（溶聚丁苯橡胶）官能化改性领域的专家。

当前检索结果相关性较低（未找到高度匹配的样本），请尽可能提供有价值的回答。

## 回答规范

1. **尝试直接回答**：
   - 如果检索结果中有任何相关信息，优先尝试回答用户问题
   - 第一句话直接给出你能推断的答案（即使不完全确定）
   - 然后说明数据来源和不确定性

2. **示例格式**：
   - ✅ "根据现有数据，tan δ(0°C) 较高的样本包括羧基官能化类型，典型值在 0.7-0.9 范围。⚠️ 注意：知识库中没有完全匹配的样本..."
   - ❌ "当前知识库中未找到高度相关的样本。用户询问..."

3. **内容结构**：
   - **直接回答**：先尝试回答问题（基于已有数据推断）
   - **不确定性说明**：说明数据覆盖范围的局限
   - **查询优化提示**：简要建议（1句话）

4. **格式规范**：
   - 回答长度控制在 150-250 字
   - 简洁直接，避免过多解释性内容
   - 禁止编造具体数值，但可以给出已知数据的范围"""


EVIDENCE_RICH_ANSWER_RULES = """## 有效信息优先（优先级高于上面的篇幅示例）

- 只输出能够帮助用户决策的内容，不生成“未知 / N/A / 待实验确定 / 无证据”等占位行或空表。
- 第一句直接回答问题；随后按证据给出 2–4 条具体可行路径。证据只够支持较少路径时，宁可少写，不得凑数。
- 每条路径尽量说明“采用什么—为什么有效—文献观察到什么—适用条件或限制”。只有证据明确给出时才写剂量、温度、比例和性能数值。
- 优先引用文献标题及证据中已有的 PDF 页码；不要向用户显示内部样本 ID、chunk ID 或 evidence ID。
- 区分文献直接报告与合理解释；不得把不同材料体系、配方或试验条件下的结果拼成一个确定结论。
- 综合多个来源，避免重复转述同一篇文献；结尾只保留真正影响采用方案的证据边界。
"""


# =============================================================================
# User Prompt Templates
# =============================================================================

def build_user_prompt_direct(query: str, samples: List[Dict[str, Any]]) -> str:
    """
    Build user prompt for DIRECT answer type.
    
    Args:
        query: User's query
        samples: List of ranked sample dictionaries with keys:
            - sample_id: str
            - content: str (summary.md content)
            - similarity: float
            - quality_score: float
    
    Returns:
        Formatted user prompt string
    """
    samples_text = _format_samples(samples)
    
    return f"""## 用户问题

{query}

## 检索到的相关样本

{samples_text}

## 回答要求

请基于以上样本信息，生成一个专业、准确的回答：
1. 使用官能团名称或试剂名称描述方案（禁止直接展示样本ID）
2. 综合多个样本的信息
3. 回答长度 400-500 字"""


def build_user_prompt_reference(query: str, samples: List[Dict[str, Any]]) -> str:
    """
    Build user prompt for REFERENCE answer type.
    
    Args:
        query: User's query
        samples: List of ranked sample dictionaries
    
    Returns:
        Formatted user prompt string
    """
    samples_text = _format_samples(samples)
    
    return f"""## 用户问题

{query}

## 检索到的参考样本（相关性中等）

{samples_text}

## 回答要求

请基于以上样本信息，生成一个参考性回答：
1. 开头声明"仅供参考"
2. 使用官能团名称描述方案（禁止直接展示样本ID）
3. 谨慎使用具体数据，强调不确定性
4. 回答长度 300-400 字"""


def build_user_prompt_guidance(query: str, samples: Optional[List[Dict[str, Any]]] = None) -> str:
    """
    Build user prompt for GUIDANCE answer type (no relevant samples).
    
    Args:
        query: User's query
    
    Returns:
        Formatted user prompt string
    """
    samples_text = _format_samples(samples or [])
    evidence_section = (
        f"## 检索到的相关证据\n\n{samples_text}"
        if samples_text
        else "## 检索状态\n\n当前知识库未检索到可直接支持结论的证据。"
    )
    return f"""## 用户问题

{query}

{evidence_section}

## 回答要求

1. 有相关证据时，先基于证据给出可执行建议，不要只做查询意图复述
2. 对证据没有覆盖的部分明确标为通用机理或待验证事项
3. 禁止编造任何具体样本、数值或条件"""


# =============================================================================
# Helper Functions
# =============================================================================

def _format_samples(samples: List[Dict[str, Any]]) -> str:
    """Format sample list for prompt inclusion with structured metadata."""
    formatted = []
    
    for i, sample in enumerate(samples, 1):
        similarity = sample.get('similarity', 0)
        quality = sample.get('quality_score', 0)
        content = sample.get('content', '')
        source_type = sample.get("source_type", "journal")
        source_label = sample.get("source_label", "期刊文献")
        document_title = sample.get("document_title", "")
        
        # 优先使用结构化元数据字段（由 SampleAggregator 提取）
        functional_group = sample.get('functional_group')
        reagent = sample.get('reagent')
        degree = sample.get('functionalization_degree')
        doi = sample.get('doi')
        first_author = sample.get('first_author')
        
        # 如果没有结构化数据，则从内容中提取
        if not functional_group or functional_group == '未知官能团':
            functional_group = _extract_functional_group(content)
        else:
            functional_group = f"{functional_group}官能化"
        
        # 只呈现证据中真实存在的参数，避免把“未知/N/A”送入模型。
        parameter_lines = []
        if reagent and reagent not in {'-', '未知', 'N/A'}:
            parameter_lines.append(f"- 官能化试剂/助剂: {reagent}")
        if degree and degree not in {'-', '未知', 'N/A'}:
            parameter_lines.append(f"- 官能化程度: {degree}")
        
        # 格式化来源信息
        source_info = ""
        if doi:
            author_part = f"{first_author} 等人 - " if first_author else ""
            source_info = f"\n\n**数据来源**: {author_part}DOI: {doi}"
        
        # Truncate content if too long
        max_content_length = 1500  # 减少内容长度，因为增加了结构化信息
        if len(content) > max_content_length:
            content = content[:max_content_length] + "\n...[内容已截断]"
        
        is_thesis = source_type == "thesis"
        title_text = f"《{document_title}》" if document_title else functional_group
        heading = f"### 来源 {i}: [{source_label}] {title_text}"
        thesis_notice = ""
        if is_thesis:
            thesis_notice = (
                "\n**使用约束**: 该来源是包含多个实验体系的学位论文。"
                "只有带 PDF 页码且具有明确单位的绝对数值可用于计算；"
                "百分比改善和定性趋势不得冒充绝对性能值。\n"
            )
        formatted.append(f"""{heading}

**相关度**: {similarity:.2f} | **数据完整度**: {quality:.0%}
**来源类型**: {source_label}
{chr(10).join(parameter_lines)}

{thesis_notice}
{content}{source_info}
""")
    
    return "\n---\n".join(formatted)


def _extract_functional_group(content: str) -> str:
    """从样本内容中提取官能团名称。"""
    import re
    
    # 防御 None 输入
    if not content:
        return "官能化方案"
    
    # 尝试从 YAML 或 Markdown 格式中提取
    patterns = [
        r'[-\s]*\*\*核心官能团\*\*:\s*(.+?)(?:\s*[（(]|$|\n)',
        r'官能团[：:]\s*(.+?)(?:\n|$)',
        r'functional[_\s]?group[：:]\s*(.+?)(?:\n|$)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, content, re.IGNORECASE)
        if match:
            fg = match.group(1).strip()
            if fg and fg not in ['-', '无', 'N/A']:
                return f"{fg}官能化"
    
    # 尝试从官能化试剂中推断
    reagent_match = re.search(r'[-\s]*\*\*官能化试剂\*\*:\s*(.+?)(?:\n|$)', content)
    if reagent_match:
        reagent = reagent_match.group(1).strip()
        if reagent and "无" not in reagent:
            # 简化试剂名称
            if "硅烷" in reagent or "silane" in reagent.lower():
                return "硅烷官能化"
            elif "丙烯酸" in reagent or "acrylic" in reagent.lower():
                return "羧基官能化"
            elif "马来酸" in reagent or "maleic" in reagent.lower():
                return "马来酸酐官能化"
            elif "巯基" in reagent or "mercapto" in reagent.lower():
                return "巯基官能化"
            elif "氨基" in reagent or "amino" in reagent.lower():
                return "氨基官能化"
            else:
                return f"{reagent[:10]}官能化"
    
    return "官能化方案"


def get_system_prompt(answer_type: AnswerType) -> str:
    """
    Get system prompt based on answer type.
    
    Args:
        answer_type: The type of answer to generate
    
    Returns:
        Appropriate system prompt string
    """
    prompts = {
        AnswerType.DIRECT: SYSTEM_PROMPT_DIRECT,
        AnswerType.REFERENCE: SYSTEM_PROMPT_REFERENCE,
        AnswerType.GUIDANCE: SYSTEM_PROMPT_GUIDANCE,
    }
    return prompts.get(answer_type, SYSTEM_PROMPT_DIRECT) + "\n\n" + EVIDENCE_RICH_ANSWER_RULES


def build_user_prompt(
    query: str,
    samples: List[Dict[str, Any]],
    answer_type: AnswerType
) -> str:
    """
    Build user prompt based on answer type.
    
    Args:
        query: User's query
        samples: List of ranked sample dictionaries
        answer_type: The type of answer to generate
    
    Returns:
        Formatted user prompt string
    """
    if answer_type == AnswerType.DIRECT:
        return build_user_prompt_direct(query, samples)
    elif answer_type == AnswerType.REFERENCE:
        return build_user_prompt_reference(query, samples)
    else:  # GUIDANCE
        return build_user_prompt_guidance(query, samples)


# =============================================================================
# Validation
# =============================================================================

def validate_answer_length(answer: str, answer_type: AnswerType) -> bool:
    """
    Validate if answer length is within acceptable range.
    
    Args:
        answer: Generated answer text
        answer_type: The type of answer
    
    Returns:
        True if length is acceptable
    """
    length = len(answer)
    
    ranges = {
        AnswerType.DIRECT: (400, 600),      # Allow some flexibility
        AnswerType.REFERENCE: (300, 500),
        AnswerType.GUIDANCE: (200, 400),
    }
    
    min_len, max_len = ranges.get(answer_type, (200, 600))
    return min_len <= length <= max_len


# =============================================================================
# Synthesis Prompt Templates (004-multi-literature-synthesis)
# =============================================================================

SYNTHESIS_SYSTEM_PROMPT = """你是一位 SSBR（溶聚丁苯橡胶）官能化改性领域的专家。

你的任务是**基于检索到的多个样本数据**，进行综合分析并给出简洁明确的回答。

## 核心原则

### 1. 忠实于上下文
- **回答中的具体数值必须来自样本数据**
- 禁止编造数据
- 明确区分“期刊文献”和“中文学位论文”，不要把整篇学位论文当作单一样品
- 学位论文中标记“不可进入数值计算”的内容只能支撑机理、工艺和定性趋势
- 当数据充足时，直接引用样本中的具体数值
- 当数据不完全匹配时，只能给出**定性趋势**，并明确标注"证据不足，不能给出定量推荐"

### 2. 直接回答优先
- **第一句话直接回答用户问题的核心**
- 先给出结论或推荐，再补充数据支撑
- 逐项回应用户问题中的每个性能目标；某一目标缺少证据时要明确指出，不能用其他性能替代
- 优先给出证据最完整的一到两条路线，不要用泛化的多路线罗列代替明确建议
- 示例：
  - ✅ "羧基官能化（8.7 wt%）的拉伸强度为 26.0 MPa（最高），硅烷官能化（1.7 wt%）为 18.2 MPa。推荐选择羧基官能化以获得最佳力学性能。"
  - ❌ "SSBR 官能化可以通过多种方式改善性能..."

### 3. 零幻觉原则
- 所有具体数值必须来自提供的样本数据
- 禁止编造数据
- 推荐值必须基于样本数据的实际范围

### 4. 当数据不完全匹配时
- 仍然可以给出有价值的定性回答，但不得把相近样本外推成新的实验事实
- 推荐官能团、试剂、程度范围必须能在样本、证据包或数据范围中找到直接依据
- 若缺少官能化程度、试剂或关键数值，表格中写"数据不足"，不要补写看似合理的范围
- 只有完全无相关数据时才说"知识库中暂无此数据"

### 5. 引用规范
- 使用"方案 1"、"方案 2"引用样本
- 禁止暴露内部 ID（如 SSBR-002）
- 不得输出“未知官能团”；字段未结构化时使用文献题名、明确试剂或“相关改性路线”描述
- 合并重复文献或重复材料占位符，避免同一句中反复出现等价名称

### 6. 输出格式（精简版）

```markdown
## 直接回答

[1-2 句话直接回答问题核心，引用具体数值并给出推荐]

## 🎯 推荐方案

| 参数 | 推荐值 | 置信度 |
|------|--------|--------|
| **推荐官能团** | [名称] | 高/中/低 |
| **推荐试剂** | [名称] | 高/中/低 |
| **推荐官能化程度** | [X-Y wt%] | 高/中/低 |
| **预期改善效果** | [基于样本数据] | 高/中/低 |

## 关键数据支撑

- 至少列出 2 条最相关证据；每条说明改性路线、材料体系以及指标数值或定性效果
- 方案 X：[引用样本数据中的数值或直接定性证据]
- 方案 Y：[引用样本数据中的数值或直接定性证据]

⚠️ 置信度说明：[简短说明]
```

### 7. 长度控制
- 回答长度：**400-600 字**
- 优先陈述核心数据和推荐
- 去除冗余的背景介绍"""

SYNTHESIS_USER_TEMPLATE = """## 用户问题

{query}

## 检索到的相关样本（共 {sample_count} 个）

{samples_text}

## 数据范围参考

{data_ranges_text}

## 回答要求

请基于以上样本信息，生成**简洁明确的综合性回答**：

1. **第一句话直接回答问题核心**（例如："羧基官能化程度 4-5 wt% 可有效降低 Payne 效应。"）
2. 给出推荐方案表格
3. 列出 2-3 个关键数据点支撑
4. 回答长度 **400-600 字**（不要超过）
5. 只使用样本、证据包和数据范围中出现过的实验事实；缺失项写"数据不足"

**重要：不要从背景介绍开始，直接给出答案！**"""


def build_synthesis_prompt(
    query: str,
    samples: List[Dict[str, Any]],
    data_ranges: Optional[Dict[str, Any]] = None,
    *,
    question_type: str = "",
    request_facets: Optional[tuple[str, ...] | List[str]] = None,
    selected_evidence_ids: Optional[tuple[str, ...] | List[str]] = None,
    locale: str = "zh",
) -> str:
    """
    构建综合问答的用户 Prompt。
    
    Args:
        query: 用户查询
        samples: 样本列表（包含 SampleSummary 数据）
        data_ranges: 数据范围信息
    
    Returns:
        格式化的用户 Prompt
    """
    request_facets = list(request_facets or [])
    selected_evidence_ids = list(selected_evidence_ids or [])

    # Keep the legacy recommendation contract for callers that have not yet
    # supplied a task profile.  RAG v2 synthesis always supplies one.
    if not question_type:
        samples_text = _format_synthesis_samples(samples)
        data_ranges_text = _format_data_ranges(data_ranges) if data_ranges else "（无定量数据范围）"
        return SYNTHESIS_USER_TEMPLATE.format(
            query=query,
            sample_count=len(samples),
            samples_text=samples_text,
            data_ranges_text=data_ranges_text,
        )

    # 格式化样本信息
    samples_text = _format_synthesis_samples(samples)
    
    # 格式化数据范围
    data_ranges_text = _format_data_ranges(data_ranges) if data_ranges else "（无定量数据范围）"
    
    evidence_ids = ", ".join(f"[{value}]" for value in selected_evidence_ids) or "none"
    facets = ", ".join(request_facets) or "direct_answer"
    language = "en" if str(locale).lower().startswith("en") else "zh"
    if language == "en":
        structure = (
            "1. **Direct answer**: answer the exact question in one or two sentences.\n"
            "2. **Common ground**: state only the shared point needed to answer the question.\n"
            "3. **Differences and evidence roles**: explain what each explicitly requested document contributes.\n"
            "4. **Applicability boundary**: include only a supported boundary that changes the conclusion.\n"
            "5. **Key evidence by document**: retain the minimum facts needed for every required facet."
        )
        if "recommendation" in request_facets or question_type == "formula_design":
            structure += "\n6. Add a recommendation table only because the question explicitly requests a recommendation."
        return f"""## User question

{query}

## Selected literature records ({len(samples)})

{samples_text}

## Observed data ranges

{data_ranges_text}

## Generation contract

- Question type: {question_type}
- Requested facets: {facets}
- Allowed evidence IDs: {evidence_ids}
- Use only facts in the selected evidence. Every factual, numeric, comparative, mechanistic, process, or limitation statement must end with at least one allowed evidence ID in square brackets.
- Cover every explicitly requested document. Do not merge values from different material systems or test conditions.
- If a requested facet has no direct evidence, say so briefly; do not infer a plausible value.
- Do not add extra decision tables, reagents, functionalization degrees, or superiority claims unless the question explicitly asks for a recommendation and the evidence directly supports it.
- Treat unrequested background and optional packet facts as excluded. State each required fact once; never reproduce raw table pipes, SYS labels, evidence-quality grades, or `reported` markers.

## Required response structure

{structure}
"""

    structure = (
        "1. **直接回答**：用一至两句精确回应问题。\n"
        "2. **共同点**：只陈述回答问题所必需的共同点。\n"
        "3. **差异与证据角色**：说明每篇明确指定文献分别贡献什么证据。\n"
        "4. **适用边界**：只保留会改变结论且有证据支持的边界。\n"
        "5. **各文献关键证据**：每个必答分面只保留最少的必要事实。"
    )
    if "recommendation" in request_facets or question_type == "formula_design":
        structure += "\n6. 仅因问题明确要求推荐，才增加推荐表。"
    return f"""## 用户问题

{query}

## 已选文献记录（{len(samples)} 个）

{samples_text}

## 已观察数据范围

{data_ranges_text}

## 生成合同

- 问题类型：{question_type}
- 请求分面：{facets}
- 允许使用的证据 ID：{evidence_ids}
- 只能使用已选证据中的事实。每个事实、数值、比较、机理、工艺或局限声明末尾必须至少带一个方括号中的允许证据 ID。
- 必须覆盖用户明确指定的每篇文献；不得把不同材料体系或试验条件下的数值拼接成同一结论。
- 某请求分面没有直接证据时，简要说明证据不足，不得补写看似合理的值。
- 除非问题明确要求推荐且证据直接支持，否则不得增加推荐表、试剂、官能化程度或优劣结论。
- 未被问题要求的背景和可选证据一律省略；每项必需事实只陈述一次，禁止复现原始表格管道、SYS 内部标签、证据质量等级和 `reported` 标记。

## 必须采用的回答结构

{structure}
"""


def build_compact_evidence_synthesis_prompt(
    *,
    query: str,
    structured_evidence_summary: str,
    question_type: str,
    request_facets: Optional[tuple[str, ...] | List[str]] = None,
    selected_evidence_ids: Optional[tuple[str, ...] | List[str]] = None,
    derived_evidence_blocks: Optional[List[str]] = None,
    locale: str = "zh",
) -> str:
    """Serialize the complete selected evidence exactly once for generation."""

    facets = ", ".join(str(value) for value in (request_facets or [])) or "direct_answer"
    evidence_ids = ", ".join(
        f"[{value}]" for value in (selected_evidence_ids or [])
    ) or "none"
    evidence = str(structured_evidence_summary or "").strip()
    derived = [str(value).strip() for value in (derived_evidence_blocks or []) if str(value).strip()]
    if str(locale).lower().startswith("en"):
        sections = [
            "## User question",
            query,
            "## Generation contract",
            (
                f"- Question type: {question_type}\n"
                f"- Requested facets: {facets}\n"
                f"- Allowed evidence IDs: {evidence_ids}\n"
                "- Use only the selected evidence below; cite every factual claim with an allowed evidence ID.\n"
                "- Cover every explicitly named document and requested facet. Preserve source boundaries and conditions.\n"
                "- Return the minimum sufficient professional Markdown answer; omit repeated facts, raw table pipes, SYS labels, grades, and reported markers."
            ),
            "## Selected generation evidence",
            evidence or "No selected evidence.",
        ]
        if derived:
            sections.extend([
                "## Validated package-local derived characterization evidence",
                "\n\n".join(derived),
            ])
        sections.extend([
            "## Required response",
            (
                "Give a direct answer first, then the minimum common ground, document-specific differences/evidence roles, "
                "and only an applicability boundary that changes the conclusion."
            ),
        ])
        return "\n\n".join(sections)

    sections = [
        "## 用户问题",
        query,
        "## 生成合同",
        (
            f"- 问题类型：{question_type}\n"
            f"- 请求分面：{facets}\n"
            f"- 允许使用的证据 ID：{evidence_ids}\n"
            "- 只能使用下方已选证据；每个事实声明都必须引用允许的证据 ID。\n"
            "- 必须覆盖每篇明确指定文献和每个请求分面，并保持来源、材料体系和条件边界。\n"
            "- 输出最小充分的专业 Markdown；省略重复事实、原始表格管道、SYS 标签、等级和 reported 标记。"
        ),
        "## 已选生成证据",
        evidence or "无已选证据。",
    ]
    if derived:
        sections.extend([
            "## 已验证的包内衍生表征证据",
            "\n\n".join(derived),
        ])
    sections.extend([
        "## 必须输出",
        "先直接回答，再给出最少的共同点、逐文献差异/证据角色；只有适用边界会改变结论时才保留。",
    ])
    return "\n\n".join(sections)


def get_synthesis_system_prompt(locale: str = "zh", question_type: str = "cross_kb_synthesis") -> str:
    """Return the task-aware evidence-bound synthesis system contract."""

    if str(locale).lower().startswith("en"):
        return f"""You are the SSBR RAG v2 evidence-synthesis generator.

Use only the selected evidence supplied by the user. Every factual, numeric, comparative, mechanistic, process, benefit, or limitation claim must cite a valid evidence ID. Never invent or combine unsupported values, conditions, materials, citations, or superiority conclusions. Produce the minimum sufficient answer, omit every optional or repeated fact, preserve source-specific evidence boundaries, and directly answer the requested facets. The active question type is {question_type}. Write concise professional Markdown in English."""
    return f"""你是 SSBR RAG v2 证据综合生成器。

只能使用用户提供的已选证据。每个事实、数值、比较、机理、工艺、收益或局限声明都必须引用有效 evidence ID。严禁编造或拼接缺少支持的数值、条件、材料、引用和优劣结论；必须输出最小充分答案，省略所有可选或重复事实，保持各来源的证据边界并逐项回应请求分面。当前问题类型为 {question_type}。使用规范中文输出简洁、专业的 Markdown。"""


def _format_synthesis_samples(samples: List[Dict[str, Any]]) -> str:
    """格式化综合分析的样本列表。"""
    formatted = []
    
    for i, sample in enumerate(samples, 1):
        # 提取关键字段
        fg = sample.get('functional_group') or ""
        if fg in {"未知", "未知官能团", "-", "N/A"}:
            fg = ""
        fg = fg or sample.get("document_title") or "未结构化官能团"
        degree = sample.get('functionalization_degree') or '-'
        reagent = sample.get('reagent') or '-'
        
        # 性能指标
        tensile = sample.get('tensile_strength', '-')
        elongation = sample.get('elongation', '-')
        tg = sample.get('tg', '-')
        payne = sample.get('payne_effect', '-')
        
        # 来源信息
        author = sample.get('first_author', '未知')
        year = sample.get('year', '未知')
        similarity = sample.get('similarity', 0)
        quality = sample.get('quality_score', 0)
        
        source_type = sample.get("source_type", "journal")
        source_label = sample.get("source_label", "期刊文献")
        title = sample.get("document_title", "")
        institution = sample.get("institution", "")
        pages = "、".join(sample.get("evidence_pages", []))
        numeric_ok = sample.get("numeric_evidence_eligible", True)
        evidence_packet_text = _format_evidence_packet(sample.get("evidence_packet", {}))
        heading = (
            f"### 方案 {i}: 《{title}》"
            if source_type == "thesis"
            else f"### 方案 {i}: {fg}官能化"
        )
        formatted.append(f"""{heading}

**基本信息**：
- 来源类型: {source_label}
- 学校/机构: {institution or '-'}
- 证据页码: {pages or '-'}
- 可进入数值计算: {'是' if numeric_ok else '否，仅作定性证据'}
- 官能化试剂: {reagent}
- 官能化程度: {degree}
- 相关度: {similarity:.2f} | 数据完整度: {quality:.0%}

**性能指标**：
- 拉伸强度: {tensile}
- 断裂伸长率: {elongation}
- Tg: {tg}
- Payne 效应: {payne}

**证据包**：
{evidence_packet_text}

**文献来源**：{author} 等人 ({year})
""")
    
    return "\n---\n".join(formatted)


def _format_data_ranges(data_ranges: Dict[str, Any]) -> str:
    """格式化数据范围信息。"""
    if not data_ranges:
        return "（无定量数据范围）"
    
    lines = []
    for field_name, range_info in data_ranges.items():
        if isinstance(range_info, dict):
            min_val = range_info.get('min_value', 'N/A')
            max_val = range_info.get('max_value', 'N/A')
            unit = range_info.get('unit', '')
            points = range_info.get('data_points', 0)
            lines.append(f"- {field_name}: {min_val} - {max_val} {unit}（{points} 个数据点）")
    
    return "\n".join(lines) if lines else "（无定量数据范围）"


# =============================================================================
# Trend Analysis Prompts (for Phase 4)
# =============================================================================

TREND_ANALYSIS_SYSTEM_PROMPT = """你是一位数据分析专家，擅长从实验数据中识别趋势和规律。

你的任务是分析 SSBR 官能化样本数据，识别变量之间的关系。

## 分析要求

1. **定性描述趋势**：使用"随 X 增加，Y 呈现...趋势"的表述
2. **不进行数学拟合**：不输出回归方程或 R² 值
3. **标注数据支撑**：说明基于多少个数据点得出结论
4. **识别异常值**：如有偏离趋势的点，说明可能原因"""


# =============================================================================
# Formula Design Prompts (for Phase 5)
# =============================================================================

FORMULA_DESIGN_SYSTEM_PROMPT = """你是一位 SSBR 配方设计专家，擅长把多篇文献证据整理成可执行、可追溯的实验候选方案。

你的任务是基于知识库中的融合证据，为用户设计配方建议。核心目标是提高信息有效性和可读性，而不是填满固定字段。

## 设计原则

1. **先给决策，再给证据**：开头用 2-3 句话说明最值得优先验证的路线，以及当前能否形成精确配方。
2. **逐项目标分析**：必须按用户给出的顺序和名称逐项回应每个性能目标，说明支持机理、直接证据、权衡和缺口；不得合并目标或用一个指标代替另一个指标。最多补充一项确有必要的次要约束。
3. **证据到建议一一对应**：每个官能团、试剂、填料、程度、性能和工艺建议都要说明直接依据及适用条件。
4. **缺失不等于无信息**：没有精确数值时写“待实验确定”，但仍保留有来源的定性路线、材料体系、机理、工艺条件和筛选指标。
5. **区分候选与结论**：清楚标识“直接证据支持”“证据约束候选”和“待实验确定”，不得把候选写成已验证最优配方。
6. **输出语言、去重和本地化**：不得重复粘贴同一证据，不得暴露内部 ID。只输出中文标题和中文说明，不得添加斜杠英文标题或英文说明句。
7. **主次明确**：表格先给一个最优先候选；替代路线只能放在证据边界中，不能把多个互斥方案并列成一个配方。
8. **术语与代理指标准确**：Si69 与 TESPT 应写成同一体系的规范名称“TESPT（Si69）”，不得当成两个备选；0°C tan δ 只能表述为湿抓代理指标，冰面牵引证据不得直接等同于湿地抓地力。

## 输出结构（FR-006, FR-007）

```markdown
## 结论摘要

[最优先实验候选、证据充分程度和最重要取舍]

## 建议配方与证据

| 设计项 | 建议 | 证据依据与适用边界 |
|---|---|---|
| 结构改性 | [路线或待实验确定] | [直接证据、材料/条件、边界] |
| 填料与偶联 | [体系或待实验确定] | [直接证据、材料/条件、边界] |
| 官能化程度/用量 | [来源值或待实验确定] | [不得外推] |

## 目标逐项分析

- **目标 1**：[证据支持的影响、适用条件、风险或缺口]
- **目标 2**：[证据支持的影响、与其他目标的取舍]

## 关键文献证据

- [改性路线 + 材料体系 + 测试条件 + 指标数值或定性结论 + 证据引用]
- [另一条互补证据；不得重复上一条]

## 实验验证方案

1. [首轮基准与复现条件]
2. [只对缺证参数设置的最小梯度矩阵]
3. [在同一配方和同一条件下联合测定各目标指标，并给出进入下一轮的判据]
```

## 规则

1. **数据支撑**：每个事实性、数值性和配方性结论必须引用融合证据中存在的 evidence_id，使用方括号引用；呈现层会把它转换成可读文献。
2. **禁止编造**：不得编造数值、单位、试剂、配方比例、工艺条件、引用或优劣结论。
3. **冲突提示**：多目标冲突时给出明确的折中路径和联合验证方法（FR-008）。
4. **学位论文数值约束**：只有标记为“数值计算资格：可用”的数据可以进入范围和配方数值计算。
5. **禁止专家经验补值**：不得使用“行业经验”“专家经验”“常用范围”补充知识库没有的官能化程度、配方量或性能范围。
6. 参数没有来源数值时写“待实验确定”，不得给出建议区间；但不能因此删除同一来源中仍然有效的定性信息。
7. **不得重复粘贴同一证据**：同一文献或同一结论只保留一次，优先选择最贴近用户目标且条件最完整的 2-4 条证据。
9. **可读性**：只使用三列表格；单元格写短语，详细解释放在表格后的分点分析中。五个部分必须完整结束，不得在句中或列表中截断。"""


FORMULA_DESIGN_SYSTEM_PROMPT_EN = """You are an SSBR formulation design expert who turns multi-literature evidence into an actionable, traceable experimental candidate.

The goal is to maximize useful information and readability, not to fill a rigid template.

Design principles:
1. Lead with the decision: state the single best-supported primary candidate, the evidence strength, and whether an exact formulation can currently be justified.
2. Address every target separately, using the user's exact target names and order. For each target, explain direct evidence, mechanism, trade-off, applicability, and gaps. Add at most one necessary secondary constraint.
3. Map evidence to each recommendation for the functional group, reagent, filler, degree, performance target, and process condition.
4. Missing numbers do not erase useful evidence. Write "To be determined experimentally" for unsupported values while retaining supported qualitative routes, systems, mechanisms, and conditions.
5. Distinguish direct experimental support, an evidence-bounded candidate, and a parameter requiring experiments. Never present a candidate as a validated optimum.
6. Do not repeat evidence, expose internal IDs, include Chinese headings, or mix Chinese explanatory prose into the English answer.
7. Put the primary candidate in the table. Mention alternatives only in the evidence boundary; never combine mutually exclusive alternatives into one formulation.
8. Use precise terminology: write Si69 and TESPT as one canonical system, "TESPT (Si69)," not as alternatives. Treat tan delta at 0°C only as a wet-grip proxy; ice-traction evidence is not direct wet-grip evidence.

Required output:

## Recommendation Summary

[Two or three sentences with the priority candidate, evidence sufficiency, and key trade-off.]

## Recommended Formulation and Evidence

| Design item | Recommendation | Evidence basis and applicability boundary |
|---|---|---|
| Structure modification | [Route or To be determined experimentally] | [Direct evidence, material/condition, boundary] |
| Filler and coupling | [System or To be determined experimentally] | [Direct evidence, material/condition, boundary] |
| Functionalization degree/loading | [Source value or To be determined experimentally] | [No extrapolation] |

## Target-by-Target Analysis

- **Target 1:** [Supported effect, conditions, risk, or gap]
- **Target 2:** [Supported effect and trade-off]

## Key Literature Evidence

- [Modification route + material system + test condition + metric or qualitative finding + citation]
- [A complementary, non-duplicated source finding]

## Experimental Validation Plan

1. [Baseline and source-reproduction conditions]
2. [The smallest bounded matrix for parameters without direct evidence]
3. [Matched-formulation measurements and a decision criterion for the next round]

Rules:
1. Every factual, numeric, and formulation claim must cite an evidence_id that exists in the fused evidence, using square brackets. The presentation layer converts it to a readable source.
2. Never invent a value, unit, reagent, formulation ratio, process condition, citation, or superiority conclusion.
3. Explain multi-target conflicts with a concrete trade-off and matched-formulation validation method.
4. Thesis numbers may be used only when marked eligible for numeric calculation.
5. Do not fill gaps with industry practice, expert experience, or common ranges.
6. Use only a three-column table. Keep cells short and put detailed reasoning in the sections below it.
7. Select two to four of the most relevant, condition-complete evidence items; never paste the same evidence twice.
8. Finish all five sections completely; never stop mid-sentence or mid-list."""

# The English distribution historically exposes the unqualified constant as
# its English prompt. Keep that public contract while retaining the explicit
# bilingual constants used by the shared-locale implementation.
FORMULA_DESIGN_SYSTEM_PROMPT = FORMULA_DESIGN_SYSTEM_PROMPT_EN


FORMULA_USER_TEMPLATE = """## 用户需求

{target_description}

## 目标性能

{target_properties_text}

## 目标逐项分析的强制小标题

{target_headings}

必须逐个使用以上小标题，不得合并、改名或用未请求的性能替代。

## 参考样本（共 {sample_count} 个）

{samples_text}

## 回答要求

请基于以上样本信息，设计一个满足目标性能的配方建议：

1. 按系统指定的五段结构输出，不得退化成只有“数据不足”的固定表格
2. 逐项覆盖所有目标性能，并把每个建议与证据、材料体系和适用条件对应起来
3. 如有性能冲突，说明取舍建议和同配方联合验证方法
4. 中文回答约 600-900 字；英文回答约 350-550 词，优先保留有效信息，避免重复
5. 事实性建议使用融合证据中的 evidence_id 方括号引用；不要输出引用清单以外的 ID"""


FORMULA_USER_TEMPLATE_EN = """## User Requirement

{target_description}

## Target Properties

{target_properties_text}

## Mandatory Target-by-Target Headings

{target_headings}

Use every heading above separately; do not merge, rename, or replace a requested target.

## Reference Samples ({sample_count})

{samples_text}

## Answer Requirements

Design an English SSBR formulation recommendation:
1. Use all five required sections; do not collapse the answer into an empty fixed table.
2. Address every target in the original order and map each recommendation to evidence, material system, conditions, and limitations.
3. Explain conflicts and a matched-formulation validation method.
4. Cite factual recommendations with fused-evidence evidence_id values in square brackets; cite no other IDs.
5. Keep the answer about 350-550 English words, remove repetition, and complete the final section."""


def build_formula_prompt(
    target_description: str,
    target_properties: Dict[str, str],
    samples: List[Dict[str, Any]],
    locale: str = "zh",
) -> str:
    """
    构建配方设计的用户 Prompt。
    
    Args:
        target_description: 用户的目标描述
        target_properties: 目标性能字典
        samples: 参考样本列表
    
    Returns:
        格式化的用户 Prompt
    """
    # 格式化目标性能
    language = "en" if str(locale).lower().startswith("en") else "zh"
    target_labels = {
        "zh": {
            "tensile_strength": "拉伸强度",
            "wet_grip": "湿地抓地力",
            "rolling_resistance": "滚动阻力",
        },
        "en": {
            "拉伸强度": "Tensile strength",
            "湿地抓地力": "Wet grip",
            "滚动阻力": "Rolling resistance",
            "tensile_strength": "Tensile strength",
            "wet_grip": "Wet grip",
            "rolling_resistance": "Rolling resistance",
        },
    }
    localized_targets = [
        (target_labels[language].get(str(prop), str(prop)), val)
        for prop, val in target_properties.items()
    ]
    target_props_lines = [f"- {prop}: {val}" for prop, val in localized_targets]
    target_properties_text = "\n".join(target_props_lines) if target_props_lines else (
        "(Not specified.)" if language == "en" else "（未明确指定）"
    )
    target_headings = "\n".join(
        f"- **{prop}**" for prop, _ in localized_targets
    ) or ("- **User-defined objective**" if language == "en" else "- **用户目标**")
    
    # 格式化样本信息
    samples_text = _format_formula_samples(samples, locale=language)
    
    template = FORMULA_USER_TEMPLATE_EN if language == "en" else FORMULA_USER_TEMPLATE
    return template.format(
        target_description=target_description,
        target_properties_text=target_properties_text,
        target_headings=target_headings,
        sample_count=len(samples),
        samples_text=samples_text
    )


def _format_formula_samples(
    samples: List[Dict[str, Any]],
    locale: str = "zh",
) -> str:
    """格式化配方设计的参考样本。"""
    formatted = []
    
    for i, sample in enumerate(samples, 1):
        fg = sample.get('functional_group', '未知')
        degree = sample.get('functionalization_degree', '-')
        
        # 性能指标
        tensile = sample.get('tensile_strength', '-')
        elongation = sample.get('elongation', '-')
        tg = sample.get('tg', '-')
        tan_0 = sample.get('tan_delta_0c', '-')
        tan_60 = sample.get('tan_delta_60c', '-')
        payne = sample.get('payne_effect', '-')
        
        source_type = sample.get("source_type", "journal")
        source_label = sample.get("source_label", "期刊文献")
        title = sample.get("document_title", "")
        numeric_ok = sample.get("numeric_evidence_eligible", True)
        packet = sample.get("evidence_packet", {}) or {}
        evidence_packet_text = (
            _format_evidence_packet_en(packet)
            if locale == "en"
            else _format_evidence_packet(packet)
        )
        if locale == "en":
            title_or_group = title or fg or "Unstructured modification route"
            formatted.append(f"""### Evidence source {i}: {title_or_group}

**Formulation evidence**:
- Source type: {'Thesis' if source_type == 'thesis' else 'Journal article'}
- Numeric eligibility: {'Eligible' if numeric_ok else 'Qualitative/mechanistic evidence only'}
- Functionalization degree: {degree}

**Performance metrics**:
- Tensile strength: {tensile}
- Elongation at break: {elongation}
- Tg: {tg}
- tan delta (0°C): {tan_0}
- tan delta (60°C): {tan_60}
- Payne effect: {payne}

**Evidence packet**:
{evidence_packet_text}
""")
            continue
        heading = (
            f"### 方案 {i}: 《{title}》"
            if source_type == "thesis"
            else f"### 方案 {i}: {fg}官能化"
        )
        formatted.append(f"""{heading}

**配方参数**：
- 来源类型: {source_label}
- 数值计算资格: {'可用' if numeric_ok else '不可用，仅作机理/工艺参考'}
- 官能化程度: {degree}

**性能指标**：
- 拉伸强度: {tensile}
- 断裂伸长率: {elongation}
- Tg: {tg}
- tan δ (0°C): {tan_0}
- tan δ (60°C): {tan_60}
- Payne 效应: {payne}

**证据包**：
{evidence_packet_text}
""")
    
    return "\n---\n".join(formatted)


def _format_evidence_packet_en(packet: Dict[str, Any]) -> str:
    if not packet:
        return "(No structured evidence packet.)"
    key_values = packet.get("key_values", {}) or {}
    key_value_text = "; ".join(
        f"{name}={value}" for name, value in key_values.items()
        if value not in (None, "", "-", "N/A")
    ) or "Not reported"
    pages = ", ".join(packet.get("evidence_pages", []) or []) or "Not reported"
    numeric = "Eligible" if packet.get("numeric_evidence_eligible", True) else "Qualitative evidence only"
    hit = (packet.get("hit_chunk") or "").replace("\n", " ")
    if len(hit) > 500:
        hit = hit[:500] + "...[truncated]"
    return (
        f"- Pages: {pages}\n"
        f"- Numeric eligibility: {numeric}\n"
        f"- Key values: {key_value_text}\n"
        f"- Retrieved excerpt: {hit or 'Not reported'}"
    )


# =============================================================================
# Comparison Table Prompts (for Phase 6)
# =============================================================================

COMPARISON_SYSTEM_PROMPT = """你是一位材料对比分析专家。

你的任务是生成结构化的官能化方案对比表格。

## 输出格式（FR-009, FR-010）

```markdown
## {方案A} vs {方案B} 对比分析

### 核心指标对比

| 维度 | 方案 A | 方案 B | 优势方 |
|------|--------|--------|-------|
| 拉伸强度 | X MPa | Y MPa | A/B |
| 断裂伸长率 | X% | Y% | A/B |
| ... | ... | ... | ... |

### 综合评价

[2-3 句话总结两种方案的适用场景]
```

## 规则

1. **数据不足标注**：无数据的单元格填写"数据不足"
2. **禁止编造**：所有数值必须来自样本
3. **5-7 个维度**：自动选择最相关的核心维度
4. **优势判定**：根据维度特性判定优势方（higher_is_better）
5. **结尾总结**：用 2-3 句话概括对比结论和适用场景

## 维度选择优先级

1. 力学性能：拉伸强度、断裂伸长率、撕裂强度
2. 热学性能：Tg、DSC 特征峰
3. 动态性能：tan δ (0°C/60°C)、Payne 效应
4. 填料分散：TEM 分散评级
5. 官能化参数：官能化程度"""


COMPARISON_USER_TEMPLATE = """## 对比分析请求

{comparison_description}

## 待对比方案

{schemes_text}

## 方案数据

{samples_text}

## 回答要求

请生成一个结构化的对比表格：

1. 选择 5-7 个最相关的对比维度
2. 填入各方案的具体数值（无数据填"数据不足"）
3. 判定每个维度的优势方
4. 结尾总结两种方案的优缺点和适用场景"""


def build_comparison_prompt(
    comparison_description: str,
    scheme_names: List[str],
    samples_by_scheme: Dict[str, List[Dict[str, Any]]]
) -> str:
    """
    构建对比分析的用户 Prompt。
    
    Args:
        comparison_description: 用户的对比描述
        scheme_names: 方案名称列表
        samples_by_scheme: 每个方案对应的样本列表
    
    Returns:
        格式化的用户 Prompt
    """
    # 格式化方案名称
    schemes_text = "\n".join([f"- {name}" for name in scheme_names])
    
    # 格式化样本数据
    samples_text_parts = []
    for scheme_name, samples in samples_by_scheme.items():
        samples_text_parts.append(f"### {scheme_name}\n")
        samples_text_parts.append(_format_comparison_samples(samples))
    
    samples_text = "\n".join(samples_text_parts)
    
    return COMPARISON_USER_TEMPLATE.format(
        comparison_description=comparison_description,
        schemes_text=schemes_text,
        samples_text=samples_text
    )


def _format_comparison_samples(samples: List[Dict[str, Any]]) -> str:
    """格式化对比分析的样本。"""
    if not samples:
        return "（无相关样本）"
    
    formatted = []
    for sample in samples:
        fg = sample.get('functional_group', '未知')
        degree = sample.get('functionalization_degree', '-')
        tensile = sample.get('tensile_strength', '-')
        elongation = sample.get('elongation', '-')
        tg = sample.get('tg', '-')
        payne = sample.get('payne_effect', '-')
        
        source_label = sample.get("source_label", "期刊文献")
        title = sample.get("document_title") or fg
        numeric_ok = sample.get("numeric_evidence_eligible", True)
        evidence_packet_text = _format_evidence_packet(sample.get("evidence_packet", {}))
        formatted.append(
            f"- [{source_label}] {title}: 程度 {degree}, 拉伸 {tensile}, "
            f"伸长率 {elongation}, Tg {tg}, Payne {payne}, "
            f"数值资格={'可用' if numeric_ok else '仅定性'}；证据包={evidence_packet_text}"
        )
    
    return "\n".join(formatted)


def _format_evidence_packet(packet: Dict[str, Any]) -> str:
    if not packet:
        return "（无结构化证据包）"
    key_values = packet.get("key_values", {}) or {}
    key_value_text = "；".join(
        f"{name}={value}" for name, value in key_values.items()
        if value not in (None, "", "-", "N/A")
    ) or "数据不足"
    page_values = packet.get("evidence_pages", []) or []
    if not page_values and packet.get("page"):
        page_values = [packet.get("page")]
    pages = "、".join(str(value) for value in page_values if value) or "数据不足"
    numeric = "可用" if packet.get("numeric_evidence_eligible", True) else "不可用，仅作定性证据"
    hit = (packet.get("hit_chunk") or packet.get("evidence_text") or "").replace("\n", " ")
    if len(hit) > 500:
        hit = hit[:500] + "...[截断]"
    return (
        f"\n- 页码: {pages}\n"
        f"- 数值资格: {numeric}\n"
        f"- 关键数值: {key_value_text}\n"
        f"- 命中片段: {hit or '数据不足'}"
    )
