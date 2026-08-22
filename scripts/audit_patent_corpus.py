"""Audit the complete bilingual patent corpus and its canonical packages."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

from scripts.patent_pipeline.models import PatentExtraction
from scripts.patent_pipeline.validate import (
    validate_fact_bundle,
    validate_summary_markdown,
)


EXPECTED_PATENT_COUNT = 26
_CITATION_RE = re.compile(r"\[PDF p\.(\d+)\]")
_CJK_RE = re.compile(r"[\u3400-\u9fff]")
_FRONT_MATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n?", re.DOTALL)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while block := stream.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object: {path}")
    return value


def _record_patent_metadata(record: dict[str, Any]) -> dict[str, Any]:
    value = record.get("patent")
    if isinstance(value, dict):
        return value
    metadata = record.get("metadata")
    if isinstance(metadata, dict) and isinstance(metadata.get("patent"), dict):
        return metadata["patent"]
    return {}


def _summary_body(markdown: str) -> str:
    return _FRONT_MATTER_RE.sub("", str(markdown or ""), count=1).strip()


def _audit_one(
    *,
    visible_id: str,
    source_pdf: Path,
    work_dir: Path,
    package_dir: Path,
) -> dict[str, Any]:
    publication = source_pdf.stem.upper()
    errors: list[str] = []
    required_work = (
        "source.pdf",
        "extraction.json",
        "full_text.md",
        "facts.json",
        "summary_zh.md",
        "summary_en.md",
        "validation.json",
    )
    required_package = (
        "source.pdf",
        "extraction.json",
        "full_text.md",
        "facts.json",
        "record.json",
        "summary.md",
        "summary_zh.md",
        "summary_en.md",
    )
    for name in required_work:
        if not (work_dir / name).is_file():
            errors.append(f"missing_work_file:{name}")
    for name in required_package:
        if not (package_dir / name).is_file():
            errors.append(f"missing_package_file:{name}")
    if errors:
        return {
            "visible_id": visible_id,
            "publication_number": publication,
            "ok": False,
            "errors": errors,
        }

    source_hash = _sha256(source_pdf)
    if _sha256(work_dir / "source.pdf") != source_hash:
        errors.append("work_source_pdf_hash_mismatch")
    if _sha256(package_dir / "source.pdf") != source_hash:
        errors.append("package_source_pdf_hash_mismatch")

    extraction = PatentExtraction.from_dict(_read_json(work_dir / "extraction.json"))
    if extraction.publication_number != publication:
        errors.append("extraction_publication_mismatch")
    if extraction.source_sha256 != source_hash:
        errors.append("extraction_source_hash_mismatch")
    if extraction.quality_status != "accepted":
        errors.append("extraction_quality_not_accepted")
    if extraction.unreadable_pages:
        errors.append("extraction_has_unreadable_pages")
    if extraction.page_count != len(extraction.pages):
        errors.append("extraction_page_count_mismatch")

    facts = _read_json(work_dir / "facts.json")
    fact_validation = validate_fact_bundle(facts, page_count=extraction.page_count)
    errors.extend(f"facts:{value}" for value in fact_validation.errors)

    summaries: dict[str, str] = {}
    for locale, filename in (("zh", "summary_zh.md"), ("en", "summary_en.md")):
        markdown = (work_dir / filename).read_text(encoding="utf-8")
        summaries[locale] = markdown
        result = validate_summary_markdown(
            markdown,
            locale=locale,
            page_count=extraction.page_count,
            visible_id=visible_id,
        )
        errors.extend(f"summary_{locale}:{value}" for value in result.errors)
        package_markdown = (package_dir / filename).read_text(encoding="utf-8")
        package_result = validate_summary_markdown(
            package_markdown,
            locale=locale,
            page_count=extraction.page_count,
            visible_id=visible_id,
        )
        errors.extend(
            f"package_summary_{locale}:{value}" for value in package_result.errors
        )
        if _summary_body(markdown) != _summary_body(package_markdown):
            errors.append(f"package_{locale}_summary_body_mismatch")
    if _CJK_RE.search(summaries["en"]):
        errors.append("english_summary_contains_cjk")
    if not _CJK_RE.search(summaries["zh"]):
        errors.append("chinese_summary_has_no_cjk")

    record = _read_json(package_dir / "record.json")
    patent = _record_patent_metadata(record)
    if record.get("visible_id") != visible_id:
        errors.append("record_visible_id_mismatch")
    if record.get("library") != "patent":
        errors.append("record_library_mismatch")
    if record.get("document_type") != "patent":
        errors.append("record_document_type_mismatch")
    if record.get("language") != extraction.source_language:
        errors.append("record_language_mismatch")
    if patent.get("publication_number") != publication:
        errors.append("record_publication_mismatch")

    citation_pages = {
        int(value)
        for markdown in summaries.values()
        for value in _CITATION_RE.findall(markdown)
    }
    return {
        "visible_id": visible_id,
        "publication_number": publication,
        "source_language": extraction.source_language,
        "page_count": extraction.page_count,
        "ocr_page_count": extraction.ocr_page_count,
        "citation_page_count": len(citation_pages),
        "independent_claim_count": len(facts.get("independent_claims") or []),
        "example_count": len(facts.get("examples") or []),
        "key_result_count": len(facts.get("key_results") or []),
        "metadata": {
            "application_number": bool(facts.get("application_number")),
            "applicants": bool(facts.get("applicants")),
            "inventors": bool(facts.get("inventors")),
            "classifications": bool(facts.get("classifications")),
        },
        "source_sha256": source_hash,
        "ok": not errors,
        "errors": errors,
        "warnings": list(fact_validation.warnings),
    }


def audit_patent_corpus(
    *,
    source_dir: str | Path,
    work_root: str | Path,
    batch_root: str | Path,
) -> dict[str, Any]:
    source = Path(source_dir).resolve()
    work = Path(work_root).resolve()
    batch = Path(batch_root).resolve()
    pdfs = sorted(source.glob("*.pdf"), key=lambda path: path.stem.casefold())
    corpus_errors: list[str] = []
    if len(pdfs) != EXPECTED_PATENT_COUNT:
        corpus_errors.append(
            f"source_pdf_count:{len(pdfs)}:expected:{EXPECTED_PATENT_COUNT}"
        )
    publications = [path.stem.upper() for path in pdfs]
    if len(publications) != len(set(publications)):
        corpus_errors.append("duplicate_publication_numbers")

    documents = [
        _audit_one(
            visible_id=f"Patent-{index:03d}",
            source_pdf=pdf,
            work_dir=work / pdf.stem.upper(),
            package_dir=batch / "patent" / f"Patent-{index:03d}",
        )
        for index, pdf in enumerate(pdfs, 1)
    ]
    failed = [item["visible_id"] for item in documents if not item["ok"]]
    language_counts = Counter(
        item.get("source_language", "unknown") for item in documents
    )
    report = {
        "schema_version": 1,
        "source_dir": str(source),
        "work_root": str(work),
        "batch_root": str(batch),
        "expected_document_count": EXPECTED_PATENT_COUNT,
        "document_count": len(documents),
        "language_counts": dict(sorted(language_counts.items())),
        "ocr_document_count": sum(
            1 for item in documents if int(item.get("ocr_page_count") or 0) > 0
        ),
        "ocr_page_count": sum(
            int(item.get("ocr_page_count") or 0) for item in documents
        ),
        "page_count": sum(int(item.get("page_count") or 0) for item in documents),
        "failed_documents": failed,
        "corpus_errors": corpus_errors,
        "documents": documents,
    }
    report["ok"] = (
        not corpus_errors
        and len(documents) == EXPECTED_PATENT_COUNT
        and not failed
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", required=True, type=Path)
    parser.add_argument("--work-root", required=True, type=Path)
    parser.add_argument("--batch-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    report = audit_patent_corpus(
        source_dir=args.source_dir,
        work_root=args.work_root,
        batch_root=args.batch_root,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(
        json.dumps(
            {
                "ok": report["ok"],
                "document_count": report["document_count"],
                "failed_documents": report["failed_documents"],
                "output": str(args.output.resolve()),
            },
            ensure_ascii=False,
        )
    )
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
