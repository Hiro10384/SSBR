"""Contracts and validators for canonical derived interpretation documents."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

import yaml


INTERPRETATION_TYPES = ("mechanical", "dsc", "nmr", "tem")
AVAILABILITY_STATES = (
    "available",
    "not_reported",
    "insufficient_evidence",
)
LOCALES = ("zh", "en")
PIPELINE_VERSION = "ssbr-derived-v1.1"

_FRONT_MATTER_RE = re.compile(
    r"\A---[ \t]*\r?\n(?P<yaml>.*?)\r?\n---(?:[ \t]*\r?\n|\Z)",
    re.DOTALL,
)
_PAGE_LOCATOR_RE = re.compile(r"\bPDF_PAGE:(\d+)\b")
_CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
_REQUIRED_METADATA = (
    "schema_version",
    "visible_id",
    "internal_id",
    "library",
    "document_type",
    "interpretation_type",
    "locale",
    "availability",
    "evidence_status",
    "source_sha256",
    "full_text_sha256",
    "skill_name",
    "skill_version",
    "pipeline_version",
    "evidence_count",
)


class DerivedContractError(ValueError):
    """Raised when a derived document or bundle violates its contract."""


@dataclass(frozen=True)
class ParsedDerivedDocument:
    metadata: dict[str, Any]
    body: str
    page_locators: tuple[int, ...]


@dataclass(frozen=True)
class BundleValidation:
    ok: bool
    file_count: int
    available_documents: int
    placeholder_documents: int
    page_locator_count: int


def derived_filenames(interpretation_type: str) -> tuple[str, str, str]:
    domain = str(interpretation_type or "").strip().lower()
    if domain not in INTERPRETATION_TYPES:
        raise DerivedContractError(
            f"Invalid interpretation_type: {interpretation_type!r}"
        )
    return f"{domain}.md", f"{domain}_zh.md", f"{domain}_en.md"


def normalize_evidence_text(value: str) -> str:
    """Normalize source evidence exactly as the renderer and validator do."""

    return re.sub(r"\s+", " ", str(value or "").replace("\ufeff", "")).strip()


def evidence_sha256(value: str) -> str:
    return hashlib.sha256(normalize_evidence_text(value).encode("utf-8")).hexdigest()


def _require_string(metadata: dict[str, Any], field: str) -> str:
    value = str(metadata.get(field) or "").strip()
    if not value:
        raise DerivedContractError(f"Missing or empty metadata field: {field}")
    return value


def _validate_metadata(metadata: dict[str, Any]) -> None:
    missing = [field for field in _REQUIRED_METADATA if field not in metadata]
    if missing:
        raise DerivedContractError(f"Missing metadata fields: {missing}")
    if int(metadata.get("schema_version") or 0) != 1:
        raise DerivedContractError("schema_version must be 1")
    domain = _require_string(metadata, "interpretation_type").lower()
    if domain not in INTERPRETATION_TYPES:
        raise DerivedContractError(f"Invalid interpretation_type: {domain}")
    locale = _require_string(metadata, "locale").lower()
    if locale not in LOCALES:
        raise DerivedContractError(f"Invalid locale: {locale}")
    availability = _require_string(metadata, "availability").lower()
    if availability not in AVAILABILITY_STATES:
        raise DerivedContractError(f"Invalid availability: {availability}")
    for field in ("source_sha256", "full_text_sha256"):
        digest = _require_string(metadata, field).lower()
        if not _SHA256_RE.fullmatch(digest):
            raise DerivedContractError(f"{field} must be a lowercase SHA-256 digest")
    try:
        evidence_count = int(metadata.get("evidence_count"))
    except (TypeError, ValueError) as exc:
        raise DerivedContractError("evidence_count must be an integer") from exc
    if evidence_count < 0:
        raise DerivedContractError("evidence_count cannot be negative")
    if availability == "available" and evidence_count < 1:
        raise DerivedContractError("available documents require evidence_count >= 1")
    if metadata.get("pipeline_version") != PIPELINE_VERSION:
        raise DerivedContractError(
            f"pipeline_version must be {PIPELINE_VERSION}"
        )


def _validate_evidence_rows(body: str) -> None:
    """Validate renderer-owned source rows when present.

    The contract deliberately validates only rows with a PDF locator and a
    64-character digest. Other Markdown tables are domain result tables.
    """

    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line.startswith("|") or "PDF_PAGE:" not in line:
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 3:
            raise DerivedContractError("Malformed evidence table row")
        locator_cell, evidence_cell, digest_cell = cells[0], cells[1], cells[-1]
        if not _PAGE_LOCATOR_RE.search(locator_cell):
            continue
        digest = digest_cell.lower()
        if not _SHA256_RE.fullmatch(digest):
            raise DerivedContractError("Evidence row is missing a valid SHA-256")
        # The English projection may show an English evidence synopsis while
        # retaining the hash of the original-language source excerpt. Source
        # membership is checked by the generation/audit pipeline against the
        # package-local candidate manifest.


def parse_derived_document(content: str) -> ParsedDerivedDocument:
    text = str(content or "")
    match = _FRONT_MATTER_RE.match(text)
    if not match:
        raise DerivedContractError("Derived document requires YAML front matter")
    try:
        metadata = yaml.safe_load(match.group("yaml")) or {}
    except yaml.YAMLError as exc:
        raise DerivedContractError(f"Invalid YAML front matter: {exc}") from exc
    if not isinstance(metadata, dict):
        raise DerivedContractError("YAML front matter must be a mapping")
    _validate_metadata(metadata)
    body = text[match.end() :].strip()
    if not body:
        raise DerivedContractError("Derived document body cannot be empty")
    _validate_evidence_rows(body)
    locators = tuple(int(value) for value in _PAGE_LOCATOR_RE.findall(body))
    if metadata["availability"] == "available" and not locators:
        raise DerivedContractError("available documents require PDF_PAGE evidence")
    return ParsedDerivedDocument(
        metadata=dict(metadata),
        body=body,
        page_locators=locators,
    )


def _validate_identity(
    parsed: ParsedDerivedDocument,
    *,
    visible_id: str,
    internal_id: str,
    domain: str,
    locale: str,
) -> None:
    expected = {
        "visible_id": visible_id,
        "internal_id": internal_id,
        "interpretation_type": domain,
        "locale": locale,
    }
    for field, value in expected.items():
        if str(parsed.metadata.get(field)) != str(value):
            raise DerivedContractError(
                f"{field} mismatch: {parsed.metadata.get(field)!r} != {value!r}"
            )


def validate_derived_bundle(
    package_dir: str | Path,
    *,
    visible_id: str,
    internal_id: str,
    valid_pages: Iterable[int],
    valid_evidence_hashes: Iterable[str] | None = None,
) -> BundleValidation:
    root = Path(package_dir)
    page_set = {int(value) for value in valid_pages}
    evidence_hashes = (
        {str(value).lower() for value in valid_evidence_hashes}
        if valid_evidence_hashes is not None
        else None
    )
    file_count = 0
    available = 0
    placeholders = 0
    locator_count = 0

    for domain in INTERPRETATION_TYPES:
        base_name, zh_name, en_name = derived_filenames(domain)
        paths = {
            "base": root / base_name,
            "zh": root / zh_name,
            "en": root / en_name,
        }
        missing = [path.name for path in paths.values() if not path.is_file()]
        if missing:
            raise DerivedContractError(
                f"Derived bundle is missing files for {domain}: {missing}"
            )
        base_bytes = paths["base"].read_bytes()
        zh_bytes = paths["zh"].read_bytes()
        if base_bytes != zh_bytes:
            raise DerivedContractError(
                f"{base_name} and {zh_name} must be byte-identical"
            )

        for key, locale in (("base", "zh"), ("zh", "zh"), ("en", "en")):
            content = paths[key].read_text(encoding="utf-8")
            parsed = parse_derived_document(content)
            _validate_identity(
                parsed,
                visible_id=visible_id,
                internal_id=internal_id,
                domain=domain,
                locale=locale,
            )
            unknown_pages = sorted(set(parsed.page_locators) - page_set)
            if unknown_pages:
                raise DerivedContractError(
                    f"{paths[key].name} references unknown page(s): {unknown_pages}"
                )
            if locale == "en" and _CJK_RE.search(content):
                raise DerivedContractError(
                    f"{paths[key].name} contains CJK characters"
                )
            if evidence_hashes is not None:
                for raw_line in parsed.body.splitlines():
                    if "PDF_PAGE:" not in raw_line:
                        continue
                    cells = [
                        cell.strip().lower()
                        for cell in raw_line.strip().strip("|").split("|")
                    ]
                    if cells and _SHA256_RE.fullmatch(cells[-1]):
                        if cells[-1] not in evidence_hashes:
                            raise DerivedContractError(
                                f"{paths[key].name} references unknown evidence hash"
                            )
            if parsed.metadata["availability"] == "available":
                available += 1
            else:
                placeholders += 1
            locator_count += len(parsed.page_locators)
            file_count += 1

        if (paths["zh"].read_text(encoding="utf-8").count("|---") !=
                paths["en"].read_text(encoding="utf-8").count("|---")):
            raise DerivedContractError(
                f"{domain} bilingual Markdown table structure differs"
            )

    return BundleValidation(
        ok=True,
        file_count=file_count,
        available_documents=available,
        placeholder_documents=placeholders,
        page_locator_count=locator_count,
    )


__all__ = [
    "AVAILABILITY_STATES",
    "BundleValidation",
    "DerivedContractError",
    "INTERPRETATION_TYPES",
    "LOCALES",
    "PIPELINE_VERSION",
    "ParsedDerivedDocument",
    "derived_filenames",
    "evidence_sha256",
    "normalize_evidence_text",
    "parse_derived_document",
    "validate_derived_bundle",
]
