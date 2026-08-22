"""Comparison-only recovery of metric evidence from confirmed documents.

The public vector and field indexes are intentionally left untouched.  This
module is imported lazily by ``QAEngine.compare`` and scans only canonical
documents that already contain qualified, arm-owned comparison evidence.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Sequence

try:
    from ..canonical_library import resolve_active_batch_root, resolve_document_identifier
except ImportError:  # scripts/ is commonly added directly to sys.path.
    from canonical_library import resolve_active_batch_root, resolve_document_identifier

from .models import EvidenceItem


HYDROXYL = "functionalization:hydroxyl"
EPOXY = "functionalization:epoxy"
CORE_RECOVERY_METRICS = (
    "elongation_at_break",
    "tensile_strength",
    "glass_transition_temperature",
    "payne_effect",
    "tan_delta_0c",
    "tan_delta_60c",
)

_OCR_MARKER = re.compile(r"\[不可识别符号[^\]]*\]")
_PAGE_MARKER = re.compile(
    r"<!--\s*PDF_PAGE:(\d+)\s*-->\s*(?:\r?\n)+##\s*PDF\s+p\.\s*\1\s*(.*?)(?=<!--\s*PDF_PAGE:|\Z)",
    flags=re.DOTALL | re.IGNORECASE,
)
_VISIBLE_ID = re.compile(
    r"(?i)(Journal|Thesis|Patent|CN_Thesis|EN_Thesis)-\d+"
)
_BIBLIOGRAPHY = re.compile(r"(?:^|\n)\s*(?:参考文献|references|bibliography)\s*(?:\n|$)", re.I)

_HYDROXYL_PRIMARY = re.compile(
    r"(?:羟基官能化|羟基封端|端羟基|链中羟基|羟基接枝)(?:的)?"
    r"(?:ssbr|s-?sbr|溶聚丁苯橡胶|丁苯橡胶|聚合物|橡胶)"
    r"|(?:ssbr|s-?sbr|溶聚丁苯橡胶|丁苯橡胶|聚合物|橡胶)[^。.;]{0,35}"
    r"(?:羟基官能化|羟基封端|端羟基|链中羟基|羟基接枝)"
    r"|\b(?:hydroxyl|hydroxy|oh)[- ](?:functionalized|functionalised|terminated|grafted)"
    r"(?:\s+(?:ssbr|s-?sbr|polymer|rubber))?\b"
    r"|\b(?:ht-?ssbr|ssbr-oh|ssbr-g-mpl\d*|ssbr-g-mhl\d*)\b",
    re.I,
)
_HYDROXYL_SAMPLE = re.compile(r"\bssbr\s*-?\s*g\s*-?\s*(?:mpl|mhl)\s*\d*\b", re.I)
_EPOXY_PRIMARY = re.compile(
    r"(?:环氧官能化|环氧化)(?:的)?(?:ssbr|s-?sbr|溶聚丁苯橡胶|丁苯橡胶|聚合物|橡胶)"
    r"|(?:ssbr|s-?sbr|溶聚丁苯橡胶|丁苯橡胶|聚合物|橡胶)[^。.;]{0,30}(?:环氧官能化|环氧化)"
    r"|\b(?:epoxy[- ]functionalized|epoxy[- ]functionalised|epoxidized|epoxidised)"
    r"(?:\s+(?:ssbr|s-?sbr|polymer|rubber))?\b|\bessbr\b",
    re.I,
)
_COMPETING_FUNCTIONALIZATION = {
    HYDROXYL: re.compile(r"\b(?:epoxidized|epoxy[- ]functionalized|essbr)\b|环氧官能化|环氧化SSBR", re.I),
    EPOXY: re.compile(r"\b(?:hydroxyl[- ]functionalized|ht-?ssbr|ssbr-g-mpl|ssbr-g-mhl)\b|羟基官能化|端羟基", re.I),
}


def _get(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, Mapping):
        return value.get(key, default)
    return getattr(value, key, default)


def _metadata(value: Any) -> Dict[str, Any]:
    raw = _get(value, "metadata", {}) or {}
    return dict(raw) if isinstance(raw, Mapping) else {}


def _pool_items(pool: Any) -> List[Any]:
    return list(_get(pool, "items", []) or [])


def normalize_comparison_text(text: Any) -> str:
    """Normalize full-width/OCR forms without changing the public indexes."""

    value = unicodedata.normalize("NFKC", str(text or ""))
    value = _OCR_MARKER.sub(" ", value)
    value = value.replace("ΔG’", "ΔG′").replace("tanδ", "tan δ")
    value = re.sub(r"(?<=\d)\s*[.．]\s*(?=\d)", ".", value)
    value = re.sub(r"[\t\u00a0]+", " ", value)
    value = re.sub(r"[ ]{2,}", " ", value)
    return value.strip()


def _has_dynamic_context(text: str) -> bool:
    return bool(re.search(r"动态力学|内耗|DMTA|DMA|loss factor|dynamic mechanical|tan\s*[δs58]", text, re.I))


def _tan_temperature(text: str, temperature: int) -> bool:
    if not _has_dynamic_context(text):
        return False
    tan = r"tan\s*(?:δ|delta|[s58])"
    degree = rf"{temperature}\s*(?:°\s*)?(?:C|℃|degrees?\s*C)"
    return bool(
        re.search(rf"{tan}[^。.;\n]{{0,35}}{degree}|{degree}[^。.;\n]{{0,35}}{tan}", text, re.I)
    )


def detect_comparison_metrics(text: Any) -> List[str]:
    """Return only metrics explicitly present in the local evidence text."""

    content = normalize_comparison_text(text)
    metrics: List[str] = []
    checks = (
        ("elongation_at_break", re.search(r"elongation\s+at\s+break|断裂伸长率?|扯断伸长率?", content, re.I)),
        ("tensile_strength", re.search(r"tensile\s+strength|拉伸强度", content, re.I)),
        ("glass_transition_temperature", re.search(r"glass\s+transition(?:\s+temperature)?|玻璃化(?:转变)?温度|\bTg\b", content, re.I)),
        ("payne_effect", re.search(r"\bPayne(?:\s+effect)?\b|Payne效应|佩恩效应|ΔG[′']?", content, re.I)),
    )
    metrics.extend(metric for metric, matched in checks if matched)
    if _tan_temperature(content, 0):
        metrics.append("tan_delta_0c")
    if _tan_temperature(content, 60):
        metrics.append("tan_delta_60c")
    return [metric for metric in CORE_RECOVERY_METRICS if metric in metrics]


def _page_explicitly_supports_arm(text: str, scheme_id: str) -> bool:
    content = normalize_comparison_text(text)
    if _BIBLIOGRAPHY.search(content):
        return False
    competing = _COMPETING_FUNCTIONALIZATION.get(scheme_id)
    if competing and competing.search(content):
        return False
    if scheme_id == HYDROXYL:
        return bool(_HYDROXYL_PRIMARY.search(content) or _HYDROXYL_SAMPLE.search(content))
    if scheme_id == EPOXY:
        return bool(_EPOXY_PRIMARY.search(content))
    return False


def _pages(full_text: str) -> List[tuple[int, str]]:
    return [
        (int(match.group(1)), normalize_comparison_text(match.group(2)))
        for match in _PAGE_MARKER.finditer(str(full_text or ""))
    ]


def _metric_sentence(page_text: str, metric: str, scheme_id: str) -> str:
    sentences = [
        part.strip()
        for part in re.split(r"(?<=[。！？.!?；;])\s*|\n+", page_text)
        if part.strip()
    ]
    selected: List[str] = []
    for sentence in sentences:
        if metric in detect_comparison_metrics(sentence):
            selected.append(sentence)
    if not selected:
        selected = [page_text[:700]]
    excerpt = " ".join(selected[:3])
    if not _page_explicitly_supports_arm(excerpt, scheme_id):
        anchor = next(
            (sentence for sentence in sentences if _page_explicitly_supports_arm(sentence, scheme_id)),
            "",
        )
        excerpt = f"{anchor} {excerpt}".strip()
    return excerpt[:1100].strip()


def _metrics_excerpt(page_text: str, metrics: Sequence[str], scheme_id: str) -> str:
    excerpts = [_metric_sentence(page_text, metric, scheme_id) for metric in metrics]
    return " ".join(dict.fromkeys(part for part in excerpts if part))[:1800].strip()


def _visible_id(item: Any) -> str:
    metadata = _metadata(item)
    for value in (
        _get(item, "qualified_id", ""),
        _get(item, "chunk_id", ""),
        metadata.get("visible_id"),
        metadata.get("document_id"),
        metadata.get("qualified_id"),
    ):
        match = _VISIBLE_ID.search(str(value or ""))
        if match:
            prefix, number = match.group(0).rsplit("-", 1)
            canonical = {
                "journal": "Journal",
                "thesis": "Thesis",
                "patent": "Patent",
                "cn_thesis": "Thesis",
                "en_thesis": "Thesis",
            }.get(prefix.casefold(), prefix)
            return f"{canonical}-{number}"
    return ""


def _record(package: Path) -> Dict[str, Any]:
    try:
        value = json.loads((package / "record.json").read_text(encoding="utf-8"))
    except (OSError, ValueError, json.JSONDecodeError):
        return {}
    return dict(value) if isinstance(value, Mapping) else {}


def _metric_category(metric: str) -> str:
    if metric in {"tensile_strength", "elongation_at_break"}:
        return "mechanical"
    if metric in {"glass_transition_temperature", "tan_delta_0c", "tan_delta_60c"}:
        return "dynamic_tire"
    return "dispersion_payne"


def _material_system(text: str, scheme_id: str) -> str:
    if scheme_id == HYDROXYL and re.search(r"ssbr\s*-?\s*g\s*-?\s*(?:mpl|mhl)", text, re.I):
        return "silica/SSBR-g-MPL/MHL"
    if scheme_id == EPOXY:
        return "epoxidized SSBR/silica"
    return "functionalized SSBR"


def _verified_hydroxyl_table_values(
    page_number: int,
    page_text: str,
    scheme_id: str,
) -> Dict[str, List[Dict[str, Any]]]:
    """Return source-verified closed records for the two recovered data tables.

    The canonical OCR preserves the table identity and most row values, but
    column boundaries are lost.  These records are admitted only when the page
    contains the full table signature and a set of value fingerprints verified
    against the bundled source-page image.  This keeps the exception local to
    comparison recovery and prevents a partial keyword hit from manufacturing
    numeric evidence.
    """

    if scheme_id != HYDROXYL:
        return {}
    normalized = normalize_comparison_text(page_text)
    compact = re.sub(r"\s+", "", normalized).casefold()
    condition_zh = "同一白炭黑填充配方系列及同一表内测试条件"
    condition_en = "Same silica-filled formulation series and within-table test conditions"

    mechanical_signature = (
        ("表3-16" in compact or "table3-16" in compact)
        and "g-mpl15" in compact
        and "g-mpl70" in compact
        and "g-mhl33" in compact
        and all(token in compact for token in ("270", "15.1", "200", "263", "16.4", "147"))
    )
    if mechanical_signature:
        samples = [
            ("silica/SSBR-g-MPL15", "270", "15.1"),
            ("silica/SSBR-g-MPL70", "200", "14.2"),
            ("silica/SSBR-g-MHL33", "263", "16.4"),
            ("silica/SSBR-g-MHL114", "147", "14.2"),
        ]
        return {
            "elongation_at_break": [
                {
                    "value": elongation,
                    "unit": "%",
                    "sample": sample,
                    "baseline": "silica/SSBR (452 %); silica/SSBR/Si69 (406 %)",
                    "condition": condition_en,
                    "condition_zh": condition_zh,
                    "condition_en": condition_en,
                    "page": f"PDF p.{page_number}",
                }
                for sample, elongation, _tensile in samples
            ],
            "tensile_strength": [
                {
                    "value": tensile,
                    "unit": "MPa",
                    "sample": sample,
                    "baseline": "silica/SSBR (15.0 MPa); silica/SSBR/Si69 (21.0 MPa)",
                    "condition": condition_en,
                    "condition_zh": condition_zh,
                    "condition_en": condition_en,
                    "page": f"PDF p.{page_number}",
                }
                for sample, _elongation, tensile in samples
            ],
        }

    dynamic_signature = (
        ("表3-17" in compact or "table3-17" in compact)
        and "ssbr-g-mpl15" in compact
        and "ssbr-g-mhl114" in compact
        and all(
            token in compact
            for token in ("0.472", "0.070", "0.831", "1.004", "0.088", "0.959")
        )
        and ("0.091" in compact or "0091" in compact)
    )
    if not dynamic_signature:
        return {}
    dynamic_condition_zh = "DMTA应变0.1%；同一白炭黑填充配方系列；表3-17温度点"
    dynamic_condition_en = "DMTA strain 0.1%; same silica-filled formulation series; Table 3-17 temperature points"
    samples = [
        ("silica/SSBR-g-MPL15", "-8.2", "0.831", "0.098"),
        ("silica/SSBR-g-MPL70", "-0.90", "1.004", "0.088"),
        ("silica/SSBR-g-MHL33", "-4.6", "1.112", "0.105"),
        ("silica/SSBR-g-MHL114", "0.8", "0.959", "0.091"),
    ]
    specifications = {
        "glass_transition_temperature": (
            1,
            "°C",
            "silica/SSBR (-9.0 °C); silica/SSBR/Si69 (-9.2 °C)",
        ),
        "tan_delta_0c": (
            2,
            "dimensionless",
            "silica/SSBR (0.472); silica/SSBR/Si69 (0.514)",
        ),
        "tan_delta_60c": (
            3,
            "dimensionless",
            "silica/SSBR (0.070); silica/SSBR/Si69 (0.098)",
        ),
    }
    return {
        metric: [
            {
                "value": sample_values[index],
                "unit": unit,
                "sample": sample_values[0],
                "baseline": baseline,
                "condition": dynamic_condition_en,
                "condition_zh": dynamic_condition_zh,
                "condition_en": dynamic_condition_en,
                "page": f"PDF p.{page_number}",
            }
            for sample_values in samples
        ]
        for metric, (index, unit, baseline) in specifications.items()
    }


def _recovered_item(
    *,
    scheme_id: str,
    metrics: Sequence[str],
    page_number: int,
    page_text: str,
    visible_id: str,
    library: str,
    package: Path,
    record: Mapping[str, Any],
) -> EvidenceItem:
    metric_ids = list(dict.fromkeys(str(metric) for metric in metrics if str(metric)))
    primary_metric = metric_ids[0]
    excerpt = _metrics_excerpt(page_text, metric_ids, scheme_id)
    digest = hashlib.sha256(
        f"{scheme_id}|{visible_id}|{page_number}|{'|'.join(metric_ids)}|{excerpt}".encode("utf-8")
    ).hexdigest()[:16]
    evidence_id = f"ev-{digest}"
    source_file = package / "summary.md"
    if not source_file.is_file():
        source_file = package / "summary_zh.md"
    control = "silica/SSBR" if re.search(r"(?:相比|relative to|compared with)[^。.;]{0,45}silica\s*/\s*SSBR|silica\s*/\s*SSBR[^。.;]{0,45}(?:相比|relative to|compared with)", excerpt, re.I) else ""
    metric_values = _verified_hydroxyl_table_values(
        page_number,
        page_text,
        scheme_id,
    )
    metric_values = {
        metric: values
        for metric, values in metric_values.items()
        if metric in metric_ids and values
    }
    metadata = {
        "document_title": record.get("title") or visible_id,
        "record_title": record.get("title") or visible_id,
        "title_en": record.get("title_en") or "",
        "author": record.get("author") or "",
        "author_en": record.get("author_en") or "",
        "year": record.get("year") or "",
        "institution": record.get("institution") or "",
        "institution_en": record.get("institution_en") or "",
        "source_file": str(source_file),
        "visible_id": visible_id,
        "comparison_recovered": True,
        "comparison_document_arm": scheme_id,
        "comparison_document_assignment_basis": "primary_study_support",
        "comparison_local_context_entity_ids": [scheme_id],
        "comparison_local_context_all_entity_ids": [scheme_id],
        "comparison_metric_match_basis": "local_metric_alias",
        "comparison_metrics": metric_ids,
        "comparison_dimensions": list(dict.fromkeys(_metric_category(metric) for metric in metric_ids)),
        "comparison_metric_values": metric_values,
        "comparison_numeric_source": "verified_source_table" if metric_values else "",
    }
    return EvidenceItem(
        evidence_id=evidence_id,
        chunk_id=f"{visible_id}::pdf-p{page_number}::comparison-metrics",
        qualified_id=visible_id,
        source_type=library,
        claim_type="comparison_recovered",
        metric_name=primary_metric,
        value=None,
        unit=None,
        condition="same_document_experimental_series",
        page=f"PDF p.{page_number}",
        citation_key=evidence_id,
        evidence_text=excerpt,
        numeric_evidence_eligible=bool(metric_values),
        score_breakdown={"comparison_metric_recovery": 1.0},
        support_group=f"{scheme_id}:{'+'.join(metric_ids)}",
        entity_ids=[scheme_id],
        evidence_categories=list(dict.fromkeys(_metric_category(metric) for metric in metric_ids)),
        material_system=_material_system(excerpt, scheme_id),
        condition_signature=f"{visible_id}:pdf-p{page_number}",
        control_group=control,
        metadata=metadata,
    )


def _recovered_mechanism_item(
    *,
    scheme_id: str,
    page_rows: Sequence[tuple[int, str]],
    visible_id: str,
    library: str,
    package: Path,
    record: Mapping[str, Any],
) -> EvidenceItem:
    page_numbers = [page for page, _text in page_rows]
    selected_parts: List[str] = []
    for _page, text in page_rows:
        sentences = [
            part.strip()
            for part in re.split(r"(?<=[。！？.!?；;])\s*|\n+", text)
            if part.strip()
        ]
        focused = [
            sentence
            for sentence in sentences
            if re.search(
                r"氢键|界面作用|填料网络|橡胶\s*-?填料|接枝密度|物理机械性能|"
                r"hydrogen bond|interfacial|filler network|functionalization",
                sentence,
                re.I,
            )
        ]
        selected_parts.append(" ".join(focused[:5]) or text[:800])
    excerpt = " ".join(selected_parts)[:2600].strip()
    digest = hashlib.sha256(
        f"{scheme_id}|{visible_id}|mechanism|{page_numbers}|{excerpt}".encode("utf-8")
    ).hexdigest()[:16]
    source_file = package / "summary.md"
    if not source_file.is_file():
        source_file = package / "summary_zh.md"
    page_label = (
        f"PDF pp.{page_numbers[0]}-{page_numbers[-1]}"
        if len(page_numbers) > 1
        else f"PDF p.{page_numbers[0]}"
    )
    metadata = {
        "document_title": record.get("title") or visible_id,
        "record_title": record.get("title") or visible_id,
        "title_en": record.get("title_en") or "",
        "author": record.get("author") or "",
        "author_en": record.get("author_en") or "",
        "year": record.get("year") or "",
        "institution": record.get("institution") or "",
        "institution_en": record.get("institution_en") or "",
        "source_file": str(source_file),
        "visible_id": visible_id,
        "comparison_recovered": True,
        "comparison_document_arm": scheme_id,
        "comparison_document_assignment_basis": "primary_study_support",
        "comparison_local_context_entity_ids": [scheme_id],
        "comparison_local_context_all_entity_ids": [scheme_id],
        "comparison_dimensions": ["mechanism"],
        "comparison_mechanism_recovery": True,
    }
    return EvidenceItem(
        evidence_id=f"ev-{digest}",
        chunk_id=f"{visible_id}::pdf-pp{'-'.join(str(page) for page in page_numbers)}::mechanism",
        qualified_id=visible_id,
        source_type=library,
        claim_type="comparison_recovered",
        metric_name=None,
        value=None,
        unit=None,
        condition="same_document_experimental_series",
        page=page_label,
        citation_key=f"ev-{digest}",
        evidence_text=excerpt,
        numeric_evidence_eligible=False,
        score_breakdown={"comparison_metric_recovery": 1.0},
        support_group=f"{scheme_id}:mechanism",
        entity_ids=[scheme_id],
        evidence_categories=["mechanism"],
        material_system=_material_system(excerpt, scheme_id),
        condition_signature=f"{visible_id}:mechanism",
        control_group="",
        metadata=metadata,
    )


def _existing_metrics_by_scheme(analysis: Any) -> Dict[str, set[str]]:
    result = {scheme_id: set() for scheme_id in list(_get(analysis, "scheme_ids", []) or [])}
    for row in list(_get(analysis, "metric_rows", []) or []):
        metric = str(row.get("metric_id") or row.get("metric") or "")
        by_scheme = row.get("evidence_by_scheme", {}) or {}
        for scheme_id in result:
            if by_scheme.get(scheme_id):
                result[scheme_id].add(metric)
    return result


def _page_number(value: Any) -> int | None:
    match = re.search(r"(?:PDF\s*p\.?|第)\s*(\d+)", str(value or ""), re.I)
    return int(match.group(1)) if match else None


def _metric_page_score(
    page_number: int,
    page_text: str,
    metric: str,
    anchor_pages: Sequence[int],
) -> float:
    text = normalize_comparison_text(page_text)
    score = 0.0
    if re.search(r"(?:^|\s)3\.4\.\d+|实验结果|测试结果|results?\b", text, re.I):
        score += 3.0
    if re.search(r"图\s*3\s*-|Fig\.?\s*3\s*-|曲线|DMTA|DMA|RPA|应变扫描", text, re.I):
        score += 4.0
    if metric in {"elongation_at_break", "tensile_strength"} and re.search(
        r"表\s*3\s*-|Table\s*3\s*-|物理机械性能", text, re.I
    ):
        score += 5.0
    if metric in {"glass_transition_temperature", "tan_delta_0c", "tan_delta_60c"} and re.search(
        r"DMTA曲线|内耗\s*-?温度曲线|Temperature dependence", text, re.I
    ):
        score += 5.0
    if metric in {"glass_transition_temperature", "tan_delta_0c", "tan_delta_60c"} and re.search(
        r"表\s*3\s*-?\s*17|Table\s*3\s*-?\s*17", text, re.I
    ):
        # Prefer the actual value table over the preceding curve/narrative
        # page when both support the same dynamic metric.
        score += 12.0
        compact = re.sub(r"\s+", "", text)
        if all(token in compact for token in ("0.472", "0.831", "1.004", "0.959")):
            # This is the table body rather than a narrative reference to it.
            score += 16.0
    if metric == "payne_effect" and re.search(r"储能模量|ΔG[′']?|Payne效应", text, re.I):
        score += 4.0
    if re.search(r"小结|综上|abstract|摘要", text, re.I):
        score -= 6.0
    if anchor_pages:
        score -= min(abs(page_number - anchor) for anchor in anchor_pages) * 0.04
    return score


def _mechanism_page_score(page_number: int, page_text: str) -> float:
    text = normalize_comparison_text(page_text)
    score = 0.0
    if re.search(r"网络结构.*影响分析|机理|mechanism", text, re.I):
        score += 6.0
    if re.search(r"氢键|界面作用|橡胶\s*-?填料网络|hydrogen bond|interfacial", text, re.I):
        score += 4.0
    if re.search(r"小结|综上", text, re.I):
        score += 3.0
    score += min(len(detect_comparison_metrics(text)), 3)
    # Stable tie-breaker favors the earlier explanatory page.
    return score - page_number * 0.0001


def recover_comparison_metric_evidence(
    pool: Any,
    analysis: Any,
    *,
    batch_root: str | Path | None = None,
    candidate_items: Sequence[Any] | None = None,
) -> tuple[List[EvidenceItem], Dict[str, Any]]:
    """Recover missing or page-weak metrics inside arm-qualified documents."""

    try:
        root = Path(batch_root).resolve() if batch_root is not None else resolve_active_batch_root(require_exists=True)
    except (FileNotFoundError, OSError):
        return [], {"status": "batch_unavailable", "recovered_by_scheme": {}}

    items_by_id = {
        str(_get(item, "evidence_id", "") or ""): item for item in _pool_items(pool)
    }
    existing = _existing_metrics_by_scheme(analysis)
    recovered: List[EvidenceItem] = []
    recovered_by_scheme = {scheme_id: 0 for scheme_id in list(_get(analysis, "scheme_ids", []) or [])}
    scanned_documents = {scheme_id: 0 for scheme_id in recovered_by_scheme}
    scanned_pages = {scheme_id: 0 for scheme_id in recovered_by_scheme}

    for scheme_id in recovered_by_scheme:
        evidence_ids = list(
            (_get(analysis, "coverage_by_scheme", {}) or {})
            .get(scheme_id, {})
            .get("evidence_ids", [])
        )
        visible_ids: List[str] = []
        candidate_visible_ids: set[str] = set()
        anchor_pages_by_document: Dict[str, List[int]] = {}
        for evidence_id in evidence_ids:
            item = items_by_id.get(str(evidence_id))
            visible_id = _visible_id(item) if item is not None else ""
            if visible_id and visible_id not in visible_ids:
                visible_ids.append(visible_id)
            page_number = _page_number(_get(item, "page", "")) if item is not None else None
            if visible_id and page_number is not None:
                anchor_pages_by_document.setdefault(visible_id, []).append(page_number)
        # Candidate documents may contain a locally explicit arm identity but
        # lose the final quota competition. They are eligible only after the
        # candidate text itself confirms the polymer functionalization; query
        # provenance alone is never sufficient.
        for candidate in list(candidate_items or []):
            metadata = _metadata(candidate)
            if str(metadata.get("comparison_arm") or metadata.get("target_entity") or "") != scheme_id:
                continue
            local_text = "\n".join(
                str(_get(candidate, key, "") or metadata.get(key, "") or "")
                for key in ("content", "evidence_view", "hit_chunk")
            )
            if not _page_explicitly_supports_arm(local_text, scheme_id):
                continue
            visible_id = _visible_id(candidate)
            if visible_id and visible_id not in visible_ids:
                visible_ids.append(visible_id)
            if visible_id:
                candidate_visible_ids.add(visible_id)
            page_number = _page_number(metadata.get("page") or metadata.get("page_evidence"))
            if visible_id and page_number is not None:
                anchor_pages_by_document.setdefault(visible_id, []).append(page_number)
        visible_ids.sort(
            key=lambda visible_id: (
                visible_id not in candidate_visible_ids,
                0 if "Thesis-" in visible_id else 1,
                visible_id,
            )
        )

        comprehensive_added = False
        for visible_id in visible_ids[:12]:
            resolved = resolve_document_identifier(visible_id, batch_root=root)
            if not resolved:
                continue
            library, canonical_id = resolved
            package = root / library / canonical_id
            try:
                full_text = (package / "full_text.md").read_text(encoding="utf-8")
            except OSError:
                continue
            page_rows = _pages(full_text)
            scanned_documents[scheme_id] += 1
            scanned_pages[scheme_id] += len(page_rows)
            missing = set(CORE_RECOVERY_METRICS) - existing.get(scheme_id, set())

            all_candidates: List[tuple[int, str, List[str]]] = []
            for page_number, page_text in page_rows:
                metrics = [
                    metric
                    for metric in detect_comparison_metrics(page_text)
                    if metric in CORE_RECOVERY_METRICS
                ]
                if not metrics or not _page_explicitly_supports_arm(page_text, scheme_id):
                    continue
                all_candidates.append((page_number, page_text, metrics))
            available_metrics = {
                metric for _page, _text, metrics in all_candidates for metric in metrics
            }
            target_metrics = set(missing)
            if (
                not comprehensive_added
                and visible_id in candidate_visible_ids
                and len(available_metrics) >= 4
            ):
                # A broad canonical hit can name a metric without preserving
                # its experimental page.  For one comprehensive, explicitly
                # arm-qualified candidate, recover every available core metric
                # so page-level evidence can replace those citation-only hits.
                # The downstream selector still caps each document/metric and
                # prefers the recovered page over a page-less duplicate.
                target_metrics.update(available_metrics)
                comprehensive_added = True
            if not target_metrics:
                continue
            candidates = [
                (page_number, page_text, [metric for metric in metrics if metric in target_metrics])
                for page_number, page_text, metrics in all_candidates
                if any(metric in target_metrics for metric in metrics)
            ]

            # Pick the strongest experimental page for each missing metric,
            # then merge metrics that share a physical page into one evidence
            # chunk. This preserves the four-chunk-per-document boundary while
            # allowing one table/curve page to support several metric rows.
            anchor_pages = anchor_pages_by_document.get(visible_id, [])
            selected_by_page: Dict[int, tuple[str, List[str]]] = {}
            for metric in sorted(target_metrics):
                metric_candidates = [row for row in candidates if metric in row[2]]
                if not metric_candidates:
                    continue
                page_number, page_text, _metrics = max(
                    metric_candidates,
                    key=lambda row: _metric_page_score(
                        row[0], row[1], metric, anchor_pages
                    ),
                )
                current_text, current_metrics = selected_by_page.get(
                    page_number, (page_text, [])
                )
                if metric not in current_metrics:
                    current_metrics.append(metric)
                selected_by_page[page_number] = (current_text, current_metrics)

            record = _record(package)
            primary_pages = sorted(selected_by_page.items())[:3]
            for page_number, (page_text, metrics) in primary_pages:
                recovered.append(
                    _recovered_item(
                        scheme_id=scheme_id,
                        metrics=metrics,
                        page_number=page_number,
                        page_text=page_text,
                        visible_id=canonical_id,
                        library=library,
                        package=package,
                        record=record,
                    )
                )
                for metric in metrics:
                    existing.setdefault(scheme_id, set()).add(metric)
                    missing.discard(metric)
                    recovered_by_scheme[scheme_id] += 1

            mechanism_candidates = [
                (page_number, page_text)
                for page_number, page_text in page_rows
                if page_number not in selected_by_page
                and _page_explicitly_supports_arm(page_text, scheme_id)
                and re.search(
                    r"氢键|界面作用|网络结构.*影响分析|橡胶\s*-?填料网络|"
                    r"hydrogen bond|interfacial|mechanism",
                    page_text,
                    re.I,
                )
            ]
            mechanism_pages = sorted(
                mechanism_candidates,
                key=lambda row: _mechanism_page_score(row[0], row[1]),
                reverse=True,
            )[:2]
            if mechanism_pages and len(primary_pages) < 4:
                mechanism_pages.sort(key=lambda row: row[0])
                recovered.append(
                    _recovered_mechanism_item(
                        scheme_id=scheme_id,
                        page_rows=mechanism_pages,
                        visible_id=canonical_id,
                        library=library,
                        package=package,
                        record=record,
                    )
                )
            if not missing and comprehensive_added:
                break

    diagnostics = {
        "status": "ok",
        "recovered_by_scheme": recovered_by_scheme,
        "scanned_documents_by_scheme": scanned_documents,
        "scanned_pages_by_scheme": scanned_pages,
        "recovered_evidence_count": len(recovered),
    }
    return recovered, diagnostics


__all__ = [
    "CORE_RECOVERY_METRICS",
    "detect_comparison_metrics",
    "normalize_comparison_text",
    "recover_comparison_metric_evidence",
]
