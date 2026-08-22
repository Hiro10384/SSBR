"""Repair cover metadata for Thesis-046 through Thesis-053.

The affected CNKI PDFs have usable body text layers but image-only cover
fields.  This maintenance script consumes the independently re-extracted
cover OCR, prepares corrected canonical packages and immutable index
candidates, then publishes them with an atomic active-pointer switch.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import chromadb
from chromadb.config import Settings
from sqlalchemy import select
from sqlalchemy.orm import Session

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for value in (PROJECT_ROOT, PROJECT_ROOT / "scripts"):
    if str(value) not in sys.path:
        sys.path.insert(0, str(value))

from scripts.build_canonical_indexes import (  # noqa: E402
    COLLECTIONS,
    PAGE_RE,
    CanonicalChunk,
    _chroma_metadata,
    _evidence_rows,
    _field_chunks,
    _split_text,
    _verify_cold_vector_store,
    chroma_semantic_sha256,
    load_canonical_chunks,
    refresh_batch_manifest,
    vector_file_hash_policy,
)
from scripts.canonical_ingestion import _copy_sqlite_snapshot, _embed_chunks  # noqa: E402
from scripts.canonical_library import (  # noqa: E402
    load_active_batch_pointer,
    resolve_active_index_paths,
    write_active_batch_pointer,
)
from scripts.ingestion_db import (  # noqa: E402
    DocumentAsset,
    DocumentEvidence,
    DocumentRecord,
    create_db_engine,
)
from scripts.library_registry import DEFAULT_REGISTRY_URL  # noqa: E402
from scripts.utils.field_index import FieldIndex  # noqa: E402


REPAIR_ID = "20260726_thesis_046_053_cover_metadata_v1"
GENERATION_ID = "gen-20260726-thesis-cover-v1"
OCR_MARKER = "[封面 OCR 补充文本，仅用于元数据复核]"

CORRECTIONS: dict[str, dict[str, Any]] = {
    "Thesis-046": {
        "old_id": "THESIS-E7F1FAED21AB",
        "source_sha256": "e7f1faed21abc8505ee26eb988871ad1d5004abd3c3f104c68bfb47a13be2c98",
        "year": 2005,
        "date": "2005-06-17",
        "institution_zh": "大连理工大学",
        "institution_en": "Dalian University of Technology",
        "degree_major_zh": "硕士 / 材料学（化工）",
        "degree_major_en": "Master / Materials Science (Chemical Engineering)",
        "advisor_zh": "王玉荣、李杨",
        "advisor_en": "Wang Yurong, Li Yang",
    },
    "Thesis-047": {
        "old_id": "THESIS-B062A36D5AA2",
        "source_sha256": "b062a36d5aa2d660cffadec5fd7725bad0e80e722951c720614e774eb9b24526",
        "year": 2013,
        "date": "2013-06-05",
        "institution_zh": "青岛科技大学",
        "institution_en": "Qingdao University of Science and Technology",
        "degree_major_zh": "硕士 / 高分子化学与物理",
        "degree_major_en": "Master / Polymer Chemistry and Physics",
        "advisor_zh": "赵树高",
        "advisor_en": "Zhao Shugao",
    },
    "Thesis-048": {
        "old_id": "THESIS-2E475896E63A",
        "source_sha256": "2e475896e63a2eb9a903172a7529cc37c4b2df14f1e65e960193c621f261ab90",
        "year": 2010,
        "date": "2010-06-08",
        "institution_zh": "青岛科技大学",
        "institution_en": "Qingdao University of Science and Technology",
        "degree_major_zh": "硕士 / 高分子化学与物理",
        "degree_major_en": "Master / Polymer Chemistry and Physics",
        "advisor_zh": "赵树高",
        "advisor_en": "Zhao Shugao",
    },
    "Thesis-049": {
        "old_id": "THESIS-E4BD79FCFDFD",
        "source_sha256": "e4bd79fcfdfd2b2e9b66098ea97f398eaa064db0a89fb9d1c32be5f3fdcb0cbf",
        "year": 2012,
        "date": "2012-06-11",
        "institution_zh": "青岛科技大学",
        "institution_en": "Qingdao University of Science and Technology",
        "degree_major_zh": "硕士 / 材料学",
        "degree_major_en": "Master / Materials Science",
        "advisor_zh": "吴其晔",
        "advisor_en": "Wu Qiye",
    },
    "Thesis-050": {
        "old_id": "THESIS-ECC348034D15",
        "source_sha256": "ecc348034d153b18b49c13a7006b82d19d3e2b2c316e20e56b647a8b0c5c4e34",
        "year": 2010,
        "date": "2010-06-08",
        "institution_zh": "青岛科技大学",
        "institution_en": "Qingdao University of Science and Technology",
        "degree_major_zh": "硕士 / 材料加工工程",
        "degree_major_en": "Master / Materials Processing Engineering",
        # Preserve the existing second supervisor sourced from the thesis body.
        "advisor_zh": "赵树高教授、张萍教授",
        "advisor_en": "Professor Zhao Shugao, Professor Zhang Ping",
    },
    "Thesis-051": {
        "old_id": "THESIS-B395ABAE00FB",
        "source_sha256": "b395abae00fb1f72314485df3613fa6fe920bb7ca60da3324c68f59f237969e6",
        "year": 2011,
        "date": "2011-06-10",
        "institution_zh": "青岛科技大学",
        "institution_en": "Qingdao University of Science and Technology",
        "degree_major_zh": "硕士 / 材料学",
        "degree_major_en": "Master / Materials Science",
        "advisor_zh": "刘光烨",
        "advisor_en": "Liu Guangye",
    },
    "Thesis-052": {
        "old_id": "THESIS-F3A4A066A8FB",
        "source_sha256": "f3a4a066a8fbb35fba7141b019431386c6a1d4b5f8d51804b3a5f308cd1617dc",
        "year": 2014,
        "date": "2014-04-22",
        "institution_zh": "青岛科技大学",
        "institution_en": "Qingdao University of Science and Technology",
        "degree_major_zh": "专业硕士 / 材料工程",
        "degree_major_en": "Professional Master's / Materials Engineering",
        "advisor_zh": "赵树高",
        "advisor_en": "Zhao Shugao",
    },
    "Thesis-053": {
        "old_id": "THESIS-89E57F1D2272",
        "source_sha256": "89e57f1d22723b516db54c9c4677357d876e11fc1f3af734df7654327ecf96a7",
        "year": 2010,
        "date": "2010-06-20",
        "institution_zh": "南京理工大学",
        "institution_en": "Nanjing University of Science and Technology",
        "degree_major_zh": "硕士 / 材料学",
        "degree_major_en": "Master / Materials Science",
        "advisor_zh": "贾红兵",
        "advisor_en": "Jia Hongbing",
    },
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_path(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def atomic_write(path: Path, data: bytes) -> None:
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    temporary.write_bytes(data)
    os.replace(temporary, path)


def patch_summary(text: str, correction: dict[str, Any], *, locale: str) -> str:
    """Patch only cover-derived metadata in a localized canonical summary."""

    value = re.sub(
        r"(?m)^year:\s*(?:null|\d{4})\s*$",
        f"year: {correction['year']}",
        text,
        count=1,
    )
    if locale == "zh":
        replacements = {
            "学校": correction["institution_zh"],
            "学位/专业": correction["degree_major_zh"],
            "导师": correction["advisor_zh"],
            "年份": str(correction["year"]),
        }
        for label, replacement in replacements.items():
            value, count = re.subn(
                rf"(?m)^\|\s*{re.escape(label)}\s*\|.*\|$",
                f"| {label} | {replacement} |",
                value,
                count=1,
            )
            if count != 1:
                raise ValueError(f"Missing Chinese metadata row: {label}")
        value = re.sub(
            r"(?m)^\|\s*元数据\s*\|.*\|$",
            (
                "| 元数据 | complete | 封面与日期页已复提取并经页图复核；"
                f"年份为 {correction['year']}，学位、专业、机构和导师信息完整 |"
            ),
            value,
            count=1,
        )
    elif locale == "en":
        replacements = {
            "Institution": correction["institution_en"],
            "Degree/Major": correction["degree_major_en"],
            "Degree / Major": correction["degree_major_en"],
            "Supervisor": correction["advisor_en"],
            "Supervisors": correction["advisor_en"],
            "Advisor": correction["advisor_en"],
            "Year": str(correction["year"]),
        }
        matched_groups = {
            "institution": False,
            "degree": False,
            "advisor": False,
            "year": False,
        }
        for label, replacement in replacements.items():
            pattern = rf"(?m)^\|\s*{re.escape(label)}\s*\|.*\|$"
            if re.search(pattern, value):
                value = re.sub(
                    pattern, f"| {label} | {replacement} |", value, count=1
                )
                if label == "Institution":
                    matched_groups["institution"] = True
                elif label.startswith("Degree"):
                    matched_groups["degree"] = True
                elif label in {"Supervisor", "Supervisors", "Advisor"}:
                    matched_groups["advisor"] = True
                elif label == "Year":
                    matched_groups["year"] = True
        if not all(matched_groups.values()):
            missing = [key for key, matched in matched_groups.items() if not matched]
            raise ValueError(f"Missing English metadata rows: {missing}")
        value = re.sub(
            r"(?m)^\|\s*Metadata\s*\|.*\|$",
            (
                "| Metadata | complete | Cover and date pages were re-extracted "
                f"and visually verified; year is {correction['year']} and the "
                "degree, major, institution, and supervisor fields are complete. |"
            ),
            value,
            count=1,
        )
    else:
        raise ValueError(f"Unsupported locale: {locale}")
    return value


def extracted_ocr_pages(extracted_text: str) -> dict[int, str]:
    pages: dict[int, str] = {}
    for match in PAGE_RE.finditer(extracted_text):
        content = match.group("content").strip()
        if OCR_MARKER in content:
            pages[int(match.group("page"))] = content
    if not pages:
        raise ValueError("Re-extracted text contains no cover OCR supplement")
    return pages


def merge_cover_pages(canonical_text: str, ocr_pages: dict[int, str]) -> str:
    """Replace only OCR-targeted cover pages, preserving every body page."""

    seen: set[int] = set()

    def replace(match: re.Match[str]) -> str:
        page = int(match.group("page"))
        if page not in ocr_pages:
            return match.group(0)
        seen.add(page)
        content = ocr_pages[page].strip()
        return f"<!-- PDF_PAGE:{page} -->\n\n## PDF p.{page}\n\n{content}\n\n"

    merged = PAGE_RE.sub(replace, canonical_text)
    missing = sorted(set(ocr_pages) - seen)
    if missing:
        raise ValueError(f"Canonical text is missing OCR target pages: {missing}")
    return merged.rstrip() + "\n"


def chunks_for_record(
    record: dict[str, Any], full_text: str, batch_root: Path
) -> list[CanonicalChunk]:
    chunks: list[CanonicalChunk] = []
    package_path = Path(record["package_path"]).resolve()
    relative = (package_path / "full_text.md").relative_to(batch_root).as_posix()
    global_sequence = 0
    for match in PAGE_RE.finditer(full_text):
        page_number = int(match.group("page"))
        for page_sequence, content in enumerate(
            _split_text(match.group("content"), max_chars=6000)
        ):
            chunk_id = (
                f"{record['visible_id']}::p{page_number:04d}::c{page_sequence:02d}"
            )
            chunks.append(
                CanonicalChunk(
                    chunk_id=chunk_id,
                    internal_id=str(record["internal_id"]),
                    visible_id=str(record["visible_id"]),
                    library="thesis",
                    document_type="thesis",
                    language=str(record.get("language") or "zh"),
                    title=str(record.get("title") or record["visible_id"]),
                    author=str(record.get("author") or ""),
                    year=int(record["year"]),
                    page_number=page_number,
                    section=f"PDF p.{page_number}",
                    chunk_sequence=global_sequence,
                    content=content,
                    content_sha256=sha256_bytes(content.encode("utf-8")),
                    source_locator=f"{relative}#PDF_PAGE:{page_number}",
                    package_path=str(package_path),
                    migration_batch_id=str(record["migration_batch_id"]),
                )
            )
            global_sequence += 1
    return chunks


def _update_asset(
    record: dict[str, Any],
    relative_path: str,
    content: bytes,
    *,
    metadata_updates: dict[str, Any],
) -> None:
    for asset in record.get("assets", []):
        if asset.get("relative_path") != relative_path:
            continue
        asset["source_sha256"] = sha256_bytes(content)
        metadata = dict(asset.get("metadata") or {})
        metadata.update(metadata_updates)
        asset["metadata"] = metadata
        return
    raise ValueError(f"Record is missing asset: {relative_path}")


def prepare_packages(
    batch_root: Path, ocr_root: Path, transaction_root: Path
) -> tuple[dict[str, dict[str, Any]], list[CanonicalChunk], list[str]]:
    prepared_root = transaction_root / "prepared_packages"
    prepared_root.mkdir(parents=True, exist_ok=True)
    prepared: dict[str, dict[str, Any]] = {}
    changed_body_pages: list[str] = []
    affected_chunks: list[CanonicalChunk] = []

    for visible_id, correction in CORRECTIONS.items():
        package = batch_root / "thesis" / visible_id
        record = json.loads((package / "record.json").read_text(encoding="utf-8"))
        if record.get("source_sha256") != correction["source_sha256"]:
            raise ValueError(f"{visible_id}: source SHA-256 guard failed")

        source_json = json.loads(
            (ocr_root / correction["old_id"] / "source.json").read_text(
                encoding="utf-8"
            )
        )
        cover_ocr = source_json.get("cover_ocr") or {}
        if int(cover_ocr.get("primary_year") or 0) != correction["year"]:
            raise ValueError(f"{visible_id}: OCR primary year guard failed")
        if source_json.get("sha256") != correction["source_sha256"]:
            raise ValueError(f"{visible_id}: OCR source SHA-256 guard failed")

        extracted = (
            ocr_root / correction["old_id"] / "extracted_text.md"
        ).read_text(encoding="utf-8")
        ocr_pages = extracted_ocr_pages(extracted)
        original_full_text = (package / "full_text.md").read_text(encoding="utf-8")
        corrected_full_text = merge_cover_pages(original_full_text, ocr_pages)

        original_pages = {
            int(match.group("page")): match.group("content")
            for match in PAGE_RE.finditer(original_full_text)
        }
        corrected_pages = {
            int(match.group("page")): match.group("content")
            for match in PAGE_RE.finditer(corrected_full_text)
        }
        if original_pages.keys() != corrected_pages.keys():
            raise ValueError(f"{visible_id}: page set changed during cover merge")
        changed_pages = [
            page
            for page in original_pages
            if original_pages[page] != corrected_pages[page]
        ]
        if changed_pages != sorted(ocr_pages):
            raise ValueError(
                f"{visible_id}: unexpected changed pages {changed_pages}, "
                f"expected {sorted(ocr_pages)}"
            )
        for page in changed_pages:
            changed_body_pages.append(f"{visible_id}:p{page}")

        summary_zh = patch_summary(
            (package / "summary_zh.md").read_text(encoding="utf-8"),
            correction,
            locale="zh",
        )
        summary_en = patch_summary(
            (package / "summary_en.md").read_text(encoding="utf-8"),
            correction,
            locale="en",
        )
        summary_md = summary_zh

        updated_record = copy.deepcopy(record)
        updated_record["year"] = correction["year"]
        updated_record["institution"] = correction["institution_zh"]
        updated_record["cover_metadata"] = {
            "date": correction["date"],
            "institution_zh": correction["institution_zh"],
            "institution_en": correction["institution_en"],
            "degree_major_zh": correction["degree_major_zh"],
            "degree_major_en": correction["degree_major_en"],
            "advisor_zh": correction["advisor_zh"],
            "advisor_en": correction["advisor_en"],
            "extraction_method": "RapidOCR cover OCR plus visual PDF-page verification",
            "verified_at": "2026-07-26",
            "cover_pages": sorted(ocr_pages),
            "year_candidates": list(cover_ocr.get("year_candidates") or []),
        }
        failures = list(
            updated_record.get("quality_failures_before_remediation") or []
        )
        updated_record["quality_failures_before_remediation"] = [
            item for item in failures if item != "missing_year"
        ]
        extraction = dict(updated_record.get("extraction") or {})
        extraction["full_text_chars"] = len(corrected_full_text)
        extraction["full_text_sha256"] = sha256_bytes(
            corrected_full_text.encode("utf-8")
        )
        extraction["cover_ocr"] = {
            "status": cover_ocr.get("status"),
            "primary_year": cover_ocr.get("primary_year"),
            "year_candidates": cover_ocr.get("year_candidates"),
            "pages": [
                {
                    "page_number": item.get("page_number"),
                    "confidence": item.get("confidence"),
                    "year_candidates": item.get("year_candidates"),
                    "text": item.get("text"),
                }
                for item in cover_ocr.get("pages") or []
            ],
        }
        updated_record["extraction"] = extraction
        localization = dict(updated_record.get("localization") or {})
        localization["summary_zh_sha256"] = sha256_bytes(
            summary_zh.encode("utf-8")
        )
        localization["summary_en_sha256"] = sha256_bytes(
            summary_en.encode("utf-8")
        )
        updated_record["localization"] = localization

        contents = {
            "full_text.md": corrected_full_text.encode("utf-8"),
            "summary.md": summary_md.encode("utf-8"),
            "summary_zh.md": summary_zh.encode("utf-8"),
            "summary_en.md": summary_en.encode("utf-8"),
        }
        _update_asset(
            updated_record,
            "full_text.md",
            contents["full_text.md"],
            metadata_updates={"char_count": len(corrected_full_text)},
        )
        for name, locale in (
            ("summary.md", "zh"),
            ("summary_zh.md", "zh"),
            ("summary_en.md", "en"),
        ):
            _update_asset(
                updated_record,
                name,
                contents[name],
                metadata_updates={"locale": locale, "size_bytes": len(contents[name])},
            )

        record_bytes = (
            json.dumps(updated_record, ensure_ascii=False, indent=2) + "\n"
        ).encode("utf-8")
        contents["record.json"] = record_bytes
        output = prepared_root / visible_id
        output.mkdir(exist_ok=True)
        for name, content in contents.items():
            (output / name).write_bytes(content)
        prepared[visible_id] = {
            "record": updated_record,
            "contents": contents,
            "changed_pages": changed_pages,
        }
        affected_chunks.extend(
            chunks_for_record(updated_record, corrected_full_text, batch_root)
        )

    return prepared, affected_chunks, changed_body_pages


def _replace_lexical_rows(
    source: Path, target: Path, chunks: list[CanonicalChunk]
) -> None:
    _copy_sqlite_snapshot(source, target)
    connection = sqlite3.connect(target)
    try:
        connection.execute("PRAGMA journal_mode=DELETE")
        existing = {
            row[0]
            for row in connection.execute(
                "SELECT chunk_id FROM chunks WHERE visible_id BETWEEN ? AND ?",
                ("Thesis-046", "Thesis-053"),
            )
        }
        incoming = {item.chunk_id for item in chunks}
        if existing != incoming:
            raise ValueError(
                f"Affected chunk ID set changed: existing={len(existing)}, "
                f"incoming={len(incoming)}"
            )
        connection.execute("BEGIN IMMEDIATE")
        for item in chunks:
            values = asdict(item)
            connection.execute(
                """
                UPDATE chunks SET
                    internal_id=:internal_id, visible_id=:visible_id,
                    library=:library, document_type=:document_type,
                    language=:language, title=:title, author=:author, year=:year,
                    page_number=:page_number, section=:section,
                    chunk_sequence=:chunk_sequence, content=:content,
                    content_sha256=:content_sha256,
                    source_locator=:source_locator, package_path=:package_path,
                    migration_batch_id=:migration_batch_id
                WHERE chunk_id=:chunk_id
                """,
                values,
            )
        connection.execute(
            "DELETE FROM chunks_fts WHERE chunk_id IN "
            "(SELECT chunk_id FROM chunks WHERE visible_id BETWEEN ? AND ?)",
            ("Thesis-046", "Thesis-053"),
        )
        connection.executemany(
            """
            INSERT INTO chunks_fts(chunk_id, visible_id, title, author, content)
            VALUES (?,?,?,?,?)
            """,
            [
                (item.chunk_id, item.visible_id, item.title, item.author, item.content)
                for item in chunks
            ],
        )
        connection.commit()
        result = connection.execute("PRAGMA integrity_check").fetchone()
        if not result or str(result[0]).lower() != "ok":
            raise RuntimeError(f"Lexical index integrity check failed: {result}")
    finally:
        connection.close()


def _rebuild_field_thesis(
    source: Path,
    target: Path,
    all_current_chunks: list[CanonicalChunk],
    affected_chunks: list[CanonicalChunk],
) -> dict[str, int]:
    _copy_sqlite_snapshot(source, target)
    replacements = {item.chunk_id: item for item in affected_chunks}
    combined = [
        replacements.get(item.chunk_id, item)
        for item in all_current_chunks
        if item.library == "thesis"
    ]
    incoming_ids = {item.chunk_id for item in affected_chunks}
    if not incoming_ids.issubset({item.chunk_id for item in combined}):
        raise ValueError("Affected chunks are not a subset of the thesis field source")
    index = FieldIndex(target)
    try:
        count = index.rebuild_source("thesis", _field_chunks(combined)["thesis"])
        counts = {
            library: index.source_count(library)
            for library in ("journal", "thesis", "patent")
        }
        counts["thesis_records_written"] = count
        return counts
    finally:
        index.close_current_thread()


def _replace_evidence(
    source: Path, target: Path, affected_chunks: list[CanonicalChunk]
) -> list[dict[str, Any]]:
    replacements = {row["chunk_id"]: row for row in _evidence_rows(affected_chunks)}
    rows: list[dict[str, Any]] = []
    replaced: set[str] = set()
    for line in source.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        chunk_id = str(row.get("chunk_id") or "")
        if chunk_id in replacements:
            row = replacements[chunk_id]
            replaced.add(chunk_id)
        rows.append(row)
    if replaced != replacements.keys():
        missing = sorted(set(replacements) - replaced)
        raise ValueError(f"Evidence replacement missed {len(missing)} chunks")
    target.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
        encoding="utf-8",
    )
    return list(replacements.values())


def _vector_manifest(
    path: Path,
    final_path: Path,
    counts: dict[str, int],
    service: Any,
) -> dict[str, Any]:
    files = []
    for item in sorted(path.rglob("*")):
        if not item.is_file():
            continue
        row: dict[str, Any] = {
            "path": item.relative_to(path).as_posix(),
            "size_bytes": item.stat().st_size,
            "sha256": sha256_path(item),
        }
        policy = vector_file_hash_policy(row["path"])
        if policy:
            row["hash_policy"] = policy
        files.append(row)
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "runtime_path": str(final_path),
        "collection_names": COLLECTIONS,
        "vector_counts": counts,
        "embedding_backend": str(service.backend),
        "embedding_model": str(
            service.local_model_name if service.backend == "local" else service.model
        ),
        "embedding_signature": service.embedding_signature(),
        "semantic_sha256": chroma_semantic_sha256(path),
        "semantic_hash_scope": (
            "collection_metadata+document_metadata+float32_embeddings"
        ),
        "file_count": len(files),
        "total_bytes": sum(item["size_bytes"] for item in files),
        "files": files,
    }


def prepare_indexes(
    batch_root: Path,
    pointer: dict[str, Any],
    transaction_root: Path,
    affected_chunks: list[CanonicalChunk],
) -> dict[str, Any]:
    current = resolve_active_index_paths(
        pointer=pointer, batch_root=batch_root, require_exists=True
    )
    generation_parent = batch_root / "indexes" / "generations"
    generation_parent.mkdir(parents=True, exist_ok=True)
    generation_building = generation_parent / f"{GENERATION_ID}.building"
    generation_final = generation_parent / GENERATION_ID
    if generation_final.exists():
        raise FileExistsError(f"Index generation already exists: {GENERATION_ID}")
    if generation_building.exists():
        if generation_building.parent.resolve() != generation_parent.resolve():
            raise RuntimeError("Unsafe stale generation path")
        shutil.rmtree(generation_building)
    generation_building.mkdir()

    vector_current = Path(current["vector"]).resolve()
    vector_final = vector_current.parent / "chroma.rev-thesis-cover-20260726"
    vector_building = vector_current.parent / (
        "chroma.rev-thesis-cover-20260726.building"
    )
    if vector_final.exists():
        raise FileExistsError(f"Vector revision already exists: {vector_final}")
    if vector_building.exists():
        if vector_building.parent.resolve() != vector_current.parent.resolve():
            raise RuntimeError("Unsafe stale vector path")
        shutil.rmtree(vector_building)

    lexical_target = generation_building / "canonical_fts.sqlite3"
    field_target = generation_building / "canonical_field.sqlite3"
    evidence_target = generation_building / "evidence_records.jsonl"
    _replace_lexical_rows(Path(current["lexical"]), lexical_target, affected_chunks)
    all_current_chunks = load_canonical_chunks(batch_root)
    field_counts = _rebuild_field_thesis(
        Path(current["field"]),
        field_target,
        all_current_chunks,
        affected_chunks,
    )
    evidence_rows = _replace_evidence(
        Path(current["evidence"]), evidence_target, affected_chunks
    )

    changed_ids: set[str] = set()
    connection = sqlite3.connect(Path(current["lexical"]))
    try:
        existing_hashes = dict(
            connection.execute(
                "SELECT chunk_id, content_sha256 FROM chunks "
                "WHERE visible_id BETWEEN ? AND ?",
                ("Thesis-046", "Thesis-053"),
            ).fetchall()
        )
    finally:
        connection.close()
    for item in affected_chunks:
        if existing_hashes.get(item.chunk_id) != item.content_sha256:
            changed_ids.add(item.chunk_id)
    changed_chunks = [item for item in affected_chunks if item.chunk_id in changed_ids]
    service, embeddings = _embed_chunks(changed_chunks)

    shutil.copytree(vector_current, vector_building)
    client = chromadb.PersistentClient(
        path=str(vector_building),
        settings=Settings(anonymized_telemetry=False, allow_reset=False),
    )
    try:
        collection = client.get_collection(COLLECTIONS["thesis"])
        for start in range(0, len(affected_chunks), 128):
            batch = affected_chunks[start : start + 128]
            collection.update(
                ids=[item.chunk_id for item in batch],
                metadatas=[_chroma_metadata(item, service) for item in batch],
            )
        if changed_chunks:
            collection.upsert(
                ids=[item.chunk_id for item in changed_chunks],
                documents=[item.content for item in changed_chunks],
                embeddings=embeddings,
                metadatas=[_chroma_metadata(item, service) for item in changed_chunks],
            )
    finally:
        client.close()
    vector_counts = _verify_cold_vector_store(vector_building)
    runtime_manifest = _vector_manifest(
        vector_building, vector_final, vector_counts, service
    )
    (generation_building / "vector_runtime_manifest.json").write_text(
        json.dumps(runtime_manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    old_index_manifest = json.loads(
        Path(current["index_manifest"]).read_text(encoding="utf-8")
    )
    old_index_manifest.update(
        {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "vector_runtime_path": str(vector_final),
            "vector_runtime_manifest": "vector_runtime_manifest.json",
            "vector_counts": vector_counts,
            "cold_vector_counts": vector_counts,
            "embedding_backend": str(service.backend),
            "embedding_model": str(
                service.local_model_name
                if service.backend == "local"
                else service.model
            ),
            "embedding_signature": service.embedding_signature(),
            "field_counts": {
                library: int(field_counts[library])
                for library in ("journal", "thesis", "patent")
            },
            "repair": {
                "repair_id": REPAIR_ID,
                "affected_visible_ids": sorted(CORRECTIONS),
                "affected_chunk_count": len(affected_chunks),
                "reembedded_chunk_count": len(changed_chunks),
            },
        }
    )
    (generation_building / "index_manifest.json").write_text(
        json.dumps(old_index_manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    artifacts = {
        path.name: {
            "size_bytes": path.stat().st_size,
            "sha256": sha256_path(path),
        }
        for path in sorted(generation_building.iterdir())
        if path.is_file()
    }
    (generation_building / "generation_manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "generation_id": GENERATION_ID,
                "batch_id": pointer["batch_id"],
                "created_at": datetime.now(timezone.utc).isoformat(),
                "repair_id": REPAIR_ID,
                "artifacts": artifacts,
                "vector_runtime_path": str(vector_final),
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    report = {
        "generation_building": str(generation_building),
        "generation_final": str(generation_final),
        "vector_building": str(vector_building),
        "vector_final": str(vector_final),
        "affected_chunk_count": len(affected_chunks),
        "reembedded_chunk_ids": sorted(changed_ids),
        "field_counts": field_counts,
        "vector_counts": vector_counts,
        "evidence_rows": evidence_rows,
        "runtime_manifest": runtime_manifest,
    }
    (transaction_root / "prepared_index_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report


def _backup_packages(batch_root: Path, transaction_root: Path) -> Path:
    backup_root = transaction_root / "pre_fix_packages"
    backup_root.mkdir(exist_ok=True)
    for visible_id in CORRECTIONS:
        source = batch_root / "thesis" / visible_id
        target = backup_root / visible_id
        target.mkdir(exist_ok=True)
        for name in (
            "record.json",
            "full_text.md",
            "summary.md",
            "summary_zh.md",
            "summary_en.md",
        ):
            shutil.copy2(source / name, target / name)
    return backup_root


def _restore_packages(batch_root: Path, backup_root: Path) -> None:
    for visible_id in CORRECTIONS:
        target = batch_root / "thesis" / visible_id
        source = backup_root / visible_id
        for name in (
            "record.json",
            "full_text.md",
            "summary.md",
            "summary_zh.md",
            "summary_en.md",
        ):
            atomic_write(target / name, (source / name).read_bytes())


def _publish_packages(
    batch_root: Path, prepared: dict[str, dict[str, Any]]
) -> None:
    for visible_id, payload in prepared.items():
        package = batch_root / "thesis" / visible_id
        for name, content in payload["contents"].items():
            atomic_write(package / name, content)


def _patch_legacy_front_matter(
    text: str, correction: dict[str, Any], *, locale: str
) -> str:
    value = patch_summary(text, correction, locale=locale)
    degree_zh, discipline_zh = correction["degree_major_zh"].split(" / ", 1)
    degree_en, discipline_en = correction["degree_major_en"].split(" / ", 1)
    fields = (
        {
            "institution": correction["institution_zh"],
            "degree": degree_zh,
            "discipline": discipline_zh,
            "advisor": correction["advisor_zh"],
        }
        if locale == "zh"
        else {
            "institution": correction["institution_en"],
            "degree": degree_en,
            "discipline": discipline_en,
            "advisor": correction["advisor_en"],
        }
    )
    for key, replacement in fields.items():
        value, count = re.subn(
            rf"(?m)^{key}:.*$",
            f"{key}: {replacement}",
            value,
            count=1,
        )
        if count != 1:
            raise ValueError(f"Legacy summary is missing front-matter key: {key}")
    value = re.sub(
        r"(?m)^updated_at:.*$",
        "updated_at: '2026-07-26'",
        value,
        count=1,
    )
    return value


def sync_legacy_artifacts(
    ocr_root: Path, transaction_root: Path
) -> dict[str, Any]:
    """Synchronize non-runtime skill work products in both project roots."""

    roots = {
        "zh": PROJECT_ROOT / "Thesis",
        "en": PROJECT_ROOT.parent / "SSBR（英文版）" / "Thesis",
    }
    backup_root = transaction_root / "pre_fix_legacy"
    changed: list[str] = []
    for locale, root in roots.items():
        if not root.is_dir():
            raise FileNotFoundError(f"Legacy thesis root is missing: {root}")
        for visible_id, correction in CORRECTIONS.items():
            old_id = correction["old_id"]
            source = root / old_id
            if not source.is_dir():
                raise FileNotFoundError(f"Legacy thesis package is missing: {source}")
            backup = backup_root / locale / old_id
            backup.mkdir(parents=True, exist_ok=True)
            for name in ("source.json", "extracted_text.md", "facts.json", "summary.md"):
                if not (backup / name).exists():
                    shutil.copy2(source / name, backup / name)

            ocr_source = ocr_root / old_id
            source_json = json.loads(
                (ocr_source / "source.json").read_text(encoding="utf-8")
            )
            if source_json.get("sha256") != correction["source_sha256"]:
                raise ValueError(f"{visible_id}: legacy OCR SHA-256 guard failed")
            if (
                int((source_json.get("cover_ocr") or {}).get("primary_year") or 0)
                != correction["year"]
            ):
                raise ValueError(f"{visible_id}: legacy OCR year guard failed")

            facts = json.loads((source / "facts.json").read_text(encoding="utf-8"))
            degree_zh, discipline_zh = correction["degree_major_zh"].split(
                " / ", 1
            )
            degree_en, discipline_en = correction["degree_major_en"].split(
                " / ", 1
            )
            facts.update(
                {
                    "institution": (
                        correction["institution_zh"]
                        if locale == "zh"
                        else correction["institution_en"]
                    ),
                    "degree": degree_zh if locale == "zh" else degree_en,
                    "discipline": (
                        discipline_zh if locale == "zh" else discipline_en
                    ),
                    "advisor": (
                        correction["advisor_zh"]
                        if locale == "zh"
                        else correction["advisor_en"]
                    ),
                    "year": correction["year"],
                    "cover_metadata": {
                        "date": correction["date"],
                        "extraction_method": (
                            "RapidOCR cover OCR plus visual PDF-page verification"
                        ),
                        "verified_at": "2026-07-26",
                    },
                }
            )
            summary = _patch_legacy_front_matter(
                (source / "summary.md").read_text(encoding="utf-8"),
                correction,
                locale=locale,
            )
            atomic_write(
                source / "source.json",
                (json.dumps(source_json, ensure_ascii=False, indent=2) + "\n").encode(
                    "utf-8"
                ),
            )
            atomic_write(
                source / "extracted_text.md",
                (ocr_source / "extracted_text.md").read_bytes(),
            )
            atomic_write(
                source / "facts.json",
                (json.dumps(facts, ensure_ascii=False, indent=2) + "\n").encode(
                    "utf-8"
                ),
            )
            atomic_write(source / "summary.md", summary.encode("utf-8"))
            changed.append(f"{locale}:{old_id}")
    result = {"status": "synchronized", "legacy_packages": changed}
    (transaction_root / "legacy_sync.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return result


def _update_registry(
    session: Session,
    prepared: dict[str, dict[str, Any]],
    evidence_rows: Iterable[dict[str, Any]],
) -> None:
    evidence_by_chunk = {row["chunk_id"]: row for row in evidence_rows}
    for visible_id, payload in prepared.items():
        record = payload["record"]
        document = session.scalar(
            select(DocumentRecord).where(DocumentRecord.visible_id == visible_id)
        )
        if document is None:
            raise RuntimeError(f"Registry record is missing: {visible_id}")
        document.year = int(record["year"])
        document.institution = str(record["institution"])
        metadata = dict(document.metadata_json or {})
        metadata["extraction"] = record["extraction"]
        metadata["localization"] = record["localization"]
        metadata["cover_metadata"] = record["cover_metadata"]
        metadata["quality_failures_before_remediation"] = record[
            "quality_failures_before_remediation"
        ]
        document.metadata_json = metadata

        asset_by_path = {asset.relative_path: asset for asset in document.assets}
        record_asset_by_path = {
            asset["relative_path"]: asset for asset in record.get("assets", [])
        }
        for relative_path in (
            "full_text.md",
            "summary.md",
            "summary_zh.md",
            "summary_en.md",
        ):
            db_asset: DocumentAsset | None = asset_by_path.get(relative_path)
            source_asset = record_asset_by_path.get(relative_path)
            if db_asset is None or source_asset is None:
                raise RuntimeError(
                    f"{visible_id}: missing registry/package asset {relative_path}"
                )
            db_asset.source_sha256 = source_asset["source_sha256"]
            db_asset.metadata_json = dict(source_asset.get("metadata") or {})

        for evidence in document.evidence_segments:
            replacement = evidence_by_chunk.get(evidence.chunk_id)
            if replacement is None:
                raise RuntimeError(
                    f"{visible_id}: evidence replacement missing {evidence.chunk_id}"
                )
            evidence.content_sha256 = replacement["content_sha256"]
            evidence.metadata_json = dict(replacement["metadata"])


def publish(
    batch_root: Path,
    pointer: dict[str, Any],
    transaction_root: Path,
    prepared: dict[str, dict[str, Any]],
    index_report: dict[str, Any],
    database_url: str,
) -> dict[str, Any]:
    backup_root = _backup_packages(batch_root, transaction_root)
    generation_building = Path(index_report["generation_building"])
    generation_final = Path(index_report["generation_final"])
    vector_building = Path(index_report["vector_building"])
    vector_final = Path(index_report["vector_final"])
    pointer_backup = json.loads(
        (transaction_root / "pre_fix_active_batch.json").read_text(encoding="utf-8")
    )
    engine = create_db_engine(database_url)
    pointer_switched = False
    packages_published = False
    try:
        os.replace(vector_building, vector_final)
        os.replace(generation_building, generation_final)
        _publish_packages(batch_root, prepared)
        packages_published = True
        refresh_batch_manifest(batch_root)

        with Session(engine) as session:
            _update_registry(
                session, prepared, index_report.get("evidence_rows") or []
            )
            session.flush()
            write_active_batch_pointer(
                batch_id=str(pointer["batch_id"]),
                batch_root=batch_root,
                registry_database=str(
                    pointer.get("registry_database") or "ssbr_utf8"
                ),
                chroma_runtime_path=vector_final,
                index_generation_id=GENERATION_ID,
                index_generation_path=generation_final,
            )
            pointer_switched = True
            session.commit()
    except Exception:
        if pointer_switched:
            write_active_batch_pointer(
                batch_id=str(pointer_backup["batch_id"]),
                batch_root=pointer_backup["root"],
                registry_database=str(
                    pointer_backup.get("registry_database") or "ssbr_utf8"
                ),
                chroma_runtime_path=pointer_backup["chroma_runtime_path"],
                index_generation_id=str(
                    pointer_backup.get("index_generation_id") or ""
                ),
                index_generation_path=pointer_backup.get("index_generation_path"),
            )
        if packages_published:
            _restore_packages(batch_root, backup_root)
            refresh_batch_manifest(batch_root)
        raise
    finally:
        engine.dispose()

    result = {
        "status": "committed",
        "repair_id": REPAIR_ID,
        "generation_id": GENERATION_ID,
        "generation_path": str(generation_final),
        "vector_runtime_path": str(vector_final),
        "visible_ids": sorted(CORRECTIONS),
        "years": {
            visible_id: correction["year"]
            for visible_id, correction in CORRECTIONS.items()
        },
        "reembedded_chunk_ids": index_report["reembedded_chunk_ids"],
        "committed_at": datetime.now(timezone.utc).isoformat(),
    }
    (transaction_root / "transaction.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--ocr-root",
        type=Path,
        default=PROJECT_ROOT / "tmp" / "thesis_cover_reextract",
    )
    parser.add_argument(
        "--transaction-root",
        type=Path,
        default=(
            PROJECT_ROOT / "knowledge_base" / "transactions" / REPAIR_ID
        ),
    )
    parser.add_argument("--database-url", default=DEFAULT_REGISTRY_URL)
    parser.add_argument(
        "--prepare-only",
        action="store_true",
        help="Prepare packages and immutable index candidates without publishing.",
    )
    parser.add_argument(
        "--publish-existing",
        action="store_true",
        help="Publish an already validated candidate from prepared_index_report.json.",
    )
    parser.add_argument(
        "--sync-legacy-only",
        action="store_true",
        help="Synchronize the legacy Thesis work products in both project roots.",
    )
    args = parser.parse_args()

    pointer = load_active_batch_pointer()
    if not pointer:
        raise RuntimeError("No active canonical batch")
    batch_root = Path(pointer["root"]).resolve()
    transaction_root = args.transaction_root.resolve()
    transaction_root.mkdir(parents=True, exist_ok=True)
    if args.sync_legacy_only:
        result = sync_legacy_artifacts(
            args.ocr_root.resolve(), transaction_root
        )
        print(json.dumps(result, ensure_ascii=False))
        return 0
    prepared, affected_chunks, changed_pages = prepare_packages(
        batch_root, args.ocr_root.resolve(), transaction_root
    )
    if args.publish_existing:
        index_report = json.loads(
            (transaction_root / "prepared_index_report.json").read_text(
                encoding="utf-8"
            )
        )
    else:
        index_report = prepare_indexes(
            batch_root, pointer, transaction_root, affected_chunks
        )
    preparation = {
        "repair_id": REPAIR_ID,
        "affected_documents": len(prepared),
        "affected_chunks": len(affected_chunks),
        "changed_cover_pages": changed_pages,
        "reembedded_chunk_ids": index_report["reembedded_chunk_ids"],
    }
    (transaction_root / "preparation.json").write_text(
        json.dumps(preparation, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    if args.prepare_only:
        print(json.dumps({"status": "prepared", **preparation}, ensure_ascii=False))
        return 0
    result = publish(
        batch_root,
        pointer,
        transaction_root,
        prepared,
        index_report,
        args.database_url,
    )
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
