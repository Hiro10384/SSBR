"""Resumable generation and transactional publication of derived documents."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.build_canonical_indexes import refresh_batch_manifest
from scripts.build_derived_index import build_derived_index
from scripts.canonical_ingestion import _interprocess_write_lock
from scripts.canonical_library import FORMAL_LIBRARIES, resolve_active_batch_root
from scripts.derived_contract import (
    INTERPRETATION_TYPES,
    PIPELINE_VERSION,
    derived_filenames,
    parse_derived_document,
    validate_derived_bundle,
)
from scripts.derived_interpretations import (
    MANIFEST_NAME,
    SKILL_VERSION,
    _implementation_signature,
    _input_signature,
    generate_package_bundle,
)


DERIVED_FILENAMES = tuple(
    filename
    for domain in INTERPRETATION_TYPES
    for filename in derived_filenames(domain)
)
_REPORT_LOCK = threading.Lock()


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _atomic_bytes(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".",
        suffix=".tmp",
        dir=path.parent,
    )
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_name, path)
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def _atomic_json(path: Path, payload: dict[str, Any]) -> None:
    _atomic_bytes(
        path,
        (
            json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
            + "\n"
        ).encode("utf-8"),
    )


def accepted_packages(batch_root: str | Path) -> list[Path]:
    root = Path(batch_root).resolve()
    rows: list[Path] = []
    for library in FORMAL_LIBRARIES:
        library_root = root / library
        if not library_root.is_dir():
            raise FileNotFoundError(f"Canonical library is missing: {library_root}")
        for package in sorted(
            (path for path in library_root.iterdir() if path.is_dir()),
            key=lambda path: path.name,
        ):
            record_path = package / "record.json"
            if not record_path.is_file():
                continue
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if str(record.get("quality_status") or "") == "accepted":
                rows.append(package)
    return rows


def inventory_report(batch_root: str | Path) -> dict[str, Any]:
    packages = accepted_packages(batch_root)
    counts = {
        library: sum(path.parent.name == library for path in packages)
        for library in FORMAL_LIBRARIES
    }
    return {
        "batch_root": str(Path(batch_root).resolve()),
        "package_count": len(packages),
        "library_counts": counts,
        "visible_ids": [path.name for path in packages],
    }


def _valid_pages(record: dict[str, Any]) -> set[int]:
    page_count = int(
        dict(record.get("extraction") or {}).get("page_count")
        or dict(record.get("metadata") or {}).get("page_count")
        or 0
    )
    if page_count > 0:
        return set(range(1, page_count + 1))
    return set()


def validate_staged_output(package: Path, output: Path) -> dict[str, Any]:
    record = json.loads((package / "record.json").read_text(encoding="utf-8"))
    manifest = json.loads((output / MANIFEST_NAME).read_text(encoding="utf-8"))
    expected_implementation = _implementation_signature()
    if manifest.get("implementation_signature") != expected_implementation:
        raise ValueError(
            f"Staged bundle uses stale implementation: {output}"
        )
    expected_input = _input_signature(
        package / "record.json",
        package / "full_text.md",
        package / "source.pdf",
        use_model=str(manifest.get("mode") or "") == "model",
        model=str(manifest.get("model") or ""),
    )
    if manifest.get("input_signature") != expected_input:
        raise ValueError(f"Staged bundle input signature is stale: {output}")
    pages = _valid_pages(record)
    if not pages:
        full_text = (package / "full_text.md").read_text(encoding="utf-8")
        import re

        pages = {
            int(value)
            for value in re.findall(r"\bPDF_PAGE:(\d+)\b", full_text)
        }
    validation = validate_derived_bundle(
        output,
        visible_id=str(record["visible_id"]),
        internal_id=str(record["internal_id"]),
        valid_pages=pages,
        valid_evidence_hashes=manifest.get("evidence_hashes", []),
    )
    if not validation.ok or validation.file_count != 12:
        raise ValueError(f"Invalid staged derived bundle: {output}")
    return {
        "visible_id": str(record["visible_id"]),
        "library": str(record["library"]),
        "validation": asdict(validation),
        "availability": dict(manifest.get("availability") or {}),
        "input_signature": str(manifest.get("input_signature") or ""),
        "model": str(manifest.get("model") or ""),
    }


def generate_batch(
    batch_root: str | Path,
    staging_root: str | Path,
    *,
    use_model: bool = True,
    model: str = "",
    workers: int = 2,
    report_path: str | Path | None = None,
) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    staging = Path(staging_root).resolve()
    staging.mkdir(parents=True, exist_ok=True)
    packages = accepted_packages(root)
    report_file = (
        Path(report_path)
        if report_path is not None
        else staging / "batch_report.json"
    )
    state: dict[str, Any] = {
        "schema_version": 1,
        "batch_root": str(root),
        "staging_root": str(staging),
        "started_at": datetime.now(timezone.utc).isoformat(),
        "use_model": bool(use_model),
        "model": model,
        "package_count": len(packages),
        "packages": {},
    }

    def save() -> None:
        with _REPORT_LOCK:
            state["updated_at"] = datetime.now(timezone.utc).isoformat()
            _atomic_json(report_file, state)

    def run(package: Path) -> tuple[str, dict[str, Any]]:
        relative = package.relative_to(root)
        output = staging / relative
        try:
            result = generate_package_bundle(
                package,
                output_dir=output,
                use_model=use_model,
                model=model,
            )
            validation = validate_staged_output(package, output)
            return package.name, {
                "status": "passed",
                "relative_path": relative.as_posix(),
                "output_dir": str(output),
                "result": asdict(result),
                **validation,
            }
        except Exception as exc:
            return package.name, {
                "status": "failed",
                "relative_path": relative.as_posix(),
                "output_dir": str(output),
                "error_type": type(exc).__name__,
                "error": str(exc),
            }

    save()
    with ThreadPoolExecutor(max_workers=max(1, int(workers))) as executor:
        future_to_package = {
            executor.submit(run, package): package for package in packages
        }
        for future in as_completed(future_to_package):
            visible_id, row = future.result()
            state["packages"][visible_id] = row
            save()
    passed = sum(
        row.get("status") == "passed"
        for row in state["packages"].values()
    )
    state["passed"] = passed
    state["failed"] = len(packages) - passed
    state["completed_at"] = datetime.now(timezone.utc).isoformat()
    save()
    return state


def audit_staging(
    batch_root: str | Path,
    staging_root: str | Path,
    *,
    expected_count: int | None = None,
    visible_ids: Iterable[str] | None = None,
) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    staging = Path(staging_root).resolve()
    requested = {str(value) for value in (visible_ids or []) if str(value)}
    packages = [
        package
        for package in accepted_packages(root)
        if not requested or package.name in requested
    ]
    if requested:
        missing = sorted(requested - {package.name for package in packages})
        if missing:
            raise ValueError(f"Unknown accepted package ID(s): {missing}")
    if expected_count is not None and len(packages) != int(expected_count):
        raise ValueError(
            f"Accepted package count {len(packages)} != {int(expected_count)}"
        )
    rows: list[dict[str, Any]] = []
    for package in packages:
        output = staging / package.relative_to(root)
        rows.append(validate_staged_output(package, output))
    file_count = sum(
        int(row["validation"]["file_count"]) for row in rows
    )
    expected_files = len(packages) * 12
    if file_count != expected_files:
        raise ValueError(
            f"Derived file count {file_count} != {expected_files}"
        )
    return {
        "ok": True,
        "package_count": len(packages),
        "file_count": file_count,
        "expected_file_count": expected_files,
        "rows": rows,
    }


def _derived_assets(
    output: Path,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    assets: list[dict[str, Any]] = []
    availability: dict[str, str] = {}
    file_hashes: dict[str, str] = {}
    for filename in DERIVED_FILENAMES:
        path = output / filename
        content = path.read_bytes()
        parsed = parse_derived_document(content.decode("utf-8"))
        domain = str(parsed.metadata["interpretation_type"])
        locale = str(parsed.metadata["locale"])
        availability[domain] = str(parsed.metadata["availability"])
        digest = _sha256_bytes(content)
        file_hashes[filename] = digest
        assets.append(
            {
                "asset_type": "text",
                "relative_path": filename,
                "source_sha256": digest,
                "page_number": None,
                "caption": (
                    f"Canonical derived {domain} interpretation ({filename})"
                ),
                "quality_status": "accepted",
                "metadata": {
                    "locale": locale,
                    "interpretation_type": domain,
                    "availability": parsed.metadata["availability"],
                    "pipeline_version": parsed.metadata["pipeline_version"],
                    "skill_name": parsed.metadata["skill_name"],
                    "skill_version": parsed.metadata["skill_version"],
                    "size_bytes": len(content),
                },
            }
        )
    return assets, {
        "availability": availability,
        "file_hashes": file_hashes,
    }


def _record_with_derived_assets(
    package: Path,
    output: Path,
) -> tuple[bytes, dict[str, bytes]]:
    record_path = package / "record.json"
    record = json.loads(record_path.read_text(encoding="utf-8"))
    new_assets, derived = _derived_assets(output)
    existing_assets = [
        asset
        for asset in list(record.get("assets") or [])
        if str(asset.get("relative_path") or "") not in DERIVED_FILENAMES
    ]
    manifest = json.loads((output / MANIFEST_NAME).read_text(encoding="utf-8"))
    record["assets"] = [*existing_assets, *new_assets]
    record["derived_interpretations"] = {
        "schema_version": 1,
        "pipeline_version": PIPELINE_VERSION,
        "skill_version": SKILL_VERSION,
        "input_signature": str(manifest.get("input_signature") or ""),
        "implementation_signature": str(
            manifest.get("implementation_signature") or ""
        ),
        "model": str(manifest.get("model") or ""),
        "availability": derived["availability"],
        "file_hashes": derived["file_hashes"],
        "generated_at": str(manifest.get("generated_at") or ""),
    }
    record_bytes = (
        json.dumps(record, ensure_ascii=False, indent=2) + "\n"
    ).encode("utf-8")
    files = {
        filename: (output / filename).read_bytes()
        for filename in DERIVED_FILENAMES
    }
    return record_bytes, files


def publish_staged_batch(
    batch_root: str | Path,
    staging_root: str | Path,
    *,
    expected_count: int | None = None,
    visible_ids: Iterable[str] | None = None,
) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    staging = Path(staging_root).resolve()
    audit = audit_staging(
        root,
        staging,
        expected_count=expected_count,
        visible_ids=visible_ids,
    )
    requested = {str(value) for value in (visible_ids or []) if str(value)}
    packages = [
        package
        for package in accepted_packages(root)
        if not requested or package.name in requested
    ]
    prepared: list[tuple[Path, bytes, dict[str, bytes]]] = []
    for package in packages:
        output = staging / package.relative_to(root)
        record_bytes, files = _record_with_derived_assets(package, output)
        prepared.append((package, record_bytes, files))

    backup_root = staging / (
        ".publish-backup-"
        + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    )
    backup_root.mkdir(parents=True)
    installed: list[tuple[Path, Path | None]] = []
    try:
        with _interprocess_write_lock():
            for package, record_bytes, files in prepared:
                relative = package.relative_to(root)
                package_backup = backup_root / relative
                package_backup.mkdir(parents=True, exist_ok=True)
                for filename, content in files.items():
                    destination = package / filename
                    backup = (
                        package_backup / filename if destination.exists() else None
                    )
                    if backup is not None:
                        shutil.copy2(destination, backup)
                    _atomic_bytes(destination, content)
                    installed.append((destination, backup))
                record_path = package / "record.json"
                record_backup = package_backup / "record.json"
                shutil.copy2(record_path, record_backup)
                _atomic_bytes(record_path, record_bytes)
                installed.append((record_path, record_backup))
            refresh_batch_manifest(root)
    except Exception:
        for destination, backup in reversed(installed):
            if backup is None:
                destination.unlink(missing_ok=True)
            elif backup.is_file():
                _atomic_bytes(destination, backup.read_bytes())
        try:
            refresh_batch_manifest(root)
        except Exception:
            pass
        raise
    shutil.rmtree(backup_root, ignore_errors=True)
    return {
        **audit,
        "published": True,
        "published_at": datetime.now(timezone.utc).isoformat(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--batch-root",
        default="",
        help="Canonical batch root; defaults to active batch",
    )
    parser.add_argument("--staging-root", required=True)
    parser.add_argument(
        "--action",
        choices=("inventory", "generate", "audit", "publish", "index"),
        required=True,
    )
    parser.add_argument("--model", default="")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--extractive", action="store_true")
    parser.add_argument("--expected-count", type=int)
    parser.add_argument("--visible-id", action="append", default=[])
    args = parser.parse_args()
    root = (
        Path(args.batch_root)
        if args.batch_root
        else resolve_active_batch_root(require_exists=True)
    )
    if args.action == "inventory":
        report = inventory_report(root)
    elif args.action == "generate":
        report = generate_batch(
            root,
            args.staging_root,
            use_model=not args.extractive,
            model=args.model,
            workers=args.workers,
        )
    elif args.action == "audit":
        report = audit_staging(
            root,
            args.staging_root,
            expected_count=args.expected_count,
            visible_ids=args.visible_id,
        )
    elif args.action == "publish":
        report = publish_staged_batch(
            root,
            args.staging_root,
            expected_count=args.expected_count,
            visible_ids=args.visible_id,
        )
    else:
        report = build_derived_index(root)
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
