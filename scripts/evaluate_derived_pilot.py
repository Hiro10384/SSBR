"""Evaluate the Journal-008 derived-document pilot against its source contract."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.derived_batch import validate_staged_output
from scripts.derived_contract import INTERPRETATION_TYPES, parse_derived_document


CJK_RE = re.compile(r"[\u3400-\u9fff]")
REQUIRED_EN_HEADINGS = (
    "## Document Identity and Scope",
    "## Professional Summary",
    "## Methods and Conditions",
    "## Structured Results and Comparisons",
    "## Evidence-Bounded Professional Interpretation",
    "## Professional Boundaries and Limitations",
    "## Source Traceability",
)


def _check(name: str, passed: bool, evidence: str) -> dict[str, Any]:
    return {
        "name": name,
        "passed": bool(passed),
        "evidence": evidence,
    }


def _structured_results_section(text: str) -> str:
    heading = "## Structured Results and Comparisons"
    start = text.find(heading)
    if start < 0:
        return ""
    end = text.find("\n## ", start + len(heading))
    return text[start:] if end < 0 else text[start:end]


def evaluate_pilot(
    package_dir: str | Path,
    output_dir: str | Path,
) -> dict[str, Any]:
    package = Path(package_dir).resolve()
    output = Path(output_dir).resolve()
    validation = validate_staged_output(package, output)
    manifest = json.loads(
        (output / "_derived_manifest.json").read_text(encoding="utf-8")
    )
    checks: list[dict[str, Any]] = []
    all_en = ""
    all_zh = ""
    total_page_locators = 0
    available_domains: list[str] = []
    for domain in INTERPRETATION_TYPES:
        base = output / f"{domain}.md"
        zh = output / f"{domain}_zh.md"
        en = output / f"{domain}_en.md"
        base_bytes = base.read_bytes()
        zh_bytes = zh.read_bytes()
        en_text = en.read_text(encoding="utf-8")
        zh_text = zh.read_text(encoding="utf-8")
        parsed_en = parse_derived_document(en_text)
        total_page_locators += len(parsed_en.page_locators)
        if parsed_en.metadata["availability"] == "available":
            available_domains.append(domain)
        checks.append(
            _check(
                f"{domain}: base/zh byte identity",
                base_bytes == zh_bytes,
                f"{base.name} and {zh.name}",
            )
        )
        checks.append(
            _check(
                f"{domain}: English contains no CJK",
                CJK_RE.search(en_text) is None,
                f"CJK count={len(CJK_RE.findall(en_text))}",
            )
        )
        missing_headings = [
            heading for heading in REQUIRED_EN_HEADINGS if heading not in en_text
        ]
        checks.append(
            _check(
                f"{domain}: complete professional structure",
                not missing_headings,
                (
                    "all required sections present"
                    if not missing_headings
                    else f"missing={missing_headings}"
                ),
            )
        )
        all_en += "\n" + en_text
        all_zh += "\n" + zh_text

    source_specific = {
        "mechanical full table values": all(
            token in all_en
            for token in (
                "68/60/60",
                "1.7/1.6/1.7",
                "4.2/7.3/6.7",
                "14.3/17.6/16.0",
                "593/440/459",
                "18/10/10",
                "31.9/38.0/37.4",
                "14.9/8.5/10.2",
                "14.69/59.52/48.95",
            )
        ),
        "DSC source values without recalculated 1.8": (
            "-38.5" in all_en
            and "-36.7" in all_en
            and "~2" in all_en
            and "1.8" not in (
                output / "dsc_en.md"
            ).read_text(encoding="utf-8")
        ),
        "NMR Table 6 uses kg/mol and complete Mc values": (
            "12.43/10.95/14.53/10.72/12.78/10.97"
            in _structured_results_section(
                (output / "nmr_en.md").read_text(encoding="utf-8")
            )
            and "kg/mol"
            in _structured_results_section(
                (output / "nmr_en.md").read_text(encoding="utf-8")
            )
            and not re.search(
                r"(?<!k)g/mol",
                _structured_results_section(
                    (output / "nmr_en.md").read_text(encoding="utf-8")
                ),
            )
        ),
        "TEM is evidence-bounded": (
            "TEM" in (output / "tem_en.md").read_text(encoding="utf-8")
            and "PDF_PAGE:" in (
                output / "tem_en.md"
            ).read_text(encoding="utf-8")
        ),
    }
    for name, passed in source_specific.items():
        checks.append(_check(name, passed, "Journal-008 source-specific gate"))

    summary_zh = (package / "summary_zh.md").read_text(encoding="utf-8")
    summary_pages = len(re.findall(r"\bPDF(?:_PAGE:|\s+p\.)", summary_zh))
    derived_chars = sum(
        len((output / f"{domain}_zh.md").read_text(encoding="utf-8"))
        for domain in INTERPRETATION_TYPES
    )
    comparable_or_better = (
        len(available_domains) == 4
        and derived_chars > len(summary_zh)
        and total_page_locators > max(4, summary_pages)
        and all(source_specific.values())
    )
    checks.append(
        _check(
            "quality comparable to or better than current summary for the four domains",
            comparable_or_better,
            (
                f"available_domains={available_domains}; "
                f"derived_chars={derived_chars}; summary_chars={len(summary_zh)}; "
                f"derived_page_locators={total_page_locators}; "
                f"summary_page_markers={summary_pages}"
            ),
        )
    )

    passed = sum(item["passed"] for item in checks)
    score = round(100.0 * passed / max(1, len(checks)), 2)
    return {
        "schema_version": 1,
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "visible_id": validation["visible_id"],
        "package_dir": str(package),
        "output_dir": str(output),
        "status": "pass" if passed == len(checks) else "fail",
        "quality_score": score,
        "quality_comparable_or_better": comparable_or_better,
        "availability": manifest["availability"],
        "model": manifest["model"],
        "input_signature": manifest["input_signature"],
        "implementation_signature": manifest["implementation_signature"],
        "bundle_validation": validation["validation"],
        "checks_passed": passed,
        "checks_total": len(checks),
        "checks": checks,
    }


def render_markdown(report: dict[str, Any]) -> str:
    rows = [
        "# Journal-008 Derived Interpretation Pilot Evaluation",
        "",
        f"- Status: **{report['status']}**",
        f"- Quality score: **{report['quality_score']} / 100**",
        (
            "- Comparable to or better than current summary for the four "
            f"specialist domains: **{report['quality_comparable_or_better']}**"
        ),
        f"- Model: `{report['model']}`",
        f"- Bundle files: `{report['bundle_validation']['file_count']}`",
        "",
        "## Gate Results",
        "",
        "| Gate | Result | Evidence |",
        "|---|---|---|",
    ]
    for item in report["checks"]:
        result = "PASS" if item["passed"] else "FAIL"
        evidence = str(item["evidence"]).replace("|", "\\|")
        rows.append(f"| {item['name']} | {result} | {evidence} |")
    rows.extend(
        [
            "",
            "## Decision",
            "",
            (
                "The pilot is approved for batch generation."
                if report["status"] == "pass"
                else "The pilot is not approved; fix failed gates before batching."
            ),
            "",
        ]
    )
    return "\n".join(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package_dir")
    parser.add_argument("output_dir")
    parser.add_argument("--json-output", required=True)
    parser.add_argument("--markdown-output", required=True)
    args = parser.parse_args()
    report = evaluate_pilot(args.package_dir, args.output_dir)
    json_path = Path(args.json_output)
    markdown_path = Path(args.markdown_output)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    markdown_path.write_text(render_markdown(report), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
