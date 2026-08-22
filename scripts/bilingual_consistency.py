"""Audit Chinese/English views against one canonical three-library batch."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sqlite3
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

FORMAL_LIBRARIES = ("journal", "thesis", "patent")
CROSS_LOCALE_IDENTITY_FIELDS = (
    "internal_id",
    "visible_id",
    "library",
    "document_type",
    "language",
    "year",
    "doi",
    "quality_status",
    "migration_batch_id",
    "aliases",
    "application_number",
    "publication_number",
    "jurisdiction",
    "kind_code",
    "filing_date",
    "publication_date",
    "classifications",
)
RECORD_IDENTITY_FIELDS = CROSS_LOCALE_IDENTITY_FIELDS[:9]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _summary(path: Path) -> tuple[dict[str, Any], str]:
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", content, flags=re.DOTALL)
    if not match:
        return {}, content
    metadata = yaml.safe_load(match.group(1)) or {}
    return (metadata if isinstance(metadata, dict) else {}), match.group(2)


def _chunk_counts(index_path: Path) -> dict[str, int]:
    connection = sqlite3.connect(f"{index_path.resolve().as_uri()}?mode=ro", uri=True)
    try:
        return dict(
            connection.execute(
                "SELECT visible_id, count(*) FROM chunks GROUP BY visible_id"
            ).fetchall()
        )
    finally:
        connection.close()


def _resolve_lexical_index(batch_root: Path) -> Path:
    """Use the same immutable generation selected by the runtime.

    Historical batches keep their fixed ``indexes/canonical_fts.sqlite3`` file,
    while the active batch is served through ``active_batch.json``.  Reading the
    retired fixed file for the active batch can incorrectly report recently
    committed documents as unindexed.
    """

    root = batch_root.resolve()
    from scripts.canonical_library import (
        load_active_batch_pointer,
        resolve_active_index_paths,
    )

    pointer = load_active_batch_pointer() or {}
    pointer_root = str(pointer.get("root") or "").strip()
    if pointer_root and Path(pointer_root).resolve() == root:
        paths = resolve_active_index_paths(
            pointer=pointer,
            batch_root=root,
            require_exists=True,
        )
        return Path(paths["lexical"]).resolve()
    return (root / "indexes" / "canonical_fts.sqlite3").resolve()


def _mismatched_fields(
    left: dict[str, Any],
    right: dict[str, Any],
    fields: tuple[str, ...],
) -> list[str]:
    return [field for field in fields if left.get(field) != right.get(field)]


def _body_without_identifier_history(body: str) -> str:
    """Exclude compatibility-only identifier history from primary-content checks."""

    history = re.search(
        r"(?im)^##\s+(?:编号沿革|编号历史|Identifier History|Numbering History)\s*$",
        body,
    )
    return body[: history.start()] if history else body


def audit_bilingual_batch(batch_root: str | Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    root = Path(batch_root).resolve()
    lexical_index = _resolve_lexical_index(root)
    chunks = _chunk_counts(lexical_index)
    rows: list[dict[str, Any]] = []
    for library in FORMAL_LIBRARIES:
        for record_path in sorted((root / library).glob("*/record.json")):
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if record.get("quality_status") != "accepted":
                continue
            visible_id = str(record["visible_id"])
            zh_path = record_path.parent / "summary.md"
            zh_copy_path = record_path.parent / "summary_zh.md"
            en_path = record_path.parent / "summary_en.md"
            issues: list[str] = []
            if not zh_path.is_file() or not zh_copy_path.is_file() or not en_path.is_file():
                issues.append("missing_bilingual_summary")
                zh_meta, zh_body, en_meta, en_body = {}, "", {}, ""
            else:
                zh_meta, zh_body = _summary(zh_path)
                en_meta, en_body = _summary(en_path)
                if _sha256(zh_path) != _sha256(zh_copy_path):
                    issues.append("summary_zh_copy_mismatch")
                cross_locale_mismatches = _mismatched_fields(
                    zh_meta,
                    en_meta,
                    CROSS_LOCALE_IDENTITY_FIELDS,
                )
                if cross_locale_mismatches:
                    issues.append(
                        "cross_locale_identity_mismatch:"
                        + ",".join(cross_locale_mismatches)
                    )
                for locale, metadata in (("zh", zh_meta), ("en", en_meta)):
                    record_mismatches = _mismatched_fields(
                        metadata,
                        record,
                        RECORD_IDENTITY_FIELDS,
                    )
                    if record_mismatches:
                        issues.append(
                            f"record_identity_mismatch_{locale}:"
                            + ",".join(record_mismatches)
                        )
            if zh_meta.get("visible_id") != visible_id or en_meta.get("visible_id") != visible_id:
                issues.append("visible_id_metadata_mismatch")
            aliases = [
                str(item.get("old_id") or "")
                for item in record.get("aliases", [])
                if str(item.get("old_id") or "")
            ]
            zh_main = _body_without_identifier_history(zh_body)
            en_main = _body_without_identifier_history(en_body)
            if any(alias.casefold() in zh_main.casefold() for alias in aliases):
                issues.append("legacy_alias_primary_in_zh")
            if any(alias.casefold() in en_main.casefold() for alias in aliases):
                issues.append("legacy_alias_primary_in_en")
            if chunks.get(visible_id, 0) < 1:
                issues.append("document_has_no_index_chunk")
            rows.append(
                {
                    "internal_id": record["internal_id"],
                    "visible_id": visible_id,
                    "library": library,
                    "document_type": record["document_type"],
                    "language": record.get("language") or "",
                    "title": record.get("title") or "",
                    "zh_summary": str(zh_path),
                    "en_summary": str(en_path),
                    "alias_count": len(aliases),
                    "index_chunk_count": chunks.get(visible_id, 0),
                    "zh_en_internal_id_match": zh_meta.get("internal_id") == en_meta.get("internal_id"),
                    "zh_en_visible_id_match": zh_meta.get("visible_id") == en_meta.get("visible_id"),
                    "zh_en_library_match": zh_meta.get("library") == en_meta.get("library"),
                    "visible_id_in_zh_body": visible_id in zh_body,
                    "visible_id_in_en_body": visible_id in en_body,
                    "status": "pass" if not issues else "fail",
                    "issues": ";".join(issues),
                }
            )
    status_counts = Counter(row["status"] for row in rows)
    summary = {
        "batch_root": str(root),
        "record_count": len(rows),
        "pass_count": status_counts.get("pass", 0),
        "fail_count": status_counts.get("fail", 0),
        "library_counts": dict(sorted(Counter(row["library"] for row in rows).items())),
        "chunk_count": sum(row["index_chunk_count"] for row in rows),
        "lexical_index": str(lexical_index),
        "valid": bool(rows) and status_counts.get("fail", 0) == 0,
    }
    return rows, summary


def write_report(batch_root: str | Path, output_path: str | Path) -> dict[str, Any]:
    rows, summary = audit_bilingual_batch(batch_root)
    path = Path(output_path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.casefold() == ".json":
        path.write_text(
            json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False, indent=2)
            + "\n",
            encoding="utf-8",
        )
    else:
        with path.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else ["status"])
            writer.writeheader()
            writer.writerows(rows)
    return {**summary, "report": str(path)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-root", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    result = write_report(args.batch_root, args.output)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
