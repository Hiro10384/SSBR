from __future__ import annotations

import hashlib
import json
from pathlib import Path

import yaml


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _summary(
    *,
    visible_id: str,
    library: str,
    document_type: str,
    internal_id: str,
    language: str,
    locale: str,
) -> str:
    title = "统一数据库迁移测试" if locale == "zh" else "Unified database migration test"
    body = (
        f"# {visible_id} 迁移测试\n\n这是包含逐页证据的学位论文迁移测试摘要。"
        if locale == "zh"
        else f"# {visible_id} Migration Test\n\nThis thesis summary retains page-addressable evidence."
    )
    metadata = {
        "internal_id": internal_id,
        "visible_id": visible_id,
        "library": library,
        "document_type": document_type,
        "language": language,
        "summary_locale": "zh-CN" if locale == "zh" else "en",
        "title": title,
        "author": "测试作者" if locale == "zh" else "Test Author",
        "year": 2026,
        "doi": "",
        "quality_status": "accepted",
        "migration_batch_id": "old-batch",
    }
    return (
        "---\n"
        + yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False).rstrip()
        + "\n---\n"
        + body
        + "\n"
    )


def _package(
    root: Path,
    *,
    library: str,
    visible_id: str,
    internal_id: str,
    language: str,
) -> Path:
    package = root / library / visible_id
    package.mkdir(parents=True)
    document_type = "journal_article" if library == "journal" else library
    (package / "source.pdf").write_bytes(f"pdf:{visible_id}".encode())
    (package / "full_text.md").write_text(
        "<!-- PDF_PAGE:1 -->\n\n" + ("中文证据" if language == "zh" else "English evidence"),
        encoding="utf-8",
    )
    (package / "summary_zh.md").write_text(
        _summary(
            visible_id=visible_id,
            library=library,
            document_type=document_type,
            internal_id=internal_id,
            language=language,
            locale="zh",
        ),
        encoding="utf-8",
    )
    (package / "summary_en.md").write_text(
        _summary(
            visible_id=visible_id,
            library=library,
            document_type=document_type,
            internal_id=internal_id,
            language=language,
            locale="en",
        ),
        encoding="utf-8",
    )
    (package / "summary.md").write_bytes((package / "summary_zh.md").read_bytes())
    assets = [
        {
            "asset_type": "pdf",
            "relative_path": "source.pdf",
            "source_sha256": _sha(package / "source.pdf"),
            "quality_status": "accepted",
            "metadata": {},
        },
        {
            "asset_type": "text",
            "relative_path": "full_text.md",
            "source_sha256": _sha(package / "full_text.md"),
            "quality_status": "accepted",
            "metadata": {},
        },
        *[
            {
                "asset_type": "text",
                "relative_path": name,
                "source_sha256": _sha(package / name),
                "quality_status": "accepted",
                "metadata": {"size_bytes": (package / name).stat().st_size},
            }
            for name in ("summary.md", "summary_zh.md", "summary_en.md")
        ],
    ]
    record = {
        "schema_version": 1,
        "migration_batch_id": "old-batch",
        "internal_id": internal_id,
        "visible_id": visible_id,
        "library": library,
        "document_type": document_type,
        "language": language,
        "title": f"Title {visible_id}",
        "title_en": f"Title {visible_id}",
        "author": "Test Author",
        "year": 2026,
        "institution": "Test University",
        "journal_name": "",
        "doi": "",
        "source_sha256": _sha(package / "source.pdf"),
        "source_path": str(package / "source.pdf"),
        "package_path": str(package),
        "package_relative_path": f"{library}/{visible_id}",
        "quality_status": "accepted",
        "quality_score": 1.0,
        "aliases": [{"old_id": f"LEGACY-{internal_id}", "old_source_type": library}],
        "extraction": {
            "source_sha256": _sha(package / "source.pdf"),
            "full_text_sha256": _sha(package / "full_text.md"),
            "page_count": 1,
            "assets": assets[:2],
        },
        "localization": {
            "summary_zh_sha256": _sha(package / "summary_zh.md"),
            "summary_en_sha256": _sha(package / "summary_en.md"),
        },
        "assets": assets,
    }
    (package / "record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return package


def test_migrate_batch_merges_theses_and_preserves_aliases(tmp_path):
    from scripts.migrate_to_unified_three_libraries import migrate_batch

    source = tmp_path / "old"
    for library in ("journal", "cn_thesis", "en_thesis", "quarantine"):
        (source / library).mkdir(parents=True)
    _package(
        source,
        library="journal",
        visible_id="Journal-001",
        internal_id="journal-internal",
        language="en",
    )
    _package(
        source,
        library="cn_thesis",
        visible_id="CN_Thesis-001",
        internal_id="cn-internal",
        language="zh",
    )
    _package(
        source,
        library="en_thesis",
        visible_id="EN_Thesis-001",
        internal_id="en-internal",
        language="en",
    )
    (source / "quarantine" / "rejected.json").write_text(
        '{"status":"quarantined"}', encoding="utf-8"
    )
    source_record_before = (source / "cn_thesis/CN_Thesis-001/record.json").read_bytes()
    target = tmp_path / "new"

    result = migrate_batch(
        source_root=source,
        target_root=target,
        batch_id="unified-test",
    )

    assert result["library_counts"] == {
        "journal": 1,
        "thesis": 2,
        "patent": 0,
    }
    assert not (target / "cn_thesis").exists()
    assert not (target / "en_thesis").exists()
    assert (target / "patent").is_dir()
    assert (target / "quarantine/rejected.json").is_file()
    assert (source / "cn_thesis/CN_Thesis-001/record.json").read_bytes() == source_record_before

    chinese = json.loads((target / "thesis/Thesis-001/record.json").read_text(encoding="utf-8"))
    english = json.loads((target / "thesis/Thesis-002/record.json").read_text(encoding="utf-8"))
    assert chinese["library"] == english["library"] == "thesis"
    assert chinese["document_type"] == english["document_type"] == "thesis"
    assert chinese["language"] == "zh"
    assert english["language"] == "en"
    assert {"old_id": "CN_Thesis-001", "old_source_type": "cn_thesis"} in chinese["aliases"]
    assert {"old_id": "EN_Thesis-001", "old_source_type": "en_thesis"} in english["aliases"]
    assert chinese["package_relative_path"] == "thesis/Thesis-001"
    assert english["package_relative_path"] == "thesis/Thesis-002"

    for visible_id, old_id in (
        ("Thesis-001", "CN_Thesis-001"),
        ("Thesis-002", "EN_Thesis-001"),
    ):
        package = target / "thesis" / visible_id
        record = json.loads((package / "record.json").read_text(encoding="utf-8"))
        zh = (package / "summary_zh.md").read_text(encoding="utf-8")
        en = (package / "summary_en.md").read_text(encoding="utf-8")
        assert record["migration_batch_id"] == "unified-test"
        assert f"visible_id: {visible_id}" in zh
        assert f"visible_id: {visible_id}" in en
        assert visible_id in zh and visible_id in en
        assert old_id in zh.split("## 编号沿革", 1)[1]
        assert old_id in en.split("## Identifier History", 1)[1]
        asset_hashes = {
            item["relative_path"]: item["source_sha256"]
            for item in record["assets"]
        }
        assert asset_hashes["summary.md"] == _sha(package / "summary.md")
        assert asset_hashes["summary_zh.md"] == _sha(package / "summary_zh.md")
        assert asset_hashes["summary_en.md"] == _sha(package / "summary_en.md")

    manifest = json.loads((target / "manifest.json").read_text(encoding="utf-8"))
    assert manifest
    assert all((target / row["path"]).is_file() for row in manifest)
    assert len({row["path"] for row in manifest}) == len(manifest)
