"""Synchronize manifest/catalog records after bilingual KB file backfill.

This script preserves existing records where possible and appends lightweight
records for newly mirrored directories. It does not inspect or download PDFs.
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import date
from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CN_ROOT = PROJECT_ROOT
DEFAULT_EN_ROOT = PROJECT_ROOT.parent / "SSBR（英文版）"


def _read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        return {}


def _front_matter(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", text, re.DOTALL)
    if not match:
        return {}
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return {}
    return data if isinstance(data, dict) else {}


def _doc_dirs(root: Path) -> list[Path]:
    if not root.exists():
        return []
    return [
        path
        for path in sorted(root.iterdir())
        if path.is_dir() and (path / "summary.md").exists()
    ]


def _as_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return ", ".join(_as_text(item) for item in value if _as_text(item))
    return str(value)


def _thesis_id(doc_dir: Path, source: dict[str, Any], front: dict[str, Any]) -> str:
    return _as_text(source.get("thesis_id") or front.get("thesis_id") or doc_dir.name)


def _document_id(doc_dir: Path, source: dict[str, Any], front: dict[str, Any]) -> str:
    return _as_text(
        source.get("document_id")
        or source.get("sample_id")
        or front.get("document_id")
        or front.get("sample_id")
        or doc_dir.name
    )


def _summary_record(doc_dir: Path, *, kind: str) -> dict[str, Any]:
    source = _read_json(doc_dir / "source.json")
    front = _front_matter(doc_dir / "summary.md")
    if kind == "thesis":
        item_id = _thesis_id(doc_dir, source, front)
        id_key = "thesis_id"
    else:
        item_id = _document_id(doc_dir, source, front)
        id_key = "document_id"

    return {
        id_key: item_id,
        "title": _as_text(
            front.get("title")
            or source.get("manifest_title")
            or source.get("source_filename")
            or item_id
        ),
        "author": _as_text(front.get("author") or front.get("authors") or source.get("author")),
        "institution": _as_text(front.get("institution") or source.get("institution")),
        "degree": _as_text(front.get("degree") or source.get("degree")),
        "year": front.get("year") or source.get("year") or "",
        "ssbr_relevance": _as_text(front.get("ssbr_relevance") or source.get("ssbr_relevance")),
        "research_system_count": front.get("research_system_count") or source.get("research_system_count") or 0,
        "text_quality": _as_text(front.get("text_quality") or source.get("quality_status")),
        "generation_method": _as_text(front.get("generation_method") or source.get("generation_method") or "mirrored_alignment"),
        "source_filename": _as_text(source.get("source_filename") or source.get("primary_file")),
        "summary": f"{doc_dir.name}/summary.md",
    }


def _manifest_record(doc_dir: Path, *, kind: str) -> dict[str, Any]:
    source = _read_json(doc_dir / "source.json")
    front = _front_matter(doc_dir / "summary.md")
    record = dict(source)
    if kind == "thesis":
        item_id = _thesis_id(doc_dir, source, front)
        record.setdefault("thesis_id", item_id)
        record.setdefault("sha256", source.get("sha256") or front.get("source_sha256") or "")
        record.setdefault("primary_file", source.get("source_filename") or "")
        record.setdefault("primary_path", source.get("source_pdf") or "")
        record.setdefault("all_source_files", [record.get("primary_file", "")])
        record.setdefault("all_source_paths", [record.get("primary_path", "")])
        record.setdefault("duplicate_file_count", 0)
        record.setdefault(
            "extraction",
            {
                "status": "mirrored_alignment",
                "thesis_id": item_id,
                "output_dir": str(doc_dir),
                "source_json": str(doc_dir / "source.json"),
                "extracted_text": str(doc_dir / "extracted_text.md"),
                "quality_status": source.get("quality_status") or front.get("text_quality") or "",
                "pdf_pages": source.get("pdf_pages") or front.get("pdf_pages") or 0,
                "duplicate_of": source.get("duplicate_of"),
            },
        )
    else:
        item_id = _document_id(doc_dir, source, front)
        record.setdefault("document_id", item_id)
        record.setdefault("sample_id", item_id)
        record.setdefault("knowledge_base", front.get("knowledge_base") or "extended")
        record.setdefault("source_type", front.get("source_type") or source.get("source_type") or "mirrored_alignment")
        record.setdefault("status", source.get("status") or "mirrored_alignment")
        record.setdefault("target_dir", str(doc_dir))
        record.setdefault("files_created", sorted(path.name for path in doc_dir.iterdir() if path.is_file()))
    return record


def _merge_records(existing: list[dict[str, Any]], new_records: list[dict[str, Any]], key: str) -> list[dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for record in existing:
        value = _as_text(record.get(key))
        if value:
            merged[value] = record
    for record in new_records:
        value = _as_text(record.get(key))
        if value and value not in merged:
            merged[value] = record
    return [merged[key_value] for key_value in sorted(merged)]


def _sync_json_manifest(root: Path, *, kind: str, catalog: bool) -> None:
    path = root / ("catalog.json" if catalog else "manifest.json")
    existing_data = _read_json(path)
    key = "thesis_id" if kind == "thesis" else "document_id"
    builder = _summary_record if catalog else _manifest_record
    new_records = [builder(doc_dir, kind=kind) for doc_dir in _doc_dirs(root)]
    existing_records = existing_data.get("records", []) if isinstance(existing_data.get("records"), list) else []
    records = _merge_records(existing_records, new_records, key)

    if kind == "thesis":
        payload: dict[str, Any] = {
            **{k: v for k, v in existing_data.items() if k != "records"},
            "knowledge_base": existing_data.get("knowledge_base", "Thesis"),
            "generated_at": date.today().isoformat(),
            "source_file_count": len(records),
            "unique_thesis_count": len(records),
            "validated_summary_count": len(records),
            "records": records,
        }
    else:
        payload = {
            **{k: v for k, v in existing_data.items() if k != "records"},
            "knowledge_base": existing_data.get("knowledge_base", "extended"),
            "generated_at": date.today().isoformat(),
            "input_record_count": len(records),
            "valid_pdf_count": len(records),
            "prepared_summary_count": len(records),
            "records": records,
        }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def _sync_jsonl_manifest(root: Path, manifest_path: Path, *, kind: str) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    existing: dict[str, dict[str, Any]] = {}
    if manifest_path.exists():
        for line in manifest_path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            key = _as_text(record.get("sample_id") or record.get("document_id") or record.get("thesis_id"))
            if key:
                existing[key] = record

    for doc_dir in _doc_dirs(root):
        record = _manifest_record(doc_dir, kind=kind)
        key = _as_text(record.get("sample_id") or record.get("document_id") or record.get("thesis_id") or doc_dir.name)
        record.setdefault("sample_id", key)
        if key not in existing:
            existing[key] = record

    lines = [json.dumps(existing[key], ensure_ascii=False) for key in sorted(existing)]
    manifest_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Synchronize bilingual KB manifests/catalogs.")
    parser.add_argument("--cn-root", type=Path, default=DEFAULT_CN_ROOT)
    parser.add_argument("--en-root", type=Path, default=DEFAULT_EN_ROOT)
    args = parser.parse_args()

    cn_root = args.cn_root.resolve()
    en_root = args.en_root.resolve()

    for thesis_root in (cn_root / "Thesis", en_root / "Thesis"):
        _sync_json_manifest(thesis_root, kind="thesis", catalog=False)
        _sync_json_manifest(thesis_root, kind="thesis", catalog=True)

    cn_extended = cn_root / "Extended"
    _sync_json_manifest(cn_extended, kind="extended", catalog=False)
    _sync_json_manifest(cn_extended, kind="extended", catalog=True)

    en_extended = en_root / "english_literature_kb_extended"
    _sync_jsonl_manifest(
        en_extended / "interpretations",
        en_extended / "manifest" / "extended_journal_manifest.jsonl",
        kind="extended",
    )

    print("Manifest/catalog synchronization complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
