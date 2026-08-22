"""Audit bilingual Markdown parity beyond filename-level alignment."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_TRACEABILITY_FILENAMES = {"evidence.md", "extracted_text.md"}


@dataclass
class FileQuality:
    path: str
    bytes: int
    chars: int
    lines: int
    headings: int
    tables: int
    bullets: int
    numeric_tokens: int
    chinese_chars: int
    latin_words: int
    chinese_ratio: float
    latin_ratio: float
    content_hash: str
    localized_summary: bool
    raw_traceability_note: bool
    yaml_valid: bool
    yaml_error: str


@dataclass
class PairIssue:
    kb: str
    doc_id: str
    filename: str
    severity: str
    issue: str
    cn_path: str
    en_path: str
    details: dict


def _find_english_root(cn_root: Path) -> Path:
    candidates = [
        path
        for path in cn_root.parent.iterdir()
        if path.is_dir()
        and path.resolve() != cn_root.resolve()
        and (path / "english_literature_kb").exists()
        and (path / "demo" / "app.py").exists()
    ]
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one English SSBR project next to {cn_root}, found {candidates}")
    return candidates[0]


def _document_dirs(root: Path) -> dict[str, Path]:
    return {
        path.name: path
        for path in root.iterdir()
        if path.is_dir() and any(child.suffix.lower() == ".md" for child in path.iterdir() if child.is_file())
    }


def _md_files(root: Path) -> dict[str, set[str]]:
    return {
        doc_id: {child.name for child in doc_dir.iterdir() if child.is_file() and child.suffix.lower() == ".md"}
        for doc_id, doc_dir in _document_dirs(root).items()
    }


def _quality(path: Path) -> FileQuality:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    chinese_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin_words = len(re.findall(r"\b[A-Za-z][A-Za-z0-9+\-/]{1,}\b", text))
    visible_chars = max(1, len(re.sub(r"\s+", "", text)))
    yaml_valid = True
    yaml_error = ""
    front_match = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, flags=re.DOTALL)
    if front_match:
        try:
            loaded = yaml.safe_load(front_match.group(1)) or {}
            if not isinstance(loaded, dict):
                yaml_valid = False
                yaml_error = "front matter is not a mapping"
        except Exception as exc:  # noqa: BLE001 - keep audit robust across malformed source files.
            yaml_valid = False
            yaml_error = str(exc).splitlines()[0]
    return FileQuality(
        path=str(path),
        bytes=path.stat().st_size,
        chars=len(text),
        lines=len(text.splitlines()),
        headings=len(re.findall(r"^#{1,6}\s+", text, flags=re.MULTILINE)),
        tables=sum(1 for line in text.splitlines() if line.strip().startswith("|")),
        bullets=sum(1 for line in text.splitlines() if re.match(r"^\s*(?:[-*+]|\d+[.)])\s+", line)),
        numeric_tokens=len(re.findall(r"(?<![A-Za-z0-9])-?\d+(?:\.\d+)?\s*(?:MPa|%|phr|wt%|mol%|K|°C|℃|degC)?", text, flags=re.IGNORECASE)),
        chinese_chars=chinese_chars,
        latin_words=latin_words,
        chinese_ratio=round(chinese_chars / visible_chars, 4),
        latin_ratio=round(sum(len(word) for word in re.findall(r"[A-Za-z]+", text)) / visible_chars, 4),
        content_hash=hashlib.sha256(re.sub(r"\s+", " ", text).strip().encode("utf-8")).hexdigest(),
        localized_summary="中文结构化知识摘要" in text and "完整页级证据" in text,
        raw_traceability_note="Bilingual knowledge-base note" in text[:800] or "双语知识库说明" in text[:800],
        yaml_valid=yaml_valid,
        yaml_error=yaml_error,
    )


def _rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(PROJECT_ROOT.resolve()))
    except ValueError:
        return str(path)


def _issue(
    issues: list[PairIssue],
    *,
    kb: str,
    doc_id: str,
    filename: str,
    severity: str,
    issue: str,
    cn_path: Path,
    en_path: Path,
    details: dict,
) -> None:
    issues.append(
        PairIssue(
            kb=kb,
            doc_id=doc_id,
            filename=filename,
            severity=severity,
            issue=issue,
            cn_path=str(cn_path),
            en_path=str(en_path),
            details=details,
        )
    )


def audit_pair(kb: str, cn_root: Path, en_root: Path) -> tuple[dict, list[PairIssue]]:
    cn_docs = _md_files(cn_root)
    en_docs = _md_files(en_root)
    all_ids = sorted(set(cn_docs) | set(en_docs))
    issues: list[PairIssue] = []
    checked_pairs = 0
    exact_duplicates = 0
    filename_diffs: dict[str, dict[str, list[str]]] = {}
    quality_by_pair: list[dict] = []

    for doc_id in all_ids:
        cn_files = cn_docs.get(doc_id, set())
        en_files = en_docs.get(doc_id, set())
        missing_cn = sorted(en_files - cn_files)
        missing_en = sorted(cn_files - en_files)
        if missing_cn or missing_en:
            filename_diffs[doc_id] = {"missing_cn": missing_cn, "missing_en": missing_en}
        for filename in sorted(cn_files & en_files):
            cn_path = cn_root / doc_id / filename
            en_path = en_root / doc_id / filename
            cn_q = _quality(cn_path)
            en_q = _quality(en_path)
            cn_is_structured_extended_summary = kb == "extended" and filename == "summary.md" and cn_q.localized_summary
            cn_is_raw_traceability = filename in RAW_TRACEABILITY_FILENAMES and cn_q.raw_traceability_note
            en_is_raw_traceability = filename in RAW_TRACEABILITY_FILENAMES and en_q.raw_traceability_note
            pair_is_raw_traceability = cn_is_raw_traceability or en_is_raw_traceability
            checked_pairs += 1
            if cn_q.content_hash == en_q.content_hash:
                exact_duplicates += 1
                if not pair_is_raw_traceability:
                    _issue(
                        issues,
                        kb=kb,
                        doc_id=doc_id,
                        filename=filename,
                        severity="high",
                        issue="exact_duplicate_content",
                        cn_path=cn_path,
                        en_path=en_path,
                        details={"hash": cn_q.content_hash, "chars": cn_q.chars},
                    )
            if not cn_q.yaml_valid:
                _issue(
                    issues,
                    kb=kb,
                    doc_id=doc_id,
                    filename=filename,
                    severity="high",
                    issue="cn_invalid_yaml_front_matter",
                    cn_path=cn_path,
                    en_path=en_path,
                    details={"error": cn_q.yaml_error},
                )
            if not en_q.yaml_valid:
                _issue(
                    issues,
                    kb=kb,
                    doc_id=doc_id,
                    filename=filename,
                    severity="high",
                    issue="en_invalid_yaml_front_matter",
                    cn_path=cn_path,
                    en_path=en_path,
                    details={"error": en_q.yaml_error},
                )
            if cn_q.chars < 80 or en_q.chars < 80:
                _issue(
                    issues,
                    kb=kb,
                    doc_id=doc_id,
                    filename=filename,
                    severity="high",
                    issue="too_short",
                    cn_path=cn_path,
                    en_path=en_path,
                    details={"cn_chars": cn_q.chars, "en_chars": en_q.chars},
                )
            if (
                cn_q.chinese_ratio < 0.08
                and en_q.chinese_ratio < 0.08
                and cn_q.chars > 200
                and not cn_is_raw_traceability
            ):
                _issue(
                    issues,
                    kb=kb,
                    doc_id=doc_id,
                    filename=filename,
                    severity="medium",
                    issue="cn_side_not_chinese",
                    cn_path=cn_path,
                    en_path=en_path,
                    details={"cn_chinese_ratio": cn_q.chinese_ratio, "cn_latin_ratio": cn_q.latin_ratio},
                )
            if en_q.chinese_ratio > 0.18 and en_q.chars > 200 and not en_is_raw_traceability:
                _issue(
                    issues,
                    kb=kb,
                    doc_id=doc_id,
                    filename=filename,
                    severity="medium",
                    issue="en_side_contains_too_much_chinese",
                    cn_path=cn_path,
                    en_path=en_path,
                    details={"en_chinese_ratio": en_q.chinese_ratio, "en_latin_ratio": en_q.latin_ratio},
                )
            length_ratio = max(cn_q.chars, en_q.chars) / max(1, min(cn_q.chars, en_q.chars))
            if (
                length_ratio > 3.5
                and min(cn_q.chars, en_q.chars) > 100
                and not cn_is_structured_extended_summary
                and not pair_is_raw_traceability
            ):
                _issue(
                    issues,
                    kb=kb,
                    doc_id=doc_id,
                    filename=filename,
                    severity="medium",
                    issue="large_length_gap",
                    cn_path=cn_path,
                    en_path=en_path,
                    details={"cn_chars": cn_q.chars, "en_chars": en_q.chars, "length_ratio": round(length_ratio, 2)},
                )
            heading_gap = abs(cn_q.headings - en_q.headings)
            if (
                heading_gap >= 5
                and max(cn_q.headings, en_q.headings) >= 5
                and not cn_is_structured_extended_summary
                and not pair_is_raw_traceability
            ):
                _issue(
                    issues,
                    kb=kb,
                    doc_id=doc_id,
                    filename=filename,
                    severity="low",
                    issue="heading_structure_gap",
                    cn_path=cn_path,
                    en_path=en_path,
                    details={"cn_headings": cn_q.headings, "en_headings": en_q.headings},
                )
            quality_by_pair.append(
                {
                    "kb": kb,
                    "doc_id": doc_id,
                    "filename": filename,
                    "cn": asdict(cn_q),
                    "en": asdict(en_q),
                }
            )

    summary = {
        "kb": kb,
        "cn_root": str(cn_root),
        "en_root": str(en_root),
        "cn_documents": len(cn_docs),
        "en_documents": len(en_docs),
        "unique_documents": len(all_ids),
        "overlap_documents": len(set(cn_docs) & set(en_docs)),
        "filename_diff_count": len(filename_diffs),
        "checked_md_pairs": checked_pairs,
        "exact_duplicate_pairs": exact_duplicates,
        "issue_count": len(issues),
        "filename_diffs": filename_diffs,
        "quality_pairs": quality_by_pair,
    }
    return summary, issues


def _write_markdown(path: Path, payload: dict, issues: list[PairIssue]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    counts = Counter(issue.issue for issue in issues)
    severity_counts = Counter(issue.severity for issue in issues)
    lines = [
        "# Bilingual Markdown Quality Audit",
        "",
        f"- Generated: {payload['generated_at']}",
        f"- CN project: `{payload['cn_project_root']}`",
        f"- EN project: `{payload['en_project_root']}`",
        "",
        "## Knowledge Base Summary",
        "",
        "| KB | CN docs | EN docs | Unique | Overlap | Filename diffs | Checked md pairs | Exact duplicates | Issues |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for item in payload["knowledge_bases"]:
        lines.append(
            "| {kb} | {cn_documents} | {en_documents} | {unique_documents} | {overlap_documents} | "
            "{filename_diff_count} | {checked_md_pairs} | {exact_duplicate_pairs} | {issue_count} |".format(**item)
        )
    lines.extend(
        [
            "",
            "## Issue Counts",
            "",
            f"- By severity: `{dict(severity_counts)}`",
            f"- By type: `{dict(counts)}`",
            "",
            "## High And Medium Issues",
            "",
            "| Severity | KB | Doc | File | Issue | Details |",
            "|---|---|---|---|---|---|",
        ]
    )
    visible = [issue for issue in issues if issue.severity in {"high", "medium"}]
    for issue in visible[:300]:
        lines.append(
            "| {severity} | {kb} | {doc_id} | {filename} | {issue} | `{details}` |".format(
                severity=issue.severity,
                kb=issue.kb,
                doc_id=issue.doc_id,
                filename=issue.filename,
                issue=issue.issue,
                details=json.dumps(issue.details, ensure_ascii=False),
            )
        )
    if len(visible) > 300:
        lines.append(f"| ... | ... | ... | ... | ... | {len(visible) - 300} additional high/medium issues omitted; see JSON. |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit bilingual Markdown content quality.")
    parser.add_argument("--cn-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--en-root", type=Path)
    parser.add_argument("--out-dir", type=Path, default=PROJECT_ROOT / "evaluation" / "bilingual_kb_alignment")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    cn_root = args.cn_root.resolve()
    en_root = (args.en_root or _find_english_root(cn_root)).resolve()
    pairs = [
        ("main", cn_root / "dataset" / "interpretations", en_root / "english_literature_kb" / "interpretations"),
        ("thesis", cn_root / "Thesis", en_root / "Thesis"),
        ("extended", cn_root / "Extended", en_root / "english_literature_kb_extended" / "interpretations"),
    ]
    summaries = []
    all_issues: list[PairIssue] = []
    for kb, cn_path, en_path in pairs:
        summary, issues = audit_pair(kb, cn_path, en_path)
        summaries.append(summary)
        all_issues.extend(issues)

    generated = datetime.now().isoformat(timespec="seconds")
    payload = {
        "generated_at": generated,
        "cn_project_root": str(cn_root),
        "en_project_root": str(en_root),
        "knowledge_bases": summaries,
        "issues": [asdict(issue) for issue in all_issues],
    }
    args.out_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.out_dir / "md_quality_audit_latest.json"
    md_path = args.out_dir / "md_quality_audit_latest.md"
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    _write_markdown(md_path, payload, all_issues)
    print(json.dumps({**{key: payload[key] for key in ("generated_at", "cn_project_root", "en_project_root")}, "issue_count": len(all_issues), "report": str(md_path)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
