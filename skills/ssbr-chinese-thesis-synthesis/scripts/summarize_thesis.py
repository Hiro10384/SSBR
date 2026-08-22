#!/usr/bin/env python3
"""Summarize one extracted thesis with an OpenAI-compatible LLM."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any

import yaml

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def load_env(start: Path) -> None:
    for parent in [start, *start.parents]:
        env_path = parent / ".env"
        if not env_path.is_file():
            continue
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
        return


def filename_metadata(filename: str) -> tuple[str, str | None]:
    stem = Path(filename).stem
    stem = re.sub(r"\s*\(\d+\)$", "", stem)
    if "_" in stem:
        title, author = stem.rsplit("_", 1)
        return title.strip(), author.strip() or None
    return stem.strip(), None


def extract_json(text: str) -> dict[str, Any]:
    text = text.strip()
    fenced = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, flags=re.DOTALL)
    if fenced:
        text = fenced.group(1)
    else:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            text = text[start : end + 1]
    data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("LLM JSON response must be an object")
    return data


def normalize_page(value: Any, pdf_pages: int) -> int:
    match = re.search(r"\d+", str(value or ""))
    if not match:
        raise ValueError(f"missing PDF page evidence: {value!r}")
    page = int(match.group())
    if page < 1 or page > pdf_pages:
        raise ValueError(f"PDF page {page} outside valid range 1-{pdf_pages}")
    return page


def validate_facts(facts: dict[str, Any], pdf_pages: int) -> None:
    required_metadata = ["title", "author"]
    missing = [
        field for field in required_metadata
        if facts.get(field) in {None, "", "未可靠提取"}
    ]
    if missing:
        raise ValueError(f"missing required thesis metadata: {', '.join(missing)}")
    normalize_page(facts.get("research_scope_page"), pdf_pages)
    systems = facts.get("systems")
    if not isinstance(systems, list) or not systems:
        raise ValueError("systems must contain at least one evidence-backed research system")
    for index, system in enumerate(systems, 1):
        if not isinstance(system, dict):
            raise ValueError(f"system {index} must be an object")
        normalize_page(system.get("mechanism_page"), pdf_pages)
        results = system.get("results")
        if not isinstance(results, list) or not results:
            raise ValueError(f"system {index} has no evidence-backed results")
        for result_index, result in enumerate(results, 1):
            if not isinstance(result, dict):
                raise ValueError(f"system {index} result {result_index} must be an object")
            normalize_page(result.get("page"), pdf_pages)
    normalize_page(facts.get("cross_system_page"), pdf_pages)


def clean(value: Any, default: str = "未可靠提取") -> str:
    if value is None:
        return default
    if isinstance(value, list):
        items = [clean(item, "") for item in value]
        text = "、".join(item for item in items if item)
        return text or default
    if isinstance(value, dict):
        text = "；".join(f"{key}：{clean(item, '')}" for key, item in value.items())
        return text or default
    text = re.sub(r"\s+", " ", str(value)).strip()
    return text or default


def yaml_value(value: Any) -> Any:
    return None if value in {"", "null", "None", "未可靠提取"} else value


def render_summary(source: dict[str, Any], facts: dict[str, Any]) -> str:
    pdf_pages = int(source["pdf_pages"])
    title0, author0 = filename_metadata(source["source_filename"])
    title = clean(facts.get("title"), title0)
    author = clean(facts.get("author"), author0 or "未可靠提取")
    systems = facts.get("systems") if isinstance(facts.get("systems"), list) else []
    systems = [item for item in systems if isinstance(item, dict)][:4]
    keywords = facts.get("keywords") if isinstance(facts.get("keywords"), list) else []
    keywords = [clean(item, "") for item in keywords if clean(item, "")]
    if not keywords:
        keywords = ["溶聚丁苯橡胶", "SSBR", title]

    metadata = {
        "thesis_id": source["thesis_id"],
        "knowledge_base": "thesis",
        "language": "zh-CN",
        "title": title,
        "author": yaml_value(author),
        "institution": yaml_value(clean(facts.get("institution"))),
        "degree": facts.get("degree") if facts.get("degree") in {"硕士", "博士"} else None,
        "discipline": yaml_value(clean(facts.get("discipline"))),
        "advisor": yaml_value(clean(facts.get("advisor"))),
        "year": facts.get("year") if isinstance(facts.get("year"), int) else None,
        "source_pdf": source["source_pdf"].replace("\\", "/"),
        "source_sha256": source["sha256"],
        "pdf_pages": pdf_pages,
        "text_quality": source["quality_status"],
        "ssbr_relevance": facts.get("ssbr_relevance")
        if facts.get("ssbr_relevance") in {"high", "medium", "low"}
        else "medium",
        "research_system_count": len(systems),
        "keywords": keywords[:20],
        "created_at": date.today().isoformat(),
        "updated_at": date.today().isoformat(),
    }
    yaml_text = yaml.safe_dump(
        metadata,
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    ).strip()

    scope_page = normalize_page(facts.get("research_scope_page"), pdf_pages)
    innovations = facts.get("innovations") if isinstance(facts.get("innovations"), list) else []
    innovation_lines = []
    for index, item in enumerate(innovations[:5], start=1):
        if isinstance(item, dict):
            text = clean(item.get("text"))
            page = normalize_page(item.get("page"), pdf_pages)
        else:
            text = clean(item)
            page = scope_page
        innovation_lines.append(f"{index}. {text}（PDF p.{page}，L2，reported）")
    if not innovation_lines:
        innovation_lines.append("1. 未可靠提取到独立创新点；不使用摘要内容代替创新证据。")

    system_blocks = []
    for index, system in enumerate(systems, start=1):
        results = system.get("results") if isinstance(system.get("results"), list) else []
        result_rows = []
        for result in results[:8]:
            if not isinstance(result, dict):
                continue
            page = normalize_page(result.get("page"), pdf_pages)
            level = result.get("level") if result.get("level") in {"L1", "L2", "L3", "L4"} else "L2"
            result_rows.append(
                "| {metric} | {condition} | {finding} | {comparison} | PDF p.{page}，{level}，reported |".format(
                    metric=clean(result.get("metric")),
                    condition=clean(result.get("condition"), "-"),
                    finding=clean(result.get("finding")),
                    comparison=clean(result.get("comparison"), "-"),
                    page=page,
                    level=level,
                )
            )
        mechanism_page = normalize_page(system.get("mechanism_page"), pdf_pages)
        block = f"""### SYS-{index:02d}：{clean(system.get("name"), f"实验体系{index}")}

- **研究目的**：{clean(system.get("purpose"))}
- **基体与填料**：{clean(system.get("materials"))}
- **改性/官能化路线**：{clean(system.get("route"))}
- **变量与对照**：{clean(system.get("variables"))}
- **关键工艺条件**：{clean(system.get("conditions"))}
- **表征方法**：{clean(system.get("methods"))}

#### 关键结果

| 性能或结构指标 | 样品/条件 | 数值或趋势 | 对照 | 证据 |
|---|---|---|---|---|
{chr(10).join(result_rows)}

#### 构效关系与机理

{clean(system.get("mechanism"))}（PDF p.{mechanism_page}，L4，reported）

#### 应用价值与限制

{clean(system.get("application_limits"))}
"""
        system_blocks.append(block)

    recommendation = facts.get("recommendation") if isinstance(facts.get("recommendation"), dict) else {}
    completeness = facts.get("completeness") if isinstance(facts.get("completeness"), dict) else {}
    quality_note = "；".join(source.get("quality_notes") or []) or "自动文本提取覆盖情况见 source.json。"
    original = source["source_pdf"].replace("\\", "/")

    return f"""---
{yaml_text}
---

# {title}

## 一句话总结

{clean(facts.get("overview"))}

## 论文信息

| 字段 | 内容 |
|---|---|
| 作者 | {author} |
| 学校 | {clean(facts.get("institution"))} |
| 学位/专业 | {clean(facts.get("degree"))} / {clean(facts.get("discipline"))} |
| 导师 | {clean(facts.get("advisor"))} |
| 年份 | {clean(facts.get("year"))} |
| 原始文件 | `{original}` |

## 研究范围与问题

{clean(facts.get("research_scope"))}（PDF p.{scope_page}，L2，reported）

## 核心创新点

{chr(10).join(innovation_lines)}

## 实验体系

{chr(10).join(system_blocks)}
## 跨体系结论

{clean(facts.get("cross_system_conclusion"))}（PDF p.{normalize_page(facts.get("cross_system_page"), pdf_pages)}，L4，reported）

## 面向 SSBR 推荐的知识

- **可复用策略**：{clean(recommendation.get("reusable_strategy"))}
- **适用条件**：{clean(recommendation.get("applicable_conditions"))}
- **预期收益**：{clean(recommendation.get("expected_benefits"))}
- **潜在代价**：{clean(recommendation.get("tradeoffs"))}
- **不可外推范围**：{clean(recommendation.get("non_transferable_scope"))}

## 数据完整性与提取限制

| 项目 | 状态 | 说明 |
|---|---|---|
| 元数据 | {clean(completeness.get("metadata_status"), "部分")} | {clean(completeness.get("metadata_note"))} |
| 配方与工艺 | {clean(completeness.get("process_status"), "部分")} | {clean(completeness.get("process_note"))} |
| 力学性能 | {clean(completeness.get("mechanical_status"), "部分")} | {clean(completeness.get("mechanical_note"))} |
| 动态性能 | {clean(completeness.get("dynamic_status"), "部分")} | {clean(completeness.get("dynamic_note"))} |
| 结构表征 | {clean(completeness.get("structure_status"), "部分")} | {clean(completeness.get("structure_note"))} |
| 形貌表征 | {clean(completeness.get("morphology_status"), "部分")} | {clean(completeness.get("morphology_note"))} |

文本提取质量标记为 `{source["quality_status"]}`。{quality_note}

## 检索关键词

{"、".join(keywords)}

## 来源

- 原始 PDF：`{original}`
- SHA-256：`{source["sha256"]}`
- 页码口径：`PDF_PAGE`，即 PDF 文件页序

---

*由 `ssbr-chinese-thesis-synthesis` 生成；格式版本 v1.0。*
"""


SYSTEM_PROMPT = """你是SSBR中文学位论文知识抽取专家。只根据用户提供的带PDF页码证据归纳，不得编造。
返回一个JSON对象，不要返回Markdown。缺失信息用null或“未可靠提取”。所有page字段必须使用证据中的PDF p.N。
区分论文作者报告的事实和你的推断；本任务只提取作者报告内容。不要杜撰精确数值。
systems应按独立实验章节或材料体系划分为1到4个。results优先记录明确数值；数值不可读时记录有方向的趋势。
JSON字段：
title, author, institution, degree(硕士/博士/null), discipline, advisor, year(integer/null),
ssbr_relevance(high/medium/low), overview, research_scope, research_scope_page,
innovations:[{text,page}],
systems:[{name,purpose,materials,route,variables,conditions,methods,
results:[{metric,condition,finding,comparison,page,level(L1/L2/L3/L4)}],
mechanism,mechanism_page,application_limits}],
cross_system_conclusion, cross_system_page,
recommendation:{reusable_strategy,applicable_conditions,expected_benefits,tradeoffs,non_transferable_scope},
completeness:{metadata_status,metadata_note,process_status,process_note,mechanical_status,mechanical_note,
dynamic_status,dynamic_note,structure_status,structure_note,morphology_status,morphology_note},
keywords:[string]。"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("thesis_dir", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--model")
    parser.add_argument(
        "--reuse-response",
        action="store_true",
        help="Render the saved full-model response without another API call",
    )
    args = parser.parse_args()
    thesis_dir = args.thesis_dir.resolve()
    summary_path = thesis_dir / "summary.md"
    if summary_path.exists() and not args.overwrite:
        print(json.dumps({"status": "exists", "summary": str(summary_path)}, ensure_ascii=False))
        return 0

    load_env(Path.cwd())
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("DASHSCOPE_API_KEY")
    base_url = os.environ.get("OPENAI_BASE_URL")
    model = args.model or os.environ.get(
        "THESIS_LLM_MODEL",
        "deepseek-v4-flash-0731",
    )
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY or DASHSCOPE_API_KEY is required")

    source = json.loads((thesis_dir / "source.json").read_text(encoding="utf-8"))
    if args.reuse_response:
        response_path = thesis_dir / "last_llm_response.txt"
        if not response_path.exists():
            raise RuntimeError(f"saved LLM response is missing: {response_path}")
        facts = extract_json(response_path.read_text(encoding="utf-8"))
        validate_facts(facts, int(source["pdf_pages"]))
        facts["generation_method"] = "llm_structured"
        (thesis_dir / "facts.json").write_text(
            json.dumps(facts, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        summary_path.write_text(render_summary(source, facts), encoding="utf-8")
        print(json.dumps({
            "status": "summarized_from_saved_response",
            "thesis_id": source["thesis_id"],
            "summary": str(summary_path),
        }, ensure_ascii=False))
        return 0
    evidence_path = thesis_dir / "evidence.md"
    if not evidence_path.exists():
        raise RuntimeError(f"evidence.md is missing: {evidence_path}")
    evidence = evidence_path.read_text(encoding="utf-8")
    title_hint, author_hint = filename_metadata(source["source_filename"])
    user_prompt = (
        f"文件名推定题目：{title_hint}\n文件名推定作者：{author_hint}\n"
        f"PDF总页数：{source['pdf_pages']}\n\n{evidence}"
    )
    if not base_url:
        base_url = "https://api.openai.com/v1"
    endpoint = base_url.rstrip("/") + "/chat/completions"
    last_error = None
    for attempt in range(3):
        try:
            payload = {
                "model": model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                "temperature": 0.1,
                "max_tokens": 5000,
                "response_format": {"type": "json_object"},
            }
            if model.lower() == "deepseek-v4-flash-0731":
                payload["enable_thinking"] = True
            request = urllib.request.Request(
                endpoint,
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            with urllib.request.urlopen(request, timeout=180) as response:
                response_data = json.loads(response.read().decode("utf-8"))
            message = response_data["choices"][0]["message"]
            raw = message.get("content") or ""
            if not raw:
                raw = message.get("reasoning_content") or ""
            (thesis_dir / "last_llm_response.txt").write_text(
                raw,
                encoding="utf-8",
            )
            facts = extract_json(raw)
            validate_facts(facts, int(source["pdf_pages"]))
            facts["generation_method"] = "llm_structured"
            (thesis_dir / "facts.json").write_text(
                json.dumps(facts, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            summary_path.write_text(render_summary(source, facts), encoding="utf-8")
            print(json.dumps({
                "status": "summarized",
                "thesis_id": source["thesis_id"],
                "model": model,
                "summary": str(summary_path),
            }, ensure_ascii=False))
            return 0
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            last_error = RuntimeError(f"HTTP {exc.code}: {detail[:1000]}")
        except Exception as exc:
            last_error = exc
    raise RuntimeError(f"summary generation failed after 3 attempts: {last_error}")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(json.dumps({"status": "error", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(1)
