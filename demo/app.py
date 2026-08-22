"""English Gradio UI for the standalone SSBR RAG recommendation system."""

from __future__ import annotations

import io
import os
import re
import sys
import threading
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple


if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).parent.parent
# The English application is a complete project-local runtime.  Keep imports
# inside this project so deployed code, tests, and the RAGAS-validated pipeline
# cannot drift apart because a sibling language project happens to exist.
for import_root in (PROJECT_ROOT / "scripts", PROJECT_ROOT):
    value = str(import_root)
    if value in sys.path:
        sys.path.remove(value)
    sys.path.insert(0, value)

os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")
os.environ.setdefault("SSBR_LOCALE", "en")

import gradio as gr

from scripts.models import AnswerType
from scripts.qa_engine import QAEngine, QAEngineConfig
from scripts.rag_search import RAGSearchEngine
from scripts.canonical_library import resolve_active_batch_root
from scripts.rag_v2.presentation import (
    build_confidence_profile,
    export_user_report,
    localize_known_terms_in_text,
    relevance_level_label,
    render_confidence_profile,
    render_evidence_status,
    safe_user_markdown,
    safe_user_text,
)
from demo.ui_contract import SHARED_CSS
from utils.display_language import sanitize_english_markdown


def _env_bool(name: str, default: bool = False) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


UI_ENABLE_RERANK = _env_bool("RAG_UI_ENABLE_RERANK", True)
UI_PRELOAD_CACHE = _env_bool("RAG_UI_PRELOAD_CACHE", True)
UI_PRELOAD_RERANKER = _env_bool("RAG_UI_PRELOAD_RERANKER", False)
UI_SHOW_QUERY_REWRITE = _env_bool("RAG_UI_SHOW_QUERY_REWRITE", False)
SSBR_ENABLE_DATABASE_PAGE = _env_bool("SSBR_ENABLE_DATABASE_PAGE", False)


print("Initializing English SSBR search engine...")
engine = RAGSearchEngine(use_cache=True)

print("Initializing English SSBR QA engine...")
qa_engine = QAEngine(
    config=QAEngineConfig(enable_rerank=UI_ENABLE_RERANK, enable_quality_scoring=True),
    search_engine=engine,
)

_cache_preloaded = False
_reranker_preloaded = False
_document_semantic_preload_started = False


def preload_cache() -> None:
    """Load the English vector cache once per process."""
    global _cache_preloaded
    if _cache_preloaded:
        return

    if not UI_PRELOAD_CACHE:
        print("Startup vector-cache preload disabled; queries will lazy-load the cache.")
        _cache_preloaded = True
        return

    print("Loading English vector cache...")
    start = time.time()
    try:
        updated = engine.ensure_cache()
        stats = engine.get_cache_stats()
        print(
            "English vector cache ready: "
            f"{stats.get('total_documents', 0)} vectors, updated {updated}, "
            f"{time.time() - start:.1f}s"
        )
    except Exception as exc:
        print(f"Vector cache load failed: {exc}")
    _cache_preloaded = True


def preload_document_semantic_async() -> None:
    """Warm ordinary-QA ranking in the background while the server starts."""
    global _document_semantic_preload_started
    if _document_semantic_preload_started or not engine.enable_document_semantic_rerank:
        return
    _document_semantic_preload_started = True

    def _warm() -> None:
        start = time.time()
        try:
            count = engine.preload_document_semantic_ranker()
            print(
                f"QA semantic ranker ready: {count} accepted documents, "
                f"{time.time() - start:.1f}s"
            )
        except Exception as exc:
            print(f"QA semantic ranker will lazy-load on first query: {exc}")

    threading.Thread(target=_warm, name="document-semantic-warmup", daemon=True).start()


def preload_reranker() -> None:
    """Optionally load the reranker model once per process."""
    global _reranker_preloaded
    if _reranker_preloaded or not qa_engine.config.enable_rerank:
        return
    if not UI_PRELOAD_RERANKER:
        print("Reranker preload disabled; first reranked query will lazy-load the model.")
        _reranker_preloaded = True
        return

    print("Loading reranker model...")
    start = time.time()
    try:
        qa_engine.reranker.warmup()
        print(f"Reranker ready in {time.time() - start:.1f}s")
    except Exception as exc:
        print(f"Reranker preload failed: {exc}")
    _reranker_preloaded = True


def _strip_yaml(text: str) -> str:
    return safe_user_markdown(sanitize_english_markdown(text), locale="en")


def _plain_snippet(text: str, limit: int = 360) -> str:
    body = _strip_yaml(text)
    body = re.sub(r"`{1,3}", "", body)
    body = re.sub(r"!\[[^\]]*\]\([^\)]*\)", "", body)
    body = re.sub(r"\[[^\]]+\]\([^\)]*\)", "", body)
    body = re.sub(r"[*_>#|]", " ", body)
    body = re.sub(r"\s+", " ", body).strip()
    body = safe_user_text(body, locale="en")
    return body[:limit] + ("..." if len(body) > limit else "")


def _title_for(sample_id: str, content: str) -> str:
    body = _strip_yaml(content)
    match = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
    return match.group(1).strip() if match else "Title unavailable"


def _localized_summary(sample_id: str, source_type: str) -> str:
    """Load English display text by canonical document ID without reranking it."""
    if source_type not in {"journal", "thesis", "patent"}:
        return ""
    path = resolve_active_batch_root(require_exists=True) / source_type / sample_id / "summary_en.md"
    try:
        return path.read_text(encoding="utf-8") if path.exists() else ""
    except OSError:
        return ""


def _item_from_result(result: Any, index: int) -> Dict[str, Any]:
    sample_id = getattr(result, "sample_id", f"Candidate {index}")
    source_type = str(getattr(result, "source_type", "journal") or "journal")
    localized_content = _localized_summary(sample_id, source_type)
    content = localized_content or getattr(result, "content", "") or engine.get_summary_content(sample_id) or ""
    similarity = float(getattr(result, "similarity", 0.0) or 0.0)
    quality = float(getattr(result, "quality_score", 0.0) or 0.0)
    rerank = getattr(result, "rerank_score", None)
    document_title = str(getattr(result, "document_title", "") or "").strip()
    title = _title_for(sample_id, content) if localized_content else (document_title or _title_for(sample_id, content))
    source_label = {
        "journal": "Journal Literature Database",
        "thesis": "Thesis Database",
        "patent": "Patent Database",
    }.get(source_type, "Knowledge-base literature")
    return {
        "index": index,
        "sample_id": sample_id,
        "title": safe_user_text(title, locale="en") or "Title unavailable",
        "source_label": source_label,
        "similarity": similarity,
        "quality": quality,
        "rerank": float(rerank) if rerank is not None else None,
        "content": content,
        "snippet": _plain_snippet(content),
    }


def _format_items(results: List[Any]) -> Tuple[str, List[Tuple[str, str]], List[Dict[str, Any]]]:
    items = [_item_from_result(result, index) for index, result in enumerate(results, 1)]
    if not items:
        return "*No matching schemes were found.*", [], []

    lines = [
        "| Rank | Literature or scheme | Source type | Document relevance | Evidence preview |",
        "|:--:|---|---|:--:|---|",
    ]
    choices: List[Tuple[str, str]] = []
    for item in items:
        choices.append((f"{item['index']}. {item['title']}", str(item["index"])))
        lines.append(
            "| {rank} | **{title}** | {source_type} | {relevance} | {snippet} |".format(
                rank=item["index"],
                title=item["title"].replace("|", "/"),
                source_type=item["source_label"],
                relevance=relevance_level_label(item["similarity"], "en"),
                snippet=item["snippet"].replace("|", "/"),
            )
        )
    return "\n".join(lines), choices, items


def _detail_for(selection: str, items: List[Dict[str, Any]]) -> str:
    if not selection or not items:
        return "*Select a scheme from the dropdown to inspect its English summary.*"
    try:
        index = int(selection.split(".", 1)[0])
    except Exception:
        return "*Select a valid scheme.*"

    for item in items:
        if item["index"] == index:
            return f"""## {item['title']}

**Source type**: {item['source_label']}

**Document relevance**: {relevance_level_label(item['similarity'], 'en')}

This indicator describes how closely the literature matches the question; it is distinct from answer evidence confidence.

---

{_strip_yaml(item['content'])}
"""
    return "*The selected scheme is no longer available in the current result set.*"


def _format_elapsed(total_time_ms: int) -> str:
    return f"{total_time_ms} ms" if total_time_ms < 1000 else f"{total_time_ms / 1000:.1f} s"


def _friendly_synthesis_text(
    response: Any,
    fallback_label: str,
    *,
    include_evidence_annotations: bool = True,
) -> str:
    text = sanitize_english_markdown(response.answer.answer_text or "")
    validation = response.post_generation_validation or {}
    if validation.get("validation_blocked") or text.startswith("Validation-blocked response:"):
        text = (
            f"**Evidence is insufficient for a definitive {fallback_label}.**\n\n"
            "Some candidate claims were not fully supported by the current evidence. "
            "They have been omitted, and only the supported boundary is shown below."
        )
    if include_evidence_annotations:
        report = getattr(response, "evidence_sufficiency", {}) or {}
        evidence_status = render_evidence_status(report, locale="en")
        if evidence_status:
            text = text.rstrip() + "\n\n" + evidence_status
        confidence = _confidence_profile_markdown(response)
        if confidence:
            text = text.rstrip() + "\n\n" + confidence
    return text


def _friendly_formula_text(response: Any) -> str:
    """Render only the formula answer; formula validation already repairs local defects."""
    return sanitize_english_markdown(response.answer.answer_text or "")


def _formula_evidence_summary(response: Any) -> str:
    """Return formula-decision status instead of legacy category coverage."""
    report = getattr(response, "evidence_sufficiency", {}) or {}
    if hasattr(report, "to_dict"):
        report = report.to_dict()
    decision = report.get("formula_decision_coverage", {}) if isinstance(report, dict) else {}
    validation = getattr(response, "post_generation_validation", {}) or {}
    if not validation:
        validation = getattr(getattr(response, "answer", None), "post_generation_validation", {}) or {}
    state = str(validation.get("formula_output_state") or "evidence_guidance")
    state_label = {
        "complete": "Complete evidence answer",
        "partially_repaired": "Unsupported claims removed; supported content retained",
        "evidence_guidance": "Limited evidence; validation candidate only",
        "no_evidence": "Limited evidence; validation candidate only",
    }.get(state, "Limited evidence; validation candidate only")
    target_count = sum(bool(decision.get(key)) for key in ("wet_grip", "rolling_resistance"))
    direct_sources = int(validation.get("direct_ssbr_source_count", 0) or 0)
    range_status = str(validation.get("range_derivation_status") or "unavailable")
    range_label = {
        "range": "observed literature range available",
        "anchor": "source anchor only",
        "unavailable": "no qualified parameter range",
    }.get(range_status, "no qualified parameter range")
    missing_labels = {
        "primary_route": "a coherent SSBR route",
        "filler_coupling": "a filler/coupling system",
        "wet_grip": "qualified wet-grip evidence",
        "rolling_resistance": "qualified rolling-resistance evidence",
        "parameter_values": "qualified formulation values",
        "process_conditions": "matched process/test conditions",
    }
    missing = list(validation.get("missing_decision_fields") or decision.get("missing") or [])
    boundary = (
        ", ".join(missing_labels.get(value, str(value).replace("_", " ")) for value in missing[:3])
        if missing
        else "retain source material, process, and test boundaries"
    )
    return (
        f"> **{state_label}** · Target coverage: {target_count}/2 · Direct SSBR sources: {direct_sources} · "
        f"Parameters: {range_label}.\n> **Main evidence boundary:** {boundary}."
    )


def _answer_type_label(answer_type: AnswerType) -> str:
    labels = {
        AnswerType.DIRECT: "High-relevance answer",
        AnswerType.REFERENCE: "Reference answer",
        AnswerType.GUIDANCE: "Guidance answer",
    }
    return labels.get(answer_type, "Answer")


def _confidence_label(value: Any) -> str:
    raw = getattr(value, "value", value)
    return str(raw).replace("_", " ").title()


def _confidence_profile_markdown(response: Any) -> str:
    metadata = getattr(response, "workflow_metadata", {}) or {}
    profile = metadata.get("confidence_profile") or {}
    if not profile:
        profile = build_confidence_profile(
            getattr(response, "evidence_pool", {}) or {},
            getattr(response, "evidence_sufficiency", {}) or {},
            getattr(response, "samples", []) or [],
        )
    return render_confidence_profile(profile, locale="en")


def _timing_line(total: int, search: int | None = None, generation: int | None = None) -> str:
    parts = []
    if search is not None:
        parts.append(f"Search {search} ms")
    if generation is not None:
        parts.append(f"Generation {generation} ms")
    parts.append(f"Total {total} ms")
    return " | ".join(parts)


def _query_rewrite_line(rewrite: Dict[str, Any] | None) -> str:
    if not UI_SHOW_QUERY_REWRITE or not rewrite:
        return ""
    question_type = str(rewrite.get("question_type") or "").replace("_", " ").strip()
    rewrite_strategy = str(rewrite.get("rewrite_strategy") or "").replace("_", " ").strip()
    expanded = str(rewrite.get("expanded_query") or "").strip()
    retrieval = str(rewrite.get("retrieval_query") or "").strip()
    status = str(rewrite.get("validation_status") or "").strip()
    if not any([question_type, rewrite_strategy, expanded, retrieval, status]):
        return ""
    if len(expanded) > 260:
        expanded = expanded[:257] + "..."
    if len(retrieval) > 260:
        retrieval = retrieval[:257] + "..."
    lines = ["", "", "### Query Understanding And Rewrite"]
    if question_type:
        lines.append(f"**Question type**: {question_type}")
    if rewrite_strategy:
        lines.append(f"**Rewrite strategy**: {rewrite_strategy}")
    if expanded:
        lines.append(f"**Expanded query**: {expanded}")
    if retrieval:
        lines.append(f"**Retrieval query**: {retrieval}")
    if status:
        lines.append(f"**Rewrite status**: {status}")
    return "\n\n".join(lines)


def search_and_answer(query: str, top_k: int = 3):
    preload_cache()
    if not query or not query.strip():
        return (
            "**Please enter a research question.**",
            "",
            gr.update(choices=[], value=None),
            "*No scheme selected.*",
            [],
            "",
        )

    try:
        response = qa_engine.answer(query=query, top_k=int(top_k), include_samples=True)
        answer = response.answer
        samples_md, choices, items = _format_items(response.samples)
        detail = _detail_for(choices[0][1], items) if choices else "*No scheme selected.*"
        stats = _timing_line(
            total=response.total_time_ms,
            search=response.search_time_ms,
            generation=response.generation_time_ms,
        )
        stats += _query_rewrite_line(response.retrieval_diagnostics.get("query_rewrite"))
        answer_md = f"""### {_answer_type_label(answer.answer_type)}

{sanitize_english_markdown(answer.answer_text)}

---

**Answer evidence confidence**: {_confidence_label(answer.confidence)}

{_confidence_profile_markdown(response)}
"""
        return (
            answer_md,
            samples_md,
            gr.update(choices=choices, value=choices[0][1] if choices else None),
            detail,
            items,
            stats,
        )
    except Exception as exc:
        print(f"Answer generation failed: {exc}")
        return (
            "**Answer generation is temporarily unavailable. Please try again later.**",
            "",
            gr.update(choices=[], value=None),
            "*No scheme selected.*",
            [],
            "",
        )


def search_only(query: str, top_k: int = 5):
    preload_cache()
    if not query or not query.strip():
        return (
            "*Use Search and Answer to generate an AI analysis.*",
            "**Please enter a research question.**",
            gr.update(choices=[], value=None),
            "*No scheme selected.*",
            [],
            "",
        )

    try:
        results = qa_engine.search_only(query=query, top_k=int(top_k))
        samples_md, choices, items = _format_items(results)
        detail = _detail_for(choices[0][1], items) if choices else "*No scheme selected.*"
        stats = f"Returned {len(items)} schemes."
        if qa_engine.last_query_rewrite is not None:
            stats += _query_rewrite_line(qa_engine.last_query_rewrite.to_dict())
        return (
            "*Use Search and Answer to generate an AI analysis.*",
            samples_md,
            gr.update(choices=choices, value=choices[0][1] if choices else None),
            detail,
            items,
            stats,
        )
    except Exception as exc:
        print(f"Search failed: {exc}")
        return (
            "*Use Search and Answer to generate an AI analysis.*",
            "**Search is temporarily unavailable. Please try again later.**",
            gr.update(choices=[], value=None),
            "*No scheme selected.*",
            [],
            "",
        )


def show_detail(selection: str, items: List[Dict[str, Any]]) -> str:
    return _detail_for(selection, items or [])


def synthesize_answer(query: str, top_k: int = 5):
    preload_cache()
    if not query or not query.strip():
        return "**Please enter a synthesis question.**", ""

    try:
        response = qa_engine.synthesize(query=query, top_k=int(top_k), min_samples=3)
        stats = (
            f"Samples {response.sample_count} | "
            f"Literature sources {response.unique_literature_count} | "
            f"Total {_format_elapsed(response.total_time_ms)}"
        )
        return _friendly_synthesis_text(
            response,
            "synthesis answer",
            include_evidence_annotations=False,
        ), stats
    except Exception as exc:
        print(f"Synthesis failed: {exc}")
        return "**Synthesis is temporarily unavailable. Please try again later.**", ""


def compare_schemes(scheme_a: str, scheme_b: str):
    preload_cache()
    schemes = [scheme_a.strip(), scheme_b.strip()]
    schemes = [scheme for scheme in schemes if scheme]
    if len(schemes) < 2:
        return "**Please enter two schemes to compare.**", ""

    try:
        response = qa_engine.compare(
            scheme_names=schemes,
            comparison_description=f"Compare {' and '.join(schemes)}",
        )
        text = sanitize_english_markdown(response.answer.answer_text or "")
        stats = (
            f"**Analysis scope:** {response.sample_count} source samples · {_format_elapsed(response.total_time_ms)}\n\n"
            "> **How to read this report:** Retrieval coverage means a scheme has source evidence; "
            "it does not make metrics directly comparable. Use the material system, units, test conditions, "
            "and conclusion confidence shown for each metric."
        )
        return text, stats
    except Exception as exc:
        print(f"Comparison failed: {exc}")
        return "**Comparison is temporarily unavailable. Please try again later.**", ""


def design_formula(target: str, tensile: str, wet_grip: str, rolling_resistance: str):
    preload_cache()
    if not target or not target.strip():
        return "**Please enter a target description.**", ""

    properties = {
        "tensile_strength": tensile.strip(),
        "wet_grip": wet_grip.strip(),
        "rolling_resistance": rolling_resistance.strip(),
    }
    properties = {key: value for key, value in properties.items() if value}

    try:
        response = qa_engine.design_formula(
            target_description=target,
            target_properties=properties,
            top_k=5,
            min_samples=2,
        )
        text = _friendly_formula_text(response)
        return text, _formula_evidence_summary(response)
    except Exception as exc:
        print(f"Formula design failed: {exc}")
        return "**Formula design is temporarily unavailable. Please try again later.**", ""


def system_status() -> str:
    try:
        ok = engine.embedding_service.is_available()
        return (
            '<div class="status-pill">'
            '<span class="status-dot"></span>'
            f"{'System ready' if ok else 'System temporarily unavailable'}"
            "</div>"
        )
    except Exception as exc:
        print(f"System status unavailable: {exc}")
        return "System status is temporarily unavailable."


EXAMPLE_QUERIES = [
    "How can silica dispersion be improved?",
    "How can rolling resistance be reduced?",
    "Which functionalization improves wet grip?",
    "What functional group can reduce the Payne effect?",
    "How can silica dispersion and wet grip be improved at the same time?",
    "Compare hydroxyl and epoxy functionalization.",
    "Design a formulation with high wet grip and low rolling resistance.",
]


ACADEMIC_THEME = gr.themes.Base(
    primary_hue=gr.themes.colors.emerald,
    secondary_hue=gr.themes.colors.slate,
    neutral_hue=gr.themes.colors.slate,
    font=gr.themes.GoogleFont("IBM Plex Sans"),
    font_mono=gr.themes.GoogleFont("IBM Plex Mono"),
).set(
    body_background_fill="#0f172a",
    body_background_fill_dark="#0f172a",
    background_fill_primary="#1e293b",
    background_fill_primary_dark="#1e293b",
    background_fill_secondary="#334155",
    background_fill_secondary_dark="#334155",
    body_text_color="#e2e8f0",
    body_text_color_dark="#e2e8f0",
    body_text_color_subdued="#94a3b8",
    body_text_color_subdued_dark="#94a3b8",
    border_color_primary="#475569",
    border_color_primary_dark="#475569",
    block_border_width="1px",
    button_primary_background_fill="#10b981",
    button_primary_background_fill_dark="#10b981",
    button_primary_background_fill_hover="#059669",
    button_primary_background_fill_hover_dark="#059669",
    button_primary_text_color="#ffffff",
    button_primary_text_color_dark="#ffffff",
    input_background_fill="#1e293b",
    input_background_fill_dark="#1e293b",
    input_border_color="#475569",
    input_border_color_dark="#475569",
    input_border_color_focus="#10b981",
    input_border_color_focus_dark="#10b981",
    block_background_fill="#1e293b",
    block_background_fill_dark="#1e293b",
    block_label_background_fill="#334155",
    block_label_background_fill_dark="#334155",
    block_label_text_color="#e2e8f0",
    block_label_text_color_dark="#e2e8f0",
    block_title_text_color="#e2e8f0",
    block_title_text_color_dark="#e2e8f0",
)


ACADEMIC_CSS = """
.gradio-container {
    max-width: 1320px !important;
    margin: 0 auto !important;
    background: #0f172a !important;
}
.main-header {
    position: relative;
    text-align: center;
    padding: 32px 24px;
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 8px;
    margin-bottom: 24px;
}
.main-header h1 {
    color: #f1f5f9 !important;
    font-weight: 600;
    font-size: 1.75rem;
    margin: 0 0 8px 0;
    letter-spacing: 0;
}
.main-header p {
    color: #94a3b8 !important;
    font-size: 0.95rem;
    margin: 0;
}
.database-entry {
    position: absolute;
    top: 18px;
    right: 18px;
    color: #d1fae5 !important;
    border: 1px solid #10b981;
    border-radius: 6px;
    padding: 7px 11px;
    text-decoration: none !important;
    font-size: 0.85rem;
    white-space: nowrap;
}
.database-entry:hover {
    background: #064e3b;
}
.query-section {
    border: 1px solid #334155 !important;
    background: #1e293b !important;
    border-radius: 8px !important;
    padding: 20px !important;
}
.result-card, .detail-card {
    border: 1px solid #334155 !important;
    background: #172033 !important;
    border-radius: 8px !important;
    padding: 18px 20px !important;
    min-height: 112px;
    line-height: 1.72;
    overflow-x: auto;
}
.detail-card {
    max-height: 68vh;
    overflow: auto;
}
.qa-workbench, .analysis-workbench, .detail-layout {
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 18px;
}
.control-pane,
.result-pane,
.analysis-result-pane,
.detail-picker,
.detail-view {
    width: 100% !important;
    min-width: 0 !important;
    max-width: none !important;
    flex: 1 1 auto !important;
}
.analysis-workbench .control-pane {
    padding-bottom: 2px;
    border-bottom: 1px solid #334155;
}
.detail-picker {
    margin-bottom: 2px;
}
.detail-picker input {
    text-overflow: clip !important;
}
.detail-section-title {
    margin-top: 18px;
}
#stats-output, #synthesis-stats, #comparison-stats, #formula-stats {
    color: #94a3b8;
    font-size: 0.92rem;
}
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: #10b981;
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(16, 185, 129, 0.32);
    padding: 8px 11px;
    border-radius: 8px;
    font-size: 0.92rem;
}
.status-dot {
    width: 8px;
    height: 8px;
    background: #34d399;
    border-radius: 999px;
    box-shadow: 0 0 0 4px rgba(52, 211, 153, 0.14);
}
.examples-table button {
    background: #334155 !important;
    border: 1px solid #475569 !important;
    color: #e2e8f0 !important;
}
.examples-table button:hover {
    background: #475569 !important;
    border-color: #10b981 !important;
}
table {
    border-radius: 8px;
    overflow: hidden;
    min-width: 620px;
}
th {
    background: #334155 !important;
    color: #f1f5f9 !important;
    border-bottom: 2px solid #10b981;
}
td {
    color: #cbd5e1 !important;
    border-bottom: 1px solid #475569;
}
.prose h3, .prose h4 {
    color: #f1f5f9 !important;
}
.prose p, .prose li {
    color: #cbd5e1 !important;
}
.prose strong {
    color: #10b981 !important;
}
#comparison-output {
    line-height: 1.72;
}
#comparison-output h4 {
    margin-top: 18px !important;
    padding-bottom: 8px;
    border-bottom: 1px solid #334155;
}
#comparison-output h5 {
    margin-top: 22px !important;
    padding: 8px 12px;
    border-left: 3px solid #10b981;
    background: rgba(51, 65, 85, 0.42);
    border-radius: 0 6px 6px 0;
}
#comparison-output blockquote {
    margin: 10px 0 18px;
    padding: 10px 14px;
    border-left: 3px solid #38bdf8;
    background: rgba(14, 165, 233, 0.08);
    color: #dbeafe;
}
#comparison-output hr {
    border-color: #334155;
    margin: 22px 0 16px;
}
.prose code {
    background: #334155 !important;
    color: #10b981 !important;
    padding: 2px 6px;
    border-radius: 4px;
}
.footer-note {
    color: #94a3b8;
    font-size: 0.88rem;
    text-align: center;
    padding: 12px 0 4px 0;
}
footer {
    display: none !important;
}
@media (max-width: 900px) {
    .result-card,
    .detail-card {
        padding: 16px !important;
    }
}
""" + SHARED_CSS


FORMULA_TAB_HEAD = """
<style>
@media (max-width: 700px) {
    body.formula-design-active .gradio-container,
    body.formula-design-active .main {
        width: 100vw !important;
        max-width: 100vw !important;
        min-width: 0 !important;
        overflow-x: hidden !important;
    }
    body.formula-design-active .wrap,
    body.formula-design-active main.contain,
    body.formula-design-active .tabs,
    body.formula-design-active .tab-wrapper,
    body.formula-design-active .tab-container,
    body.formula-design-active .formula-design-tab,
    body.formula-design-active .formula-design-tab .row,
    body.formula-design-active .formula-design-tab .column,
    body.formula-design-active .formula-design-tab .form,
    body.formula-design-active .formula-design-tab .block,
    body.formula-design-active .formula-design-tab .prose {
        width: 100% !important;
        max-width: 100% !important;
        min-width: 0 !important;
    }
    body.formula-design-active .formula-design-tab .prose {
        overflow-x: auto !important;
        overflow-wrap: anywhere;
    }
    body.formula-design-active .formula-design-tab table {
        min-width: 600px;
    }
}
</style>
"""


FORMULA_TAB_JS = """
(() => {
    const syncFormulaWidth = () => {
        const button = document.querySelector('button[data-tab-id="formula_tab"]');
        document.body.classList.toggle(
            "formula-design-active",
            Boolean(button && button.getAttribute("aria-selected") === "true")
        );
    };
    if (!window.__ssbrFormulaTabSyncBound) {
        document.addEventListener("click", (event) => {
            if (event.target.closest('button[data-tab-id]')) {
                setTimeout(syncFormulaWidth, 0);
            }
        });
        window.__ssbrFormulaTabSyncBound = true;
    }
    setTimeout(syncFormulaWidth, 0);
})()
"""


def create_demo() -> gr.Blocks:
    with gr.Blocks(
        title="SSBR English Functionalization Recommendation System",
    ) as demo:
        result_state = gr.State([])
        database_link = (
            '<a class="database-entry" href="/database" target="_self">Database</a>'
            if SSBR_ENABLE_DATABASE_PAGE and not _env_bool("SSBR_UNIFIED_CHILD", False)
            else ""
        )

        gr.HTML(
            f"""
            <div class="main-header">
                {database_link}
                <h1>SSBR Functionalization Recommendation System</h1>
                <p>
                    An English RAG workspace for green tire material research:
                    semantic retrieval, grounded QA, multi-literature synthesis,
                    scheme comparison, and formula design.
                </p>
            </div>
            """
        )

        with gr.Tabs():
            with gr.TabItem("Search and QA", id="qa_tab"):
                with gr.Row(elem_classes="qa-workbench"):
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        gr.Markdown("### Describe Your Research Need")
                        with gr.Group(elem_classes="query-section"):
                            query_input = gr.Textbox(
                                label="",
                                placeholder=(
                                    "For example: improve silica dispersion, reduce rolling "
                                    "resistance, increase wet grip, or suppress the Payne effect."
                                ),
                                lines=2,
                                show_label=False,
                            )
                            top_k_slider = gr.Slider(
                                minimum=1,
                                maximum=10,
                                value=3,
                                step=1,
                                label="Returned schemes",
                            )
                            with gr.Row():
                                qa_btn = gr.Button("Search and Answer", variant="primary", size="lg", elem_id="qa-answer")
                                search_btn = gr.Button("Search Only", variant="secondary", size="lg", elem_id="qa-search-only")

                        gr.Markdown("### Example Questions")
                        gr.Examples(
                            examples=EXAMPLE_QUERIES,
                            inputs=query_input,
                            label="",
                            examples_per_page=7,
                        )

                        gr.Markdown(system_status())
                        stats_output = gr.Markdown("", elem_id="stats-output")

                    with gr.Column(scale=3, elem_classes="result-pane"):
                        gr.Markdown("### AI Answer")
                        answer_output = gr.Markdown(
                            value=(
                                "*Enter a research need and click Search and Answer "
                                "to generate a grounded analysis.*"
                            ),
                            elem_classes="result-card",
                        )
                        answer_download = gr.DownloadButton("Download answer report", variant="secondary")

                        gr.Markdown("### Recommended Schemes")
                        result_output = gr.Markdown(
                            value=(
                                "*Enter a research need and click Search Only "
                                "to inspect matching schemes.*"
                            ),
                            elem_classes="result-card",
                        )

                gr.Markdown("---", elem_classes="detail-section-title")
                gr.Markdown("### Scheme Details", elem_classes="detail-section-title")
                with gr.Row(elem_classes="detail-layout"):
                    with gr.Column(scale=1, elem_classes="detail-picker"):
                        sample_selector = gr.Dropdown(
                            label="Select scheme",
                            choices=[],
                            interactive=True,
                        )
                    with gr.Column(scale=3, elem_classes="detail-view"):
                        detail_output = gr.Markdown(
                            value="*Select a scheme from the dropdown to view details.*",
                            elem_classes="detail-card",
                        )

            with gr.TabItem("Synthesis Analysis", id="synthesis_tab"):
                gr.Markdown(
                    """### Multi-Literature Synthesis

Use several retrieved samples to generate an integrated answer for a broader research question.
"""
                )
                with gr.Row(elem_classes="analysis-workbench"):
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        synthesis_query = gr.Textbox(
                            label="Synthesis question",
                            placeholder=(
                                "How can silica dispersion and wet grip be improved "
                                "at the same time?"
                            ),
                            lines=2,
                        )
                        synthesis_top_k = gr.Slider(
                            minimum=3,
                            maximum=10,
                            value=5,
                            step=1,
                            label="Reference samples",
                        )
                        synthesis_btn = gr.Button("Run Synthesis", variant="primary", size="lg", elem_id="synthesis")
                        synthesis_stats = gr.Markdown("", elem_id="synthesis-stats")

                    with gr.Column(scale=3, elem_classes="analysis-result-pane"):
                        synthesis_output = gr.Markdown(
                            value=(
                                "*Enter a synthesis question to combine evidence "
                                "from multiple English SSBR samples.*"
                            ),
                            elem_classes="result-card",
                        )
                        synthesis_download = gr.DownloadButton("Download synthesis report", variant="secondary")

            with gr.TabItem("Comparison Analysis", id="comparison_tab"):
                gr.Markdown(
                    """### Functionalization Scheme Comparison

Compare two functionalization strategies across dispersion, mechanical behavior, dynamic properties,
and tire-performance trade-offs.
"""
                )
                with gr.Row(elem_classes="analysis-workbench"):
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        gr.Markdown("**Schemes to compare**")
                        scheme_a = gr.Textbox(
                            label="Scheme A",
                            placeholder="hydroxyl functionalization",
                            lines=1,
                        )
                        scheme_b = gr.Textbox(
                            label="Scheme B",
                            placeholder="epoxy functionalization",
                            lines=1,
                        )
                        compare_btn = gr.Button("Generate Comparison", variant="primary", size="lg", elem_id="comparison")

                    with gr.Column(scale=3, elem_classes="analysis-result-pane"):
                        comparison_output = gr.Markdown(
                            value="*Enter two scheme names to generate a comparison.*",
                            elem_classes="result-card",
                            elem_id="comparison-output",
                        )
                        comparison_stats = gr.Markdown("", elem_id="comparison-stats")
                        comparison_download = gr.DownloadButton("Download comparison report", variant="secondary")

            with gr.TabItem("Formula Design", id="formula_tab", elem_classes="formula-design-tab"):
                gr.Markdown(
                    """### Formula Design Guidance

Recommend functional groups, functionalization degree, filler strategy, and trade-offs from the English
SSBR knowledge base.
"""
                )
                with gr.Row(elem_classes="analysis-workbench"):
                    with gr.Column(scale=2, elem_classes="control-pane"):
                        formula_target = gr.Textbox(
                            label="Target description",
                            placeholder=(
                                "Design a formulation with high wet grip and "
                                "low rolling resistance."
                            ),
                            lines=2,
                        )
                        gr.Markdown("**Target properties (optional)**")
                        with gr.Row():
                            prop_tensile = gr.Textbox(
                                label="Tensile strength",
                                placeholder="high / >20 MPa",
                                lines=1,
                            )
                            prop_wet = gr.Textbox(
                                label="Wet grip",
                                placeholder="high",
                                lines=1,
                            )
                            prop_rr = gr.Textbox(
                                label="Rolling resistance",
                                placeholder="low",
                                lines=1,
                            )
                        formula_btn = gr.Button("Design Formula", variant="primary", size="lg", elem_id="formula")

                    with gr.Column(scale=3, elem_classes="analysis-result-pane"):
                        formula_output = gr.Markdown(
                            value="*Describe the target performance to generate formulation guidance.*",
                            elem_classes="result-card",
                        )
                        formula_stats = gr.Markdown("", elem_id="formula-stats")
                        formula_download = gr.DownloadButton("Download formulation report", variant="secondary")

        gr.Markdown(
            """
---
### Usage Guide

| Function | Best used for |
|:--|---|
| **Search and QA** | Quickly retrieve SSBR schemes and generate a grounded answer for one question. |
| **Synthesis Analysis** | Integrate multiple English literature samples for a broader research topic. |
| **Comparison Analysis** | Compare two functionalization strategies and their trade-offs. |
| **Formula Design** | Translate target tire-rubber performance into candidate formulation guidance. |

<p class="footer-note">
SSBR English Knowledge Base | Independent frontend at http://127.0.0.1:7862
</p>
"""
        )

        qa_btn.click(
            search_and_answer,
            inputs=[query_input, top_k_slider],
            outputs=[answer_output, result_output, sample_selector, detail_output, result_state, stats_output],
            api_name="search_and_answer",
        )
        search_btn.click(
            search_only,
            inputs=[query_input, top_k_slider],
            outputs=[answer_output, result_output, sample_selector, detail_output, result_state, stats_output],
            api_name="search_only",
        )
        query_input.submit(
            search_and_answer,
            inputs=[query_input, top_k_slider],
            outputs=[answer_output, result_output, sample_selector, detail_output, result_state, stats_output],
            api_name="search_and_answer_submit",
        )
        sample_selector.change(
            show_detail,
            inputs=[sample_selector, result_state],
            outputs=detail_output,
            api_name="show_detail",
        )

        synthesis_btn.click(
            synthesize_answer,
            inputs=[synthesis_query, synthesis_top_k],
            outputs=[synthesis_output, synthesis_stats],
            api_name="synthesize_answer",
        )
        synthesis_query.submit(
            synthesize_answer,
            inputs=[synthesis_query, synthesis_top_k],
            outputs=[synthesis_output, synthesis_stats],
            api_name="synthesize_answer_submit",
        )
        compare_btn.click(
            compare_schemes,
            inputs=[scheme_a, scheme_b],
            outputs=[comparison_output, comparison_stats],
            api_name="compare_schemes",
        )
        formula_btn.click(
            design_formula,
            inputs=[formula_target, prop_tensile, prop_wet, prop_rr],
            outputs=[formula_output, formula_stats],
            api_name="design_formula",
        )
        answer_download.click(
            lambda content: export_user_report(content, "en", "qa"),
            inputs=answer_output,
            outputs=answer_download,
        )
        synthesis_download.click(
            lambda content: export_user_report(content, "en", "synthesis"),
            inputs=synthesis_output,
            outputs=synthesis_download,
        )
        comparison_download.click(
            lambda content: export_user_report(content, "en", "comparison"),
            inputs=comparison_output,
            outputs=comparison_download,
        )
        formula_download.click(
            lambda content: export_user_report(content, "en", "formula"),
            inputs=formula_output,
            outputs=formula_download,
        )

    return demo


demo = create_demo()


def create_fastapi_app():
    from fastapi import FastAPI
    from fastapi.responses import RedirectResponse

    from demo.database_app import (
        DATABASE_CSS,
        DATABASE_I18N,
        DATABASE_I18N_HEAD,
        DATABASE_THEME,
        create_database_demo,
    )

    api = FastAPI(title="SSBR English Workspace")

    @api.get("/", include_in_schema=False)
    def _root_redirect():
        return RedirectResponse(url="/app")

    gr.mount_gradio_app(
        api,
        demo.queue(),
        path="/app",
        theme=ACADEMIC_THEME,
        css=ACADEMIC_CSS,
        js=FORMULA_TAB_JS,
        head=FORMULA_TAB_HEAD,
        footer_links=[],
    )
    gr.mount_gradio_app(
        api,
        create_database_demo().queue(),
        path="/database",
        theme=DATABASE_THEME,
        css=DATABASE_CSS,
        head=DATABASE_I18N_HEAD,
        i18n=DATABASE_I18N,
        footer_links=[],
    )
    return api


app = create_fastapi_app() if SSBR_ENABLE_DATABASE_PAGE else None


if __name__ == "__main__":
    port = int(os.environ.get("GRADIO_SERVER_PORT", "7862"))
    print("=" * 60)
    print("SSBR English Functionalization Recommendation System")
    print("RAG QA and Multi-Literature Synthesis")
    print(f"URL: http://127.0.0.1:{port}")
    if SSBR_ENABLE_DATABASE_PAGE:
        print(f"App: http://127.0.0.1:{port}/app")
        print(f"Database: http://127.0.0.1:{port}/database")
    print("=" * 60)
    preload_cache()
    preload_document_semantic_async()
    preload_reranker()
    if SSBR_ENABLE_DATABASE_PAGE:
        import uvicorn

        uvicorn.run(app, host="127.0.0.1", port=port)
    else:
        demo.queue().launch(
            server_name="127.0.0.1",
            server_port=port,
            share=False,
            show_error=True,
            theme=ACADEMIC_THEME,
            css=ACADEMIC_CSS,
            js=FORMULA_TAB_JS,
            head=FORMULA_TAB_HEAD,
            footer_links=[],
        )
