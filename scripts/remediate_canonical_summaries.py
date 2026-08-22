"""Make canonical visible IDs primary in staged bilingual summaries."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.canonical_library import FORMAL_LIBRARIES

SUMMARY_FILES = ("summary.md", "summary_zh.md", "summary_en.md")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _atomic_text(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8", newline="\n")
    os.replace(temporary, path)


def _split_front_matter(content: str) -> tuple[str, str]:
    match = re.match(r"\A(---\s*\n.*?\n---\s*\n?)(.*)\Z", content, flags=re.DOTALL)
    if not match:
        raise ValueError("Canonical summary is missing YAML front matter")
    return match.group(1), match.group(2)


def _replace_aliases(body: str, aliases: list[str], visible_id: str) -> str:
    output = body
    for old_id in sorted(set(aliases), key=len, reverse=True):
        output = re.sub(
            rf"(?<![A-Za-z0-9_-]){re.escape(old_id)}(?![A-Za-z0-9_-])",
            visible_id,
            output,
            flags=re.IGNORECASE,
        )
    return output


def _identity_section(visible_id: str, aliases: list[str], *, locale: str) -> str:
    alias_text = ", ".join(sorted(set(aliases))) or "None"
    if locale == "en":
        return (
            "## Identifier History\n\n"
            f"- **Current canonical ID:** {visible_id}\n"
            f"- **Legacy aliases (lookup only):** {alias_text}\n"
        )
    return (
        "## 编号沿革\n\n"
        f"- **当前规范编号：** {visible_id}\n"
        f"- **旧编号（仅用于兼容检索）：** {alias_text if aliases else '无'}\n"
    )


def remediate_package(record_path: Path) -> dict[str, Any]:
    record = json.loads(record_path.read_text(encoding="utf-8"))
    if record.get("quality_status") != "accepted":
        return {"changed": 0, "visible_id": record.get("visible_id")}
    visible_id = str(record["visible_id"])
    aliases = [
        str(item.get("old_id") or "").strip()
        for item in record.get("aliases", [])
        if str(item.get("old_id") or "").strip()
    ]
    changed = 0
    for filename in SUMMARY_FILES:
        path = record_path.parent / filename
        if not path.is_file():
            raise FileNotFoundError(f"Canonical summary is missing: {path}")
        content = path.read_text(encoding="utf-8")
        front_matter, body = _split_front_matter(content)
        marker = "## Identifier History" if filename == "summary_en.md" else "## 编号沿革"
        if marker in body:
            body = body.split(marker, 1)[0].rstrip()
        body = _replace_aliases(body, aliases, visible_id).rstrip()
        section = _identity_section(
            visible_id, aliases, locale="en" if filename == "summary_en.md" else "zh"
        )
        updated = f"{front_matter}{body}\n\n{section}"
        if updated != content:
            _atomic_text(path, updated)
            changed += 1

    for asset in record.get("assets", []):
        relative_path = str(asset.get("relative_path") or "")
        if relative_path not in SUMMARY_FILES:
            continue
        path = record_path.parent / relative_path
        asset["source_sha256"] = _sha256(path)
        asset.setdefault("metadata", {})["size_bytes"] = path.stat().st_size
    _atomic_text(record_path, json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    return {"changed": changed, "visible_id": visible_id, "aliases": len(aliases)}


def remediate_batch(batch_root: str | Path, records_jsonl: str | Path | None = None) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    results: list[dict[str, Any]] = []
    records: list[dict[str, Any]] = []
    for library in FORMAL_LIBRARIES:
        for record_path in sorted((root / library).glob("*/record.json")):
            results.append(remediate_package(record_path))
            records.append(json.loads(record_path.read_text(encoding="utf-8")))
    for record_path in sorted((root / "quarantine").glob("*/record.json")):
        records.append(json.loads(record_path.read_text(encoding="utf-8")))
    if records_jsonl:
        output = Path(records_jsonl).resolve()
        _atomic_text(
            output,
            "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records),
        )
    return {
        "canonical_records": len(records),
        "accepted_records": len(results),
        "summary_files_changed": sum(item["changed"] for item in results),
        "alias_count": sum(item.get("aliases", 0) for item in results),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-root", required=True)
    parser.add_argument("--records-jsonl")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(
        json.dumps(
            remediate_batch(args.batch_root, args.records_jsonl),
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
