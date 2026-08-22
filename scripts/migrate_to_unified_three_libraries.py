"""Build an immutable Journal/Thesis/Patent batch from the legacy split batch.

This command never mutates the source batch or the active pointer.  It copies
accepted packages into a new root, merges ``cn_thesis`` and ``en_thesis`` into
``thesis``, preserves old identifiers as aliases, and refreshes every changed
summary/record hash.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

import yaml


FORMAL_LIBRARIES = ("journal", "thesis", "patent")
LEGACY_THESIS_LIBRARIES = ("cn_thesis", "en_thesis")
FRONT_MATTER_RE = re.compile(
    r"\A---\s*\n(.*?)\n---(?:\s*\n|\Z)(.*)\Z",
    flags=re.DOTALL,
)
VISIBLE_ID_RE = re.compile(
    r"\A(?P<prefix>Journal|CN_Thesis|EN_Thesis)-(?P<sequence>\d+)\Z"
)


class UnifiedMigrationError(RuntimeError):
    """Raised when a source batch cannot be migrated without ambiguity."""


@dataclass(frozen=True)
class PackageMapping:
    old_library: str
    old_visible_id: str
    new_library: str
    new_visible_id: str
    internal_id: str
    language: str

    def to_dict(self) -> dict[str, str]:
        return {
            "old_library": self.old_library,
            "old_visible_id": self.old_visible_id,
            "new_library": self.new_library,
            "new_visible_id": self.new_visible_id,
            "internal_id": self.internal_id,
            "language": self.language,
        }


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def _json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise UnifiedMigrationError(f"Expected JSON object: {path}")
    return value


def _write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def _sequence(visible_id: str, expected_prefix: str) -> int:
    match = VISIBLE_ID_RE.fullmatch(str(visible_id or ""))
    if not match or match.group("prefix") != expected_prefix:
        raise UnifiedMigrationError(
            f"Unexpected {expected_prefix} identifier: {visible_id!r}"
        )
    return int(match.group("sequence"))


def _accepted_packages(root: Path, library: str) -> list[tuple[Path, dict[str, Any]]]:
    values: list[tuple[Path, dict[str, Any]]] = []
    for record_path in sorted((root / library).glob("*/record.json")):
        record = _json(record_path)
        if record.get("quality_status") == "accepted":
            values.append((record_path.parent, record))
    return values


def build_mapping(source_root: str | Path) -> list[PackageMapping]:
    """Return the deterministic old-to-new identity mapping."""

    root = Path(source_root).resolve()
    journal = _accepted_packages(root, "journal")
    chinese = _accepted_packages(root, "cn_thesis")
    english = _accepted_packages(root, "en_thesis")
    journal.sort(key=lambda item: _sequence(item[1]["visible_id"], "Journal"))
    chinese.sort(key=lambda item: _sequence(item[1]["visible_id"], "CN_Thesis"))
    english.sort(key=lambda item: _sequence(item[1]["visible_id"], "EN_Thesis"))

    cn_sequences = [
        _sequence(record["visible_id"], "CN_Thesis") for _path, record in chinese
    ]
    en_sequences = [
        _sequence(record["visible_id"], "EN_Thesis") for _path, record in english
    ]
    if cn_sequences != list(range(1, len(chinese) + 1)):
        raise UnifiedMigrationError("Chinese thesis identifiers are not contiguous")
    if en_sequences != list(range(1, len(english) + 1)):
        raise UnifiedMigrationError("English thesis identifiers are not contiguous")

    mappings = [
        PackageMapping(
            old_library="journal",
            old_visible_id=str(record["visible_id"]),
            new_library="journal",
            new_visible_id=str(record["visible_id"]),
            internal_id=str(record["internal_id"]),
            language=str(record.get("language") or "unknown"),
        )
        for _path, record in journal
    ]
    mappings.extend(
        PackageMapping(
            old_library="cn_thesis",
            old_visible_id=str(record["visible_id"]),
            new_library="thesis",
            new_visible_id=f"Thesis-{index:03d}",
            internal_id=str(record["internal_id"]),
            language=str(record.get("language") or "zh"),
        )
        for index, (_path, record) in enumerate(chinese, 1)
    )
    offset = len(chinese)
    mappings.extend(
        PackageMapping(
            old_library="en_thesis",
            old_visible_id=str(record["visible_id"]),
            new_library="thesis",
            new_visible_id=f"Thesis-{offset + index:03d}",
            internal_id=str(record["internal_id"]),
            language=str(record.get("language") or "en"),
        )
        for index, (_path, record) in enumerate(english, 1)
    )
    return mappings


def _read_summary(path: Path) -> tuple[dict[str, Any], str]:
    content = path.read_text(encoding="utf-8")
    match = FRONT_MATTER_RE.match(content)
    if not match:
        raise UnifiedMigrationError(f"Canonical summary lacks front matter: {path}")
    metadata = yaml.safe_load(match.group(1)) or {}
    if not isinstance(metadata, dict):
        raise UnifiedMigrationError(f"Summary front matter is not a mapping: {path}")
    return metadata, match.group(2).lstrip("\r\n")


def _identifier_history(body: str, old_visible_id: str, locale: str) -> str:
    heading = "## Identifier History" if locale == "en" else "## 编号沿革"
    bullet = (
        f"- Previous visible identifier: `{old_visible_id}`"
        if locale == "en"
        else f"- 迁移前可见编号：`{old_visible_id}`"
    )
    if heading in body:
        return body.replace(heading, f"{heading}\n\n{bullet}", 1)
    return body.rstrip() + f"\n\n{heading}\n\n{bullet}\n"


def _rewrite_summary(
    source: Path,
    target: Path,
    *,
    record: dict[str, Any],
    old_visible_id: str,
    new_visible_id: str,
    locale: str,
) -> None:
    metadata, body = _read_summary(source)
    body = body.replace(old_visible_id, new_visible_id)
    if old_visible_id != new_visible_id:
        body = _identifier_history(body, old_visible_id, locale)
    metadata.update(
        {
            "internal_id": record["internal_id"],
            "visible_id": new_visible_id,
            "library": record["library"],
            "document_type": record["document_type"],
            "language": record.get("language") or "unknown",
            "quality_status": record.get("quality_status") or "accepted",
            "migration_batch_id": record["migration_batch_id"],
        }
    )
    content = (
        "---\n"
        + yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False).rstrip()
        + "\n---\n"
        + body.rstrip()
        + "\n"
    )
    target.write_text(content, encoding="utf-8", newline="\n")


def _update_summary_hashes(record: dict[str, Any], package: Path) -> None:
    hashes = {
        name: _sha256(package / name)
        for name in ("summary.md", "summary_zh.md", "summary_en.md")
    }
    for asset in record.get("assets") or []:
        if not isinstance(asset, dict):
            continue
        name = str(asset.get("relative_path") or "")
        if name in hashes:
            asset["source_sha256"] = hashes[name]
            asset.setdefault("metadata", {})["size_bytes"] = (package / name).stat().st_size
    localization = record.setdefault("localization", {})
    localization["summary_zh_sha256"] = hashes["summary_zh.md"]
    localization["summary_en_sha256"] = hashes["summary_en.md"]


def _append_alias(
    aliases: list[dict[str, Any]], old_id: str, old_source_type: str
) -> list[dict[str, Any]]:
    values = [dict(item) for item in aliases if isinstance(item, dict)]
    if old_id and not any(str(item.get("old_id") or "") == old_id for item in values):
        values.append({"old_id": old_id, "old_source_type": old_source_type})
    return values


def _migrate_package(
    source_package: Path,
    target_package: Path,
    *,
    mapping: PackageMapping,
    batch_id: str,
) -> dict[str, Any]:
    shutil.copytree(source_package, target_package, copy_function=shutil.copy2)
    record = _json(source_package / "record.json")
    record.update(
        {
            "visible_id": mapping.new_visible_id,
            "library": mapping.new_library,
            "document_type": (
                "journal_article" if mapping.new_library == "journal" else "thesis"
            ),
            "language": mapping.language,
            "migration_batch_id": batch_id,
            "package_path": str(target_package),
            "package_relative_path": (
                f"{mapping.new_library}/{mapping.new_visible_id}"
            ),
        }
    )
    record["aliases"] = _append_alias(
        list(record.get("aliases") or []),
        mapping.old_visible_id if mapping.old_visible_id != mapping.new_visible_id else "",
        mapping.old_library,
    )

    source_zh = source_package / "summary_zh.md"
    source_en = source_package / "summary_en.md"
    if not source_zh.is_file() or not source_en.is_file():
        raise UnifiedMigrationError(
            f"Missing bilingual summaries in {source_package}"
        )
    _rewrite_summary(
        source_zh,
        target_package / "summary_zh.md",
        record=record,
        old_visible_id=mapping.old_visible_id,
        new_visible_id=mapping.new_visible_id,
        locale="zh",
    )
    _rewrite_summary(
        source_en,
        target_package / "summary_en.md",
        record=record,
        old_visible_id=mapping.old_visible_id,
        new_visible_id=mapping.new_visible_id,
        locale="en",
    )
    shutil.copy2(target_package / "summary_zh.md", target_package / "summary.md")
    _update_summary_hashes(record, target_package)
    _write_json(target_package / "record.json", record)
    return record


def _manifest_files(root: Path) -> Iterable[Path]:
    for library in (*FORMAL_LIBRARIES, "quarantine"):
        folder = root / library
        if folder.is_dir():
            yield from (path for path in folder.rglob("*") if path.is_file())


def write_manifest(root: str | Path) -> list[dict[str, Any]]:
    batch_root = Path(root).resolve()
    rows = [
        {
            "path": path.relative_to(batch_root).as_posix(),
            "size_bytes": path.stat().st_size,
            "sha256": _sha256(path),
        }
        for path in sorted(_manifest_files(batch_root))
    ]
    _write_json(batch_root / "manifest.json", rows)
    return rows


def migrate_batch(
    *,
    source_root: str | Path,
    target_root: str | Path,
    batch_id: str,
) -> dict[str, Any]:
    """Create a new three-library filesystem snapshot without activating it."""

    source = Path(source_root).resolve()
    target = Path(target_root).resolve()
    if source == target:
        raise UnifiedMigrationError("Source and target batch roots must differ")
    if target.exists():
        raise UnifiedMigrationError(f"Target batch already exists: {target}")
    for library in ("journal", *LEGACY_THESIS_LIBRARIES):
        if not (source / library).is_dir():
            raise UnifiedMigrationError(
                f"Source batch is missing {library}: {source}"
            )

    mappings = build_mapping(source)
    target.mkdir(parents=True)
    for library in FORMAL_LIBRARIES:
        (target / library).mkdir()
    records: list[dict[str, Any]] = []
    try:
        for mapping in mappings:
            source_package = source / mapping.old_library / mapping.old_visible_id
            target_package = target / mapping.new_library / mapping.new_visible_id
            records.append(
                _migrate_package(
                    source_package,
                    target_package,
                    mapping=mapping,
                    batch_id=batch_id,
                )
            )
        if (source / "quarantine").is_dir():
            shutil.copytree(source / "quarantine", target / "quarantine")
        else:
            (target / "quarantine").mkdir()
        report = {
            "schema_version": 1,
            "batch_id": batch_id,
            "source_root": str(source),
            "target_root": str(target),
            "document_count": len(records),
            "library_counts": {
                library: sum(record["library"] == library for record in records)
                for library in FORMAL_LIBRARIES
            },
            "language_counts": {
                language: sum(record.get("language") == language for record in records)
                for language in sorted(
                    {str(record.get("language") or "unknown") for record in records}
                )
            },
            "mappings": [mapping.to_dict() for mapping in mappings],
        }
        _write_json(target / "migration_mapping.json", report)
        manifest = write_manifest(target)
        return {
            **{key: value for key, value in report.items() if key != "mappings"},
            "mapping_count": len(mappings),
            "manifest_files": len(manifest),
        }
    except Exception:
        # The target did not exist before this call, so removing only this
        # verified target is safe and prevents a partial snapshot being reused.
        shutil.rmtree(target)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", required=True)
    parser.add_argument("--target-root", required=True)
    parser.add_argument("--batch-id", required=True)
    args = parser.parse_args(argv)
    result = migrate_batch(
        source_root=args.source_root,
        target_root=args.target_root,
        batch_id=args.batch_id,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
