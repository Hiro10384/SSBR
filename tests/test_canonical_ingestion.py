import json
from pathlib import Path

import fitz
import yaml


def _pdf(path: Path, text: str) -> Path:
    document = fitz.open()
    for page_number in range(1, 3):
        page = document.new_page()
        page.insert_text(
            (72, 72),
            f"{text} page {page_number}. " * 20,
        )
    document.save(path)
    document.close()
    return path


def test_repair_metadata_overrides_are_deliberately_narrow():
    from scripts.canonical_ingestion import _apply_repair_metadata_overrides

    record = {
        "doi": "",
        "year": 2020,
        "journal_name": "",
        "institution": "",
        "visible_id": "Journal-067",
    }

    _apply_repair_metadata_overrides(
        record,
        {
            "doi": " 10.3390/POLYM13050698 ",
            "year": "2021",
            "journal_name": "Polymers",
        },
    )

    assert record["doi"] == "10.3390/polym13050698"
    assert record["year"] == 2021
    assert record["journal_name"] == "Polymers"
    assert record["visible_id"] == "Journal-067"


def test_repair_metadata_overrides_reject_identity_changes():
    import pytest

    from scripts.canonical_ingestion import (
        CanonicalIngestionError,
        _apply_repair_metadata_overrides,
    )

    with pytest.raises(CanonicalIngestionError, match="visible_id"):
        _apply_repair_metadata_overrides(
            {"visible_id": "Journal-067"},
            {"visible_id": "Journal-999"},
        )


def test_alias_repair_rejects_conflicting_move_and_drop():
    import pytest

    from scripts.canonical_ingestion import (
        CanonicalIngestionError,
        repair_canonical_alias_mappings,
    )

    with pytest.raises(CanonicalIngestionError, match="moved and dropped"):
        repair_canonical_alias_mappings(
            {"SSBR-017": ("Journal-070", "journal")},
            drop_aliases=["SSBR-017"],
        )


def test_prepare_canonical_package_assigns_exact_library_identity(tmp_path):
    from scripts.canonical_ingestion import prepare_canonical_package

    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    existing = batch / "journal" / "Journal-004"
    existing.mkdir()
    (existing / "record.json").write_text(
        json.dumps(
            {
                "visible_id": "Journal-004",
                "source_sha256": "a" * 64,
                "internal_id": "other",
            }
        ),
        encoding="utf-8",
    )
    draft = tmp_path / "draft"
    draft.mkdir()
    _pdf(draft / "source.pdf", "Styrene butadiene rubber evidence")
    markdown = """---
title: 受控上传论文
author: Example Author
year: 2026
language: zh-CN
---
# SSBR-UP-001 摘要

这是经过校验且具有充分证据的受控上传摘要。
"""
    markdown_en = """---
title: Controlled Upload Paper
author: Example Author
year: 2026
language: en
---
# SSBR-UP-001 Summary

This is a validated controlled-upload summary with sufficient evidence.
"""

    record, package_dir, chunks = prepare_canonical_package(
        source_dir=draft,
        target_kb="journal",
        markdown_zh=markdown,
        markdown_en=markdown_en,
        legacy_id="SSBR-UP-001",
        batch_root=batch,
        workspace=tmp_path / "workspace",
    )

    assert record["visible_id"] == "Journal-005"
    assert record["library"] == "journal"
    assert record["document_type"] == "journal_article"
    assert record["quality_status"] == "accepted"
    assert record["aliases"] == [
        {"old_id": "SSBR-UP-001", "old_source_type": "journal"}
    ]
    assert (package_dir / "source.pdf").is_file()
    assert (package_dir / "full_text.md").is_file()
    assert (package_dir / "summary_zh.md").is_file()
    assert (package_dir / "summary_en.md").is_file()
    assert "这是经过校验" in (package_dir / "summary_zh.md").read_text(encoding="utf-8")
    assert "This is a validated" in (package_dir / "summary_en.md").read_text(encoding="utf-8")
    assert record["title_zh"] == "受控上传论文"
    assert record["title_en"] == "Controlled Upload Paper"
    zh_front = yaml.safe_load(
        (package_dir / "summary_zh.md").read_text(encoding="utf-8").split("---", 2)[1]
    )
    en_front = yaml.safe_load(
        (package_dir / "summary_en.md").read_text(encoding="utf-8").split("---", 2)[1]
    )
    assert zh_front["language"] == "en"
    assert zh_front["summary_locale"] == "zh-CN"
    assert en_front["language"] == "en"
    assert en_front["summary_locale"] == "en"
    assert all(chunk.visible_id == "Journal-005" for chunk in chunks)
    assert all(chunk.source_locator.startswith("journal/Journal-005/") for chunk in chunks)
    assert not (batch / "journal" / "Journal-005").exists()

    requested_record, requested_package, requested_chunks = (
        prepare_canonical_package(
            source_dir=draft,
            target_kb="journal",
            markdown_zh=markdown,
            markdown_en=markdown_en,
            legacy_id="SSBR-UP-001",
            batch_root=batch,
            workspace=tmp_path / "requested-workspace",
            requested_visible_id="Journal-002",
        )
    )
    assert requested_record["visible_id"] == "Journal-002"
    assert requested_package.name == "Journal-002"
    assert all(chunk.visible_id == "Journal-002" for chunk in requested_chunks)


def test_prepare_canonical_package_rejects_cross_library_duplicate(tmp_path):
    import pytest

    from scripts.canonical_ingestion import CanonicalIngestionError, prepare_canonical_package

    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    draft = tmp_path / "draft"
    draft.mkdir()
    pdf = _pdf(draft / "source.pdf", "Duplicate source evidence")
    import hashlib

    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    existing = batch / "patent" / "Patent-001"
    existing.mkdir()
    (existing / "record.json").write_text(
        json.dumps(
            {
                "visible_id": "Patent-001",
                "source_sha256": digest,
                "internal_id": "other",
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(CanonicalIngestionError, match="already exists"):
        prepare_canonical_package(
            source_dir=draft,
            target_kb="journal",
            markdown_zh="""---
title: 重复文献
language: zh-CN
---
# 重复文献

这是包含足够中文叙述的重复来源摘要，用于确认跨库重复检测优先执行。
""",
            markdown_en="""---
title: Duplicate Document
language: en
---
# Duplicate document

This duplicate source summary contains enough validated English content.
""",
            batch_root=batch,
            workspace=tmp_path / "workspace",
        )


def test_prepare_patent_package_preserves_ocr_provenance_and_patent_metadata(
    tmp_path,
):
    import hashlib

    from scripts.canonical_ingestion import prepare_canonical_package

    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    draft = tmp_path / "patent-draft"
    draft.mkdir()
    pdf = _pdf(draft / "source.pdf", "Scanned patent placeholder")
    source_hash = hashlib.sha256(pdf.read_bytes()).hexdigest()
    page_texts = (
        "本页公开端基官能化溶聚丁苯橡胶及白炭黑复合材料的制备方法、配方与测试条件。",
        "实施例显示该材料能够改善白炭黑分散，并给出拉伸强度和动态力学性能数据。",
    )
    full_text = "\n\n".join(
        f"<!-- PDF_PAGE:{index} -->\n\n{text * 12}"
        for index, text in enumerate(page_texts, 1)
    )
    (draft / "full_text.md").write_text(full_text, encoding="utf-8")
    extraction = {
        "source_path": str(pdf),
        "source_sha256": source_hash,
        "publication_number": "CN123456789A",
        "source_language": "zh",
        "page_count": 2,
        "pages": [
            {
                "page_number": 1,
                "text": page_texts[0],
                "method": "ocr",
                "confidence": 0.99,
                "corrections": ["ocr_glyph:环已烷->环己烷"],
            },
            {
                "page_number": 2,
                "text": page_texts[1],
                "method": "direct",
                "confidence": 1.0,
                "corrections": [],
            },
        ],
        "full_text": full_text,
        "quality_status": "accepted",
        "ocr_page_count": 1,
        "unreadable_pages": [],
    }
    (draft / "extraction.json").write_text(
        json.dumps(extraction, ensure_ascii=False), encoding="utf-8"
    )
    facts = {
        "publication_number": "CN123456789A",
        "jurisdiction": "CN",
        "kind_code": "A",
        "application_number": "202610000001.0",
        "filing_date": "2026-01-02",
        "publication_date": "2026-07-23",
        "priority_claims": [],
        "applicants": ["示例大学"],
        "inventors": ["张三", "李四"],
        "classifications": ["C08L 9/06"],
    }
    (draft / "facts.json").write_text(
        json.dumps(facts, ensure_ascii=False), encoding="utf-8"
    )
    markdown_zh = """---
title: 端基官能化溶聚丁苯橡胶专利
author: 张三、李四
year: 2026
language: zh-CN
applicants:
  - 示例大学
inventors:
  - 张三
  - 李四
---
# PATENT-UP-001 专利摘要

该专利公开端基官能化溶聚丁苯橡胶的制备方法，并以逐页证据说明权利要求、实施例与测试结果。
"""
    markdown_en = """---
title: End-functionalized solution-polymerized styrene-butadiene rubber patent
author: Zhang San and Li Si
year: 2026
language: en
applicants:
  - Example University
inventors:
  - Zhang San
  - Li Si
---
# PATENT-UP-001 Patent Summary

The patent discloses a preparation method for end-functionalized solution-polymerized
styrene-butadiene rubber and links claims, examples, and results to page evidence.
"""

    record, package_dir, chunks = prepare_canonical_package(
        source_dir=draft,
        target_kb="patent",
        markdown_zh=markdown_zh,
        markdown_en=markdown_en,
        legacy_id="PATENT-UP-001",
        batch_root=batch,
        workspace=tmp_path / "workspace",
    )

    assert record["visible_id"] == "Patent-001"
    assert record["migration_batch_id"] == "batch"
    assert record["library"] == "patent"
    assert record["document_type"] == "patent"
    assert record["language"] == "zh"
    assert record["institution"] == "示例大学"
    assert record["patent"]["publication_number"] == "CN123456789A"
    assert record["patent"]["inventors"] == ["张三", "李四"]
    assert record["extraction"]["page_count"] == 2
    assert record["extraction"]["remediation"] == [
        {
            "page_number": 1,
            "method": "ocr",
            "confidence": 0.99,
            "corrections": ["ocr_glyph:环已烷->环己烷"],
        }
    ]
    assert (package_dir / "extraction.json").is_file()
    assert (package_dir / "facts.json").is_file()
    assert (package_dir / "full_text.md").read_text(encoding="utf-8") == full_text
    english_front = yaml.safe_load(
        (package_dir / "summary_en.md").read_text(encoding="utf-8").split("---", 2)[1]
    )
    assert english_front["applicants"] == ["Example University"]
    assert english_front["inventors"] == ["Zhang San", "Li Si"]
    assert all(chunk.visible_id == "Patent-001" for chunk in chunks)
    assert all(chunk.library == "patent" for chunk in chunks)


def test_generation_pointer_resolves_snapshot_without_touching_legacy_files(tmp_path):
    from scripts.canonical_library import (
        load_active_batch_pointer,
        resolve_active_index_paths,
        write_active_batch_pointer,
    )

    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    legacy = batch / "indexes"
    legacy.mkdir()
    legacy_lexical = legacy / "canonical_fts.sqlite3"
    legacy_lexical.write_bytes(b"legacy-index-must-not-change")
    generation = legacy / "generations" / "gen-test"
    generation.mkdir(parents=True)
    for filename in (
        "canonical_fts.sqlite3",
        "canonical_field.sqlite3",
        "evidence_records.jsonl",
        "index_manifest.json",
        "vector_runtime_manifest.json",
    ):
        (generation / filename).write_text("{}" if filename.endswith(".json") else "x", encoding="utf-8")
    vector = tmp_path / "vector-gen-test"
    vector.mkdir()
    pointer_path = tmp_path / "active_batch.json"

    write_active_batch_pointer(
        batch_id="batch-test",
        batch_root=batch,
        chroma_runtime_path=vector,
        index_generation_id="gen-test",
        index_generation_path=generation,
        path=pointer_path,
    )
    pointer = load_active_batch_pointer(pointer_path)
    paths = resolve_active_index_paths(
        pointer=pointer, batch_root=batch, require_exists=True
    )

    assert pointer["schema_version"] == 2
    assert paths["generation_id"] == "gen-test"
    assert paths["lexical"] == generation / "canonical_fts.sqlite3"
    assert paths["vector"] == vector
    assert legacy_lexical.read_bytes() == b"legacy-index-must-not-change"


def test_lexical_factory_switches_generation_without_closing_old_reader(
    monkeypatch, tmp_path
):
    import sqlite3
    import canonical_library as compatibility_library
    from scripts.utils import lexical_index

    def make_index(path: Path, visible_id: str):
        connection = sqlite3.connect(path)
        connection.execute("CREATE TABLE chunks (library TEXT, visible_id TEXT)")
        connection.execute(
            "INSERT INTO chunks(library, visible_id) VALUES ('journal', ?)",
            (visible_id,),
        )
        connection.commit()
        connection.close()

    first_path = tmp_path / "first.sqlite3"
    second_path = tmp_path / "second.sqlite3"
    make_index(first_path, "Journal-001")
    make_index(second_path, "Journal-002")
    current = {"path": first_path}
    monkeypatch.setattr(
        compatibility_library,
        "resolve_active_index_paths",
        lambda: {"lexical": current["path"]},
    )
    lexical_index._lexical_indexes.clear()

    first = lexical_index.get_lexical_index("v2")
    assert first.source_count("journal") == 1
    current["path"] = second_path
    second = lexical_index.get_lexical_index("v2")

    assert second is not first
    assert second.db_path == second_path
    assert first.source_count("journal") == 1


def test_commit_publishes_new_generation_while_old_sqlite_reader_stays_open(
    monkeypatch, tmp_path
):
    import hashlib
    import shutil
    import sqlite3
    from types import SimpleNamespace

    from scripts import canonical_ingestion, canonical_library
    from scripts import build_derived_index
    from scripts.build_canonical_indexes import CanonicalChunk

    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    indexes = batch / "indexes"
    indexes.mkdir()
    lexical = indexes / "canonical_fts.sqlite3"
    connection = sqlite3.connect(lexical)
    connection.execute(
        """CREATE TABLE chunks (
        chunk_id TEXT PRIMARY KEY, internal_id TEXT, visible_id TEXT, library TEXT,
        document_type TEXT, language TEXT, title TEXT, author TEXT, year INTEGER,
        page_number INTEGER, section TEXT, chunk_sequence INTEGER, content TEXT,
        content_sha256 TEXT, source_locator TEXT, package_path TEXT,
        migration_batch_id TEXT)"""
    )
    connection.execute(
        "CREATE VIRTUAL TABLE chunks_fts USING fts5(chunk_id, visible_id, title, author, content)"
    )
    connection.commit()
    connection.close()
    field = indexes / "canonical_field.sqlite3"
    sqlite3.connect(field).close()
    (indexes / "evidence_records.jsonl").write_text("", encoding="utf-8")
    (indexes / "vector_runtime_manifest.json").write_text("{}\n", encoding="utf-8")
    (indexes / "index_manifest.json").write_text(
        json.dumps(
            {
                "generated_at": "old",
                "chunk_count": 0,
                "chunk_counts": {},
                "document_counts": {},
                "lexical": {"chunks": 0, "fts_rows": 0},
                "field_counts": {},
                "vector_counts": {},
                "cold_vector_counts": {},
                "evidence_count": 0,
            }
        ),
        encoding="utf-8",
    )
    (batch / "manifest.json").write_text("[]\n", encoding="utf-8")
    vector = tmp_path / "vectors" / "chroma"
    vector.mkdir(parents=True)
    (vector / "chroma.sqlite3").write_bytes(b"old-vector")
    pointer_path = tmp_path / "active_batch.json"
    pointer_path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "batch_id": "batch-test",
                "root": str(batch),
                "registry_database": "test",
                "chroma_runtime_path": str(vector),
            }
        ),
        encoding="utf-8",
    )

    def load_pointer():
        return json.loads(pointer_path.read_text(encoding="utf-8"))

    monkeypatch.setattr(canonical_ingestion, "ACTIVE_BATCH_POINTER", pointer_path)
    monkeypatch.setattr(canonical_ingestion, "CACHE_ROOT", tmp_path / "cache")
    monkeypatch.setattr(canonical_ingestion, "RUNTIME_BACKUP_ROOT", tmp_path / "transactions")
    monkeypatch.setattr(canonical_ingestion, "load_active_batch_pointer", load_pointer)
    monkeypatch.setattr(
        canonical_ingestion,
        "resolve_active_batch_root",
        lambda require_exists=False: batch,
    )
    monkeypatch.setattr(
        canonical_ingestion,
        "resolve_active_index_paths",
        lambda **kwargs: canonical_library.resolve_active_index_paths(
            pointer=kwargs.get("pointer") or load_pointer(),
            batch_root=batch,
            require_exists=kwargs.get("require_exists", False),
        ),
    )

    def write_pointer(**kwargs):
        return canonical_library.write_active_batch_pointer(
            **kwargs, path=pointer_path
        )

    monkeypatch.setattr(canonical_ingestion, "write_active_batch_pointer", write_pointer)
    monkeypatch.setattr(
        canonical_ingestion,
        "refresh_batch_manifest",
        lambda _root: (batch / "manifest.json").write_text("[]\n", encoding="utf-8"),
    )

    content = "page-addressable SSBR evidence"
    chunk = CanonicalChunk(
        chunk_id="chunk-new",
        internal_id="internal-new",
        visible_id="Journal-001",
        library="journal",
        document_type="journal_article",
        language="en",
        title="New paper",
        author="Author",
        year=2026,
        page_number=1,
        section="Page 1",
        chunk_sequence=1,
        content=content,
        content_sha256=hashlib.sha256(content.encode()).hexdigest(),
        source_locator="journal/Journal-001/full_text.md#page=1",
        package_path=str(batch / "journal" / "Journal-001"),
        migration_batch_id="batch-test",
    )

    def prepare_package(**kwargs):
        package = Path(kwargs["workspace"]) / "journal" / "Journal-001"
        package.mkdir(parents=True)
        (package / "summary.md").write_text("# Journal-001\n", encoding="utf-8")
        record = {
            "schema_version": 1,
            "migration_batch_id": "batch-test",
            "internal_id": "internal-new",
            "visible_id": "Journal-001",
            "library": "journal",
            "document_type": "journal_article",
            "language": "en",
            "title": "New paper",
            "title_zh": "新论文",
            "title_en": "New paper",
            "author": "Author",
            "author_zh": "作者",
            "author_en": "Author",
            "year": 2026,
            "institution": "",
            "journal_name": "Journal",
            "doi": "10.0/test",
            "source_sha256": "a" * 64,
            "source_path": str(tmp_path / "paper.pdf"),
            "package_path": str(batch / "journal" / "Journal-001"),
            "package_relative_path": "journal/Journal-001",
            "quality_status": "accepted",
            "quality_score": 1.0,
            "aliases": [],
            "assets": [],
            "extraction": {},
        }
        return record, package, [chunk]

    service = SimpleNamespace(
        backend="test",
        local_model_name="test-model",
        model="test-model",
        embedding_signature=lambda: "test|model",
    )
    monkeypatch.setattr(canonical_ingestion, "prepare_canonical_package", prepare_package)
    monkeypatch.setattr(
        canonical_ingestion,
        "_generate_derived_for_staged_package",
        lambda package_dir, workspace, record=None: (
            record,
            {
                "result": {"file_count": 12},
                "validation": {"validation": {"file_count": 12}},
            },
        ),
    )
    monkeypatch.setattr(canonical_ingestion, "_embed_chunks", lambda _chunks: (service, [[0.1]]))
    monkeypatch.setattr(
        build_derived_index,
        "build_derived_index",
        lambda _root: {"section_count": 12, "generation_id": "derived-test"},
    )
    def prepare_field(original, candidate, _chunks):
        shutil.copy2(original, candidate)
        return 1

    monkeypatch.setattr(canonical_ingestion, "_prepare_field_candidate", prepare_field)
    monkeypatch.setattr(
        canonical_ingestion,
        "_prepare_vector_candidate",
        lambda current, candidate, *_args: (shutil.copytree(current, candidate) and {"journal": 1}),
    )
    monkeypatch.setattr(
        canonical_ingestion, "_verify_cold_vector_store", lambda _path: {"journal": 1}
    )
    monkeypatch.setattr(
        canonical_ingestion,
        "_vector_runtime_manifest",
        lambda path, counts, _service: {
            "runtime_path": str(path),
            "vector_counts": counts,
            "embedding_backend": "test",
            "embedding_model": "test-model",
            "embedding_signature": "test|model",
            "semantic_sha256": "b" * 64,
        },
    )

    class FakeEngine:
        def dispose(self):
            pass

    class FakeSession:
        def __init__(self, _engine):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def begin(self):
            return self

    monkeypatch.setattr(canonical_ingestion, "create_db_engine", lambda _url: FakeEngine())
    monkeypatch.setattr(canonical_ingestion, "Session", FakeSession)
    monkeypatch.setattr(
        canonical_ingestion,
        "register_document_revision",
        lambda *_args, **_kwargs: {"documents_created": 1, "evidence_created": 1},
    )

    old_reader = sqlite3.connect(
        f"{lexical.resolve().as_uri()}?mode=ro", uri=True
    )
    try:
        result = canonical_ingestion.commit_active_batch_upload(
            source_dir=tmp_path,
            target_kb="journal",
            markdown_zh="---\ntitle: 草稿\nlanguage: zh-CN\n---\n# 草稿\n\n中文草稿正文。\n",
            markdown_en="---\ntitle: Draft\nlanguage: en\n---\n# Draft\n\nEnglish draft body.\n",
            idempotency_key="draft-1",
        )
        pointer = load_pointer()
        active = canonical_library.resolve_active_index_paths(
            pointer=pointer, batch_root=batch, require_exists=True
        )
        new_reader = sqlite3.connect(active["lexical"])
        try:
            new_count = new_reader.execute("SELECT count(*) FROM chunks").fetchone()[0]
        finally:
            new_reader.close()

        assert result["doc_id"] == "Journal-001"
        assert pointer["index_generation_id"] == result["generation_id"]
        assert Path(active["lexical"]) != lexical
        assert old_reader.execute("SELECT count(*) FROM chunks").fetchone()[0] == 0
        assert new_count == 1
    finally:
        old_reader.close()
