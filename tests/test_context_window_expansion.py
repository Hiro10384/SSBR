from __future__ import annotations

import sys
from pathlib import Path
from types import SimpleNamespace


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from rag_search import RAGSearchEngine
from rag_v2.models import RAGWorkflowRequest
from rag_v2.query_planner import SSBRQueryPlanner
from utils.lexical_index import LexicalIndex


def _index(tmp_path: Path) -> LexicalIndex:
    index = LexicalIndex(tmp_path / "lexical.sqlite")
    chunks = [
        ("a0", "Journal-001", "| Sample | Strength |", "2"),
        ("a1", "Journal-001", "| A1 | 22.8 MPa |", "2"),
        ("a2", "Journal-001", "| A2 | 21.4 MPa |", "2"),
        ("a3", "Journal-001", "| A3 | 20.2 MPa |", "2"),
        ("a4", "Journal-001", "Discussion text.", "3"),
        ("b0", "Journal-002", "Other document.", "2"),
        ("c0", "Journal-003", "Amino functionalization changes silica dispersion.", "1"),
        (
            "c1",
            "Journal-003",
            ("background filler text " * 180)
            + "Hydrogen bond interaction is the mechanism that improves silica dispersion and reduces the Payne effect.",
            "2",
        ),
    ]
    index.build_or_update(
        [
            {
                "id": chunk_id,
                "sample_id": sample_id,
                "content": content,
                "metadata": {
                    "chunk_id": chunk_id,
                    "qualified_id": f"journal::{sample_id}",
                    "source_type": "journal",
                    "source_file": f"journal/{sample_id}/full_text.md",
                    "document_title": sample_id,
                    "section_heading": "Results",
                    "page": page,
                    "table_id": f"table-{page}" if page == "2" else "",
                },
            }
            for chunk_id, sample_id, content, page in chunks
        ],
        force=True,
    )
    return index


def test_context_window_is_stable_and_never_crosses_document(tmp_path):
    rows = _index(tmp_path).context_window("a1", radius=1)

    assert [row["chunk_id"] for row in rows] == ["a0", "a1", "a2"]
    assert {row["internal_id"] for row in rows} == {"journal::Journal-001"}


def test_table_window_keeps_header_anchor_and_nearest_same_page_rows(tmp_path):
    rows = _index(tmp_path).context_window(
        "a1", radius=1, include_same_page=True, same_page_limit=4
    )

    assert [row["chunk_id"] for row in rows] == ["a0", "a1", "a2", "a3"]
    assert all(row["visible_id"] == "Journal-001" for row in rows)


def test_missing_anchor_returns_empty_window(tmp_path):
    assert _index(tmp_path).context_window("missing", radius=1) == []


def test_primed_context_window_does_not_requery_sqlite(monkeypatch, tmp_path):
    index = _index(tmp_path)
    summaries = [
        {
            "id": chunk_id,
            "sample_id": "Journal-001",
            "content": content,
            "metadata": {
                "chunk_id": chunk_id,
                "qualified_id": "journal::Journal-001",
                "page": "2",
                "section_heading": "Results",
            },
        }
        for chunk_id, content in (
            ("a0", "| Sample | Strength |"),
            ("a1", "| A1 | 22.8 MPa |"),
            ("a2", "| A2 | 21.4 MPa |"),
        )
    ]
    index.prime_context_rows(summaries)
    monkeypatch.setattr(
        index,
        "_connect",
        lambda: (_ for _ in ()).throw(AssertionError("hot path queried SQLite")),
    )

    rows = index.context_window("a1", radius=1)

    assert [row["chunk_id"] for row in rows] == ["a0", "a1", "a2"]


def test_search_engine_merges_window_into_clone_and_preserves_anchor(tmp_path):
    index = _index(tmp_path)
    anchor = SimpleNamespace(
        chunk_id="a1",
        content="| A1 | 22.8 MPa |",
        evidence_view="| A1 | 22.8 MPa |",
        metadata={"hit_chunk": "| A1 | 22.8 MPa |"},
    )
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="Journal-001 tensile strength 22.8 MPa",
            original_query="Journal-001 tensile strength 22.8 MPa",
            task_type="answer",
            top_k=3,
        )
    )
    engine = object.__new__(RAGSearchEngine)
    engine._lexical_index_v2 = index

    expanded = engine.expand_generation_context([anchor], plan)

    assert expanded[0] is not anchor
    assert anchor.content == "| A1 | 22.8 MPa |"
    assert expanded[0].content.startswith(anchor.content)
    assert "| Sample | Strength |" in expanded[0].content
    assert "| A2 | 21.4 MPa |" in expanded[0].content
    assert expanded[0].metadata["context_window_chunk_ids"] == ["a0", "a1", "a2", "a3"]
    assert expanded[0].metadata["context_expansion_applied"] is True


def test_search_engine_falls_back_to_original_anchor_when_index_is_unavailable():
    anchor = SimpleNamespace(
        chunk_id="a1",
        content="anchor",
        evidence_view="anchor",
        metadata={},
    )
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="Journal-001 tensile strength",
            original_query="Journal-001 tensile strength",
            task_type="answer",
            top_k=3,
        )
    )
    engine = object.__new__(RAGSearchEngine)
    engine._lexical_index_v2 = None

    expanded = engine.expand_generation_context([anchor], plan)

    assert expanded == [anchor]
    assert engine.last_context_expansion_diagnostics["errors"] == []


def test_long_neighbor_keeps_query_relevant_tail_inside_ordinary_budget(tmp_path):
    index = _index(tmp_path)
    anchor = SimpleNamespace(
        chunk_id="c0",
        content="Amino functionalization changes silica dispersion.",
        evidence_view="Amino functionalization changes silica dispersion.",
        metadata={"hit_chunk": "Amino functionalization changes silica dispersion."},
    )
    plan = SSBRQueryPlanner().plan(
        RAGWorkflowRequest(
            query="How does Journal-003 amino interaction change silica dispersion and Payne effect?",
            original_query="How does Journal-003 amino interaction change silica dispersion and Payne effect?",
            task_type="answer",
            top_k=3,
        )
    )
    engine = object.__new__(RAGSearchEngine)
    engine._lexical_index_v2 = index

    expanded = engine.expand_generation_context([anchor], plan)

    assert len(expanded[0].content) <= 1800
    assert "Hydrogen bond interaction is the mechanism" in expanded[0].content
    assert expanded[0].metadata["context_window_focus_applied"] is True
