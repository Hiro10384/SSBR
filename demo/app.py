"""
SSBR 官能化方案智能推荐系统 - Web Demo
基于 RAG 语义检索和问答生成的绿色轮胎材料推荐

用于毕业项目演示

Usage:
    python demo/app.py
    
Then open http://localhost:7861 in browser

性能优化 (2026-03-19):
- 启动时预加载向量缓存
- 查询延迟从 25-30秒 降低到 1-2秒

功能增强 (2026-03-19 - 003-rag-qa-enhancement):
- 添加 AI 问答功能（自然语言回答生成）
- 集成交叉编码器重排
- 支持检索+回答和仅检索两种模式

功能增强 (2026-03-25 - 004-multi-literature-synthesis):
- 添加多文献综合分析模式
- 添加对比分析功能
- 添加配方设计功能
"""

import os
import sys
import time
import io
import re
import threading
from pathlib import Path
from typing import Any, Dict, List, Tuple

# 修复 Windows 控制台 Unicode 编码问题
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if sys.stderr.encoding != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# 添加项目路径
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")

import gradio as gr
from scripts.rag_search import RAGSearchEngine
from scripts.qa_engine import QAEngine, QAEngineConfig
from scripts.models import AnswerType, SynthesisMode
from scripts.rag_v2.presentation import (
    build_confidence_profile,
    export_user_report,
    localize_known_terms_in_text,
    localize_term,
    render_confidence_profile,
    render_evidence_status,
    safe_user_text,
)
from demo.data_formatter import (
    format_result_for_display,
    format_results_as_markdown,
    format_detail_as_markdown,
    rank_friendly_results,
    FriendlyResult,
    similarity_to_match_level
)
from demo.ui_contract import SHARED_CSS


def env_bool(name: str, default: bool) -> bool:
    """Read a boolean environment variable using common true/false spellings."""
    value = os.environ.get(name)
    if value is None:
        return default
    normalized = value.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"{name} must be a boolean value, got {value!r}")


def summarize_cache_stats(stats: Dict) -> Tuple[int, str]:
    """Return total document count and a short per-source summary."""
    sources = stats.get("sources", {})
    total_documents = sum(
        int(source_stats.get("total_documents", 0) or 0)
        for source_stats in sources.values()
    )
    source_parts = [
        f"{source_stats.get('source_label', source_type)}: "
        f"{source_stats.get('total_documents', 0)}"
        for source_type, source_stats in sources.items()
    ]
    return total_documents, "，".join(source_parts)


def make_detail_choices(results: List[FriendlyResult]) -> List[Tuple[str, str]]:
    """Build stable Gradio dropdown choices without exposing internal ids."""
    return [
        (
            f"来源 {result.index}: {result.document_title or result.functional_group}",
            f"{result.source_type}::{result._internal_id}",
        )
        for result in results
    ]


# 初始化检索引擎（启用向量缓存）
print("正在初始化检索引擎...")
engine = RAGSearchEngine(use_cache=True)

UI_ENABLE_RERANK = env_bool("RAG_UI_ENABLE_RERANK", True)
UI_PRELOAD_CACHE = env_bool("RAG_UI_PRELOAD_CACHE", True)
UI_PRELOAD_RERANKER = env_bool("RAG_UI_PRELOAD_RERANKER", False)
UI_SHOW_QUERY_REWRITE = env_bool("RAG_UI_SHOW_QUERY_REWRITE", False)
UI_SYNTHESIS_TARGET_MS = int(os.environ.get("RAG_UI_SYNTHESIS_TARGET_MS", "120000"))

# 初始化 QA 引擎
print("正在初始化问答引擎...")
qa_config = QAEngineConfig(
    enable_rerank=UI_ENABLE_RERANK,
    enable_quality_scoring=True
)
qa_engine = QAEngine(config=qa_config, search_engine=engine)

# 存储当前搜索结果（用于详情查看）
current_results: list[FriendlyResult] = []

# 启动时预加载缓存的标志
_cache_preloaded = False
_reranker_preloaded = False
_document_semantic_preload_started = False


def _confidence_profile_markdown(response: Any, locale: str = "zh") -> str:
    metadata = getattr(response, "workflow_metadata", {}) or {}
    profile = metadata.get("confidence_profile") or {}
    if not profile:
        profile = build_confidence_profile(
            getattr(response, "evidence_pool", {}) or {},
            getattr(response, "evidence_sufficiency", {}) or {},
            getattr(response, "samples", []) or [],
        )
    return render_confidence_profile(profile, locale=locale)


def format_query_rewrite_stats(query_rewrite: Dict) -> str:
    """Format question understanding and rewrite diagnostics for the stats area."""
    if not UI_SHOW_QUERY_REWRITE or not query_rewrite:
        return ""
    question_type = str(query_rewrite.get("question_type") or "").strip()
    rewrite_strategy = str(query_rewrite.get("rewrite_strategy") or "").strip()
    expanded = str(query_rewrite.get("expanded_query") or "").strip()
    retrieval = str(query_rewrite.get("retrieval_query") or "").strip()
    rewritten = str(query_rewrite.get("rewritten_query") or "").strip()
    status = str(query_rewrite.get("validation_status") or "").strip()
    if not any([question_type, rewrite_strategy, expanded, retrieval, rewritten]):
        return ""
    elapsed_ms = query_rewrite.get("elapsed_ms", 0)
    provider = query_rewrite.get("provider") or "local"
    model = query_rewrite.get("model") or "unknown"
    type_labels = {
        "direct_lookup": "直接查询",
        "mechanism_explanation": "机理解释",
        "numeric_evidence": "数值证据",
        "condition_extraction": "条件提取",
        "property_targeting": "性能目标",
        "formula_design": "配方设计",
        "comparison": "方案对比",
        "cross_kb_synthesis": "跨库综合",
        "journal_only": "期刊限定",
        "thesis_only": "学位论文限定",
        "patent_only": "专利限定",
        "abstention": "拒答/不检索",
    }
    lines = ["### 查询理解与扩写"]
    if question_type:
        lines.append(f"- 问题类型：{type_labels.get(question_type, question_type)}")
    if rewrite_strategy:
        lines.append(f"- 改写套路：{rewrite_strategy}")
    if expanded:
        lines.append(f"- 扩写后问题：{expanded}")
    if retrieval:
        lines.append(f"- 检索输入：{retrieval}")
    if status:
        lines.append(f"- 改写状态：{status}")
    lines.append(f"- 改写耗时：{elapsed_ms}ms ({provider}, {model})")
    return "\n".join(lines)


def preload_cache():
    """预加载向量缓存（在首次访问前调用）"""
    global _cache_preloaded
    if _cache_preloaded:
        return

    if not UI_PRELOAD_CACHE:
        print("向量缓存预加载已关闭，将在首次查询时按需加载。")
        _cache_preloaded = True
        return
    
    print("正在预加载向量缓存...")
    start = time.time()
    
    try:
        updated = engine.ensure_cache()
        elapsed = time.time() - start
        
        stats = engine.get_cache_stats()
        total_documents, source_summary = summarize_cache_stats(stats)
        suffix = f"（{source_summary}）" if source_summary else ""
        print(f"✅ 向量缓存加载完成: {total_documents} 个文档{suffix}，"
              f"更新 {updated} 个，耗时 {elapsed:.1f} 秒")

        _cache_preloaded = True
    except Exception as e:
        print(f"⚠️ 向量缓存加载失败: {e}")

    _cache_preloaded = True


def preload_document_semantic_async() -> None:
    """后台预热普通问答排序器，不阻塞 Web 服务开放端口。"""
    global _document_semantic_preload_started
    if _document_semantic_preload_started or not engine.enable_document_semantic_rerank:
        return
    _document_semantic_preload_started = True

    def _warm() -> None:
        start = time.time()
        try:
            count = engine.preload_document_semantic_ranker()
            print(f"✅ 问答语义排序预热完成: {count} 篇正式文献，耗时 {time.time() - start:.1f} 秒")
        except Exception as exc:
            print(f"⚠️ 问答语义排序将在首次查询时加载: {exc}")

    threading.Thread(target=_warm, name="document-semantic-warmup", daemon=True).start()


def preload_reranker():
    """按配置预热 reranker，避免 UI 默认冷启动强制加载重模型。"""
    global _reranker_preloaded
    if _reranker_preloaded or not qa_engine.config.enable_rerank:
        return
    if not UI_PRELOAD_RERANKER:
        print("重排模型预加载已关闭；首次启用重排的查询会按需加载。")
        _reranker_preloaded = True
        return
    print("正在预热重排模型...")
    start = time.time()
    try:
        qa_engine.reranker.warmup()
        print(f"  ✅ 重排模型预热完成，耗时 {time.time() - start:.1f} 秒")
    except Exception as e:
        print(f"  ⚠️ 重排模型将在首次使用时加载: {e}")
    _reranker_preloaded = True


# ==================== 核心功能函数 ====================

def search_and_answer(query: str, top_k: int = 3) -> tuple:
    """
    执行语义检索并生成 AI 回答
    
    Returns:
        (answer_html, samples_html, dropdown_choices, stats_text)
    """
    global current_results
    
    # 确保缓存已加载
    preload_cache()
    
    if not query.strip():
        return (
            "❌ 请输入您的研究问题",
            "",
            gr.update(choices=[], value=None),
            ""
        )
    
    try:
        # 执行问答
        response = qa_engine.answer(query, top_k=int(top_k), include_samples=True)
        
        # 格式化 AI 回答
        answer = response.answer
        answer_type_label = {
            AnswerType.DIRECT: "✅ 高相关度回答",
            AnswerType.REFERENCE: "⚠️ 参考性回答",
            AnswerType.GUIDANCE: "💡 引导性回答"
        }.get(answer.answer_type, "回答")
        
        # 将样本ID转换为用户友好的官能团名称
        source_descriptions = []
        if answer.source_samples and response.samples:
            for sample_id in answer.source_samples:
                for r in response.samples:
                    if r.sample_id == sample_id:
                        content = engine.get_summary_content(
                            sample_id,
                            source_type=r.source_type,
                            summary_path=r.summary_path,
                        )
                        if content:
                            fr = format_result_for_display(
                                sample_id=sample_id,
                                similarity=r.similarity,
                                summary_content=content,
                                index=0,
                                query=query,
                                source_type=r.source_type,
                                source_label=r.source_label,
                                document_title=r.document_title,
                            )
                            source_descriptions.append(
                                f"[{fr.source_label}] "
                                f"{fr.document_title or fr.functional_group}"
                            )
                        break
        
        # 置信度转换为用户友好描述
        confidence_label = {
            "high": "高",
            "medium": "中等",
            "low": "较低"
        }.get(answer.confidence.value, answer.confidence.value)
        
        answer_html = f"""### {answer_type_label}

{answer.answer_text}

---
**参考方案**: {', '.join(source_descriptions) if source_descriptions else '通用领域知识'}
**回答证据置信度**: {confidence_label}

{_confidence_profile_markdown(response)}
"""
        
        # 格式化样本列表（用户友好格式，不暴露内部ID和分数）
        if response.samples:
            # 先转换为用户友好格式
            friendly_results = []
            for i, r in enumerate(response.samples, 1):
                content = engine.get_summary_content(
                    r.sample_id,
                    source_type=r.source_type,
                    summary_path=r.summary_path,
                )
                if content:
                    fr = format_result_for_display(
                        sample_id=r.sample_id,
                        similarity=r.similarity,
                        summary_content=content,
                        index=i,
                        query=query,
                        source_type=r.source_type,
                        source_label=r.source_label,
                        document_title=r.document_title,
                    )
                    friendly_results.append(fr)
            friendly_results = rank_friendly_results(friendly_results)
            current_results = friendly_results
            
            # 使用用户友好的表格格式
            samples_html = "### 相关方案\n\n"
            samples_html += "| 排名 | 文献或方案 | 来源类型 | 文献相关度 | 证据预览 |\n"
            samples_html += "|:----:|-----------|:--------:|:------:|------|\n"
            
            for fr in friendly_results:
                match_emoji = {"高": "🟢", "中": "🟡", "低": "🔵"}.get(fr.match_level, "⚪")
                label = fr.document_title or fr.functional_group
                preview = (fr.summary or fr.recommendation or fr.reagent or "待查看详情")
                preview = re.sub(r"\s+", " ", preview).replace("|", "/")[:180]
                samples_html += (
                    f"| {fr.index} | **{label}** | {fr.source_label} | "
                    f"{match_emoji} {fr.match_level} | {preview} |\n"
                )
            
            dropdown_choices = make_detail_choices(friendly_results)
        else:
            samples_html = "*无相关样本*"
            current_results = []
            dropdown_choices = []
        
        # 性能统计（简化展示，隐藏技术细节）
        total_time = response.total_time_ms
        if total_time < 1000:
            stats_text = f"⏱️ 响应时间: {total_time}ms"
        else:
            stats_text = f"⏱️ 响应时间: {total_time/1000:.1f}s"
        
        rewrite_stats = format_query_rewrite_stats(
            response.diagnostics.get("query_rewrite", {})
        )
        if rewrite_stats:
            stats_text = f"{stats_text}\n\n{rewrite_stats}"

        return (
            answer_html,
            samples_html,
            gr.update(
                choices=dropdown_choices,
                value=dropdown_choices[0][1] if dropdown_choices else None,
            ),
            stats_text
        )
        
    except Exception as e:
        current_results = []
        error_msg = str(e)
        
        # 提供更友好的错误消息
        if "额度不足" in error_msg or "quota" in error_msg.lower():
            user_error = "❌ API 额度不足，请联系管理员充值"
        elif "网络" in error_msg or "timeout" in error_msg.lower():
            user_error = "❌ 网络连接超时，请稍后重试"
        elif "API" in error_msg:
            user_error = "❌ API 服务暂时不可用，请稍后重试"
        else:
            user_error = "❌ 回答生成暂时失败，请稍后重试。"
        
        return (
            user_error,
            "",
            gr.update(choices=[], value=None),
            ""
        )


def search_samples(query: str, top_k: int = 5) -> tuple:
    """执行语义检索并返回格式化结果"""
    global current_results
    
    # 确保缓存已加载
    preload_cache()
    
    if not query.strip():
        return "❌ 请输入您的研究需求", "", gr.update(choices=[], value=None), ""
    
    if not engine.embedding_service.is_available():
        return "❌ 系统暂时不可用，请稍后再试", "", gr.update(choices=[], value=None), ""
    
    try:
        # 执行检索
        results = qa_engine.search_only(query, top_k=int(top_k))
        rewrite_stats = format_query_rewrite_stats(
            qa_engine.last_trace.get("query_rewrite", {})
        )
        
        if not results:
            current_results = []
            return "### 未找到相关方案\n\n请尝试调整查询关键词。", "", gr.update(choices=[], value=None), rewrite_stats
        
        # 转换为用户友好格式
        friendly_results = []
        for i, r in enumerate(results, 1):
            content = engine.get_summary_content(
                r.sample_id,
                source_type=r.source_type,
                summary_path=r.summary_path,
            )
            if content:
                fr = format_result_for_display(
                    sample_id=r.sample_id,
                    similarity=r.similarity,
                    summary_content=content,
                    index=i,
                    query=query,
                    source_type=r.source_type,
                    source_label=r.source_label,
                    document_title=r.document_title,
                )
                friendly_results.append(fr)
        
        friendly_results = rank_friendly_results(friendly_results)
        current_results = friendly_results
        
        # 格式化主要结果
        main_output = format_results_as_markdown(friendly_results, query)
        
        # 构建下拉选项（使用官能团名称）
        dropdown_choices = make_detail_choices(friendly_results)
        
        # 默认显示第一个方案的详情
        first_detail = format_detail_as_markdown(friendly_results[0]) if friendly_results else ""
        
        return main_output, first_detail, gr.update(
            choices=dropdown_choices,
            value=dropdown_choices[0][1] if dropdown_choices else None,
        ), rewrite_stats
        
    except Exception as e:
        current_results = []
        return f"❌ 检索出错，请稍后重试", "", gr.update(choices=[], value=None), ""


def get_sample_detail(selection: str) -> str:
    """获取选中方案的详细信息"""
    global current_results
    
    if not selection or not current_results:
        return ""
    
    if "::" in selection:
        for r in current_results:
            if f"{r.source_type}::{r._internal_id}" == selection:
                return format_detail_as_markdown(r)

    # Legacy fallback for older display-only dropdown values.
    match = re.search(r"\d+", selection)
    if match:
        index = int(match.group())
        for r in current_results:
            if r.index == index:
                return format_detail_as_markdown(r)
    
    return "无法加载详情"


def get_system_status() -> str:
    """获取系统状态（简化版，不暴露内部信息）"""
    api_ok = engine.embedding_service.is_available()
    
    if api_ok:
        return "✅ 系统运行正常"
    else:
        return "⚠️ 系统维护中"


# ==================== 综合分析功能 (004-multi-literature-synthesis) ====================

def synthesize_answer(query: str, top_k: int = 5) -> tuple:
    """
    执行多文献综合分析（T050）
    
    Returns:
        (answer_html, stats_text)
    """
    preload_cache()
    
    if not query.strip():
        return "❌ 请输入您的研究问题", ""
    
    try:
        response = qa_engine.synthesize(
            query=query,
            top_k=int(top_k),
            min_samples=3,
            enable_trend=True,
            enable_extrapolation=True
        )
        
        # 综合分析主结果来自共享引擎中经过证据约束、数字校验和引用转换的
        # 生成回答；固定证据边界报告仅由引擎在生成文本为空时兜底。
        answer = response.answer
        answer_html = f"""### 🔬 综合分析结果

{answer.answer_text}

---
**分析模式**：多文献综合  
**数据来源**：{response.sample_count} 个样本，{response.unique_literature_count} 篇文献
"""
        
        # 性能统计
        total_time = response.total_time_ms
        if total_time < 1000:
            stats_text = f"⏱️ 响应时间: {total_time}ms"
        else:
            stats_text = f"⏱️ 响应时间: {total_time/1000:.1f}s"
        
        if total_time > UI_SYNTHESIS_TARGET_MS:
            stats_text += " ⚠️ (耗时较长)"
        
        return answer_html, stats_text
        
    except Exception as e:
        error_msg = str(e)
        if "InsufficientData" in error_msg or "样本数" in error_msg:
            user_error = "❌ 相关样本不足（需要至少 3 个样本进行综合分析）"
        else:
            print(f"综合分析失败：{e}")
            user_error = "❌ 综合分析暂时失败，请稍后重试。"
        return user_error, ""


def _evidence_status_markdown(report: dict, locale: str = "zh") -> str:
    return render_evidence_status(report, locale=locale)


def _formula_evidence_summary(response: Any, locale: str = "zh") -> str:
    """展示配方决策覆盖，避免把旧的四类覆盖误读为完整配方。"""
    report = getattr(response, "evidence_sufficiency", {}) or {}
    if hasattr(report, "to_dict"):
        report = report.to_dict()
    decision = report.get("formula_decision_coverage", {}) if isinstance(report, dict) else {}
    validation = getattr(response, "post_generation_validation", {}) or {}
    if not validation:
        validation = getattr(getattr(response, "answer", None), "post_generation_validation", {}) or {}
    state = str(validation.get("formula_output_state") or "evidence_guidance")
    state_label = {
        "complete": "完整证据回答",
        "partially_repaired": "已移除未支持声明，其余内容已保留",
        "evidence_guidance": "证据有限，仅提供验证候选",
        "no_evidence": "证据有限，仅提供验证候选",
    }.get(state, "证据有限，仅提供验证候选")
    target_count = sum(bool(decision.get(key)) for key in ("wet_grip", "rolling_resistance"))
    direct_sources = int(validation.get("direct_ssbr_source_count", 0) or 0)
    range_status = str(validation.get("range_derivation_status") or "unavailable")
    range_label = {
        "range": "已有文献观察范围",
        "anchor": "仅有来源锚点",
        "unavailable": "暂无合格参数范围",
    }.get(range_status, "暂无合格参数范围")
    missing_labels = {
        "primary_route": "连贯的 SSBR 路线",
        "filler_coupling": "填料/偶联体系",
        "wet_grip": "合格湿抓证据",
        "rolling_resistance": "合格滚阻证据",
        "parameter_values": "合格配方数值",
        "process_conditions": "匹配的工艺/测试条件",
    }
    missing = list(validation.get("missing_decision_fields") or decision.get("missing") or [])
    boundary = (
        "、".join(missing_labels.get(value, str(value).replace("_", " ")) for value in missing[:3])
        if missing
        else "需保留来源材料、工艺与测试边界"
    )
    return (
        f"> **{state_label}** · 目标覆盖：{target_count}/2 · 直接 SSBR 来源：{direct_sources} · "
        f"参数：{range_label}。\n> **主要证据边界：** {boundary}。"
    )


def compare_schemes(scheme_a: str, scheme_b: str) -> tuple:
    """
    对比分析两种官能化方案（T051）
    
    Returns:
        (comparison_html, table_html)
    """
    preload_cache()
    
    if not scheme_a.strip() or not scheme_b.strip():
        return "❌ 请输入两种待对比的方案", ""
    
    try:
        response = qa_engine.compare(
            scheme_names=[scheme_a.strip(), scheme_b.strip()],
            comparison_description=f"对比 {scheme_a} 和 {scheme_b} 的区别"
        )
        
        # The backend returns validated analysis plus the deterministic matrix.
        validated_text = response.answer.answer_text
        comparison_html = f"""### 📊 对比分析

{validated_text}
"""
        table_html = (
            f"**分析范围：** {response.sample_count} 个来源样本\n\n"
            "> **判读说明：** “方案有检索证据”只表示来源覆盖，不等于指标可直接比较。"
            "最终判断以各指标的材料体系、单位、测试条件和结论置信度为准。"
        )
        
        return comparison_html, table_html
        
    except Exception as e:
        print(f"对比分析失败：{e}")
        return "❌ 对比分析暂时失败，请稍后重试。", ""


def design_formula(target_desc: str, prop_tensile: str, prop_wet: str, prop_rr: str) -> tuple:
    """
    配方设计建议（T052）
    
    Returns:
        (formula_html, details_html)
    """
    preload_cache()
    
    if not target_desc.strip():
        return "❌ 请描述您的目标性能需求", ""
    
    # 构建目标属性
    target_props = {}
    if prop_tensile.strip():
        target_props["拉伸强度"] = prop_tensile.strip()
    if prop_wet.strip():
        target_props["湿地抓地力"] = prop_wet.strip()
    if prop_rr.strip():
        target_props["滚动阻力"] = prop_rr.strip()
    
    try:
        response = qa_engine.design_formula(
            target_description=target_desc,
            target_properties=target_props,
            top_k=8,
            min_samples=2
        )
        
        # 配方正文使用已通过数字与引用校验的分析；校验失败时由后端返回证据约束候选报告。
        formula_html = f"""### 🧪 配方设计建议

{response.answer.answer_text}
"""
        details_html = _formula_evidence_summary(response)
        
        return formula_html, details_html
        
    except Exception as e:
        error_msg = str(e)
        if "InsufficientData" in error_msg:
            user_error = "❌ 相关样本不足（需要至少 2 个样本进行配方设计）"
        elif "ConflictingTargets" in error_msg:
            user_error = "❌ 目标性能存在冲突，请调整目标"
        else:
            print(f"配方设计失败：{e}")
            user_error = "❌ 配方设计暂时失败，请稍后重试。"
        return user_error, ""


# ==================== 示例查询 ====================

EXAMPLE_QUERIES = [
    ["改善白炭黑分散性"],
    ["降低轮胎滚动阻力"],
    ["提高湿地抓地力"],
    ["同时提高抓地力和降低滚阻"],
    ["改善填料-橡胶界面结合"],
    ["优化低温性能"],
    ["提高拉伸强度"]
]


# ==================== 构建界面 ====================

# 简约学术风格主题
ACADEMIC_THEME = gr.themes.Base(
    primary_hue=gr.themes.colors.emerald,
    secondary_hue=gr.themes.colors.slate,
    neutral_hue=gr.themes.colors.slate,
    font=gr.themes.GoogleFont("IBM Plex Sans"),
    font_mono=gr.themes.GoogleFont("IBM Plex Mono"),
).set(
    # 深色背景
    body_background_fill="#0f172a",
    body_background_fill_dark="#0f172a",
    background_fill_primary="#1e293b",
    background_fill_primary_dark="#1e293b",
    background_fill_secondary="#334155",
    background_fill_secondary_dark="#334155",
    # 文字颜色
    body_text_color="#e2e8f0",
    body_text_color_dark="#e2e8f0",
    body_text_color_subdued="#94a3b8",
    body_text_color_subdued_dark="#94a3b8",
    # 边框
    border_color_primary="#475569",
    border_color_primary_dark="#475569",
    block_border_width="1px",
    # 按钮
    button_primary_background_fill="#10b981",
    button_primary_background_fill_dark="#10b981",
    button_primary_background_fill_hover="#059669",
    button_primary_background_fill_hover_dark="#059669",
    button_primary_text_color="#ffffff",
    button_primary_text_color_dark="#ffffff",
    # 输入框
    input_background_fill="#1e293b",
    input_background_fill_dark="#1e293b",
    input_border_color="#475569",
    input_border_color_dark="#475569",
    input_border_color_focus="#10b981",
    input_border_color_focus_dark="#10b981",
    # 块元素
    block_background_fill="#1e293b",
    block_background_fill_dark="#1e293b",
    block_label_background_fill="#334155",
    block_label_background_fill_dark="#334155",
    block_label_text_color="#e2e8f0",
    block_label_text_color_dark="#e2e8f0",
    block_title_text_color="#e2e8f0",
    block_title_text_color_dark="#e2e8f0",
)

# 学术简约风格 CSS
ACADEMIC_CSS = """
/* 学术简约风格 */
.main-header {
    position: relative;
    text-align: center;
    padding: 32px 24px;
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 8px;
    margin-bottom: 24px;
}
.main-header h1 {
    color: #f1f5f9 !important;
    font-weight: 600;
    font-size: 1.75rem;
    margin: 0 0 8px 0;
    letter-spacing: -0.02em;
}
.main-header p {
    color: #94a3b8 !important;
    font-size: 0.95rem;
    margin: 0;
}
.main-header .accent {
    color: #10b981;
}
.database-entry {
    position: absolute;
    top: 18px;
    right: 18px;
    color: #d1fae5 !important;
    border: 1px solid #10b981;
    border-radius: 6px;
    padding: 7px 11px;
    text-decoration: none !important;
    font-size: 0.85rem;
}
.database-entry:hover {
    background: #064e3b;
}
/* 卡片样式 */
.result-card, .detail-card {
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 18px 20px;
    background: #172033;
    line-height: 1.72;
    overflow-x: auto;
}
.result-card {
    min-height: 112px;
}
.detail-card {
    max-height: 68vh;
    overflow: auto;
}
.qa-workbench, .analysis-workbench, .detail-layout {
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 18px;
}
.control-pane,
.result-pane,
.analysis-result-pane,
.detail-picker,
.detail-view {
    width: 100% !important;
    min-width: 0 !important;
    max-width: none !important;
    flex: 1 1 auto !important;
}
.analysis-workbench .control-pane {
    padding-bottom: 2px;
    border-bottom: 1px solid #334155;
}
.detail-picker {
    margin-bottom: 2px;
}
.detail-picker input {
    text-overflow: clip !important;
}
.detail-section-title {
    margin-top: 18px;
}
.detail-section-title h3 {
    margin-bottom: 8px !important;
}
.query-section {
    background: #1e293b;
    padding: 20px;
    border-radius: 8px;
    border: 1px solid #334155;
}
/* Markdown 样式优化 */
.prose h3, .prose h4 {
    color: #f1f5f9 !important;
}
.prose p, .prose li {
    color: #cbd5e1 !important;
}
.prose strong {
    color: #10b981 !important;
}
.prose code {
    background: #334155 !important;
    color: #10b981 !important;
    padding: 2px 6px;
    border-radius: 4px;
}
/* 表格样式 */
.prose table {
    border-collapse: collapse;
    width: 100%;
    min-width: 620px;
}
.prose th {
    background: #334155 !important;
    color: #f1f5f9 !important;
    padding: 10px 12px;
    text-align: left;
    font-weight: 500;
    border-bottom: 2px solid #10b981;
}
.prose td {
    padding: 10px 12px;
    border-bottom: 1px solid #475569;
    color: #cbd5e1 !important;
}
.prose tr:hover td {
    background: #334155;
}
#comparison-output {
    line-height: 1.72;
}
#comparison-output h4 {
    margin-top: 18px !important;
    padding-bottom: 8px;
    border-bottom: 1px solid #334155;
}
#comparison-output h5 {
    margin-top: 22px !important;
    padding: 8px 12px;
    border-left: 3px solid #10b981;
    background: rgba(51, 65, 85, 0.42);
    border-radius: 0 6px 6px 0;
}
#comparison-output blockquote {
    margin: 10px 0 18px;
    padding: 10px 14px;
    border-left: 3px solid #38bdf8;
    background: rgba(14, 165, 233, 0.08);
    color: #dbeafe;
}
#comparison-output hr {
    border-color: #334155;
    margin: 22px 0 16px;
}
/* 状态指示 */
.status-indicator {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.85rem;
    color: #10b981;
}
.status-dot {
    width: 8px;
    height: 8px;
    background: #10b981;
    border-radius: 50%;
}
/* 示例按钮 */
.examples-table button {
    background: #334155 !important;
    border: 1px solid #475569 !important;
    color: #e2e8f0 !important;
}
.examples-table button:hover {
    background: #475569 !important;
    border-color: #10b981 !important;
}
/* 推荐卡片样式 (FR-014b) */
.recommendation-card {
    background: linear-gradient(135deg, #065f46 0%, #047857 100%);
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 20px;
    border: 2px solid #10b981;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
}
.recommendation-card h3 {
    color: #ecfdf5 !important;
    margin: 0 0 16px 0;
    font-size: 1.25rem;
}
.recommendation-card table {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 8px;
}
.recommendation-card th {
    background: rgba(255, 255, 255, 0.15) !important;
    color: #ecfdf5 !important;
}
.recommendation-card td {
    color: #d1fae5 !important;
}
.recommendation-card blockquote {
    background: rgba(255, 255, 255, 0.1);
    border-left: 3px solid #34d399;
    padding: 8px 12px;
    margin: 12px 0;
    border-radius: 0 8px 8px 0;
}
footer {
    display: none !important;
}
@media (max-width: 900px) {
    .result-card,
    .detail-card {
        padding: 16px;
    }
}
""" + SHARED_CSS


FORMULA_TAB_HEAD = """
<style>
@media (max-width: 700px) {
    body.formula-design-active .gradio-container,
    body.formula-design-active .main {
        width: 100vw !important;
        max-width: 100vw !important;
        min-width: 0 !important;
        overflow-x: hidden !important;
    }
    body.formula-design-active .wrap,
    body.formula-design-active main.contain,
    body.formula-design-active .tabs,
    body.formula-design-active .tab-wrapper,
    body.formula-design-active .tab-container,
    body.formula-design-active .formula-design-tab,
    body.formula-design-active .formula-design-tab .row,
    body.formula-design-active .formula-design-tab .column,
    body.formula-design-active .formula-design-tab .form,
    body.formula-design-active .formula-design-tab .block,
    body.formula-design-active .formula-design-tab .prose {
        width: 100% !important;
        max-width: 100% !important;
        min-width: 0 !important;
    }
    body.formula-design-active .formula-design-tab .prose {
        overflow-x: auto !important;
        overflow-wrap: anywhere;
    }
    body.formula-design-active .formula-design-tab table {
        min-width: 600px;
    }
}
</style>
"""


FORMULA_TAB_JS = """
(() => {
    const syncFormulaWidth = () => {
        const button = document.querySelector('button[data-tab-id="formula_tab"]');
        document.body.classList.toggle(
            "formula-design-active",
            Boolean(button && button.getAttribute("aria-selected") === "true")
        );
    };
    if (!window.__ssbrFormulaTabSyncBound) {
        document.addEventListener("click", (event) => {
            if (event.target.closest('button[data-tab-id]')) {
                setTimeout(syncFormulaWidth, 0);
            }
        });
        window.__ssbrFormulaTabSyncBound = true;
    }
    setTimeout(syncFormulaWidth, 0);
})()
"""


def create_demo():
    """创建 Gradio 演示界面"""
    
    with gr.Blocks(title="SSBR 官能化方案推荐系统") as demo:
        
        # 标题区域 - 简约学术风格
        database_link = "" if env_bool("SSBR_UNIFIED_CHILD", False) else '<a class="database-entry" href="/database" target="_self">数据库</a>'
        gr.HTML(f"""
        <div class="main-header">
            {database_link}
            <h1>SSBR 官能化方案智能推荐系统</h1>
            <p>基于 RAG 语义检索与多文献综合分析的绿色轮胎材料推荐</p>
        </div>
        """)
        
        # 使用 Tab 组织功能模块
        with gr.Tabs():
            # ==================== Tab 1: 智能问答 ====================
            with gr.TabItem("🤖 智能问答", id="qa_tab"):
                with gr.Row(elem_classes="qa-workbench"):
                    # 左侧：查询面板
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        gr.Markdown("### 描述您的研究需求")
                        
                        with gr.Group(elem_classes="query-section"):
                            query_input = gr.Textbox(
                                label="",
                                placeholder="例如：改善白炭黑分散性、降低滚动阻力、提高湿地抓地力...",
                                lines=2,
                                show_label=False
                            )
                            
                            with gr.Row():
                                top_k_slider = gr.Slider(
                                    minimum=1,
                                    maximum=10,
                                    value=3,
                                    step=1,
                                    label="返回方案数"
                                )
                            
                            with gr.Row():
                                qa_btn = gr.Button("🤖 检索并生成回答", variant="primary", size="lg", elem_id="qa-answer")
                                search_btn = gr.Button("🔍 仅检索推荐", variant="secondary", size="lg", elem_id="qa-search-only")
                        
                        gr.Markdown("### 示例查询")
                        gr.Examples(
                            examples=EXAMPLE_QUERIES,
                            inputs=query_input,
                            label="",
                            examples_per_page=7
                        )
                        
                        # 系统状态和性能统计
                        with gr.Row():
                            status_text = gr.Markdown(get_system_status())
                        stats_output = gr.Markdown("", elem_id="stats-output")
                    
                    # 右侧：结果展示
                    with gr.Column(scale=3, elem_classes="result-pane"):
                        # AI 回答区域
                        gr.Markdown("### 📝 AI 回答")
                        answer_output = gr.Markdown(
                            value="*输入研究需求后点击「检索并生成回答」获取 AI 分析*",
                            elem_classes="result-card"
                        )
                        answer_download = gr.DownloadButton("⬇️ 导出回答报告", variant="secondary")
                        
                        # 推荐列表区域
                        gr.Markdown("### 📋 推荐方案")
                        result_output = gr.Markdown(
                            value="*输入研究需求后点击「仅检索推荐」查看推荐结果*",
                            elem_classes="result-card"
                        )
                
                # 详情区域
                gr.Markdown("---", elem_classes="detail-section-title")
                gr.Markdown("### 方案详情", elem_classes="detail-section-title")
                
                with gr.Row(elem_classes="detail-layout"):
                    with gr.Column(scale=1, elem_classes="detail-picker"):
                        sample_dropdown = gr.Dropdown(
                            label="选择方案",
                            choices=[],
                            interactive=True
                        )
                    with gr.Column(scale=3, elem_classes="detail-view"):
                        detail_output = gr.Markdown(
                            value="*从下拉列表选择方案查看详细信息*",
                            elem_classes="detail-card"
                        )
            
            # ==================== Tab 2: 多文献综合分析 ====================
            with gr.TabItem("🔬 综合分析", id="synthesis_tab"):
                gr.Markdown("""### 多文献综合分析
                
综合多篇文献的数据和结论，生成整合性的回答。适合需要全面了解某一课题的研究问题。
                """)
                
                with gr.Row(elem_classes="analysis-workbench"):
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        synthesis_query = gr.Textbox(
                            label="综合分析问题",
                            placeholder="例如：如何同时改善白炭黑分散性和湿地抓地力？",
                            lines=2
                        )
                        
                        synthesis_top_k = gr.Slider(
                            minimum=3, maximum=10, value=5, step=1,
                            label="参考样本数"
                        )
                        
                        synthesis_btn = gr.Button("🔬 开始综合分析", variant="primary", size="lg", elem_id="synthesis")
                        
                        synthesis_stats = gr.Markdown("", elem_id="synthesis-stats")
                    
                    with gr.Column(scale=3, elem_classes="analysis-result-pane"):
                        synthesis_output = gr.Markdown(
                            value="*输入问题后点击「开始综合分析」，系统将综合多篇文献进行分析*",
                            elem_classes="result-card"
                        )
                        synthesis_download = gr.DownloadButton("⬇️ 导出综合分析报告", variant="secondary")
            
            # ==================== Tab 3: 对比分析 ====================
            with gr.TabItem("📊 对比分析", id="comparison_tab"):
                gr.Markdown("""### 官能化方案对比
                
对比不同官能化方案在力学性能、热学性能、动态性能等维度的差异。
                """)
                
                with gr.Row(elem_classes="analysis-workbench"):
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        gr.Markdown("**待对比方案**")
                        scheme_a = gr.Textbox(
                            label="方案 A",
                            placeholder="例如：羟基官能化",
                            lines=1
                        )
                        scheme_b = gr.Textbox(
                            label="方案 B",
                            placeholder="例如：环氧官能化",
                            lines=1
                        )
                        
                        compare_btn = gr.Button("📊 生成对比分析", variant="primary", size="lg", elem_id="comparison")
                    
                    with gr.Column(scale=3, elem_classes="analysis-result-pane"):
                        comparison_output = gr.Markdown(
                            value="*输入两种方案名称后点击「生成对比分析」*",
                            elem_classes="result-card",
                            elem_id="comparison-output",
                        )
                        
                        comparison_table = gr.Markdown(
                            value="",
                            elem_classes="result-card"
                        )
                        comparison_download = gr.DownloadButton("⬇️ 导出对比报告", variant="secondary")
            
            # ==================== Tab 4: 配方设计 ====================
            with gr.TabItem("🧪 配方设计", id="formula_tab", elem_classes="formula-design-tab"):
                gr.Markdown("""### 配方设计建议
                
根据目标性能需求，推荐合适的官能化参数（官能团类型、程度、填料体系）。
                """)
                
                with gr.Row(elem_classes="analysis-workbench"):
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        formula_target = gr.Textbox(
                            label="目标描述",
                            placeholder="例如：设计一个高湿地抓地力、低滚动阻力的配方",
                            lines=2
                        )
                        
                        gr.Markdown("**目标性能（可选）**")
                        with gr.Row():
                            prop_tensile = gr.Textbox(
                                label="拉伸强度",
                                placeholder="高 / >20 MPa",
                                lines=1
                            )
                            prop_wet = gr.Textbox(
                                label="湿地抓地力",
                                placeholder="高 / 优",
                                lines=1
                            )
                            prop_rr = gr.Textbox(
                                label="滚动阻力",
                                placeholder="低 / 优",
                                lines=1
                            )
                        
                        formula_btn = gr.Button("🧪 生成配方建议", variant="primary", size="lg", elem_id="formula")
                    
                    with gr.Column(scale=3, elem_classes="analysis-result-pane"):
                        formula_output = gr.Markdown(
                            value="*描述目标性能后点击「生成配方建议」*",
                            elem_classes="result-card"
                        )
                        
                        formula_details = gr.Markdown(
                            value="",
                            elem_classes="result-card"
                        )
                        formula_download = gr.DownloadButton("⬇️ 导出配方报告", variant="secondary")
        
        # 底部说明
        gr.Markdown("""
        ---
        ### 使用说明
        
        | 功能 | 适用场景 |
        |:----:|----------|
        | **智能问答** | 快速检索和回答单一问题，适合简单查询 |
        | **综合分析** | 综合多篇文献分析复杂课题，适合深度研究 |
        | **对比分析** | 对比不同官能化方案的优劣 |
        | **配方设计** | 根据性能目标推荐配方参数 |
        
        ---
        <p style="text-align: center; color: #64748b; font-size: 0.85rem;">
        SSBR 官能化知识库 · Multi-Literature Synthesis v1.0
        </p>
        """)
        
        # ==================== 事件绑定 ====================
        
        # Tab 1: 问答模式
        qa_btn.click(
            search_and_answer,
            inputs=[query_input, top_k_slider],
            outputs=[answer_output, result_output, sample_dropdown, stats_output],
            api_name="search_and_answer",
        )
        
        def search_only_wrapper(query, top_k):
            result, detail, dropdown, stats = search_samples(query, top_k)
            return "*使用「检索并生成回答」获取 AI 分析*", result, dropdown, stats
        
        search_btn.click(
            search_only_wrapper,
            inputs=[query_input, top_k_slider],
            outputs=[answer_output, result_output, sample_dropdown, stats_output],
            api_name="search_only",
        )
        
        query_input.submit(
            search_and_answer,
            inputs=[query_input, top_k_slider],
            outputs=[answer_output, result_output, sample_dropdown, stats_output],
            api_name="search_and_answer_submit",
        )
        
        sample_dropdown.change(
            get_sample_detail,
            inputs=sample_dropdown,
            outputs=detail_output,
            api_name="show_detail",
        )
        
        # Tab 2: 综合分析
        synthesis_btn.click(
            synthesize_answer,
            inputs=[synthesis_query, synthesis_top_k],
            outputs=[synthesis_output, synthesis_stats],
            api_name="synthesize_answer",
        )
        
        synthesis_query.submit(
            synthesize_answer,
            inputs=[synthesis_query, synthesis_top_k],
            outputs=[synthesis_output, synthesis_stats],
            api_name="synthesize_answer_submit",
        )
        
        # Tab 3: 对比分析
        compare_btn.click(
            compare_schemes,
            inputs=[scheme_a, scheme_b],
            outputs=[comparison_output, comparison_table],
            api_name="compare_schemes",
        )
        
        # Tab 4: 配方设计
        formula_btn.click(
            design_formula,
            inputs=[formula_target, prop_tensile, prop_wet, prop_rr],
            outputs=[formula_output, formula_details],
            api_name="design_formula",
        )

        answer_download.click(
            lambda content: export_user_report(content, "zh", "qa"),
            inputs=answer_output,
            outputs=answer_download,
        )
        synthesis_download.click(
            lambda content: export_user_report(content, "zh", "synthesis"),
            inputs=synthesis_output,
            outputs=synthesis_download,
        )
        comparison_download.click(
            lambda summary, details: export_user_report(
                f"{summary}\n\n{details}", "zh", "comparison"
            ),
            inputs=[comparison_output, comparison_table],
            outputs=comparison_download,
        )
        formula_download.click(
            lambda summary, details: export_user_report(
                f"{summary}\n\n{details}", "zh", "formula"
            ),
            inputs=[formula_output, formula_details],
            outputs=formula_download,
        )
    
    return demo


# ==================== 启动 ====================

if __name__ == "__main__":
    print("=" * 60)
    print("SSBR 官能化方案智能推荐系统")
    print("RAG QA Enhancement v1.0")
    print("=" * 60)
    print()
    
    # 启动时预加载向量缓存
    print("正在检查向量缓存预加载配置...")
    preload_cache()
    preload_document_semantic_async()
    print()
    
    # 显示缓存统计
    stats = engine.get_cache_stats()
    total_documents, source_summary = summarize_cache_stats(stats)
    suffix = f"（{source_summary}）" if source_summary else ""
    print(f"缓存状态: {total_documents} 个文档已索引{suffix}")
    
    # 预热 QA 引擎轻量组件；重排模型由 RAG_UI_PRELOAD_RERANKER 单独控制。
    print()
    print("正在预热 QA 引擎轻量组件...")
    try:
        start = time.time()
        _ = qa_engine.search_engine
        print(f"  ✅ 搜索引擎: {int((time.time() - start) * 1000)}ms")
        start = time.time()
        _ = qa_engine.quality_scorer
        print(f"  ✅ 质量评估: {int((time.time() - start) * 1000)}ms")
        preload_reranker()
        print("QA 引擎预热完成!")
    except Exception as e:
        print(f"  ⚠️ QA 引擎轻量预热失败: {e}")
    print()
    
    server_port = int(os.environ.get("GRADIO_SERVER_PORT", "7861"))
    enable_database_page = env_bool("SSBR_ENABLE_DATABASE_PAGE", True)
    if enable_database_page:
        from fastapi import FastAPI
        from fastapi.responses import RedirectResponse
        import uvicorn
        from demo.database_app import (
            DATABASE_CSS,
            DATABASE_I18N,
            DATABASE_I18N_HEAD,
            DATABASE_THEME,
            create_database_demo,
        )
        from scripts.ingestion_api import router as ingestion_api_router

        fastapi_app = FastAPI(title="SSBR Web UI")
        fastapi_app.include_router(ingestion_api_router)

        @fastapi_app.get("/")
        def _redirect_to_main_app():
            return RedirectResponse(url="/app")

        database_demo = create_database_demo().queue()
        main_demo = create_demo().queue()
        fastapi_app = gr.mount_gradio_app(
            fastapi_app,
            database_demo,
            path="/database",
            theme=DATABASE_THEME,
            css=DATABASE_CSS,
            head=DATABASE_I18N_HEAD,
            i18n=DATABASE_I18N,
            footer_links=[],
            show_error=True,
        )
        fastapi_app = gr.mount_gradio_app(
            fastapi_app,
            main_demo,
            path="/app",
            theme=ACADEMIC_THEME,
            css=ACADEMIC_CSS,
            js=FORMULA_TAB_JS,
            head=FORMULA_TAB_HEAD,
            footer_links=[],
            show_error=True,
        )
        print(f"访问地址: http://localhost:{server_port}")
        print(f"数据库: http://localhost:{server_port}/database")
        uvicorn.run(
            fastapi_app,
            host="0.0.0.0",
            port=server_port,
        )
    else:
        demo = create_demo()
        demo.queue().launch(
            server_name="0.0.0.0",
            server_port=server_port,
            share=False,  # 设为 True 可生成公网分享链接
            show_error=True,
            theme=ACADEMIC_THEME,
            css=ACADEMIC_CSS,
            js=FORMULA_TAB_JS,
            head=FORMULA_TAB_HEAD,
        )
