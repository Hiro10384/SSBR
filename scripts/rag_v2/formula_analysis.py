"""Locale-neutral evidence analysis and resilient rendering for formula design."""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any, Dict, Iterable, List, Sequence, Tuple

from .domain_ontology import entity_ids_in_text


FORMULA_ANALYSIS_SCHEMA_VERSION = "ssbr-formula-analysis-v2"

_ENTITY_LABELS = {
    "functionalization:amino": ("氨基官能化 SSBR", "amino-functionalized SSBR"),
    "functionalization:epoxy": ("环氧官能化 SSBR（ESSBR）", "epoxy-functionalized SSBR (ESSBR)"),
    "functionalization:carboxyl": ("羧基官能化 SSBR", "carboxyl-functionalized SSBR"),
    "functionalization:hydroxyl": ("羟基官能化 SSBR", "hydroxyl-functionalized SSBR"),
    "functionalization:siloxane": ("硅氧烷/烷氧基硅烷官能化 SSBR", "siloxane/alkoxysilane-functionalized SSBR"),
    "functionalization:dual_end": ("双端官能化 SSBR", "dual-end-functionalized SSBR"),
    "coupling:tespt": ("TESPT（Si69）偶联体系", "TESPT (Si69) coupling system"),
    "coupling:tespd": ("TESPD 偶联体系", "TESPD coupling system"),
    "coupling:si363": ("Si363 偶联体系", "Si363 coupling system"),
    "coupling:silane": ("硅烷偶联体系", "silane coupling system"),
    "baseline:no_coupling": ("无偶联剂对照", "no-coupling-agent baseline"),
}

_GENERIC_VALUES = {
    "",
    "-",
    "n/a",
    "not reported",
    "unknown",
    "silica",
    "filler",
    "coupling agent",
    "functional group",
    "白炭黑",
    "填料",
    "偶联剂",
    "官能团",
}

_CATEGORICAL_METRICS = {
    "silica",
    "filler",
    "coupling agent",
    "coupling_agent",
    "functional group",
    "functional_group",
    "reagent",
    "method",
}

_CONDITION_METRICS = {
    "temperature",
    "time",
    "pressure",
    "mixing/cure condition",
    "mixing condition",
    "cure condition",
}

_TARGET_KEYS = ("wet_grip", "rolling_resistance")

_FORMULA_NUMERIC_RE = re.compile(
    r"(?<![A-Za-z0-9])"
    r"(?P<number>[-+]?\d+(?:\.\d+)?(?:\s*[-–—~]\s*[-+]?\d+(?:\.\d+)?)?)"
    r"\s*(?P<unit>wt%|mol%|phr|%|kpa|mpa|pa|°c|℃|degc|c|min|h|nm|g|kg)?",
    re.IGNORECASE,
)


def _get(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, dict):
        return value.get(key, default)
    return getattr(value, key, default)


def _items(pool: Any) -> List[Any]:
    if isinstance(pool, dict):
        return list(pool.get("items", []) or [])
    return list(getattr(pool, "items", []) or [])


def _clean(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def _metadata(item: Any) -> Dict[str, Any]:
    return dict(_get(item, "metadata", {}) or {})


def _source_id(item: Any) -> str:
    metadata = _metadata(item)
    return _clean(
        _get(item, "qualified_id", "")
        or metadata.get("qualified_id")
        or metadata.get("sample_id")
        or metadata.get("document_title")
    )


def _source_title(item: Any) -> str:
    metadata = _metadata(item)
    return _clean(
        metadata.get("document_title")
        or metadata.get("paper_title")
        or metadata.get("title")
        or _get(item, "qualified_id", "")
        or "Source literature"
    )


def _entity_ids(item: Any, text: str) -> List[str]:
    tagged = list(_get(item, "entity_ids", []) or [])
    tagged.extend(entity_ids_in_text(text, include_ancestors=False))
    return list(dict.fromkeys(str(value) for value in tagged if str(value).strip()))


def _material_family(item: Any, text: str) -> str:
    metadata = _metadata(item)
    material = " ".join(
        [
            _clean(_get(item, "material_system", "")),
            _clean(metadata.get("material_system")),
            _clean(metadata.get("polymer_type")),
            _source_title(item),
            text[:900],
        ]
    ).casefold()
    has_ssbr = bool(re.search(r"\bssbr\b|solution[- ]polymerized styrene|溶聚丁苯", material))
    has_blend = bool(re.search(r"\bssbr\s*[/+\-]\s*(?:br|nr)\b|ssbr.{0,12}(?:blend|共混)", material))
    has_cross_material = bool(
        re.search(r"natural rubber|\bnr\b|天然橡胶", material)
        and not has_ssbr
    )
    if has_blend:
        return "ssbr_blend"
    if has_ssbr:
        return "ssbr"
    if has_cross_material:
        return "cross_material"
    return "unknown"


def _grade(item: Any, text: str, material_family: str) -> Tuple[str, str]:
    if material_family == "cross_material":
        return "C", "high"
    if material_family not in {"ssbr", "ssbr_blend"}:
        return "C", "high"
    condition = _clean(_get(item, "condition", "") or _get(item, "condition_signature", ""))
    formulation = _clean(_get(item, "formulation_id", ""))
    has_test_context = bool(
        condition
        or re.search(r"tan\s*[δd]|payne|tensile|rolling resistance|wet[- ]?(?:grip|skid)|测试|应变|滚动阻力|湿滑", text, re.I)
    )
    if has_test_context and formulation:
        return "A", "low"
    return "B", "medium"


def _numeric_values(value: Any) -> List[float]:
    return [float(token) for token in re.findall(r"[-+]?\d+(?:\.\d+)?", str(value or ""))]


def _normalized_unit(item: Any) -> str:
    unit = _clean(_get(item, "normalized_unit", "") or _get(item, "unit", "")).casefold()
    unit = unit.replace("℃", "degc").replace("°c", "degc").replace("degrees c", "degc")
    return unit


def _parameter_id(item: Any, text: str) -> str:
    metric = _clean(_get(item, "metric_name", "")).casefold()
    unit = _normalized_unit(item)
    lowered = text.casefold()
    if re.search(r"epoxidation degree|functionalization degree|官能化(?:程|度)|环氧化程度", lowered):
        return "functionalization_degree"
    if "styrene" in metric or "styrene content" in lowered or "苯乙烯含量" in lowered:
        return "styrene_content"
    if (
        re.search(r"coupling(?: agent)? (?:loading|content|dosage)|偶联剂(?:用量|含量|份数)", lowered)
        or "coupling loading" in metric
    ) and unit in {"phr", "%", "wt%", "mol%"}:
        return "coupling_agent_loading"
    if (
        re.search(r"(?:silica|filler) (?:loading|content)|白炭黑(?:用量|含量|份数)|填料(?:用量|含量|份数)", lowered)
        or "filler loading" in metric
    ) and unit in {"phr", "%", "wt%"}:
        return "filler_loading"
    if "functionalization degree" in metric and unit in {"%", "wt%", "mol%"}:
        return "functionalization_degree"
    return ""


def _valid_numeric(item: Any, text: str, parameter_id: str) -> bool:
    metric = _clean(_get(item, "metric_name", "")).casefold()
    value = _clean(_get(item, "value", ""))
    if not bool(_get(item, "numeric_evidence_eligible", False)):
        return False
    if not value or value.casefold() in _GENERIC_VALUES or not _numeric_values(value):
        return False
    if metric in _CATEGORICAL_METRICS or metric in _CONDITION_METRICS:
        return bool(parameter_id)
    lowered = text.casefold()
    if metric in {"tensile strength", "tensile_strength"}:
        return bool(re.search(r"tensile strength|拉伸强度", lowered))
    if "tan" in metric and ("delta" in metric or "δ" in metric):
        return bool(re.search(r"tan\s*[δd]|tan\s*delta", lowered, re.I))
    return bool(parameter_id)


def _target_support(text: str, item: Any) -> Dict[str, str]:
    lowered = text.casefold()
    metric = _clean(_get(item, "metric_name", "")).casefold()
    value = _clean(_get(item, "value", ""))
    has_direction = bool(
        value
        or re.search(r"improv|increase|decrease|reduce|lower|higher|enhanc|提高|改善|降低|增大|减小|较高|较低", lowered)
    )
    support: Dict[str, str] = {}
    direct_wet = bool(re.search(r"wet[- ]?(?:grip|skid|traction)|湿地抓地|抗湿滑|湿滑", lowered))
    ice_only = bool(re.search(r"ice traction|冰面|冰地", lowered)) and not direct_wet
    wet_proxy = bool(
        not ice_only
        and has_direction
        and re.search(r"tan\s*[δd]|tan\s*delta", lowered, re.I)
        and re.search(r"(?:at|@)?\s*(?<!\d)0\s*(?:°?c|℃)|(?<!\d)0\s*(?:°?c|℃).{0,30}tan", lowered)
    )
    direct_roll = bool(re.search(r"rolling resistance|滚动阻力|滚阻", lowered))
    roll_proxy = bool(
        has_direction
        and re.search(r"tan\s*[δd]|tan\s*delta", lowered, re.I)
        and re.search(r"(?:at|@)?\s*(?<!\d)60\s*(?:°?c|℃)|(?<!\d)60\s*(?:°?c|℃).{0,30}tan", lowered)
    )
    if direct_wet:
        support["wet_grip"] = "direct"
    elif wet_proxy or (
        "tan" in metric
        and bool(re.search(r"(?:@|_|\b)0(?:℃|°?c|\b)", metric))
        and not bool(re.search(r"60(?:℃|°?c|\b)", metric))
        and has_direction
    ):
        support["wet_grip"] = "proxy"
    if direct_roll:
        support["rolling_resistance"] = "direct"
    elif roll_proxy or ("tan" in metric and "60" in metric and has_direction):
        support["rolling_resistance"] = "proxy"
    return support


def _trend(text: str) -> str:
    lowered = text.casefold()
    if re.search(r"decreas|reduc|lower|降低|减小|下降", lowered):
        return "decrease"
    if re.search(r"increas|higher|improv|enhanc|提高|增大|改善|上升", lowered):
        return "increase"
    return "reported"


def _fact(item: Any) -> Dict[str, Any]:
    text = _clean(_get(item, "evidence_text", ""))
    entities = _entity_ids(item, text)
    material_family = _material_family(item, text)
    grade, transfer_risk = _grade(item, text, material_family)
    parameter_id = _parameter_id(item, text)
    numeric_valid = _valid_numeric(item, text, parameter_id)
    return {
        "evidence_id": _clean(_get(item, "evidence_id", "") or _get(item, "source_id", "")),
        "source_id": _source_id(item),
        "source_title": _source_title(item),
        "source_type": _clean(_get(item, "source_type", "") or _metadata(item).get("source_type")),
        "page": _clean(_get(item, "page", "") or _metadata(item).get("page")),
        "text": text,
        "metric_name": _clean(_get(item, "metric_name", "")),
        "value": _clean(_get(item, "value", "")),
        "unit": _normalized_unit(item),
        "condition": _clean(_get(item, "condition", "") or _get(item, "condition_signature", "")),
        "categories": list(_get(item, "evidence_categories", []) or []),
        "entity_ids": entities,
        "material_family": material_family,
        "grade": grade,
        "transfer_risk": transfer_risk,
        "target_support": _target_support(text, item),
        "parameter_id": parameter_id,
        "numeric_valid": numeric_valid,
        "numeric_values": _numeric_values(_get(item, "value", "")) if numeric_valid else [],
        "trend": _trend(text),
        "formulation_id": _clean(_get(item, "formulation_id", "")),
    }


def _system_signature(fact: Dict[str, Any]) -> Tuple[str, ...]:
    entities = sorted(
        entity
        for entity in fact["entity_ids"]
        if entity.startswith("functionalization:") or entity.startswith("coupling:")
    )
    filler = "silica" if re.search(r"silica|白炭黑|二氧化硅", fact["text"], re.I) else "other_filler"
    return tuple([fact["material_family"], filler, *entities])


def _derive_ranges(facts: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    grouped: Dict[Tuple[Any, ...], List[Dict[str, Any]]] = defaultdict(list)
    for fact in facts:
        if not fact["numeric_valid"] or not fact["parameter_id"]:
            continue
        if fact["grade"] == "C" or fact["material_family"] not in {"ssbr", "ssbr_blend"}:
            continue
        key = (fact["parameter_id"], fact["unit"], *_system_signature(fact))
        grouped[key].append(fact)

    ranges: List[Dict[str, Any]] = []
    for key, items in grouped.items():
        values = sorted({number for item in items for number in item["numeric_values"]})
        if not values:
            continue
        sources = sorted({item["source_id"] for item in items if item["source_id"]})
        kind = "range" if len(sources) >= 2 or len(values) >= 3 else "anchor"
        ranges.append(
            {
                "parameter_id": key[0],
                "unit": key[1],
                "material_family": key[2],
                "system_signature": list(key[3:]),
                "kind": kind,
                "minimum": values[0],
                "maximum": values[-1],
                "values": values,
                "source_count": len(sources),
                "value_count": len(values),
                "source_ids": sources,
                "evidence_ids": list(dict.fromkeys(item["evidence_id"] for item in items if item["evidence_id"])),
                "transfer_risk": "low" if all(item["grade"] == "A" for item in items) else "medium",
            }
        )
    return sorted(ranges, key=lambda value: (value["kind"] != "range", value["parameter_id"]))


def _candidate_label(entity_id: str, locale: str) -> str:
    labels = _ENTITY_LABELS.get(entity_id)
    if labels:
        return labels[0 if locale == "zh" else 1]
    return entity_id.replace(":", " ").replace("_", " ")


def _build_candidates(facts: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    grouped: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for fact in facts:
        if fact["grade"] == "C":
            continue
        ids = [entity for entity in fact["entity_ids"] if entity.startswith("functionalization:")]
        if not ids:
            ids = [entity for entity in fact["entity_ids"] if entity.startswith("coupling:")]
        for entity_id in ids:
            grouped[entity_id].append(fact)

    candidates: List[Dict[str, Any]] = []
    for entity_id, items in grouped.items():
        sources = sorted({item["source_id"] for item in items if item["source_id"]})
        targets = sorted({target for item in items for target in item["target_support"]})
        grade_a = sum(item["grade"] == "A" for item in items)
        grade_b = sum(item["grade"] == "B" for item in items)
        score = grade_a * 5 + grade_b * 2 + len(sources) * 2 + len(targets) * 3
        candidates.append(
            {
                "candidate_id": entity_id,
                "source_ids": sources,
                "evidence_ids": list(dict.fromkeys(item["evidence_id"] for item in items if item["evidence_id"])),
                "target_support": targets,
                "best_grade": "A" if grade_a else "B",
                "transfer_risk": "low" if grade_a else "medium",
                "score": score,
            }
        )
    return sorted(candidates, key=lambda value: (-value["score"], value["candidate_id"]))[:3]


def analyze_formula_evidence(pool: Any, target_properties: Dict[str, str] | None = None) -> Dict[str, Any]:
    """Return a deterministic formula decision model from fused evidence."""

    facts = [_fact(item) for item in _items(pool)]
    facts = [
        fact
        for fact in facts
        if fact["text"]
        and (fact["categories"] or fact["entity_ids"] or fact["target_support"] or fact["numeric_valid"])
    ]
    candidates = _build_candidates(facts)
    ranges = _derive_ranges(facts)
    targets = {
        target: any(target in fact["target_support"] and fact["grade"] in {"A", "B"} for fact in facts)
        for target in _TARGET_KEYS
    }
    filler = any(
        fact["grade"] in {"A", "B"}
        and (
            "filler_coupling" in fact["categories"]
            or re.search(r"silica|白炭黑|二氧化硅", fact["text"], re.I)
            or any(entity.startswith("coupling:") for entity in fact["entity_ids"])
        )
        for fact in facts
    )
    process = any(
        fact["condition"]
        or re.search(r"mixing|curing|vulcaniz|混炼|硫化|应变|frequency|频率", fact["text"], re.I)
        for fact in facts
        if fact["grade"] in {"A", "B"}
    )
    decision = {
        "primary_route": bool(candidates),
        "filler_coupling": filler,
        "wet_grip": targets["wet_grip"],
        "rolling_resistance": targets["rolling_resistance"],
        "parameter_values": bool(ranges),
        "process_conditions": process,
    }
    covered = [key for key, value in decision.items() if value]
    direct_sources = {
        fact["source_id"] for fact in facts if fact["grade"] == "A" and fact["source_id"]
    }
    return {
        "schema_version": FORMULA_ANALYSIS_SCHEMA_VERSION,
        "facts": facts,
        "candidates": candidates,
        "primary_candidate": candidates[0] if candidates else None,
        "alternative_candidates": candidates[1:3],
        "parameter_ranges": ranges,
        "decision_coverage": {
            "required": list(decision),
            "covered": covered,
            "missing": [key for key, value in decision.items() if not value],
            "covered_count": len(covered),
            "required_count": len(decision),
            **decision,
        },
        "direct_ssbr_source_count": len(direct_sources),
        "evidence_source_count": len({fact["source_id"] for fact in facts if fact["source_id"]}),
        "requested_targets": list((target_properties or {}).keys()),
    }


def formula_analysis_prompt_context(analysis: Dict[str, Any]) -> str:
    """Build a compact, locale-neutral evidence contract for the formula LLM."""

    candidates = [
        {
            "candidate_id": item["candidate_id"],
            "grade": item["best_grade"],
            "targets": item["target_support"],
            "evidence_ids": item["evidence_ids"],
        }
        for item in analysis.get("candidates", [])
    ]
    ranges = [
        {
            key: item[key]
            for key in (
                "parameter_id",
                "kind",
                "minimum",
                "maximum",
                "unit",
                "source_count",
                "transfer_risk",
                "evidence_ids",
            )
        }
        for item in analysis.get("parameter_ranges", [])
    ]
    return (
        "Formula decision contract (authoritative; do not invent fields or ranges):\n"
        f"candidates={candidates}\n"
        f"parameter_ranges={ranges}\n"
        f"decision_coverage={analysis.get('decision_coverage', {})}\n"
        "Use candidate 0 as the primary route and at most candidates 1-2 as alternatives. "
        "Grade C evidence may explain mechanism only and must not supply formula numbers."
    )


def formula_validation_packets(analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Build citation-complete packets whose numeric fields contain only qualified values."""
    packets: List[Dict[str, Any]] = []
    for fact in analysis.get("facts", []) or []:
        numeric_valid = bool(fact.get("numeric_valid"))
        value = fact.get("value") if numeric_valid else ""
        unit = fact.get("unit") if numeric_valid else ""
        numeric_text = _clean(value)
        if numeric_text and unit and not numeric_text.casefold().endswith(_clean(unit).casefold()):
            numeric_text = f"{numeric_text} {unit}".strip()
        qualified_values = [numeric_text] if numeric_text else []
        for match in _FORMULA_NUMERIC_RE.finditer(_clean(fact.get("condition"))):
            raw_condition = match.group(0).strip()
            number = match.group("number") or ""
            condition_unit = match.group("unit") or ""
            if condition_unit or "." in number or re.search(r"[-–—~]", number):
                qualified_values.append(raw_condition)
        evidence_id = _clean(fact.get("evidence_id"))
        source_id = _clean(fact.get("source_id"))
        packets.append(
            {
                "evidence_id": evidence_id,
                "source_id": evidence_id or source_id,
                "qualified_id": source_id,
                "citation_key": evidence_id,
                "numeric_evidence_eligible": bool(qualified_values),
                "value": value,
                "unit": unit,
                "key_numeric_values": list(dict.fromkeys(qualified_values)),
                # Deliberately omit raw evidence_text: an incidental number in a
                # retrieved paragraph must not acquire formulation-value status.
                "evidence_text": "",
            }
        )
    for index, item in enumerate(analysis.get("parameter_ranges", []) or []):
        if item.get("kind") != "range":
            continue
        value = f"{item.get('minimum'):g}-{item.get('maximum'):g}"
        unit = _clean(item.get("unit"))
        packets.append(
            {
                "evidence_id": f"derived-range-{index}",
                "source_id": f"derived-range-{index}",
                "qualified_id": "",
                "citation_key": "",
                "numeric_evidence_eligible": True,
                "value": value,
                "unit": unit,
                "key_numeric_values": [f"{value} {unit}".strip()],
                "evidence_text": "",
            }
        )
    return packets


def _normalized_formula_number(value: Any) -> str:
    normalized = _clean(value).casefold()
    normalized = normalized.replace("–", "-").replace("—", "-").replace("~", "-")
    normalized = normalized.replace("℃", "degc").replace("°c", "degc")
    return re.sub(r"\s+", "", normalized)


def validate_formula_numeric_claims(
    answer_text: str,
    packets: Sequence[Dict[str, Any]],
) -> Dict[str, Any]:
    """Validate formula numbers against only semantically qualified facts and ranges."""
    supported = {
        _normalized_formula_number(value)
        for packet in packets
        if packet.get("numeric_evidence_eligible")
        for value in packet.get("key_numeric_values", []) or []
        if _clean(value)
    }
    unsupported: List[str] = []
    for match in _FORMULA_NUMERIC_RE.finditer(answer_text or ""):
        raw = match.group(0).strip()
        number = match.group("number") or ""
        unit = match.group("unit") or ""
        if not unit and "." not in number and not re.search(r"[-–—~]", number):
            continue
        context = (answer_text[max(0, match.start() - 24): match.end() + 24] or "").casefold()
        if "doi" in context or (number.startswith("10.") and "/" in context):
            continue
        normalized = _normalized_formula_number(raw)
        if normalized in {"0degc", "60degc", "0c", "60c"} and re.search(r"tan\s*[δd]|tan\s*delta", context, re.I):
            continue
        if normalized not in supported:
            unsupported.append(raw)
    return {
        "valid": not unsupported,
        "passed": not unsupported,
        "unsupported_numbers": list(dict.fromkeys(unsupported)),
        "packet_count": len(packets),
    }


def formula_grounding_issues(
    answer_text: str,
    analysis: Dict[str, Any],
    *,
    locale: str = "zh",
) -> Dict[str, List[str]]:
    """Find invalid citations and uncited superiority claims in formula output."""
    allowed_ids = {
        _clean(value).casefold()
        for fact in analysis.get("facts", []) or []
        for value in (fact.get("evidence_id"), fact.get("source_id"))
        if _clean(value)
    }
    internal_id = re.compile(
        r"(?i)^(?:EXT-[A-Z0-9][A-Z0-9_-]*|ev-[0-9a-f][0-9a-f_-]*|"
        r"SSBR-[A-Z0-9][A-Z0-9_-]*|THESIS-[A-Z0-9][A-Z0-9_-]*)$"
    )
    invalid_citations: List[str] = []
    for body in re.findall(r"\[([^\]]+)\]", answer_text or ""):
        for token in (part.strip() for part in body.split(",")):
            if internal_id.match(token) and token.casefold() not in allowed_ids:
                invalid_citations.append(token)

    language = "en" if str(locale).lower().startswith("en") else "zh"
    strong = (
        re.compile(r"(?i)\b(?:best|optimal|optimum|outperform(?:s|ed)?|superior\s+to)\b|significantly\s+(?:improves?|reduces?|increases?|decreases?)")
        if language == "en"
        else re.compile(r"最优|最好|最佳|优于|更优|显著(?:提高|降低|改善|提升)")
    )
    negative = (
        re.compile(r"(?i)\bnot\b.{0,24}\b(?:optimal|optimum|best)\b")
        if language == "en"
        else re.compile(r"不(?:代表|是|得|能|应|可|外推为)?.{0,12}(?:最优|最好|最佳)")
    )
    unsupported_lines: List[str] = []
    for line in (answer_text or "").splitlines():
        candidate = line.strip()
        if not candidate or candidate.startswith("#"):
            continue
        checked = negative.sub("", candidate)
        if not strong.search(checked):
            continue
        line_ids = {
            token.casefold()
            for body in re.findall(r"\[([^\]]+)\]", candidate)
            for token in (part.strip() for part in body.split(","))
            if token
        }
        if not line_ids.intersection(allowed_ids):
            unsupported_lines.append(candidate)
    return {
        "invalid_citations": sorted(set(invalid_citations)),
        "unsupported_superiority_claims": list(dict.fromkeys(unsupported_lines)),
    }


def remove_formula_grounding_issues(
    answer_text: str,
    issues: Dict[str, List[str]],
    *,
    locale: str = "zh",
) -> Tuple[str, int]:
    """Remove only lines with fatal grounding defects, preserving all other sections."""
    invalid = [value.casefold() for value in issues.get("invalid_citations", []) if value]
    unsupported = {
        value.strip() for value in issues.get("unsupported_superiority_claims", []) if value.strip()
    }
    if not invalid and not unsupported:
        return answer_text, 0
    replacement = "待实验确定" if str(locale).lower().startswith("zh") else "To be determined experimentally"
    kept: List[str] = []
    removed = 0
    for line in (answer_text or "").splitlines():
        stripped = line.strip()
        has_issue = stripped in unsupported or any(value in stripped.casefold() for value in invalid)
        if not has_issue:
            kept.append(line)
            continue
        removed += 1
        if line.lstrip().startswith("|") and line.rstrip().endswith("|"):
            cells = line.split("|")
            if len(cells) >= 5:
                cells[2] = f" {replacement} "
                cells[3] = f" {replacement} "
                kept.append("|".join(cells))
    return "\n".join(kept).strip(), removed


def _parameter_label(parameter_id: str, locale: str) -> str:
    labels = {
        "functionalization_degree": ("官能化程度", "Functionalization degree"),
        "filler_loading": ("填料用量", "Filler loading"),
        "coupling_agent_loading": ("偶联剂用量", "Coupling-agent loading"),
        "styrene_content": ("苯乙烯含量", "Styrene content"),
    }
    pair = labels.get(parameter_id, (parameter_id, parameter_id.replace("_", " ").title()))
    return pair[0 if locale == "zh" else 1]


def _range_text(item: Dict[str, Any], locale: str) -> str:
    unit = item.get("unit") or ""
    if item["kind"] == "range":
        value = f"{item['minimum']:g}–{item['maximum']:g} {unit}".strip()
        boundary = "文献观察范围，不是最优区间" if locale == "zh" else "observed literature range, not an optimum"
    else:
        values = ", ".join(f"{value:g}" for value in item["values"])
        value = f"{values} {unit}".strip()
        boundary = "来源锚点，证据不足以形成范围" if locale == "zh" else "source anchor; insufficient evidence for a range"
    risk = "中等迁移风险" if locale == "zh" else "medium transfer risk"
    if item.get("transfer_risk") == "low":
        risk = "低迁移风险" if locale == "zh" else "low transfer risk"
    return f"{_parameter_label(item['parameter_id'], locale)}：{value}（{boundary}；{risk}）"


def _citation(ids: Iterable[str]) -> str:
    values = [value for value in dict.fromkeys(ids) if value]
    return f" [{', '.join(values[:3])}]" if values else ""


def render_formula_candidate(analysis: Dict[str, Any], *, locale: str = "zh") -> str:
    """Render a complete evidence-bounded formula answer from validated facts."""

    language = "en" if str(locale).lower().startswith("en") else "zh"
    primary = analysis.get("primary_candidate")
    alternatives = list(analysis.get("alternative_candidates", []) or [])[:2]
    facts = list(analysis.get("facts", []) or [])
    ranges = list(analysis.get("parameter_ranges", []) or [])
    decision = dict(analysis.get("decision_coverage", {}) or {})
    primary_label = (
        _candidate_label(primary["candidate_id"], language)
        if primary
        else ("待实验筛选的 SSBR 改性路线" if language == "zh" else "SSBR modification route to be screened")
    )
    coupling_ids = list(
        dict.fromkeys(
            entity
            for fact in facts
            if fact["grade"] in {"A", "B"}
            for entity in fact["entity_ids"]
            if entity.startswith("coupling:")
        )
    )
    specific_coupling_ids = [
        value
        for value in coupling_ids
        if value not in {"coupling:silane", "baseline:no_coupling"}
    ]
    if specific_coupling_ids:
        coupling_ids = specific_coupling_ids
    coupling_text = (
        "、".join(_candidate_label(value, language) for value in coupling_ids[:2])
        if language == "zh"
        else ", ".join(_candidate_label(value, language) for value in coupling_ids[:2])
    )
    coupling_text = coupling_text or ("待实验确定" if language == "zh" else "To be determined experimentally")
    has_silica = any(re.search(r"silica|白炭黑|二氧化硅", fact["text"], re.I) for fact in facts)
    filler_text = "白炭黑" if language == "zh" and has_silica else "Silica" if has_silica else (
        "待实验确定" if language == "zh" else "To be determined experimentally"
    )
    range_text = (
        "；".join(_range_text(item, language) for item in ranges[:3])
        if language == "zh"
        else "; ".join(_range_text(item, language) for item in ranges[:3])
    ) or ("没有足够的同类体系数值形成范围" if language == "zh" else "Insufficient same-class values to derive a range")
    conditions = list(
        dict.fromkeys(fact["condition"] for fact in facts if fact["condition"] and fact["grade"] in {"A", "B"})
    )
    condition_text = "；".join(conditions[:2]) if language == "zh" else "; ".join(conditions[:2])
    condition_text = condition_text or ("沿用来源条件并在同配方下复现" if language == "zh" else "Reproduce the source conditions on matched formulations")

    if language == "zh":
        lines = [
            "## 结论摘要",
            "",
            f"优先验证 **{primary_label}**，并与{filler_text}及{coupling_text}组成一个证据约束候选。"
            "该结论用于安排实验优先级，不代表已经获得经验证的工业最优配方。",
            "",
            "## 建议配方与证据",
            "",
            "| 设计项 | 优先候选 | 证据等级与适用边界 |",
            "|---|---|---|",
            f"| 聚合物与结构改性 | {primary_label} | "
            + (("A/B 级 SSBR 证据支持" + _citation(primary.get("evidence_ids", []))) if primary else "待实验确定")
            + " |",
            f"| 填料体系 | {filler_text} | 只沿用来源明确的材料体系；牌号变化需重新验证 |",
            f"| 偶联体系 | {coupling_text} | 不把不同偶联路线合并成一个配方 |",
            f"| 文献约束参数 | {range_text} | 不外推为最优值 |",
            f"| 工艺与测试边界 | {condition_text} | 同一配方、同一条件联合验证 |",
        ]
        if alternatives:
            lines.extend(["", "**备选路线（最多两条）：**"])
            for item in alternatives:
                lines.append(
                    f"- {_candidate_label(item['candidate_id'], language)}：{item['best_grade']} 级证据，"
                    f"迁移风险为{'低' if item['transfer_risk'] == 'low' else '中'}。"
                    + _citation(item.get("evidence_ids", []))
                )
        lines.extend(
            [
                "",
                "## 目标逐项分析",
                "",
                "- **湿地抓地力：** "
                + ("存在直接或 0°C tan δ 代理证据；需保留材料和测试条件。" if decision.get("wet_grip") else "缺少合格的直接或代理证据，待实验确定。"),
                "- **滚动阻力：** "
                + ("存在直接或 60°C tan δ 代理证据；必须与湿抓在同配方下测定。" if decision.get("rolling_resistance") else "缺少合格的直接或代理证据，待实验确定。"),
                "- **证据约束推断：** 改善聚合物—填料界面和分散可作为同时筛选两项目标的机理路线；"
                "不得据此承诺改善幅度。",
                "",
                "## 关键文献证据",
                "",
            ]
        )
    else:
        lines = [
            "## Recommendation Summary",
            "",
            f"Prioritize **{primary_label}** with {filler_text} and {coupling_text} as an evidence-bounded candidate. "
            "This recommendation orders experiments; it is not a validated industrial optimum.",
            "",
            "## Recommended Formulation and Evidence",
            "",
            "| Design item | Priority candidate | Evidence grade and applicability boundary |",
            "|---|---|---|",
            f"| Polymer and structure modification | {primary_label} | "
            + (("Grade A/B SSBR evidence" + _citation(primary.get("evidence_ids", []))) if primary else "To be determined experimentally")
            + " |",
            f"| Filler system | {filler_text} | Retain the reported material system; revalidate grade changes |",
            f"| Coupling system | {coupling_text} | Do not merge mutually exclusive coupling routes |",
            f"| Literature-bounded parameters | {range_text} | Do not present the range as an optimum |",
            f"| Process and test boundary | {condition_text} | Validate both targets on matched formulations |",
        ]
        if alternatives:
            lines.extend(["", "**Alternative routes (maximum two):**"])
            for item in alternatives:
                risk = "low" if item["transfer_risk"] == "low" else "medium"
                lines.append(
                    f"- {_candidate_label(item['candidate_id'], language)}: Grade {item['best_grade']} evidence; {risk} transfer risk."
                    + _citation(item.get("evidence_ids", []))
                )
        lines.extend(
            [
                "",
                "## Target-by-Target Analysis",
                "",
                "- **Wet grip:** "
                + ("Direct or tan delta at 0°C proxy evidence is available; retain its material and test conditions." if decision.get("wet_grip") else "No qualified direct or proxy evidence is available; determine experimentally."),
                "- **Rolling resistance:** "
                + ("Direct or tan delta at 60°C proxy evidence is available; measure it with wet grip on the same formulation." if decision.get("rolling_resistance") else "No qualified direct or proxy evidence is available; determine experimentally."),
                "- **Evidence-bounded inference:** Better polymer-filler interaction and dispersion can guide joint screening, but do not establish an improvement magnitude.",
                "",
                "## Key Literature Evidence",
                "",
            ]
        )

    source_groups: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for fact in facts:
        source_groups[fact["source_id"] or fact["source_title"]].append(fact)
    ordered_sources = sorted(
        source_groups.values(),
        key=lambda group: (min(0 if item["grade"] == "A" else 1 if item["grade"] == "B" else 2 for item in group), -len(group)),
    )
    if not ordered_sources:
        lines.append(
            "- 当前没有合格的配方证据；候选、参数与工艺条件均需通过检索补充或实验确定。"
            if language == "zh"
            else "- No qualified formulation evidence is available; retrieve additional evidence or determine the route, parameters, and process experimentally."
        )
    for group in ordered_sources[:4]:
        first = group[0]
        targets = sorted({target for fact in group for target in fact["target_support"]})
        routes = list(dict.fromkeys(entity for fact in group for entity in fact["entity_ids"] if entity in _ENTITY_LABELS))
        if first["grade"] == "C":
            page = (
                f"；第{first['page']}页" if language == "zh" and first["page"]
                else f"; p. {first['page']}" if first["page"]
                else ""
            )
            if language == "zh":
                lines.append(
                    f"- **{first['source_title']}**：C 级迁移证据；仅支持机理或备选方向，"
                    f"其数值不进入 SSBR 配方范围{page}。"
                    + _citation(fact["evidence_id"] for fact in group)
                )
            else:
                lines.append(
                    f"- **{first['source_title']}**: Grade C transfer evidence; mechanism or alternative direction only. "
                    f"Its values are excluded from SSBR formulation ranges{page}."
                    + _citation(fact["evidence_id"] for fact in group)
                )
        elif language == "zh":
            support = "、".join(_candidate_label(value, language) for value in routes[:2]) or "材料/性能证据"
            target_text = "、".join("湿抓" if value == "wet_grip" else "滚阻" for value in targets) or "机理/工艺"
            page = f"；第{first['page']}页" if first["page"] else ""
            lines.append(
                f"- **{first['source_title']}**：{first['grade']} 级；支持 {support} 与 {target_text}{page}。"
                + _citation(fact["evidence_id"] for fact in group)
            )
        else:
            support = ", ".join(_candidate_label(value, language) for value in routes[:2]) or "material/performance evidence"
            target_text = ", ".join("wet grip" if value == "wet_grip" else "rolling resistance" for value in targets) or "mechanism/process"
            page = f"; p. {first['page']}" if first["page"] else ""
            lines.append(
                f"- **{first['source_title']}**: Grade {first['grade']}; supports {support} and {target_text}{page}."
                + _citation(fact["evidence_id"] for fact in group)
            )

    if language == "zh":
        lines.extend(
            [
                "",
                "## 实验验证方案",
                "",
                "1. 复现证据等级最高的 SSBR 改性、填料和偶联路线，建立同材料体系基准。",
                "2. 对文献范围或来源锚点设置最小验证矩阵；没有合格数值的参数只做相对梯度，不补行业经验值。",
                "3. 在同一配方和同一测试条件下联合测定湿抓、滚阻代理指标及填料分散指标，再依据双目标判据进入下一轮。",
            ]
        )
    else:
        lines.extend(
            [
                "",
                "## Experimental Validation Plan",
                "",
                "1. Reproduce the highest-grade SSBR modification, filler, and coupling route with a matched material-system baseline.",
                "2. Build the smallest matrix around literature ranges or source anchors; use relative levels, not expert numbers, when qualified values are absent.",
                "3. Measure wet-grip and rolling-resistance proxies plus filler dispersion on the same formulation under matched conditions before advancing the candidate.",
            ]
        )
    return "\n".join(lines).strip()


_SECTION_ALIASES = {
    "zh": {
        "结论摘要": ("结论摘要", "推荐摘要", "方案摘要"),
        "建议配方与证据": ("建议配方与证据", "配方建议与证据", "推荐配方与证据", "配方设计建议"),
        "目标逐项分析": ("目标逐项分析", "目标分析", "性能目标分析"),
        "关键文献证据": ("关键文献证据", "文献证据", "证据依据"),
        "实验验证方案": ("实验验证方案", "实验方案", "验证方案", "实验落地顺序"),
    },
    "en": {
        "Recommendation Summary": ("Recommendation Summary", "Recommended Summary", "Candidate Summary"),
        "Recommended Formulation and Evidence": ("Recommended Formulation and Evidence", "Formulation Recommendation and Evidence"),
        "Target-by-Target Analysis": ("Target-by-Target Analysis", "Target Analysis", "Performance Target Analysis"),
        "Key Literature Evidence": ("Key Literature Evidence", "Literature Evidence", "Evidence Basis"),
        "Experimental Validation Plan": ("Experimental Validation Plan", "Experimental Plan", "Validation Plan"),
    },
}


def _normalize_headings(text: str, locale: str) -> Tuple[str, bool]:
    changed = False
    output = str(text or "")
    for canonical, aliases in _SECTION_ALIASES[locale].items():
        for alias in aliases:
            pattern = re.compile(rf"(?mi)^\s*#{{1,5}}\s*{re.escape(alias)}\s*$")
            output, count = pattern.subn(f"## {canonical}", output)
            changed = changed or bool(count and alias != canonical)
    normalized_lines = []
    for line in output.splitlines():
        if re.match(r"^\s*(?:\|\s*|\d+[.)、]?\s*)$", line):
            changed = True
            continue
        replacement = re.sub(r"^\s*([1-3])[)）、]\s+", r"\1. ", line)
        changed = changed or replacement != line
        normalized_lines.append(replacement)
    return "\n".join(normalized_lines).strip(), changed


def _split_sections(text: str, locale: str) -> Dict[str, str]:
    labels = list(_SECTION_ALIASES[locale])
    pattern = re.compile(rf"(?mi)^##\s+({'|'.join(re.escape(label) for label in labels)})\s*$")
    matches = list(pattern.finditer(text))
    sections: Dict[str, str] = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections[match.group(1)] = text[match.start():end].strip()
    return sections


def complete_formula_answer(
    answer_text: str,
    analysis: Dict[str, Any],
    *,
    locale: str = "zh",
) -> Tuple[str, Dict[str, Any]]:
    """Normalize presentation and fill only missing formula sections."""

    language = "en" if str(locale).lower().startswith("en") else "zh"
    normalized, changed = _normalize_headings(answer_text, language)
    fallback = render_formula_candidate(analysis, locale=language)
    sections = _split_sections(normalized, language)
    fallback_sections = _split_sections(fallback, language)
    missing = [label for label in _SECTION_ALIASES[language] if label not in sections]
    for label in missing:
        sections[label] = fallback_sections[label]
    repaired_sections = list(missing)
    for label in _SECTION_ALIASES[language]:
        body = re.sub(r"(?mi)^##\s+[^\n]+\s*", "", sections.get(label, "")).strip()
        if len(re.sub(r"[\s|#*\-]", "", body)) < 12:
            sections[label] = fallback_sections[label]
            repaired_sections.append(label)
            changed = True
    final_label = list(_SECTION_ALIASES[language])[-1]
    step_count = len(re.findall(r"(?m)^\s*[1-3]\.\s+\S", sections.get(final_label, "")))
    if step_count < 3:
        sections[final_label] = fallback_sections[final_label]
        changed = True
    target_label = list(_SECTION_ALIASES[language])[2]
    target_section = sections.get(target_label, "")
    expected_targets = (
        (("湿地抓地力", "wet_grip"), ("滚动阻力", "rolling_resistance"))
        if language == "zh"
        else (("Wet grip", "wet_grip"), ("Rolling resistance", "rolling_resistance"))
    )
    fallback_target = fallback_sections[target_label]
    if any(label.casefold() not in target_section.casefold() for label, _ in expected_targets):
        sections[target_label] = fallback_target
        changed = True
    formulation_label = list(_SECTION_ALIASES[language])[1]
    formulation_section = sections.get(formulation_label, "")
    required_concepts = (
        ("结构改性", "填料", "偶联", "参数", "工艺")
        if language == "zh"
        else ("structure modification", "filler", "coupling", "parameter", "process")
    )
    primary = analysis.get("primary_candidate")
    primary_label = (
        _candidate_label(primary.get("candidate_id", ""), language)
        if primary
        else ""
    )
    if (
        any(concept.casefold() not in formulation_section.casefold() for concept in required_concepts)
        or (primary_label and primary_label.casefold() not in formulation_section.casefold())
    ):
        sections[formulation_label] = fallback_sections[formulation_label]
        changed = True
    summary_label = list(_SECTION_ALIASES[language])[0]
    if primary_label and primary_label.casefold() not in sections.get(summary_label, "").casefold():
        sections[summary_label] = fallback_sections[summary_label]
        changed = True
    ordered = [sections[label] for label in _SECTION_ALIASES[language]]
    return "\n\n".join(ordered).strip(), {
        "structure_normalized": changed,
        "filled_sections": list(dict.fromkeys(repaired_sections)),
        "missing_decision_fields": list(analysis.get("decision_coverage", {}).get("missing", [])),
        "range_derivation_status": (
            "range"
            if any(item.get("kind") == "range" for item in analysis.get("parameter_ranges", []))
            else "anchor"
            if analysis.get("parameter_ranges")
            else "unavailable"
        ),
    }
