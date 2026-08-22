from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

from scripts.patent_pipeline.models import PatentExtraction, PatentPage


def test_batch_ingestion_is_deterministic_resumable_and_stages_in_order(
    monkeypatch, tmp_path,
):
    from scripts import batch_ingest_patents

    source = tmp_path / "source"
    source.mkdir()
    for name in ("US20240000002A1.pdf", "CN20240000001A.pdf"):
        (source / name).write_bytes(name.encode())
    batch = tmp_path / "batch"
    for library in ("journal", "thesis", "patent"):
        (batch / library).mkdir(parents=True)
    work = tmp_path / "work"
    calls = {"extract": 0, "summarize": 0, "canonical": 0}

    def fake_extract(path, **_kwargs):
        calls["extract"] += 1
        pdf = Path(path)
        digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
        language = "zh" if pdf.stem.startswith("CN") else "en"
        text = (
            "本专利公开溶聚丁苯橡胶与白炭黑复合材料的实施例和测试结果。"
            if language == "zh"
            else "This patent discloses examples and test results for an SSBR and silica composite."
        )
        page = PatentPage(1, text * 20, "text_layer", 1.0)
        return PatentExtraction(
            source_path=str(pdf),
            source_sha256=digest,
            publication_number=pdf.stem,
            source_language=language,
            page_count=1,
            pages=(page,),
            full_text=f"<!-- PDF_PAGE:1 -->\n\n## PDF p.1\n\n{page.text}\n",
            quality_status="accepted",
            ocr_page_count=0,
            unreadable_pages=(),
        )

    def fake_summarize(output, extraction, *, visible_id, model):
        del model
        calls["summarize"] += 1
        facts = {
            "publication_number": extraction.publication_number,
            "jurisdiction": extraction.publication_number[:2],
            "kind_code": "A1",
            "source_language": extraction.source_language,
            "title_zh": "溶聚丁苯橡胶专利",
            "title_en": "Solution-polymerized styrene-butadiene rubber patent",
        }
        (output / "facts.json").write_text(
            json.dumps(facts, ensure_ascii=False), encoding="utf-8"
        )
        zh = f"""---
title: 溶聚丁苯橡胶专利
language: zh-CN
---
# {visible_id}

该专利摘要包含权利要求、实施例和逐页测试证据。[PDF p.1]
"""
        en = f"""---
title: Solution-polymerized styrene-butadiene rubber patent
language: en
---
# {visible_id}

This patent summary includes claims, examples, and page-addressable test evidence. [PDF p.1]
"""
        (output / "summary_zh.md").write_text(zh, encoding="utf-8")
        (output / "summary_en.md").write_text(en, encoding="utf-8")
        (output / "summary.md").write_text(zh, encoding="utf-8")
        return {
            "visible_id": visible_id,
            "publication_number": extraction.publication_number,
            "status": "generated",
            "model": "fake",
        }

    def fake_prepare(*, source_dir, target_kb, batch_root, workspace, **_kwargs):
        calls["canonical"] += 1
        target = Path(batch_root)
        sequence = len(list((target / "patent").glob("Patent-*"))) + 1
        visible_id = f"Patent-{sequence:03d}"
        package = Path(workspace) / target_kb / visible_id
        package.mkdir(parents=True, exist_ok=True)
        facts = json.loads((Path(source_dir) / "facts.json").read_text(encoding="utf-8"))
        record = {
            "visible_id": visible_id,
            "library": "patent",
            "document_type": "patent",
            "language": facts["source_language"],
            "patent": {"publication_number": facts["publication_number"]},
        }
        (package / "record.json").write_text(
            json.dumps(record), encoding="utf-8"
        )
        (package / "source.pdf").write_bytes((Path(source_dir) / "source.pdf").read_bytes())
        for name in (
            "facts.json",
            "extraction.json",
            "full_text.md",
            "summary_zh.md",
            "summary_en.md",
        ):
            (package / name).write_bytes((Path(source_dir) / name).read_bytes())
        return record, package, [SimpleNamespace(chunk_id=f"{visible_id}-1")]

    monkeypatch.setattr(batch_ingest_patents, "extract_patent", fake_extract)
    monkeypatch.setattr(batch_ingest_patents, "_summarize_one", fake_summarize)
    monkeypatch.setattr(
        batch_ingest_patents, "prepare_canonical_package", fake_prepare
    )

    first = batch_ingest_patents.run_batch(
        source_dir=source,
        work_root=work,
        batch_root=batch,
        workers=2,
    )
    second = batch_ingest_patents.run_batch(
        source_dir=source,
        work_root=work,
        batch_root=batch,
        workers=2,
    )

    assert first["document_count"] == second["document_count"] == 2
    assert [
        row["publication_number"] for row in first["documents"]
    ] == ["CN20240000001A", "US20240000002A1"]
    assert _publication(batch / "patent/Patent-001") == "CN20240000001A"
    assert _publication(batch / "patent/Patent-002") == "US20240000002A1"
    assert calls == {"extract": 2, "summarize": 4, "canonical": 2}


def _publication(package: Path) -> str:
    record = json.loads((package / "record.json").read_text(encoding="utf-8"))
    return record["patent"]["publication_number"]
