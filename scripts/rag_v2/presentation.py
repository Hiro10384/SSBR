"""User-visible evidence terminology, references, and text safety.

Internal retrieval identifiers remain available to validators and diagnostics, but every
normal UI renderer must pass through this module before returning content to users.
"""

from __future__ import annotations

import html
import logging
import re
import tempfile
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence

try:
    from ..canonical_library import resolve_localized_document_title
except ImportError:  # Support imports when scripts/ is placed directly on sys.path.
    from canonical_library import resolve_localized_document_title

LOGGER = logging.getLogger(__name__)

_INTERNAL_TOKEN_RE = re.compile(
    r"(?i)(?:\bEXT-[A-Z0-9][A-Z0-9_-]*\b|\bev-[0-9a-f][0-9a-f_-]*\b|"
    r"(?<![A-Z0-9-])SSBR-[A-Z0-9][A-Z0-9_-]*\b|"
    r"\bTHESIS-(?!\d{3}\b)[A-Z0-9][A-Z0-9_-]*\b)"
)
_INTERNAL_FIELD_RE = re.compile(
    r"(?i)\b(?:chunk_id|vector_id|embedding_id|document_id|evidence_id|"
    r"qualified_id|database_id|record_id|retrieval_chunk_id|sample_id|"
    r"sample\s+id|source\s+path|summary\s+path|file\s+path)\b"
)
_INTERNAL_DICT_RE = re.compile(
    r"\{[^{}]*(?:chunk_id|vector_id|embedding_id|document_id|evidence_id|"
    r"qualified_id|database_id|record_id)[^{}]*\}",
    re.IGNORECASE,
)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_WHITESPACE_RE = re.compile(r"[ \t]+")
_PAGE_NUMBER_RE = re.compile(r"(?i)(?:page|p\.?|pdf\s*p\.?|第)?\s*(\d+)\s*(?:页)?")
_IDENTIFIER_SHAPE_RE = re.compile(r"^[a-z][a-z0-9_.:-]*$")


_TERM_MAPS: Dict[str, Dict[str, Dict[str, str]]] = {
    "metric": {
        "payne_effect": {"zh": "Payne效应", "en": "Payne effect"},
        "payne effect": {"zh": "Payne效应", "en": "Payne effect"},
        "filler": {"zh": "填料相关证据", "en": "Filler evidence"},
        "filler_network": {"zh": "填料网络结构", "en": "Filler network"},
        "coupling_agent": {"zh": "偶联剂作用", "en": "Coupling-agent effect"},
        "glass_transition_temperature": {
            "zh": "玻璃化转变温度（Tg）",
            "en": "Glass transition temperature (Tg)",
        },
        "tg": {"zh": "玻璃化转变温度（Tg）", "en": "Glass transition temperature (Tg)"},
        "wet_grip": {"zh": "湿地抓地性能", "en": "Wet-grip performance"},
        "wetland_traction": {"zh": "湿地抓地性能", "en": "Wet-grip performance"},
        "rolling_resistance": {"zh": "滚动阻力", "en": "Rolling resistance"},
        "tensile_strength": {"zh": "拉伸强度", "en": "Tensile strength"},
        "elongation": {"zh": "断裂伸长率", "en": "Elongation at break"},
        "elongation_at_break": {"zh": "断裂伸长率", "en": "Elongation at break"},
        "tan_delta_0c": {"zh": "0℃损耗因子（tan δ）", "en": "Loss factor (tan δ) at 0°C"},
        "tan_delta_60c": {"zh": "60℃损耗因子（tan δ）", "en": "Loss factor (tan δ) at 60°C"},
        "functionalization_degree": {"zh": "官能化程度", "en": "Functionalization degree"},
        "styrene_content": {"zh": "苯乙烯含量", "en": "Styrene content"},
        "structure_modification": {"zh": "结构改性", "en": "Structure modification"},
        "filler_coupling": {"zh": "填料与偶联", "en": "Filler and coupling"},
        "performance_metrics": {"zh": "性能指标", "en": "Performance metrics"},
        "mechanism": {"zh": "机理与工艺", "en": "Mechanism and process"},
        "qualitative_evidence": {"zh": "定性证据", "en": "Qualitative evidence"},
    },
    "entity": {
        "functionalization:hydroxyl": {"zh": "羟基官能化", "en": "Hydroxyl functionalization"},
        "functionalization:epoxy": {"zh": "环氧官能化", "en": "Epoxy functionalization"},
        "functionalization:amino": {"zh": "氨基官能化", "en": "Amino functionalization"},
        "functionalization:carboxyl": {"zh": "羧基官能化", "en": "Carboxyl functionalization"},
        "coupling:tespt": {
            "zh": "TESPT硅烷偶联",
            "en": "TESPT silane coupling",
        },
        "coupling:silane": {"zh": "硅烷偶联", "en": "Silane coupling"},
        "filler:in_situ_silica": {
            "zh": "原位白炭黑分散",
            "en": "In-situ silica dispersion",
        },
    },
    "status": {
        "no_relevant_literature": {"zh": "未检索到相关文献", "en": "No relevant literature found"},
        "no_metric_data": {
            "zh": "检索到相关文献，但无该指标数据",
            "en": "Relevant literature found, but this metric was not reported",
        },
        "qualitative_trend": {"zh": "仅有定性趋势", "en": "Qualitative trend only"},
        "analogous_system": {"zh": "仅有相近体系数据", "en": "Analogous-system evidence only"},
        "single_side_data": {"zh": "仅有单方案数据", "en": "Single-scheme data only"},
        "incomparable_conditions": {
            "zh": "测试条件不一致，无法直接比较",
            "en": "Test conditions differ; direct comparison is not valid",
        },
        "conflicting_data": {"zh": "数据存在冲突", "en": "Conflicting evidence"},
        "incomplete_metadata": {"zh": "元数据不完整", "en": "Incomplete metadata"},
        "insufficient_for_conclusion": {
            "zh": "当前证据不足以形成确定性结论",
            "en": "Current evidence is insufficient for a definitive conclusion",
        },
        "candidate_recommendation": {
            "zh": "可形成候选推荐，但仍需实验验证",
            "en": "Candidate recommendation; experimental validation required",
        },
        "direct_experimental_support": {
            "zh": "具有直接实验支持",
            "en": "Direct experimental support",
        },
        "insufficient": {"zh": "证据不足", "en": "Insufficient evidence"},
        "partial": {"zh": "部分证据支持", "en": "Partially supported"},
        "sufficient": {"zh": "证据充分", "en": "Sufficient evidence"},
        "conflict": {"zh": "证据冲突", "en": "Conflicting evidence"},
    },
    "mode": {
        "evidence_comparison": {"zh": "完整证据对比", "en": "Full evidence comparison"},
        "comparison_with_warnings": {
            "zh": "含局部冲突的证据对比",
            "en": "Comparison with scoped conflicts",
        },
        "one_sided_comparison": {"zh": "单侧证据对比", "en": "One-sided evidence comparison"},
        "comparison_guidance": {"zh": "对比研究指引", "en": "Comparison research guidance"},
        "evidence_formula": {"zh": "完整证据配方", "en": "Full evidence formulation"},
        "qualitative_formula": {"zh": "定性候选配方", "en": "Qualitative candidate formulation"},
        "formula_evidence_guidance": {
            "zh": "配方证据指引",
            "en": "Formulation evidence guidance",
        },
        "no_evidence": {"zh": "未检索到合格证据", "en": "No qualified evidence found"},
        "strict": {"zh": "严格证据模式", "en": "Strict evidence mode"},
    },
    "confidence": {
        "high": {"zh": "高", "en": "High"},
        "medium": {"zh": "中", "en": "Medium"},
        "low": {"zh": "低", "en": "Low"},
    },
    "source_type": {
        "journal": {"zh": "期刊论文", "en": "Journal article"},
        "thesis": {"zh": "学位论文", "en": "Thesis"},
        "patent": {"zh": "专利", "en": "Patent"},
    },
}

_SAFE_FALLBACKS = {
    "metric": {"zh": "其他证据维度", "en": "Other evidence dimension"},
    "entity": {"zh": "其他改性或材料方案", "en": "Other modification or material scheme"},
    "status": {"zh": "其他证据状态", "en": "Other evidence status"},
    "mode": {"zh": "受证据约束的输出", "en": "Evidence-bounded output"},
    "confidence": {"zh": "待评估", "en": "Not yet assessed"},
    "source_type": {"zh": "知识库文献", "en": "Knowledge-base document"},
}


def _get(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, dict):
        return value.get(key, default)
    return getattr(value, key, default)


def _metadata(item: Any) -> Dict[str, Any]:
    value = _get(item, "metadata", {}) or {}
    return dict(value) if isinstance(value, dict) else {}


def _first_value(item: Any, metadata: Dict[str, Any], *keys: str) -> Any:
    for key in keys:
        value = _get(item, key, None)
        if value not in (None, "", [], ()):
            return value
        value = metadata.get(key)
        if value not in (None, "", [], ()):
            return value
    return None


def _join_value(value: Any) -> str:
    if isinstance(value, (list, tuple, set)):
        return ", ".join(str(part).strip() for part in value if str(part).strip())
    return str(value or "").strip()


def _locale(locale: str) -> str:
    return "zh" if str(locale).lower().startswith("zh") else "en"


def contains_internal_identifier(value: Any) -> bool:
    text = str(value or "")
    return bool(_INTERNAL_TOKEN_RE.search(text) or _INTERNAL_FIELD_RE.search(text))


def safe_user_text(value: Any, locale: str = "zh") -> str:
    """Clean a user-visible fragment without inventing replacement content."""

    text = html.unescape(_join_value(value))
    text = _HTML_TAG_RE.sub("", text)
    text = _INTERNAL_DICT_RE.sub("", text)
    text = re.sub(r"\[[^\]]*(?:EXT-|ev-|chunk_id|vector_id|embedding_id|document_id)[^\]]*\]", "", text, flags=re.IGNORECASE)
    text = _INTERNAL_TOKEN_RE.sub("", text)
    text = _INTERNAL_FIELD_RE.sub("", text)
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = text.replace("\\n", " ").replace("\\t", " ")
    text = _WHITESPACE_RE.sub(" ", text)
    text = re.sub(r"\s+([，。；：,.!?;:])", r"\1", text)
    text = re.sub(r"([（(])\s+", r"\1", text)
    text = re.sub(r"\s+([）)])", r"\1", text)
    text = re.sub(r"\[\s*\]|\(\s*\)|（\s*）", "", text)
    return text.strip(" ,，;；")


def safe_user_markdown(value: Any, locale: str = "zh") -> str:
    """Remove internal identifiers while preserving Markdown line structure."""

    language = _locale(locale)
    text = html.unescape(str(value or ""))
    text = _INTERNAL_DICT_RE.sub("", text)
    text = re.sub(
        r"\[[^\]]*(?:EXT-|ev-|SSBR-|THESIS-|chunk_id|vector_id|embedding_id|document_id)[^\]]*\]",
        "",
        text,
        flags=re.IGNORECASE,
    )
    text = _INTERNAL_TOKEN_RE.sub(
        lambda match: (
            "所引SSBR材料"
            if language == "zh" and match.group(0).upper().startswith("SSBR-")
            else "the cited SSBR material"
            if language == "en" and match.group(0).upper().startswith("SSBR-")
            else ""
        ),
        text,
    )
    lines = []
    for line in text.splitlines():
        generic_material = "所引SSBR材料" if language == "zh" else "the cited SSBR material"
        line = re.sub(
            rf"^(\s*#+\s*){re.escape(generic_material)}\s*",
            r"\1",
            line,
            flags=re.IGNORECASE,
        )
        if re.match(
            r"^\s*(?:[-*]\s*)?(?:sample(?:_|\s+)id|source(?:_|\s+)path|"
            r"summary(?:_|\s+)path|file(?:_|\s+)path|path)\s*[:：]",
            line,
            flags=re.IGNORECASE,
        ):
            continue
        line = _INTERNAL_FIELD_RE.sub("", line)
        line = localize_known_terms_in_text(line, language)
        line = re.sub(r"(?<!\*)\*{4}(?!\*)", "", line)
        line = re.sub(r"[ \t]+", " ", line).rstrip()
        lines.append(line)
    return "\n".join(lines).strip()


def _is_human_label(value: str) -> bool:
    if not value or "_" in value or ":" in value:
        return False
    if re.search(r"[\u4e00-\u9fffδΔ℃°%()/\- ]", value):
        return True
    return not bool(_IDENTIFIER_SHAPE_RE.fullmatch(value.lower()))


def localize_term(
    value: Any,
    locale: str = "zh",
    *,
    kind: str = "metric",
    context: Optional[str] = None,
) -> str:
    language = _locale(locale)
    raw = safe_user_text(value, locale=language)
    key = raw.strip().lower()

    if kind == "metric" and key == "time":
        context_key = str(context or "").lower()
        if any(token in context_key for token in ("cure", "curing", "vulcan", "硫化")):
            return "硫化时间" if language == "zh" else "Cure time"
        if any(token in context_key for token in ("mix", "混炼")):
            return "混炼时间" if language == "zh" else "Mixing time"
        return "测试时间" if language == "zh" else "Test time"

    mapping = _TERM_MAPS.get(kind, {})
    localized = mapping.get(key)
    if localized:
        return localized[language]

    # Preserve already-readable scientific labels, but never expose a backend key.
    if _is_human_label(raw) and not contains_internal_identifier(raw):
        return raw

    fallback = _SAFE_FALLBACKS.get(kind, _SAFE_FALLBACKS["metric"])[language]
    if raw:
        LOGGER.warning("Unmapped user-visible %s key suppressed: %s", kind, raw)
    return fallback



def localize_requirement(value: Any, locale: str = "zh") -> str:
    """Translate a sufficiency requirement without exposing its backend encoding."""

    language = _locale(locale)
    raw = str(value or "").strip()
    if not raw:
        return ""
    if raw.lower() in _TERM_MAPS.get("entity", {}):
        return localize_term(raw, language, kind="entity")
    if raw.lower() in _TERM_MAPS.get("metric", {}):
        return localize_term(raw, language, kind="metric")
    prefix, separator, payload = raw.partition(":")
    if separator and prefix in {"comparison_side", "supporting evidence for comparison object"}:
        return localize_term(payload, language, kind="entity")
    if separator and prefix in {"formula_category", "formula evidence category"}:
        return localize_term(payload, language, kind="metric")
    fixed = {
        "no_retrieved_evidence": {
            "zh": "未检索到相关文献",
            "en": "No relevant literature found",
        },
        "no_qualified_comparison_evidence": {
            "zh": "未检索到支持指定对比方案的合格证据",
            "en": "No qualified evidence supports the requested comparison schemes",
        },
        "no_qualified_formula_evidence": {
            "zh": "未检索到支持配方设计的合格证据",
            "en": "No qualified formulation evidence found",
        },
    }
    if raw in fixed:
        return fixed[raw][language]
    if separator:
        kind = "entity" if "side" in prefix or "entity" in prefix else "metric"
        return localize_term(payload, language, kind=kind)
    return (
        "其他待补充证据"
        if language == "zh"
        else "Other evidence requirement"
    )



def localize_known_terms_in_text(value: Any, locale: str = "zh") -> str:
    """Replace known backend enums embedded in prose with localized labels."""

    language = _locale(locale)
    text = safe_user_text(value, locale=language)
    replacements: List[tuple[str, str]] = []
    for kind in ("entity", "metric", "status", "mode"):
        for raw, labels in _TERM_MAPS.get(kind, {}).items():
            if "_" in raw or ":" in raw:
                replacements.append((raw, labels[language]))
    for raw, localized in sorted(replacements, key=lambda pair: len(pair[0]), reverse=True):
        text = re.sub(
            rf"(?<![A-Za-z0-9_]){re.escape(raw)}(?![A-Za-z0-9_])",
            localized,
            text,
            flags=re.IGNORECASE,
        )
    evidence_levels = {
        "zh": {
            "L1": "高（直接报告）",
            "L2": "中（经整理或换算）",
            "L3": "低（图表估读）",
        },
        "en": {
            "L1": "High (directly reported)",
            "L2": "Medium (curated or converted)",
            "L3": "Low (estimated from a figure)",
        },
    }[language]
    for raw, localized in evidence_levels.items():
        text = re.sub(
            rf"\b{raw}\s*(?:\(\s*0?\.\d+\s*\))?",
            localized,
            text,
            flags=re.IGNORECASE,
        )
    return text




def _clean_page(value: Any, locale: str) -> str:
    raw = safe_user_text(value, locale=locale)
    if not raw:
        return ""
    match = _PAGE_NUMBER_RE.search(raw)
    if match:
        return f"第{match.group(1)}页" if _locale(locale) == "zh" else f"p. {match.group(1)}"
    return (f"{raw}章节" if _locale(locale) == "zh" else raw)


def _usable_title(value: Any, locale: str) -> str:
    title = safe_user_text(value, locale=locale)
    if not title or contains_internal_identifier(title):
        return ""
    if re.fullmatch(
        r"(?i)(?:journal|thesis|patent)?[:_-]?[0-9a-f]{8,}", title
    ):
        return ""
    return title


def localized_evidence_title(item: Any, locale: str = "zh") -> str:
    """Return the canonical UI-language title for one evidence item."""

    language = _locale(locale)
    metadata = _metadata(item)
    raw_title = _first_value(item, metadata, "document_title", "paper_title", "title")
    source_type = _first_value(item, metadata, "source_type", "library")
    identifier = _first_value(
        item,
        metadata,
        "visible_id",
        "sample_id",
        "entity_id",
        "document_id",
    )
    summary_path = _first_value(
        item,
        metadata,
        "canonical_summary_path",
        "summary_path",
        "source_file",
        "source_locator",
    )
    title = resolve_localized_document_title(
        str(raw_title or ""),
        locale=language,
        source_type=str(source_type or ""),
        identifier=str(identifier or ""),
        summary_path=str(summary_path or "") or None,
    )
    return localize_known_terms_in_text(_usable_title(title, language), language)


def readable_reference(item: Any, locale: str = "zh") -> str:
    """Resolve an evidence item to a compact, readable literature reference."""

    language = _locale(locale)
    metadata = _metadata(item)
    title = localized_evidence_title(item, language)
    if not title:
        title = "题名暂缺的知识库文档" if language == "zh" else "Title unavailable (knowledge-base document)"

    author = safe_user_text(
        _first_value(item, metadata, "author", "authors", "creator"),
        locale=language,
    )
    year_raw = safe_user_text(_first_value(item, metadata, "year", "publication_year", "date"), locale=language)
    year_match = re.search(r"\b(?:19|20)\d{2}\b", year_raw)
    year = year_match.group(0) if year_match else ""
    source_type = str(_first_value(item, metadata, "source_type") or "").lower()
    source_label = localize_term(source_type, language, kind="source_type")
    venue = safe_user_text(
        _first_value(item, metadata, "journal", "journal_name", "institution", "school", "publisher", "venue"),
        locale=language,
    )
    page = _clean_page(_first_value(item, metadata, "page", "page_evidence", "evidence_page"), language)

    if language == "zh":
        parts = [f"《{title}》"]
        if author:
            parts.append(f"作者：{author}")
        source = source_label + (f"（{venue}）" if venue else "")
        parts.append(f"来源：{source}")
        if year:
            parts.append(f"年份：{year}")
        if page:
            parts.append(f"证据位置：{page}")
        return "；".join(parts)

    parts = [f'"{title}"']
    if author:
        parts.append(author)
    source = source_label + (f", {venue}" if venue else "")
    parts.append(source)
    if year:
        parts.append(year)
    if page:
        parts.append(page)
    return "; ".join(parts)


def _comparison_table_reference(item: Any, locale: str) -> str:
    """Return a locale-safe full citation for the bilingual comparison table."""

    language = _locale(locale)
    if language == "zh":
        return readable_reference(item, locale=language)
    metadata = _metadata(item)
    title = safe_user_text(metadata.get("title_en"), locale=language) or localized_evidence_title(
        item, language
    )
    if not title or re.search(r"[\u4e00-\u9fff]", title):
        title = "Chinese-language knowledge-base document (English title unavailable)"
    author = safe_user_text(
        _first_value(item, metadata, "author_en", "authors_en", "author", "authors", "creator"),
        locale=language,
    )
    if not author or re.search(r"[\u4e00-\u9fff]", author):
        author = "Author unavailable in English metadata"
    year_raw = safe_user_text(
        _first_value(item, metadata, "year", "publication_year", "date"),
        locale=language,
    )
    year_match = re.search(r"\b(?:19|20)\d{2}\b", year_raw)
    year = year_match.group(0) if year_match else ""
    source_type = str(_first_value(item, metadata, "source_type") or "").lower()
    source = localize_term(source_type, language, kind="source_type")
    venue = safe_user_text(
        _first_value(
            item,
            metadata,
            "journal_en",
            "institution_en",
            "venue_en",
            "journal",
            "journal_name",
            "institution",
            "venue",
        ),
        locale=language,
    )
    if venue and not re.search(r"[\u4e00-\u9fff]", venue):
        source = f"{source}, {venue}"
    page = _clean_page(
        _first_value(item, metadata, "page", "page_evidence", "evidence_page"),
        language,
    )
    parts = [f'"{title}"', author, source]
    if year:
        parts.append(year)
    if page:
        parts.append(page)
    return "; ".join(parts)


def _normalized_excerpt(item: Any) -> str:
    text = safe_user_text(_get(item, "evidence_text", ""), locale="en").lower()
    text = re.sub(r"\W+", " ", text)
    return " ".join(text.split())[:320]


def _document_identity(item: Any) -> str:
    metadata = _metadata(item)
    title = _usable_title(
        _first_value(item, metadata, "document_title", "paper_title", "title"),
        "en",
    )
    if title:
        return re.sub(r"\W+", "", title.lower())
    for key in ("document_id", "source_file", "qualified_id", "citation_key"):
        value = _first_value(item, metadata, key)
        if value:
            return str(value).strip().lower()
    return ""


def deduplicate_evidence(items: Iterable[Any]) -> List[Any]:
    """Deduplicate repeated chunks while preserving distinct pages or conclusions."""

    result: List[Any] = []
    seen = set()
    for item in items:
        metadata = _metadata(item)
        page = _clean_page(_first_value(item, metadata, "page", "page_evidence"), "en").lower()
        key = (_document_identity(item), page, _normalized_excerpt(item))
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


def _identifier_values(item: Any) -> List[str]:
    metadata = _metadata(item)
    values: List[str] = []
    for key in ("evidence_id", "qualified_id", "citation_key", "chunk_id", "document_id"):
        raw = _first_value(item, metadata, key)
        if raw:
            values.append(str(raw).strip())
    return list(dict.fromkeys(values))


def render_user_citations(
    text: Any,
    items: Sequence[Any],
    locale: str = "zh",
    *,
    deduplicate_references: bool = True,
    escape_markdown_table: bool = False,
) -> str:
    """Replace validation-time evidence IDs with readable citations."""

    language = _locale(locale)
    id_to_item: Dict[str, Any] = {}
    for item in deduplicate_evidence(items):
        for identifier in _identifier_values(item):
            id_to_item[identifier.lower()] = item

    seen_references = set()

    def replacement(match: re.Match[str]) -> str:
        body = match.group(1)
        identifiers = _INTERNAL_TOKEN_RE.findall(body)
        if not identifiers:
            return match.group(0)
        item = next(
            (id_to_item.get(identifier.lower()) for identifier in identifiers if identifier.lower() in id_to_item),
            None,
        )
        if item is None:
            return ""
        reference = (
            _comparison_table_reference(item, locale=language)
            if escape_markdown_table
            else readable_reference(item, locale=language)
        )
        if escape_markdown_table:
            reference = reference.replace("\r", " ").replace("\n", " ").replace("|", r"\|")
        if deduplicate_references and reference in seen_references:
            return ""
        seen_references.add(reference)
        if language == "zh":
            return f"（参考文献：{reference}）"
        return f" (Source: {reference})"

    rendered = re.sub(r"\[([^\]]+)\]", replacement, str(text or ""))
    if escape_markdown_table:
        # The general presentation sanitizer intentionally flattens inline
        # Markdown.  Protect only the comparison table's vetted formatting so
        # cell sections and escaped bibliography pipes survive sanitization.
        protected = {
            "ZXQCOMPARISONBOLDZXQ": "**",
            "ZXQCOMPARISONBREAKZXQ": "<br>",
            "ZXQCOMPARISONPIPEZXQ": r"\|",
        }
        rendered = (
            rendered.replace("**", "ZXQCOMPARISONBOLDZXQ")
            .replace("<br>", "ZXQCOMPARISONBREAKZXQ")
            .replace(r"\|", "ZXQCOMPARISONPIPEZXQ")
        )
        rendered = safe_user_markdown(rendered, locale=language)
        for token, markup in protected.items():
            rendered = rendered.replace(token, markup)
    else:
        rendered = safe_user_markdown(rendered, locale=language)
    return rendered



def _clamp_score(value: Any) -> float:
    try:
        score = float(value)
    except (TypeError, ValueError):
        return 0.0
    if score > 1.0 and score <= 100.0:
        score /= 100.0
    return max(0.0, min(1.0, score))


def _pool_items_for_profile(pool: Any) -> List[Any]:
    return list(_get(pool, "items", []) or [])


def _report_dict(report: Any) -> Dict[str, Any]:
    if isinstance(report, dict):
        return dict(report)
    if report is None:
        return {}
    return {
        "status": _get(report, "status", ""),
        "output_mode": _get(report, "output_mode", ""),
        "coverage": _get(report, "coverage", {}) or {},
        "scoped_conflicts": _get(report, "scoped_conflicts", []) or [],
    }


def _item_relevance(item: Any) -> float:
    breakdown = _get(item, "score_breakdown", {}) or {}
    if not isinstance(breakdown, dict):
        breakdown = {}
    metadata = _metadata(item)
    nested = metadata.get("score_breakdown") or {}
    if isinstance(nested, dict):
        breakdown = {**nested, **breakdown}
    for key in ("final_score", "ranking_score", "rerank_score", "similarity", "semantic_score"):
        if key in breakdown and breakdown[key] not in (None, ""):
            return _clamp_score(breakdown[key])
    for key in ("ranking_score", "similarity"):
        value = _get(item, key, None)
        if value not in (None, ""):
            return _clamp_score(value)
    return 0.0


def _top_mean(values: Iterable[float], limit: int = 5) -> float:
    ordered = sorted((_clamp_score(value) for value in values), reverse=True)[:limit]
    return sum(ordered) / len(ordered) if ordered else 0.0


def _score_level(score: float) -> str:
    if score >= 0.75:
        return "high"
    if score >= 0.50:
        return "medium"
    return "low"


def _component(score: float) -> Dict[str, Any]:
    bounded = _clamp_score(score)
    return {"score": round(bounded, 3), "level": _score_level(bounded)}


def build_confidence_profile(
    pool: Any,
    report: Any = None,
    ranked_results: Optional[Sequence[Any]] = None,
) -> Dict[str, Any]:
    """Build deterministic, separately explained evidence confidence indicators."""

    items = deduplicate_evidence(_pool_items_for_profile(pool))
    report_data = _report_dict(report)
    coverage_data = report_data.get("coverage") or {}

    relevance_values = [_item_relevance(item) for item in items]
    if ranked_results:
        ranked_values = [_item_relevance(item) for item in ranked_results]
        if any(ranked_values):
            relevance_values = ranked_values
    relevance = _top_mean(relevance_values)

    condition_scores: List[float] = []
    strength_scores: List[float] = []
    mechanism_items: List[Any] = []
    for item in items:
        metadata = _metadata(item)
        material = _first_value(item, metadata, "material_system", "polymer_type")
        condition = _first_value(item, metadata, "condition_signature", "condition", "test_condition")
        formulation = _first_value(item, metadata, "formulation_id", "sample_label_in_paper")
        page = _first_value(item, metadata, "page", "page_evidence")
        title = _first_value(item, metadata, "document_title", "paper_title", "title")
        condition_scores.append(
            (0.40 if material else 0.0)
            + (0.35 if condition else 0.0)
            + (0.15 if formulation else 0.0)
            + (0.10 if page else 0.0)
        )

        numeric = bool(_get(item, "numeric_evidence_eligible", False)) and bool(
            _get(item, "value", None) not in (None, "")
        )
        evidence_text = bool(safe_user_text(_get(item, "evidence_text", "")))
        strength = 0.70 if numeric else 0.35
        strength += 0.10 if evidence_text else 0.0
        strength += 0.10 if page else 0.0
        strength += 0.05 if material else 0.0
        strength += 0.05 if title else 0.0
        if numeric and condition:
            strength += 0.10
        strength_scores.append(min(1.0, strength))

        categories = list(_get(item, "evidence_categories", []) or [])
        if "mechanism" in categories:
            mechanism_items.append(item)

    condition_consistency = _top_mean(condition_scores)
    evidence_strength = _top_mean(strength_scores)

    if "ratio" in coverage_data:
        coverage = _clamp_score(coverage_data.get("ratio"))
    else:
        required = int(coverage_data.get("required_count", 0) or 0)
        covered = int(coverage_data.get("covered_count", 0) or 0)
        if required:
            coverage = covered / required
        elif report_data.get("status") == "sufficient" and items:
            coverage = 1.0
        elif report_data.get("status") == "partial" and items:
            coverage = 0.5
        else:
            coverage = min(1.0, len(items) / 2.0) if items else 0.0

    if len(mechanism_items) >= 3:
        mechanism_consistency = 0.85
    elif len(mechanism_items) == 2:
        mechanism_consistency = 0.72
    elif len(mechanism_items) == 1:
        mechanism_consistency = 0.55
    else:
        mechanism_consistency = 0.20 if items else 0.0

    raw_conclusion = (
        0.30 * relevance
        + 0.20 * condition_consistency
        + 0.25 * evidence_strength
        + 0.25 * coverage
    )
    conclusion = raw_conclusion
    caps: List[str] = []
    status = str(report_data.get("status") or "")
    mode = str(report_data.get("output_mode") or "")
    conflicts = list(report_data.get("scoped_conflicts") or [])

    if not items:
        conclusion = 0.0
        caps.append("no_evidence")
    if status == "insufficient":
        conclusion = min(conclusion, 0.29)
        caps.append("insufficient_evidence")
    if status == "conflict" or conflicts:
        conclusion = min(conclusion, 0.44)
        caps.append("evidence_conflict")
    if status == "partial":
        conclusion = min(conclusion, 0.69)
        caps.append("partial_coverage")
    if mode == "one_sided_comparison":
        conclusion = min(conclusion, 0.59)
        caps.append("one_sided_evidence")
    if relevance < 0.45 and items:
        low_relevance_cap = 0.59 if mechanism_consistency >= 0.75 and len(items) >= 2 else 0.49
        conclusion = min(conclusion, low_relevance_cap)
        caps.append("low_direct_relevance")
    if evidence_strength < 0.50 and items:
        conclusion = min(conclusion, 0.49)
        caps.append("weak_evidence")

    return {
        "literature_relevance": _component(relevance),
        "condition_consistency": _component(condition_consistency),
        "evidence_strength": _component(evidence_strength),
        "evidence_coverage": _component(coverage),
        "mechanism_consistency": _component(mechanism_consistency),
        "conclusion_confidence": _component(conclusion),
        "raw_conclusion_score": round(_clamp_score(raw_conclusion), 3),
        "caps_applied": list(dict.fromkeys(caps)),
        "calculation": {
            "literature_relevance_weight": 0.30,
            "condition_consistency_weight": 0.20,
            "evidence_strength_weight": 0.25,
            "evidence_coverage_weight": 0.25,
        },
    }



def evidence_grade(item: Any) -> str:
    """Assign A-D evidence grade using source strength and condition completeness."""

    metadata = _metadata(item)
    numeric = bool(_get(item, "numeric_evidence_eligible", False)) and bool(
        _get(item, "value", None) not in (None, "")
    )
    material = _first_value(item, metadata, "material_system", "polymer_type")
    condition = _first_value(item, metadata, "condition_signature", "condition", "test_condition")
    page = _first_value(item, metadata, "page", "page_evidence")
    control = _first_value(item, metadata, "control_group", "reference_group")
    evidence_text = safe_user_text(_get(item, "evidence_text", ""))

    if numeric and material and condition and page and control:
        return "A"
    if numeric and sum(bool(value) for value in (material, condition, page)) >= 2:
        return "B"
    if evidence_text and (material or page or _get(item, "evidence_categories", [])):
        return "C"
    return "D"



def render_confidence_profile(profile: Dict[str, Any], locale: str = "zh") -> str:
    """Render confidence dimensions with distinct names and concise meanings."""

    if not profile:
        return ""
    language = _locale(locale)
    labels = {
        "zh": {
            "heading": "### 证据与置信度说明",
            "conclusion_confidence": ("回答证据置信度", "综合相关度、条件一致性、证据强度与覆盖率"),
            "literature_relevance": ("文献直接相关度", "文献与当前问题和材料目标的语义匹配程度"),
            "condition_consistency": ("实验条件一致性", "材料体系、配方和测试条件的完整与一致程度"),
            "evidence_strength": ("证据强度", "直接定量实验、页码和适用条件的支持程度"),
            "evidence_coverage": ("证据覆盖率", "当前结论所需关键维度的覆盖程度"),
            "mechanism_consistency": ("机理一致性", "多条证据对作用机理方向的一致程度"),
        },
        "en": {
            "heading": "### Evidence and Confidence",
            "conclusion_confidence": ("Answer evidence confidence", "Combined relevance, condition consistency, evidence strength, and coverage"),
            "literature_relevance": ("Direct literature relevance", "Semantic fit to the question, material target, and requested outcome"),
            "condition_consistency": ("Experimental-condition consistency", "Completeness and alignment of material, formulation, and test conditions"),
            "evidence_strength": ("Evidence strength", "Support from direct quantitative experiments, pages, and applicability conditions"),
            "evidence_coverage": ("Evidence coverage", "Coverage of the key dimensions required by the conclusion"),
            "mechanism_consistency": ("Mechanism consistency", "Agreement among evidence items on the proposed mechanism"),
        },
    }[language]
    order = [
        "conclusion_confidence",
        "literature_relevance",
        "condition_consistency",
        "evidence_strength",
        "evidence_coverage",
        "mechanism_consistency",
    ]
    lines = [labels["heading"]]
    for key in order:
        data = profile.get(key) or {}
        level = localize_term(data.get("level", "low"), language, kind="confidence")
        title, explanation = labels[key]
        lines.append(f"- **{title}：** {level} — {explanation}" if language == "zh" else f"- **{title}:** {level} — {explanation}")
    return "\n".join(lines)


def relevance_level_label(score: Any, locale: str = "zh") -> str:
    value = _clamp_score(score)
    language = _locale(locale)
    if value >= 0.70:
        return "高相关" if language == "zh" else "Highly relevant"
    if value >= 0.50:
        return "中等相关" if language == "zh" else "Moderately relevant"
    return "低相关" if language == "zh" else "Low relevance"


def render_evidence_status(report: Any, locale: str = "zh") -> str:
    """Render sufficiency status without exposing backend enums or warning payloads."""

    data = _report_dict(report)
    if not data:
        return ""
    language = _locale(locale)
    coverage = data.get("coverage") or {}
    covered = int(coverage.get("covered_count", 0) or 0)
    required = int(coverage.get("required_count", 0) or 0)
    missing = list(coverage.get("missing") or [])
    warnings = list(_get(report, "warnings", []) or [])
    status = localize_term(data.get("status") or "insufficient", language, kind="status")
    mode = localize_term(data.get("output_mode") or "strict", language, kind="mode")

    if language == "zh":
        lines = ["### 证据状态", f"- **总体状态：** {status}", f"- **输出方式：** {mode}"]
        if required:
            lines.append(f"- **证据覆盖：** {covered}/{required}")
        if missing:
            lines.append(
                "- **待补充证据：** "
                + "、".join(localize_requirement(value, language) for value in missing)
            )
        if warnings:
            lines.append("- **局部警告：** 局部指标存在冲突；冲突部分不用于总体结论。")
        return "\n".join(lines)

    lines = ["### Evidence Status", f"- **Overall status:** {status}", f"- **Output mode:** {mode}"]
    if required:
        lines.append(f"- **Evidence coverage:** {covered}/{required}")
    if missing:
        lines.append(
            "- **Evidence still needed:** "
            + ", ".join(localize_requirement(value, language) for value in missing)
        )
    if warnings:
        lines.append(
            "- **Scoped warning:** Some metrics contain conflicts; conflicted evidence is excluded from the overall conclusion."
        )
    return "\n".join(lines)


_REPORT_TITLES = {
    "qa": {"zh": "SSBR 智能问答报告", "en": "SSBR Question-and-Answer Report"},
    "synthesis": {"zh": "SSBR 多文献综合分析报告", "en": "SSBR Multi-Literature Synthesis Report"},
    "comparison": {"zh": "SSBR 官能化方案对比报告", "en": "SSBR Functionalization Comparison Report"},
    "formula": {"zh": "SSBR 配方设计建议报告", "en": "SSBR Formulation Guidance Report"},
}


def render_user_report(content: Any, locale: str = "zh", report_kind: str = "qa") -> str:
    """Build a locale-locked Markdown export from already rendered UI content."""

    language = _locale(locale)
    kind = report_kind if report_kind in _REPORT_TITLES else "qa"
    title = _REPORT_TITLES[kind][language]
    cleaned = safe_user_markdown(content, locale=language)
    if not cleaned:
        cleaned = "当前没有可导出的结果。" if language == "zh" else "There is no result to export yet."
    notice = (
        "本报告从中文界面导出；术语、证据状态与引用均按中文呈现规则生成。"
        if language == "zh"
        else "This report was exported from the English interface; terminology, evidence status, and citations follow the English presentation rules."
    )
    return f"# {title}\n\n> {notice}\n\n{cleaned}\n"


def export_user_report(content: Any, locale: str = "zh", report_kind: str = "qa") -> str:
    """Write a safe Markdown report to a temporary file for Gradio download."""

    language = _locale(locale)
    kind = report_kind if report_kind in _REPORT_TITLES else "qa"
    prefix = f"ssbr-{kind}-{language}-"
    report = render_user_report(content, locale=language, report_kind=kind)
    export_dir = Path(tempfile.gettempdir()) / "ssbr-report-exports"
    export_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        suffix=".md",
        prefix=prefix,
        dir=export_dir,
        delete=False,
    ) as handle:
        handle.write(report)
        return handle.name
