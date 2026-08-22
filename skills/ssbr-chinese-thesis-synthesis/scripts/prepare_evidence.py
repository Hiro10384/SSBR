#!/usr/bin/env python3
"""Prepare compact, page-tagged evidence for thesis summarization."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


KEYWORDS = [
    "摘要", "目录", "结论", "创新", "溶聚丁苯橡胶", "SSBR", "丁苯橡胶",
    "官能化", "白炭黑", "炭黑", "填料", "胎面", "滚动阻力", "抗湿滑",
    "耐磨", "拉伸强度", "断裂伸长率", "DMA", "tan", "Payne", "NMR",
    "核磁", "GPC", "DSC", "TEM", "SEM", "相互作用", "机理",
]


def parse_pages(content: str) -> dict[int, str]:
    parts = re.split(r"<!-- PDF_PAGE:(\d+) -->\n## PDF Page \d+\n\n", content)[1:]
    return {int(parts[i]): parts[i + 1].strip() for i in range(0, len(parts), 2)}


def page_score(page_no: int, text: str, total_pages: int) -> int:
    score = 0
    compact = re.sub(r"\s+", "", text)
    for keyword in KEYWORDS:
        count = compact.lower().count(keyword.lower())
        score += min(count, 4)
    if page_no <= 12:
        score += 3
    if page_no > max(1, total_pages - 12):
        score += 5
    if "结论" in compact or "摘要" in compact:
        score += 8
    return score


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("thesis_dir", type=Path)
    parser.add_argument("--max-pages", type=int, default=28)
    parser.add_argument("--max-chars-per-page", type=int, default=2600)
    args = parser.parse_args()

    thesis_dir = args.thesis_dir.resolve()
    source = json.loads((thesis_dir / "source.json").read_text(encoding="utf-8"))
    content = (thesis_dir / "extracted_text.md").read_text(encoding="utf-8")
    pages = parse_pages(content)
    total_pages = len(pages)
    mandatory = set(range(1, min(total_pages, 8) + 1))
    mandatory.update(range(max(1, total_pages - 9), total_pages + 1))
    ranked = sorted(
        pages,
        key=lambda page_no: (page_score(page_no, pages[page_no], total_pages), -page_no),
        reverse=True,
    )
    selected = list(sorted(mandatory))
    for page_no in ranked:
        if page_no not in mandatory:
            selected.append(page_no)
        if len(selected) >= args.max_pages:
            break
    selected = sorted(set(selected))

    blocks = [
        f"# Evidence for {source['source_filename']}",
        "",
        f"- thesis_id: {source['thesis_id']}",
        f"- source_sha256: {source['sha256']}",
        f"- pdf_pages: {source['pdf_pages']}",
        f"- text_quality: {source['quality_status']}",
        "",
    ]
    for page_no in selected:
        text = re.sub(r"\n{3,}", "\n\n", pages[page_no]).strip()
        blocks.extend([
            f"## PDF p.{page_no}",
            text[: args.max_chars_per_page],
            "",
        ])
    output = thesis_dir / "evidence.md"
    output.write_text("\n".join(blocks), encoding="utf-8")
    print(json.dumps({
        "thesis_id": source["thesis_id"],
        "selected_pages": selected,
        "selected_page_count": len(selected),
        "evidence_chars": output.stat().st_size,
        "output": str(output),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
