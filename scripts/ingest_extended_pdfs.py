#!/usr/bin/env python3
"""Ingest lower-priority SSBR extension PDFs as a separate RAG source.

The script reuses the Chinese thesis skill's PDF extractor and evidence-page
selection helpers, then writes page-traceable Markdown summaries under
``Extended/``. The summaries are intentionally evidence-first: they preserve
selected PDF page text instead of inventing structured conclusions.
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SKILL_SCRIPT_DIR = PROJECT_ROOT / "skills" / "ssbr-chinese-thesis-synthesis" / "scripts"
DEFAULT_THESES_PACKAGE = Path("E:/桌面/SSBR_Theses_Extended")
DEFAULT_JOURNAL_PACKAGE = Path("E:/桌面/SSBR_Journal_Articles_Extended")
DEFAULT_THESES_SUBDIR = Path("SSBR_20_Theses_PDFs/Theses")
DEFAULT_JOURNAL_SUBDIR = Path("SSBR_20_Journal_Articles_PDFs/Journal_Articles")


def _load_skill_module(module_name: str, file_name: str):
    path = SKILL_SCRIPT_DIR / file_name
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load skill helper: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


EXTRACT_HELPER = _load_skill_module("ssbr_extract_thesis", "extract_thesis.py")
EVIDENCE_HELPER = _load_skill_module("ssbr_prepare_evidence", "prepare_evidence.py")


def safe_text(text: Any) -> str:
    value = str(text or "")
    value = value.replace("\x00", "")
    return "".join(
        "\ufffd" if 0xD800 <= ord(char) <= 0xDFFF else char
        for char in value
    )


def write_utf8(path: Path, text: str) -> None:
    path.write_text(safe_text(text), encoding="utf-8", errors="replace")


def valid_pdf(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            header = handle.read(4)
        return path.stat().st_size > 10_000 and header == b"%PDF"
    except OSError:
        return False


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def read_download_report(package_root: Path, report_relative: Path) -> List[Dict[str, str]]:
    report_path = package_root / report_relative
    if not report_path.is_file():
        return []
    with report_path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def manifest_by_number(package_root: Path) -> Dict[str, Dict[str, Any]]:
    manifest_path = package_root / "manifest.json"
    if not manifest_path.is_file():
        return {}
    items = read_json(manifest_path)
    if not isinstance(items, list):
        return {}
    return {str(item.get("number")): item for item in items if isinstance(item, dict)}


def number_from_pdf(path: Path) -> Optional[str]:
    match = re.match(r"^(\d{1,3})_", path.name)
    return str(int(match.group(1))) if match else None


def title_from_filename(path: Path) -> str:
    stem = re.sub(r"^\d{1,3}_", "", path.stem)
    return stem.replace("_", " ").strip()


def author_from_filename(path: Path) -> Optional[str]:
    stem = re.sub(r"^\d{1,3}_", "", path.stem)
    parts = [part for part in stem.split("_") if part]
    if not parts:
        return None
    first = parts[0]
    return first if re.fullmatch(r"[A-Za-z][A-Za-z-]+", first) else None


def year_from_text(*values: Any) -> Optional[int]:
    for value in values:
        for match in re.findall(r"\b(19\d{2}|20\d{2})\b", str(value or "")):
            year = int(match)
            if 1900 <= year <= 2100:
                return year
    return None


def quality_status(pages: List[tuple[int, str]]) -> tuple[str, Dict[str, Any]]:
    page_char_counts = [len(text) for _page_no, text in pages]
    total_chars = sum(page_char_counts)
    low_text_pages = [page_no for page_no, text in pages if len(text) < 40]
    average_chars = round(total_chars / len(pages), 1) if pages else 0
    low_ratio = len(low_text_pages) / len(pages) if pages else 1.0
    if total_chars < 2000 or average_chars < 40 or low_ratio > 0.8:
        status = "needs_ocr"
    elif low_ratio > 0.35:
        status = "partial"
    else:
        status = "good"
    return status, {
        "total_text_chars": total_chars,
        "average_chars_per_page": average_chars,
        "low_text_pages": low_text_pages,
    }


def write_extracted_text(output_dir: Path, pdf_path: Path, doc_id: str, source_hash: str, extractor: str, status: str, pages: List[tuple[int, str]]) -> Path:
    blocks = [
        f"# Extracted text: {pdf_path.name}",
        "",
        f"- document_id: `{doc_id}`",
        f"- sha256: `{source_hash}`",
        f"- extractor: `{extractor}`",
        f"- quality_status: `{status}`",
        "",
        "Page references below use PDF page order, not printed page numbers.",
        "",
    ]
    for page_no, text in pages:
        blocks.extend(
            [
                f"<!-- PDF_PAGE:{page_no} -->",
                f"## PDF Page {page_no}",
                "",
                text if text else "[NO_EXTRACTABLE_TEXT]",
                "",
            ]
        )
    text_path = output_dir / "extracted_text.md"
    write_utf8(text_path, "\n".join(blocks))
    return text_path


def select_evidence_pages(page_map: Dict[int, str], max_pages: int) -> List[int]:
    total_pages = len(page_map)
    mandatory = set(range(1, min(total_pages, 8) + 1))
    mandatory.update(range(max(1, total_pages - 9), total_pages + 1))
    ranked = sorted(
        page_map,
        key=lambda page_no: (
            EVIDENCE_HELPER.page_score(page_no, page_map[page_no], total_pages),
            -page_no,
        ),
        reverse=True,
    )
    selected = list(sorted(mandatory))
    for page_no in ranked:
        if page_no not in mandatory:
            selected.append(page_no)
        if len(selected) >= max_pages:
            break
    return sorted(set(selected))


def render_evidence(
    output_dir: Path,
    source_data: Dict[str, Any],
    page_map: Dict[int, str],
    selected_pages: List[int],
    max_chars_per_page: int,
) -> Path:
    blocks = [
        f"# Evidence for {source_data['source_filename']}",
        "",
        f"- document_id: {source_data['document_id']}",
        f"- source_sha256: {source_data['sha256']}",
        f"- pdf_pages: {source_data['pdf_pages']}",
        f"- text_quality: {source_data['quality_status']}",
        f"- source_category: {source_data['source_category']}",
        "",
    ]
    for page_no in selected_pages:
        text = re.sub(r"\n{3,}", "\n\n", page_map.get(page_no, "")).strip()
        blocks.extend([f"## PDF p.{page_no}", text[:max_chars_per_page], ""])
    evidence_path = output_dir / "evidence.md"
    write_utf8(evidence_path, "\n".join(blocks))
    return evidence_path


def keywords_for(source_category: str, title: str) -> List[str]:
    base = [
        "SSBR",
        "solution styrene-butadiene rubber",
        "溶聚丁苯橡胶",
        "silica",
        "白炭黑",
        "silane",
        "硅烷",
        "tire tread",
        "轮胎胎面",
        "filler dispersion",
        "填料分散",
        "tan delta",
        "Payne effect",
    ]
    if source_category == "thesis":
        base.extend(["thesis", "dissertation", "学位论文"])
    else:
        base.extend(["journal article", "期刊文献"])
    title_terms = [
        term
        for term in re.split(r"[^A-Za-z0-9+-]+", title)
        if len(term) >= 4 and term.lower() not in {"with", "from", "using", "properties"}
    ][:8]
    output: List[str] = []
    for item in [*base, *title_terms]:
        if item and item not in output:
            output.append(item)
    return output[:24]


def render_summary(
    output_dir: Path,
    source_data: Dict[str, Any],
    title: str,
    author: Optional[str],
    year: Optional[int],
    selected_pages: List[int],
    page_map: Dict[int, str],
    max_chars_per_page: int,
) -> Path:
    today = date.today().isoformat()
    keywords = keywords_for(source_data["source_category"], title)
    metadata = {
        "document_id": source_data["document_id"],
        "knowledge_base": "extended",
        "source_type": "extended",
        "source_category": source_data["source_category"],
        "language": "zh-CN",
        "title": title,
        "author": author,
        "institution": None,
        "degree": None,
        "year": year,
        "source_pdf": source_data["source_pdf"].replace("\\", "/"),
        "source_sha256": source_data["sha256"],
        "pdf_pages": source_data["pdf_pages"],
        "text_quality": source_data["quality_status"],
        "ssbr_relevance": "medium",
        "research_system_count": 0,
        "selected_page_count": len(selected_pages),
        "keywords": keywords,
        "created_at": today,
        "updated_at": today,
    }
    yaml_text = yaml.safe_dump(
        metadata,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    ).strip()
    source_kind = "学位论文" if source_data["source_category"] == "thesis" else "期刊文献"
    page_sections = []
    for page_no in selected_pages:
        text = re.sub(r"\n{3,}", "\n\n", page_map.get(page_no, "")).strip()
        if not text:
            continue
        page_sections.append(f"### PDF p.{page_no}\n\n{text[:max_chars_per_page]}")
    source_pdf_display = source_data["source_pdf"].replace("\\", "/")
    summary = f"""---
{yaml_text}
---

# {title}

## 扩展库定位

本文献属于 SSBR 扩展库，来源类型为{source_kind}。其内容用于补充检索覆盖面；相较原始期刊样本库和中文学位论文库，默认按独立 `extended` 来源参与召回，回答时应优先核对原始知识库证据。

## 文献信息

| 字段 | 内容 |
|---|---|
| 文档 ID | {source_data['document_id']} |
| 来源类型 | {source_kind} |
| 标题 | {title} |
| 作者线索 | {author or '未从文件名可靠提取'} |
| 年份线索 | {year or '未可靠提取'} |
| PDF 页数 | {source_data['pdf_pages']} |
| 原始文件 | `{source_pdf_display}` |

## 文本质量与入库策略

自动文本提取质量为 `{source_data['quality_status']}`，抽取器为 `{source_data['extractor']}`。本摘要保留由 `ssbr-chinese-thesis-synthesis` evidence 逻辑筛选出的 PDF 页序文本，所有页面引用均使用 `PDF p.N` 口径。

## 页面证据摘录

{chr(10).join(page_sections)}

## 检索关键词

{"、".join(keywords)}

## 来源

- 原始 PDF：`{source_pdf_display}`
- SHA-256：`{source_data['sha256']}`
- 页码口径：`PDF_PAGE`，即 PDF 文件页序

---

*由 `scripts/ingest_extended_pdfs.py` 生成；复用 `ssbr-chinese-thesis-synthesis` 的 PDF 抽取与 evidence 页面选择逻辑。*
"""
    summary_path = output_dir / "summary.md"
    write_utf8(summary_path, summary)
    return summary_path


def write_source_json(output_dir: Path, source_data: Dict[str, Any]) -> Path:
    source_path = output_dir / "source.json"
    write_utf8(source_path, json.dumps(source_data, ensure_ascii=False, indent=2) + "\n")
    return source_path


def discover_records(package_root: Path, pdf_subdir: Path, category: str) -> List[Dict[str, Any]]:
    pdf_dir = package_root / pdf_subdir
    manifest = manifest_by_number(package_root)
    records: List[Dict[str, Any]] = []
    if pdf_dir.exists():
        for pdf_path in sorted(pdf_dir.glob("*.pdf"), key=lambda item: item.name):
            number = number_from_pdf(pdf_path)
            item = manifest.get(number or "")
            title = str(item.get("title")) if item and item.get("title") else title_from_filename(pdf_path)
            records.append(
                {
                    "category": category,
                    "number": number,
                    "title": title,
                    "author": author_from_filename(pdf_path),
                    "year": year_from_text(pdf_path.name, title),
                    "pdf_path": pdf_path,
                    "manifest_item": item or {},
                    "valid_pdf": valid_pdf(pdf_path),
                }
            )
    return records


def has_valid_numbered_pdf(package_root: Path, pdf_subdir: Path, number: Any) -> bool:
    if number in {None, ""}:
        return False
    pdf_dir = package_root / pdf_subdir
    if not pdf_dir.exists():
        return False
    prefix = f"{int(str(number)):02d}_"
    return any(valid_pdf(path) for path in pdf_dir.glob(f"{prefix}*.pdf"))


def download_failures(package_root: Path, report_relative: Path, pdf_subdir: Path, category: str) -> List[Dict[str, Any]]:
    failures = []
    for row in read_download_report(package_root, report_relative):
        if str(row.get("status", "")).lower() == "success":
            continue
        if has_valid_numbered_pdf(package_root, pdf_subdir, row.get("number")):
            continue
        failures.append(
            {
                "category": category,
                "number": row.get("number"),
                "title": row.get("title"),
                "error": row.get("error"),
            }
        )
    return failures


def process_record(
    record: Dict[str, Any],
    output_root: Path,
    max_pages: int,
    max_chars_per_page: int,
    overwrite: bool,
) -> Dict[str, Any]:
    pdf_path = Path(record["pdf_path"]).resolve()
    if not record["valid_pdf"]:
        return {
            "status": "invalid_pdf_skipped",
            "category": record["category"],
            "pdf_path": str(pdf_path),
            "title": record["title"],
        }

    source_hash = EXTRACT_HELPER.sha256_file(pdf_path)
    document_id = f"EXT-{source_hash[:12].upper()}"
    output_dir = output_root / document_id
    output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = output_dir / "summary.md"
    if summary_path.exists() and not overwrite:
        return {
            "status": "exists",
            "document_id": document_id,
            "category": record["category"],
            "title": record["title"],
            "summary": str(summary_path),
        }

    pages, pdf_metadata, extractor = EXTRACT_HELPER.extract_pdf(pdf_path)
    status, quality = quality_status(pages)
    source_data: Dict[str, Any] = {
        "document_id": document_id,
        "source_category": record["category"],
        "source_pdf": str(pdf_path),
        "source_filename": pdf_path.name,
        "manifest_title": record["title"],
        "manifest_number": record.get("number"),
        "manifest_urls": record.get("manifest_item", {}).get("urls", []),
        "sha256": source_hash,
        "file_size_bytes": pdf_path.stat().st_size,
        "pdf_pages": len(pages),
        "extractor": extractor,
        "quality_status": status,
        "quality_notes": [],
        "pdf_metadata": pdf_metadata,
        "extracted_at": date.today().isoformat(),
        **quality,
    }
    write_source_json(output_dir, source_data)
    write_extracted_text(output_dir, pdf_path, document_id, source_hash, extractor, status, pages)
    if status == "needs_ocr":
        for optional in ("evidence.md", "summary.md"):
            path = output_dir / optional
            if path.exists():
                path.unlink()
        return {
            "status": "needs_ocr_skipped",
            "document_id": document_id,
            "category": record["category"],
            "title": record["title"],
            "source": str(output_dir / "source.json"),
        }

    page_map = {page_no: text for page_no, text in pages}
    selected_pages = select_evidence_pages(page_map, max_pages=max_pages)
    evidence_path = render_evidence(output_dir, source_data, page_map, selected_pages, max_chars_per_page)
    summary_path = render_summary(
        output_dir,
        source_data,
        title=record["title"],
        author=record.get("author"),
        year=record.get("year"),
        selected_pages=selected_pages,
        page_map=page_map,
        max_chars_per_page=max_chars_per_page,
    )
    return {
        "status": "indexed_source_prepared",
        "document_id": document_id,
        "category": record["category"],
        "title": record["title"],
        "pdf_pages": len(pages),
        "quality_status": status,
        "selected_page_count": len(selected_pages),
        "summary": str(summary_path),
        "evidence": str(evidence_path),
    }


def write_catalog(output_root: Path, report: Dict[str, Any]) -> None:
    write_utf8(output_root / "manifest.json", json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    status_counts = Counter(item["status"] for item in report["records"])
    category_counts = Counter(item.get("category", "unknown") for item in report["records"] if item["status"] in {"indexed_source_prepared", "exists"})
    catalog = {
        "knowledge_base": "extended",
        "generated_at": report["generated_at"],
        "record_status_counts": dict(status_counts),
        "indexed_category_counts": dict(category_counts),
        "download_failures": report["download_failures"],
        "records": report["records"],
    }
    write_utf8(output_root / "catalog.json", json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    lines = [
        "# SSBR 扩展文献知识库",
        "",
        f"- 生成日期：{report['generated_at']}",
        f"- 已准备入库文档：{sum(item['status'] in {'indexed_source_prepared', 'exists'} for item in report['records'])}",
        f"- 下载失败条目：{len(report['download_failures'])}",
        f"- 状态统计：{dict(status_counts)}",
        "",
        "| 文档 | 类型 | 状态 | 质量 | 页数 | 入库页数 |",
        "|---|---|---|---|---:|---:|",
    ]
    for item in report["records"]:
        title = str(item.get("title") or item.get("document_id") or "unknown").replace("|", "/")
        doc_id = item.get("document_id") or "-"
        link = f"{doc_id}/summary.md" if item["status"] in {"indexed_source_prepared", "exists"} and doc_id != "-" else ""
        label = f"[{title}]({link})" if link else title
        lines.append(
            f"| {label} | {item.get('category', '-')} | {item['status']} | "
            f"{item.get('quality_status', '-')} | {item.get('pdf_pages', '-')} | "
            f"{item.get('selected_page_count', '-')} |"
        )
    if report["download_failures"]:
        lines.extend(["", "## 下载失败条目", ""])
        for item in report["download_failures"]:
            lines.append(f"- [{item.get('category')}-{item.get('number')}] {item.get('title')}: {item.get('error')}")
    write_utf8(output_root / "INDEX.md", "\n".join(lines) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theses-package", type=Path, default=DEFAULT_THESES_PACKAGE)
    parser.add_argument("--journal-package", type=Path, default=DEFAULT_JOURNAL_PACKAGE)
    parser.add_argument("--output-root", type=Path, default=PROJECT_ROOT / "Extended")
    parser.add_argument("--max-pages", type=int, default=28)
    parser.add_argument("--max-chars-per-page", type=int, default=2600)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    output_root = args.output_root.resolve()
    output_root.mkdir(parents=True, exist_ok=True)
    records = [
        *discover_records(args.theses_package.resolve(), DEFAULT_THESES_SUBDIR, "thesis"),
        *discover_records(args.journal_package.resolve(), DEFAULT_JOURNAL_SUBDIR, "journal"),
    ]
    seen_hashes: set[str] = set()
    results: List[Dict[str, Any]] = []
    for record in records:
        if record["valid_pdf"]:
            source_hash = EXTRACT_HELPER.sha256_file(Path(record["pdf_path"]).resolve())
            if source_hash in seen_hashes:
                results.append(
                    {
                        "status": "duplicate_pdf_skipped",
                        "category": record["category"],
                        "title": record["title"],
                        "pdf_path": str(Path(record["pdf_path"]).resolve()),
                    }
                )
                continue
            seen_hashes.add(source_hash)
        result = process_record(
            record,
            output_root=output_root,
            max_pages=max(1, args.max_pages),
            max_chars_per_page=max(500, args.max_chars_per_page),
            overwrite=args.overwrite,
        )
        results.append(result)
        print(f"{result['status']}: {result.get('document_id', '-')}: {result.get('title', record.get('title'))}")

    failures = [
        *download_failures(
            args.theses_package.resolve(),
            Path("SSBR_20_Theses_PDFs/download_report.csv"),
            DEFAULT_THESES_SUBDIR,
            "thesis",
        ),
        *download_failures(
            args.journal_package.resolve(),
            Path("SSBR_20_Journal_Articles_PDFs/download_report.csv"),
            DEFAULT_JOURNAL_SUBDIR,
            "journal",
        ),
    ]
    report = {
        "knowledge_base": "extended",
        "generated_at": date.today().isoformat(),
        "input_record_count": len(records),
        "valid_pdf_count": sum(1 for item in records if item.get("valid_pdf")),
        "prepared_summary_count": sum(item["status"] in {"indexed_source_prepared", "exists"} for item in results),
        "download_failures": failures,
        "records": results,
    }
    write_catalog(output_root, report)
    print(
        json.dumps(
            {
                "input_record_count": report["input_record_count"],
                "valid_pdf_count": report["valid_pdf_count"],
                "prepared_summary_count": report["prepared_summary_count"],
                "download_failures": len(failures),
                "output_root": str(output_root),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0 if report["prepared_summary_count"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
