from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

import pytest
import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _journal_063_dir() -> Path:
    return _active_batch_root() / "journal" / "Journal-063"


def _active_batch_root() -> Path:
    active = json.loads(
        (PROJECT_ROOT / "knowledge_base" / "active_batch.json").read_text(encoding="utf-8")
    )
    root = Path(active["root"])
    if not root.exists():
        root = PROJECT_ROOT / "knowledge_base" / ".staging" / active["batch_id"]
    return root


def _journal_root() -> Path:
    return _journal_063_dir().parent


def _front_matter(markdown: str) -> dict:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", markdown, flags=re.DOTALL)
    assert match, "English summary must include YAML front matter"
    return yaml.safe_load(match.group(1)) or {}


def test_journal_063_english_detail_contains_actionable_evidence() -> None:
    summary_path = _journal_063_dir() / "summary_en.md"
    summary = summary_path.read_text(encoding="utf-8")

    assert len(summary) > 8_000
    assert "## Canonical record" not in summary
    assert "This record was rebuilt" not in summary
    assert "Investigation of Rheological, Mechanical, and Viscoelastic Properties" in summary
    assert "## Material Systems and Experimental Design" in summary
    assert "## Key Experimental Findings" in summary
    assert "## Evidence-backed Guidance for Improving Silica Dispersion" in summary
    assert "15–17.5 vol.%" in summary
    assert "PDF p.10" in summary


def test_journal_063_summary_asset_metadata_matches_file() -> None:
    journal_dir = _journal_063_dir()
    summary_bytes = (journal_dir / "summary_en.md").read_bytes()
    record = json.loads((journal_dir / "record.json").read_text(encoding="utf-8"))
    summary_asset = next(
        asset for asset in record["assets"] if asset["relative_path"] == "summary_en.md"
    )

    assert summary_asset["source_sha256"] == hashlib.sha256(summary_bytes).hexdigest()
    assert summary_asset["metadata"]["size_bytes"] == len(summary_bytes)


@pytest.mark.parametrize("number", range(52, 66))
def test_recent_english_journal_details_are_complete_and_english_only(number: int) -> None:
    journal_dir = _journal_root() / f"Journal-{number:03d}"
    summary_path = journal_dir / "summary_en.md"
    summary = summary_path.read_text(encoding="utf-8")
    metadata = _front_matter(summary)

    assert len(summary) > 2_500
    assert "## Canonical record" not in summary
    assert "This record was rebuilt from the original PDF" not in summary
    assert metadata.get("language") == "en"
    assert not re.search(r"[\u3400-\u9fff]", str(metadata.get("title") or ""))
    assert not re.search(r"[\u3400-\u9fff]", summary)

    summary_bytes = summary_path.read_bytes()
    record = json.loads((journal_dir / "record.json").read_text(encoding="utf-8"))
    summary_asset = next(
        asset for asset in record["assets"] if asset["relative_path"] == "summary_en.md"
    )
    assert summary_asset["source_sha256"] == hashlib.sha256(summary_bytes).hexdigest()
    assert summary_asset["metadata"]["size_bytes"] == len(summary_bytes)


def test_all_accepted_english_summaries_contain_no_chinese_display_text() -> None:
    batch_root = _active_batch_root()
    failures: dict[str, list[str]] = {}
    for library, package_pattern in (
        ("journal", "Journal-*"),
        ("thesis", "Thesis-*"),
        ("patent", "Patent-*"),
    ):
        for package_dir in sorted((batch_root / library).glob(package_pattern)):
            summary_path = package_dir / "summary_en.md"
            summary = summary_path.read_text(encoding="utf-8")
            matches = sorted(set(re.findall(r"[\u3400-\u9fff]+", summary)))
            if matches:
                failures[package_dir.name] = matches[:10]

            record = json.loads((package_dir / "record.json").read_text(encoding="utf-8"))
            summary_asset = next(
                asset for asset in record["assets"] if asset["relative_path"] == "summary_en.md"
            )
            summary_bytes = summary_path.read_bytes()
            assert summary_asset["source_sha256"] == hashlib.sha256(summary_bytes).hexdigest()
            assert summary_asset["metadata"]["size_bytes"] == len(summary_bytes)

    assert failures == {}


def test_all_chinese_journal_summaries_have_localized_titles() -> None:
    failures: dict[str, str] = {}
    for summary_path in sorted(_journal_root().glob("Journal-*/summary.md")):
        metadata = _front_matter(summary_path.read_text(encoding="utf-8"))
        title = str(metadata.get("title") or "").strip()
        is_placeholder = bool(re.search(r"综合(?:档案|概况)$", title))
        if not re.search(r"[\u3400-\u9fff]", title) or is_placeholder:
            failures[summary_path.parent.name] = title

        localized_path = summary_path.parent / "summary_zh.md"
        localized_metadata = _front_matter(localized_path.read_text(encoding="utf-8"))
        assert localized_metadata.get("title") == title

        record = json.loads((summary_path.parent / "record.json").read_text(encoding="utf-8"))
        for path in (summary_path, localized_path):
            content = path.read_bytes()
            asset = next(
                item for item in record["assets"] if item["relative_path"] == path.name
            )
            assert asset["source_sha256"] == hashlib.sha256(content).hexdigest()
            assert asset["metadata"]["size_bytes"] == len(content)

    assert failures == {}
