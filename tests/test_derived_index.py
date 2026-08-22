from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

from scripts.build_derived_index import build_derived_index
from scripts.derived_interpretations import generate_package_bundle
from scripts.utils.derived_index import (
    DerivedIndex,
    infer_derived_domains,
    resolve_active_derived_generation,
)


def _batch_with_nmr_package(tmp_path: Path) -> Path:
    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    package = batch / "journal" / "Journal-900"
    package.mkdir()
    source = b"%PDF synthetic"
    full_text = """<!-- PDF_PAGE:1 -->
## PDF p.1
The 1H NMR spectrum was acquired at 600 MHz in CDCl3. A chemical shift at
3.56 ppm was assigned to methoxy protons, and the signal disappeared after
silica addition.
"""
    (package / "source.pdf").write_bytes(source)
    (package / "full_text.md").write_text(full_text, encoding="utf-8")
    for filename, text in (
        ("summary.md", "# NMR study\n"),
        ("summary_zh.md", "# NMR study\n"),
        ("summary_en.md", "# NMR study\n"),
    ):
        (package / filename).write_text(text, encoding="utf-8")
    record = {
        "schema_version": 1,
        "internal_id": "internal-900",
        "visible_id": "Journal-900",
        "library": "journal",
        "document_type": "journal_article",
        "language": "en",
        "title": "NMR study",
        "author": "A. Author",
        "year": 2026,
        "source_sha256": hashlib.sha256(source).hexdigest(),
        "quality_status": "accepted",
        "extraction": {
            "full_text_sha256": hashlib.sha256(
                (package / "full_text.md").read_bytes()
            ).hexdigest()
        },
        "assets": [],
    }
    (package / "record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    generate_package_bundle(package, output_dir=package, use_model=False)
    return batch


def test_build_and_filter_derived_index(tmp_path: Path) -> None:
    batch = _batch_with_nmr_package(tmp_path)
    report = build_derived_index(
        batch,
        generation_id="generation-a",
        activate=True,
    )

    assert report["active"] is True
    assert report["package_count"] == 1
    assert report["available_document_count"] == 2
    hits = DerivedIndex(batch).search(
        "NMR chemical shift",
        document_ids=["Journal-900", "Journal-999"],
        locale="en",
        domains=["nmr"],
    )
    assert hits
    assert {hit.visible_id for hit in hits} == {"Journal-900"}
    assert {hit.domain for hit in hits} == {"nmr"}
    assert {hit.locale for hit in hits} == {"en"}
    assert all(hit.source_pages == (1,) for hit in hits)

    assert DerivedIndex(batch).search(
        "TEM morphology",
        document_ids=["Journal-900"],
        locale="en",
        domains=["tem"],
    ) == []


def test_generation_switch_keeps_old_open_handle_valid(tmp_path: Path) -> None:
    batch = _batch_with_nmr_package(tmp_path)
    first = build_derived_index(
        batch,
        generation_id="generation-old",
        activate=True,
    )
    old_database = Path(first["generation_root"]) / "derived_fts.sqlite3"
    connection = sqlite3.connect(
        old_database.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    try:
        old_count = connection.execute(
            "SELECT count(*) FROM derived_sections"
        ).fetchone()[0]
        second = build_derived_index(
            batch,
            generation_id="generation-new",
            activate=True,
        )
        active = resolve_active_derived_generation(batch, require_exists=True)
        assert active is not None
        assert active[0] == "generation-new"
        assert Path(second["generation_root"]).is_dir()
        assert old_database.is_file()
        assert connection.execute(
            "SELECT count(*) FROM derived_sections"
        ).fetchone()[0] == old_count
    finally:
        connection.close()


def test_missing_or_corrupt_pointer_fails_open(tmp_path: Path) -> None:
    batch = tmp_path / "batch"
    batch.mkdir()
    index = DerivedIndex(batch)
    assert index.search(
        "NMR",
        document_ids=["Journal-001"],
        locale="en",
        domains=["nmr"],
    ) == []

    pointer = batch / "indexes" / "derived" / "active.json"
    pointer.parent.mkdir(parents=True)
    pointer.write_text("{not-json", encoding="utf-8")
    assert index.search(
        "NMR",
        document_ids=["Journal-001"],
        locale="en",
        domains=["nmr"],
    ) == []


def test_infer_derived_domains_accepts_common_chinese_tem_abbreviation() -> None:
    assert infer_derived_domains("分析透射电镜形貌") == ("tem",)
