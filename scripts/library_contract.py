"""Canonical three-library identity and classification contract for SSBR."""

from __future__ import annotations

import re
import unicodedata
import uuid
from enum import Enum


class Library(str, Enum):
    JOURNAL = "journal"
    THESIS = "thesis"
    PATENT = "patent"


class DocumentType(str, Enum):
    JOURNAL_ARTICLE = "journal_article"
    THESIS = "thesis"
    PATENT = "patent"


class QualityStatus(str, Enum):
    PENDING_REVIEW = "pending_review"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    QUARANTINED = "quarantined"


ACTIVE_LIBRARIES = (Library.JOURNAL, Library.THESIS, Library.PATENT)

_PREFIXES = {
    Library.JOURNAL: "Journal",
    Library.THESIS: "Thesis",
    Library.PATENT: "Patent",
}

_DOCUMENT_TYPES = {
    Library.JOURNAL: DocumentType.JOURNAL_ARTICLE,
    Library.THESIS: DocumentType.THESIS,
    Library.PATENT: DocumentType.PATENT,
}

_LABELS = {
    Library.JOURNAL: {"zh": "期刊文献库", "en": "Journal Literature Database"},
    Library.THESIS: {"zh": "学位论文库", "en": "Thesis Database"},
    Library.PATENT: {"zh": "专利数据库", "en": "Patent Database"},
}

_VISIBLE_ID_RE = re.compile(r"\A(Journal|Thesis|Patent)-(\d{3,})\Z")
_LEGACY_THESIS_ID_RE = re.compile(r"\A(?:CN_Thesis|EN_Thesis)-\d{3,}\Z")
_UUID_NAMESPACE = uuid.UUID("90448389-4816-5d84-8a25-c3e84fa495ea")


def coerce_library(value: Library | str) -> Library:
    if isinstance(value, Library):
        return value
    return Library(str(value).strip().lower())


def library_label(library: Library | str, locale: str = "zh") -> str:
    library = coerce_library(library)
    language = "en" if str(locale).lower().startswith("en") else "zh"
    return _LABELS[library][language]


def document_type_for_library(library: Library | str) -> DocumentType:
    return _DOCUMENT_TYPES[coerce_library(library)]


def validate_library_document_type(
    library: Library | str,
    document_type: DocumentType | str,
) -> bool:
    try:
        actual = document_type if isinstance(document_type, DocumentType) else DocumentType(document_type)
        return _DOCUMENT_TYPES[coerce_library(library)] == actual
    except ValueError:
        return False


def format_visible_id(library: Library | str, sequence: int) -> str:
    library = coerce_library(library)
    if sequence < 1:
        raise ValueError("Visible document sequence must be positive")
    return f"{_PREFIXES[library]}-{sequence:03d}"


def library_for_visible_id(visible_id: str) -> Library:
    match = _VISIBLE_ID_RE.fullmatch(str(visible_id).strip())
    if not match:
        raise ValueError(f"Invalid visible document ID: {visible_id!r}")
    prefix = match.group(1)
    return next(library for library, value in _PREFIXES.items() if value == prefix)


def visible_id_sequence(visible_id: str) -> int:
    match = _VISIBLE_ID_RE.fullmatch(str(visible_id).strip())
    if not match:
        raise ValueError(f"Invalid visible document ID: {visible_id!r}")
    return int(match.group(2))


def is_legacy_thesis_visible_id(visible_id: object) -> bool:
    """Return whether *visible_id* is an old language-split thesis identifier.

    Legacy IDs are accepted only by alias-resolution boundaries. They are not
    valid inputs to :func:`format_visible_id` or :func:`library_for_visible_id`,
    which prevents new records from reintroducing the retired taxonomy.
    """

    return bool(_LEGACY_THESIS_ID_RE.fullmatch(str(visible_id or "").strip()))


def normalize_doi(value: object) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).strip().lower()
    text = re.sub(r"\A(?:https?://)?(?:dx\.)?doi\.org/", "", text)
    text = re.sub(r"\Adoi\s*:\s*", "", text)
    return text.rstrip(".,;，。； ")


def normalize_title(value: object) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).casefold()
    text = text.replace("–", "-").replace("—", "-")
    text = re.sub(r"[^\w\s]+", " ", text, flags=re.UNICODE)
    text = re.sub(r"[_\s]+", " ", text).strip()
    return text


def canonical_internal_id(
    *,
    source_sha256: str = "",
    doi: str = "",
    title: str = "",
    stable_old_id: str = "",
) -> str:
    source_hash = re.sub(r"[^0-9a-f]", "", str(source_sha256).lower())
    normalized_doi = normalize_doi(doi)
    if normalized_doi:
        # DOI is a document identity and remains stable when a better PDF export
        # replaces the source bytes. SHA-256 remains the strongest fallback for
        # records without a DOI.
        identity = f"doi:{normalized_doi}"
    elif len(source_hash) == 64:
        identity = f"sha256:{source_hash}"
    else:
        normalized_title = normalize_title(title)
        stable_id = str(stable_old_id or "").strip().casefold()
        if not normalized_title and not stable_id:
            raise ValueError("A source hash, DOI, title, or stable old ID is required")
        identity = f"title:{normalized_title}|old:{stable_id}"
    return str(uuid.uuid5(_UUID_NAMESPACE, identity))


__all__ = [
    "ACTIVE_LIBRARIES",
    "DocumentType",
    "Library",
    "QualityStatus",
    "canonical_internal_id",
    "coerce_library",
    "document_type_for_library",
    "format_visible_id",
    "is_legacy_thesis_visible_id",
    "library_for_visible_id",
    "library_label",
    "normalize_doi",
    "normalize_title",
    "validate_library_document_type",
    "visible_id_sequence",
]


