"""Build and atomically activate an immutable secondary characterization index."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    from .canonical_library import FORMAL_LIBRARIES, resolve_active_batch_root
    from .derived_contract import INTERPRETATION_TYPES, parse_derived_document
    from .utils.derived_index import (
        DERIVED_ACTIVE_POINTER,
        DERIVED_DATABASE_NAME,
        DERIVED_INDEX_DIRNAME,
        DOMAIN_QUERY_TERMS,
    )
except ImportError:
    from canonical_library import FORMAL_LIBRARIES, resolve_active_batch_root
    from derived_contract import INTERPRETATION_TYPES, parse_derived_document
    from utils.derived_index import (
        DERIVED_ACTIVE_POINTER,
        DERIVED_DATABASE_NAME,
        DERIVED_INDEX_DIRNAME,
        DOMAIN_QUERY_TERMS,
    )


HEADING_RE = re.compile(r"(?m)^(#{1,6})\s+(.+?)\s*$")
EVIDENCE_HASH_RE = re.compile(r"\b[0-9a-f]{64}\b")


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=path.name + ".",
        suffix=".tmp",
        dir=path.parent,
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_name, path)
    except Exception:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def _sections(body: str) -> list[tuple[str, str]]:
    matches = list(HEADING_RE.finditer(body))
    if not matches:
        return [("Document", body.strip())]
    rows: list[tuple[str, str]] = []
    prefix = body[: matches[0].start()].strip()
    if prefix:
        rows.append(("Document", prefix))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(body)
        content = body[match.end() : end].strip()
        if content:
            rows.append((match.group(2).strip(), content))
    return rows


def _iter_available_sections(
    batch_root: Path,
) -> Iterable[dict[str, Any]]:
    for library in FORMAL_LIBRARIES:
        library_root = batch_root / library
        for package_dir in sorted(
            (path for path in library_root.iterdir() if path.is_dir()),
            key=lambda path: path.name,
        ):
            record_path = package_dir / "record.json"
            if not record_path.is_file():
                continue
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if str(record.get("quality_status") or "") != "accepted":
                continue
            visible_id = str(record.get("visible_id") or package_dir.name)
            for domain in INTERPRETATION_TYPES:
                for locale in ("zh", "en"):
                    filename = (
                        f"{domain}_en.md" if locale == "en" else f"{domain}_zh.md"
                    )
                    path = package_dir / filename
                    if not path.is_file():
                        continue
                    parsed = parse_derived_document(
                        path.read_text(encoding="utf-8")
                    )
                    if parsed.metadata.get("availability") != "available":
                        continue
                    hashes = sorted(
                        set(EVIDENCE_HASH_RE.findall(parsed.body.casefold()))
                    )
                    pages = sorted(set(parsed.page_locators))
                    relative_path = path.relative_to(batch_root).as_posix()
                    domain_terms = " ".join(DOMAIN_QUERY_TERMS[domain])
                    for section, content in _sections(parsed.body):
                        if not content.strip():
                            continue
                        yield {
                            "visible_id": visible_id,
                            "library": library,
                            "domain": domain,
                            "locale": locale,
                            "section": section,
                            "content": content,
                            "domain_terms": domain_terms,
                            "relative_path": relative_path,
                            "source_pages": json.dumps(pages),
                            "evidence_hashes": json.dumps(hashes),
                            "content_sha256": hashlib.sha256(
                                content.encode("utf-8")
                            ).hexdigest(),
                        }


def _create_database(path: Path, rows: list[dict[str, Any]]) -> None:
    with sqlite3.connect(path) as connection:
        connection.executescript(
            """
            PRAGMA journal_mode=DELETE;
            PRAGMA synchronous=FULL;
            CREATE TABLE derived_sections (
                visible_id TEXT NOT NULL,
                library TEXT NOT NULL,
                domain TEXT NOT NULL,
                locale TEXT NOT NULL,
                section TEXT NOT NULL,
                content TEXT NOT NULL,
                domain_terms TEXT NOT NULL,
                relative_path TEXT NOT NULL,
                source_pages TEXT NOT NULL,
                evidence_hashes TEXT NOT NULL,
                content_sha256 TEXT NOT NULL
            );
            CREATE INDEX derived_sections_filter
              ON derived_sections(visible_id, domain, locale);
            CREATE VIRTUAL TABLE derived_fts USING fts5(
                section,
                content,
                domain_terms,
                content='derived_sections',
                content_rowid='rowid',
                tokenize='trigram'
            );
            """
        )
        connection.executemany(
            """
            INSERT INTO derived_sections (
                visible_id, library, domain, locale, section, content,
                domain_terms, relative_path, source_pages, evidence_hashes,
                content_sha256
            ) VALUES (
                :visible_id, :library, :domain, :locale, :section, :content,
                :domain_terms, :relative_path, :source_pages, :evidence_hashes,
                :content_sha256
            )
            """,
            rows,
        )
        connection.execute(
            "INSERT INTO derived_fts(derived_fts) VALUES ('rebuild')"
        )
        integrity = connection.execute("PRAGMA integrity_check").fetchone()
        if not integrity or integrity[0] != "ok":
            raise RuntimeError(f"Derived SQLite integrity check failed: {integrity}")
        indexed = int(
            connection.execute("SELECT count(*) FROM derived_sections").fetchone()[0]
        )
        if indexed != len(rows):
            raise RuntimeError(
                f"Derived index count mismatch: {indexed} != {len(rows)}"
            )


def build_derived_index(
    batch_root: str | Path,
    *,
    generation_id: str | None = None,
    activate: bool = True,
) -> dict[str, Any]:
    root = Path(batch_root).resolve()
    index_root = root / "indexes" / DERIVED_INDEX_DIRNAME
    generations_root = index_root / "generations"
    generations_root.mkdir(parents=True, exist_ok=True)
    rows = list(_iter_available_sections(root))
    source_signature = hashlib.sha256(
        "\n".join(
            f"{row['relative_path']}:{row['content_sha256']}" for row in rows
        ).encode("utf-8")
    ).hexdigest()
    generated_at = datetime.now(timezone.utc)
    generation = generation_id or (
        generated_at.strftime("%Y%m%dT%H%M%S%fZ")
        + "-"
        + source_signature[:12]
    )
    final_root = generations_root / generation
    if final_root.exists():
        raise FileExistsError(f"Derived generation already exists: {final_root}")
    building_root = index_root / (
        f".building-{generation}-{uuid.uuid4().hex[:8]}"
    )
    building_root.mkdir(parents=True)
    try:
        database_path = building_root / DERIVED_DATABASE_NAME
        _create_database(database_path, rows)
        available_documents = len(
            {
                (row["visible_id"], row["domain"], row["locale"])
                for row in rows
            }
        )
        manifest = {
            "schema_version": 1,
            "generation_id": generation,
            "generated_at": generated_at.isoformat(),
            "source_signature": source_signature,
            "section_count": len(rows),
            "available_document_count": available_documents,
            "package_count": len({row["visible_id"] for row in rows}),
            "locale_counts": {
                locale: sum(row["locale"] == locale for row in rows)
                for locale in ("zh", "en")
            },
            "domain_counts": {
                domain: sum(row["domain"] == domain for row in rows)
                for domain in INTERPRETATION_TYPES
            },
            "database_sha256": _sha256_file(database_path),
        }
        _atomic_write_json(building_root / "derived_manifest.json", manifest)
        os.replace(building_root, final_root)
    except Exception:
        shutil.rmtree(building_root, ignore_errors=True)
        raise

    if activate:
        pointer = {
            "schema_version": 1,
            "generation_id": generation,
            "generation_path": str(final_root.resolve()),
            "activated_at": datetime.now(timezone.utc).isoformat(),
            "source_signature": source_signature,
        }
        _atomic_write_json(index_root / DERIVED_ACTIVE_POINTER, pointer)
        try:
            from scripts.build_canonical_indexes import refresh_batch_manifest

            refresh_batch_manifest(root)
        except ImportError:
            pass
    return {
        **manifest,
        "generation_root": str(final_root),
        "active": bool(activate),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "batch_root",
        nargs="?",
        default="",
        help="Canonical batch root; defaults to active batch",
    )
    parser.add_argument("--generation-id", default="")
    parser.add_argument("--no-activate", action="store_true")
    args = parser.parse_args()
    root = (
        Path(args.batch_root)
        if args.batch_root
        else resolve_active_batch_root(require_exists=True)
    )
    report = build_derived_index(
        root,
        generation_id=args.generation_id or None,
        activate=not args.no_activate,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
