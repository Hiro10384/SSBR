import json
from pathlib import Path
from types import SimpleNamespace

import chromadb
from chromadb.config import Settings

from scripts import build_canonical_indexes
from scripts.build_canonical_indexes import (
    build_external_vector_indexes,
    build_indexes,
    chroma_semantic_sha256,
    load_canonical_chunks,
    vector_file_hash_policy,
)


def _package(root: Path, library: str, visible_id: str, *, status: str = "accepted") -> Path:
    package = root / library / visible_id
    package.mkdir(parents=True)
    record = {
        "migration_batch_id": "batch-test",
        "internal_id": f"uuid-{visible_id}",
        "visible_id": visible_id if status == "accepted" else None,
        "library": library,
        "document_type": "journal_article" if library == "journal" else library,
        "language": "en",
        "title": f"Title {visible_id}",
        "author": "Author",
        "year": 2020,
        "quality_status": status,
        "package_relative_path": f"{library}/{visible_id}",
    }
    (package / "record.json").write_text(json.dumps(record), encoding="utf-8")
    (package / "full_text.md").write_text(
        "<!-- PDF_PAGE:1 -->\n\n## PDF p.1\n\nFirst page evidence.\n\n"
        "<!-- PDF_PAGE:2 -->\n\n## PDF p.2\n\nSecond page evidence.",
        encoding="utf-8",
    )
    (package / "INDEX.md").write_text("must never be indexed", encoding="utf-8")
    return package


def test_canonical_chunk_loader_indexes_only_accepted_full_text(tmp_path: Path):
    root = tmp_path / "batch"
    _package(root, "journal", "Journal-001")
    quarantine = root / "quarantine" / "bad"
    quarantine.mkdir(parents=True)
    (quarantine / "record.json").write_text(
        json.dumps({"quality_status": "quarantined", "visible_id": None}), encoding="utf-8"
    )
    (quarantine / "full_text.md").write_text("quarantined text", encoding="utf-8")

    chunks = load_canonical_chunks(root, max_chunk_chars=6000)

    assert [chunk.chunk_id for chunk in chunks] == [
        "Journal-001::p0001::c00",
        "Journal-001::p0002::c00",
    ]
    assert {chunk.page_number for chunk in chunks} == {1, 2}
    assert all(chunk.library == "journal" for chunk in chunks)
    assert all("INDEX" not in chunk.content for chunk in chunks)
    assert all(chunk.source_locator.endswith(f"#PDF_PAGE:{chunk.page_number}") for chunk in chunks)


def test_index_publish_is_atomic_and_refreshes_batch_manifest(tmp_path: Path):
    root = tmp_path / "batch"
    _package(root, "journal", "Journal-001")

    report = build_indexes(root, skip_vectors=True)

    assert not (root / ".indexes.building").exists()
    assert (root / "indexes" / "canonical_fts.sqlite3").is_file()
    assert (root / "indexes" / "canonical_field.sqlite3").is_file()
    assert (root / "indexes" / "evidence_records.jsonl").is_file()
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    manifest_paths = {item["path"] for item in manifest}
    assert "indexes/canonical_fts.sqlite3" in manifest_paths
    assert "indexes/canonical_field.sqlite3" in manifest_paths
    assert "indexes/evidence_records.jsonl" in manifest_paths
    assert report["chunk_count"] == 2
    assert report["manifest_file_count"] == len(manifest)


def test_external_vector_publish_records_verified_counts_in_index_manifest(
    monkeypatch,
    tmp_path: Path,
):
    root = tmp_path / "batch"
    indexes = root / "indexes"
    indexes.mkdir(parents=True)
    (indexes / "index_manifest.json").write_text(
        json.dumps(
            {
                "chunk_counts": {"journal": 1, "patent": 1},
                "vector_counts": {},
                "cold_vector_counts": {},
            }
        ),
        encoding="utf-8",
    )
    chunks = [
        SimpleNamespace(library="journal"),
        SimpleNamespace(library="patent"),
    ]
    expected_counts = {"journal": 1, "patent": 1}

    def build_vectors(_chunks, output, *, upsert_batch_size):
        assert upsert_batch_size == 8
        output.mkdir(parents=True)
        (output / "chroma.sqlite3").write_bytes(b"test-vector-store")
        return expected_counts

    embedding = SimpleNamespace(
        backend="dashscope",
        model="text-embedding-v4",
        local_model_name="",
        embedding_signature=lambda: "dashscope|text-embedding-v4",
    )
    monkeypatch.setattr(build_canonical_indexes, "load_canonical_chunks", lambda _root: chunks)
    monkeypatch.setattr(build_canonical_indexes, "build_vector_indexes", build_vectors)
    monkeypatch.setattr(
        build_canonical_indexes,
        "_verify_cold_vector_store",
        lambda _path: expected_counts,
    )
    monkeypatch.setattr(
        build_canonical_indexes,
        "chroma_semantic_sha256",
        lambda _path: "semantic-hash",
    )
    monkeypatch.setattr(
        build_canonical_indexes,
        "get_embedding_service",
        lambda: embedding,
    )

    build_external_vector_indexes(
        root,
        tmp_path / "runtime-vector",
        vector_batch_size=8,
    )

    manifest = json.loads(
        (indexes / "index_manifest.json").read_text(encoding="utf-8")
    )
    assert manifest["vector_counts"] == expected_counts
    assert manifest["cold_vector_counts"] == expected_counts


def test_chroma_semantic_hash_covers_vectors_and_ignores_cold_open_housekeeping(
    tmp_path: Path,
):
    path = tmp_path / "chroma"
    client = chromadb.PersistentClient(
        path=str(path),
        settings=Settings(anonymized_telemetry=False, allow_reset=False),
    )
    try:
        for index, (library, collection_name) in enumerate(
            build_canonical_indexes.COLLECTIONS.items()
        ):
            collection = client.get_or_create_collection(collection_name)
            collection.upsert(
                ids=[f"{library}-chunk"],
                embeddings=[[float(index + 1), float(index + 2)]],
                documents=[f"{library} evidence"],
                metadatas=[{"library": library, "visible_id": f"{library}-001"}],
            )
    finally:
        client.close()

    first = chroma_semantic_sha256(path)
    assert chroma_semantic_sha256(path) == first

    client = chromadb.PersistentClient(
        path=str(path),
        settings=Settings(anonymized_telemetry=False, allow_reset=False),
    )
    try:
        client.get_collection(
            build_canonical_indexes.COLLECTIONS["patent"]
        ).update(
            ids=["patent-chunk"],
            embeddings=[[30.0, 40.0]],
        )
    finally:
        client.close()

    assert chroma_semantic_sha256(path) != first


def test_mutable_chroma_housekeeping_files_use_semantic_validation():
    assert vector_file_hash_policy("chroma.sqlite3") == "semantic"
    assert vector_file_hash_policy("uuid/data_level0.bin") == "semantic"
    assert vector_file_hash_policy("uuid/length.bin") == "semantic"
    assert vector_file_hash_policy("uuid/header.bin") is None
