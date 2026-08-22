"""Quality gates for bilingual patent fact bundles and Markdown summaries."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Iterable

import yaml


_FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", re.DOTALL)
_CITATION_RE = re.compile(r"\[PDF p\.(\d+)\]")
_CJK_RE = re.compile(r"[\u3400-\u9fff]")
_NUMBER_RE = re.compile(r"[-+]?\d+(?:[.,]\d+)?")
_REQUIRED_FACT_FIELDS = (
    "publication_number",
    "jurisdiction",
    "source_language",
    "title_original",
    "title_zh",
    "title_en",
    "technical_problem_zh",
    "technical_problem_en",
    "technical_solution_zh",
    "technical_solution_en",
    "independent_claims",
)


@dataclass(frozen=True)
class ValidationResult:
    ok: bool
    errors: tuple[str, ...]
    warnings: tuple[str, ...] = ()


def _page_values(value: Any) -> Iterable[int]:
    if isinstance(value, list):
        for item in value:
            try:
                yield int(item)
            except (TypeError, ValueError):
                continue


def _requires_citation(
    errors: list[str], value: Any, locator: str, *, allow_empty: bool = False
) -> None:
    text = str(value or "").strip()
    if not text and allow_empty:
        return
    if not _CITATION_RE.search(text):
        errors.append(f"missing_page_citation:{locator}")


def _paired_narrative(
    errors: list[str],
    zh_value: Any,
    en_value: Any,
    locator: str,
    *,
    allow_empty: bool = False,
) -> None:
    zh = str(zh_value or "").strip()
    en = str(en_value or "").strip()
    if allow_empty and not zh and not en:
        return
    if not zh or not en:
        errors.append(f"missing_bilingual_pair:{locator}")
        return
    if not _CJK_RE.search(zh):
        errors.append(f"missing_chinese_localization:{locator}")
    if _CJK_RE.search(en):
        errors.append(f"chinese_text_in_english_localization:{locator}")
    zh_pages = set(_CITATION_RE.findall(zh))
    en_pages = set(_CITATION_RE.findall(en))
    if zh_pages != en_pages:
        errors.append(f"bilingual_citation_mismatch:{locator}")
    zh_without_pages = _CITATION_RE.sub("", zh)
    en_without_pages = _CITATION_RE.sub("", en)
    zh_numbers = _numeric_values(zh_without_pages)
    en_numbers = _numeric_values(en_without_pages)
    if zh_numbers != en_numbers:
        errors.append(f"bilingual_numeric_mismatch:{locator}")


def _numeric_values(value: str) -> set[str]:
    normalized = re.sub(
        r"(?<=[\d%⁰¹²³⁴⁵⁶⁷⁸⁹])\s*[-~～–—]\s*(?=\d)",
        " ",
        str(value or ""),
    )
    normalized = re.sub(r"(?i)\b(?:zero|null|nil)\b|零", "0", normalized)
    return {
        item.replace(",", "") for item in _NUMBER_RE.findall(normalized)
    }


def validate_fact_bundle(facts: dict[str, Any], *, page_count: int) -> ValidationResult:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(facts, dict):
        return ValidationResult(False, ("facts_not_object",))
    for field in _REQUIRED_FACT_FIELDS:
        if facts.get(field) in (None, "", []):
            errors.append(f"missing_required_field:{field}")
    if facts.get("source_language") not in {"zh", "en"}:
        errors.append("invalid_source_language")

    for field in (
        "technical_problem_zh",
        "technical_problem_en",
        "technical_solution_zh",
        "technical_solution_en",
        "industrial_applicability_zh",
        "industrial_applicability_en",
    ):
        _requires_citation(errors, facts.get(field), field, allow_empty=field.startswith("industrial"))
    for prefix in (
        "technical_problem",
        "technical_solution",
        "industrial_applicability",
    ):
        _paired_narrative(
            errors,
            facts.get(f"{prefix}_zh"),
            facts.get(f"{prefix}_en"),
            prefix,
            allow_empty=prefix == "industrial_applicability",
        )
    _paired_narrative(
        errors,
        facts.get("title_zh"),
        facts.get("title_en"),
        "title",
    )

    for party_field in ("applicants", "inventors"):
        zh_items = [
            str(value).strip()
            for value in facts.get(f"{party_field}_zh") or []
            if str(value).strip()
        ]
        en_items = [
            str(value).strip()
            for value in facts.get(f"{party_field}_en") or []
            if str(value).strip()
        ]
        original_items = [
            str(value).strip()
            for value in facts.get(party_field) or []
            if str(value).strip()
        ]
        if original_items and (not zh_items or not en_items):
            errors.append(f"missing_bilingual_party_names:{party_field}")
        if any(_CJK_RE.search(value) for value in en_items):
            errors.append(f"chinese_text_in_english_localization:{party_field}")

    grouped = (
        (
            "independent_claims",
            ("limitations_zh", "limitations_en"),
            (("subject_zh", "subject_en"), ("limitations_zh", "limitations_en")),
        ),
        (
            "examples",
            ("description_zh", "description_en"),
            (
                ("name_zh", "name_en"),
                ("description_zh", "description_en"),
            ),
        ),
        (
            "key_results",
            ("finding_zh", "finding_en"),
            (
                ("metric_zh", "metric_en"),
                ("finding_zh", "finding_en"),
            ),
        ),
    )
    for group_name, text_fields, paired_fields in grouped:
        values = facts.get(group_name) or []
        if not isinstance(values, list):
            errors.append(f"invalid_list:{group_name}")
            continue
        for index, item in enumerate(values):
            if not isinstance(item, dict):
                errors.append(f"invalid_object:{group_name}[{index}]")
                continue
            pages = list(_page_values(item.get("evidence_pages")))
            if not pages:
                errors.append(f"missing_evidence_pages:{group_name}[{index}]")
            for page in pages:
                if page < 1 or page > page_count:
                    errors.append(
                        f"evidence_page_out_of_range:{group_name}[{index}]:{page}"
                    )
            for field in text_fields:
                _requires_citation(
                    errors, item.get(field), f"{group_name}[{index}].{field}"
                )
            for zh_field, en_field in paired_fields:
                _paired_narrative(
                    errors,
                    item.get(zh_field),
                    item.get(en_field),
                    f"{group_name}[{index}].{zh_field.removesuffix('_zh')}",
                )
            if group_name == "key_results":
                zh_value = str(
                    item.get("value_zh") or item.get("value") or ""
                ).strip()
                en_value = str(
                    item.get("value_en") or item.get("value") or ""
                ).strip()
                zh_numbers = _numeric_values(zh_value)
                en_numbers = _numeric_values(en_value)
                if zh_numbers != en_numbers:
                    errors.append(
                        f"bilingual_numeric_mismatch:{group_name}[{index}].value"
                    )

    for locale in ("zh", "en"):
        for index, value in enumerate(facts.get(f"limitations_{locale}") or []):
            _requires_citation(
                errors, value, f"limitations_{locale}[{index}]", allow_empty=True
            )

    if not facts.get("examples"):
        warnings.append("no_examples_extracted")
    if not facts.get("key_results"):
        warnings.append("no_quantified_results_extracted")
    return ValidationResult(
        ok=not errors,
        errors=tuple(dict.fromkeys(errors)),
        warnings=tuple(dict.fromkeys(warnings)),
    )


def validate_summary_markdown(
    markdown: str,
    *,
    locale: str,
    page_count: int,
    visible_id: str,
) -> ValidationResult:
    errors: list[str] = []
    match = _FRONT_MATTER_RE.match(str(markdown or ""))
    if not match:
        return ValidationResult(False, ("missing_front_matter",))
    try:
        metadata = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return ValidationResult(False, ("invalid_front_matter",))
    body = match.group(2)
    if metadata.get("visible_id") != visible_id:
        errors.append("visible_id_mismatch")
    if metadata.get("library") != "patent":
        errors.append("library_mismatch")
    if metadata.get("document_type") != "patent":
        errors.append("document_type_mismatch")
    expected_locale = "en" if str(locale).lower().startswith("en") else "zh-CN"
    if metadata.get("summary_locale") != expected_locale:
        errors.append("summary_locale_mismatch")
    if visible_id not in body:
        errors.append("visible_id_not_shown")
    citation_pages = [int(value) for value in _CITATION_RE.findall(body)]
    if not citation_pages:
        errors.append("missing_page_citations")
    for page in citation_pages:
        if page < 1 or page > page_count:
            errors.append(f"citation_page_out_of_range:{page}")
    if expected_locale == "zh-CN" and len(_CJK_RE.findall(body)) < 20:
        errors.append("insufficient_chinese_narrative")
    if expected_locale == "en" and len(re.findall(r"[A-Za-z]", body)) < 80:
        errors.append("insufficient_english_narrative")
    if expected_locale == "en" and _CJK_RE.search(str(markdown or "")):
        errors.append("chinese_text_in_english_summary")
    if re.search(r"(?:TODO|TBD|<placeholder>|```json)", body, flags=re.IGNORECASE):
        errors.append("placeholder_or_internal_marker")
    return ValidationResult(not errors, tuple(dict.fromkeys(errors)))


__all__ = [
    "ValidationResult",
    "validate_fact_bundle",
    "validate_summary_markdown",
]


