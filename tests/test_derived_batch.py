from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from scripts import derived_batch


def _canonical_batch(tmp_path: Path) -> tuple[Path, Path]:
    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    package = batch / "journal" / "Journal-900"
    package.mkdir()
    source = b"%PDF synthetic"
    full_text = """<!-- PDF_PAGE:1 -->
## PDF p.1
Tensile testing according to ASTM D412 gave 18.2 MPa and 520% elongation.
<!-- PDF_PAGE:2 -->
## PDF p.2
DSC under nitrogen at 10 C/min gave a Tg of -38 C.
<!-- PDF_PAGE:3 -->
## PDF p.3
The 1H NMR spectrum showed a signal at 3.56 ppm assigned to methoxy protons.
<!-- PDF_PAGE:4 -->
## PDF p.4
TEM micrographs showed uniformly dispersed silica particles below 50 nm.
"""
    (package / "source.pdf").write_bytes(source)
    (package / "full_text.md").write_text(full_text, encoding="utf-8")
    for filename, content in (
        ("summary.md", "# Canonical summary\n"),
        ("summary_zh.md", "# Canonical summary\n"),
        ("summary_en.md", "# Canonical summary\n"),
    ):
        (package / filename).write_text(content, encoding="utf-8")
    record = {
        "schema_version": 1,
        "internal_id": "internal-900",
        "visible_id": "Journal-900",
        "library": "journal",
        "document_type": "journal_article",
        "language": "en",
        "title": "Canonical study",
        "author": "A. Author",
        "year": 2026,
        "source_sha256": hashlib.sha256(source).hexdigest(),
        "quality_status": "accepted",
        "extraction": {
            "page_count": 4,
            "full_text_sha256": hashlib.sha256(
                (package / "full_text.md").read_bytes()
            ).hexdigest(),
        },
        "assets": [],
    }
    (package / "record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return batch, package


def test_generate_audit_and_publish_preserve_canonical_files(tmp_path: Path) -> None:
    batch, package = _canonical_batch(tmp_path)
    staging = tmp_path / "staging"
    source_before = (package / "source.pdf").read_bytes()
    summary_before = (package / "summary.md").read_bytes()

    inventory = derived_batch.inventory_report(batch)
    assert inventory["package_count"] == 1
    assert inventory["library_counts"] == {
        "journal": 1,
        "thesis": 0,
        "patent": 0,
    }
    generated = derived_batch.generate_batch(
        batch,
        staging,
        use_model=False,
        workers=1,
    )
    assert generated["passed"] == 1
    assert generated["failed"] == 0
    audit = derived_batch.audit_staging(batch, staging, expected_count=1)
    assert audit["file_count"] == 12

    published = derived_batch.publish_staged_batch(
        batch,
        staging,
        expected_count=1,
    )
    assert published["published"] is True
    assert (package / "source.pdf").read_bytes() == source_before
    assert (package / "summary.md").read_bytes() == summary_before
    assert all((package / name).is_file() for name in derived_batch.DERIVED_FILENAMES)
    record = json.loads((package / "record.json").read_text(encoding="utf-8"))
    derived_assets = [
        asset
        for asset in record["assets"]
        if asset["relative_path"] in derived_batch.DERIVED_FILENAMES
    ]
    assert len(derived_assets) == 12
    assert set(record["derived_interpretations"]["availability"]) == {
        "mechanical",
        "dsc",
        "nmr",
        "tem",
    }


def test_publish_rolls_back_all_installed_files_on_failure(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    batch, package = _canonical_batch(tmp_path)
    staging = tmp_path / "staging"
    derived_batch.generate_batch(
        batch,
        staging,
        use_model=False,
        workers=1,
    )
    record_before = (package / "record.json").read_bytes()
    real_atomic = derived_batch._atomic_bytes

    def fail_record(path: Path, content: bytes) -> None:
        if path.name == "record.json" and path.parent == package:
            raise OSError("synthetic record publish failure")
        real_atomic(path, content)

    monkeypatch.setattr(derived_batch, "_atomic_bytes", fail_record)
    with pytest.raises(OSError, match="synthetic record publish failure"):
        derived_batch.publish_staged_batch(
            batch,
            staging,
            expected_count=1,
        )

    assert (package / "record.json").read_bytes() == record_before
    assert not any(
        (package / filename).exists()
        for filename in derived_batch.DERIVED_FILENAMES
    )

