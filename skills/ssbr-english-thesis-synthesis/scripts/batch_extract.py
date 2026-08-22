#!/usr/bin/env python3
"""Extract every unique thesis PDF and create a source manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", required=True, type=Path)
    parser.add_argument("--output-root", type=Path, default=Path("Thesis"))
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    input_dir = args.input_dir.expanduser().resolve()
    output_root = args.output_root.expanduser().resolve()
    extractor = Path(__file__).with_name("extract_thesis.py")
    pdfs = sorted(input_dir.glob("*.pdf"), key=lambda p: p.name)
    if not pdfs:
        parser.error(f"no PDF files found in {input_dir}")

    by_hash: dict[str, list[Path]] = defaultdict(list)
    for pdf in pdfs:
        by_hash[sha256_file(pdf)].append(pdf)

    records = []
    failures = []
    for index, (source_hash, paths) in enumerate(sorted(by_hash.items()), start=1):
        primary = paths[0]
        command = [
            sys.executable,
            str(extractor),
            "--pdf",
            str(primary),
            "--output-root",
            str(output_root),
        ]
        if args.overwrite:
            command.append("--overwrite")
        child_env = os.environ.copy()
        child_env["PYTHONUTF8"] = "1"
        child_env["PYTHONIOENCODING"] = "utf-8"
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=child_env,
        )
        if result.returncode != 0:
            failures.append({
                "source_pdf": str(primary),
                "sha256": source_hash,
                "error": result.stderr.strip() or result.stdout.strip(),
            })
            continue
        try:
            extraction = json.loads(result.stdout)
        except json.JSONDecodeError:
            failures.append({
                "source_pdf": str(primary),
                "sha256": source_hash,
                "error": f"invalid extractor output: {result.stdout[:500]}",
            })
            continue
        record = {
            "thesis_id": f"THESIS-{source_hash[:12].upper()}",
            "sha256": source_hash,
            "primary_file": primary.name,
            "primary_path": str(primary),
            "all_source_files": [path.name for path in paths],
            "all_source_paths": [str(path) for path in paths],
            "duplicate_file_count": len(paths) - 1,
            "extraction": extraction,
        }
        records.append(record)
        print(
            f"[{index}/{len(by_hash)}] {record['thesis_id']} "
            f"{primary.name} ({extraction.get('quality_status', 'unknown')})"
        )

    output_root.mkdir(parents=True, exist_ok=True)
    manifest = {
        "knowledge_base": "Thesis",
        "input_directory": str(input_dir),
        "generated_at": date.today().isoformat(),
        "source_file_count": len(pdfs),
        "unique_thesis_count": len(by_hash),
        "duplicate_file_count": len(pdfs) - len(by_hash),
        "records": records,
        "failures": failures,
    }
    (output_root / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "source_file_count": len(pdfs),
                "unique_thesis_count": len(by_hash),
                "extracted": len(records),
                "failures": len(failures),
                "manifest": str((output_root / "manifest.json").resolve()),
            },
            ensure_ascii=False,
        )
    )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
