#!/usr/bin/env python3
"""Prepare evidence, summarize, and validate every English thesis directory."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


def run(command: list[str]) -> tuple[int, str]:
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    return result.returncode, (result.stdout + "\n" + result.stderr).strip()


def process(
    thesis_dir: Path,
    prepare_script: Path,
    summarize_script: Path,
    validate_script: Path,
    overwrite: bool,
    model: str | None,
) -> dict:
    result = {"thesis_id": thesis_dir.name, "status": "failed", "steps": {}}
    code, output = run([sys.executable, str(prepare_script), str(thesis_dir)])
    result["steps"]["prepare"] = {"code": code, "output": output[-1000:]}
    if code:
        return result

    command = [sys.executable, str(summarize_script), str(thesis_dir)]
    if overwrite:
        command.append("--overwrite")
    if model:
        command.extend(["--model", model])
    code, output = run(command)
    result["steps"]["summarize"] = {"code": code, "output": output[-2000:]}
    if code:
        return result

    code, output = run([sys.executable, str(validate_script), str(thesis_dir / "summary.md")])
    result["steps"]["validate"] = {"code": code, "output": output[-2000:]}
    result["status"] = "passed" if code == 0 else "validation_failed"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("Thesis"))
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--model", default=os.environ.get("THESIS_LLM_MODEL") or os.environ.get("OPENAI_MODEL"))
    parser.add_argument(
        "--ids",
        nargs="*",
        help="Only process the listed THESIS-* directories",
    )
    args = parser.parse_args()

    root = args.root.resolve()
    scripts = Path(__file__).parent
    thesis_dirs = sorted(
        path for path in root.glob("THESIS-*") if (path / "source.json").is_file()
    )
    if args.ids:
        requested = set(args.ids)
        thesis_dirs = [path for path in thesis_dirs if path.name in requested]
        missing = requested - {path.name for path in thesis_dirs}
        if missing:
            parser.error(f"unknown thesis ids: {sorted(missing)}")
    results = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        futures = {
            executor.submit(
                process,
                thesis_dir,
                scripts / "prepare_evidence.py",
                scripts / "summarize_thesis.py",
                scripts / "validate_summary.py",
                args.overwrite,
                args.model,
            ): thesis_dir
            for thesis_dir in thesis_dirs
        }
        completed = 0
        for future in as_completed(futures):
            completed += 1
            result = future.result()
            results.append(result)
            print(f"[{completed}/{len(thesis_dirs)}] {result['thesis_id']}: {result['status']}")

    report = {
        "root": str(root),
        "total": len(thesis_dirs),
        "passed": sum(item["status"] == "passed" for item in results),
        "failed": sum(item["status"] != "passed" for item in results),
        "results": sorted(results, key=lambda item: item["thesis_id"]),
    }
    report_path = root / "batch_report.json"
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "total": report["total"],
        "passed": report["passed"],
        "failed": report["failed"],
        "report": str(report_path),
    }, ensure_ascii=False))
    return 1 if report["failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
