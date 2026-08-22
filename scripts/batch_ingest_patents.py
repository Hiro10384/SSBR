"""Resumably extract, summarize, validate, and stage a patent PDF corpus."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import yaml

from scripts.canonical_ingestion import prepare_canonical_package
from scripts.migrate_to_unified_three_libraries import write_manifest
from scripts.patent_pipeline.extract import extract_patent, normalize_extraction
from scripts.patent_pipeline.models import PatentExtraction
from scripts.patent_pipeline.summary import render_summary, summarize_patent
from scripts.patent_pipeline.validate import (
    validate_fact_bundle,
    validate_summary_markdown,
)


class PatentBatchError(RuntimeError):
    """Raised when a patent cannot pass a batch quality gate."""


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def _write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _load_extraction(output: Path, source: Path) -> PatentExtraction | None:
    path = output / "extraction.json"
    if not path.is_file():
        return None
    try:
        extraction = PatentExtraction.from_dict(
            json.loads(path.read_text(encoding="utf-8"))
        )
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        return None
    if extraction.source_sha256 != _sha256(source):
        return None
    if extraction.quality_status != "accepted":
        return None
    return normalize_extraction(extraction)


def _write_extraction(
    output: Path, source: Path, extraction: PatentExtraction
) -> None:
    output.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, output / "source.pdf")
    _write_json(output / "extraction.json", extraction.to_dict())
    (output / "full_text.md").write_text(
        extraction.full_text, encoding="utf-8", newline="\n"
    )


def _valid_existing_summary(
    output: Path,
    *,
    extraction: PatentExtraction,
    visible_id: str,
) -> bool:
    facts_path = output / "facts.json"
    zh_path = output / "summary_zh.md"
    en_path = output / "summary_en.md"
    if not all(path.is_file() for path in (facts_path, zh_path, en_path)):
        return False
    try:
        facts = json.loads(facts_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    validations = (
        validate_fact_bundle(facts, page_count=extraction.page_count),
        validate_summary_markdown(
            zh_path.read_text(encoding="utf-8"),
            locale="zh",
            page_count=extraction.page_count,
            visible_id=visible_id,
        ),
        validate_summary_markdown(
            en_path.read_text(encoding="utf-8"),
            locale="en",
            page_count=extraction.page_count,
            visible_id=visible_id,
        ),
    )
    return all(result.ok for result in validations)


def _rerender_valid_existing_facts(
    output: Path,
    *,
    extraction: PatentExtraction,
    visible_id: str,
) -> dict[str, Any] | None:
    facts_path = output / "facts.json"
    if not facts_path.is_file():
        return None
    try:
        facts = json.loads(facts_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    validation = validate_fact_bundle(facts, page_count=extraction.page_count)
    if not validation.ok:
        return None
    summary_zh = render_summary(facts, visible_id=visible_id, locale="zh")
    summary_en = render_summary(facts, visible_id=visible_id, locale="en")
    rendered_validations = (
        validate_summary_markdown(
            summary_zh,
            locale="zh",
            page_count=extraction.page_count,
            visible_id=visible_id,
        ),
        validate_summary_markdown(
            summary_en,
            locale="en",
            page_count=extraction.page_count,
            visible_id=visible_id,
        ),
    )
    if not all(result.ok for result in rendered_validations):
        return None
    (output / "summary.md").write_text(
        summary_zh, encoding="utf-8", newline="\n"
    )
    (output / "summary_zh.md").write_text(
        summary_zh, encoding="utf-8", newline="\n"
    )
    (output / "summary_en.md").write_text(
        summary_en, encoding="utf-8", newline="\n"
    )
    previous: dict[str, Any] = {}
    if (output / "validation.json").is_file():
        try:
            previous = json.loads(
                (output / "validation.json").read_text(encoding="utf-8")
            )
        except (OSError, json.JSONDecodeError):
            previous = {}
    model = str(previous.get("model") or "facts-rerender")
    _write_json(
        output / "validation.json",
        {
            "ok": True,
            "errors": [],
            "warnings": validation.warnings,
            "model": model,
        },
    )
    return {
        "visible_id": visible_id,
        "publication_number": extraction.publication_number,
        "status": "rerendered",
        "model": model,
    }


def _summarize_one(
    output: Path,
    extraction: PatentExtraction,
    *,
    visible_id: str,
    model: str,
) -> dict[str, Any]:
    if _valid_existing_summary(
        output, extraction=extraction, visible_id=visible_id
    ):
        validation = json.loads(
            (output / "validation.json").read_text(encoding="utf-8")
        ) if (output / "validation.json").is_file() else {}
        return {
            "visible_id": visible_id,
            "publication_number": extraction.publication_number,
            "status": "cached",
            "model": validation.get("model") or "cached",
        }
    rerendered = _rerender_valid_existing_facts(
        output,
        extraction=extraction,
        visible_id=visible_id,
    )
    if rerendered is not None:
        return rerendered
    bundle = summarize_patent(
        extraction,
        visible_id=visible_id,
        model=model or None,
        cache_dir=output / ".summary_cache",
    )
    _write_json(output / "facts.json", bundle.facts)
    (output / "summary.md").write_text(
        bundle.summary_zh, encoding="utf-8", newline="\n"
    )
    (output / "summary_zh.md").write_text(
        bundle.summary_zh, encoding="utf-8", newline="\n"
    )
    (output / "summary_en.md").write_text(
        bundle.summary_en, encoding="utf-8", newline="\n"
    )
    _write_json(
        output / "validation.json",
        {
            "ok": bundle.validation.ok,
            "errors": bundle.validation.errors,
            "warnings": bundle.validation.warnings,
            "model": bundle.model,
        },
    )
    return {
        "visible_id": visible_id,
        "publication_number": extraction.publication_number,
        "status": "generated",
        "model": bundle.model,
    }


def _seed_pilot(pilot_dir: Path | None, destination: Path) -> None:
    if pilot_dir is None or destination.exists():
        return
    if not (pilot_dir / "extraction.json").is_file():
        raise PatentBatchError(f"Pilot directory is incomplete: {pilot_dir}")
    shutil.copytree(pilot_dir, destination)


def _existing_staged_publication(package: Path) -> str:
    try:
        record = json.loads((package / "record.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return ""
    return str((record.get("patent") or {}).get("publication_number") or "")


_FRONT_MATTER_RE = re.compile(
    r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z",
    re.DOTALL,
)


def _summary_parts(path: Path) -> tuple[dict[str, Any], str]:
    try:
        value = path.read_text(encoding="utf-8")
    except OSError:
        return {}, ""
    match = _FRONT_MATTER_RE.match(value)
    if not match:
        return {}, value.strip()
    try:
        metadata = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        metadata = {}
    return metadata if isinstance(metadata, dict) else {}, match.group(2).strip()


def _staged_package_current(package: Path, output: Path) -> bool:
    for name in ("source.pdf", "facts.json", "extraction.json", "full_text.md"):
        staged = package / name
        source = output / name
        if not staged.is_file() or not source.is_file():
            return False
        if _sha256(staged) != _sha256(source):
            return False
    metadata_keys = (
        "visible_id",
        "summary_locale",
        "title",
        "applicants",
        "inventors",
        "author",
    )
    for name in ("summary_zh.md", "summary_en.md"):
        staged_metadata, staged_body = _summary_parts(package / name)
        source_metadata, source_body = _summary_parts(output / name)
        if staged_body != source_body:
            return False
        if any(
            staged_metadata.get(key) != source_metadata.get(key)
            for key in metadata_keys
        ):
            return False
    return True


def run_batch(
    *,
    source_dir: str | Path,
    work_root: str | Path,
    batch_root: str | Path,
    workers: int = 2,
    model: str = "",
    pilot_dir: str | Path | None = None,
) -> dict[str, Any]:
    source = Path(source_dir).resolve()
    work = Path(work_root).resolve()
    batch = Path(batch_root).resolve()
    if not source.is_dir():
        raise FileNotFoundError(source)
    if not (batch / "patent").is_dir():
        raise PatentBatchError(f"Target batch has no patent library: {batch}")
    pdfs = sorted(source.glob("*.pdf"), key=lambda path: path.stem.casefold())
    if not pdfs:
        raise PatentBatchError(f"No patent PDFs found: {source}")
    publications = [path.stem.upper() for path in pdfs]
    if len(publications) != len(set(publications)):
        raise PatentBatchError("Duplicate patent publication-number filenames")
    work.mkdir(parents=True, exist_ok=True)

    pilot = Path(pilot_dir).resolve() if pilot_dir else None
    _seed_pilot(pilot, work / pdfs[0].stem.upper())

    extracted: list[tuple[Path, Path, PatentExtraction, str]] = []
    extraction_rows: list[dict[str, Any]] = []
    for index, pdf in enumerate(pdfs, 1):
        visible_id = f"Patent-{index:03d}"
        output = work / pdf.stem.upper()
        extraction = _load_extraction(output, pdf)
        status = "cached"
        if extraction is None:
            extraction = extract_patent(
                pdf,
                cache_dir=output / ".ocr_cache",
            )
            status = "generated"
        _write_extraction(output, pdf, extraction)
        if extraction.quality_status != "accepted":
            raise PatentBatchError(
                f"{pdf.name} failed extraction: "
                f"unreadable_pages={list(extraction.unreadable_pages)}"
            )
        if extraction.publication_number != pdf.stem.upper():
            raise PatentBatchError(
                f"Publication mismatch for {pdf.name}: "
                f"{extraction.publication_number}"
            )
        extracted.append((pdf, output, extraction, visible_id))
        extraction_rows.append(
            {
                "visible_id": visible_id,
                "publication_number": extraction.publication_number,
                "source_language": extraction.source_language,
                "page_count": extraction.page_count,
                "ocr_page_count": extraction.ocr_page_count,
                "quality_status": extraction.quality_status,
                "status": status,
            }
        )
        _write_json(
            work / "batch_status.json",
            {"stage": "extracting", "documents": extraction_rows},
        )

    summary_rows: list[dict[str, Any]] = []
    failures: list[str] = []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        futures = {
            executor.submit(
                _summarize_one,
                output,
                extraction,
                visible_id=visible_id,
                model=model,
            ): (visible_id, extraction.publication_number)
            for _pdf, output, extraction, visible_id in extracted
        }
        for future in as_completed(futures):
            visible_id, publication = futures[future]
            try:
                summary_rows.append(future.result())
            except Exception as exc:
                failures.append(
                    f"{visible_id}/{publication}: {type(exc).__name__}: {exc}"
                )
            _write_json(
                work / "batch_status.json",
                {
                    "stage": "summarizing",
                    "extractions": extraction_rows,
                    "summaries": sorted(
                        summary_rows, key=lambda row: row["visible_id"]
                    ),
                    "failures": failures,
                },
            )
    if failures:
        raise PatentBatchError("Patent summaries failed: " + " | ".join(failures))

    canonical_rows: list[dict[str, Any]] = []
    workspace = work / "_canonical_workspace"
    for _pdf, output, extraction, visible_id in extracted:
        final_package = batch / "patent" / visible_id
        if final_package.is_dir():
            publication = _existing_staged_publication(final_package)
            if publication != extraction.publication_number:
                raise PatentBatchError(
                    f"Staged {visible_id} contains {publication}, expected "
                    f"{extraction.publication_number}"
                )
            if _staged_package_current(final_package, output):
                canonical_rows.append(
                    {
                        "visible_id": visible_id,
                        "publication_number": publication,
                        "status": "cached",
                    }
                )
                continue
            if final_package.resolve().parent != (batch / "patent").resolve():
                raise PatentBatchError(
                    f"Refusing to replace package outside patent root: {final_package}"
                )
            shutil.rmtree(final_package)
        document_workspace = workspace / visible_id
        if document_workspace.exists():
            shutil.rmtree(document_workspace)
        record, package, chunks = prepare_canonical_package(
            source_dir=output,
            target_kb="patent",
            markdown_zh=(output / "summary_zh.md").read_text(encoding="utf-8"),
            markdown_en=(output / "summary_en.md").read_text(encoding="utf-8"),
            batch_root=batch,
            workspace=document_workspace,
            requested_visible_id=visible_id,
        )
        if record["visible_id"] != visible_id:
            raise PatentBatchError(
                f"Canonical allocation drift: expected {visible_id}, "
                f"got {record['visible_id']}"
            )
        shutil.copytree(package, final_package, copy_function=shutil.copy2)
        canonical_rows.append(
            {
                "visible_id": visible_id,
                "publication_number": extraction.publication_number,
                "language": record["language"],
                "chunk_count": len(chunks),
                "status": "staged",
            }
        )
        _write_json(
            work / "batch_status.json",
            {
                "stage": "canonicalizing",
                "extractions": extraction_rows,
                "summaries": sorted(
                    summary_rows, key=lambda row: row["visible_id"]
                ),
                "canonical": canonical_rows,
            },
        )
    manifest = write_manifest(batch)
    result = {
        "stage": "complete",
        "source_dir": str(source),
        "batch_root": str(batch),
        "document_count": len(extracted),
        "ocr_document_count": sum(
            bool(row["ocr_page_count"]) for row in extraction_rows
        ),
        "ocr_page_count": sum(row["ocr_page_count"] for row in extraction_rows),
        "language_counts": {
            language: sum(
                row["source_language"] == language for row in extraction_rows
            )
            for language in ("zh", "en")
        },
        "manifest_files": len(manifest),
        "documents": canonical_rows,
    }
    _write_json(work / "batch_status.json", result)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", required=True)
    parser.add_argument("--work-root", required=True)
    parser.add_argument("--batch-root", required=True)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--model", default="")
    parser.add_argument("--pilot-dir")
    args = parser.parse_args(argv)
    result = run_batch(
        source_dir=args.source_dir,
        work_root=args.work_root,
        batch_root=args.batch_root,
        workers=args.workers,
        model=args.model,
        pilot_dir=args.pilot_dir,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
