"""Rollback-safe SSBR three-library migration primitives and CLI."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import sys
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import re

import fitz
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.library_contract import (
    ACTIVE_LIBRARIES,
    Library,
    QualityStatus,
    canonical_internal_id,
    document_type_for_library,
    format_visible_id,
    normalize_doi,
    normalize_title,
)
from scripts.document_quality import audit_image, audit_text


@dataclass
class MigrationCandidate:
    old_id: str
    title: str
    author: str
    year: int | None
    source_sha256: str
    doi: str
    library: Library
    quality_status: QualityStatus
    source_path: str
    quality_score: float = 0.0
    current_source_type: str = ""
    language: str = ""
    institution: str = ""
    journal_name: str = ""
    summary_path: str = ""
    extracted_text_path: str = ""
    quality_failures: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    old_aliases: list[dict[str, str]] = field(default_factory=list)
    old_ids: list[str] = field(default_factory=list)
    internal_id: str = ""
    visible_id: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.library, Library):
            self.library = Library(self.library)
        if not isinstance(self.quality_status, QualityStatus):
            self.quality_status = QualityStatus(self.quality_status)
        self.old_id = str(self.old_id).strip()
        self.old_ids = sorted(set(self.old_ids or ([self.old_id] if self.old_id else [])))
        if not self.old_aliases and self.old_id:
            self.old_aliases = [
                {"old_id": self.old_id, "old_source_type": self.current_source_type or "unknown"}
            ]
        self.old_aliases = sorted(
            {
                (
                    str(alias.get("old_id") or "").strip(),
                    str(alias.get("old_source_type") or "unknown").strip(),
                )
                for alias in self.old_aliases
                if str(alias.get("old_id") or "").strip()
            }
        )
        self.old_aliases = [
            {"old_id": old_id, "old_source_type": source_type}
            for old_id, source_type in self.old_aliases
        ]
        self.quality_failures = sorted(set(self.quality_failures))
        self.source_sha256 = str(self.source_sha256 or "").strip().lower()
        self.doi = normalize_doi(self.doi)
        if not self.internal_id:
            self.internal_id = canonical_internal_id(
                source_sha256=self.source_sha256,
                doi=self.doi,
                title=self.title,
                stable_old_id=self.old_id,
            )


def _dedup_keys(candidate: MigrationCandidate) -> tuple[tuple[str, ...], ...]:
    keys: list[tuple[str, ...]] = []
    if len(candidate.source_sha256) == 64:
        keys.append(("sha256", candidate.source_sha256))
    doi = normalize_doi(candidate.doi)
    if doi:
        keys.append(("doi", doi))
    title = normalize_title(candidate.title)
    author = normalize_title(candidate.author)
    year = str(candidate.year or "")
    if title and (author or year):
        keys.append(("bibliographic", title, author, year))
    if not keys:
        keys.append(("old_id", candidate.old_id.casefold()))
    return tuple(keys)


def _candidate_rank(candidate: MigrationCandidate) -> tuple[int, float, int, int, int]:
    accepted = int(candidate.quality_status == QualityStatus.ACCEPTED)
    source_exists = int(bool(candidate.source_path and Path(candidate.source_path).exists()))
    metadata_count = sum(bool(value) for value in (candidate.title, candidate.author, candidate.year, candidate.doi))
    canonical_source = int(candidate.current_source_type in {"journal", "thesis"})
    return (accepted, float(candidate.quality_score), source_exists, metadata_count, canonical_source)


def deduplicate_candidates(candidates: Iterable[MigrationCandidate]) -> list[MigrationCandidate]:
    values = list(candidates)
    parents = list(range(len(values)))

    def find(index: int) -> int:
        while parents[index] != index:
            parents[index] = parents[parents[index]]
            index = parents[index]
        return index

    def union(left: int, right: int) -> None:
        left_root, right_root = find(left), find(right)
        if left_root != right_root:
            parents[max(left_root, right_root)] = min(left_root, right_root)

    key_owner: dict[tuple[str, ...], int] = {}
    for index, candidate in enumerate(values):
        for key in _dedup_keys(candidate):
            owner = key_owner.setdefault(key, index)
            union(index, owner)

    groups: dict[int, list[MigrationCandidate]] = {}
    for index, candidate in enumerate(values):
        groups.setdefault(find(index), []).append(candidate)

    records: list[MigrationCandidate] = []
    for group in sorted(groups.values(), key=lambda items: min(item.old_id for item in items)):
        best_rank = max(_candidate_rank(item) for item in group)
        primary = sorted(
            (item for item in group if _candidate_rank(item) == best_rank),
            key=lambda item: item.old_id,
        )[0]
        primary.old_ids = sorted({old_id for item in group for old_id in item.old_ids if old_id})
        primary.old_aliases = [
            {"old_id": old_id, "old_source_type": source_type}
            for old_id, source_type in sorted(
                {
                    (
                        alias["old_id"],
                        alias["old_source_type"],
                    )
                    for item in group
                    for alias in item.old_aliases
                }
            )
        ]
        primary.quality_failures = sorted(
            {failure for item in group for failure in item.quality_failures}
        )
        primary.internal_id = canonical_internal_id(
            source_sha256=primary.source_sha256,
            doi=primary.doi,
            title=primary.title,
            stable_old_id=primary.old_ids[0] if primary.old_ids else primary.old_id,
        )
        records.append(primary)
    return records


_UNRECOVERABLE_GLYPH_RE = re.compile(r"[\ufffd\ue000-\uf8ff]+")


def sanitize_extracted_page_text(text: str, *, page_number: int) -> tuple[str, dict[str, int]]:
    """Replace undecodable glyph runs with an explicit source-page locator."""

    content = str(text or "")
    replacement_count = sum(ord(char) == 0xFFFD for char in content)
    private_use_count = sum(0xE000 <= ord(char) <= 0xF8FF for char in content)
    marker = f"[不可识别符号，见原 PDF 第 {int(page_number)} 页页图]"
    sanitized = _UNRECOVERABLE_GLYPH_RE.sub(marker, content)
    return sanitized, {
        "page_number": int(page_number),
        "replacement_count": replacement_count,
        "private_use_count": private_use_count,
    }


def _parse_json_cell(value: Any, default: Any) -> Any:
    if value in (None, ""):
        return default
    if isinstance(value, (list, dict)):
        return value
    try:
        return json.loads(str(value))
    except (TypeError, json.JSONDecodeError):
        return default


def _int_or_none(value: Any) -> int | None:
    try:
        result = int(str(value).strip())
    except (TypeError, ValueError):
        return None
    return result if result > 0 else None


def _float(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _quality_status_for_inventory_row(row: dict[str, Any], failures: list[str]) -> QualityStatus:
    remediable = {"replacement_characters"}
    hard = {
        "source_pdf_not_matched",
        "source_pdf_unreadable",
        "incomplete_thesis_source",
        "suspected_mojibake",
        "unreadable_symbol_run",
        "text_too_short",
        "unsupported_document_category_or_language",
    }
    if hard.intersection(failures):
        return QualityStatus.QUARANTINED
    if set(failures).issubset(remediable) or row.get("quality_status") == "pending_review":
        return QualityStatus.ACCEPTED
    return QualityStatus.QUARANTINED


def load_inventory_candidates(path: str | Path) -> tuple[list[MigrationCandidate], list[dict[str, Any]]]:
    inventory_path = Path(path)
    with inventory_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    candidates: list[MigrationCandidate] = []
    for row in rows:
        failures = [str(item) for item in _parse_json_cell(row.get("quality_failures"), [])]
        library_value = str(row.get("proposed_library") or "").strip()
        if not library_value:
            failures.append("unsupported_document_category_or_language")
            # The enum is required by the in-memory contract. These records are
            # evidence-only and cannot receive a formal visible ID.
            library_value = Library.JOURNAL.value
        candidate = MigrationCandidate(
            old_id=str(row.get("old_id") or "").strip(),
            title=str(row.get("title") or "").strip(),
            author=str(row.get("author") or "").strip(),
            year=_int_or_none(row.get("year")),
            source_sha256=str(row.get("source_sha256") or "").strip(),
            doi=str(row.get("doi") or "").strip(),
            library=Library(library_value),
            quality_status=_quality_status_for_inventory_row(row, failures),
            source_path=str(row.get("source_pdf") or "").strip(),
            quality_score=_float(row.get("quality_score")),
            current_source_type=str(row.get("current_library") or "").strip(),
            language=str(row.get("detected_language") or "unknown").strip(),
            institution=str(row.get("institution") or "").strip(),
            journal_name=str(row.get("journal_name") or "").strip(),
            summary_path=str(row.get("summary_path") or "").strip(),
            extracted_text_path=str(row.get("extracted_text_path") or "").strip(),
            quality_failures=failures,
            metadata={"inventory": dict(row)},
        )
        candidates.append(candidate)
    return candidates, rows


def _sha256_file(path: Path, block_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(block_size):
            digest.update(block)
    return digest.hexdigest()


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields: list[str] = []
    for row in rows:
        for field_name in row:
            if field_name not in fields:
                fields.append(field_name)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    key: json.dumps(value, ensure_ascii=False, sort_keys=True)
                    if isinstance(value, (dict, list, tuple))
                    else value
                    for key, value in row.items()
                }
            )


_FRONT_MATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n?", re.DOTALL)


def _summary_body(path: Path) -> str:
    if not path.exists():
        return ""
    content = path.read_text(encoding="utf-8", errors="replace")
    return _FRONT_MATTER_RE.sub("", content, count=1).strip()


def _english_summary_index(english_root: Path) -> dict[str, Path]:
    index: dict[str, Path] = {}
    roots = (
        english_root / "dataset" / "interpretations",
        english_root / "Thesis",
        english_root / "english_literature_kb",
        english_root / "english_literature_kb_extended",
    )
    for root in roots:
        if not root.exists():
            continue
        for summary_path in sorted(root.glob("*/summary.md")):
            index.setdefault(summary_path.parent.name, summary_path)
    return index


def _canonical_front_matter(record: MigrationCandidate, *, batch_id: str) -> str:
    data = {
        "internal_id": record.internal_id,
        "visible_id": record.visible_id or None,
        "library": record.library.value,
        "document_type": document_type_for_library(record.library).value,
        "language": record.language,
        "title": record.title,
        "author": record.author or None,
        "year": record.year,
        "doi": record.doi or None,
        "aliases": record.old_aliases,
        "quality_status": record.quality_status.value,
        "migration_batch_id": batch_id,
    }
    return "---\n" + yaml.safe_dump(
        data, allow_unicode=True, sort_keys=False, width=1000
    ) + "---\n"


def _write_canonical_summaries(
    record: MigrationCandidate,
    package_dir: Path,
    *,
    batch_id: str,
    english_summaries: dict[str, Path],
) -> dict[str, str]:
    front_matter = _canonical_front_matter(record, batch_id=batch_id)
    source_summary = Path(record.summary_path) if record.summary_path else Path()
    zh_body = _summary_body(source_summary) if source_summary.is_file() else ""
    if not zh_body:
        zh_body = (
            f"# {record.title}\n\n"
            "## 规范记录\n\n"
            "本记录由三库迁移批次从原始 PDF 建立；完整正文与逐页定位见 `full_text.md`。"
        )
    zh_path = package_dir / "summary_zh.md"
    zh_path.write_text(front_matter + zh_body.rstrip() + "\n", encoding="utf-8")
    if not audit_text(zh_path.read_text(encoding="utf-8"), minimum_chars=80).acceptable:
        zh_body = (
            f"# {record.title}\n\n"
            "## 规范记录\n\n"
            "旧摘要未通过迁移质量门禁，未复制到正式摘要。"
            "本记录的完整逐页原文与来源定位见 `full_text.md` 和 `source.pdf`。"
        )
        zh_path.write_text(front_matter + zh_body + "\n", encoding="utf-8")

    en_source = next(
        (english_summaries[old_id] for old_id in record.old_ids if old_id in english_summaries),
        None,
    )
    en_body = _summary_body(en_source) if en_source else ""
    if not en_body:
        en_body = (
            f"# {record.title}\n\n"
            "## Canonical record\n\n"
            "This record was rebuilt from the original PDF during the three-library migration. "
            "See `full_text.md` for page-addressable source text."
        )
    en_path = package_dir / "summary_en.md"
    en_path.write_text(front_matter + en_body.rstrip() + "\n", encoding="utf-8")
    if not audit_text(en_path.read_text(encoding="utf-8"), minimum_chars=80).acceptable:
        en_body = (
            f"# {record.title}\n\n"
            "## Canonical record\n\n"
            "The legacy summary did not pass the migration quality gate and was not copied. "
            "See `full_text.md` and `source.pdf` for page-addressable source evidence."
        )
        en_path.write_text(front_matter + en_body + "\n", encoding="utf-8")
    summary_path = package_dir / "summary.md"
    shutil.copy2(zh_path, summary_path)
    return {
        "summary": summary_path.name,
        "summary_zh": zh_path.name,
        "summary_en": en_path.name,
    }


def _extract_pdf_package(source_path: Path, package_dir: Path) -> dict[str, Any]:
    assets_dir = package_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    copied_pdf = package_dir / "source.pdf"
    shutil.copy2(source_path, copied_pdf)
    source_sha256 = _sha256_file(source_path)
    if _sha256_file(copied_pdf) != source_sha256:
        raise RuntimeError(f"Source copy hash mismatch: {source_path}")

    document = fitz.open(source_path)
    if document.needs_pass:
        document.close()
        raise RuntimeError(f"Encrypted PDF requires a password: {source_path}")
    page_sections: list[str] = []
    remediation: list[dict[str, Any]] = []
    image_assets: list[dict[str, Any]] = []
    try:
        for page_index, page in enumerate(document):
            page_number = page_index + 1
            raw_text = page.get_text("text", sort=True).replace("\x00", "")
            raw_text = "".join(
                char
                for char in raw_text
                if ord(char) >= 32 or char in {"\n", "\r", "\t"}
            )
            clean_text, page_report = sanitize_extracted_page_text(
                raw_text, page_number=page_number
            )
            if page_report["replacement_count"] or page_report["private_use_count"]:
                image_name = f"page_{page_number:04d}_source.png"
                image_path = assets_dir / image_name
                pixmap = page.get_pixmap(matrix=fitz.Matrix(200 / 72, 200 / 72), alpha=False)
                pixmap.save(image_path)
                image_quality = audit_image(image_path)
                if not image_quality.acceptable:
                    # Hidden watermark/private-use glyphs can exist on a visually
                    # blank page. Never publish a blank/black image as evidence;
                    # keep the original PDF locator and record the omission.
                    image_path.unlink(missing_ok=True)
                    clean_text = clean_text.replace(
                        f"[不可识别符号，见原 PDF 第 {page_number} 页页图]",
                        f"[不可识别符号，见 source.pdf 第 {page_number} 页]",
                    )
                    page_report.update(
                        {
                            "asset": "",
                            "asset_omitted_reason": list(image_quality.failures),
                        }
                    )
                    remediation.append(page_report)
                    page_sections.append(
                        f"<!-- PDF_PAGE:{page_number} -->\n\n## PDF p.{page_number}\n\n"
                        + (clean_text.strip() or "[本页无可提取文本，内容见原 PDF。]")
                    )
                    continue
                page_report.update(
                    {
                        "asset": f"assets/{image_name}",
                        "asset_sha256": _sha256_file(image_path),
                        "width": image_quality.width,
                        "height": image_quality.height,
                    }
                )
                remediation.append(page_report)
                image_assets.append(
                    {
                        "asset_type": "image",
                        "relative_path": f"assets/{image_name}",
                        "source_sha256": page_report["asset_sha256"],
                        "page_number": page_number,
                        "caption": f"Original PDF page {page_number} rendered for glyph/formula traceability",
                        "quality_status": "accepted",
                        "metadata": {
                            "width": image_quality.width,
                            "height": image_quality.height,
                            "render_dpi": 200,
                            "replacement_count": page_report["replacement_count"],
                            "private_use_count": page_report["private_use_count"],
                        },
                    }
                )
            page_sections.append(
                f"<!-- PDF_PAGE:{page_number} -->\n\n## PDF p.{page_number}\n\n"
                + (clean_text.strip() or "[本页无可提取文本，内容见原 PDF。]")
            )
    finally:
        page_count = document.page_count
        metadata = dict(document.metadata or {})
        document.close()

    full_text = "\n\n".join(page_sections).rstrip() + "\n"
    full_text_path = package_dir / "full_text.md"
    full_text_path.write_text(full_text, encoding="utf-8")
    text_quality = audit_text(full_text, minimum_chars=200)
    return {
        "source_sha256": source_sha256,
        "source_size_bytes": source_path.stat().st_size,
        "page_count": page_count,
        "full_text_chars": len(full_text),
        "full_text_sha256": _sha256_file(full_text_path),
        "text_quality": {
            "acceptable": text_quality.acceptable,
            "failures": list(text_quality.failures),
            "warnings": list(text_quality.warnings),
        },
        "pdf_metadata": metadata,
        "remediation": remediation,
        "assets": [
            {
                "asset_type": "pdf",
                "relative_path": "source.pdf",
                "source_sha256": source_sha256,
                "page_number": None,
                "caption": "Canonical source PDF",
                "quality_status": "accepted",
                "metadata": {"size_bytes": source_path.stat().st_size, "page_count": page_count},
            },
            {
                "asset_type": "text",
                "relative_path": "full_text.md",
                "source_sha256": _sha256_file(full_text_path),
                "page_number": None,
                "caption": "Page-addressable full text extracted with PyMuPDF",
                "quality_status": "accepted" if text_quality.acceptable else "pending_review",
                "metadata": {"char_count": len(full_text)},
            },
            *image_assets,
        ],
    }


def _record_payload(
    record: MigrationCandidate,
    *,
    batch_id: str,
    package_dir: Path,
    package_relative_path: str,
    extraction: dict[str, Any],
) -> dict[str, Any]:
    return {
        "schema_version": 1,
        "migration_batch_id": batch_id,
        "internal_id": record.internal_id,
        "visible_id": record.visible_id or None,
        "library": record.library.value,
        "document_type": document_type_for_library(record.library).value,
        "language": record.language,
        "title": record.title,
        "title_en": "",
        "author": record.author,
        "year": record.year,
        "institution": record.institution,
        "journal_name": record.journal_name,
        "doi": record.doi or None,
        "source_sha256": extraction["source_sha256"],
        "source_path": record.source_path,
        "package_path": str(package_dir.resolve()),
        "package_relative_path": package_relative_path,
        "quality_status": record.quality_status.value,
        "quality_score": record.quality_score,
        "quality_failures_before_remediation": record.quality_failures,
        "aliases": record.old_aliases,
        "extraction": {key: value for key, value in extraction.items() if key != "assets"},
        "assets": extraction["assets"],
    }


def _manifest(root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        if path.name == "manifest.json":
            continue
        rows.append(
            {
                "path": path.relative_to(root).as_posix(),
                "size_bytes": path.stat().st_size,
                "sha256": _sha256_file(path),
            }
        )
    return rows


def build_staging_batch(
    *,
    inventory_path: str | Path,
    batch_id: str,
    staging_parent: str | Path,
    evaluation_dir: str | Path,
    english_root: str | Path,
    snapshot_path: str,
) -> dict[str, Any]:
    staging_root = Path(staging_parent).resolve() / batch_id
    evaluation_root = Path(evaluation_dir).resolve()
    if staging_root.exists():
        raise FileExistsError(
            f"Staging batch already exists and is immutable: {staging_root}. Use a new batch ID."
        )
    if evaluation_root.exists() and any(evaluation_root.iterdir()):
        raise FileExistsError(
            f"Evaluation directory already contains files: {evaluation_root}. Use a new batch ID."
        )
    staging_root.mkdir(parents=True)
    evaluation_root.mkdir(parents=True, exist_ok=True)
    for library in ACTIVE_LIBRARIES:
        (staging_root / library.value).mkdir()
    (staging_root / "quarantine").mkdir()

    candidates, inventory_rows = load_inventory_candidates(inventory_path)
    canonical_records = assign_visible_ids(deduplicate_candidates(candidates))
    english_summaries = _english_summary_index(Path(english_root).resolve())
    mapping_rows: list[dict[str, Any]] = []
    quality_rows: list[dict[str, Any]] = []
    rejected_rows: list[dict[str, Any]] = []
    registry_records: list[dict[str, Any]] = []

    inventory_by_alias = {
        (str(row.get("old_id") or ""), str(row.get("current_library") or "")): row
        for row in inventory_rows
    }
    for index, record in enumerate(
        sorted(canonical_records, key=lambda item: (item.library.value, item.visible_id, item.internal_id)),
        start=1,
    ):
        if not record.source_path or not Path(record.source_path).is_file():
            raise FileNotFoundError(f"Matched source PDF is missing: {record.source_path}")
        if record.quality_status == QualityStatus.ACCEPTED:
            package_relative = f"{record.library.value}/{record.visible_id}"
        else:
            package_relative = f"quarantine/{record.internal_id}"
        package_dir = staging_root / Path(package_relative)
        package_dir.mkdir(parents=True)
        extraction = _extract_pdf_package(Path(record.source_path), package_dir)
        summary_files = _write_canonical_summaries(
            record,
            package_dir,
            batch_id=batch_id,
            english_summaries=english_summaries,
        )
        for summary_name in summary_files.values():
            summary_path = package_dir / summary_name
            extraction["assets"].append(
                {
                    "asset_type": "text",
                    "relative_path": summary_name,
                    "source_sha256": _sha256_file(summary_path),
                    "page_number": None,
                    "caption": f"Canonical summary ({summary_name})",
                    "quality_status": "accepted",
                    "metadata": {"locale": "en" if "_en" in summary_name else "zh"},
                }
            )
        if record.quality_status == QualityStatus.ACCEPTED and not extraction["text_quality"]["acceptable"]:
            raise RuntimeError(
                f"Accepted record failed post-remediation text audit: {record.old_id}: "
                f"{extraction['text_quality']['failures']}"
            )
        payload = _record_payload(
            record,
            batch_id=batch_id,
            package_dir=package_dir,
            package_relative_path=package_relative,
            extraction=extraction,
        )
        _write_json(package_dir / "record.json", payload)
        registry_records.append(payload)

        for alias in record.old_aliases:
            source_row = inventory_by_alias.get(
                (alias["old_id"], alias["old_source_type"]), {}
            )
            mapping_rows.append(
                {
                    "old_id": alias["old_id"],
                    "old_source_type": alias["old_source_type"],
                    "internal_id": record.internal_id,
                    "visible_id": record.visible_id,
                    "library": record.library.value,
                    "quality_status": record.quality_status.value,
                    "title": record.title,
                    "source_sha256": extraction["source_sha256"],
                    "source_pdf": record.source_path,
                    "canonical_package": package_relative,
                    "old_summary_path": source_row.get("summary_path", ""),
                }
            )
        quality_rows.append(
            {
                "internal_id": record.internal_id,
                "visible_id": record.visible_id,
                "library": record.library.value,
                "quality_status": record.quality_status.value,
                "quality_score": record.quality_score,
                "title": record.title,
                "source_pdf": record.source_path,
                "source_sha256": extraction["source_sha256"],
                "pdf_pages": extraction["page_count"],
                "full_text_chars": extraction["full_text_chars"],
                "pre_migration_failures": record.quality_failures,
                "post_text_failures": extraction["text_quality"]["failures"],
                "post_text_warnings": extraction["text_quality"]["warnings"],
                "remediated_page_count": len(extraction["remediation"]),
                "remediation": extraction["remediation"],
                "alias_count": len(record.old_aliases),
            }
        )
        if record.quality_status != QualityStatus.ACCEPTED:
            rejected_rows.append(
                {
                    "internal_id": record.internal_id,
                    "old_ids": record.old_ids,
                    "proposed_library": record.library.value,
                    "title": record.title,
                    "source_pdf": record.source_path,
                    "source_sha256": extraction["source_sha256"],
                    "quality_status": record.quality_status.value,
                    "reasons": record.quality_failures,
                    "canonical_package": package_relative,
                }
            )
        if index % 20 == 0:
            print(f"built {index}/{len(canonical_records)} canonical packages", flush=True)

    accepted_records = [
        record for record in canonical_records if record.quality_status == QualityStatus.ACCEPTED
    ]
    accepted_ids = [record.visible_id for record in accepted_records]
    if len(accepted_ids) != len(set(accepted_ids)) or any(not value for value in accepted_ids):
        raise RuntimeError("Visible ID uniqueness/completeness invariant failed")
    library_counts = Counter(record.library.value for record in accepted_records)
    if set(library_counts) != {library.value for library in ACTIVE_LIBRARIES}:
        raise RuntimeError(f"One or more formal libraries are empty: {dict(library_counts)}")
    if len(mapping_rows) != len(inventory_rows):
        raise RuntimeError(
            f"Alias mapping is incomplete: {len(mapping_rows)} mappings for {len(inventory_rows)} rows"
        )

    _write_csv(evaluation_root / "document_migration_mapping.csv", mapping_rows)
    _write_csv(evaluation_root / "document_quality_report.csv", quality_rows)
    _write_csv(evaluation_root / "rejected_or_quarantined_documents.csv", rejected_rows)
    records_path = evaluation_root / "canonical_records.jsonl"
    records_path.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in registry_records),
        encoding="utf-8",
    )
    manifest = _manifest(staging_root)
    _write_json(staging_root / "manifest.json", manifest)
    result = {
        "batch_id": batch_id,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "snapshot_path": snapshot_path,
        "inventory_path": str(Path(inventory_path).resolve()),
        "staging_root": str(staging_root),
        "evaluation_dir": str(evaluation_root),
        "old_record_count": len(inventory_rows),
        "canonical_record_count": len(canonical_records),
        "accepted_record_count": len(accepted_records),
        "quarantined_record_count": len(canonical_records) - len(accepted_records),
        "accepted_library_counts": dict(sorted(library_counts.items())),
        "mapping_row_count": len(mapping_rows),
        "manifest_file_count": len(manifest),
        "manifest_total_bytes": sum(row["size_bytes"] for row in manifest),
        "artifacts": {
            "mapping": str(evaluation_root / "document_migration_mapping.csv"),
            "quality": str(evaluation_root / "document_quality_report.csv"),
            "quarantine": str(evaluation_root / "rejected_or_quarantined_documents.csv"),
            "canonical_records": str(records_path),
            "manifest": str(staging_root / "manifest.json"),
        },
    }
    _write_json(evaluation_root / "staging_batch_summary.json", result)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build an immutable canonical three-library batch")
    parser.add_argument("--batch-id", required=True)
    parser.add_argument(
        "--inventory",
        default=str(
            PROJECT_ROOT
            / "evaluation"
            / "library_migration"
            / "20260713_initial"
            / "pre_migration_inventory.csv"
        ),
    )
    parser.add_argument(
        "--staging-parent", default=str(PROJECT_ROOT / "knowledge_base" / ".staging")
    )
    parser.add_argument("--evaluation-dir", default="")
    parser.add_argument("--english-root", default=str(PROJECT_ROOT.parent / "SSBR（英文版）"))
    parser.add_argument(
        "--snapshot-path",
        default=str(
            PROJECT_ROOT
            / ".cache"
            / "migration_snapshots"
            / "20260713_212913_three_library_pre_migration"
        ),
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    evaluation_dir = args.evaluation_dir or str(
        PROJECT_ROOT / "evaluation" / "library_migration" / args.batch_id
    )
    result = build_staging_batch(
        inventory_path=args.inventory,
        batch_id=args.batch_id,
        staging_parent=args.staging_parent,
        evaluation_dir=evaluation_dir,
        english_root=args.english_root,
        snapshot_path=args.snapshot_path,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def _record_sort_key(record: MigrationCandidate) -> tuple[int, str, str]:
    year = record.year if isinstance(record.year, int) and record.year > 0 else 9999
    old_id = min(record.old_ids) if record.old_ids else record.old_id
    return (year, normalize_title(record.title), old_id)


def assign_visible_ids(records: Iterable[MigrationCandidate]) -> list[MigrationCandidate]:
    result = list(records)
    for record in result:
        record.visible_id = ""
    for library in ACTIVE_LIBRARIES:
        accepted = sorted(
            (
                record
                for record in result
                if record.library == library and record.quality_status == QualityStatus.ACCEPTED
            ),
            key=_record_sort_key,
        )
        for sequence, record in enumerate(accepted, start=1):
            record.visible_id = format_visible_id(library, sequence)
    return result


__all__ = [
    "MigrationCandidate",
    "assign_visible_ids",
    "build_staging_batch",
    "deduplicate_candidates",
    "load_inventory_candidates",
    "sanitize_extracted_page_text",
]


if __name__ == "__main__":
    raise SystemExit(main())
