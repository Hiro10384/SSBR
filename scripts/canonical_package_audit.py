"""Audit canonical literature packages for source/record identity mismatches.

The audit deliberately combines independent signals.  PDF metadata titles are
useful but not authoritative because publisher files often contain placeholders;
record DOI presence, first-page title coverage, hashes, page markers, and the
bilingual summary front matter are checked as well.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

import fitz
import yaml


FORMAL_LIBRARIES = ("journal", "thesis", "patent")
DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.IGNORECASE)
WORD_RE = re.compile(r"[a-z0-9]+|[\u3400-\u9fff]", re.IGNORECASE)
PAGE_MARKER_RE = re.compile(r"^<!--\s*PDF_PAGE:\s*(\d+)\s*-->\s*$", re.MULTILINE)
FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", re.DOTALL)
LATIN_STOPWORDS = {
    "a", "an", "and", "as", "at", "by", "for", "from", "in", "into", "of",
    "on", "or", "the", "to", "toward", "towards", "using", "via", "with",
    "study", "research", "effect", "effects", "properties", "property",
}
PLACEHOLDER_TITLE_PATTERNS = (
    "untitled",
    "microsoft word",
    "type of the paper",
    "article template",
    "manuscript",
)
SUMMARY_IDENTITY_FIELDS = (
    "internal_id",
    "visible_id",
    "library",
    "document_type",
    "quality_status",
    "migration_batch_id",
)


def _sha256(path: Path, block_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(block_size):
            digest.update(block)
    return digest.hexdigest()


def _normal(value: Any) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).casefold()
    return " ".join(WORD_RE.findall(text))


def _compact(value: Any) -> str:
    return _normal(value).replace(" ", "")


def _meaningful_tokens(value: Any) -> set[str]:
    normalized = unicodedata.normalize("NFKC", str(value or "")).casefold()
    latin = {
        token
        for token in re.findall(r"[a-z0-9]+", normalized)
        if len(token) >= 3 and token not in LATIN_STOPWORDS
    }
    cjk = "".join(re.findall(r"[\u3400-\u9fff]", normalized))
    cjk_bigrams = {cjk[index : index + 2] for index in range(max(0, len(cjk) - 1))}
    return latin | cjk_bigrams


def _title_similarity(left: Any, right: Any) -> float:
    left_compact = _compact(left)
    right_compact = _compact(right)
    if not left_compact or not right_compact:
        return 0.0
    if left_compact in right_compact or right_compact in left_compact:
        shorter = min(len(left_compact), len(right_compact))
        longer = max(len(left_compact), len(right_compact))
        return max(0.92, shorter / longer)
    sequence = SequenceMatcher(None, left_compact, right_compact).ratio()
    left_tokens = _meaningful_tokens(left)
    right_tokens = _meaningful_tokens(right)
    if not left_tokens or not right_tokens:
        return sequence
    overlap = len(left_tokens & right_tokens)
    coverage = overlap / min(len(left_tokens), len(right_tokens))
    jaccard = overlap / len(left_tokens | right_tokens)
    return max(sequence, 0.7 * coverage + 0.3 * jaccard)


def _title_text_coverage(title: Any, text: Any) -> float:
    title_compact = _compact(title)
    text_compact = _compact(text)
    if not title_compact or not text_compact:
        return 0.0
    if title_compact in text_compact:
        return 1.0
    tokens = _meaningful_tokens(title)
    if not tokens:
        return 0.0
    normalized_text = unicodedata.normalize("NFKC", str(text or "")).casefold()
    matched = sum(token in normalized_text for token in tokens)
    return matched / len(tokens)


def _clean_doi(value: Any) -> str:
    doi = str(value or "").strip().casefold()
    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi\s*:\s*)", "", doi)
    doi = re.sub(r"downloaded.*$", "", doi)
    return doi.rstrip(".,;:)]}\u3002\uff0c\uff1b")


def _extract_dois(value: Any) -> list[str]:
    result: list[str] = []
    for match in DOI_RE.findall(str(value or "")):
        doi = _clean_doi(match)
        if doi and doi not in result:
            result.append(doi)
    return result


def _valid_pdf_title(value: Any) -> bool:
    title = str(value or "").strip()
    lowered = title.casefold()
    if len(_compact(title)) < 12:
        return False
    if any(pattern in lowered for pattern in PLACEHOLDER_TITLE_PATTERNS):
        return False
    if lowered.endswith((".doc", ".docx", ".pdf")):
        return False
    return True


def _read_summary(path: Path) -> tuple[dict[str, Any], str]:
    content = path.read_text(encoding="utf-8", errors="replace")
    match = FRONT_MATTER_RE.match(content)
    if not match:
        return {}, content
    metadata = yaml.safe_load(match.group(1)) or {}
    return (metadata if isinstance(metadata, dict) else {}), match.group(2)


def _asset_map(record: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        str(asset.get("relative_path") or ""): asset
        for asset in record.get("assets") or []
        if isinstance(asset, dict)
    }


def audit_package(record_path: Path) -> dict[str, Any]:
    package_dir = record_path.parent
    record = json.loads(record_path.read_text(encoding="utf-8"))
    visible_id = str(record.get("visible_id") or package_dir.name)
    issues: list[str] = []
    warnings: list[str] = []
    paths = {
        name: package_dir / name
        for name in ("source.pdf", "full_text.md", "summary.md", "summary_zh.md", "summary_en.md")
    }
    missing = [name for name, path in paths.items() if not path.is_file()]
    issues.extend(f"missing_file:{name}" for name in missing)
    if missing:
        return {
            "visible_id": visible_id,
            "library": record.get("library") or "",
            "record_title": record.get("title") or "",
            "record_doi": record.get("doi") or "",
            "status": "fail",
            "classification": "structural_failure",
            "issues": issues,
            "warnings": warnings,
            "package_path": str(package_dir),
        }

    assets = _asset_map(record)
    actual_hashes = {name: _sha256(path) for name, path in paths.items()}
    record_source_hash = str(record.get("source_sha256") or "")
    extraction = record.get("extraction") or {}
    expected_source_hashes = {
        record_source_hash,
        str(extraction.get("source_sha256") or ""),
        str((assets.get("source.pdf") or {}).get("source_sha256") or ""),
    } - {""}
    if any(value != actual_hashes["source.pdf"] for value in expected_source_hashes):
        issues.append("source_pdf_hash_mismatch")
    expected_full_text_hashes = {
        str(extraction.get("full_text_sha256") or ""),
        str((assets.get("full_text.md") or {}).get("source_sha256") or ""),
    } - {""}
    if any(value != actual_hashes["full_text.md"] for value in expected_full_text_hashes):
        issues.append("full_text_hash_mismatch")
    for name in ("summary.md", "summary_zh.md", "summary_en.md"):
        expected = str((assets.get(name) or {}).get("source_sha256") or "")
        if expected and expected != actual_hashes[name]:
            issues.append(f"asset_hash_mismatch:{name}")
    if actual_hashes["summary.md"] != actual_hashes["summary_zh.md"]:
        issues.append("summary_zh_copy_mismatch")

    full_text = paths["full_text.md"].read_text(encoding="utf-8", errors="replace")
    markers = [int(value) for value in PAGE_MARKER_RE.findall(full_text)]
    pdf = fitz.open(paths["source.pdf"])
    try:
        page_count = pdf.page_count
        pdf_metadata = dict(pdf.metadata or {})
        first_pages = "\n".join(pdf[index].get_text("text") for index in range(min(2, page_count)))
    finally:
        pdf.close()
    if markers != list(range(1, page_count + 1)):
        issues.append("full_text_page_markers_mismatch")
    recorded_page_count = extraction.get("page_count")
    if recorded_page_count is not None and int(recorded_page_count) != page_count:
        issues.append("recorded_page_count_mismatch")

    record_title = str(record.get("title") or "")
    pdf_title = str(pdf_metadata.get("title") or "").strip()
    pdf_title_valid = _valid_pdf_title(pdf_title)
    metadata_title_score = _title_similarity(record_title, pdf_title) if pdf_title_valid else None
    first_page_title_score = _title_text_coverage(record_title, first_pages)
    full_text_title_score = _title_text_coverage(record_title, full_text)

    record_doi = _clean_doi(record.get("doi"))
    metadata_dois = _extract_dois("\n".join(str(value or "") for value in pdf_metadata.values()))
    first_page_dois = _extract_dois(first_pages)
    pdf_dois = list(dict.fromkeys(metadata_dois + first_page_dois))
    record_doi_present = bool(record_doi and record_doi in pdf_dois)
    primary_pdf_doi = record_doi if record_doi_present else (metadata_dois + first_page_dois + [""])[0]
    if record_doi and pdf_dois and not record_doi_present:
        strong_title_identity = (
            (metadata_title_score is not None and metadata_title_score >= 0.72)
            or first_page_title_score >= 0.82
        )
        issues.append(
            "record_doi_metadata_mismatch"
            if strong_title_identity
            else "record_pdf_doi_mismatch"
        )

    summary_meta: dict[str, dict[str, Any]] = {}
    for name in ("summary.md", "summary_zh.md", "summary_en.md"):
        summary_meta[name], _ = _read_summary(paths[name])
        if not summary_meta[name]:
            issues.append(f"missing_summary_front_matter:{name}")
    for field in SUMMARY_IDENTITY_FIELDS:
        expected = record.get(field)
        values = [
            summary_meta[name].get(field)
            for name in ("summary.md", "summary_zh.md", "summary_en.md")
        ]
        if any(value != expected for value in values):
            issues.append(f"summary_record_field_mismatch:{field}")
    expected_year = record.get("year")
    if any(summary_meta[name].get("year") != expected_year for name in summary_meta):
        issues.append("summary_record_field_mismatch:year")
    expected_doi = _clean_doi(record.get("doi"))
    summary_dois = {
        name: _clean_doi(metadata.get("doi"))
        for name, metadata in summary_meta.items()
    }
    if any(value != expected_doi for value in summary_dois.values()):
        issues.append("summary_record_field_mismatch:doi")
    record_author = _normal(record.get("author"))
    if record_author and not any(
        _normal(metadata.get("author")) == record_author for metadata in summary_meta.values()
    ):
        issues.append("summary_record_field_mismatch:author")
    for name, metadata in summary_meta.items():
        body = _read_summary(paths[name])[1]
        body_dois = _extract_dois(body)
        if expected_doi and body_dois and expected_doi not in body_dois:
            issues.append(f"summary_body_doi_mismatch:{name}")
    summary_title_scores = {
        name: _title_similarity(record_title, metadata.get("title"))
        for name, metadata in summary_meta.items()
    }
    if max(summary_title_scores.values(), default=0.0) < 0.72:
        issues.append("record_summary_title_mismatch")

    strong_pdf_title_mismatch = (
        pdf_title_valid
        and metadata_title_score is not None
        and metadata_title_score < 0.42
        and first_page_title_score < 0.48
    )
    title_source_mismatch = max(first_page_title_score, full_text_title_score) < 0.32 and (
        strong_pdf_title_mismatch or (bool(record_doi) and not record_doi_present)
    )
    if title_source_mismatch and "record_pdf_doi_mismatch" not in issues:
        issues.append("record_pdf_title_mismatch")
    elif pdf_title_valid and metadata_title_score is not None and metadata_title_score < 0.42:
        warnings.append("pdf_metadata_title_low_similarity")

    structural_issue = any(
        issue.startswith(("missing_file:", "source_pdf_hash_", "full_text_hash_", "asset_hash_"))
        or issue in {"full_text_page_markers_mismatch", "recorded_page_count_mismatch"}
        for issue in issues
    )
    identity_issue = any(
        issue in {"record_pdf_doi_mismatch", "record_pdf_title_mismatch"}
        for issue in issues
    )
    metadata_issue = any(
        issue.startswith(("summary_record_field_mismatch:", "summary_body_doi_mismatch:"))
        or issue in {
            "record_doi_metadata_mismatch",
            "record_summary_title_mismatch",
            "summary_zh_copy_mismatch",
        }
        for issue in issues
    )
    if structural_issue:
        classification = "structural_failure"
    elif identity_issue:
        classification = "source_identity_mismatch"
    elif metadata_issue:
        classification = "metadata_mismatch"
    else:
        classification = "consistent"
    return {
        "visible_id": visible_id,
        "library": record.get("library") or "",
        "record_title": record_title,
        "pdf_metadata_title": pdf_title,
        "record_doi": record_doi,
        "primary_pdf_doi": primary_pdf_doi,
        "record_doi_present": record_doi_present,
        "metadata_title_score": None if metadata_title_score is None else round(metadata_title_score, 4),
        "first_page_title_score": round(first_page_title_score, 4),
        "full_text_title_score": round(full_text_title_score, 4),
        "summary_title_score_max": round(max(summary_title_scores.values(), default=0.0), 4),
        "page_count": page_count,
        "page_marker_count": len(markers),
        "source_sha256": actual_hashes["source.pdf"],
        "full_text_sha256": actual_hashes["full_text.md"],
        "status": "fail" if issues else "pass",
        "classification": classification,
        "issues": issues,
        "warnings": warnings,
        "package_path": str(package_dir),
    }


def audit_batch(batch_root: str | Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    root = Path(batch_root).resolve()
    rows: list[dict[str, Any]] = []
    for library in FORMAL_LIBRARIES:
        for record_path in sorted((root / library).glob("*/record.json")):
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if record.get("quality_status") == "accepted":
                rows.append(audit_package(record_path))
    for field, issue_name in (
        ("record_doi", "duplicate_record_doi"),
        ("source_sha256", "duplicate_source_pdf"),
    ):
        grouped: dict[str, list[dict[str, Any]]] = {}
        for row in rows:
            value = str(row.get(field) or "")
            if value:
                grouped.setdefault(value, []).append(row)
        for value, matches in grouped.items():
            if len(matches) < 2:
                continue
            for row in matches:
                row["issues"].append(f"{issue_name}:{value}")
                row["status"] = "fail"
                if row["classification"] == "consistent":
                    row["classification"] = "metadata_mismatch"
    classifications = Counter(row["classification"] for row in rows)
    failures = [row for row in rows if row["status"] == "fail"]
    summary = {
        "batch_root": str(root),
        "record_count": len(rows),
        "library_counts": dict(sorted(Counter(row["library"] for row in rows).items())),
        "pass_count": len(rows) - len(failures),
        "fail_count": len(failures),
        "classification_counts": dict(sorted(classifications.items())),
        "failed_visible_ids": [row["visible_id"] for row in failures],
        "valid": bool(rows) and not failures,
    }
    return rows, summary


def write_reports(
    batch_root: str | Path,
    *,
    output_json: str | Path,
    output_csv: str | Path | None = None,
) -> dict[str, Any]:
    rows, summary = audit_batch(batch_root)
    json_path = Path(output_json).resolve()
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(
        json.dumps({"summary": summary, "records": rows}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    if output_csv:
        csv_path = Path(output_csv).resolve()
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        fieldnames = list(rows[0]) if rows else ["status"]
        with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            for row in rows:
                writer.writerow(
                    {
                        key: json.dumps(value, ensure_ascii=False) if isinstance(value, list) else value
                        for key, value in row.items()
                    }
                )
    return {**summary, "json_report": str(json_path), "csv_report": str(output_csv or "")}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-root", required=True)
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--output-csv")
    args = parser.parse_args(argv)
    report = write_reports(
        args.batch_root,
        output_json=args.output_json,
        output_csv=args.output_csv,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
