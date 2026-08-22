"""Presentation helpers for evidence-graded comparison and formula output."""

from __future__ import annotations

import re
from typing import Any, Dict, Iterable, List, Optional, Tuple

from .domain_ontology import (
    SCHEME_BY_ID,
    entity_matches,
    resolve_scheme,
    text_supports_entity,
)
from .comparison_analysis import evidence_supports_comparison_arm
from .formula_analysis import analyze_formula_evidence, render_formula_candidate
from .presentation import (
    deduplicate_evidence,
    evidence_grade,
    localize_known_terms_in_text,
    localize_requirement,
    localize_term,
    localized_evidence_title,
    readable_reference,
    render_user_citations,
    safe_user_text,
)


def _get(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, dict):
        return value.get(key, default)
    return getattr(value, key, default)


def _pool_items(pool: Any) -> List[Any]:
    return list(_get(pool, "items", []) or [])


def _localized_entity_label(entity_id: str, locale: str) -> str:
    definition = SCHEME_BY_ID.get(str(entity_id or ""))
    if definition:
        return definition.label_zh if locale == "zh" else definition.label_en
    return str(entity_id or "")


def _item_entities(item: Any, locale: str) -> List[str]:
    entity_ids = [
        entity_id for entity_id in (_get(item, "entity_ids", []) or [])
        if str(entity_id) in SCHEME_BY_ID
    ]
    labels = [_localized_entity_label(entity_id, locale) for entity_id in entity_ids]
    return list(dict.fromkeys(label for label in labels if label))


def _clean_cell(value: Any, limit: int = 220) -> str:
    text = re.sub(r"\s+", " ", safe_user_text(value)).strip()
    text = re.sub(r"^[-*#>]+\s*", "", text)
    if len(text) > limit:
        text = text[: limit - 3].rstrip() + "..."
    return text.replace("|", "\\|")


def _source_label(item: Any, locale: str = "zh") -> str:
    return readable_reference(item, locale=locale)


def _dimension(item: Any, locale: str) -> str:
    metric = str(_get(item, "metric_name", "") or "").strip()
    if metric:
        condition = str(_get(item, "condition", "") or "")
        return localize_term(metric, locale, kind="metric", context=condition)
    categories = list(_get(item, "evidence_categories", []) or [])
    category_labels = {
        "zh": {
            "structure_modification": "结构改性",
            "filler_coupling": "填料与偶联",
            "performance_metrics": "性能指标",
            "mechanism": "机理与工艺",
        },
        "en": {
            "structure_modification": "Structure modification",
            "filler_coupling": "Filler and coupling",
            "performance_metrics": "Performance metrics",
            "mechanism": "Mechanism and process",
        },
    }
    labels = [
        category_labels["zh" if locale == "zh" else "en"].get(
            category,
            localize_term(category, locale, kind="metric"),
        )
        for category in categories
    ]
    return ", ".join(labels) or ("定性证据" if locale == "zh" else "Qualitative evidence")


def _finding(item: Any, locale: str) -> str:
    value = str(_get(item, "value", "") or "").strip()
    unit = str(_get(item, "unit", "") or "").strip()
    condition = safe_user_text(_get(item, "condition", ""), locale=locale)
    if len(condition) > 160 or "|" in condition:
        condition = ""
    if value and unit and bool(_get(item, "numeric_evidence_eligible", False)):
        value_with_unit = value if unit.lower() in value.lower() else f"{value} {unit}"
        return " ".join(part for part in (value_with_unit, condition) if part)
    evidence = localize_known_terms_in_text(
        _get(item, "evidence_text", ""), locale
    ).strip()
    return evidence or ("已有来源证据" if locale == "zh" else "Source evidence available")


_CATEGORY_EXCERPT_CUES = {
    "structure_modification": ("functional group", "functionalization", "grafting", "end-capping", "官能团", "官能化", "接枝", "封端"),
    "filler_coupling": ("silica", "filler", "coupling agent", "silane", "tespt", "白炭黑", "填料", "偶联剂", "硅烷"),
    "performance_metrics": ("wet grip", "rolling resistance", "tan delta", "tanδ", "payne", "tensile", "湿抓", "滚动阻力", "滚阻", "拉伸"),
    "mechanism": ("mechanism", "interaction", "hydrogen bond", "dispersion", "mixing", "curing", "机理", "相互作用", "氢键", "分散", "混炼", "硫化"),
}


def _category_excerpt(item: Any, category: str, locale: str) -> str:
    text = re.sub(r"\s+", " ", str(_get(item, "evidence_text", "") or "")).strip()
    if not text:
        return _finding(item, locale)
    segments = [part.strip(" -*") for part in re.split(r"(?<=[。！？.!?;；])\s*|\s+\*\s+", text) if part.strip()]
    cues = _CATEGORY_EXCERPT_CUES.get(category, ())
    for segment in segments:
        lowered = segment.lower()
        if any(cue in lowered for cue in cues):
            return localize_known_terms_in_text(segment, locale)
    return _finding(item, locale)


def _comparison_key(item: Any) -> tuple[str, str, str, str, str]:
    metric = re.sub(r"\s+", " ", str(_get(item, "metric_name", "") or "").strip().lower())
    unit = str(_get(item, "normalized_unit", "") or _get(item, "unit", "") or "").strip().lower()
    material = re.sub(r"\s+", " ", str(_get(item, "material_system", "") or "").strip().lower())
    condition = str(_get(item, "condition_signature", "") or "").strip().lower()
    control = re.sub(r"\s+", " ", str(_get(item, "control_group", "") or "").strip().lower())
    return metric, unit, material, condition, control


def _is_directly_comparable(item: Any, peers: Iterable[Any]) -> bool:
    if not bool(_get(item, "numeric_evidence_eligible", False)):
        return False
    key = _comparison_key(item)
    if not all(key[:4]):
        return False
    return any(
        bool(_get(peer, "numeric_evidence_eligible", False))
        and _comparison_key(peer)[:4] == key[:4]
        and (
            not key[4]
            or not _comparison_key(peer)[4]
            or _comparison_key(peer)[4] == key[4]
        )
        for peer in peers
    )


def _values(metadata: Dict[str, Any], *keys: str) -> List[str]:
    values: List[str] = []
    for key in keys:
        raw = metadata.get(key)
        if raw in (None, ""):
            continue
        if isinstance(raw, (list, tuple, set)):
            values.extend(str(item) for item in raw if item not in (None, ""))
        else:
            values.append(str(raw))
    return list(dict.fromkeys(values))


def result_matches_entity(result: Any, entity: str) -> bool:
    """Return whether a ranked result is attributable to a normalized entity."""
    resolution = resolve_scheme(entity)
    required = resolution.entity_id or entity
    metadata = dict(getattr(result, "metadata", {}) or {})
    indexed = _values(
        metadata,
        "indexed_entity_ids",
        "source_entity_ids",
    )
    indexed_match = any(entity_matches(candidate, required) for candidate in indexed)
    evidence_text = "\n".join(
        str(value or "")
        for value in (
            metadata.get("hit_chunk"),
            getattr(result, "evidence_view", ""),
            getattr(result, "content", ""),
            getattr(result, "document_title", ""),
        )
    )
    if indexed_match and required != "functionalization:hydroxyl":
        return True
    return evidence_supports_comparison_arm(evidence_text, required)


def coverage_line(report: Any, locale: str = "zh") -> str:
    coverage = dict(_get(report, "coverage", {}) or {})
    covered = int(coverage.get("covered_count", 0) or 0)
    required = int(coverage.get("required_count", 0) or 0)
    mode = str(_get(report, "output_mode", "") or "")
    if locale == "zh":
        return f"证据覆盖：{covered}/{required}；输出模式：{_mode_label(mode, locale)}"
    return f"Evidence coverage: {covered}/{required}; output mode: {_mode_label(mode, locale)}"


def _canonical_metric(item: Any) -> str:
    raw = str(_get(item, "metric_name", "") or "").strip().lower()
    # Comparison rows must be driven by an explicitly extracted metric.  A
    # literature excerpt can mention Tg, tan delta and Payne in the same page;
    # classifying that entire excerpt by incidental keywords creates false
    # metric rows and is the main reason raw abstracts leaked into the UI.
    if not raw:
        return "qualitative_evidence"
    text = (raw + " " + str(_get(item, "condition", "") or "").lower()).replace("δ", "delta")
    compact = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", text)
    if "payne" in text or "payne效应" in compact:
        return "payne_effect"
    if ("tan" in text and "60" in text) or "滚动阻力" in text or "rolling resistance" in text:
        return "tan_delta_60c" if "tan" in text else "rolling_resistance"
    if ("tan" in text and ("0°" in text or "0c" in compact or "0℃" in text)) or "湿地抓地" in text or "wet grip" in text:
        return "tan_delta_0c" if "tan" in text else "wet_grip"
    if "tensile" in text or "拉伸强度" in text:
        return "tensile_strength"
    if "elongation" in text or "断裂伸长" in text:
        return "elongation_at_break"
    if "glass transition" in text or raw == "tg" or "玻璃化转变" in text:
        return "glass_transition_temperature"
    if raw:
        return raw
    categories = list(_get(item, "evidence_categories", []) or [])
    return categories[0] if categories else "qualitative_evidence"


def _metric_direction(metric: str) -> Optional[str]:
    if metric in {"tensile_strength", "elongation_at_break", "wet_grip", "tan_delta_0c"}:
        return "higher"
    if metric in {"rolling_resistance", "tan_delta_60c", "payne_effect"}:
        return "lower"
    return None


def _numeric_value(item: Any) -> Optional[float]:
    value = _get(item, "normalized_value", None)
    if isinstance(value, (int, float)):
        return float(value)
    match = re.search(r"[-+]?\d+(?:\.\d+)?", str(_get(item, "value", "") or ""))
    return float(match.group(0)) if match else None


def _best_evidence_item(items: Iterable[Any]) -> Optional[Any]:
    grade_rank = {"A": 4, "B": 3, "C": 2, "D": 1}
    candidates = list(items)
    if not candidates:
        return None
    return max(
        candidates,
        key=lambda item: (
            grade_rank.get(evidence_grade(item), 0),
            float((_get(item, "score_breakdown", {}) or {}).get("final_score") or 0.0),
            bool(_get(item, "page", "")),
        ),
    )


_COMPARISON_METRIC_CUES = {
    "tensile_strength": ("tensile", "strength", "拉伸", "强度"),
    "elongation_at_break": ("elongation", "break", "断裂伸长"),
    "glass_transition_temperature": ("glass transition", "tg", "玻璃化转变"),
    "tan_delta_0c": ("tan delta", "tanδ", "0°c", "0℃", "wet grip", "湿抓"),
    "tan_delta_60c": ("tan delta", "tanδ", "60°c", "60℃", "rolling resistance", "滚动阻力", "滚阻"),
    "payne_effect": ("payne", "filler network", "silica dispersion", "filler", "填料网络", "白炭黑分散", "填料"),
    "qualitative_evidence": (
        "functionalization", "functional group", "silica", "dispersion", "interaction",
        "官能化", "官能团", "白炭黑", "分散", "相互作用",
    ),
}

_COMPARISON_OUTCOME_CUES = (
    "improved", "reduced", "increased", "decreased", "enhanced", "suppressed",
    "showed", "reported", "resulted", "promoted", "lower", "higher", "compatible",
    "interaction", "interacts", "bonding", "coupling",
    "改善", "降低", "提高", "增强", "抑制", "表明", "报告", "促进", "更低", "更高",
    "相容", "相互作用", "结合", "偶联",
)


def _compact_comparison_text(value: Any, locale: str, limit: int = 150) -> str:
    text = re.sub(r"\s+", " ", safe_user_text(value, locale=locale)).strip(" -*#>；;，,|")
    text = re.sub(r"\bon the\s+with\b", "on the", text, flags=re.I)
    text = text.replace("|", "/")
    if len(text) > limit:
        clipped = text[: limit - 3]
        boundary = max(clipped.rfind(" "), clipped.rfind("，"), clipped.rfind(","))
        if boundary >= int(limit * 0.68):
            clipped = clipped[:boundary]
        text = clipped.rstrip(" ,，;；") + "..."
    return text


def _comparison_excerpt(item: Any, metric: str, locale: str) -> Tuple[str, bool]:
    """Return one metric-specific finding instead of a raw abstract or bibliography."""

    value = str(_get(item, "value", "") or "").strip()
    unit = str(_get(item, "unit", "") or "").strip()
    if (
        bool(_get(item, "numeric_evidence_eligible", False))
        and _numeric_value(item) is not None
        and value
        and unit
    ):
        return _compact_comparison_text(_finding(item, locale), locale, 150), True

    raw = localize_known_terms_in_text(_get(item, "evidence_text", ""), locale)
    # PDF text often wraps a sentence at arbitrary line boundaries.  Join
    # whitespace first, then split only on real punctuation so findings do not
    # end halfway through a phrase.
    text = re.sub(r"\s+", " ", str(raw or "")).strip()
    text = re.sub(
        r"(?<=[a-z0-9)])\s+(?=(?:The|This|These|An|A)\s)",
        ". ",
        text,
    )
    if not text:
        fallback = "未抽取到可核验的指标级结论" if locale == "zh" else "No verifiable metric-level finding was extracted"
        return fallback, False

    segments = [
        part.strip(" -*#>；;，,")
        for part in re.split(r"(?<=[。！？.!?；;])\s+|(?=\[\d{1,3}\]\s*)", text)
        if part.strip()
    ]
    cues = tuple(cue.lower() for cue in _COMPARISON_METRIC_CUES.get(metric, ()))
    best: Optional[str] = None
    best_score = -10
    for segment in segments[:80]:
        lowered = segment.lower()
        if len(segment) < 18:
            continue
        citation_count = len(re.findall(r"\[\d{1,3}\]", segment))
        bibliography_like = any(
            cue in lowered
            for cue in (
                "参考文献", "references", "doi:", "et al.", "vol.", "pp.",
                "pubs.acs.org", "article figure", "figure 1", "schematic diagram",
            )
        ) or citation_count >= 2
        metric_hit = any(cue in lowered for cue in cues)
        outcome_hit = any(cue in lowered for cue in _COMPARISON_OUTCOME_CUES)
        if bibliography_like:
            continue
        if not (metric_hit and outcome_hit):
            continue
        score = 3 + 2
        score += 1 if 28 <= len(segment) <= 260 else 0
        score -= min(3, citation_count)
        if score > best_score:
            focused = segment
            if len(segment) > 260:
                positions = [
                    lowered.find(cue)
                    for cue in _COMPARISON_OUTCOME_CUES
                    if lowered.find(cue) >= 0
                ]
                if positions:
                    position = min(positions)
                    start = max(0, position - 72)
                    end = min(len(segment), position + 188)
                    focused = ("..." if start else "") + segment[start:end] + ("..." if end < len(segment) else "")
            best = focused
            best_score = score

    if best and best_score >= 3:
        best = re.sub(r"^(?:结论|finding|conclusion)\s*[:：]\s*", "", best, flags=re.I)
        if best and best[0].isalpha():
            best = best[0].upper() + best[1:]
        return _compact_comparison_text(best, locale, 150), True

    fallback = (
        "文献涉及该方案，但未抽取到可核验的指标级结果"
        if locale == "zh"
        else "The source discusses this scheme, but no verifiable metric-level result was extracted"
    )
    return fallback, False


def _short_comparison_source(item: Any, locale: str) -> str:
    metadata = dict(_get(item, "metadata", {}) or {})
    title = localized_evidence_title(item, locale)
    page = str(_get(item, "page", "") or metadata.get("page") or metadata.get("page_evidence") or "").strip()
    if title:
        title = _compact_comparison_text(title, locale, 96)
        source = f"《{title}》" if locale == "zh" else f'"{title}"'
        if page:
            source += f"，{page}" if locale == "zh" else f", {page}"
        return source
    return _compact_comparison_text(_source_label(item, locale), locale, 112)


def _comparison_item_assignment(item: Any, requested_ids: Iterable[str]) -> Optional[str]:
    """Assign evidence to exactly one requested arm or keep it out of side claims."""

    requested = list(requested_ids)
    entity_ids = [str(value) for value in (_get(item, "entity_ids", []) or [])]
    matches = [
        required
        for required in requested
        if any(entity_matches(entity_id, required) for entity_id in entity_ids)
    ]
    if len(matches) == 1:
        return matches[0]
    # Multi-arm query provenance is not scheme-specific evidence.  Accept a
    # multi-tagged item only when the indexed source itself names one arm.
    metadata = dict(_get(item, "metadata", {}) or {})
    explicit_ids: List[str] = []
    for key in ("indexed_entity_ids", "source_entity_ids"):
        raw = metadata.get(key)
        if isinstance(raw, (list, tuple, set)):
            explicit_ids.extend(str(value) for value in raw if value)
        elif raw:
            explicit_ids.append(str(raw))
    explicit_matches = [
        required
        for required in requested
        if any(entity_matches(entity_id, required) for entity_id in explicit_ids)
    ]
    return explicit_matches[0] if len(explicit_matches) == 1 else None


def _comparison_evidence_lines(item: Optional[Any], metric: str, locale: str) -> Tuple[List[str], bool]:
    if item is None:
        message = (
            "未检索到该指标的方案特异性证据。"
            if locale == "zh"
            else "No scheme-specific evidence was found for this metric."
        )
        return [f"- {message}"], False
    finding, specific = _comparison_excerpt(item, metric, locale)
    condition = _compact_comparison_text(_item_applicability(item, locale), locale, 125)
    source = _short_comparison_source(item, locale)
    grade = _grade_label(evidence_grade(item), locale)
    numeric = bool(_get(item, "numeric_evidence_eligible", False)) and bool(
        str(_get(item, "value", "") or "").strip()
        and str(_get(item, "unit", "") or "").strip()
        and _numeric_value(item) is not None
    )
    if locale == "zh":
        finding_label = "测量结果" if numeric else "证据摘录"
        return [
            f"- **{finding_label}：** {finding}",
            f"- **适用条件：** {condition}",
            f"- **证据等级 / 来源：** {grade} · {source}",
        ], specific
    finding_label = "Measured result" if numeric else "Evidence excerpt"
    return [
        f"- **{finding_label}:** {finding}",
        f"- **Applicability:** {condition}",
        f"- **Evidence grade / source:** {grade} · {source}",
    ], specific


def _metric_conflicted(pool: Any, metric: str) -> bool:
    for conflict in list(_get(pool, "conflicts", []) or []):
        candidate = {
            "metric_name": conflict.get("metric_name") if isinstance(conflict, dict) else "",
            "evidence_text": "",
        }
        if _canonical_metric(candidate) == metric:
            return True
    return False


def _comparison_evidence_cell(item: Optional[Any], locale: str) -> str:
    if item is None:
        status = localize_term("no_metric_data", locale, kind="status")
        return status
    grade = evidence_grade(item)
    numeric = bool(_get(item, "numeric_evidence_eligible", False)) and _numeric_value(item) is not None
    status = localize_term(
        "direct_experimental_support" if numeric and grade in {"A", "B"} else "qualitative_trend",
        locale,
        kind="status",
    )
    finding = _finding(item, locale)
    condition = _item_applicability(item, locale)
    source = _source_label(item, locale)
    if locale == "zh":
        return (
            f"结论：{finding}；状态：{status}；等级：{_grade_label(grade, locale)}；"
            f"条件：{condition}；来源：{source}"
        )
    return (
        f"Finding: {finding}; Status: {status}; Grade: {_grade_label(grade, locale)}; "
        f"Conditions: {condition}; Source: {source}"
    )


def comparison_evidence_report(
    pool: Any,
    scheme_names: Iterable[str],
    locale: str = "zh",
) -> str:
    """Render a concise, evidence-authoritative comparison for normal users."""

    schemes = [str(value).strip() for value in scheme_names if str(value).strip()]
    if len(schemes) < 2:
        return ""
    schemes = schemes[:2]
    items = deduplicate_evidence(_pool_items(pool))
    scheme_ids = {
        scheme: resolve_scheme(scheme).entity_id or scheme
        for scheme in schemes
    }
    matched: Dict[str, List[Any]] = {scheme: [] for scheme in schemes}
    ambiguous_count = 0
    for item in items:
        assignment = _comparison_item_assignment(item, scheme_ids.values())
        if assignment:
            scheme = next(
                (name for name, required in scheme_ids.items() if entity_matches(assignment, required)),
                None,
            )
            if scheme:
                matched[scheme].append(item)
            continue
        requested_matches = [
            required
            for required in scheme_ids.values()
            if any(
                entity_matches(str(entity_id), required)
                for entity_id in (_get(item, "entity_ids", []) or [])
            )
        ]
        if len(requested_matches) > 1:
            ambiguous_count += 1

    metric_order = [
        "tensile_strength",
        "elongation_at_break",
        "glass_transition_temperature",
        "tan_delta_0c",
        "tan_delta_60c",
        "payne_effect",
    ]
    actual_metrics = list(
        dict.fromkeys(
            _canonical_metric(item)
            for scheme in schemes
            for item in matched[scheme]
        )
    )
    metrics = [metric for metric in metric_order if metric in actual_metrics]
    metrics.extend(metric for metric in actual_metrics if metric not in metrics)
    if not metrics:
        metrics = ["qualitative_evidence"]

    rows: List[Dict[str, Any]] = []
    for metric in metrics:
        side_items = {
            scheme: [item for item in matched[scheme] if _canonical_metric(item) == metric]
            for scheme in schemes
        }
        left = _best_evidence_item(side_items[schemes[0]])
        right = _best_evidence_item(side_items[schemes[1]])
        conflicted = _metric_conflicted(pool, metric)
        directly_comparable = bool(
            left is not None
            and right is not None
            and _is_directly_comparable(left, [right])
            and not conflicted
        )
        left_numeric = left is not None and bool(_get(left, "numeric_evidence_eligible", False)) and _numeric_value(left) is not None
        right_numeric = right is not None and bool(_get(right, "numeric_evidence_eligible", False)) and _numeric_value(right) is not None
        metric_label = localize_term(metric, locale, kind="metric")
        left_lines, left_specific = _comparison_evidence_lines(left, metric, locale)
        right_lines, right_specific = _comparison_evidence_lines(right, metric, locale)
        category = "qualitative"
        supported: Optional[str] = None

        if conflicted:
            category = "conflict"
            comparability = localize_term("conflicting_data", locale, kind="status")
            conclusion = (
                "该指标存在同条件冲突，不能自动平均或判定优劣。"
                if locale == "zh"
                else "This metric contains matched-context conflicts; values must not be averaged or used to declare superiority."
            )
            confidence = "低" if locale == "zh" else "Low"
        elif left is None and right is None:
            category = "no_data"
            comparability = localize_term("no_metric_data", locale, kind="status")
            conclusion = (
                "两侧均无该指标证据，暂无足够证据判定。"
                if locale == "zh"
                else "Neither side has evidence for this metric; no conclusion is available."
            )
            confidence = "低" if locale == "zh" else "Low"
        elif left is None or right is None:
            category = "one_sided"
            present_scheme = schemes[0] if left is not None else schemes[1]
            missing_scheme = schemes[1] if left is not None else schemes[0]
            comparability = localize_term("single_side_data", locale, kind="status")
            conclusion = (
                f"当前证据仅支持{present_scheme}；无法据此判断{missing_scheme}性能更差。"
                if locale == "zh"
                else f"Current evidence supports {present_scheme} only; it cannot show that {missing_scheme} performs worse."
            )
            confidence = "低" if locale == "zh" else "Low"
        elif directly_comparable and left_numeric and right_numeric:
            category = "direct"
            comparability = "可直接比较" if locale == "zh" else "Direct comparison is valid"
            left_value = _numeric_value(left)
            right_value = _numeric_value(right)
            direction = _metric_direction(metric)
            if left_value is not None and right_value is not None and left_value != right_value and direction:
                if direction == "higher":
                    supported = schemes[0] if left_value > right_value else schemes[1]
                else:
                    supported = schemes[0] if left_value < right_value else schemes[1]
            if supported:
                conclusion = (
                    f"当前证据支持{supported}在{metric_label}指标上的方向；结论仅适用于表中条件。"
                    if locale == "zh"
                    else f"Current evidence supports {supported} for {metric_label}; this conclusion is limited to the listed conditions."
                )
            else:
                conclusion = (
                    "两侧在可比条件下有直接数据，但该指标不支持总体优劣结论。"
                    if locale == "zh"
                    else "Direct data are available under comparable conditions, but this metric does not support a global superiority claim."
                )
            confidence = (
                ("高" if locale == "zh" else "High")
                if all(evidence_grade(item) == "A" for item in (left, right))
                else ("中" if locale == "zh" else "Medium")
            )
        elif left_numeric and right_numeric:
            category = "mismatched"
            comparability = localize_term("incomparable_conditions", locale, kind="status")
            conclusion = (
                "两侧均有数值，但材料体系或测试条件不一致；不可拼接为横向数值对比。"
                if locale == "zh"
                else "Both sides report values, but material systems or test conditions differ; the values cannot be combined into a direct comparison."
            )
            confidence = "低" if locale == "zh" else "Low"
        else:
            category = "qualitative"
            comparability = localize_term("qualitative_trend", locale, kind="status")
            if left_specific and right_specific:
                conclusion = (
                    "两侧仅有指标相关的定性趋势或机理证据，不能进行定量优劣判断。"
                    if locale == "zh"
                    else "Both sides provide metric-relevant qualitative or mechanism evidence, but quantitative superiority cannot be determined."
                )
                confidence = "中" if locale == "zh" else "Medium"
            else:
                conclusion = (
                    "至少一侧缺少可核验的指标级结果，不能形成方向性优劣结论。"
                    if locale == "zh"
                    else "At least one side lacks a verifiable metric-level result, so no directional conclusion is supported."
                )
                confidence = "低" if locale == "zh" else "Low"

        rows.append({
            "metric": metric,
            "metric_label": metric_label,
            "left": left,
            "right": right,
            "left_lines": left_lines,
            "right_lines": right_lines,
            "comparability": comparability,
            "conclusion": conclusion,
            "confidence": confidence,
            "category": category,
            "supported": supported,
        })

    direct_count = sum(row["category"] == "direct" for row in rows)
    mismatch_count = sum(row["category"] == "mismatched" for row in rows)
    one_sided_count = sum(row["category"] == "one_sided" for row in rows)
    qualitative_count = sum(row["category"] == "qualitative" for row in rows)
    conflict_count = sum(row["category"] == "conflict" for row in rows)
    coverage: Dict[str, Tuple[int, int]] = {}
    for scheme in schemes:
        covered_metrics = {
            _canonical_metric(item)
            for item in matched[scheme]
        }
        sources = {
            _short_comparison_source(item, locale)
            for item in matched[scheme]
        }
        coverage[scheme] = (len(covered_metrics), len(sources))

    if locale == "zh":
        lines = ["### 证据分级对比", "", "#### 结论摘要"]
        if direct_count:
            lines.append(
                f"- **总体判断：** {direct_count}/{len(rows)} 个指标满足直接数值比较条件；"
                "结论仅适用于下列材料体系和测试条件，不能外推为整体优劣。"
            )
        else:
            lines.append(
                "- **总体判断：** 当前没有同时满足材料体系、指标、单位和测试条件一致的双侧数值证据，"
                "**不能判定两种方案的整体优劣**。"
            )
        lines.append(
            f"- **方案证据覆盖：** {schemes[0]} {coverage[schemes[0]][0]} 个指标 / {coverage[schemes[0]][1]} 个来源；"
            f"{schemes[1]} {coverage[schemes[1]][0]} 个指标 / {coverage[schemes[1]][1]} 个来源。"
        )
        lines.append(
            f"- **可比性分布：** 可直接比较 {direct_count}；条件不一致 {mismatch_count}；"
            f"单侧证据 {one_sided_count}；定性证据 {qualitative_count}；冲突 {conflict_count}。"
        )
        if ambiguous_count:
            lines.append(
                f"- **证据清洗：** 已排除 {ambiguous_count} 条无法唯一归属到单一方案的证据，"
                "避免同一文本重复支撑左右两侧。"
            )
        gap_labels = [
            row["metric_label"]
            for row in rows
            if row["category"] != "direct" and row["metric"] != "qualitative_evidence"
        ]
        gap_text = "、".join(gap_labels[:4]) or "共同性能指标"
        lines.append(
            f"- **优先补证：** 在同一 SSBR/填料配方及相同测试条件下补测{gap_text}，再进行定量排序。"
        )
        lines.extend(["", "#### 指标级证据"])
    else:
        lines = ["### Evidence-Graded Comparison", "", "#### Decision Summary"]
        if direct_count:
            lines.append(
                f"- **Overall finding:** {direct_count}/{len(rows)} metrics support a direct numeric comparison. "
                "Each conclusion is limited to the material system and test conditions below and does not establish global superiority."
            )
        else:
            lines.append(
                "- **Overall finding:** No paired numeric evidence currently matches material system, metric, unit, and test conditions; "
                "**the schemes cannot be ranked overall**."
            )
        lines.append(
            f"- **Scheme evidence coverage:** {schemes[0]} — {coverage[schemes[0]][0]} "
            f"{'metric' if coverage[schemes[0]][0] == 1 else 'metrics'} / {coverage[schemes[0]][1]} "
            f"{'source' if coverage[schemes[0]][1] == 1 else 'sources'}; "
            f"{schemes[1]} — {coverage[schemes[1]][0]} "
            f"{'metric' if coverage[schemes[1]][0] == 1 else 'metrics'} / {coverage[schemes[1]][1]} "
            f"{'source' if coverage[schemes[1]][1] == 1 else 'sources'}."
        )
        lines.append(
            f"- **Comparability breakdown:** direct {direct_count}; mismatched conditions {mismatch_count}; "
            f"one-sided {one_sided_count}; qualitative {qualitative_count}; conflicts {conflict_count}."
        )
        if ambiguous_count:
            lines.append(
                f"- **Evidence hygiene:** {ambiguous_count} item(s) without unique scheme attribution were excluded "
                "so the same text cannot support both sides."
            )
        gap_labels = [
            row["metric_label"]
            for row in rows
            if row["category"] != "direct" and row["metric"] != "qualitative_evidence"
        ]
        gap_text = ", ".join(gap_labels[:4]) or "shared performance metrics"
        lines.append(
            f"- **Priority evidence gap:** Measure {gap_text} in the same SSBR/filler formulation under matched test conditions before ranking the schemes."
        )
        lines.extend(["", "#### Metric-Level Evidence"])

    for row in rows:
        lines.extend([
            "",
            f"##### {row['metric_label']}",
            (
                f"**可比性：** {row['comparability']}　·　**结论置信度：** {row['confidence']}"
                if locale == "zh"
                else f"**Comparability:** {row['comparability']} · **Conclusion confidence:** {row['confidence']}"
            ),
            "",
            f"**{schemes[0]}**",
            *row["left_lines"],
            "",
            f"**{schemes[1]}**",
            *row["right_lines"],
            "",
            (
                f"> **当前结论：** {row['conclusion']}"
                if locale == "zh"
                else f"> **Current conclusion:** {row['conclusion']}"
            ),
        ])

    note = (
        "**判读原则：** 证据数量不等于性能优势；只有材料体系、指标、单位和测试条件均可比时，才允许作指标级直接判断。"
        if locale == "zh"
        else "**Interpretation rule:** More evidence does not mean better performance. A direct metric-level conclusion requires comparable material systems, metrics, units, and test conditions."
    )
    lines.extend(["", "---", "", note])
    return "\n".join(lines)



def ensure_comparison_evidence_table(
    text: str,
    report: Any,
    pool: Any,
    scheme_names: Iterable[str],
    locale: str = "zh",
) -> str:
    """Append a traceable matrix even when the generated answer already has a table."""
    marker = "### 证据分级对比" if locale == "zh" else "### Evidence-Graded Comparison"
    if marker in str(text or ""):
        return text
    matrix = comparison_evidence_report(pool, scheme_names, locale=locale)
    if not matrix:
        return text
    return str(text or "").rstrip() + "\n\n" + matrix


def comparison_traceability_table(
    pool: Any,
    scheme_names: Iterable[str],
    locale: str = "zh",
) -> str:
    """Render evidence rows and scope each row's permissible inference."""
    items = deduplicate_evidence(_pool_items(pool))
    schemes = [str(scheme).strip() for scheme in scheme_names if str(scheme).strip()]
    matched_by_scheme: Dict[str, List[Any]] = {}
    for scheme in schemes:
        required = resolve_scheme(scheme).entity_id or scheme
        matched_by_scheme[scheme] = [
            item
            for item in items
            if any(entity_matches(str(entity_id), required) for entity_id in (_get(item, "entity_ids", []) or []))
        ]

    rows: List[str] = []
    for scheme in schemes:
        matched = matched_by_scheme[scheme]
        peers = [item for other, group in matched_by_scheme.items() if other != scheme for item in group]
        if not matched:
            missing = "未找到该方案的合格证据" if locale == "zh" else "No qualified evidence found for this scheme"
            scope = "不可推断" if locale == "zh" else "No inference"
            rows.append(f"| {_clean_cell(scheme)} | - | {missing} | {scope} | - |")
            continue
        seen = set()
        for item in matched:
            dimension = _dimension(item, locale)
            finding = _finding(item, locale)
            source = _source_label(item, locale)
            if _is_directly_comparable(item, peers):
                scope = "同指标、同单位、同条件，可直接数值比较" if locale == "zh" else "Same metric, unit, and conditions; direct numeric comparison allowed"
            elif str(_get(item, "condition", "") or _get(item, "condition_signature", "") or "").strip():
                scope = "仅支持本方案在所述条件下的定性方向，不能据此判定总体优劣" if locale == "zh" else "Supports a scheme-specific direction only; no global superiority claim"
            else:
                scope = "条件不完整，仅作候选方向；需同条件实验验证" if locale == "zh" else "Conditions incomplete; candidate direction only, requiring matched-condition experiments"
            row_key = (scheme, dimension, finding, source, scope)
            if row_key in seen:
                continue
            seen.add(row_key)
            rows.append(
                "| " + " | ".join(
                    _clean_cell(part) for part in (scheme, dimension, finding, scope, source)
                ) + " |"
            )
            if len(seen) >= 4:
                break

    if not rows:
        return ""
    if locale == "zh":
        heading = (
            "### 证据可比性矩阵\n\n"
            "| 方案 | 证据维度 | 文献直接证据 | 可用推断范围 | 来源 |\n"
            "|---|---|---|---|---|"
        )
        note = "仅在同一指标、单位和测试条件一致时进行数值比较；其他证据用于有边界的定性判断。"
    else:
        heading = (
            "### Evidence Comparability Matrix\n\n"
            "| Scheme | Evidence dimension | Direct literature evidence | Permitted inference | Source |\n"
            "|---|---|---|---|---|"
        )
        note = "Numeric comparisons require the same metric, unit, and test conditions; all other evidence supports bounded qualitative guidance only."
    return heading + "\n" + "\n".join(rows) + "\n\n" + note


def _mode_label(mode: str, locale: str) -> str:
    labels = {
        "zh": {
            "evidence_comparison": "完整证据对比",
            "comparison_with_warnings": "含局部冲突的证据对比",
            "one_sided_comparison": "单侧证据对比",
            "comparison_guidance": "对比研究指引",
            "evidence_formula": "完整证据配方",
            "qualitative_formula": "定性候选配方",
            "formula_evidence_guidance": "配方证据指引",
            "no_evidence": "未检索到证据",
        },
        "en": {
            "evidence_comparison": "full evidence comparison",
            "comparison_with_warnings": "comparison with scoped conflicts",
            "one_sided_comparison": "one-sided evidence comparison",
            "comparison_guidance": "comparison research guidance",
            "evidence_formula": "full evidence formulation",
            "qualitative_formula": "qualitative candidate formulation",
            "formula_evidence_guidance": "formulation evidence guidance",
            "no_evidence": "no evidence found",
        },
    }
    return labels["zh" if locale == "zh" else "en"].get(
        mode,
        localize_term(mode, locale, kind="mode"),
    )


def evidence_bounded_fallback(report: Any, pool: Any, operation: str, locale: str = "zh") -> str:
    """Build a useful qualitative result entirely from fused-evidence metadata."""
    coverage = dict(_get(report, "coverage", {}) or {})
    missing = list(coverage.get("missing") or [])
    warnings = list(_get(report, "warnings", []) or [])
    items = deduplicate_evidence(_pool_items(pool))
    mode = str(_get(report, "output_mode", "") or "")
    if locale == "zh":
        lines = [f"### {operation}（证据约束结果）", "", coverage_line(report, locale)]
        if mode == "no_evidence":
            lines.extend(["", "未检索到能够支持所请求方案或证据类别的相关证据。"]) 
        elif items:
            lines.extend(["", "已检索到的可用证据："])
            for item in items[:8]:
                subject = ", ".join(_item_entities(item, locale))
                category = "、".join(
                    localize_term(value, locale, kind="metric")
                    for value in (_get(item, "evidence_categories", []) or [])
                )
                metric = _dimension(item, locale)
                source = _source_label(item, locale)
                descriptor = "；".join(part for part in (subject, category, metric) if part)
                lines.append(f"- **参考文献：** {source}；**证据维度：** {descriptor}")
        if missing:
            lines.extend([
                "",
                "尚缺证据：" + "、".join(localize_requirement(value, locale) for value in missing)
                + "。相关参数标记为“待实验确定”。",
            ])
        if warnings:
            lines.extend(["", "局部警告：", "- 局部指标存在冲突；冲突证据不用于总体结论。"])
        lines.extend(["", "未输出任何缺少来源支撑的精确数值或优劣结论。"])
        return "\n".join(lines)

    lines = [f"### {operation} (evidence-bounded result)", "", coverage_line(report, locale)]
    if mode == "no_evidence":
        lines.extend(["", "No qualified evidence was found for the requested schemes or evidence categories."])
    elif items:
        lines.extend(["", "Available evidence:"])
        for item in items[:8]:
            subject = ", ".join(_item_entities(item, locale))
            category = ", ".join(
                localize_term(value, locale, kind="metric")
                for value in (_get(item, "evidence_categories", []) or [])
            )
            metric = _dimension(item, locale)
            source = _source_label(item, locale)
            descriptor = "; ".join(part for part in (subject, category, metric) if part)
            lines.append(f"- **Source:** {source}; **Evidence dimension:** {descriptor}")
    if missing:
        lines.extend([
            "",
            "Missing evidence: "
            + ", ".join(localize_requirement(value, locale) for value in missing)
            + ". Unspecified parameters require experiments.",
        ])
    if warnings:
        lines.extend([
            "",
            "Scoped warnings:",
            "- Some metrics contain conflicts; conflicted evidence is excluded from the overall conclusion.",
        ])
    lines.extend(["", "No unsupported exact value or superiority claim is included."])
    return "\n".join(lines)


def qualitative_formula_guidance(report: Any, pool: Any, locale: str = "zh") -> str:
    """Turn qualified evidence into a concise, deduplicated experimental candidate."""
    items = deduplicate_evidence(_pool_items(pool))
    mode = str(_get(report, "output_mode", "") or "")
    coverage = dict(_get(report, "coverage", {}) or {})
    analysis = analyze_formula_evidence({"items": items})
    if mode == "no_evidence" or not items:
        return render_user_citations(
            render_formula_candidate(analysis, locale=locale),
            items,
            locale=locale,
        )
    if analysis.get("facts"):
        return render_user_citations(
            render_formula_candidate(analysis, locale=locale),
            items,
            locale=locale,
        )

    category_order = ["structure_modification", "filler_coupling", "performance_metrics", "mechanism"]
    grouped = {
        category: [
            item
            for item in items
            if category in (_get(item, "evidence_categories", []) or [])
        ]
        for category in category_order
    }

    if locale == "zh":
        titles = {
            "structure_modification": "结构改性候选",
            "filler_coupling": "填料与偶联候选",
            "performance_metrics": "性能筛选依据",
            "mechanism": "机理与工艺边界",
        }
        defaults = {
            "structure_modification": "来源支持的结构改性路线",
            "filler_coupling": "来源支持的填料/偶联路线",
            "performance_metrics": "湿抓、滚阻或相关代理指标",
            "mechanism": "界面作用、分散及工艺机理",
        }
        boundaries = {
            "structure_modification": "官能化程度与试剂用量不得外推；缺失值设梯度实验。",
            "filler_coupling": "配比和加料顺序仅沿用来源明确条件；其余待实验确定。",
            "performance_metrics": "只在来源材料体系和测试条件内成立；不承诺改善幅度。",
            "mechanism": "用于安排验证顺序，不能替代同配方、同条件性能测试。",
        }
        lines = ["### 配方设计（证据约束候选方案）", ""]
        evidence_heading = "#### 关键文献证据（去重）"
        decision_heading = "#### 证据支持的候选决策"
        table_header = "| 决策项 | 当前可用信息 | 证据边界 |\n|---|---|---|"
    else:
        titles = {
            "structure_modification": "Structure-modification candidate",
            "filler_coupling": "Filler and coupling candidate",
            "performance_metrics": "Performance-screening basis",
            "mechanism": "Mechanism and process boundary",
        }
        defaults = {
            "structure_modification": "Source-supported structure-modification route",
            "filler_coupling": "Source-supported filler/coupling route",
            "performance_metrics": "Wet-grip, rolling-resistance, or related proxy metrics",
            "mechanism": "Interface, dispersion, and process mechanism",
        }
        boundaries = {
            "structure_modification": "Do not extrapolate degree or dosage; screen missing values experimentally.",
            "filler_coupling": "Use ratios and addition order only when the source states them; otherwise test them.",
            "performance_metrics": "Valid only for the reported system and conditions; no magnitude is promised.",
            "mechanism": "Use to order validation; it does not replace matched-formulation performance tests.",
        }
        lines = ["### Formula Design (Evidence-Bounded Candidate)", ""]
        evidence_heading = "#### Key Literature Evidence (deduplicated)"
        decision_heading = "#### Evidence-Supported Candidate Decisions"
        table_header = "| Decision item | Currently usable information | Evidence boundary |\n|---|---|---|"

    covered = int(coverage.get("covered_count", 0) or 0)
    required = int(coverage.get("required_count", 0) or 0)
    if locale == "zh":
        lines.extend([
            f"证据覆盖：{covered}/{required}。以下只保留来源支持的信息；缺失参数统一标为“待实验确定”。",
            "",
            decision_heading,
            table_header,
        ])
    else:
        lines.extend([
            f"Evidence coverage: {covered}/{required}. Only source-supported information is retained; missing parameters remain experimental.",
            "",
            decision_heading,
            table_header,
        ])

    for category in category_order:
        category_items = grouped[category]
        if not category_items:
            continue
        entities = list(
            dict.fromkeys(
                entity
                for item in category_items
                for entity in _item_entities(item, locale)
                if entity
            )
        )
        metrics = list(
            dict.fromkeys(
                _dimension(item, locale)
                for item in category_items
                if str(_get(item, "metric_name", "") or "").strip()
            )
        )
        if category == "performance_metrics":
            usable = "、".join(metrics[:3]) if locale == "zh" else ", ".join(metrics[:3])
        else:
            usable = "、".join(entities[:3]) if locale == "zh" else ", ".join(entities[:3])
        usable = usable or defaults[category]
        lines.append(
            "| "
            + " | ".join(
                _clean_cell(value, 220)
                for value in (titles[category], usable, boundaries[category])
            )
            + " |"
        )

    def source_identity(item: Any) -> str:
        metadata = dict(_get(item, "metadata", {}) or {})
        return str(
            metadata.get("doi")
            or metadata.get("document_title")
            or metadata.get("paper_title")
            or metadata.get("title")
            or _get(item, "qualified_id", "")
            or _source_label(item, locale)
        ).strip().lower()

    source_groups: Dict[str, List[Any]] = {}
    source_order: List[str] = []
    for item in items:
        key = source_identity(item)
        if key not in source_groups:
            source_groups[key] = []
            source_order.append(key)
        source_groups[key].append(item)

    lines.extend(["", evidence_heading])
    for key in source_order[:4]:
        source_items = source_groups[key]
        source = _source_label(source_items[0], locale)
        source_categories = [
            category
            for category in category_order
            if any(
                category in (_get(item, "evidence_categories", []) or [])
                for item in source_items
            )
        ]
        entities = list(
            dict.fromkeys(
                entity
                for item in source_items
                for entity in _item_entities(item, locale)
                if entity
            )
        )
        metrics = list(
            dict.fromkeys(
                _dimension(item, locale)
                for item in source_items
                if str(_get(item, "metric_name", "") or "").strip()
            )
        )
        numeric_item = next(
            (
                item
                for item in source_items
                if bool(_get(item, "numeric_evidence_eligible", False))
                and _value_with_unit(item)
            ),
            None,
        )

        support_parts: List[str] = []
        if entities:
            support_parts.append(
                ("涉及路线：" if locale == "zh" else "Routes: ")
                + ("、".join(entities[:3]) if locale == "zh" else ", ".join(entities[:3]))
            )
        if metrics:
            support_parts.append(
                ("覆盖指标：" if locale == "zh" else "Metrics: ")
                + ("、".join(metrics[:3]) if locale == "zh" else ", ".join(metrics[:3]))
            )
        if numeric_item is not None:
            support_parts.append(
                ("可追溯数值：" if locale == "zh" else "Traceable value: ")
                + f"{_dimension(numeric_item, locale)} {_value_with_unit(numeric_item)}"
            )
        if not support_parts:
            category_text = (
                "、".join(titles[category] for category in source_categories)
                if locale == "zh"
                else ", ".join(titles[category] for category in source_categories)
            )
            support_parts.append(
                ("支持范围：" if locale == "zh" else "Supported scope: ")
                + (category_text or ("定性候选证据" if locale == "zh" else "Qualitative candidate evidence"))
            )

        separator = "；" if locale == "zh" else "; "
        if locale == "zh":
            lines.append(
                f"- **参考文献：** {source}；**支持内容：** "
                f"{_clean_cell(separator.join(support_parts), 360)}"
            )
        else:
            lines.append(
                f"- **Source:** {source}; **Supported content:** "
                f"{_clean_cell(separator.join(support_parts), 360)}"
            )

    missing = list(coverage.get("missing") or [])
    if locale == "zh":
        lines.extend([
            "",
            "#### 实验落地顺序",
            "1. 复现证据最完整的改性与填料路线，并保持来源材料体系和测试条件。",
            "2. 只对“待实验确定”的官能化程度、填料份数、偶联剂比例、混炼和硫化参数设置最小梯度矩阵。",
            "3. 在同一配方和同一测试条件下联合测定湿抓与滚阻代理指标，再按目标优先级进入下一轮。",
        ])
        if missing:
            lines.append(
                "4. 尚缺证据："
                + "、".join(localize_requirement(item, locale) for item in missing)
                + "；不得用机理推断补成精确参数。"
            )
        lines.extend(["", "以上是可追溯的实验候选，不是已验证的精确配方。"])
    else:
        lines.extend([
            "",
            "#### Experimental sequence",
            "1. Reproduce the best-supported modification and filler route under the source material system and test conditions.",
            "2. Use the smallest bounded matrix only for functionalization degree, filler loading, coupling ratio, mixing, and curing parameters that remain experimental.",
            "3. Measure wet-grip and rolling-resistance proxies on the same formulation under matched conditions before the next round.",
        ])
        if missing:
            lines.append(
                "4. Missing evidence: "
                + ", ".join(localize_requirement(item, locale) for item in missing)
                + "; do not turn explanatory evidence into an exact parameter."
            )
        lines.extend(["", "This is a traceable experimental candidate, not a validated exact formulation."])
    return "\n".join(lines).strip()


def _grade_label(grade: str, locale: str) -> str:
    return f"{grade}级" if locale == "zh" else f"Grade {grade}"


def _item_applicability(item: Any, locale: str) -> str:
    material = str(_get(item, "material_system", "") or "").strip()
    metadata = dict(_get(item, "metadata", {}) or {})
    material = material or str(metadata.get("material_system") or metadata.get("polymer_type") or "").strip()
    condition = str(
        _get(item, "condition", "")
        or metadata.get("condition")
        or metadata.get("test_condition")
        or ""
    ).strip()
    material_text = safe_user_text(material, locale=locale)
    condition_text = safe_user_text(condition, locale=locale)
    if len(condition_text) > 180 or "|" in condition_text:
        condition_text = ""
    parts = [value for value in (material_text, condition_text) if value]
    if parts:
        return "；".join(parts) if locale == "zh" else "; ".join(parts)
    return (
        "相近体系或条件未完整报告"
        if locale == "zh"
        else "Analogous system or incompletely reported conditions"
    )


def _value_with_unit(item: Any) -> str:
    value = str(_get(item, "value", "") or "").strip()
    unit = str(_get(item, "unit", "") or "").strip()
    if not value:
        return ""
    return value if not unit or unit.lower() in value.lower() else f"{value} {unit}"


def recommendation_evidence_report(report: Any, pool: Any, locale: str = "zh") -> str:
    """Render a dependency-safe recommendation summary from fused evidence only."""

    items = deduplicate_evidence(_pool_items(pool))
    structure = [
        item for item in items
        if "structure_modification" in (_get(item, "evidence_categories", []) or [])
    ]
    functional = [
        item for item in structure
        if any(str(entity).startswith("functionalization:") for entity in (_get(item, "entity_ids", []) or []))
    ]
    coupling = [
        item for item in items
        if "filler_coupling" in (_get(item, "evidence_categories", []) or [])
    ]
    performance = [
        item for item in items
        if "performance_metrics" in (_get(item, "evidence_categories", []) or [])
    ]
    degree_items = [
        item for item in structure
        if str(_get(item, "metric_name", "") or "").strip().lower()
        in {"functionalization_degree", "functionalization degree", "官能化程度"}
    ]
    composition_items = [
        item for item in items
        if str(_get(item, "metric_name", "") or "").strip().lower()
        in {"styrene_content", "styrene content", "苯乙烯含量"}
    ]

    if locale == "zh":
        pending = "待实验确定"
        no_grade = "无证据"
        none_group = "暂无可支持的官能团推荐"
        candidate_state = "候选推荐；仍需实验验证"
        direct_state = "具有直接实验支持"
        no_state = "当前证据不足以形成确定性结论"
        heading = "### 推荐方向与证据边界"
        headers = "| 参数 | 推荐内容 | 证据状态 | 证据等级 | 适用条件与限制 |\n|---|---|---|---|---|"
    else:
        pending = "To be determined experimentally"
        no_grade = "No evidence"
        none_group = "No evidence-supported functional-group recommendation"
        candidate_state = "Candidate recommendation; experimental validation required"
        direct_state = "Direct experimental support"
        no_state = "Current evidence is insufficient for a definitive conclusion"
        heading = "### Recommendation Direction and Evidence Boundary"
        headers = "| Parameter | Recommendation | Evidence status | Evidence grade | Applicability and limitations |\n|---|---|---|---|---|"

    rows: List[str] = []

    functional_item = functional[0] if functional else None
    if functional_item is not None:
        entity = next(
            (
                str(value) for value in (_get(functional_item, "entity_ids", []) or [])
                if str(value).startswith("functionalization:")
            ),
            "",
        )
        grade = evidence_grade(functional_item)
        state = direct_state if grade in {"A", "B"} else candidate_state
        label = _localized_entity_label(entity, locale)
        applicability = _item_applicability(functional_item, locale)
    else:
        grade = "-"
        state = no_state
        label = none_group
        applicability = (
            "不能继续给出确定性官能化试剂、程度或性能幅度"
            if locale == "zh"
            else "Do not provide a definitive functionalization reagent, degree, or performance magnitude"
        )
    rows.append(
        "| "
        + " | ".join(
            _clean_cell(value, 260)
            for value in (
                "推荐官能团或改性路径" if locale == "zh" else "Functional group or modification route",
                label,
                state,
                _grade_label(grade, locale) if grade != "-" else no_grade,
                applicability,
            )
        )
        + " |"
    )

    coupling_item = coupling[0] if coupling else None
    if coupling_item is not None:
        grade = evidence_grade(coupling_item)
        entities = _item_entities(coupling_item, locale)
        reagent = ", ".join(entities) or _category_excerpt(coupling_item, "filler_coupling", locale)
        if functional_item is None:
            reagent += (
                "（填料—聚合物界面偶联候选；不代表聚合物官能团）"
                if locale == "zh"
                else " (filler-polymer interfacial coupling candidate; not a polymer functional group)"
            )
        state = direct_state if grade in {"A", "B"} else candidate_state
        applicability = _item_applicability(coupling_item, locale)
    else:
        grade = "-"
        reagent = pending
        state = no_state if functional_item is None else candidate_state
        applicability = (
            "须与所选改性路径和填料体系共同验证"
            if locale == "zh"
            else "Must be validated with the selected modification route and filler system"
        )
    rows.append(
        "| "
        + " | ".join(
            _clean_cell(value, 260)
            for value in (
                "推荐试剂或偶联路线" if locale == "zh" else "Reagent or coupling route",
                reagent,
                state,
                _grade_label(grade, locale) if grade != "-" else no_grade,
                applicability,
            )
        )
        + " |"
    )

    direct_degree = next(
        (
            item for item in degree_items
            if bool(_get(item, "numeric_evidence_eligible", False))
            and _value_with_unit(item)
            and evidence_grade(item) in {"A", "B"}
        ),
        None,
    )
    if direct_degree is not None and functional_item is not None:
        degree_value = _value_with_unit(direct_degree)
        degree_state = direct_state
        degree_grade = evidence_grade(direct_degree)
        degree_limit = _item_applicability(direct_degree, locale)
    else:
        degree_value = pending
        degree_state = candidate_state if functional_item is not None else no_state
        degree_grade = "-"
        degree_limit = (
            "不得以苯乙烯含量或其他聚合物组成参数替代"
            if locale == "zh"
            else "Styrene content and other polymer-composition parameters are not functionalization degree"
        )
    rows.append(
        "| "
        + " | ".join(
            _clean_cell(value, 260)
            for value in (
                "官能化程度" if locale == "zh" else "Functionalization degree",
                degree_value,
                degree_state,
                _grade_label(degree_grade, locale) if degree_grade != "-" else no_grade,
                degree_limit,
            )
        )
        + " |"
    )

    if performance:
        performance_item = performance[0]
        performance_grade = evidence_grade(performance_item)
        if performance_grade in {"A", "B"} and bool(_get(performance_item, "numeric_evidence_eligible", False)):
            performance_value = _finding(performance_item, locale)
            performance_state = direct_state
        else:
            performance_value = (
                "文献支持定性改善方向；具体改善幅度待实验确定"
                if locale == "zh"
                else "The qualitative improvement direction is supported; the magnitude requires experiments"
            )
            performance_state = candidate_state
        performance_limit = _item_applicability(performance_item, locale)
    else:
        performance_grade = "-"
        performance_value = pending
        performance_state = no_state
        performance_limit = (
            "不得从一般机理推断确定改善幅度"
            if locale == "zh"
            else "Do not infer a definite improvement magnitude from a general mechanism"
        )
    rows.append(
        "| "
        + " | ".join(
            _clean_cell(value, 260)
            for value in (
                "预期性能改善" if locale == "zh" else "Expected performance improvement",
                performance_value,
                performance_state,
                _grade_label(performance_grade, locale) if performance_grade != "-" else no_grade,
                performance_limit,
            )
        )
        + " |"
    )

    for item in composition_items[:1]:
        composition_value = _value_with_unit(item) or pending
        rows.append(
            "| "
            + " | ".join(
                _clean_cell(value, 260)
                for value in (
                    "苯乙烯含量（聚合物组成参数）"
                    if locale == "zh"
                    else "Styrene content (Polymer composition parameter)",
                    composition_value,
                    direct_state if bool(_get(item, "numeric_evidence_eligible", False)) else candidate_state,
                    _grade_label(evidence_grade(item), locale),
                    (
                        "用于描述聚合物组成，不等同于官能化程度"
                        if locale == "zh"
                        else "Describes polymer composition; it is not functionalization degree"
                    ),
                )
            )
            + " |"
        )

    cited = deduplicate_evidence([
        item for item in (functional_item, coupling_item, direct_degree, performance[0] if performance else None, composition_items[0] if composition_items else None)
        if item is not None
    ])
    if locale == "zh":
        sources = ["", "#### 主要文献依据"]
        for item in cited[:5]:
            sources.append(
                f"- **参考文献：** {_source_label(item, locale)}；"
                f"**支持结论：** {_clean_cell(_finding(item, locale), 320)}"
            )
        note = "候选推荐和推断范围均需在同一材料、配方与测试条件下实验验证。"
    else:
        sources = ["", "#### Key Literature Basis"]
        for item in cited[:5]:
            sources.append(
                f"- **Source:** {_source_label(item, locale)}; "
                f"**Supported finding:** {_clean_cell(_finding(item, locale), 320)}"
            )
        note = "Candidate recommendations and inferred ranges require experiments under matched material, formulation, and test conditions."
    return "\n".join([heading, "", headers, *rows, "", note, *sources]).strip()



def _first_entity_candidate(pool: Any, prefix: str, locale: str, category: str = "") -> str:
    for item in _pool_items(pool):
        if category and category not in (_get(item, "evidence_categories", []) or []):
            continue
        for entity_id in (_get(item, "entity_ids", []) or []):
            if str(entity_id).startswith(prefix):
                return _localized_entity_label(str(entity_id), locale)
    return ""


def _filler_text_candidate(pool: Any, locale: str) -> str:
    for item in _pool_items(pool):
        if "filler_coupling" not in (_get(item, "evidence_categories", []) or []):
            continue
        text = str(_get(item, "evidence_text", "") or "").lower()
        if "silica" in text or "白炭黑" in text or "二氧化硅" in text:
            return (
                "白炭黑填料候选（用量、偶联剂比例待实验确定）"
                if locale == "zh"
                else "Silica-filler candidate (loading and coupling ratio require experiments)"
            )
    return ""


def _numeric_tokens(value: Any) -> set[str]:
    return set(re.findall(r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?", str(value or "")))


def _numbers_supported_by_items(value: Any, items: Iterable[Any]) -> bool:
    requested = _numeric_tokens(value)
    if not requested:
        return True
    supported: set[str] = set()
    for item in items:
        if not bool(_get(item, "numeric_evidence_eligible", False)):
            continue
        supported.update(_numeric_tokens(_get(item, "value", "")))
        supported.update(_numeric_tokens(_get(item, "evidence_text", "")))
    return requested.issubset(supported)


def sanitize_formula(formula: Any, report: Any, locale: str = "zh", pool: Any = None) -> Any:
    """Blank unsupported formula fields while preserving evidence-backed guidance."""
    if formula is None:
        return None
    coverage = dict(getattr(report, "coverage", {}) or {})
    covered = set(coverage.get("covered") or [])
    mode = str(getattr(report, "output_mode", "") or "")
    pending = "待实验确定" if locale == "zh" else "To be determined experimentally"

    structure_candidate = _first_entity_candidate(
        pool, "functionalization:", locale, "structure_modification"
    )
    filler_candidate = _first_entity_candidate(
        pool, "coupling:", locale, "filler_coupling"
    ) or _filler_text_candidate(pool, locale)
    candidate_prefix = "证据支持的候选：" if locale == "zh" else "Evidence-backed candidate: "

    if "structure_modification" not in covered:
        formula.recommended_functional_group = pending
        formula.recommended_degree = pending
    else:
        current = str(getattr(formula, "recommended_functional_group", "") or "").strip()
        current_resolution = resolve_scheme(current)
        current_supported = current_resolution.resolved and any(
            "structure_modification" in (_get(item, "evidence_categories", []) or [])
            and any(
                entity_matches(str(entity_id), current_resolution.entity_id)
                for entity_id in (_get(item, "entity_ids", []) or [])
            )
            for item in _pool_items(pool)
        )
        if not current_supported and structure_candidate:
            formula.recommended_functional_group = candidate_prefix + structure_candidate
        elif not current_supported:
            formula.recommended_functional_group = pending
    has_degree_evidence = any(
        "functionalization" in str(_get(item, "metric_name", "") or "").lower()
        and "degree" in str(_get(item, "metric_name", "") or "").lower()
        or "官能化程度" in str(_get(item, "metric_name", "") or "")
        for item in _pool_items(pool)
    )
    if mode != "evidence_formula" or not has_degree_evidence:
        formula.recommended_degree = pending
    if "filler_coupling" not in covered:
        formula.recommended_filler = pending
    else:
        current = str(getattr(formula, "recommended_filler", "") or "").strip().lower()
        filler_items = [
            item for item in _pool_items(pool)
            if "filler_coupling" in (_get(item, "evidence_categories", []) or [])
        ]
        if not _numbers_supported_by_items(current, filler_items):
            formula.recommended_filler = (
                candidate_prefix + filler_candidate if filler_candidate else pending
            )
        elif filler_candidate and current in {"", "unknown", "n/a", "数据不足", "待实验确定"}:
            formula.recommended_filler = candidate_prefix + filler_candidate
    if "performance_metrics" not in covered:
        formula.expected_performance = {
            key: pending for key in (getattr(formula, "target_properties", {}) or {})
        }
    else:
        qualitative = (
            "定性改善方向有文献证据，改善幅度待实验确定"
            if locale == "zh"
            else "The qualitative direction is evidence-backed; magnitude requires experiments"
        )
        targets = getattr(formula, "target_properties", {}) or {}
        expected = dict(getattr(formula, "expected_performance", {}) or {})
        placeholders = {"", "-", "unknown", "n/a", "data insufficient", "数据不足", "待实验确定"}
        performance_items = [
            item for item in _pool_items(pool)
            if "performance_metrics" in (_get(item, "evidence_categories", []) or [])
        ]
        formula.expected_performance = {
            key: (
                value
                if str(value or "").strip().lower() not in placeholders
                and _numbers_supported_by_items(value, performance_items)
                else qualitative
            )
            for key, value in ({**{key: "" for key in targets}, **expected}).items()
            if key != "-"
        } or {key: qualitative for key in targets}
    if "mechanism" not in covered:
        warning = (
            "机理与工艺证据不足，混炼和硫化参数需通过实验确定。"
            if locale == "zh"
            else "Mechanism and process evidence is incomplete; mixing and curing parameters require experiments."
        )
        formula.warnings = list(dict.fromkeys([*(getattr(formula, "warnings", []) or []), warning]))
    formula.warnings = list(
        dict.fromkeys([*(getattr(formula, "warnings", []) or []), *(getattr(report, "warnings", []) or [])])
    )
    return formula


def sanitize_comparison(table: Any, report: Any, locale: str = "zh") -> Any:
    """Prevent a partial or conflicted table from claiming global superiority."""
    if table is None:
        return None
    mode = str(getattr(report, "output_mode", "") or "")
    coverage = dict(getattr(report, "coverage", {}) or {})
    missing = list(coverage.get("missing") or [])
    conflicts = list(getattr(report, "scoped_conflicts", []) or [])
    if mode in {"one_sided_comparison", "comparison_guidance"}:
        if locale == "zh":
            table.summary = "当前仅完成已有证据维度的定性对比；" + (
                "缺少 " + "、".join(localize_requirement(value, locale) for value in missing) + " 的可比证据。" if missing else "其余维度待补充证据。"
            )
        else:
            table.summary = "This table compares only evidence-backed dimensions; " + (
                "comparable evidence is missing for "
                + ", ".join(localize_requirement(value, locale) for value in missing)
                + "."
                if missing
                else "other dimensions need evidence."
            )
    elif conflicts:
        table.summary = (
            "仅对无冲突且测试条件可比的维度进行比较；局部冲突指标不用于总体优劣判断。"
            if locale == "zh"
            else "Only non-conflicting dimensions with comparable test conditions are compared; scoped conflicts are excluded from global superiority claims."
        )
    return table
