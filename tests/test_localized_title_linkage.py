from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from demo.data_formatter import format_result_for_display
from scripts.models import RankedResult
from scripts.qa_engine import QAEngine, QAEngineConfig
from scripts.rag_v2.graded_output import _short_comparison_source
from scripts.rag_v2.presentation import readable_reference


CHINESE_TITLE = "白炭黑-橡胶相互作用对白炭黑填充改性溶聚丁苯橡胶(M-S-SBRs)粘弹行为的贡献"
ENGLISH_TITLE = (
    "Contribution of Silica-Rubber Interactions on the Viscoelastic Behaviors of "
    "Modified Solution-Polymerized Styrene-Butadiene Rubbers (M-S-SBRs) Filled with Silica"
)


def _canonical_batch(tmp_path: Path) -> Path:
    for library in ("journal", "thesis", "patent"):
        (tmp_path / library).mkdir(parents=True)
    document_dir = tmp_path / "journal" / "Journal-065"
    document_dir.mkdir()
    (document_dir / "summary_zh.md").write_text(
        f"---\nvisible_id: Journal-065\ntitle: \"{CHINESE_TITLE}\"\n---\n# {CHINESE_TITLE}\n",
        encoding="utf-8",
    )
    (document_dir / "summary_en.md").write_text(
        f"---\nvisible_id: Journal-065\ntitle: \"{ENGLISH_TITLE}\"\n---\n# {ENGLISH_TITLE}\n",
        encoding="utf-8",
    )
    return tmp_path


def _summary_content() -> str:
    return f"""---
visible_id: Journal-065
library: journal
language: zh-CN
title: "{CHINESE_TITLE}"
functionalization:
  type: filler_modification
  reagent: silica-rubber interaction
---
# {CHINESE_TITLE}

## 一句话总结

该研究讨论白炭黑分散和橡胶-填料相互作用。
"""


def test_chinese_recommendation_uses_localized_summary_title_over_index_title() -> None:
    result = format_result_for_display(
        sample_id="Journal-065",
        similarity=0.91,
        summary_content=_summary_content(),
        index=1,
        query="改善白炭黑分散性",
        source_type="journal",
        source_label="期刊文献库",
        document_title=ENGLISH_TITLE,
    )

    assert result.document_title == CHINESE_TITLE
    assert ENGLISH_TITLE not in result.document_title


def test_ordinary_qa_results_propagate_localized_title_to_prompt_and_ui(
    tmp_path: Path,
    monkeypatch,
) -> None:
    root = _canonical_batch(tmp_path)
    monkeypatch.setenv("SSBR_CANONICAL_BATCH_ROOT", str(root))
    ranked = RankedResult(
        sample_id="Journal-065",
        original_rank=1,
        rerank_score=0.91,
        final_rank=1,
        similarity=0.91,
        quality_score=1.0,
        content="retrieved English chunk",
        source_type="journal",
        source_label="期刊文献库",
        document_title=ENGLISH_TITLE,
        metadata={"document_title": ENGLISH_TITLE, "visible_id": "Journal-065"},
    )
    engine = QAEngine(config=QAEngineConfig(locale="zh", enable_rerank=False))

    title_only = engine._localized_result_titles([ranked])[0]
    assert title_only.document_title == CHINESE_TITLE
    assert title_only.content == ranked.content
    assert title_only.final_rank == ranked.final_rank
    assert title_only.similarity == ranked.similarity

    localized = engine._generation_results_from_canonical_summaries(
        [ranked],
        "改善白炭黑分散性",
    )[0]

    assert localized.document_title == CHINESE_TITLE
    assert localized.metadata["document_title"] == CHINESE_TITLE
    assert localized.metadata["original_document_title"] == ENGLISH_TITLE


def test_citations_and_comparison_sources_follow_locale_without_cross_language_leakage(
    tmp_path: Path,
    monkeypatch,
) -> None:
    root = _canonical_batch(tmp_path)
    monkeypatch.setenv("SSBR_CANONICAL_BATCH_ROOT", str(root))
    item = SimpleNamespace(
        qualified_id="journal::Journal-065",
        source_type="journal",
        page="p. 3",
        metadata={
            "visible_id": "Journal-065",
            "source_type": "journal",
            "document_title": ENGLISH_TITLE,
        },
    )

    zh_reference = readable_reference(item, locale="zh")
    en_reference = readable_reference(item, locale="en")
    zh_comparison_source = _short_comparison_source(item, locale="zh")

    assert CHINESE_TITLE in zh_reference
    assert ENGLISH_TITLE not in zh_reference
    assert ENGLISH_TITLE in en_reference
    assert CHINESE_TITLE not in en_reference
    assert CHINESE_TITLE[:24] in zh_comparison_source
    assert ENGLISH_TITLE not in zh_comparison_source
