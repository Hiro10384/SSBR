from __future__ import annotations

import sqlite3
import sys
from pathlib import Path


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from models import RankedResult
from rag_search import RAGSearchEngine
from rag_v2.models import RAGWorkflowRequest
from rag_v2.query_planner import SSBRQueryPlanner
from utils.lexical_index import CanonicalLexicalIndex


def _index(tmp_path: Path) -> CanonicalLexicalIndex:
    path = tmp_path / "canonical.sqlite3"
    conn = sqlite3.connect(path)
    conn.executescript(
        """
        CREATE TABLE chunks (
            chunk_id TEXT PRIMARY KEY,
            internal_id TEXT NOT NULL,
            visible_id TEXT NOT NULL,
            library TEXT NOT NULL,
            document_type TEXT NOT NULL,
            language TEXT NOT NULL,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER,
            page_number INTEGER NOT NULL,
            section TEXT NOT NULL,
            chunk_sequence INTEGER NOT NULL,
            content TEXT NOT NULL,
            content_sha256 TEXT NOT NULL,
            source_locator TEXT NOT NULL,
            package_path TEXT NOT NULL,
            migration_batch_id TEXT NOT NULL
        );
        """
    )
    rows = [
        ("A::p0001::c00", "doc-a", "Journal-001", "journal", 1, 0, "Introduction text."),
        ("A::p0002::c00", "doc-a", "Journal-001", "journal", 2, 1, "| Sample | Strength |"),
        ("A::p0002::c01", "doc-a", "Journal-001", "journal", 2, 2, "| A1 | 22.8 MPa |"),
        ("A::p0002::c02", "doc-a", "Journal-001", "journal", 2, 3, "| A2 | 21.4 MPa |"),
        ("A::p0002::c03", "doc-a", "Journal-001", "journal", 2, 4, "| A3 | 20.2 MPa |"),
        ("A::p0003::c00", "doc-a", "Journal-001", "journal", 3, 5, "Discussion text."),
        ("B::p0002::c00", "doc-b", "Journal-002", "journal", 2, 2, "Other document."),
        ("C::p0001::c00", "doc-c", "Journal-003", "journal", 1, 0, "Amino functionalization changes silica dispersion."),
        (
            "C::p0002::c00",
            "doc-c",
            "Journal-003",
            "journal",
            2,
            1,
            ("background filler text " * 180)
            + "Hydrogen bond interaction is the mechanism that improves silica dispersion and reduces the Payne effect.",
        ),
    ]
    conn.executemany(
        """
        INSERT INTO chunks VALUES (
            ?, ?, ?, ?, 'paper', 'zh', 'title', 'author', 2026,
            ?, 'Results', ?, ?, 'sha', ?, 'package', 'batch'
        )
        """,
        [
            (*row[:6], row[6], f"journal/{row[2]}/full_text.md#PDF_PAGE:{row[4]}")
            for row in rows
        ],
    )
    conn.commit()
    conn.close()
    return CanonicalLexicalIndex(path)


def _ranked() -> RankedResult:
    content = "| A1 | 22.8 MPa |"
    return RankedResult(
        sample_id="Journal-001",
        original_rank=1,
        rerank_score=0.9,
        final_rank=1,
        similarity=0.9,
        quality_score=0.9,
        content=content,
        source_type="journal",
        source_label="journal",
        document_title="title",
        summary_path="journal/Journal-001/full_text.md",
        metadata={"hit_chunk": content},
        chunk_id="A::p0002::c01",
        section_heading="Results",
        evidence_view=content,
        final_score=0.9,
    )


def test_context_window_is_stable_and_never_crosses_document(tmp_path):
    index = _index(tmp_path)

    rows = index.context_window("A::p0002::c01", radius=1)

    assert [row["chunk_id"] for row in rows] == [
        "A::p0002::c00",
        "A::p0002::c01",
        "A::p0002::c02",
    ]
    assert {row["internal_id"] for row in rows} == {"doc-a"}


def test_table_window_keeps_header_anchor_and_nearest_same_page_rows(tmp_path):
    index = _index(tmp_path)

    rows = index.context_window(
        "A::p0002::c01",
        radius=1,
        include_same_page=True,
        same_page_limit=4,
    )

    assert [row["chunk_id"] for row in rows] == [
        "A::p0002::c00",
        "A::p0002::c01",
        "A::p0002::c02",
        "A::p0002::c03",
    ]
    assert all(row["visible_id"] == "Journal-001" for row in rows)


def test_missing_anchor_returns_empty_window(tmp_path):
    assert _index(tmp_path).context_window("missing", radius=1) == []


def test_search_engine_merges_window_into_clone_and_preserves_anchor(monkeypatch, tmp_path):
    index = _index(tmp_path)
    import rag_search as rag_search_module

    monkeypatch.setattr(rag_search_module, "get_lexical_index", lambda *_args: index)
    anchor = _ranked()
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="Journal-001 tensile strength 22.8 MPa",
            original_query="Journal-001 tensile strength 22.8 MPa",
            task_type="answer",
            top_k=3,
        )
    )
    engine = object.__new__(RAGSearchEngine)

    expanded = engine.expand_generation_context([anchor], plan)

    assert expanded[0] is not anchor
    assert anchor.content == "| A1 | 22.8 MPa |"
    assert expanded[0].content.startswith(anchor.content)
    assert "| Sample | Strength |" in expanded[0].content
    assert "| A2 | 21.4 MPa |" in expanded[0].content
    assert expanded[0].metadata["context_window_chunk_ids"] == [
        "A::p0002::c00",
        "A::p0002::c01",
        "A::p0002::c02",
        "A::p0002::c03",
    ]
    assert expanded[0].metadata["context_expansion_applied"] is True


def test_search_engine_falls_back_to_original_anchor_when_index_is_unavailable(monkeypatch):
    import rag_search as rag_search_module

    monkeypatch.setattr(
        rag_search_module,
        "get_lexical_index",
        lambda *_args: (_ for _ in ()).throw(FileNotFoundError("missing index")),
    )
    anchor = _ranked()
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="Journal-001 tensile strength",
            original_query="Journal-001 tensile strength",
            task_type="answer",
            top_k=3,
        )
    )
    engine = object.__new__(RAGSearchEngine)

    expanded = engine.expand_generation_context([anchor], plan)

    assert expanded == [anchor]
    assert engine.last_context_expansion_diagnostics["errors"] == ["missing index"]


def test_long_neighbor_keeps_query_relevant_tail_inside_ordinary_budget(monkeypatch, tmp_path):
    index = _index(tmp_path)
    import rag_search as rag_search_module

    monkeypatch.setattr(rag_search_module, "get_lexical_index", lambda *_args: index)
    anchor = _ranked()
    anchor.sample_id = "Journal-003"
    anchor.chunk_id = "C::p0001::c00"
    anchor.content = "Amino functionalization changes silica dispersion."
    anchor.evidence_view = anchor.content
    anchor.metadata = {"hit_chunk": anchor.content}
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="How does Journal-003 amino interaction change silica dispersion and Payne effect?",
            original_query="How does Journal-003 amino interaction change silica dispersion and Payne effect?",
            task_type="answer",
            top_k=3,
        )
    )
    engine = object.__new__(RAGSearchEngine)

    expanded = engine.expand_generation_context([anchor], plan)

    assert len(expanded[0].content) <= 1800
    assert "Hydrogen bond interaction is the mechanism" in expanded[0].content
    assert expanded[0].metadata["context_window_focus_applied"] is True
