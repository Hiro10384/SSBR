"""Data contracts for page-addressable patent extraction."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class PatentPage:
    page_number: int
    text: str
    method: str
    confidence: float
    corrections: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> "PatentPage":
        return cls(
            page_number=int(value["page_number"]),
            text=str(value.get("text") or ""),
            method=str(value.get("method") or "unreadable"),
            confidence=float(value.get("confidence") or 0.0),
            corrections=tuple(str(item) for item in value.get("corrections") or []),
        )


@dataclass(frozen=True)
class PatentExtraction:
    source_path: str
    source_sha256: str
    publication_number: str
    source_language: str
    page_count: int
    pages: tuple[PatentPage, ...]
    full_text: str
    quality_status: str
    ocr_page_count: int
    unreadable_pages: tuple[int, ...]

    def to_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value["pages"] = [page.to_dict() for page in self.pages]
        value["unreadable_pages"] = list(self.unreadable_pages)
        return value

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> "PatentExtraction":
        return cls(
            source_path=str(value.get("source_path") or ""),
            source_sha256=str(value.get("source_sha256") or ""),
            publication_number=str(value.get("publication_number") or ""),
            source_language=str(value.get("source_language") or "unknown"),
            page_count=int(value.get("page_count") or 0),
            pages=tuple(PatentPage.from_dict(item) for item in value.get("pages") or []),
            full_text=str(value.get("full_text") or ""),
            quality_status=str(value.get("quality_status") or "needs_review"),
            ocr_page_count=int(value.get("ocr_page_count") or 0),
            unreadable_pages=tuple(
                int(item) for item in value.get("unreadable_pages") or []
            ),
        )


