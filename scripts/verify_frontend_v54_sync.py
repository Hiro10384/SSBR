"""Audit the bilingual frontends against the accepted V54 runtime contract.

This command is intentionally read-only.  It reports only non-secret runtime
settings and source-contract checks; API keys and provider credentials are
never loaded into the report.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


PUBLIC_URL = "http://localhost:7870"
SAFE_RUNTIME_SETTINGS = {
    "OPENAI_MODEL": "qwen3.8-max",
    "LLM_STREAM": "true",
    "LLM_THINKING_BUDGET": "4096",
    "QA_ANSWER_THINKING_BUDGET": "4096",
    "LLM_ENABLE_FALLBACK": "false",
    "RAG_UI_ENABLE_RERANK": "true",
    "RAG_WORKFLOW_VERSION": "v2",
    "HF_HOME": ".cache/huggingface",
    "LOCAL_EMBEDDING_MODEL": "BAAI/bge-small-zh-v1.5",
    "RERANK_MODEL": "BAAI/bge-reranker-base",
    "RERANK_DEVICE": "auto",
}

LANGUAGE_RERANK_SETTINGS = {
    "zh": {
        "RERANK_MAX_LENGTH": "512",
        "RERANK_BATCH_SIZE": "32",
        "RERANK_MAX_DOCUMENT_CHARS": "3200",
    },
    "en": {
        # These are the language-tuned settings used by the accepted V54
        # English evaluation.  They retain the full bge-reranker-base model;
        # only its English CPU inference budget differs from Chinese.
        "RERANK_MAX_LENGTH": "192",
        "RERANK_BATCH_SIZE": "8",
        "RERANK_MAX_DOCUMENT_CHARS": "1800",
    },
}


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def _env(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw_line in _read(path).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _local_model_snapshot(root: Path, model_id: str) -> tuple[bool, str]:
    """Check that a project-local Hugging Face snapshot is complete enough to load offline."""

    model_dir = (
        root
        / ".cache"
        / "huggingface"
        / "hub"
        / f"models--{model_id.replace('/', '--')}"
        / "snapshots"
    )
    if not model_dir.is_dir():
        return False, f"missing snapshot directory: {model_dir}"
    snapshots = sorted(path for path in model_dir.iterdir() if path.is_dir())
    for snapshot in snapshots:
        has_config = (snapshot / "config.json").is_file()
        has_weights = any(
            (snapshot / name).is_file()
            for name in ("model.safetensors", "pytorch_model.bin")
        )
        has_tokenizer = any(
            (snapshot / name).is_file()
            for name in ("tokenizer.json", "sentencepiece.bpe.model", "vocab.txt")
        )
        if has_config and has_weights and has_tokenizer:
            return True, f"complete local snapshot: {snapshot.name}"
    return False, f"no complete local snapshot under {model_dir}"


def _active_browser_inventory(
    root: Path,
    env_values: dict[str, str],
    language: str,
) -> tuple[bool, str]:
    """Verify that the database browser exposes every active canonical record.

    The vector index can remain healthy even when an environment override sends
    the document browser to a legacy directory.  Resolve the same three source
    roots used by ``kb_database`` and compare their localized summaries with the
    immutable active lexical generation.
    """

    pointer_path = root / "knowledge_base" / "active_batch.json"
    try:
        pointer = json.loads(_read(pointer_path))
        batch_root = Path(str(pointer["root"]))
        if not batch_root.is_absolute():
            batch_root = root / batch_root
        generation_root = Path(str(pointer["index_generation_path"]))
        if not generation_root.is_absolute():
            generation_root = root / generation_root
        lexical_path = generation_root / "canonical_fts.sqlite3"
        connection = sqlite3.connect(
            f"{lexical_path.resolve().as_uri()}?mode=ro",
            uri=True,
            timeout=10,
        )
        try:
            rows = connection.execute(
                "SELECT library, visible_id FROM chunks "
                "WHERE library IN ('journal', 'thesis', 'patent') "
                "GROUP BY library, visible_id"
            ).fetchall()
        finally:
            connection.close()
    except (KeyError, OSError, ValueError, json.JSONDecodeError, sqlite3.Error) as exc:
        return False, f"active canonical inventory unavailable: {exc}"

    active_ids: dict[str, set[str]] = {
        "journal": set(),
        "thesis": set(),
        "patent": set(),
    }
    for library, visible_id in rows:
        if library in active_ids:
            active_ids[library].add(str(visible_id))

    summary_name = "summary_en.md" if language == "en" else "summary.md"
    visible_total = 0
    expected_total = 0
    path_matches = True
    library_details: list[str] = []
    for library in ("journal", "thesis", "patent"):
        env_key = f"RAG_{library.upper()}_DIR"
        configured = env_values.get(env_key, "").strip()
        source_root = Path(configured) if configured else batch_root / library
        if not source_root.is_absolute():
            source_root = root / source_root
        expected_root = batch_root / library
        source_matches = source_root.resolve() == expected_root.resolve()
        path_matches = path_matches and source_matches
        expected = len(active_ids[library])
        visible = sum(
            (source_root / visible_id / summary_name).is_file()
            for visible_id in active_ids[library]
        )
        expected_total += expected
        visible_total += visible
        suffix = "active" if source_matches else f"legacy:{source_root}"
        library_details.append(f"{library}={visible}/{expected} ({suffix})")

    passed = (
        path_matches
        and expected_total > 0
        and visible_total == expected_total
        and all(active_ids.values())
    )
    return (
        passed,
        f"localized browser summaries {visible_total}/{expected_total}; "
        + "; ".join(library_details),
    )


def _check(checks: list[dict[str, Any]], name: str, passed: bool, detail: str) -> None:
    checks.append({"name": name, "passed": bool(passed), "detail": detail})


def _default_english_root(chinese_root: Path) -> Path:
    candidates = [
        path
        for path in chinese_root.parent.iterdir()
        if path.is_dir()
        and path.resolve() != chinese_root.resolve()
        and (path / "english_literature_kb").exists()
        and (path / "demo" / "app.py").exists()
    ]
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one English SSBR project, found {len(candidates)}")
    return candidates[0]


def audit_frontends(chinese_root: Path, english_root: Path) -> dict[str, Any]:
    """Return a non-secret requirement-by-requirement synchronization audit."""

    chinese_root = chinese_root.resolve()
    english_root = english_root.resolve()
    checks: list[dict[str, Any]] = []
    _check(
        checks,
        "project-local roots are distinct",
        chinese_root != english_root,
        "Chinese and English applications use separate project roots.",
    )

    for language, root in (("zh", chinese_root), ("en", english_root)):
        app_source = _read(root / "demo" / "app.py")
        env_values = _env(root / ".env")
        example_values = _env(root / ".env.example")

        inventory_ready, inventory_detail = _active_browser_inventory(
            root,
            env_values,
            language,
        )
        _check(
            checks,
            f"{language} active three-library browser inventory",
            inventory_ready,
            inventory_detail,
        )

        for key, expected in SAFE_RUNTIME_SETTINGS.items():
            actual = env_values.get(key)
            _check(
                checks,
                f"{language} active {key}",
                actual == expected,
                f"{key}={actual or '<missing>'}; expected {expected}",
            )
            example = example_values.get(key)
            _check(
                checks,
                f"{language} template {key}",
                example == expected,
                f"{key}={example or '<missing>'}; expected {expected}",
            )

        for key, expected in LANGUAGE_RERANK_SETTINGS[language].items():
            actual = env_values.get(key)
            _check(
                checks,
                f"{language} accepted V54 {key}",
                actual == expected,
                f"{key}={actual or '<missing>'}; expected accepted V54 value {expected}",
            )
            example = example_values.get(key)
            _check(
                checks,
                f"{language} template accepted V54 {key}",
                example == expected,
                f"{key}={example or '<missing>'}; expected accepted V54 value {expected}",
            )

        expected_default = (
            'UI_ENABLE_RERANK = env_bool("RAG_UI_ENABLE_RERANK", True)'
            if language == "zh"
            else 'UI_ENABLE_RERANK = _env_bool("RAG_UI_ENABLE_RERANK", True)'
        )
        _check(
            checks,
            f"{language} UI full-rerank default",
            expected_default in app_source,
            "The frontend defaults to the full reranked QA path.",
        )
        _check(
            checks,
            f"{language} project-local QA import",
            "from scripts.qa_engine import QAEngine, QAEngineConfig" in app_source,
            "The UI imports its project-local QA engine.",
        )
        task_calls = (
            "qa_engine.answer(",
            "qa_engine.synthesize(",
            "qa_engine.search_only(",
            "qa_engine.compare(",
            "qa_engine.design_formula(",
        )
        _check(
            checks,
            f"{language} complete frontend task routing",
            all(marker in app_source for marker in task_calls),
            "answer, synthesis, search, comparison, and formula routes are preserved.",
        )
        _check(
            checks,
            f"{language} judge remains evaluation-only",
            "deepseek-v4-pro-0813" not in app_source and "RAGAS_OPENAI_MODEL" not in app_source,
            "No RAGAS judge call is added to the user-facing frontend.",
        )

        for model_id in ("BAAI/bge-small-zh-v1.5", "BAAI/bge-reranker-base"):
            ready, detail = _local_model_snapshot(root, model_id)
            _check(
                checks,
                f"{language} project-local model asset {model_id}",
                ready,
                detail,
            )

        workflow_source = _read(root / "scripts" / "rag_v2" / "workflow.py")
        candidate_defaults = (
            re.search(
                r"RAG_GENERATION_CANDIDATE_TOP_K_ANSWER[\"'],\s*12",
                workflow_source,
            )
            is not None
            and re.search(
                r"RAG_GENERATION_CANDIDATE_TOP_K_SYNTHESIS[\"'],\s*24",
                workflow_source,
            )
            is not None
        )
        context_contract = all(
            marker in workflow_source
            for marker in ("max_items=20", "max_chars=24000", "select_evidence_context(")
        )
        _check(
            checks,
            f"{language} V54 candidate and context contract",
            candidate_defaults and context_contract,
            "12/24 internal candidates and 20-item/24,000-character selection are active.",
        )

        generator_source = _read(root / "scripts" / "answer_generator.py")
        _check(
            checks,
            f"{language} V54 answer-contract routing",
            "render_minimal_sufficient_answer(" in generator_source
            and "render_answer_obligation_prompt(" in generator_source
            and "selected_evidence_packets(" in generator_source,
            "The frontend generator uses selected evidence and the V54 answer contract.",
        )

    zh_contract = chinese_root / "scripts" / "rag_v2" / "answer_contract.py"
    en_contract = english_root / "scripts" / "rag_v2" / "answer_contract.py"
    zh_hash = _sha256(zh_contract)
    en_hash = _sha256(en_contract)
    _check(
        checks,
        "bilingual V54 answer-contract parity",
        zh_hash == en_hash,
        f"shared SHA-256={zh_hash if zh_hash == en_hash else 'mismatch'}",
    )
    zh_ingestion = chinese_root / "scripts" / "utils" / "rag_ingestion.py"
    en_ingestion = english_root / "scripts" / "utils" / "rag_ingestion.py"
    ingestion_parity = (
        zh_ingestion.is_file()
        and en_ingestion.is_file()
        and _sha256(zh_ingestion) == _sha256(en_ingestion)
    )
    _check(
        checks,
        "bilingual strict-ingestion compatibility parity",
        ingestion_parity,
        "Both project-local vector stores can load and rebuild strict RAG v2 caches.",
    )

    unified_source = _read(chinese_root / "demo" / "unified_app.py")
    _check(
        checks,
        "unified children use their project-local interpreters",
        "runtime_root = app_config.root" in unified_source
        and "[str(_python_for(runtime_root)), str(runtime_root / \"demo\" / \"app.py\")]"
        in unified_source,
        "Each managed child is launched from its own root and virtual environment.",
    )
    english_launcher = _read(english_root / "run_app.ps1")
    _check(
        checks,
        "English standalone launcher is project-local",
        "canonicalRoot" not in english_launcher
        and 'Join-Path $PSScriptRoot ".venv\\Scripts\\python.exe"' in english_launcher
        and 'Join-Path $PSScriptRoot "demo\\app.py"' in english_launcher,
        "Port 7862 no longer imports or executes the Chinese project.",
    )
    chinese_launcher = _read(chinese_root / "run_app.ps1")
    _check(
        checks,
        "latest public launcher remains unified",
        "run_unified_app.ps1" in chinese_launcher and "http://localhost:7870" in chinese_launcher,
        "The public URL and bilingual gateway remain unchanged.",
    )

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "public_url": PUBLIC_URL,
        "languages": ["zh", "en"],
        "generation_model": "qwen3.8-max",
        "judge_scope": "evaluation-only: deepseek-v4-pro-0813",
        "checks": checks,
        "passed": all(item["passed"] for item in checks),
    }


def write_report(report: dict[str, Any], output_dir: Path) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "frontend_v54_sync_audit.json"
    markdown_path = output_dir / "frontend_v54_sync_audit.md"
    json_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    status = "PASS" if report["passed"] else "FAIL"
    lines = [
        "# V54 bilingual frontend synchronization audit",
        "",
        f"- Status: **{status}**",
        f"- Public URL: `{report['public_url']}`",
        f"- Generation model: `{report['generation_model']}`",
        f"- Judge scope: `{report['judge_scope']}`",
        "",
        "| Check | Status | Evidence |",
        "|---|---:|---|",
    ]
    for item in report["checks"]:
        item_status = "PASS" if item["passed"] else "FAIL"
        detail = str(item["detail"]).replace("|", "\\|")
        lines.append(f"| {item['name']} | {item_status} | {detail} |")
    markdown_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"json": json_path, "markdown": markdown_path}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--chinese-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    parser.add_argument("--english-root", type=Path)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "evaluation"
        / "context_precision_recall_optimization_20260809"
        / "frontend_v54_runtime_sync_20260822",
    )
    args = parser.parse_args()
    english_root = args.english_root or _default_english_root(args.chinese_root.resolve())
    report = audit_frontends(args.chinese_root, english_root)
    artifacts = write_report(report, args.output_dir)
    print(f"Frontend V54 synchronization: {'PASS' if report['passed'] else 'FAIL'}")
    print(f"Checks: {sum(item['passed'] for item in report['checks'])}/{len(report['checks'])}")
    print(f"Report: {artifacts['markdown']}")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
