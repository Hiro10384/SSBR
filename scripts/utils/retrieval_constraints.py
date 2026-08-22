"""Deterministic document/source constraints for retrieval and reranking.

The helpers in this module are deliberately independent from evaluation data.
They interpret identifiers present in a user query and select only from real
retrieved candidates; they never manufacture a document or an answer.
"""

from __future__ import annotations

import re
from typing import Any, Iterable, List, Mapping, Sequence, Tuple


_CURRENT_ID_RE = re.compile(
    r"(?<![\w-])(?:(journal|thesis|patent)::)?"
    r"(journal|thesis|patent)-(\d+)(?![\w-])",
    flags=re.IGNORECASE,
)
_LEGACY_ID_PATTERNS = (
    ("journal", "SSBR", re.compile(r"(?<![\w-])SSBR-(\d+)(?![\w-])", re.IGNORECASE)),
    (
        "thesis",
        "THESIS",
        re.compile(r"(?<![\w-])THESIS-((?=[A-Z0-9-]*[A-Z])[A-Z0-9-]{8,})(?![\w-])", re.IGNORECASE),
    ),
    (
        "extended",
        "EXT",
        re.compile(r"(?<![\w-])EXT-([A-Z0-9-]{8,})(?![\w-])", re.IGNORECASE),
    ),
    (
        "patent",
        "PATENT",
        re.compile(r"(?<![\w-])PATENT-((?=[A-Z0-9-]*[A-Z])[A-Z0-9-]{8,})(?![\w-])", re.IGNORECASE),
    ),
)


def _dedupe_casefold(items: Iterable[str]) -> List[str]:
    seen: set[str] = set()
    output: List[str] = []
    for item in items:
        key = item.casefold()
        if key not in seen:
            seen.add(key)
            output.append(item)
    return output


def normalize_source_type(value: str) -> str:
    """Map source labels used by both projects to one stable source key."""

    normalized = str(value or "").strip().lower()
    if "patent" in normalized:
        return "patent"
    if "thesis" in normalized or "dissertation" in normalized:
        return "thesis"
    if "extended" in normalized or normalized in {"extension", "supplement"}:
        return "extended"
    if "journal" in normalized or "literature" in normalized or "paper" in normalized:
        return "journal"
    return normalized


def normalize_qualified_id(value: str) -> str:
    """Normalize a qualified/visible identifier for reliable comparisons."""

    text = str(value or "").strip()
    if not text:
        return ""
    if "::" in text:
        source, visible = text.rsplit("::", 1)
        source = normalize_source_type(source)
    else:
        source, visible = "", text

    current = re.fullmatch(r"(journal|thesis|patent)-(\d+)", visible, re.IGNORECASE)
    if current:
        visible_source = current.group(1).lower()
        prefix = visible_source.title()
        return f"{visible_source}::{prefix}-{int(current.group(2)):03d}"

    legacy = re.fullmatch(r"SSBR-(\d+)", visible, re.IGNORECASE)
    if legacy:
        return f"journal::SSBR-{int(legacy.group(1)):03d}"
    if re.fullmatch(r"THESIS-[A-Z0-9-]{8,}", visible, re.IGNORECASE):
        return f"thesis::{visible.upper()}"
    if re.fullmatch(r"EXT-[A-Z0-9-]{8,}", visible, re.IGNORECASE):
        return f"extended::{visible.upper()}"
    if re.fullmatch(r"PATENT-[A-Z0-9-]{8,}", visible, re.IGNORECASE):
        return f"patent::{visible.upper()}"
    return f"{source}::{visible}" if source else visible


def extract_explicit_entities(text: str) -> List[str]:
    """Extract supported document identifiers in their first user-visible order."""

    matches: List[Tuple[int, str]] = []
    for match in _CURRENT_ID_RE.finditer(text or ""):
        visible_source = match.group(2).lower()
        prefix = visible_source.title()
        matches.append(
            (match.start(), f"{visible_source}::{prefix}-{int(match.group(3)):03d}")
        )
    for source, prefix, pattern in _LEGACY_ID_PATTERNS:
        for match in pattern.finditer(text or ""):
            suffix = match.group(1)
            visible = f"{prefix}-{int(suffix):03d}" if suffix.isdigit() else f"{prefix}-{suffix.upper()}"
            matches.append((match.start(), f"{source}::{visible}"))
    return _dedupe_casefold(item for _position, item in sorted(matches, key=lambda row: row[0]))


def required_sources_for_entities(entities: Iterable[str]) -> List[str]:
    return _dedupe_casefold(
        normalize_source_type(entity.split("::", 1)[0])
        for entity in entities
        if "::" in entity
    )


def candidate_source(result: Any) -> str:
    metadata = getattr(result, "metadata", {}) or {}
    if not isinstance(metadata, Mapping):
        metadata = {}
    direct = getattr(result, "source_type", "")
    return normalize_source_type(
        direct
        or metadata.get("source_type", "")
        or metadata.get("knowledge_base", "")
        or metadata.get("source_label", "")
    )


def candidate_qualified_id(result: Any) -> str:
    """Return the stable identifier exposed by either project's result model."""

    metadata = getattr(result, "metadata", {}) or {}
    if not isinstance(metadata, Mapping):
        metadata = {}
    metadata_id = str(metadata.get("qualified_id") or "")
    if metadata_id:
        return normalize_qualified_id(metadata_id)
    sample_id = str(getattr(result, "sample_id", "") or "")
    if "::" in sample_id:
        return normalize_qualified_id(sample_id)
    source = candidate_source(result)
    if source and sample_id:
        return normalize_qualified_id(f"{source}::{sample_id}")
    qualified = str(getattr(result, "qualified_id", "") or "")
    return normalize_qualified_id(qualified)


def _metadata_required_sources(result: Any) -> List[str]:
    metadata = getattr(result, "metadata", {}) or {}
    if not isinstance(metadata, Mapping):
        return []
    values = metadata.get("rerank_required_sources")
    required: List[str] = []
    if isinstance(values, (list, tuple, set)):
        required.extend(normalize_source_type(str(value)) for value in values)
    elif isinstance(values, str):
        required.append(normalize_source_type(values))
    marker = metadata.get("rerank_required_source")
    if isinstance(marker, str):
        required.append(normalize_source_type(marker))
    elif marker:
        required.append(candidate_source(result))
    return [value for value in _dedupe_casefold(required) if value]


def select_constraint_aware_results(
    ranked_results: Sequence[Any],
    query: str,
    top_k: int,
) -> Tuple[List[Any], dict[str, Any]]:
    """Protect explicit documents/source floors after all candidates are scored.

    ``ranked_results`` must already be in descending final-score order.  The
    returned subset preserves that score order.  Constraints only decide which
    real candidates occupy the available slots.
    """

    limit = max(0, int(top_k))
    ranked = list(ranked_results)
    explicit_entities = extract_explicit_entities(query)
    required_sources = required_sources_for_entities(explicit_entities)
    for result in ranked:
        required_sources.extend(_metadata_required_sources(result))
    required_sources = _dedupe_casefold(required_sources)
    constraint_applied = bool(explicit_entities or required_sources)
    diagnostics: dict[str, Any] = {
        "constraint_applied": constraint_applied,
        "explicit_entities": explicit_entities,
        "required_sources": required_sources,
        "fulfilled_explicit_entities": [],
        "unfulfilled_explicit_entities": [],
        "overflow_explicit_entities": [],
        "fulfilled_required_sources": [],
        "unfulfilled_required_sources": [],
        "overflow_required_sources": [],
    }
    if not constraint_applied:
        return ranked[:limit], diagnostics

    selected_ids: set[int] = set()
    reasons: dict[int, List[str]] = {}

    for entity in explicit_entities:
        match = next(
            (
                result
                for result in ranked
                if candidate_qualified_id(result).casefold() == entity.casefold()
            ),
            None,
        )
        if match is None:
            diagnostics["unfulfilled_explicit_entities"].append(entity)
            continue
        if len(selected_ids) >= limit:
            diagnostics["overflow_explicit_entities"].append(entity)
            continue
        selected_ids.add(id(match))
        reasons.setdefault(id(match), []).append("explicit_entity")
        diagnostics["fulfilled_explicit_entities"].append(entity)

    for source in required_sources:
        if any(candidate_source(result) == source for result in ranked if id(result) in selected_ids):
            diagnostics["fulfilled_required_sources"].append(source)
            continue
        match = next((result for result in ranked if candidate_source(result) == source), None)
        if match is None:
            diagnostics["unfulfilled_required_sources"].append(source)
            continue
        if len(selected_ids) >= limit:
            diagnostics["overflow_required_sources"].append(source)
            continue
        selected_ids.add(id(match))
        reasons.setdefault(id(match), []).append("required_source")
        diagnostics["fulfilled_required_sources"].append(source)

    for result in ranked:
        if len(selected_ids) >= limit:
            break
        if id(result) not in selected_ids:
            selected_ids.add(id(result))
            reasons.setdefault(id(result), []).append("score_order")

    selected = [result for result in ranked if id(result) in selected_ids][:limit]
    for result in selected:
        metadata = getattr(result, "metadata", None)
        if isinstance(metadata, dict):
            metadata["constraint_selection_reasons"] = reasons.get(id(result), [])
    return selected, diagnostics

