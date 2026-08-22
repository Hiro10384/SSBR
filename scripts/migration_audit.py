"""Read-only pre-migration inventory for the SSBR three-library migration.

The command deliberately performs no active-data mutation. It inventories the
current Markdown packages, original PDFs, PostgreSQL tables, Chroma metadata,
and bilingual package sets, then emits machine-readable evidence for staging.
"""

from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Iterator

import fitz
import yaml
from openpyxl import load_workbook

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.document_quality import (
    audit_document_completeness,
    audit_text,
    classify_library,
    detect_primary_language,
)
from scripts.library_contract import Library, normalize_doi, normalize_title


DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.IGNORECASE)
YEAR_RE = re.compile(r"\b(?:19|20)\d{2}\b")
FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp"}


@dataclass(frozen=True)
class PDFAudit:
    path: str
    readable: bool
    source_sha256: str = ""
    size_bytes: int = 0
    page_count: int = 0
    text_char_count: int = 0
    average_chars_per_page: float = 0.0
    low_text_pages: tuple[int, ...] = ()
    language: str = "unknown"
    dois: tuple[str, ...] = ()
    image_count: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)
    error: str = ""


def extract_dois(text: str) -> list[str]:
    values: set[str] = set()
    for match in DOI_RE.findall(str(text or "")):
        value = normalize_doi(match)
        value = value.rstrip(")]}>.,;，。；")
        if value:
            values.add(value)
    return sorted(values)


def parse_journal_citation(citation: str) -> dict[str, Any]:
    text = re.sub(r"\s+", " ", str(citation or "")).strip()
    match = re.match(
        r"\A(?P<author>.+?)\.\s+(?P<title>.+?)\[J\]\.\s+"
        r"(?P<journal>.+?),\s*(?P<year>(?:19|20)\d{2})(?:\b|,)",
        text,
        flags=re.IGNORECASE,
    )
    if match:
        return {
            "author": match.group("author").strip().rstrip("."),
            "title": match.group("title").strip().rstrip("."),
            "journal_name": match.group("journal").strip().rstrip("."),
            "year": int(match.group("year")),
        }
    years = YEAR_RE.findall(text)
    return {
        "author": "",
        "title": "",
        "journal_name": "",
        "year": int(years[-1]) if years else None,
    }


def _sha256_file(path: Path, block_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(block_size):
            digest.update(block)
    return digest.hexdigest()


def _json_safe(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [_json_safe(item) for item in value]
    return str(value)


def audit_pdf(path: str | Path, *, max_text_pages: int = 0) -> PDFAudit:
    pdf_path = Path(path)
    try:
        source_sha256 = _sha256_file(pdf_path)
        size_bytes = pdf_path.stat().st_size
        document = fitz.open(pdf_path)
    except Exception as exc:
        return PDFAudit(
            path=str(pdf_path),
            readable=False,
            size_bytes=pdf_path.stat().st_size if pdf_path.exists() else 0,
            error=f"{type(exc).__name__}: {exc}",
        )

    try:
        if document.needs_pass:
            return PDFAudit(
                path=str(pdf_path),
                readable=False,
                source_sha256=source_sha256,
                size_bytes=size_bytes,
                page_count=document.page_count,
                metadata=_json_safe(document.metadata or {}),
                error="encrypted_pdf_requires_password",
            )
        page_count = document.page_count
        page_limit = page_count if max_text_pages <= 0 else min(page_count, max_text_pages)
        texts: list[str] = []
        low_text_pages: list[int] = []
        image_count = 0
        for page_index in range(page_limit):
            page = document.load_page(page_index)
            text = page.get_text("text", sort=True)
            texts.append(text)
            if len(text.strip()) < 80:
                low_text_pages.append(page_index + 1)
            image_count += len(page.get_images(full=True))
        combined = "\n".join(texts)
        doi_text = f"{pdf_path.name}\n{combined[:250000]}"
        return PDFAudit(
            path=str(pdf_path),
            readable=True,
            source_sha256=source_sha256,
            size_bytes=size_bytes,
            page_count=page_count,
            text_char_count=len(combined),
            average_chars_per_page=round(len(combined) / max(page_limit, 1), 2),
            low_text_pages=tuple(low_text_pages),
            language=detect_primary_language(combined),
            dois=tuple(extract_dois(doi_text)),
            image_count=image_count,
            metadata=_json_safe(document.metadata or {}),
        )
    except Exception as exc:
        return PDFAudit(
            path=str(pdf_path),
            readable=False,
            source_sha256=source_sha256,
            size_bytes=size_bytes,
            page_count=document.page_count,
            metadata=_json_safe(document.metadata or {}),
            error=f"{type(exc).__name__}: {exc}",
        )
    finally:
        document.close()


def read_front_matter(path: Path) -> tuple[dict[str, Any], str]:
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {}, ""
    match = FRONT_MATTER_RE.match(content)
    if not match:
        return {}, content
    try:
        metadata = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        metadata = {}
    if not isinstance(metadata, dict):
        metadata = {}
    return metadata, content[match.end() :]


def _read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        value = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except (OSError, json.JSONDecodeError):
        return {}
    return value if isinstance(value, dict) else {}


def _text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return "; ".join(_text(item) for item in value if _text(item))
    return str(value).strip()


def _year(value: Any) -> int | None:
    match = YEAR_RE.search(_text(value))
    return int(match.group(0)) if match else None


def _summary_title(metadata: dict[str, Any], body: str, fallback: str) -> str:
    for key in ("title", "paper_title", "document_title"):
        if _text(metadata.get(key)):
            return _text(metadata[key])
    heading = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
    return heading.group(1).strip() if heading else fallback


def _resolve_source_path(project_root: Path, value: Any) -> Path | None:
    text = _text(value).replace("/", "\\")
    if not text:
        return None
    path = Path(text)
    if path.exists():
        return path.resolve()
    relative = project_root / path
    return relative.resolve() if relative.exists() else path


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields: list[str] = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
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


def _load_journal_workbook(project_root: Path) -> list[dict[str, Any]]:
    workbooks = sorted((project_root / "dataset").glob("*.xlsx"))
    if not workbooks:
        return []
    workbook = load_workbook(workbooks[0], read_only=True, data_only=True)
    sheet = workbook.active
    rows = sheet.iter_rows(values_only=True)
    headers = [_text(value) for value in next(rows)]
    records: list[dict[str, Any]] = []
    for values in rows:
        record = {headers[index]: values[index] for index in range(min(len(headers), len(values)))}
        sample_id = _text(record.get("样本ID"))
        if not sample_id:
            continue
        citation = _text(record.get("引文"))
        parsed = parse_journal_citation(citation)
        records.append(
            {
                "sample_id": sample_id,
                "doi": normalize_doi(record.get("DOI")),
                "citation": citation,
                **parsed,
            }
        )
    workbook.close()
    return records


def _default_pdf_roots(project_root: Path) -> list[Path]:
    desktop = project_root.parent
    candidates = [
        project_root / "literature",
        project_root / "storage" / "ingestion" / "uploads",
        desktop / "SSBR文献",
        desktop / "SSBR中文学位论文",
        desktop / "SSBR英文学位论文",
        desktop / "SSBR_Journal_Articles_Extended",
        desktop / "SSBR_Theses_Extended",
    ]
    return [path for path in candidates if path.exists()]


def discover_pdfs(roots: Iterable[Path]) -> list[Path]:
    paths: dict[str, Path] = {}
    for root in roots:
        for path in root.rglob("*.pdf"):
            try:
                key = str(path.resolve()).casefold()
            except OSError:
                key = str(path).casefold()
            paths.setdefault(key, path)
    return sorted(paths.values(), key=lambda path: str(path).casefold())


def build_pdf_inventory(
    pdf_paths: Iterable[Path],
    *,
    max_text_pages: int,
    cache_path: Path | None = None,
) -> list[PDFAudit]:
    cached: dict[str, dict[str, Any]] = {}
    if cache_path and cache_path.exists():
        try:
            payload = json.loads(cache_path.read_text(encoding="utf-8"))
            cached = {str(row.get("path")): row for row in payload if isinstance(row, dict)}
        except (OSError, json.JSONDecodeError):
            cached = {}
    reports: list[PDFAudit] = []
    for path in pdf_paths:
        key = str(path)
        row = cached.get(key)
        if row and int(row.get("size_bytes") or 0) == path.stat().st_size:
            row = dict(row)
            row["low_text_pages"] = tuple(row.get("low_text_pages") or ())
            row["dois"] = tuple(row.get("dois") or ())
            reports.append(PDFAudit(**row))
        else:
            reports.append(audit_pdf(path, max_text_pages=max_text_pages))
    if cache_path:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(
            json.dumps([asdict(report) for report in reports], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    return reports


def _pdf_indexes(
    reports: Iterable[PDFAudit],
) -> tuple[
    dict[str, list[PDFAudit]],
    dict[str, list[PDFAudit]],
    dict[str, list[PDFAudit]],
]:
    by_doi: dict[str, list[PDFAudit]] = defaultdict(list)
    by_sha: dict[str, list[PDFAudit]] = defaultdict(list)
    by_title: dict[str, list[PDFAudit]] = defaultdict(list)
    for report in reports:
        if report.source_sha256:
            by_sha[report.source_sha256].append(report)
        for doi in report.dois:
            by_doi[doi].append(report)
        metadata_title = _text(report.metadata.get("title"))
        for title in (metadata_title, Path(report.path).stem):
            normalized = normalize_title(title)
            if normalized:
                by_title[normalized].append(report)
    return by_doi, by_sha, by_title


def _select_pdf(
    *,
    source_path: Path | None,
    source_sha256: str,
    doi: str,
    title: str,
    reports_by_path: dict[str, PDFAudit],
    by_doi: dict[str, list[PDFAudit]],
    by_sha: dict[str, list[PDFAudit]],
    by_title: dict[str, list[PDFAudit]],
) -> PDFAudit | None:
    if source_path:
        report = reports_by_path.get(str(source_path).casefold())
        if report:
            return report
    if source_sha256 and by_sha.get(source_sha256.lower()):
        return sorted(by_sha[source_sha256.lower()], key=lambda item: (-item.text_char_count, item.path))[0]
    normalized_doi = normalize_doi(doi)
    if normalized_doi and by_doi.get(normalized_doi):
        return sorted(by_doi[normalized_doi], key=lambda item: (-item.text_char_count, item.path))[0]
    normalized_title = normalize_title(title)
    if normalized_title and by_title.get(normalized_title):
        return sorted(by_title[normalized_title], key=lambda item: (-item.text_char_count, item.path))[0]
    if normalized_title:
        best_score = 0.0
        best: PDFAudit | None = None
        for candidate_title, reports in by_title.items():
            score = difflib.SequenceMatcher(None, normalized_title, candidate_title).ratio()
            if score > best_score:
                best_score = score
                best = sorted(reports, key=lambda item: (-item.text_char_count, item.path))[0]
        if best_score >= 0.93:
            return best
    return None


def _vector_indexed_ids(project_root: Path) -> tuple[set[str], dict[str, Any]]:
    configs = [
        (project_root / ".cache" / "chroma_db_v2", "ssbr_summaries_v2"),
        (project_root / "Thesis" / "chroma_db_v2", "ssbr_theses_v2"),
        (project_root / ".cache" / "chroma_db_v2_extended", "ssbr_extended_v2"),
    ]
    ids: set[str] = set()
    inventory: dict[str, Any] = {}
    try:
        import chromadb
    except ImportError as exc:
        return ids, {"error": str(exc)}
    previous_cwd = Path.cwd()
    try:
        import os

        os.chdir(project_root)
        for path, collection_name in configs:
            key = collection_name
            if not path.exists():
                inventory[key] = {"exists": False, "count": 0, "path": str(path)}
                continue
            try:
                relative_path = Path(path).relative_to(project_root)
                collection = chromadb.PersistentClient(path=str(relative_path)).get_collection(collection_name)
                count = collection.count()
                for offset in range(0, count, 1000):
                    result = collection.get(limit=1000, offset=offset, include=["metadatas"])
                    for metadata in result.get("metadatas") or []:
                        if not isinstance(metadata, dict):
                            continue
                        for field_name in (
                            "visible_id",
                            "entity_id",
                            "sample_id",
                            "thesis_id",
                            "document_id",
                            "qualified_id",
                        ):
                            value = _text(metadata.get(field_name))
                            if value:
                                ids.add(value.split("::")[-1] if "::" in value else value)
                inventory[key] = {"exists": True, "count": count, "path": str(path)}
            except Exception as exc:
                inventory[key] = {
                    "exists": True,
                    "path": str(path),
                    "error": f"{type(exc).__name__}: {exc}",
                }
    finally:
        import os

        os.chdir(previous_cwd)
    return ids, inventory


def _postgres_inventory(database_url: str) -> dict[str, Any]:
    try:
        import psycopg
    except ImportError as exc:
        return {"error": str(exc)}
    dsn = database_url.replace("postgresql+psycopg://", "postgresql://", 1)
    output: dict[str, Any] = {}
    try:
        with psycopg.connect(dsn) as connection:
            with connection.cursor() as cursor:
                cursor.execute("show server_encoding")
                output["server_encoding"] = _text(cursor.fetchone()[0])
                cursor.execute(
                    "select table_schema, table_name from information_schema.tables "
                    "where table_type='BASE TABLE' and table_schema not in "
                    "('pg_catalog','information_schema') order by table_schema,table_name"
                )
                tables: list[dict[str, Any]] = []
                for schema_value, table_value in cursor.fetchall():
                    schema = _text(schema_value)
                    table = _text(table_value)
                    cursor.execute(f'SELECT count(*) FROM "{schema}"."{table}"')
                    tables.append({"schema": schema, "table": table, "rows": cursor.fetchone()[0]})
                output["tables"] = tables
    except Exception as exc:
        output["error"] = f"{type(exc).__name__}: {exc}"
    return output


def _package_assets(package_dir: Path) -> tuple[int, int]:
    files = [path for path in package_dir.rglob("*") if path.is_file()]
    return len(files), sum(path.suffix.lower() in IMAGE_SUFFIXES for path in files)


def _document_quality_status(
    *,
    pdf: PDFAudit | None,
    original_text: str,
    title: str,
    author: str,
    year: int | None,
    document_category: str,
) -> tuple[str, list[str], float]:
    failures: list[str] = []
    text_report = audit_text(original_text)
    if not pdf:
        failures.append("source_pdf_not_matched")
    elif not pdf.readable:
        failures.append("source_pdf_unreadable")
    else:
        completeness = audit_document_completeness(
            document_category,
            page_count=pdf.page_count,
            text_char_count=pdf.text_char_count,
        )
        failures.extend(completeness.failures)
    if not text_report.acceptable:
        failures.extend(text_report.failures)
    if not title:
        failures.append("missing_title")
    if not author:
        failures.append("missing_author")
    if not year:
        failures.append("missing_year")
    hard_failures = {
        "source_pdf_not_matched",
        "source_pdf_unreadable",
        "replacement_characters",
        "suspected_mojibake",
        "unreadable_symbol_run",
        "text_too_short",
        "incomplete_thesis_source",
    }
    status = "quarantined" if hard_failures.intersection(failures) else "pending_review"
    score = max(0.0, 1.0 - 0.12 * len(set(failures)))
    return status, sorted(set(failures)), round(score, 3)


def _journal_inventory_rows(
    project_root: Path,
    workbook_rows: list[dict[str, Any]],
    reports_by_path: dict[str, PDFAudit],
    by_doi: dict[str, list[PDFAudit]],
    by_sha: dict[str, list[PDFAudit]],
    by_title: dict[str, list[PDFAudit]],
    vector_ids: set[str],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for record in workbook_rows:
        sample_id = record["sample_id"]
        package_dir = project_root / "dataset" / "interpretations" / sample_id
        summary_path = package_dir / "summary.md"
        metadata, body = read_front_matter(summary_path)
        source_path = _resolve_source_path(project_root, metadata.get("source_pdf"))
        source_sha256 = _text(metadata.get("source_sha256")).lower()
        pdf = _select_pdf(
            source_path=source_path,
            source_sha256=source_sha256,
            doi=record["doi"],
            title=record["title"],
            reports_by_path=reports_by_path,
            by_doi=by_doi,
            by_sha=by_sha,
            by_title=by_title,
        )
        original_text = ""
        if pdf and pdf.readable:
            try:
                with fitz.open(pdf.path) as document:
                    original_text = "\n".join(
                        document.load_page(index).get_text("text", sort=True)
                        for index in range(min(document.page_count, 30))
                    )
            except Exception:
                original_text = body
        else:
            original_text = body
        status, failures, quality_score = _document_quality_status(
            pdf=pdf,
            original_text=original_text,
            title=record["title"],
            author=record["author"],
            year=record["year"],
            document_category="journal",
        )
        file_count, image_count = _package_assets(package_dir)
        rows.append(
            {
                "project_locale": "zh",
                "old_id": sample_id,
                "current_library": "journal",
                "current_document_type": "journal_article",
                "current_language": _text(metadata.get("language")),
                "proposed_library": Library.JOURNAL.value,
                "detected_language": pdf.language if pdf else detect_primary_language(original_text),
                "title": record["title"] or _summary_title(metadata, body, sample_id),
                "author": record["author"],
                "year": record["year"],
                "journal_name": record["journal_name"],
                "doi": record["doi"],
                "source_pdf": pdf.path if pdf else _text(source_path),
                "source_sha256": pdf.source_sha256 if pdf else source_sha256,
                "source_exists": bool(pdf),
                "source_readable": bool(pdf and pdf.readable),
                "pdf_pages": pdf.page_count if pdf else 0,
                "summary_path": str(summary_path),
                "package_file_count": file_count,
                "package_image_count": image_count,
                "quality_status": status,
                "quality_score": quality_score,
                "quality_failures": failures,
                "has_vector_index": sample_id in vector_ids,
                "is_referenced": sample_id in vector_ids,
                "duplicate_key": f"doi:{record['doi']}" if record["doi"] else f"old:{sample_id}",
            }
        )
    return rows


def _package_inventory_rows(
    project_root: Path,
    root_name: str,
    source_type: str,
    reports_by_path: dict[str, PDFAudit],
    by_doi: dict[str, list[PDFAudit]],
    by_sha: dict[str, list[PDFAudit]],
    by_title: dict[str, list[PDFAudit]],
    vector_ids: set[str],
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    root = project_root / root_name
    for summary_path in sorted(root.glob("*/summary.md")):
        package_dir = summary_path.parent
        metadata, body = read_front_matter(summary_path)
        source_json = _read_json(package_dir / "source.json")
        old_id = _text(
            metadata.get("thesis_id")
            or metadata.get("document_id")
            or metadata.get("sample_id")
            or package_dir.name
        )
        if source_type == "thesis":
            category = "thesis"
        else:
            category = _text(metadata.get("source_category") or source_json.get("source_category"))
            if not category:
                category = "journal" if old_id.startswith("SSBR-") else "unknown"
        doi = normalize_doi(
            metadata.get("doi") or metadata.get("source_doi") or metadata.get("literature_doi")
        )
        source_sha256 = _text(metadata.get("source_sha256") or source_json.get("sha256")).lower()
        source_path = _resolve_source_path(
            project_root, metadata.get("source_pdf") or source_json.get("source_pdf")
        )
        title = _summary_title(metadata, body, old_id)
        pdf = _select_pdf(
            source_path=source_path,
            source_sha256=source_sha256,
            doi=doi,
            title=title,
            reports_by_path=reports_by_path,
            by_doi=by_doi,
            by_sha=by_sha,
            by_title=by_title,
        )
        extracted_path = package_dir / "extracted_text.md"
        if extracted_path.exists():
            original_text = extracted_path.read_text(encoding="utf-8", errors="replace")
        elif pdf and pdf.readable:
            try:
                with fitz.open(pdf.path) as document:
                    original_text = "\n".join(
                        document.load_page(index).get_text("text", sort=True)
                        for index in range(min(document.page_count, 40))
                    )
            except Exception:
                original_text = body
        else:
            original_text = body
        detected_language = detect_primary_language(original_text)
        proposed_library = ""
        classification_error = ""
        try:
            proposed_library = classify_library(category, original_text).value
        except ValueError as exc:
            classification_error = str(exc)
        author = _text(metadata.get("author") or metadata.get("authors"))
        year = _year(metadata.get("year"))
        status, failures, quality_score = _document_quality_status(
            pdf=pdf,
            original_text=original_text,
            title=title,
            author=author,
            year=year,
            document_category=category,
        )
        if classification_error:
            failures = sorted(set(failures + ["unsupported_document_category_or_language"]))
            status = "quarantined"
            quality_score = max(0.0, quality_score - 0.12)
        file_count, image_count = _package_assets(package_dir)
        duplicate_key = (
            f"sha256:{pdf.source_sha256 if pdf else source_sha256}"
            if (pdf and pdf.source_sha256) or source_sha256
            else f"doi:{doi}" if doi else f"bibliographic:{normalize_title(title)}:{year or ''}"
        )
        rows.append(
            {
                "project_locale": "zh",
                "old_id": old_id,
                "current_library": source_type,
                "current_document_type": category,
                "current_language": _text(metadata.get("language")),
                "proposed_library": proposed_library,
                "detected_language": detected_language,
                "classification_error": classification_error,
                "title": title,
                "author": author,
                "year": year,
                "institution": _text(metadata.get("institution")),
                "doi": doi,
                "source_pdf": pdf.path if pdf else _text(source_path),
                "source_sha256": pdf.source_sha256 if pdf else source_sha256,
                "source_exists": bool(pdf),
                "source_readable": bool(pdf and pdf.readable),
                "pdf_pages": pdf.page_count if pdf else int(source_json.get("pdf_pages") or 0),
                "summary_path": str(summary_path),
                "extracted_text_path": str(extracted_path) if extracted_path.exists() else "",
                "package_file_count": file_count,
                "package_image_count": image_count,
                "quality_status": status,
                "quality_score": quality_score,
                "quality_failures": failures,
                "has_vector_index": old_id in vector_ids,
                "is_referenced": old_id in vector_ids,
                "duplicate_key": duplicate_key,
            }
        )
    return rows


def _bilingual_precheck(zh_rows: list[dict[str, Any]], english_root: Path) -> list[dict[str, Any]]:
    zh_by_id = {row["old_id"]: row for row in zh_rows}
    en_paths = []
    for root_name in ("dataset/interpretations", "Thesis", "english_literature_kb", "english_literature_kb_extended"):
        en_paths.extend(sorted((english_root / root_name).glob("*/summary.md")))
    en_by_id: dict[str, dict[str, Any]] = {}
    for path in en_paths:
        metadata, body = read_front_matter(path)
        old_id = _text(
            metadata.get("sample_id")
            or metadata.get("thesis_id")
            or metadata.get("document_id")
            or path.parent.name
        )
        en_by_id.setdefault(
            old_id,
            {
                "path": str(path),
                "title": _summary_title(metadata, body, old_id),
                "language": _text(metadata.get("language")),
                "knowledge_base": _text(metadata.get("knowledge_base") or metadata.get("source_type")),
            },
        )
    rows: list[dict[str, Any]] = []
    for old_id in sorted(set(zh_by_id) | set(en_by_id)):
        zh = zh_by_id.get(old_id, {})
        en = en_by_id.get(old_id, {})
        rows.append(
            {
                "old_id": old_id,
                "present_zh": bool(zh),
                "present_en": bool(en),
                "zh_current_library": zh.get("current_library", ""),
                "en_current_library": en.get("knowledge_base", ""),
                "zh_proposed_library": zh.get("proposed_library", ""),
                "zh_title": zh.get("title", ""),
                "en_title": en.get("title", ""),
                "en_summary_path": en.get("path", ""),
                "consistent_old_identity": bool(zh and en),
            }
        )
    return rows


def run_inventory(args: argparse.Namespace) -> dict[str, Any]:
    project_root = Path(args.project_root).resolve()
    english_root = Path(args.english_root).resolve()
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    pdf_paths = discover_pdfs(_default_pdf_roots(project_root))
    pdf_reports = build_pdf_inventory(
        pdf_paths,
        max_text_pages=args.max_text_pages,
        cache_path=output_dir / "raw_pdf_inventory.json",
    )
    by_doi, by_sha, by_title = _pdf_indexes(pdf_reports)
    reports_by_path = {str(Path(report.path).resolve()).casefold(): report for report in pdf_reports}
    vector_ids, vector_inventory = _vector_indexed_ids(project_root)

    rows = _journal_inventory_rows(
        project_root,
        _load_journal_workbook(project_root),
        reports_by_path,
        by_doi,
        by_sha,
        by_title,
        vector_ids,
    )
    rows.extend(
        _package_inventory_rows(
            project_root,
            "Thesis",
            "thesis",
            reports_by_path,
            by_doi,
            by_sha,
            by_title,
            vector_ids,
        )
    )
    rows.extend(
        _package_inventory_rows(
            project_root,
            "Extended",
            "extended",
            reports_by_path,
            by_doi,
            by_sha,
            by_title,
            vector_ids,
        )
    )
    bilingual_rows = _bilingual_precheck(rows, english_root)

    duplicate_groups: list[dict[str, Any]] = []
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[row["duplicate_key"]].append(row)
    for key, members in sorted(grouped.items()):
        if len(members) > 1:
            duplicate_groups.append(
                {
                    "duplicate_key": key,
                    "member_count": len(members),
                    "old_ids": [row["old_id"] for row in members],
                    "current_libraries": sorted({row["current_library"] for row in members}),
                    "proposed_libraries": sorted({row["proposed_library"] for row in members}),
                }
            )

    _write_csv(output_dir / "pre_migration_inventory.csv", rows)
    _write_csv(output_dir / "raw_source_inventory.csv", [asdict(report) for report in pdf_reports])
    _write_csv(output_dir / "duplicate_groups.csv", duplicate_groups)
    _write_csv(output_dir / "bilingual_pre_migration_consistency.csv", bilingual_rows)

    counts = Counter(row["current_library"] for row in rows)
    proposed_counts = Counter(row["proposed_library"] or "unclassified" for row in rows)
    quality_counts = Counter(row["quality_status"] for row in rows)
    database_inventory = {
        "legacy": _postgres_inventory(args.legacy_database_url),
        "utf8_registry": _postgres_inventory(args.registry_database_url),
    }
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project_root": str(project_root),
        "english_root": str(english_root),
        "snapshot_path": args.snapshot_path,
        "document_record_count": len(rows),
        "current_library_counts": dict(counts),
        "proposed_library_counts_before_dedup": dict(proposed_counts),
        "quality_status_counts": dict(quality_counts),
        "raw_pdf_count": len(pdf_reports),
        "readable_pdf_count": sum(report.readable for report in pdf_reports),
        "unique_pdf_sha256_count": len({report.source_sha256 for report in pdf_reports if report.source_sha256}),
        "duplicate_group_count": len(duplicate_groups),
        "bilingual_precheck": {
            "rows": len(bilingual_rows),
            "present_in_both": sum(row["consistent_old_identity"] for row in bilingual_rows),
            "zh_only": sum(row["present_zh"] and not row["present_en"] for row in bilingual_rows),
            "en_only": sum(row["present_en"] and not row["present_zh"] for row in bilingual_rows),
        },
        "vector_inventory": vector_inventory,
        "database_inventory": database_inventory,
        "artifacts": {
            "pre_migration_inventory": str(output_dir / "pre_migration_inventory.csv"),
            "raw_source_inventory": str(output_dir / "raw_source_inventory.csv"),
            "duplicate_groups": str(output_dir / "duplicate_groups.csv"),
            "bilingual_pre_migration_consistency": str(
                output_dir / "bilingual_pre_migration_consistency.csv"
            ),
        },
    }
    (output_dir / "pre_migration_inventory_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Audit all SSBR literature and indexes before migration")
    parser.add_argument("--project-root", default=str(PROJECT_ROOT))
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
    parser.add_argument(
        "--output-dir",
        default=str(PROJECT_ROOT / "evaluation" / "library_migration" / "20260713_initial"),
    )
    parser.add_argument(
        "--legacy-database-url",
        default="postgresql://ssbr@127.0.0.1:55433/ssbr?client_encoding=utf8&connect_timeout=3",
    )
    parser.add_argument(
        "--registry-database-url",
        default="postgresql://ssbr@127.0.0.1:55433/ssbr_utf8?client_encoding=utf8&connect_timeout=3",
    )
    parser.add_argument(
        "--max-text-pages",
        type=int,
        default=40,
        help="Pages sampled per raw PDF for language/DOI audit; 0 scans every page.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    summary = run_inventory(args)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


__all__ = ["PDFAudit", "audit_pdf", "extract_dois", "parse_journal_citation", "run_inventory"]
