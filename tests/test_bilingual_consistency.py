import json

from scripts import bilingual_consistency
from scripts import canonical_library


def test_localized_front_matter_fields_are_not_identity_mismatches():
    chinese = {
        "internal_id": "internal-1",
        "visible_id": "Patent-001",
        "library": "patent",
        "document_type": "patent",
        "language": "zh",
        "year": 2024,
        "doi": "",
        "quality_status": "accepted",
        "migration_batch_id": "batch-1",
        "title": "中文标题",
        "author": "中文发明人",
        "applicants": ["中文申请人"],
        "inventors": ["中文发明人"],
        "summary_locale": "zh-CN",
    }
    english = {
        **chinese,
        "title": "English title",
        "author": "English inventor",
        "applicants": ["English applicant"],
        "inventors": ["English inventor"],
        "summary_locale": "en",
    }

    assert bilingual_consistency._mismatched_fields(
        chinese,
        english,
        bilingual_consistency.CROSS_LOCALE_IDENTITY_FIELDS,
    ) == []


def test_identifier_history_is_excluded_from_primary_alias_checks():
    body = (
        "Primary content with Patent-001.\n\n"
        "## Numbering History\n\n"
        "- Legacy ID: OLD-001\n"
    )

    assert "OLD-001" not in bilingual_consistency._body_without_identifier_history(body)


def test_json_report_uses_json_format(monkeypatch, tmp_path):
    rows = [{"visible_id": "Patent-001", "status": "pass"}]
    summary = {"valid": True, "record_count": 1}
    monkeypatch.setattr(
        bilingual_consistency,
        "audit_bilingual_batch",
        lambda _root: (rows, summary),
    )
    output = tmp_path / "report.json"

    result = bilingual_consistency.write_report(tmp_path, output)

    assert result["valid"] is True
    assert json.loads(output.read_text(encoding="utf-8")) == {
        "summary": summary,
        "rows": rows,
    }


def test_active_batch_uses_generation_lexical_index(monkeypatch, tmp_path):
    batch_root = tmp_path / "batch"
    fixed = batch_root / "indexes" / "canonical_fts.sqlite3"
    generation = batch_root / "indexes" / "generations" / "gen-1"
    lexical = generation / "canonical_fts.sqlite3"
    fixed.parent.mkdir(parents=True)
    generation.mkdir(parents=True)
    fixed.touch()
    lexical.touch()

    monkeypatch.setattr(
        canonical_library,
        "load_active_batch_pointer",
        lambda: {
            "root": str(batch_root),
            "index_generation_id": "gen-1",
            "index_generation_path": str(generation),
        },
    )
    monkeypatch.setattr(
        canonical_library,
        "resolve_active_index_paths",
        lambda **_kwargs: {"lexical": lexical},
    )

    assert bilingual_consistency._resolve_lexical_index(batch_root) == lexical.resolve()


def test_inactive_batch_uses_fixed_lexical_index(monkeypatch, tmp_path):
    batch_root = tmp_path / "batch"
    fixed = batch_root / "indexes" / "canonical_fts.sqlite3"
    fixed.parent.mkdir(parents=True)
    fixed.touch()
    monkeypatch.setattr(
        canonical_library,
        "load_active_batch_pointer",
        lambda: {"root": str(tmp_path / "other-batch")},
    )

    assert bilingual_consistency._resolve_lexical_index(batch_root) == fixed.resolve()
