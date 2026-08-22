#!/usr/bin/env python3
"""Prepare compact, page-tagged evidence for English thesis summarization."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


KEYWORDS = [
    "abstract", "table of contents", "contents", "conclusion", "conclusions",
    "recommendations", "novelty", "introduction", "experimental",
    "materials and methods", "results and discussion", "SSBR", "S-SBR",
    "solution styrene-butadiene rubber", "styrene-butadiene rubber",
    "functionalized", "functionalization", "silica", "carbon black", "filler",
    "tire tread", "tyre tread", "rolling resistance", "wet grip", "wet skid",
    "abrasion", "tensile strength", "elongation at break", "modulus", "hardness",
    "DMA", "tan delta", "tan δ", "Payne", "NMR", "FTIR", "GPC", "DSC",
    "TEM", "SEM", "crosslink density", "bound rubber", "rubber-filler",
    "filler-rubber", "silane", "coupling agent", "mechanism",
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
    compact_l = compact.lower()
    if "conclusion" in compact_l or "abstract" in compact_l:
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
