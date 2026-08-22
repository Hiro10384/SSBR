"""Deterministic claim/citation validation for evidence-bound answers."""

from __future__ import annotations

import re
from typing import Any, Dict, Iterable, List

from .evidence_packer import validate_answer_against_packets


INTERNAL_CITATION_RE = re.compile(r"\[\s*((?:ev|evidence)-[A-Za-z0-9_-]+)\s*\]", re.IGNORECASE)
QUESTION_SCOPE_ANCHOR_RE = re.compile(
    r"^(?:"
    r"针对[\u201c\"] .+ [\u201d\"]，基于证据的结论如下[:：]"
    r"|For\s+the\s+question\s+[\u201c\"].+[\u201d\"],?\s+the\s+evidence-based\s+answer\s+is:"
    r")$",
    re.IGNORECASE | re.VERBOSE,
)


def _packet_dict(packet: Any) -> Dict[str, Any]:
    if isinstance(packet, dict):
        return packet
    if hasattr(packet, "to_dict"):
        value = packet.to_dict()
        return value if isinstance(value, dict) else {}
    return {}


def _claim_units(text: str) -> List[str]:
    claims: List[str] = []
    raw_lines = str(text or "").splitlines()
    for index, raw_line in enumerate(raw_lines):
        line = raw_line.strip()
        if not line or line.startswith("#") or re.fullmatch(r"[-|: ]+", line):
            continue
        if (
            line.startswith("|")
            and index + 1 < len(raw_lines)
            and re.fullmatch(r"\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*", raw_lines[index + 1])
        ):
            continue
        clean = re.sub(r"^[-*+]\s*", "", line)
        clean = re.sub(r"^\d+[.)]\s*", "", clean)
        # This renderer-owned line only binds the answer to the user's exact
        # question.  It contains no factual assertion and therefore must not
        # dilute claim-level citation coverage.
        if QUESTION_SCOPE_ANCHOR_RE.fullmatch(clean):
            continue
        if len(re.sub(r"\[[^\]]+\]", "", clean).strip()) < 8:
            continue
        claims.append(clean)
    return claims


def validate_claim_grounding(
    answer_text: str,
    evidence_packets: Iterable[Any],
    *,
    minimum_citation_coverage: float = 0.95,
) -> Dict[str, Any]:
    """Validate claim-level citations and existing numeric-grounding rules."""

    packets = list(evidence_packets)
    valid_ids = {
        str(value).strip().lower()
        for packet in packets
        for value in (
            _packet_dict(packet).get("evidence_id"),
            _packet_dict(packet).get("source_id"),
            *(_packet_dict(packet).get("member_evidence_ids") or []),
        )
        if str(value or "").strip()
    }
    claims = _claim_units(answer_text)
    cited_claims = 0
    uncited_claims: List[str] = []
    invalid: List[str] = []
    used: List[str] = []
    for claim in claims:
        citations = [match.lower() for match in INTERNAL_CITATION_RE.findall(claim)]
        valid_for_claim = [citation for citation in citations if citation in valid_ids]
        invalid.extend(citation for citation in citations if citation not in valid_ids)
        used.extend(valid_for_claim)
        if valid_for_claim:
            cited_claims += 1
        else:
            uncited_claims.append(claim)
    coverage = cited_claims / len(claims) if claims else 1.0
    numeric = validate_answer_against_packets(answer_text, packets)
    invalid = list(dict.fromkeys(invalid))
    return {
        "valid": bool(
            coverage >= float(minimum_citation_coverage)
            and not invalid
            and numeric.get("valid", False)
        ),
        "claim_count": len(claims),
        "cited_claim_count": cited_claims,
        "citation_coverage": coverage,
        "valid_evidence_ids": sorted(valid_ids),
        "used_evidence_ids": list(dict.fromkeys(used)),
        "invalid_citations": invalid,
        "uncited_claims": uncited_claims,
        "numeric_validation": numeric,
    }


__all__ = ["validate_claim_grounding"]
