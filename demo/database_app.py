"""Database management Gradio UI for local SSBR Markdown knowledge bases."""

from __future__ import annotations

import io
import functools
import html
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("SSBR_LOCALE", "en")

if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(PROJECT_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT / "scripts"))

import gradio as gr

from scripts.kb_database import (
    clear_document_cache,
    document_asset_by_key,
    document_choices,
    list_documents,
    read_document_by_key,
)
from scripts.rag_v2.presentation import safe_user_markdown
from utils.display_language import strip_front_matter
from scripts.ingestion_jobs import (
    IngestionServiceError as IngestionError,
    commit_ingestion_job,
    get_ingestion_job,
    list_ingestion_jobs,
    retry_ingestion_job_index,
    save_ingestion_draft,
    submit_ingestion_batch,
    submit_ingestion_job,
    validate_ingestion_job,
)

DATABASE_LOCALE = "en" if os.environ.get("SSBR_LOCALE", "zh").lower().startswith("en") else "zh"
MAX_UPLOAD_FILES = 5


def _t(zh: str, en: str) -> str:
    return en if DATABASE_LOCALE == "en" else zh


_EN_REPLACEMENTS = (
    ("浏览本地 Markdown 知识文档，并将上传文献归纳为可确认入库的草稿", "Browse local Markdown knowledge documents and turn uploaded literature into reviewable ingestion drafts"),
    ("点击表格任意行，右侧会显示该文档的完整 summary.md。", "Select any table row to view the document's complete summary.md on the right."),
    ("标题、作者、关键词或正文片段", "Title, author, keyword, or text excerpt"),
    ("文献标签（可选）", "Document label (optional)"),
    ("如不填写，系统将自动生成", "Generated automatically when omitted"),
    ("可选，仅用于审计", "Optional; used only for auditing"),
    ("允许重复 PDF 草稿", "Allow a duplicate PDF draft"),
    ("提交后台归纳任务", "Submit background summarization job"),
    ("确认入库并刷新索引", "Commit to knowledge base and refresh index"),
    ("已入库，索引失败", "Committed; index refresh failed"),
    ("校验未通过", "Validation failed"),
    ("草稿尚未生成。", "Draft has not been generated."),
    ("暂无校验报告", "No validation report"),
    ("任务提交暂时失败，请检查 PDF 后重试。", "Job submission failed temporarily. Check the PDF and retry."),
    ("任务读取暂时失败，请刷新后重试。", "The job could not be read. Refresh and retry."),
    ("保存暂时失败，请稍后重试。", "Saving failed temporarily. Try again later."),
    ("校验暂时失败，请稍后重试。", "Validation failed temporarily. Try again later."),
    ("请先选择一个草稿就绪的任务。", "Select a draft-ready job first."),
    ("入库暂时失败，请检查草稿后重试。", "Ingestion failed temporarily. Check the draft and retry."),
    ("提交失败，可重试", "Commit failed; retry available"),
    ("错误代码", "Error code"),
    ("另一篇文献正在入库；当前草稿已安全保留，请稍后重试。", "Another document is being committed. This draft is safe; retry shortly."),
    ("新索引发布未完成，正式库保持原版本；当前草稿已安全保留。", "The new index was not published; the formal library remains unchanged and this draft is safe."),
    ("向量索引生成失败，正式库保持原版本；请检查 embedding 服务后重试。", "Vector generation failed; the formal library remains unchanged. Check the embedding service and retry."),
    ("本次入库未完成，正式库保持原版本；当前草稿可以直接重试。", "The commit did not complete; the formal library remains unchanged and this draft can be retried."),
    ("文献已成功写入知识库，并完成可用索引刷新。", "The document was committed and the searchable index was refreshed."),
    ("请先选择需要重试索引的任务。", "Select a job whose index refresh should be retried."),
    ("索引刷新暂时失败，请稍后重试。", "Index refresh failed temporarily. Try again later."),
    ("索引已成功刷新。", "The index was refreshed successfully."),
    ("请先选择 PDF 文件。", "Select a PDF file first."),
    ("请选择文档", "Select a document"),
    ("文献读取暂时失败，请刷新后重试。", "Document reading failed temporarily. Refresh and retry."),
    ("暂无可显示内容", "No content to display"),
    ("无法读取所选行", "The selected row could not be read"),
    ("所选文献已变化，请刷新列表。", "The selected document changed. Refresh the list."),
    ("文献预览暂时不可用，请刷新后重试。", "Document preview is temporarily unavailable. Refresh and retry."),
    ("未命名 PDF", "Untitled PDF"),
    ("请先选择任务", "Select a job first"),
    ("任务读取失败", "Job read failed"),
    ("暂无匹配文档", "No matching documents"),
    ("题名暂缺", "Title unavailable"),
    ("作者信息暂缺", "Author unavailable"),
    ("年份暂缺", "Year unavailable"),
    ("**状态：**", "**Status:**"),
    ("**当前阶段：**", "**Current stage:**"),
    ("**目标知识库：**", "**Target knowledge base:**"),
    ("**文献文件：**", "**Document file:**"),
    ("**更新时间：**", "**Updated:**"),
    ("**重复检测：**", "**Duplicate check:**"),
    ("**状态说明：**", "**Status note:**"),
    ("**处理提示：**", "**Processing note:**"),
    ("**注意：**", "**Notice:**"),
    ("暂无任务", "No job"),
    ("处理中", "Processing"),
    ("排队中", "Queued"),
    ("草稿就绪", "Draft ready"),
    ("已入库", "Committed"),
    ("失败", "Failed"),
    ("已上传", "Uploaded"),
    ("PDF 抽取", "PDF extraction"),
    ("自动归纳", "Automated summarization"),
    ("草稿校验", "Draft validation"),
    ("草稿确认", "Draft review"),
    ("写入知识库", "Knowledge-base commit"),
    ("刷新索引", "Index refresh"),
    ("全部知识库", "All knowledge bases"),
    ("期刊样本库", "Journal knowledge base"),
    ("期刊文献库", "Journal Literature Database"),
    ("学位论文库", "Thesis Database"),
    ("专利数据库", "Patent Database"),
    ("期刊文献", "Journal literature"),
    ("学位论文", "Thesis"),
    ("其他", "Other"),
)


def _localize_database_text(value: str) -> str:
    if DATABASE_LOCALE != "en":
        return value
    localized = value
    for zh, en in _EN_REPLACEMENTS:
        localized = localized.replace(zh, en)
    localized = re.sub(
        r"^共\s*(\d+)\s*篇文档$",
        lambda match: (
            f"{match.group(1)} document"
            if match.group(1) == "1"
            else f"{match.group(1)} documents"
        ),
        localized,
    )
    return localized


def _localize_database_output(value):
    if DATABASE_LOCALE != "en":
        return value
    if isinstance(value, str):
        return _localize_database_text(value)
    if isinstance(value, tuple):
        return tuple(_localize_database_output(item) for item in value)
    if isinstance(value, list):
        return [_localize_database_output(item) for item in value]
    if isinstance(value, dict):
        return {key: _localize_database_output(item) for key, item in value.items()}
    return value


def _localized_callback(function):
    if DATABASE_LOCALE != "en":
        return function

    @functools.wraps(function)
    def wrapped(*args, **kwargs):
        return _localize_database_output(function(*args, **kwargs))

    return wrapped


DATABASE_I18N_HEAD = """
<script>
(() => {
  const translations = new Map([
    ["将 CSV 或 TSV 文件拖放到此处以将数据导入数据框", "Drop a CSV or TSV file here to import table data"],
    ["将文件拖放到此处", "Drop files here"],
    ["点击上传", "Click to upload"],
    ["- 或 -", "- or -"],
    ["清除", "Clear"],
    ["通过 API 使用", "Use via API"],
    ["使用 Gradio 构建", "Built with Gradio"],
    ["设置", "Settings"],
    ["标志", "logo"]
  ]);
  const translateText = (value) => translations.get((value || "").trim()) || value;
  const translateTree = (root) => {
    if (!root) return;
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    for (const node of nodes) {
      const translated = translateText(node.nodeValue);
      if (translated !== node.nodeValue) node.nodeValue = translated;
    }
    if (root.querySelectorAll) {
      for (const element of root.querySelectorAll("[aria-label], [title], img[alt]")) {
        for (const attribute of ["aria-label", "title", "alt"]) {
          if (!element.hasAttribute(attribute)) continue;
          const current = element.getAttribute(attribute);
          const translated = translateText(current);
          if (translated !== current) element.setAttribute(attribute, translated);
        }
      }
    }
  };
  const start = () => {
    translateTree(document.body);
    new MutationObserver((records) => {
      for (const record of records) {
        for (const node of record.addedNodes) translateTree(node);
      }
    }).observe(document.body, {childList: true, subtree: true});
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
</script>
""" if DATABASE_LOCALE == "en" else ""

_GRADIO_ENGLISH_OVERRIDES = {
    "common.built_with_gradio": "Built with Gradio",
    "common.settings": "Settings",
    "common.logo": "logo",
    "errors.use_via_api": "Use via API",
    "errors.use_via_api_or_mcp": "Use via API or MCP",
    "dataframe.drop_to_upload": "Drop a CSV or TSV file here to import table data",
}
DATABASE_I18N = (
    gr.I18n(**{"zh-CN": _GRADIO_ENGLISH_OVERRIDES, "zh": _GRADIO_ENGLISH_OVERRIDES})
    if DATABASE_LOCALE == "en"
    else None
)


SOURCE_CHOICES = [
    (_t("全部三库", "All three libraries"), "all"),
    (_t("期刊文献库", "Journal Literature Database"), "journal"),
    (_t("学位论文库", "Thesis Database"), "thesis"),
    (_t("专利数据库", "Patent Database"), "patent"),
]

TARGET_CHOICES = [
    (_t("期刊文献库", "Journal Literature Database"), "journal"),
    (_t("学位论文库", "Thesis Database"), "thesis"),
    (_t("专利数据库", "Patent Database"), "patent"),
]

EXTENDED_CATEGORY_CHOICES = [
    (_t("期刊文献", "Journal literature"), "journal"),
    (_t("学位论文", "Thesis"), "thesis"),
]

TABLE_HEADERS = (
    ["Visible ID", "Title", "Library / type", "Language", "Year", "Details"]
    if DATABASE_LOCALE == "en"
    else ["可见 ID", "标题", "文献库 / 类型", "语言", "年份", "详情"]
)

DOCUMENT_PAGE_SIZE = 25
EMPTY_DOCUMENT_PREVIEW = _t(
    "*请从当前页选择文档后加载完整摘要。*",
    "*Select a document from the current page to load its full summary.*",
)

_current_document_keys: list[str] = []


def _render_document_table(rows, document_keys=None) -> str:
    """Render one document page without Gradio's expensive virtual dataframe."""

    safe_rows = list(rows or [])
    safe_keys = list(document_keys or [])
    header_html = "".join(
        f'<th scope="col">{html.escape(str(header))}</th>' for header in TABLE_HEADERS
    )
    if safe_rows:
        body_html = "".join(
            (
                '<tr data-document-key="{key}" tabindex="0" aria-selected="false" '
                'aria-label="{label}">'.format(
                    key=html.escape(str(safe_keys[index]), quote=True),
                    label=html.escape(
                        _t(
                            f"打开文档 {row[0]}：{row[1]}",
                            f"Open document {row[0]}: {row[1]}",
                        ),
                        quote=True,
                    ),
                )
                if index < len(safe_keys) and safe_keys[index]
                else "<tr>"
            )
            + "".join(
                f'<td title="{html.escape(str(value), quote=True)}">'
                f"{html.escape(str(value))}</td>"
                for value in row
            )
            + "</tr>"
            for index, row in enumerate(safe_rows)
        )
    else:
        empty = _t("暂无匹配文档", "No matching documents")
        body_html = (
            f'<tr><td class="document-table-empty" colspan="{len(TABLE_HEADERS)}">'
            f"{html.escape(empty)}</td></tr>"
        )
    label = _t("本地 Markdown 文档", "Local Markdown documents")
    return (
        f'<div class="document-table-scroll" role="region" aria-label="{html.escape(label)}">'
        '<table class="document-table">'
        f"<thead><tr>{header_html}</tr></thead>"
        f"<tbody>{body_html}</tbody>"
        "</table></div>"
    )


def _document_keys_from_update(update) -> list[str]:
    if not isinstance(update, dict):
        return []
    keys: list[str] = []
    for choice in update.get("choices") or []:
        if isinstance(choice, (list, tuple)) and len(choice) >= 2:
            keys.append(str(choice[1]))
        elif choice:
            keys.append(str(choice))
    return keys


def _document_table_callback(
    function, *, table_index: int = 0, selector_index: int | None = None
):
    localized = _localized_callback(function)

    @functools.wraps(function)
    def wrapped(*args, **kwargs):
        result = list(localized(*args, **kwargs))
        resolved_selector_index = (
            table_index + 1 if selector_index is None else selector_index
        )
        document_keys = (
            _document_keys_from_update(result[resolved_selector_index])
            if resolved_selector_index < len(result)
            else []
        )
        result[table_index] = _render_document_table(
            result[table_index], document_keys=document_keys
        )
        return tuple(result)

    return wrapped

STATUS_LABELS = {
    "queued": "排队中",
    "running": "处理中",
    "draft_ready": "草稿就绪",
    "validation_failed": "校验未通过",
    "commit_failed": "提交失败，可重试",
    "committed": "已入库",
    "committed_index_failed": "已入库，索引失败",
    "failed": "失败",
}

JOB_STATUS_POLL_INTERVAL_SECONDS = 2.0
AUTO_REFRESH_JOB_STATUSES = frozenset({"queued", "running"})

STAGE_LABELS = {
    "uploaded": "已上传",
    "extracting": "PDF 抽取",
    "summarizing": "自动归纳",
    "validating": "草稿校验",
    "draft": "草稿确认",
    "committing": "写入知识库",
    "indexing": "刷新索引",
}


def _source_filter(value: str | None) -> str | None:
    return None if not value or value == "all" else value


def refresh_documents(source_type: str, query: str, page: int = 1):
    global _current_document_keys
    documents = list_documents(source_type=_source_filter(source_type), query=query)
    total_documents = len(documents)
    total_pages = max(1, (total_documents + DOCUMENT_PAGE_SIZE - 1) // DOCUMENT_PAGE_SIZE)
    try:
        requested_page = int(page or 1)
    except (TypeError, ValueError):
        requested_page = 1
    current_page = min(max(requested_page, 1), total_pages)
    page_start = (current_page - 1) * DOCUMENT_PAGE_SIZE
    page_documents = documents[page_start:page_start + DOCUMENT_PAGE_SIZE]
    rows = [document.to_row() for document in page_documents]
    _current_document_keys = [
        f"{document.source_type}::{document.doc_id}" for document in page_documents
    ]
    choices = [
        (document.display_label, f"{document.source_type}::{document.doc_id}")
        for document in page_documents
    ]
    preview = EMPTY_DOCUMENT_PREVIEW if total_documents else _t("*暂无匹配文档*", "*No matching documents*")
    return (
        rows,
        gr.update(choices=choices, value=None),
        preview,
        gr.update(value=None, visible=False, interactive=False),
        _t(
            f"共 {total_documents} 篇文档",
            f"{total_documents} {'document' if total_documents == 1 else 'documents'}",
        ),
        current_page,
        _t(
            f"第 **{current_page}** 页，共 **{total_pages}** 页",
            f"Page **{current_page}** of **{total_pages}**",
        ),
        gr.update(interactive=current_page > 1),
        gr.update(interactive=current_page < total_pages),
    )


def refresh_first_page(source_type: str, query: str):
    return refresh_documents(source_type, query, 1)


def refresh_from_disk(source_type: str, query: str, _page: int = 1):
    clear_document_cache(_source_filter(source_type))
    return refresh_documents(source_type, query, 1)


def previous_document_page(source_type: str, query: str, page: int):
    return refresh_documents(source_type, query, int(page or 1) - 1)


def next_document_page(source_type: str, query: str, page: int):
    return refresh_documents(source_type, query, int(page or 1) + 1)


def preview_document(selection: str):
    if not selection:
        return "*请选择文档*"
    try:
        label = next(
            (item[0] for item in document_choices() if item[1] == selection),
            selection,
        )
        return _format_document_preview(read_document_by_key(selection), label)
    except Exception as exc:
        print(f"文献读取失败：{exc}")
        return "*文献读取暂时失败，请刷新后重试。*"


def _source_pdf_update(selection: str):
    pdf_path = document_asset_by_key(selection, "source.pdf")
    return gr.update(
        value=pdf_path or None,
        visible=bool(pdf_path),
        interactive=bool(pdf_path),
    )


def preview_document_with_pdf(selection: str):
    return preview_document(selection), _source_pdf_update(selection)


def preview_document_event(evt: gr.EventData):
    selection = getattr(evt, "key", "")
    if not selection and isinstance(getattr(evt, "_data", None), dict):
        selection = evt._data.get("key", "")
    return preview_document(str(selection or ""))


def preview_document_with_pdf_event(evt: gr.EventData):
    selection = getattr(evt, "key", "")
    if not selection and isinstance(getattr(evt, "_data", None), dict):
        selection = evt._data.get("key", "")
    return preview_document_with_pdf(str(selection or ""))


def _format_document_preview(content: str, label: str | None = None) -> str:
    if not content:
        return "*暂无可显示内容*"
    content = strip_front_matter(content)
    content = safe_user_markdown(content, locale=DATABASE_LOCALE)
    if DATABASE_LOCALE == "en" and re.search(r"[\u3400-\u9fff]", content):
        content = (
            "## English summary is unavailable\n\n"
            "This document has not passed the English-language display quality gate. "
            "Refresh after its English summary has been rebuilt."
        )
    if not label:
        return content
    if DATABASE_LOCALE == "en" and re.search(r"[\u3400-\u9fff]", label):
        label = "Selected document"
    return f"### {label}\n\n---\n\n{content}"


def _table_row(table_data, row_index: int):
    if table_data is None:
        return None
    if hasattr(table_data, "iloc"):
        if row_index < 0 or row_index >= len(table_data):
            return None
        return list(table_data.iloc[row_index])
    if isinstance(table_data, dict) and "data" in table_data:
        data = table_data.get("data") or []
        return data[row_index] if 0 <= row_index < len(data) else None
    if isinstance(table_data, list):
        return table_data[row_index] if 0 <= row_index < len(table_data) else None
    return None


def preview_table_row(table_data, evt: gr.SelectData):
    global _current_document_keys
    index = evt.index[0] if isinstance(evt.index, (list, tuple)) else evt.index
    row = _table_row(table_data, int(index))
    if not row or len(row) < len(TABLE_HEADERS):
        return "*无法读取所选行*"
    if int(index) < 0 or int(index) >= len(_current_document_keys):
        return "*所选文献已变化，请刷新列表。*"
    key = _current_document_keys[int(index)]
    label = f"[{row[0]}] {row[1]}"
    try:
        return _format_document_preview(read_document_by_key(key), label)
    except Exception as exc:
        print(f"表格文献预览失败：{exc}")
        return "*文献预览暂时不可用，请刷新后重试。*"


def _job_filename(job) -> str:
    original_name = str(_job_options(job).get("original_filename") or "").strip()
    if original_name:
        return Path(original_name).name
    if getattr(job, "uploaded_pdf", ""):
        return Path(job.uploaded_pdf).name
    return _t("未命名 PDF", "Untitled PDF")


def _job_label(job) -> str:
    status = STATUS_LABELS.get(job.status, job.status)
    return f"[{status}] {_job_filename(job)}"


def _job_choices():
    try:
        return [(_job_label(job), job.job_id) for job in list_ingestion_jobs()]
    except Exception:
        return []


def _normalize_upload_files(upload_files) -> list[str]:
    """Normalize Gradio's supported single/multiple file payload shapes."""

    if upload_files is None:
        values = []
    elif isinstance(upload_files, (str, Path)):
        values = [upload_files]
    elif isinstance(upload_files, (list, tuple)):
        values = list(upload_files)
    else:
        values = [upload_files]

    if not values:
        raise ValueError(_t("请至少选择 1 个 PDF 文件。", "Select at least 1 PDF file."))
    if len(values) > MAX_UPLOAD_FILES:
        raise ValueError(
            _t(
                f"每个批次最多只能选择 {MAX_UPLOAD_FILES} 个 PDF 文件。",
                f"A batch can contain at most {MAX_UPLOAD_FILES} PDF files.",
            )
        )

    paths: list[str] = []
    for value in values:
        path_value = value
        if isinstance(value, dict):
            path_value = value.get("path") or value.get("name")
        elif not isinstance(value, (str, Path)):
            path_value = getattr(value, "path", None) or getattr(value, "name", None)
        path_text = str(path_value or "").strip()
        if not path_text or Path(path_text).suffix.lower() != ".pdf":
            raise ValueError(_t("所选文件必须全部为 PDF。", "Every selected file must be a PDF."))
        paths.append(path_text)
    return paths


def _job_options(job) -> dict:
    return dict(getattr(job, "options", None) or {}) if job else {}


def _ordered_batch_jobs(jobs) -> list:
    return sorted(
        [job for job in jobs if job],
        key=lambda job: (
            int(_job_options(job).get("batch_position") or 10_000),
            str(getattr(job, "created_at", "")),
            job.job_id,
        ),
    )


def _load_batch_jobs(job_ids) -> list:
    unique_ids = list(dict.fromkeys(str(job_id) for job_id in (job_ids or []) if job_id))
    jobs = []
    for job_id in unique_ids:
        try:
            jobs.append(get_ingestion_job(job_id))
        except Exception as exc:
            print(f"批次任务读取失败 {job_id}：{exc}")
    return _ordered_batch_jobs(jobs)


def _batch_ids_for_job(job) -> list[str]:
    if not job:
        return []
    batch_id = str(_job_options(job).get("batch_id") or "").strip()
    if not batch_id:
        return [job.job_id]
    try:
        peers = [
            candidate
            for candidate in list_ingestion_jobs(limit=200)
            if str(_job_options(candidate).get("batch_id") or "") == batch_id
        ]
    except Exception as exc:
        print(f"批次历史读取失败 {batch_id}：{exc}")
        return [job.job_id]
    return [candidate.job_id for candidate in _ordered_batch_jobs(peers)] or [job.job_id]


def _format_batch_status(jobs) -> str:
    ordered = _ordered_batch_jobs(jobs)
    if not ordered:
        return _t("*暂无批次*", "*No batch selected*")

    processed_statuses = {
        "draft_ready",
        "validation_failed",
        "commit_failed",
        "committed",
        "committed_index_failed",
        "failed",
    }
    processed = sum(job.status in processed_statuses for job in ordered)
    ready = sum(job.status in {"draft_ready", "commit_failed"} for job in ordered)
    committed = sum(job.status == "committed" for job in ordered)
    lines = [
        _t(
            f"**本批次：** {len(ordered)} 篇文献 · 已完成归纳 {processed} / {len(ordered)} · 可确认 {ready} · 已入库 {committed}",
            f"**Current batch:** {len(ordered)} documents · Summarization finished {processed} / {len(ordered)} · Ready {ready} · Committed {committed}",
        )
    ]
    for position, job in enumerate(ordered, start=1):
        filename = _job_filename(job)
        status = _localize_database_text(STATUS_LABELS.get(job.status, job.status))
        stage = _localize_database_text(STAGE_LABELS.get(job.stage, job.stage))
        line = f"{position}. **{filename}** — {status} / {stage}"
        if getattr(job, "error_code", ""):
            line += f" · `{job.error_code}`"
        lines.append(line)
    if any(job.status in {"queued", "running"} for job in ordered):
        lines.append(
            _t(
                "批次仍在后台归纳；全部草稿就绪后即可统一确认。",
                "The batch is still being summarized. Unified confirmation unlocks after every draft is ready.",
            )
        )
    elif not _batch_commit_enabled(ordered) and not all(job.status == "committed" for job in ordered):
        lines.append(
            _t(
                "批次中存在未通过校验或处理失败的文档，请逐篇查看状态并修正后再统一确认。",
                "At least one document failed processing or validation. Review and fix it before unified confirmation.",
            )
        )
    return "\n\n".join(lines)


def _batch_commit_enabled(jobs) -> bool:
    ordered = _ordered_batch_jobs(jobs)
    remaining = [job for job in ordered if job.status != "committed"]
    return bool(
        remaining
        and all(
            job.status in {"draft_ready", "commit_failed"} and bool(job.draft_id)
            for job in remaining
        )
    )


def _batch_needs_auto_refresh(jobs) -> bool:
    return any(_job_needs_auto_refresh(job) for job in jobs)


def _format_job_status(job) -> str:
    if not job or not job.job_id:
        return _t("*暂无任务*", "*No job*")
    status_label = _localize_database_text(STATUS_LABELS.get(job.status, "处理中"))
    stage_label = _localize_database_text(STAGE_LABELS.get(job.stage, "处理中"))
    target_label = next(
        (
            _localize_database_text(label)
            for label, value in TARGET_CHOICES
            if value == job.target_kb
        ),
        _t("知识库", "Knowledge base"),
    )
    lines = [
        _t(f"**状态：** {status_label}", f"**Status:** {status_label}"),
        _t(f"**当前阶段：** {stage_label}", f"**Current stage:** {stage_label}"),
        _t(f"**目标知识库：** {target_label}", f"**Target knowledge base:** {target_label}"),
        _t(f"**文献文件：** {_job_filename(job)}", f"**Document file:** {_job_filename(job)}"),
        _t(f"**更新时间：** {job.updated_at}", f"**Updated:** {job.updated_at}"),
    ]
    if getattr(job, "duplicate_path", ""):
        lines.append(
            _t(
                "**重复检测：** 发现内容相同的已入库文献。",
                "**Duplicate check:** An identical document already exists in the formal library.",
            )
        )
    if job.message and DATABASE_LOCALE == "en":
        lines.append(
            "**Status note:** The background job has been updated. "
            "Continue from the current stage."
        )
    elif job.message:
        lines.append("**状态说明：** 后台任务已更新，请按当前阶段继续操作。")
    if job.error_message:
        error_messages = {
            "commit_busy": _t(
                "另一篇文献正在入库；当前草稿已安全保留，请稍后重试。",
                "Another document is being committed. This draft is safe; retry shortly.",
            ),
            "index_access_denied": _t(
                "新索引发布未完成，正式库保持原版本；当前草稿已安全保留。",
                "The new index was not published; the formal library remains unchanged and this draft is safe.",
            ),
            "embedding_failed": _t(
                "向量索引生成失败，正式库保持原版本；请检查 embedding 服务后重试。",
                "Vector generation failed; the formal library remains unchanged. Check the embedding service and retry.",
            ),
            "ingestion_failed": _t(
                "自动归纳未能生成合格草稿，正式库未发生变化；请重新提交该文档。",
                "Automated summarization did not produce a valid draft. The formal library is unchanged; resubmit this document.",
            ),
            "needs_ocr": _t(
                "PDF 文本质量不足，需要先完成 OCR 后再上传；正式库未发生变化。",
                "The PDF needs OCR before it can be summarized. The formal library is unchanged.",
            ),
            "llm_config_missing": _t(
                "归纳模型配置不可用，正式库未发生变化；请恢复模型配置后重新提交。",
                "The summarization model is unavailable. The formal library is unchanged; restore the model configuration and resubmit.",
            ),
            "llm_quota_or_rate_limit": _t(
                "归纳模型额度不足或触发限流，正式库未发生变化；请稍后重新提交。",
                "The summarization model hit a quota or rate limit. The formal library is unchanged; resubmit later.",
            ),
            "network_timeout": _t(
                "归纳模型响应超时，正式库未发生变化；请检查网络后重新提交。",
                "The summarization model timed out. The formal library is unchanged; check the network and resubmit.",
            ),
            "duplicate_pdf": _t(
                "已检测到相同 PDF，未生成新草稿；如需复核，请勾选允许重复 PDF 草稿后重新提交。",
                "An identical PDF already exists, so no new draft was created. To review it again, allow a duplicate draft and resubmit.",
            ),
        }
        hint = error_messages.get(
            getattr(job, "error_code", ""),
            _t(
                "本次入库未完成，正式库保持原版本；当前草稿可以直接重试。",
                "The commit did not complete; the formal library remains unchanged and this draft can be retried.",
            ),
        )
        lines.append(
            _t(
                f"**错误代码：** `{getattr(job, 'error_code', '') or 'commit_failed'}`",
                f"**Error code:** `{getattr(job, 'error_code', '') or 'commit_failed'}`",
            )
        )
        lines.append(_t(f"**处理提示：** {hint}", f"**Action:** {hint}"))
    if job.warnings:
        lines.append(
            _t(
                "**注意：** 当前草稿包含需要人工确认的内容。",
                "**Notice:** This draft contains items that require human review.",
            )
        )
    return "\n\n".join(lines)


def _format_validation_report(job) -> str:
    if not job or not job.validation_output:
        return _t("*暂无校验报告*", "*No validation report*")
    if job.status == "validation_failed":
        return _t(
            "校验未通过：请检查题名、来源、正文结构、证据页码和必填字段。",
            "Validation failed: check the title, source, document structure, evidence pages, and required fields.",
        )
    return _t(
        "校验已完成；当前草稿可继续人工复核。",
        "Validation completed; the current draft is ready for human review.",
    )


def _commit_enabled(job) -> bool:
    return bool(
        job
        and job.status in {"draft_ready", "validation_failed", "commit_failed"}
        and job.draft_id
    )


def _retry_enabled(job) -> bool:
    return bool(job and job.status == "committed_index_failed" and job.summary_path)


def _job_needs_auto_refresh(job) -> bool:
    return bool(job and job.status in AUTO_REFRESH_JOB_STATUSES)


def _job_poll_timer(active: bool):
    return gr.Timer(value=JOB_STATUS_POLL_INTERVAL_SECONDS, active=active)


def start_job_polling(job_id: str, batch_job_ids=None):
    """Start one polling cycle after a job is submitted or selected."""
    return _job_poll_timer(bool(job_id or batch_job_ids))


def refresh_batch_status(batch_job_ids):
    jobs = _load_batch_jobs(batch_job_ids)
    return (
        _format_batch_status(jobs),
        gr.update(interactive=_batch_commit_enabled(jobs)),
    )


def _review_markdown(job, source_markdown: str) -> str:
    """Return the locale-specific draft used for human review.

    ``IngestionDraft.markdown`` remains the validated source draft used by the
    commit path. The English UI reads the separately validated English
    projection, preventing presentation locale from changing commit semantics.
    """

    if DATABASE_LOCALE != "en" or not job:
        return source_markdown
    source_dir_value = str(getattr(job, "source_dir", "") or "").strip()
    english_summary = Path(source_dir_value) / "summary_en.md" if source_dir_value else None
    if english_summary and english_summary.is_file():
        try:
            return english_summary.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"English draft preview could not be read: {exc}")
    if source_markdown:
        return (
            "*This legacy draft has no English review projection. "
            "Resubmit it from the English interface to generate an English draft.*"
        )
    return ""


def _job_view(job):
    markdown = job.draft_markdown if job and job.draft_markdown else ""
    preview_markdown = _review_markdown(job, markdown)
    draft_actions_enabled = bool(job and job.draft_id and markdown)
    source_editor_enabled = draft_actions_enabled and DATABASE_LOCALE != "en"
    # The English review page must never receive the Chinese canonical source
    # draft in a hidden browser control. Keeping the source server-side makes
    # it impossible for a stale client-side event graph to replace the English
    # projection with the Chinese commit document.
    browser_editor_markdown = markdown if DATABASE_LOCALE != "en" else ""
    return (
        job.job_id if job else "",
        gr.update(choices=_job_choices(), value=job.job_id if job else None),
        gr.update(
            value=browser_editor_markdown,
            interactive=source_editor_enabled and _commit_enabled(job),
            visible=source_editor_enabled,
        ),
        gr.update(interactive=source_editor_enabled, visible=DATABASE_LOCALE != "en"),
        gr.update(interactive=source_editor_enabled, visible=DATABASE_LOCALE != "en"),
        preview_markdown or _t("*草稿尚未生成。*", "*Draft has not been generated.*"),
        _format_job_status(job),
        _format_validation_report(job),
        gr.update(interactive=_commit_enabled(job)),
        gr.update(interactive=_retry_enabled(job)),
    )


def _empty_job_view():
    empty = gr.update(value="", interactive=False, visible=False)
    disabled = gr.update(interactive=False)
    return (
        "",
        gr.update(),
        empty,
        disabled,
        disabled,
        _t("*草稿尚未生成。*", "*Draft has not been generated.*"),
        _t("*暂无任务*", "*No job*"),
        _t("*暂无校验报告*", "*No validation report*"),
        disabled,
        disabled,
    )


def submit_job(
    pdf_file: str,
    target_kb: str,
    title_hint: str,
    sample_id: str,
    source_category: str,
    allow_duplicate: bool,
    created_by: str,
):
    if not pdf_file:
        empty = gr.update(value="", interactive=False, visible=False)
        disabled = gr.update(interactive=False)
        return "", gr.update(), empty, disabled, disabled, "*草稿尚未生成。*", "请先选择 PDF 文件。", "*暂无校验报告*", disabled, disabled
    options = {
        "title": title_hint.strip() or None,
        "sample_id": sample_id.strip() or None,
        "source_category": source_category or "journal",
        "allow_duplicate": bool(allow_duplicate),
        "overwrite_draft": True,
        # Persist the review language with the job. Workers may run in a
        # different process, so relying on their SSBR_LOCALE would be unsafe.
        "review_locale": DATABASE_LOCALE,
    }
    try:
        job = submit_ingestion_job(pdf_file, target_kb, options=options, created_by=created_by)
    except (IngestionError, Exception) as exc:
        print(f"任务提交失败：{exc}")
        empty = gr.update(value="", interactive=False, visible=False)
        disabled = gr.update(interactive=False)
        return "", gr.update(choices=_job_choices()), empty, disabled, disabled, "*草稿尚未生成。*", "任务提交暂时失败，请检查 PDF 后重试。", "*暂无校验报告*", disabled, disabled
    return _job_view(job)


def submit_job_batch(
    pdf_files,
    target_kb: str,
    title_hint: str,
    sample_id: str,
    source_category: str,
    allow_duplicate: bool,
    created_by: str,
):
    """Submit 1–5 PDFs and initialize one reviewable UI batch."""

    try:
        paths = _normalize_upload_files(pdf_files)
        if len(paths) > 1 and ((title_hint or "").strip() or (sample_id or "").strip()):
            raise ValueError(
                _t(
                    "标题线索和文献标签只适用于单篇上传；批量上传时请留空，由系统分别提取。",
                    "Title hints and document labels apply only to a single upload. Leave them blank for a batch so each document is extracted independently.",
                )
            )
        options = {
            "title": (title_hint or "").strip() or None,
            "sample_id": (sample_id or "").strip() or None,
            "source_category": source_category or "journal",
            "allow_duplicate": bool(allow_duplicate),
            "overwrite_draft": True,
            "review_locale": DATABASE_LOCALE,
        }
        jobs = submit_ingestion_batch(
            paths,
            target_kb,
            options=options,
            created_by=created_by,
        )
    except Exception as exc:
        print(f"批量任务提交失败：{exc}")
        empty_view = _empty_job_view()
        disabled = gr.update(interactive=False)
        return (
            [],
            gr.update(),
            *empty_view,
            _t("*暂无批次*", "*No batch selected*"),
            str(exc)
            or _t(
                "批量任务提交暂时失败，请检查 PDF 后重试。",
                "Batch submission failed temporarily. Check the PDFs and retry.",
            ),
            disabled,
        )

    ordered = _ordered_batch_jobs(jobs)
    batch_ids = [job.job_id for job in ordered]
    first_job = ordered[0]
    return (
        batch_ids,
        gr.update(value=None),
        *_job_view(first_job),
        _format_batch_status(ordered),
        _t(
            f"已提交 {len(ordered)} 篇文献，系统正在后台分别归纳。",
            f"Submitted {len(ordered)} documents. Each is now being summarized in the background.",
        ),
        gr.update(interactive=_batch_commit_enabled(ordered)),
    )


def open_job(job_id: str):
    if not job_id:
        empty = gr.update(value="", interactive=False, visible=False)
        disabled = gr.update(interactive=False)
        return "", gr.update(choices=_job_choices()), empty, disabled, disabled, "*请选择任务*", "*暂无任务*", "*暂无校验报告*", disabled, disabled
    try:
        job = get_ingestion_job(job_id)
    except Exception as exc:
        print(f"任务读取失败：{exc}")
        empty = gr.update(value="", interactive=False, visible=False)
        disabled = gr.update(interactive=False)
        return "", gr.update(choices=_job_choices()), empty, disabled, disabled, "*任务读取失败*", "任务读取暂时失败，请刷新后重试。", "*暂无校验报告*", disabled, disabled
    return _job_view(job)


def open_job_batch(job_id: str):
    if not job_id:
        return (
            [],
            *open_job(""),
            _t("*暂无批次*", "*No batch selected*"),
            gr.update(interactive=False),
        )
    try:
        job = get_ingestion_job(job_id)
        batch_ids = _batch_ids_for_job(job)
        jobs = _load_batch_jobs(batch_ids)
    except Exception as exc:
        print(f"批次任务打开失败：{exc}")
        return (
            [],
            *open_job(job_id),
            _t("*批次读取失败，请稍后重试。*", "*The batch could not be loaded. Try again shortly.*"),
            gr.update(interactive=False),
        )
    return (
        batch_ids,
        *_job_view(job),
        _format_batch_status(jobs),
        gr.update(interactive=_batch_commit_enabled(jobs)),
    )


def refresh_current_job(job_id: str):
    if not job_id:
        return tuple(gr.skip() for _ in range(10))
    return open_job(job_id)


def poll_current_job(job_id: str):
    """Refresh an active job and stop polling as soon as it reaches a terminal state."""
    if not job_id:
        return (*tuple(gr.skip() for _ in range(10)), _job_poll_timer(False))
    try:
        job = get_ingestion_job(job_id)
    except Exception as exc:
        # Keep the current UI intact and retry the transient read on the next tick.
        print(f"任务自动刷新暂时失败：{exc}")
        return (*tuple(gr.skip() for _ in range(10)), _job_poll_timer(True))
    return (*_job_view(job), _job_poll_timer(_job_needs_auto_refresh(job)))


def poll_job_batch(job_id: str, batch_job_ids):
    """Refresh the selected draft plus all jobs in its active upload batch."""

    ids = list(batch_job_ids or [])
    if not ids and job_id:
        ids = [job_id]
    if not ids:
        return (
            *tuple(gr.skip() for _ in range(10)),
            gr.skip(),
            gr.update(interactive=False),
            _job_poll_timer(False),
        )
    jobs = _load_batch_jobs(ids)
    if not jobs:
        return (
            *tuple(gr.skip() for _ in range(10)),
            _t("*批次读取暂时失败，正在重试。*", "*The batch could not be read; retrying.*"),
            gr.update(interactive=False),
            _job_poll_timer(True),
        )
    selected = next((job for job in jobs if job.job_id == job_id), jobs[0])
    return (
        *_job_view(selected),
        _format_batch_status(jobs),
        gr.update(interactive=_batch_commit_enabled(jobs)),
        _job_poll_timer(_batch_needs_auto_refresh(jobs)),
    )


def save_draft(job_id: str, markdown: str):
    if not job_id:
        empty = gr.update(value="", interactive=False, visible=False)
        disabled = gr.update(interactive=False)
        return "", gr.update(choices=_job_choices()), empty, disabled, disabled, "*请选择任务*", "*暂无任务*", "*暂无校验报告*", disabled, disabled
    try:
        job = save_ingestion_draft(job_id, markdown)
    except Exception as exc:
        print(f"草稿保存失败：{exc}")
        current = get_ingestion_job(job_id)
        view = _job_view(current)
        return (
            view[0],
            view[1],
            view[2],
            view[3],
            view[4],
            view[5],
            f"{view[6]}\n\n保存暂时失败，请稍后重试。",
            view[7],
            view[8],
            view[9],
        )
    return _job_view(job)


def validate_draft(job_id: str, markdown: str):
    if not job_id:
        empty = gr.update(value="", interactive=False, visible=False)
        disabled = gr.update(interactive=False)
        return "", gr.update(choices=_job_choices()), empty, disabled, disabled, "*请选择任务*", "*暂无任务*", "*暂无校验报告*", disabled, disabled
    try:
        job = validate_ingestion_job(job_id, markdown=markdown)
    except Exception as exc:
        print(f"草稿校验失败：{exc}")
        current = get_ingestion_job(job_id)
        view = _job_view(current)
        return (
            view[0],
            view[1],
            view[2],
            view[3],
            view[4],
            view[5],
            f"{view[6]}\n\n校验暂时失败，请稍后重试。",
            view[7],
            view[8],
            view[9],
        )
    return _job_view(job)


def commit_job(job_id: str, markdown: str, overwrite: bool, source_type: str, query: str):
    if not job_id:
        return (
            "请先选择一个草稿就绪的任务。",
            *refresh_documents(source_type, query, 1),
            "*暂无任务*",
            "*暂无校验报告*",
            gr.update(interactive=False),
            gr.update(interactive=False),
        )
    try:
        # English reviewers see a separately validated English projection, but
        # the canonical commit must still use the validated source draft. Do
        # not depend on a hidden browser field to carry that source document.
        commit_markdown = markdown
        if DATABASE_LOCALE == "en":
            current_job = get_ingestion_job(job_id)
            commit_markdown = current_job.draft_markdown
        result = commit_ingestion_job(
            job_id=job_id,
            edited_markdown=commit_markdown,
            overwrite=bool(overwrite),
            refresh_index=True,
        )
    except Exception as exc:
        print(f"文献入库失败：{exc}")
        job = get_ingestion_job(job_id)
        failure_message = _t(
            "入库未完成；正式库未发生部分更新，草稿已保留，可根据下方错误代码直接重试。",
            "The commit did not complete. No partial update reached the formal library; the draft is preserved and can be retried using the error details below.",
        )
        return (
            failure_message,
            *refresh_documents(source_type, query, 1),
            _format_job_status(job),
            _format_validation_report(job),
            gr.update(interactive=_commit_enabled(job)),
            gr.update(interactive=_retry_enabled(job)),
        )
    clear_document_cache(result.target_kb)
    job = get_ingestion_job(job_id)
    message = _t(
        f"文献已成功写入知识库并刷新索引。正式编号：`{result.doc_id}`。",
        f"The document was committed and the searchable index was refreshed. Formal ID: `{result.doc_id}`.",
    )
    return (
        message,
        *refresh_documents(source_type, query, 1),
        _format_job_status(job),
        _format_validation_report(job),
        gr.update(interactive=_commit_enabled(job)),
        gr.update(interactive=_retry_enabled(job)),
    )


def commit_job_batch(
    batch_job_ids,
    current_job_id: str,
    current_markdown: str,
    overwrite: bool,
    source_type: str,
    query: str,
):
    """Confirm every ready document in one click using safe sequential commits."""

    jobs = _load_batch_jobs(batch_job_ids or ([current_job_id] if current_job_id else []))
    current = next((job for job in jobs if job.job_id == current_job_id), jobs[0] if jobs else None)
    if not _batch_commit_enabled(jobs):
        message = _t(
            "统一确认尚不可用：请等待全部文献归纳完成，并先处理校验失败的草稿。",
            "Unified confirmation is not available yet. Wait for every document to finish and resolve any failed validation first.",
        )
        current_view = _job_view(current) if current else open_job("")
        return (
            message,
            *refresh_documents(source_type, query, 1),
            *current_view,
            _format_batch_status(jobs),
            gr.update(interactive=False),
        )

    committed_lines: list[str] = []
    failed_lines: list[str] = []
    for job in jobs:
        if job.status == "committed":
            continue
        filename = _job_filename(job)
        edited_markdown = job.draft_markdown
        if (
            DATABASE_LOCALE != "en"
            and job.job_id == current_job_id
            and (current_markdown or "").strip()
        ):
            edited_markdown = current_markdown
        try:
            result = commit_ingestion_job(
                job_id=job.job_id,
                edited_markdown=edited_markdown,
                overwrite=bool(overwrite),
                refresh_index=True,
            )
            if result.status != "committed":
                failed_lines.append(f"- {filename}: `{result.status}`")
                continue
            clear_document_cache(result.target_kb)
            committed_lines.append(f"- {filename}: `{result.doc_id}`")
        except Exception as exc:
            print(f"批次文献入库失败 {job.job_id}：{exc}")
            failed_lines.append(f"- {filename}: {exc}")

    refreshed_jobs = _load_batch_jobs([job.job_id for job in jobs])
    refreshed_current = next(
        (job for job in refreshed_jobs if job.job_id == current_job_id),
        refreshed_jobs[0] if refreshed_jobs else current,
    )
    success_count = len(committed_lines)
    failure_count = len(failed_lines)
    report_lines = [
        _t(
            f"统一确认完成：成功入库 {success_count} 篇，未完成 {failure_count} 篇。",
            f"Unified confirmation finished: {success_count} committed, {failure_count} not completed.",
        )
    ]
    if committed_lines:
        report_lines.extend(
            [_t("\n**已入库**", "\n**Committed**"), *committed_lines]
        )
    if failed_lines:
        report_lines.extend(
            [
                _t("\n**需处理或重试**", "\n**Needs attention or retry**"),
                *failed_lines,
                _t(
                    "已成功入库的文献不会重复写入；修正失败项后可再次统一确认。",
                    "Documents already committed will not be written twice. Fix the failed items, then run unified confirmation again.",
                ),
            ]
        )
    current_view = _job_view(refreshed_current) if refreshed_current else open_job("")
    return (
        "\n".join(report_lines),
        *refresh_documents(source_type, query, 1),
        *current_view,
        _format_batch_status(refreshed_jobs),
        gr.update(interactive=_batch_commit_enabled(refreshed_jobs)),
    )


def retry_index(job_id: str, source_type: str, query: str):
    if not job_id:
        return (
            "请先选择需要重试索引的任务。",
            *refresh_documents(source_type, query, 1),
            "*暂无任务*",
            gr.update(interactive=False),
        )
    try:
        result = retry_ingestion_job_index(job_id)
    except Exception as exc:
        print(f"索引重试失败：{exc}")
        job = get_ingestion_job(job_id)
        return (
            "索引刷新暂时失败，请稍后重试。",
            *refresh_documents(source_type, query, 1),
            _format_job_status(job),
            gr.update(interactive=_retry_enabled(job)),
        )
    job = get_ingestion_job(job_id)
    return (
        "索引已成功刷新。",
        *refresh_documents(source_type, query, 1),
        _format_job_status(job),
        gr.update(interactive=_retry_enabled(job)),
    )


DATABASE_CSS = """
.gradio-container {
    background: #0f172a !important;
}
footer {
    display: none !important;
}
.database-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    padding: 24px;
    border: 1px solid #334155;
    border-radius: 8px;
    background: #1e293b;
    margin-bottom: 24px;
}
.database-header h1 {
    margin: 0;
    color: #f8fafc;
    font-size: 1.75rem;
    font-weight: 600;
}
.database-header p {
    margin: 6px 0 0 0;
    color: #94a3b8;
    font-size: 0.95rem;
}
.database-header a {
    color: #d1fae5 !important;
    border: 1px solid #10b981;
    border-radius: 6px;
    padding: 8px 12px;
    text-decoration: none !important;
    white-space: nowrap;
}
.database-header a:hover {
    background: #064e3b;
}
.database-panel {
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 18px;
    background: #1e293b;
    color: #e2e8f0;
    max-height: 68vh;
    overflow: auto;
}
.database-panel pre,
.database-panel code,
.database-panel pre code,
.database-panel .codehilite,
.database-panel .highlight,
.database-panel .language-text,
.database-panel .language-mermaid,
.database-panel .mermaid {
    background: #111827 !important;
    color: #e2e8f0 !important;
}
.database-panel pre,
.database-panel .codehilite,
.database-panel .highlight,
.database-panel .mermaid {
    border: 1px solid #475569 !important;
    border-radius: 8px !important;
    box-shadow: inset 0 0 0 1px rgba(15, 23, 42, 0.45);
}
.database-panel pre {
    padding: 16px !important;
    overflow: auto;
}
.database-panel code {
    font-family: "IBM Plex Mono", Consolas, monospace !important;
    text-shadow: none !important;
}
.database-panel pre code {
    border: 0 !important;
    padding: 0 !important;
}
.database-panel .copy_code_button,
.database-panel button[title*="copy" i],
.database-panel button[aria-label*="copy" i] {
    background: #1e293b !important;
    color: #cbd5e1 !important;
    border: 1px solid #475569 !important;
}
.database-panel .copy_code_button:hover,
.database-panel button[title*="copy" i]:hover,
.database-panel button[aria-label*="copy" i]:hover {
    background: #334155 !important;
    color: #f8fafc !important;
}
.database-panel pre::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}
.database-panel pre::-webkit-scrollbar-track {
    background: #0f172a;
}
.database-panel pre::-webkit-scrollbar-thumb {
    background: #64748b;
    border-radius: 999px;
}
.database-toolbar {
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 16px;
    background: #1e293b;
    margin-bottom: 14px;
}
.database-toolbar .database-refresh-button {
    min-height: 72px !important;
    height: 100% !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    align-self: stretch !important;
    font-size: 1.05rem !important;
    line-height: 1.25 !important;
    text-align: center !important;
}
.database-table-wrap {
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 12px;
    background: #1e293b;
}
.document-table-scroll {
    width: 100%;
    max-height: 560px;
    overflow: auto;
    contain: layout paint style;
}
.document-table {
    width: 100%;
    table-layout: fixed;
    border-collapse: collapse;
}
.document-table th,
.document-table td {
    padding: 9px 10px;
    border: 1px solid #334155;
    text-align: left;
    vertical-align: top;
    overflow: hidden;
    text-overflow: ellipsis;
}
.document-table th:nth-child(1) { width: 13%; }
.document-table th:nth-child(2) { width: 37%; }
.document-table th:nth-child(3) { width: 22%; }
.document-table th:nth-child(4) { width: 10%; }
.document-table th:nth-child(5) { width: 8%; }
.document-table th:nth-child(6) { width: 10%; }
.document-table td:nth-child(2),
.document-table td:nth-child(3) {
    overflow-wrap: anywhere;
}
.document-table tr[data-document-key] {
    cursor: pointer;
}
.document-table tr[data-document-key]:focus-visible td,
.document-table tr[data-document-key][aria-selected="true"] td {
    background: #334155 !important;
    outline: 2px solid #10b981;
    outline-offset: -2px;
}
.document-table-empty {
    padding: 24px !important;
    color: #94a3b8 !important;
    text-align: center !important;
}
.database-table-wrap table {
    font-size: 0.88rem;
}
.database-table-wrap .table-container,
.database-table-wrap .table-wrap,
.database-table-wrap .virtual-table,
.database-table-wrap .virtual-table-viewport,
.database-table-wrap .header-table,
.database-table-wrap table,
.database-table-wrap thead,
.database-table-wrap tbody {
    background: #172033 !important;
    color: #e2e8f0 !important;
}
.database-table-wrap .header-cell,
.database-table-wrap th {
    background: #111827 !important;
    color: #f8fafc !important;
    border-color: #475569 !important;
    font-weight: 650 !important;
}
.database-table-wrap .virtual-row,
.database-table-wrap tr,
.database-table-wrap td,
.database-table-wrap .body-cell {
    background: #1e293b !important;
    color: #e2e8f0 !important;
    border-color: #334155 !important;
}
.database-table-wrap .virtual-row.row-odd,
.database-table-wrap tbody tr:nth-child(odd) td {
    background: #172033 !important;
}
.database-table-wrap .virtual-row:hover,
.database-table-wrap tbody tr:hover td {
    background: #263449 !important;
}
.database-table-wrap .body-cell,
.database-table-wrap .cell-wrap,
.database-table-wrap .text,
.database-table-wrap .wrap,
.database-table-wrap .header-content,
.database-table-wrap span,
.database-table-wrap p {
    color: #e2e8f0 !important;
}
.database-table-wrap .cell-menu-button,
.database-table-wrap button {
    background: transparent !important;
    color: #cbd5e1 !important;
}
.database-table-wrap ::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}
.database-table-wrap ::-webkit-scrollbar-track {
    background: #111827;
}
.database-table-wrap ::-webkit-scrollbar-thumb {
    background: #64748b;
    border-radius: 999px;
}
.database-table-wrap ::-webkit-scrollbar-thumb:hover {
    background: #94a3b8;
}
.database-help {
    color: #94a3b8;
    font-size: 0.9rem;
    margin: 0 0 10px 0;
}
.database-pagination {
    align-items: center;
    margin: 8px 0 4px;
}
.database-pagination .prose {
    margin: 0;
    text-align: center;
}
.database-pagination button {
    background: #334155 !important;
    border: 1px solid #475569 !important;
    color: #e2e8f0 !important;
}
.database-pagination button:hover:not(:disabled) {
    background: #475569 !important;
}
.ingestion-workbench {
    gap: 0;
}
.ingestion-section-title {
    margin-top: 22px;
    padding-top: 18px;
    border-top: 1px solid #334155;
}
.ingestion-section-title:first-child {
    margin-top: 0;
    padding-top: 0;
    border-top: 0;
}
.ingestion-submit-row,
.ingestion-meta-row,
.ingestion-action-row,
.ingestion-history-row {
    align-items: flex-end;
    gap: 14px;
}
.ingestion-submit-row label[data-testid$="-radio-label"] span {
    color: #0f172a !important;
}
.ingestion-submit-row label[data-testid$="-radio-label"].selected span {
    color: #065f46 !important;
    font-weight: 650;
}
.ingestion-workbench .job-status-panel {
    max-height: none;
    overflow: visible;
}
.job-status-panel code,
.job-status-panel pre,
.job-status-panel p {
    white-space: normal !important;
    overflow-wrap: anywhere;
    word-break: break-word;
}
.ingestion-workbench .draft-preview-panel {
    max-height: 72vh;
    overflow: auto;
}
.ingestion-workbench .validation-panel {
    max-height: 320px;
    overflow: auto;
}
@media (max-width: 900px) {
    .ingestion-submit-row,
    .ingestion-meta-row,
    .ingestion-action-row,
    .ingestion-history-row {
        align-items: stretch;
    }
    .database-panel {
        padding: 14px;
    }
}
"""

DATABASE_THEME = gr.themes.Base(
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

DOCUMENT_TABLE_JS = """
const openRow = (row) => {
    if (!row || !row.dataset.documentKey) return;
    for (const current of element.querySelectorAll("tr[data-document-key]")) {
        current.setAttribute("aria-selected", current === row ? "true" : "false");
    }
    trigger("document_select", {key: row.dataset.documentKey});
};
element.addEventListener("click", (event) => {
    openRow(event.target.closest("tr[data-document-key]"));
});
element.addEventListener("keydown", (event) => {
    if (event.key !== "Enter" && event.key !== " ") return;
    const row = event.target.closest("tr[data-document-key]");
    if (!row) return;
    event.preventDefault();
    openRow(row);
});
"""


def create_database_demo():
    with gr.Blocks(
        title=_t("SSBR 数据库", "SSBR Database"),
    ) as demo:
        gr.HTML(
            """
            <div class="database-header">
                <div>
                    <h1>{title}</h1>
                    <p>{subtitle}</p>
                </div>
            </div>
            """.format(
                title=_t("SSBR 数据库", "SSBR Database"),
                subtitle=_t(
                    "浏览本地 Markdown 知识文档，并将上传文献归纳为可确认入库的草稿",
                    "Browse local Markdown knowledge documents and turn uploaded literature into reviewable ingestion drafts",
                ),
            )
        )

        with gr.Tabs():
            with gr.TabItem(_t("文档库", "Document Library"), id="documents"):
                page_state = gr.State(1)
                with gr.Group(elem_classes="database-toolbar"):
                    with gr.Row():
                        source_filter = gr.Dropdown(
                            choices=SOURCE_CHOICES,
                            value="all",
                            label=_t("知识库", "Knowledge base"),
                            interactive=True,
                        )
                        query_filter = gr.Textbox(
                            label=_t("检索", "Search"),
                            placeholder=_t("标题、作者、关键词或正文片段", "Title, author, keyword, or text excerpt"),
                        )
                        refresh_btn = gr.Button(
                            _t("刷新", "Refresh"),
                            variant="primary",
                            elem_classes="database-refresh-button",
                        )
                    doc_count = gr.Markdown("")

                with gr.Row():
                    with gr.Column(scale=3, elem_classes="database-table-wrap"):
                        gr.HTML(
                            f'<p class="database-help">{_t("点击表格中的任意文档，或使用表格下方的文档列表打开完整摘要。", "Click any document in the table, or use the document list below it, to open the full summary.")}</p>'
                        )
                        docs_table = gr.HTML(
                            value=_render_document_table([]),
                            elem_classes="document-table-output",
                            js_on_load=DOCUMENT_TABLE_JS,
                        )
                        with gr.Row(elem_classes="database-pagination"):
                            previous_page_btn = gr.Button(_t("上一页", "Previous"), interactive=False)
                            page_status = gr.Markdown(_t("第 **1** 页，共 **1** 页", "Page **1** of **1**"))
                            next_page_btn = gr.Button(_t("下一页", "Next"), interactive=False)
                        document_dropdown = gr.Dropdown(
                            choices=[],
                            label=_t("或从列表打开文档", "Or open a document from the list"),
                            interactive=True,
                        )
                    with gr.Column(scale=4):
                        gr.Markdown(_t("### 文档详情", "### Document Details"))
                        document_preview = gr.Markdown(elem_classes="database-panel")
                        source_pdf_download = gr.DownloadButton(
                            _t("下载源 PDF", "Download source PDF"),
                            visible=False,
                            interactive=False,
                            variant="secondary",
                        )

            with gr.TabItem(_t("上传归纳", "Upload and Summarize"), id="ingest"):
                with gr.Column(elem_classes="ingestion-workbench"):
                    batch_job_ids = gr.State([])
                    gr.Markdown(_t("### 1. 提交文献", "### 1. Submit Literature"), elem_classes="ingestion-section-title")
                    gr.Markdown(
                        _t(
                            "一次可选择 **1–5 个 PDF**。每篇文献会独立归纳和校验，全部草稿就绪后可统一确认入库。",
                            "Select **1–5 PDFs** at once. Each document is summarized and validated independently; unified confirmation becomes available when every draft is ready.",
                        )
                    )
                    with gr.Row(elem_classes="ingestion-submit-row"):
                        with gr.Column(scale=2):
                            upload_file = gr.File(
                                label=_t("PDF 文献（1–5 篇）", "PDF literature (1–5 files)"),
                                file_types=[".pdf"],
                                type="filepath",
                                file_count="multiple",
                            )
                        with gr.Column(scale=1):
                            target_kb = gr.Radio(
                                choices=TARGET_CHOICES,
                                value="thesis",
                                label=_t("目标知识库", "Target knowledge base"),
                            )
                            source_category = gr.Dropdown(
                                choices=EXTENDED_CATEGORY_CHOICES,
                                value="journal",
                                label=_t("文献类型", "Document type"),
                                visible=False,
                            )
                    with gr.Row(elem_classes="ingestion-meta-row"):
                        title_hint = gr.Textbox(label=_t("标题线索（仅单篇可选）", "Title hint (single file only)"), placeholder=_t("批量上传时请留空", "Leave blank for a batch"))
                        sample_id = gr.Textbox(label=_t("文献标签（仅单篇可选）", "Document label (single file only)"), placeholder=_t("批量上传时由系统分别生成", "Generated separately for a batch"))
                        created_by = gr.Textbox(label=_t("提交人", "Submitted by"), placeholder=_t("可选，仅用于审计", "Optional; used only for auditing"))
                    with gr.Row(elem_classes="ingestion-action-row"):
                        allow_duplicate = gr.Checkbox(label=_t("允许重复 PDF 草稿", "Allow a duplicate PDF draft"), value=False)
                        submit_btn = gr.Button(_t("提交批量后台归纳", "Submit batch for background summarization"), variant="primary")
                    commit_status = gr.Markdown("")

                    gr.Markdown(_t("### 2. 批次与任务状态", "### 2. Batch and Job Status"), elem_classes="ingestion-section-title")
                    batch_status = gr.Markdown(
                        _t("*暂无批次*", "*No batch selected*"),
                        elem_classes=["database-panel", "batch-status-panel"],
                    )
                    with gr.Row(elem_classes="ingestion-history-row"):
                        job_history = gr.Dropdown(
                            choices=[],
                            label=_t("打开已有任务", "Open an existing job"),
                            interactive=True,
                            scale=3,
                        )
                        refresh_job_btn = gr.Button(_t("刷新任务状态", "Refresh job status"), scale=1)
                    current_job_id = gr.Textbox(label=_t("当前任务 ID", "Current job ID"), visible=False)
                    job_poll_timer = gr.Timer(value=JOB_STATUS_POLL_INTERVAL_SECONDS, active=False)
                    job_status = gr.Markdown(
                        _t("*暂无任务*", "*No job*"),
                        elem_classes=["database-panel", "job-status-panel"],
                    )

                    gr.Markdown(_t("### 3. 草稿与校验", "### 3. Draft and Validation"), elem_classes="ingestion-section-title")
                    draft_editor = gr.Textbox(
                        label=_t("Markdown 草稿", "Markdown draft"),
                        lines=24,
                        max_lines=36,
                        interactive=False,
                        visible=False,
                    )
                    with gr.Row(elem_classes="ingestion-action-row"):
                        save_draft_btn = gr.Button(
                            _t("保存草稿", "Save draft"),
                            interactive=False,
                            visible=DATABASE_LOCALE != "en",
                        )
                        validate_draft_btn = gr.Button(
                            _t("重新校验", "Validate again"),
                            interactive=False,
                            visible=DATABASE_LOCALE != "en",
                        )
                    draft_preview = gr.Markdown(
                        _t("*草稿尚未生成。*", "*Draft has not been generated.*"),
                        elem_classes=["database-panel", "draft-preview-panel"],
                    )
                    gr.Markdown(_t("### 校验报告", "### Validation Report"))
                    validation_report = gr.Markdown(
                        _t("*暂无校验报告*", "*No validation report*"),
                        elem_classes=["database-panel", "validation-panel"],
                    )
                    with gr.Row(elem_classes="ingestion-action-row"):
                        overwrite_existing = gr.Checkbox(label=_t("覆盖同 ID 文档", "Overwrite document with the same ID"), value=False)
                        commit_btn = gr.Button(_t("确认当前文献入库", "Commit current document"), interactive=False)
                        commit_batch_btn = gr.Button(
                            _t("统一确认本批次并入库", "Confirm and commit this batch"),
                            variant="primary",
                            interactive=False,
                        )
                        retry_index_btn = gr.Button(_t("重试索引刷新", "Retry index refresh"), interactive=False)

        refresh_outputs = [
            docs_table,
            document_dropdown,
            document_preview,
            source_pdf_download,
            doc_count,
            page_state,
            page_status,
            previous_page_btn,
            next_page_btn,
        ]
        refresh_documents_ui = _document_table_callback(refresh_documents)
        refresh_first_page_ui = _document_table_callback(refresh_first_page)
        refresh_from_disk_ui = _document_table_callback(refresh_from_disk)
        previous_document_page_ui = _document_table_callback(previous_document_page)
        next_document_page_ui = _document_table_callback(next_document_page)
        preview_document_ui = _localized_callback(preview_document_with_pdf)
        preview_document_event_ui = _localized_callback(
            preview_document_with_pdf_event
        )
        page_inputs = [source_filter, query_filter, page_state]
        demo.load(refresh_documents_ui, inputs=page_inputs, outputs=refresh_outputs)
        demo.load(lambda: _localize_database_output(gr.update(choices=_job_choices())), outputs=job_history)
        refresh_btn.click(refresh_from_disk_ui, inputs=page_inputs, outputs=refresh_outputs)
        source_filter.change(refresh_first_page_ui, inputs=[source_filter, query_filter], outputs=refresh_outputs)
        query_filter.submit(refresh_first_page_ui, inputs=[source_filter, query_filter], outputs=refresh_outputs)
        previous_page_btn.click(previous_document_page_ui, inputs=page_inputs, outputs=refresh_outputs)
        next_page_btn.click(next_document_page_ui, inputs=page_inputs, outputs=refresh_outputs)
        document_dropdown.change(
            preview_document_ui,
            inputs=document_dropdown,
            outputs=[document_preview, source_pdf_download],
        )
        docs_table.document_select(
            preview_document_event_ui,
            outputs=[document_preview, source_pdf_download],
        )
        job_view_outputs = [
            current_job_id,
            job_history,
            draft_editor,
            save_draft_btn,
            validate_draft_btn,
            draft_preview,
            job_status,
            validation_report,
            commit_btn,
            retry_index_btn,
        ]
        batch_job_view_outputs = [
            batch_job_ids,
            *job_view_outputs,
            batch_status,
            commit_batch_btn,
        ]
        submit_job_event = submit_btn.click(
            _localized_callback(submit_job_batch),
            inputs=[upload_file, target_kb, title_hint, sample_id, source_category, allow_duplicate, created_by],
            outputs=[
                batch_job_ids,
                upload_file,
                *job_view_outputs,
                batch_status,
                commit_status,
                commit_batch_btn,
            ],
        )
        submit_job_event.then(
            start_job_polling,
            inputs=[current_job_id, batch_job_ids],
            outputs=job_poll_timer,
            show_progress="hidden",
        )
        open_job_event = job_history.input(
            _localized_callback(open_job_batch),
            inputs=job_history,
            outputs=batch_job_view_outputs,
        )
        open_job_event.then(
            start_job_polling,
            inputs=[current_job_id, batch_job_ids],
            outputs=job_poll_timer,
            show_progress="hidden",
        )
        refresh_job_event = refresh_job_btn.click(
            _localized_callback(poll_job_batch),
            inputs=[current_job_id, batch_job_ids],
            outputs=[*job_view_outputs, batch_status, commit_batch_btn, job_poll_timer],
            show_progress="hidden",
        )
        job_poll_timer.tick(
            _localized_callback(poll_job_batch),
            inputs=[current_job_id, batch_job_ids],
            outputs=[*job_view_outputs, batch_status, commit_batch_btn, job_poll_timer],
            show_progress="hidden",
            queue=False,
            trigger_mode="always_last",
            concurrency_limit=1,
        )
        # Only the Chinese interface exposes an editable canonical draft. The
        # English interface receives only its English projection and therefore
        # has no editor-to-preview event at all.
        if DATABASE_LOCALE != "en":
            draft_editor.input(lambda text: text, inputs=draft_editor, outputs=draft_preview)
        draft_editor.change(lambda text: gr.update(interactive=bool(text)), inputs=draft_editor, outputs=save_draft_btn)
        draft_editor.change(lambda text: gr.update(interactive=bool(text)), inputs=draft_editor, outputs=validate_draft_btn)
        save_draft_event = save_draft_btn.click(
            _localized_callback(save_draft),
            inputs=[current_job_id, draft_editor],
            outputs=job_view_outputs,
        )
        save_draft_event.then(
            _localized_callback(refresh_batch_status),
            inputs=batch_job_ids,
            outputs=[batch_status, commit_batch_btn],
            show_progress="hidden",
        )
        validate_draft_event = validate_draft_btn.click(
            _localized_callback(validate_draft),
            inputs=[current_job_id, draft_editor],
            outputs=job_view_outputs,
        )
        validate_draft_event.then(
            _localized_callback(refresh_batch_status),
            inputs=batch_job_ids,
            outputs=[batch_status, commit_batch_btn],
            show_progress="hidden",
        )
        commit_job_event = commit_btn.click(
            _document_table_callback(commit_job, table_index=1),
            inputs=[current_job_id, draft_editor, overwrite_existing, source_filter, query_filter],
            outputs=[
                commit_status,
                *refresh_outputs,
                job_status,
                validation_report,
                commit_btn,
                retry_index_btn,
            ],
        )
        commit_job_event.then(
            _localized_callback(refresh_batch_status),
            inputs=batch_job_ids,
            outputs=[batch_status, commit_batch_btn],
            show_progress="hidden",
        )
        commit_batch_btn.click(
            _document_table_callback(commit_job_batch, table_index=1),
            inputs=[
                batch_job_ids,
                current_job_id,
                draft_editor,
                overwrite_existing,
                source_filter,
                query_filter,
            ],
            outputs=[
                commit_status,
                *refresh_outputs,
                *job_view_outputs,
                batch_status,
                commit_batch_btn,
            ],
            concurrency_limit=1,
        )
        retry_index_event = retry_index_btn.click(
            _document_table_callback(retry_index, table_index=1),
            inputs=[current_job_id, source_filter, query_filter],
            outputs=[
                commit_status,
                *refresh_outputs,
                job_status,
                retry_index_btn,
            ],
        )
        retry_index_event.then(
            _localized_callback(refresh_batch_status),
            inputs=batch_job_ids,
            outputs=[batch_status, commit_batch_btn],
            show_progress="hidden",
        )

    return demo

