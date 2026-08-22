"""Build the lower-priority extended English journal KB from PDF manifests.

The output intentionally lives outside the primary direct-English journal KB.
It reuses the existing direct-English rendering helpers so generated records
keep the same interpretation-file shape, while the vector runtime can weight
this corpus lower than the primary literature corpus.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence


if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


SCRIPTS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

from build_direct_english_literature_kb import (  # noqa: E402
    PdfMatch,
    call_llm,
    compact_source_text,
    existing_complete,
    extract_pdf_text,
    make_client,
    now_iso,
    verify_output,
    write_sample,
)


DEFAULT_SOURCE_ROOT = PROJECT_ROOT.parent / "SSBR_Journal_Articles_Extended"
DEFAULT_OUTPUT_ROOT = PROJECT_ROOT / "english_literature_kb_extended"
REQUIRED_FILES = ("mechanical.md", "dsc.md", "nmr.md", "tem.md", "summary.md")


def load_dotenv() -> None:
    env_path = PROJECT_ROOT / ".env"
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def read_manifest(path: Path) -> List[Dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, list):
        raise ValueError(f"manifest must be a list: {path}")
    return [item for item in data if isinstance(item, dict)]


def safe_key(text: str) -> str:
    key = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")
    return key or hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def find_pdf(pdf_dir: Path, item: Dict[str, Any]) -> Optional[Path]:
    filename = str(item.get("filename") or "").strip()
    number = int(item.get("number") or 0)
    candidates = [
        pdf_dir / f"{number:02d}_{filename}",
        pdf_dir / filename,
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    matches = sorted(pdf_dir.glob(f"*_{filename}"))
    return matches[0] if matches else None


def valid_pdf(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            return path.stat().st_size > 10_000 and handle.read(4) == b"%PDF"
    except OSError:
        return False


def copy_source_pdf(source_pdf: Path, output_root: Path) -> Path:
    target_dir = output_root / "source_pdfs" / "journal_articles"
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / source_pdf.name
    if not target.exists() or source_pdf.stat().st_size != target.stat().st_size:
        shutil.copy2(source_pdf, target)
    return target


SYSTEM_PROMPT = """You are an English SSBR literature curation agent.

Rules:
1. Use only the supplied PDF text and manifest metadata.
2. This is an extended, lower-priority journal corpus: summarize paper-level knowledge carefully, without overstating relevance.
3. Never invent values, units, reagents, sample labels, figures, tables, DOI, or conclusions.
4. Preserve reported numeric values and units exactly.
5. If data is absent, write "not reported".
6. Cite a PDF page marker, figure, table, section, or caption for every factual claim.
7. Return valid JSON only.
"""


def build_prompt(sample_id: str, item: Dict[str, Any], source_pdf: Path, source_text: str) -> str:
    title = str(item.get("title") or "not reported")
    urls = item.get("urls") if isinstance(item.get("urls"), list) else []
    return f"""Create one extended-English-journal knowledge-base record.

Record ID: {sample_id}
Manifest title: {title}
Manifest filename: {item.get("filename", "not reported")}
Manifest URLs: {json.dumps(urls, ensure_ascii=False)}
Copied PDF path: {source_pdf.relative_to(PROJECT_ROOT)}

The record should be paper-level unless the PDF clearly focuses on one specific material.
Keep status "partial" when the paper is useful but not tightly SSBR-functionalization-specific.
Use "rejected" only when the PDF has no SSBR, SBR, silica-filled rubber, tire-tread, diene-rubber,
or structure-property knowledge useful to the SSBR project.

Return exactly this JSON shape:
{{
  "paper": {{
    "title": "...",
    "authors": "...",
    "journal": "...",
    "year": "...",
    "doi": "... or not reported",
    "ssbr_relevant": true,
    "extended_relevance": "high|medium|low",
    "target_application": "...",
    "modification_type": "in_chain|chain_end|filler_modification|copolymerization|blend|processing|review|simulation|none|not_reported",
    "si_available": false
  }},
  "samples": [
    {{
      "sample_id": "{sample_id}",
      "status": "complete|partial|rejected",
      "sample_label_in_paper": "paper-level extended record or exact sample label",
      "polymer_type": "...",
      "base_polymer": {{"styrene_content": "...", "vinyl_content": "...", "mn_mw_pdi": "...", "commercial_grade": "...", "source": "..."}},
      "functionalization": {{"is_functionalized": true, "type": "in_chain|chain_end|filler_modification|copolymerization|blend|processing|none|not_reported", "reagent": "...", "reaction_group": "...", "functional_group": "...", "degree": "...", "method": "...", "source": "..."}},
      "filler_system": "...",
      "application": "...",
      "mechanical": {{"evidence_level": "L1|L2|L3|not_reported", "properties": [{{"name": "...", "value": "...", "unit": "...", "condition": "...", "source": "..."}}], "interpretation": "...", "limitations": ["..."]}},
      "dsc": {{"evidence_level": "L1|L2|L3|not_reported", "tg": {{"value": "...", "unit": "...", "condition": "...", "source": "..."}}, "other_transitions": "...", "interpretation": "...", "limitations": ["..."]}},
      "nmr": {{"evidence_level": "L1|L2|L3|not_reported", "methods": ["..."], "characteristic_evidence": [{{"method": "...", "signal_or_peak": "...", "assignment": "...", "source": "..."}}], "interpretation": "...", "limitations": ["..."]}},
      "tem": {{"evidence_level": "L1|L2|L3|not_reported", "methods": ["..."], "morphology_observations": [{{"observation": "...", "source": "..."}}], "dispersion_quality": "...", "limitations": ["..."]}},
      "dma": {{"evidence_level": "L1|L2|L3|not_reported", "tan_delta_0c": {{"value": "...", "source": "..."}}, "tan_delta_60c": {{"value": "...", "source": "..."}}, "storage_loss_modulus": "...", "interpretation": "..."}},
      "payne": {{"evidence_level": "L1|L2|L3|not_reported", "delta_g_prime": {{"value": "...", "unit": "...", "source": "..."}}, "filler_network_interpretation": "..."}},
      "stress_strain": {{"evidence_level": "L1|L2|L3|not_reported", "curve_source": "...", "curve_behavior": "...", "interpretation": "..."}},
      "summary": {{"one_sentence": "...", "core_performance_features": [{{"feature": "...", "evidence": "...", "source": "..."}}], "application_relevance": "...", "limitations": ["..."], "keywords": ["SSBR", "extended literature"]}},
      "source_traceability": ["..."]
    }}
  ]
}}

PDF text:
{source_text}
"""


def load_jsonl_by_sample(path: Path) -> Dict[str, Dict[str, Any]]:
    records: Dict[str, Dict[str, Any]] = {}
    if not path.exists():
        return records
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        if not raw.strip():
            continue
        try:
            record = json.loads(raw)
        except json.JSONDecodeError:
            continue
        sample_id = str(record.get("sample_id") or "").strip()
        if sample_id:
            records[sample_id] = record
    return records


def write_jsonl(path: Path, records: Dict[str, Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ordered = sorted(records.values(), key=lambda item: str(item.get("sample_id") or ""))
    path.write_text(
        "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in ordered),
        encoding="utf-8",
    )


def manifest_record(
    sample: Dict[str, Any],
    paper: Dict[str, Any],
    source_item: Dict[str, Any],
    pdf_path: Path,
    files: Sequence[str],
    output_root: Path,
) -> Dict[str, Any]:
    sample_id = str(sample.get("sample_id") or "")
    doi = paper.get("doi") or "not reported"
    return {
        "sample_id": sample_id,
        "knowledge_base": "journal_extended",
        "source_type": "english_literature_pdf_extended",
        "pdf_path": str(pdf_path.relative_to(PROJECT_ROOT)),
        "paper_title": paper.get("title") or source_item.get("title") or "not reported",
        "doi": doi,
        "year": paper.get("year") or "",
        "extended_relevance": paper.get("extended_relevance") or "medium",
        "sample_label_in_paper": sample.get("sample_label_in_paper", "paper-level extended record"),
        "target_dir": str((output_root / "interpretations" / sample_id).relative_to(PROJECT_ROOT)),
        "files_created": list(files),
        "created_at": now_iso(),
        "status": sample.get("status", "partial"),
        "match_method": "extended_manifest_filename",
        "match_score": 1.0,
        "manifest_number": source_item.get("number"),
        "manifest_filename": source_item.get("filename"),
        "manifest_urls": source_item.get("urls") if isinstance(source_item.get("urls"), list) else [],
        "notes": "; ".join((sample.get("summary", {}) or {}).get("limitations", []) or []),
    }


def main() -> int:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Build the extended English journal KB from PDFs.")
    parser.add_argument("--source-root", type=Path, default=DEFAULT_SOURCE_ROOT)
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--pdf-dir", type=Path, default=None)
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT_ROOT)
    parser.add_argument("--start-id", type=int, default=201)
    parser.add_argument("--max-pdf-chars", type=int, default=70000)
    parser.add_argument("--model", default=os.environ.get("EXTENDED_KB_MODEL") or os.environ.get("OPENAI_MODEL", "deepseek-v4-flash-0731"))
    parser.add_argument("--max-tokens", type=int, default=7000)
    parser.add_argument("--temperature", type=float, default=0.1)
    parser.add_argument("--timeout", type=float, default=180.0)
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()

    source_root = args.source_root if args.source_root.is_absolute() else PROJECT_ROOT / args.source_root
    manifest_path = args.manifest or source_root / "manifest.json"
    pdf_dir = args.pdf_dir or source_root / "SSBR_20_Journal_Articles_PDFs" / "Journal_Articles"
    output_root = args.output_root if args.output_root.is_absolute() else PROJECT_ROOT / args.output_root
    manifest_items = read_manifest(manifest_path)
    if args.limit:
        manifest_items = manifest_items[: args.limit]

    sample_ids = [f"SSBR-{args.start_id + int(item.get('number', index)) - 1:03d}" for index, item in enumerate(manifest_items, 1)]
    if args.verify_only:
        result = verify_output(output_root, sample_ids)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if not result["missing"] and not result["chinese_suspect"] else 1

    manifest_out = output_root / "manifest" / "extended_journal_manifest.jsonl"
    report_path = output_root / "reports" / "extended_journal_ingestion_report.json"
    source_text_dir = output_root / "source_text"
    raw_dir = output_root / "raw_llm_json"
    for path in (source_text_dir, raw_dir, report_path.parent):
        path.mkdir(parents=True, exist_ok=True)

    print("Extended English journal KB builder")
    print(f"Manifest: {manifest_path}")
    print(f"PDF dir: {pdf_dir}")
    print(f"Output root: {output_root}")
    print(f"Items: {len(manifest_items)}")
    print(f"Model: {args.model}")

    client = make_client(args.timeout)
    records = load_jsonl_by_sample(manifest_out)
    report: List[Dict[str, Any]] = []

    for index, item in enumerate(manifest_items, start=1):
        number = int(item.get("number") or index)
        sample_id = f"SSBR-{args.start_id + number - 1:03d}"
        source_pdf = find_pdf(pdf_dir, item)
        print(f"\n[{index}/{len(manifest_items)}] {sample_id}: {item.get('title', item.get('filename'))}")
        if not source_pdf or not source_pdf.exists():
            report.append({"sample_id": sample_id, "status": "missing_pdf", "filename": item.get("filename")})
            print("  SKIP: PDF missing")
            continue
        if not valid_pdf(source_pdf):
            report.append({"sample_id": sample_id, "status": "invalid_pdf", "pdf": str(source_pdf)})
            print("  SKIP: invalid PDF")
            continue
        if not args.force and existing_complete(output_root, sample_id) and sample_id in records:
            report.append({"sample_id": sample_id, "status": "already_complete", "pdf": str(source_pdf)})
            print("  SKIP: already complete")
            continue

        copied_pdf = copy_source_pdf(source_pdf, output_root)
        try:
            source_text = compact_source_text(extract_pdf_text(copied_pdf), [], args.max_pdf_chars)
            source_text_path = source_text_dir / f"{sample_id}_{safe_key(str(item.get('filename') or sample_id))}.txt"
            source_text_path.write_text(source_text, encoding="utf-8")
            prompt = build_prompt(sample_id, item, copied_pdf, source_text)
            result = call_llm(client, args.model, prompt, args.max_tokens, args.temperature, args.retries)
            paper = result.get("paper", {}) or {}
            samples = [sample for sample in result.get("samples", []) if isinstance(sample, dict)]
            sample = next((sample for sample in samples if sample.get("sample_id") == sample_id), None)
            if sample is None:
                sample = {
                    "sample_id": sample_id,
                    "status": "partial",
                    "sample_label_in_paper": "paper-level extended record",
                    "summary": {
                        "one_sentence": "not reported",
                        "limitations": ["The LLM response did not include the requested extended record ID."],
                        "keywords": ["SSBR", "extended literature"],
                    },
                    "source_traceability": ["not reported"],
                }
            files = write_sample(output_root, paper, sample)
            records[sample_id] = manifest_record(sample, paper, item, copied_pdf, files, output_root)
            raw_path = raw_dir / f"{sample_id}.json"
            raw_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
            report.append({"sample_id": sample_id, "status": "complete", "files": files, "pdf": str(copied_pdf)})
            print(f"  OK: wrote {len(files)} files")
        except Exception as exc:
            report.append({"sample_id": sample_id, "status": "error", "error": str(exc), "pdf": str(source_pdf)})
            print(f"  ERROR: {exc}")

        write_jsonl(manifest_out, records)
        report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    write_jsonl(manifest_out, records)
    verification = verify_output(output_root, sample_ids)
    final_report = {
        "processed_manifest_items": len(manifest_items),
        "manifest_records": len(records),
        "report": report,
        "verification": verification,
        "manifest": str(manifest_out),
    }
    report_path.write_text(json.dumps(final_report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\nVerification:")
    print(json.dumps(verification, ensure_ascii=False, indent=2))
    return 0 if not verification["missing"] and not verification["chinese_suspect"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
