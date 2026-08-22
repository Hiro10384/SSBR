"""English user-facing formatting for legacy search result views.

The current English application has its own renderer, but these compatibility
functions remain evidence-safe and fully English for older callers.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

import yaml

from scripts.rag_v2.presentation import (
    localize_known_terms_in_text,
    localize_term,
    relevance_level_label,
    safe_user_markdown,
    safe_user_text,
)
from scripts.utils.display_language import sanitize_english_markdown


@dataclass
class FriendlyResult:
    index: int
    functional_group: str
    reagent: str
    degree: str
    match_level: str
    summary: str
    key_features: List[str]
    metrics: Dict[str, str]
    application: List[str]
    source: str
    recommendation: str
    _internal_id: str = ""
    _similarity: float = 0.0


def _extract_yaml_front_matter(content: str) -> Optional[Dict[str, Any]]:
    match = re.match(r"^---\s*\n(.+?)\n---", str(content or ""), re.DOTALL)
    if not match:
        return None
    try:
        value = yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return None
    return value if isinstance(value, dict) else None


def _first(metadata: Dict[str, Any], *keys: str) -> Any:
    for key in keys:
        value = metadata.get(key)
        if value not in (None, "", [], {}):
            return value
    return None


def _english(value: Any, fallback: str = "") -> str:
    text = sanitize_english_markdown(str(value or ""))
    text = localize_known_terms_in_text(text, "en")
    return safe_user_text(text, locale="en") or fallback


def _body_without_front_matter(content: str) -> str:
    return safe_user_markdown(sanitize_english_markdown(content), locale="en")


def _section(body: str, headings: List[str]) -> str:
    heading_pattern = "|".join(re.escape(value) for value in headings)
    match = re.search(
        rf"^##+\s+(?:{heading_pattern})\s*$\n(.+?)(?=^##+\s+|\Z)",
        body,
        re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    return match.group(1).strip() if match else ""


def parse_summary_content(content: str) -> Dict[str, Any]:
    metadata = _extract_yaml_front_matter(content) or {}
    body = _body_without_front_matter(content)
    result: Dict[str, Any] = {
        "functional_group": "Modification strategy not reported",
        "reagent": "Not reported",
        "degree": "Not reported",
        "summary": "",
        "key_features": [],
        "metrics": {},
        "application": [],
        "source": "Source metadata unavailable",
    }
    if not content:
        return result

    functionalization = metadata.get("functionalization") or {}
    if isinstance(functionalization, dict):
        is_functionalized = functionalization.get("is_functionalized", True)
        kind = str(functionalization.get("type") or "").lower()
        if not is_functionalized or kind == "none":
            result.update(
                functional_group="Unfunctionalized industrial SSBR",
                reagent="Not applicable",
                degree="Not applicable",
            )
        elif kind == "filler_modification":
            result.update(
                functional_group="Filler-modification strategy",
                reagent=_english(functionalization.get("reagent"), "Filler treatment not reported"),
                degree="Not applicable",
            )
        else:
            group = _first(
                functionalization,
                "core_functional_group_name",
                "functional_group",
                "group",
            )
            if group:
                clean_group = _english(group)
                result["functional_group"] = (
                    clean_group
                    if "functional" in clean_group.lower()
                    else f"{clean_group} functionalization"
                )
            result["reagent"] = _english(
                _first(functionalization, "reagent", "functionalizing_agent"),
                result["reagent"],
            )
            result["degree"] = _english(
                _first(functionalization, "degree", "functionalization_degree"),
                result["degree"],
            )

    if result["functional_group"] == "Modification strategy not reported":
        raw_group = _first(
            metadata,
            "functional_group",
            "core_functional_group",
            "modification_strategy",
        )
        if raw_group:
            result["functional_group"] = _english(raw_group, result["functional_group"])

    summary = _section(
        body,
        ["One-Sentence Summary", "One Sentence Summary", "Summary", "Abstract"],
    )
    if summary:
        result["summary"] = _english(summary.split("\n\n", 1)[0])
    else:
        paragraphs = [
            line.strip()
            for line in re.split(r"\n\s*\n", body)
            if line.strip() and not line.lstrip().startswith("#")
        ]
        result["summary"] = _english(paragraphs[0], "Summary not reported") if paragraphs else "Summary not reported"

    features = _section(
        body,
        ["Core Performance Features", "Key Findings", "Performance Findings"],
    )
    for line in features.splitlines():
        cleaned = re.sub(r"^(?:[-*]|\d+\.)\s*", "", line).strip()
        cleaned = _english(cleaned)
        if cleaned and not cleaned.startswith("#"):
            result["key_features"].append({"description": cleaned, "rating": "Reported"})
    result["key_features"] = result["key_features"][:6]

    metric_patterns = {
        "tensile_strength": r"(?:tensile strength)[^\d-]*([-+]?\d+(?:\.\d+)?)\s*(MPa)?",
        "elongation_at_break": r"(?:elongation at break|elongation)[^\d-]*([-+]?\d+(?:\.\d+)?)\s*(%)?",
        "glass_transition_temperature": r"(?:glass transition temperature|\bTg\b)[^\d-]*([-+]?\d+(?:\.\d+)?)\s*(?:°?C|℃)?",
        "tan_delta_0c": r"tan\s*[δd]?\s*(?:at|@)?\s*0\s*°?C[^\d-]*([-+]?\d+(?:\.\d+)?)",
        "tan_delta_60c": r"tan\s*[δd]?\s*(?:at|@)?\s*60\s*°?C[^\d-]*([-+]?\d+(?:\.\d+)?)",
    }
    for key, pattern in metric_patterns.items():
        match = re.search(pattern, body, re.IGNORECASE)
        if match:
            unit = next((group for group in match.groups()[1:] if group), "")
            value = f"{match.group(1)} {unit}".strip()
            result["metrics"][localize_term(key, "en", kind="metric")] = value

    applications = _section(body, ["Applications", "Applicable Scenarios", "Use Cases"])
    result["application"] = [
        _english(re.sub(r"^[-*]\s*", "", line))
        for line in applications.splitlines()
        if _english(re.sub(r"^[-*]\s*", "", line))
    ][:5]

    title = _english(_first(metadata, "paper_title", "title", "document_title"))
    authors = _english(_first(metadata, "authors", "author"))
    year_match = re.search(r"\b(?:19|20)\d{2}\b", str(_first(metadata, "year", "date") or ""))
    year = year_match.group(0) if year_match else ""
    doi = _english(_first(metadata, "doi", "source_doi"))
    source_parts = [value for value in (title, authors, year, f"DOI: {doi}" if doi else "") if value]
    if source_parts:
        result["source"] = "; ".join(source_parts)

    return result


def similarity_to_match_level(similarity: float) -> str:
    return relevance_level_label(similarity, "en")


def generate_recommendation(parsed_data: Dict[str, Any], query: str) -> str:
    group = str(parsed_data.get("functional_group") or "").lower()
    if "silane" in group:
        reason = "The reported silane route is relevant to silica interfacial coupling"
    elif "epoxy" in group:
        reason = "The reported epoxy route is relevant to polymer-silica interaction"
    elif "hydroxyl" in group:
        reason = "The reported hydroxyl route is relevant to interfacial interaction"
    elif "amino" in group:
        reason = "The reported amino route is relevant to polymer-filler interaction"
    else:
        reason = "This literature record is semantically related to the question"
    return reason + "; applicability must be checked against the reported formulation and test conditions."


def format_result_for_display(
    sample_id: str,
    similarity: float,
    summary_content: str,
    index: int,
    query: str = "",
) -> FriendlyResult:
    parsed = parse_summary_content(summary_content)
    return FriendlyResult(
        index=index,
        functional_group=parsed["functional_group"],
        reagent=parsed["reagent"],
        degree=parsed["degree"],
        match_level=similarity_to_match_level(similarity),
        summary=parsed["summary"],
        key_features=[item.get("description", "") for item in parsed.get("key_features", [])],
        metrics=parsed["metrics"],
        application=parsed["application"],
        source=parsed["source"],
        recommendation=generate_recommendation(parsed, query),
        _internal_id=sample_id,
        _similarity=similarity,
    )


def rank_friendly_results(results: List[FriendlyResult]) -> List[FriendlyResult]:
    ordered = sorted(results, key=lambda item: item._similarity, reverse=True)
    for index, item in enumerate(ordered, 1):
        item.index = index
    return ordered


def format_results_as_markdown(results: List[FriendlyResult], query: str) -> str:
    if not results:
        return "### No relevant literature found\n\nTry broader scientific terms or specify the material system."

    lines: List[str] = []
    if all(result.match_level == "Low relevance" for result in results):
        lines.append(
            "> **Evidence note:** The current knowledge base contains no directly matching literature; "
            "the records below are lower-relevance references.\n"
        )
    for result in results:
        lines.extend(
            [
                f"### Literature {result.index}: {result.functional_group}",
                f"**Document relevance:** {result.match_level}",
                "",
                "**Reported modification information**",
                f"- Reagent: {result.reagent}",
                f"- Degree: {result.degree}",
                "",
                f"**Why it is relevant:** {result.recommendation}",
                "",
                "---",
            ]
        )
    return "\n".join(lines)


def format_detail_as_markdown(result: FriendlyResult) -> str:
    lines = [
        f"# {result.functional_group}",
        "",
        result.summary,
        "",
        "## Reported Modification",
        "",
        "| Field | Reported content |",
        "|---|---|",
        f"| Reagent | {result.reagent} |",
        f"| Functionalization degree | {result.degree} |",
    ]
    if result.key_features:
        lines.extend(["", "## Key Findings", *[f"- {item}" for item in result.key_features if item]])
    if result.metrics:
        lines.extend(["", "## Reported Metrics", "", "| Metric | Value |", "|---|---|"])
        lines.extend(f"| {key} | {value} |" for key, value in result.metrics.items())
    if result.application:
        lines.extend(["", "## Applicability", *[f"- {item}" for item in result.application]])
    lines.extend(["", "## Literature Source", "", result.source])
    return "\n".join(lines)
