"""Audit and backfill bilingual SSBR knowledge-base file alignment.

The two desktop projects are maintained as separate Chinese and English
worktrees. This script keeps the local file databases aligned without
overwriting existing curated files:

* main sample KB: SSBR/dataset/interpretations <-> English direct literature KB
* thesis KB: SSBR/Thesis <-> English Thesis
* extended KB: SSBR/Extended <-> English extended literature KB

Only missing files/directories are copied. Existing files are never modified.
"""

from __future__ import annotations

import argparse
import json
import shutil
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CN_ROOT = PROJECT_ROOT
DEFAULT_EN_ROOT = PROJECT_ROOT.parent / "SSBR（英文版）"


@dataclass(frozen=True)
class KbPair:
    name: str
    cn_root: Path
    en_root: Path
    description: str


def _doc_dirs(root: Path) -> dict[str, Path]:
    if not root.exists():
        return {}
    docs: dict[str, Path] = {}
    for path in sorted(root.iterdir()):
        if path.is_dir() and (path / "summary.md").exists():
            docs[path.name] = path
    return docs


def _file_names(doc_dir: Path | None) -> set[str]:
    if not doc_dir or not doc_dir.exists():
        return set()
    return {path.name for path in doc_dir.iterdir() if path.is_file()}


def _copy_missing_file(source: Path, target: Path, *, apply: bool) -> dict[str, Any]:
    action = {
        "source": str(source),
        "target": str(target),
        "bytes": source.stat().st_size,
        "applied": False,
    }
    if apply:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        action["applied"] = True
    return action


def _sync_pair(pair: KbPair, *, apply: bool) -> dict[str, Any]:
    cn_docs = _doc_dirs(pair.cn_root)
    en_docs = _doc_dirs(pair.en_root)
    all_ids = sorted(set(cn_docs) | set(en_docs))

    report: dict[str, Any] = {
        "description": pair.description,
        "cn_root": str(pair.cn_root),
        "en_root": str(pair.en_root),
        "before": {
            "cn_document_count": len(cn_docs),
            "en_document_count": len(en_docs),
            "unique_document_count": len(all_ids),
            "overlap_count": len(set(cn_docs) & set(en_docs)),
            "cn_only_ids": sorted(set(cn_docs) - set(en_docs)),
            "en_only_ids": sorted(set(en_docs) - set(cn_docs)),
        },
        "created_files": [],
        "missing_source_warnings": [],
    }

    for doc_id in all_ids:
        cn_dir = cn_docs.get(doc_id)
        en_dir = en_docs.get(doc_id)
        cn_files = _file_names(cn_dir)
        en_files = _file_names(en_dir)
        target_files = sorted(cn_files | en_files)

        for filename in target_files:
            if filename not in cn_files:
                if not en_dir:
                    report["missing_source_warnings"].append(
                        {"doc_id": doc_id, "side": "cn", "filename": filename}
                    )
                    continue
                source = en_dir / filename
                target = pair.cn_root / doc_id / filename
                if source.exists() and not target.exists():
                    action = _copy_missing_file(source, target, apply=apply)
                    action.update(
                        {
                            "kb": pair.name,
                            "doc_id": doc_id,
                            "filename": filename,
                            "direction": "en_to_cn",
                        }
                    )
                    report["created_files"].append(action)

            if filename not in en_files:
                if not cn_dir:
                    report["missing_source_warnings"].append(
                        {"doc_id": doc_id, "side": "en", "filename": filename}
                    )
                    continue
                source = cn_dir / filename
                target = pair.en_root / doc_id / filename
                if source.exists() and not target.exists():
                    action = _copy_missing_file(source, target, apply=apply)
                    action.update(
                        {
                            "kb": pair.name,
                            "doc_id": doc_id,
                            "filename": filename,
                            "direction": "cn_to_en",
                        }
                    )
                    report["created_files"].append(action)

    after_cn = _doc_dirs(pair.cn_root)
    after_en = _doc_dirs(pair.en_root)
    file_diffs: dict[str, Any] = {}
    for doc_id in sorted(set(after_cn) | set(after_en)):
        cn_files = _file_names(after_cn.get(doc_id))
        en_files = _file_names(after_en.get(doc_id))
        if cn_files != en_files:
            file_diffs[doc_id] = {
                "cn_only_files": sorted(cn_files - en_files),
                "en_only_files": sorted(en_files - cn_files),
            }

    report["after"] = {
        "cn_document_count": len(after_cn),
        "en_document_count": len(after_en),
        "unique_document_count": len(set(after_cn) | set(after_en)),
        "overlap_count": len(set(after_cn) & set(after_en)),
        "remaining_file_diff_count": len(file_diffs),
        "remaining_file_diffs": file_diffs,
    }
    return report


def _write_reports(cn_root: Path, en_root: Path, report: dict[str, Any]) -> None:
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    for project_root in (cn_root, en_root):
        out_dir = project_root / "evaluation" / "bilingual_kb_alignment"
        out_dir.mkdir(parents=True, exist_ok=True)
        json_path = out_dir / f"alignment_report_{stamp}.json"
        md_path = out_dir / f"alignment_report_{stamp}.md"
        json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        md_path.write_text(_markdown_report(report), encoding="utf-8")


def _markdown_report(report: dict[str, Any]) -> str:
    lines = [
        "# Bilingual KB Alignment Report",
        "",
        f"- Generated at: {report['generated_at']}",
        f"- Mode: {'apply' if report['apply'] else 'dry-run'}",
        f"- Chinese root: `{report['cn_project_root']}`",
        f"- English root: `{report['en_project_root']}`",
        "",
    ]
    for name, section in report["knowledge_bases"].items():
        before = section["before"]
        after = section["after"]
        created = section["created_files"]
        lines.extend(
            [
                f"## {name}",
                "",
                f"- Description: {section['description']}",
                f"- Before: CN {before['cn_document_count']} docs, EN {before['en_document_count']} docs, unique {before['unique_document_count']}, overlap {before['overlap_count']}",
                f"- After: CN {after['cn_document_count']} docs, EN {after['en_document_count']} docs, unique {after['unique_document_count']}, overlap {after['overlap_count']}",
                f"- Created files: {len(created)}",
                f"- Remaining document-level file diffs: {after['remaining_file_diff_count']}",
                "",
            ]
        )
        by_direction: dict[str, int] = {}
        for item in created:
            by_direction[item["direction"]] = by_direction.get(item["direction"], 0) + 1
        if by_direction:
            lines.append("| Direction | Files |")
            lines.append("|---|---:|")
            for direction, count in sorted(by_direction.items()):
                lines.append(f"| `{direction}` | {count} |")
            lines.append("")
        if before["cn_only_ids"]:
            lines.append(f"- CN-only IDs before: {len(before['cn_only_ids'])}")
        if before["en_only_ids"]:
            lines.append(f"- EN-only IDs before: {len(before['en_only_ids'])}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def build_pairs(cn_root: Path, en_root: Path) -> list[KbPair]:
    return [
        KbPair(
            name="main",
            cn_root=cn_root / "dataset" / "interpretations",
            en_root=en_root / "english_literature_kb" / "interpretations",
            description="67 primary SSBR sample interpretations",
        ),
        KbPair(
            name="thesis",
            cn_root=cn_root / "Thesis",
            en_root=en_root / "Thesis",
            description="Chinese and English thesis knowledge bases",
        ),
        KbPair(
            name="extended",
            cn_root=cn_root / "Extended",
            en_root=en_root / "english_literature_kb_extended" / "interpretations",
            description="Extended literature knowledge bases",
        ),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Align bilingual SSBR knowledge-base file sets.")
    parser.add_argument("--cn-root", type=Path, default=DEFAULT_CN_ROOT)
    parser.add_argument("--en-root", type=Path, default=DEFAULT_EN_ROOT)
    parser.add_argument("--apply", action="store_true", help="Create missing files. Without this, only audit.")
    parser.add_argument("--write-report", action="store_true", help="Write JSON/Markdown reports to both projects.")
    args = parser.parse_args()

    cn_root = args.cn_root.resolve()
    en_root = args.en_root.resolve()
    if not cn_root.exists():
        raise SystemExit(f"Chinese project root does not exist: {cn_root}")
    if not en_root.exists():
        raise SystemExit(f"English project root does not exist: {en_root}")

    report: dict[str, Any] = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "apply": args.apply,
        "cn_project_root": str(cn_root),
        "en_project_root": str(en_root),
        "knowledge_bases": {},
    }
    for pair in build_pairs(cn_root, en_root):
        report["knowledge_bases"][pair.name] = _sync_pair(pair, apply=args.apply)

    if args.write_report or args.apply:
        _write_reports(cn_root, en_root, report)

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
