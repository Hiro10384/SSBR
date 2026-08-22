"""Build structured evidence packets for reranking and answer generation."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, asdict
from typing import Any, Dict, Iterable, List


@dataclass
class EvidencePacket:
    sample_id: str
    qualified_id: str
    source_type: str
    source_label: str
    document_title: str
    section_heading: str
    hit_chunk: str
    key_values: Dict[str, Any]
    evidence_pages: List[str]
    functional_group: str
    reagent: str
    method: str
    numeric_evidence_eligible: bool
    uncertainty: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    def to_rerank_text(self) -> str:
        fields = [
            f"文献ID: {self.qualified_id}",
            f"来源类型: {self.source_label}",
            f"文献标题: {self.document_title}",
            f"命中章节: {self.section_heading}",
            f"官能团: {self.functional_group}",
            f"试剂: {self.reagent}",
            f"方法: {self.method}",
            f"证据页码: {'; '.join(self.evidence_pages) if self.evidence_pages else '无'}",
            f"数值资格: {'可用于数值计算' if self.numeric_evidence_eligible else '仅作定性证据'}",
            "命中证据:",
            self.hit_chunk,
        ]
        return "\n".join(str(x) for x in fields if x is not None)

    def to_prompt_content(self) -> str:
        value_lines = [
            f"- {name}: {value}"
            for name, value in self.key_values.items()
            if value not in (None, "", "-", "N/A")
        ]
        return "\n".join(
            [
                f"## 证据包 {self.qualified_id}",
                f"- 来源类型: {self.source_label}",
                f"- 文献标题: {self.document_title}",
                f"- 命中章节: {self.section_heading}",
                f"- 官能团: {self.functional_group or '数据不足'}",
                f"- 试剂: {self.reagent or '数据不足'}",
                f"- 方法: {self.method or '数据不足'}",
                f"- 页码证据: {'; '.join(self.evidence_pages) if self.evidence_pages else '数据不足'}",
                f"- 数值计算资格: {'可用' if self.numeric_evidence_eligible else '不可用，仅作定性/机理证据'}",
                "- 关键数值:",
                *(value_lines or ["- 数据不足"]),
                "",
                "### 命中片段",
                self.hit_chunk,
                "",
                f"### 不确定性",
                self.uncertainty,
            ]
        )


class EvidencePacker:
    """Converts ranked candidates into compact, traceable evidence packets."""

    PAGE_RE = re.compile(r"PDF\s*p\.\d+", re.IGNORECASE)

    @staticmethod
    def _is_thesis(source_type: str) -> bool:
        return str(source_type or "").lower() == "thesis"

    def pack(self, results: Iterable[Any]) -> List[EvidencePacket]:
        packets: List[EvidencePacket] = []
        for result in results:
            metadata = getattr(result, "metadata", {}) or {}
            hit_chunk = metadata.get("hit_chunk") or metadata.get("retrieved_chunk") or getattr(result, "content", "")
            full_content = getattr(result, "content", "")
            evidence_pages = sorted(set(self.PAGE_RE.findall(hit_chunk + "\n" + full_content)))
            key_values = self._extract_key_values(full_content)
            result_source_type = str(
                metadata.get("source_type")
                or getattr(result, "source_type", "")
                or "journal"
            )
            numeric_ok = (
                bool(evidence_pages and key_values)
                if self._is_thesis(result_source_type)
                else True
            )
            if "numeric_evidence_eligible" in metadata:
                numeric_ok = str(metadata["numeric_evidence_eligible"]).lower() not in {"false", "0", "no"}
            packets.append(
                EvidencePacket(
                    sample_id=getattr(result, "sample_id", ""),
                    qualified_id=f"{result_source_type}::{getattr(result, 'sample_id', '')}",
                    source_type=result_source_type,
                    source_label=getattr(result, "source_label", metadata.get("source_label", "期刊文献")),
                    document_title=getattr(result, "document_title", metadata.get("document_title", "")),
                    section_heading=metadata.get("section_heading") or metadata.get("hit_section") or "",
                    hit_chunk=self._clip(hit_chunk, 1200),
                    key_values=key_values,
                    evidence_pages=evidence_pages,
                    functional_group=metadata.get("functional_group") or metadata.get("core_functional_group_name") or "",
                    reagent=metadata.get("reagent") or metadata.get("functionalization_agent") or "",
                    method=metadata.get("method") or metadata.get("route") or "",
                    numeric_evidence_eligible=numeric_ok,
                    uncertainty=self._uncertainty(result, numeric_ok, evidence_pages),
                )
            )
        return packets

    def _extract_key_values(self, text: str) -> Dict[str, Any]:
        patterns = {
            "拉伸强度": r"拉伸强度[^\d\-]{0,10}([\d.]+\s*MPa)",
            "断裂伸长率": r"断裂伸长率[^\d\-]{0,10}([\d.]+\s*%)",
            "Tg": r"Tg[^\d\-]{0,10}(-?[\d.]+\s*[℃°C]+)",
            "tanδ@0": r"tan\s*[δd][@\s]*0[℃°C]?[^\d\-]{0,10}([\d.]+)",
            "tanδ@60": r"tan\s*[δd][@\s]*60[℃°C]?[^\d\-]{0,10}([\d.]+)",
            "偶联效率": r"偶联效率[^\d\-]{0,12}([\d.]+\s*%)",
        }
        values: Dict[str, Any] = {}
        for name, pattern in patterns.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                values[name] = match.group(1).strip()
        return values

    def _uncertainty(self, result: Any, numeric_ok: bool, pages: List[str]) -> str:
        if self._is_thesis(getattr(result, "source_type", "journal")) and not numeric_ok:
            return "中文学位论文证据缺少页码或明确单位，数值不得进入计算，仅用于机理和趋势说明。"
        if not pages and self._is_thesis(getattr(result, "source_type", "journal")):
            return "中文学位论文证据暂无明确页码，需谨慎引用。"
        return "证据来自检索命中片段和结构化摘要，具体数值仍需保持来源追溯。"

    def _clip(self, text: str, max_chars: int) -> str:
        text = (text or "").strip()
        return text if len(text) <= max_chars else text[:max_chars] + "\n...[证据片段已截断]"


NUMERIC_CLAIM_RE = re.compile(
    r"(?<![A-Za-z0-9])[+-]?\d+(?:\.\d+)?\s*"
    r"(?:(?:MPa|kPa|wt%|mol%|phr|nm|cm3|min|hr|h)(?![A-Za-z])|%|℃|°C)?",
    re.IGNORECASE,
)


def _normalize_ocr_numeric_text(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", str(text or ""))
    normalized = re.sub(r"(?<=\d)\s*\.\s*(?=\d)", ".", normalized)
    normalized = re.sub(
        r"(?<=\d)\s*(?:hours?|hrs?)\b",
        "h",
        normalized,
        flags=re.IGNORECASE,
    )
    normalized = re.sub(r"(?<=\d)\s*(?=(?:%|MPa|kPa|wt%|mol%|phr|nm|cm3|min|h|hr)\b)", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(
        r"(?<=\d)\s*[\u2019\u2032'`\u00b4]\s*C(?![A-Za-z])",
        "°C",
        normalized,
        flags=re.IGNORECASE,
    )
    normalized = re.sub(
        r"(?<=\d)\s*[^0-9A-Za-z\u4e00-\u9fff]{1,2}\s*C(?![A-Za-z])",
        "°C",
        normalized,
        flags=re.IGNORECASE,
    )
    return normalized


def _numeric_claims(text: str) -> List[str]:
    claims: List[str] = []
    normalized_text = _normalize_ocr_numeric_text(text)
    for match in NUMERIC_CLAIM_RE.finditer(normalized_text):
        value = match.group(0).strip()
        if not value:
            continue
        has_unit = bool(
            re.search(
                r"(MPa|kPa|%|wt%|mol%|phr|℃|°C|nm|cm3|min|h|hr)",
                value,
                re.IGNORECASE,
            )
        )
        has_decimal = "." in value
        if not has_unit and not has_decimal:
            continue
        normalized = re.sub(r"\s+", "", value)
        context = (normalized_text[max(0, match.start() - 16): match.end() + 16] or "").lower()
        if normalized.startswith("10.") and ("doi" in context or "/" in context):
            continue
        if normalized in {"0℃", "0°C", "60℃", "60°C"}:
            # Compact paired notation such as ``tan delta at 0°C/60°C``
            # places the second temperature slightly beyond the generic
            # 16-character numeric window.  Temperatures are conditions, not
            # standalone measured outcomes, so bind them to tan-delta across
            # a wider local clause before validating the actual values.
            temperature_context = (
                normalized_text[max(0, match.start() - 48): match.end() + 48]
                or ""
            ).lower()
            if "tan" in temperature_context or "δ" in temperature_context:
                continue
        claims.append(value)
    return claims


def _packet_to_validation_text(packet: Any) -> str:
    if hasattr(packet, "to_prompt_content"):
        return packet.to_prompt_content()

    if hasattr(packet, "to_dict"):
        packet = packet.to_dict()

    if not isinstance(packet, dict):
        return str(packet or "")

    parts: List[str] = []
    for key in (
        "evidence_text",
        "generation_evidence_text",
        "hit_chunk",
        "content",
        "document_title",
        "section_heading",
        "metric_name",
        "condition",
        "page",
        "citation_key",
    ):
        value = packet.get(key)
        if value not in (None, "", [], {}):
            parts.append(str(value))

    value = packet.get("value")
    unit = packet.get("unit")
    if value not in (None, ""):
        parts.append(f"{value} {unit or ''}".strip())

    for number in packet.get("key_numeric_values") or []:
        parts.append(str(number))

    metadata = packet.get("metadata")
    if isinstance(metadata, dict):
        for key in (
            "generation_evidence_text", "hit_chunk", "retrieved_chunk",
            "document_title", "paper_title", "title",
        ):
            value = metadata.get(key)
            if value not in (None, "", [], {}):
                parts.append(str(value))

    return "\n".join(parts)


def validate_answer_against_packets(answer_text: str, packets: List[Any]) -> Dict[str, Any]:
    """Check that experimental numeric claims in the answer are present in evidence packets."""
    answer_numbers = set(_numeric_claims(answer_text))
    evidence_text = "\n".join(_packet_to_validation_text(packet) for packet in packets)
    evidence_numbers: set[str] = set()
    for number in _numeric_claims(evidence_text):
        normalized = re.sub(r"\s+", "", number)
        evidence_numbers.add(normalized)
        # Source tables encode direction as -33%/+14%, while prose often
        # expresses the same magnitude as "decreased/increased by 33/14%".
        # Only the unsigned alias is added; an explicit opposite sign remains
        # unsupported.
        if re.fullmatch(r"[+-]\d+(?:\.\d+)?%", normalized):
            evidence_numbers.add(normalized[1:])
    unsupported = [
        number for number in answer_numbers
        if number.strip() and re.sub(r"\s+", "", number) not in evidence_numbers
    ]
    return {
        "valid": not unsupported,
        "unsupported_numbers": unsupported,
        "packet_count": len(packets),
    }


def remove_unsupported_numeric_sentences(answer_text: str, unsupported_numbers: List[str]) -> str:
    """Remove only sentences containing unsupported numeric claims."""
    unsupported = [re.sub(r"\s+", "", value) for value in unsupported_numbers if value]
    if not unsupported:
        return answer_text

    kept_lines: List[str] = []
    for line in (answer_text or "").splitlines():
        if not line.strip():
            kept_lines.append(line)
            continue
        parts = re.split(r"(?<=[。！？.!?])\s+|(?<=[。！？])", line)
        kept_parts = []
        for part in parts:
            compact = re.sub(r"\s+", "", part)
            if any(value in compact for value in unsupported):
                continue
            kept_parts.append(part)
        cleaned = " ".join(part.strip() for part in kept_parts if part.strip())
        if cleaned:
            kept_lines.append(cleaned)
    return "\n".join(kept_lines).strip()


def build_evidence_packets(
    ranked_results: Iterable[Any],
    max_text_chars: int = 2200,
) -> List[Dict[str, Any]]:
    """Compatibility facade for the English project's legacy public helper."""

    packets: List[Dict[str, Any]] = []
    for packed in EvidencePacker().pack(ranked_results):
        row = packed.to_dict()
        row.update(
            {
                "source_id": packed.sample_id,
                "section": packed.section_heading,
                "evidence_text": packed.hit_chunk[:max_text_chars],
                "key_numeric_values": list(packed.key_values.values()),
                "page_evidence": "; ".join(packed.evidence_pages),
                "filler_system": "insufficient evidence",
                "process_conditions": "insufficient evidence",
                "uncertainty_notes": [packed.uncertainty] if packed.uncertainty else [],
            }
        )
        packets.append(row)
    return packets


def validate_generated_answer(
    answer_text: str,
    evidence_packets: List[Dict[str, Any]],
    query_text: str = "",
) -> Dict[str, Any]:
    """Compatibility facade backed by the stricter current validator."""

    numeric_packets = [
        packet for packet in evidence_packets
        if not isinstance(packet, dict)
        or bool(packet.get("numeric_evidence_eligible", True))
    ]
    current = validate_answer_against_packets(answer_text, numeric_packets)
    source_ids = {
        str(packet.get("source_id") or packet.get("sample_id") or "").strip()
        for packet in evidence_packets
        if isinstance(packet, dict)
    }
    cited_ids = set(
        re.findall(r"\[\s*((?:SSBR|THESIS|PATENT)-[A-Za-z0-9_-]+)\s*\]", answer_text or "", re.IGNORECASE)
    )
    invalid = sorted(citation for citation in cited_ids if citation not in source_ids)
    unsupported = list(current.get("unsupported_numbers") or [])
    legacy_unsupported: List[str] = []
    for value in unsupported:
        compact = re.sub(r"\s+", "", str(value))
        if re.search(
            rf"{re.escape(str(value).strip())}\s+tan\s*delta",
            str(answer_text or ""),
            re.IGNORECASE,
        ):
            compact += "tandelta"
        legacy_unsupported.append(compact)
    unsupported = legacy_unsupported
    required = ("Recommended functional group", "Recommended reagent", "Evidence limits")
    missing = (
        [label for label in required if label.casefold() not in str(answer_text or "").casefold()]
        if "recommend" in str(query_text or "").casefold()
        else []
    )
    return {
        "passed": not invalid and not unsupported and not missing,
        "valid": not invalid and not unsupported and not missing,
        "invalid_citations": invalid,
        "unsupported_numbers": unsupported,
        "recommendation_missing_fields": missing,
        "evidence_packet_count": len(evidence_packets),
    }


def enforce_evidence_constraints(
    answer_text: str,
    evidence_packets: List[Dict[str, Any]],
    query_text: str = "",
) -> str:
    """Remove unsupported numbers and retain the legacy recommendation schema."""

    validation = validate_generated_answer(answer_text, evidence_packets, query_text=query_text)
    constrained = remove_unsupported_numeric_sentences(
        answer_text,
        validation.get("unsupported_numbers", []),
    )
    if "recommend" not in str(query_text or "").casefold():
        return constrained
    required = ("Recommended functional group", "Recommended reagent", "Evidence limits")
    missing = [label for label in required if label.casefold() not in constrained.casefold()]
    if missing:
        constrained = "\n".join(
            [constrained, *[f"{label}: insufficient evidence" for label in missing]]
        ).strip()
    return constrained
