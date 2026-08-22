"""Command-line entry points shared by the two project patent skills."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path
from typing import Any

from .extract import extract_patent, normalize_extraction
from .models import PatentExtraction
from .summary import summarize_patent
from .validate import validate_summary_markdown


def _write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def _output_dir(value: str) -> Path:
    path = Path(value).expanduser().resolve()
    path.mkdir(parents=True, exist_ok=True)
    return path


def _write_extraction(output: Path, extraction: PatentExtraction) -> None:
    _write_json(output / "extraction.json", extraction.to_dict())
    (output / "full_text.md").write_text(
        extraction.full_text, encoding="utf-8", newline="\n"
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while block := stream.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def _load_or_extract(
    pdf: str,
    *,
    output: Path,
    language_hint: str,
) -> PatentExtraction:
    source = Path(pdf).expanduser().resolve()
    existing = output / "extraction.json"
    if existing.is_file():
        try:
            extraction = PatentExtraction.from_dict(
                json.loads(existing.read_text(encoding="utf-8"))
            )
        except (OSError, ValueError, KeyError, json.JSONDecodeError):
            extraction = None
        if extraction is not None and extraction.source_sha256 == _sha256(source):
            return normalize_extraction(extraction)
    return extract_patent(
        source,
        language_hint=language_hint,
        cache_dir=output / ".ocr_cache",
    )


def extract_command(args: argparse.Namespace) -> int:
    output = _output_dir(args.output)
    extraction = _load_or_extract(
        args.pdf, output=output, language_hint=args.language_hint
    )
    _write_extraction(output, extraction)
    if args.copy_source:
        shutil.copy2(args.pdf, output / "source.pdf")
    print(
        json.dumps(
            {
                "publication_number": extraction.publication_number,
                "language": extraction.source_language,
                "page_count": extraction.page_count,
                "ocr_page_count": extraction.ocr_page_count,
                "unreadable_pages": extraction.unreadable_pages,
                "quality_status": extraction.quality_status,
            },
            ensure_ascii=False,
        )
    )
    return 0 if extraction.quality_status == "accepted" else 2


def synthesize_command(args: argparse.Namespace) -> int:
    output = _output_dir(args.output)
    extraction = _load_or_extract(
        args.pdf, output=output, language_hint=args.language_hint
    )
    if extraction.quality_status != "accepted":
        raise RuntimeError(
            f"Patent extraction requires review; unreadable pages: "
            f"{list(extraction.unreadable_pages)}"
        )
    bundle = summarize_patent(
        extraction,
        visible_id=args.visible_id,
        model=args.model or None,
        cache_dir=output / ".summary_cache",
    )
    _write_extraction(output, extraction)
    shutil.copy2(args.pdf, output / "source.pdf")
    _write_json(output / "facts.json", bundle.facts)
    (output / "summary.md").write_text(
        bundle.summary_zh, encoding="utf-8", newline="\n"
    )
    (output / "summary_zh.md").write_text(
        bundle.summary_zh, encoding="utf-8", newline="\n"
    )
    (output / "summary_en.md").write_text(
        bundle.summary_en, encoding="utf-8", newline="\n"
    )
    _write_json(
        output / "validation.json",
        {
            "ok": bundle.validation.ok,
            "errors": bundle.validation.errors,
            "warnings": bundle.validation.warnings,
            "model": bundle.model,
        },
    )
    print(
        json.dumps(
            {
                "visible_id": args.visible_id,
                "publication_number": extraction.publication_number,
                "model": bundle.model,
                "output": str(output),
            },
            ensure_ascii=False,
        )
    )
    return 0


def validate_command(args: argparse.Namespace) -> int:
    path = Path(args.summary).expanduser().resolve()
    result = validate_summary_markdown(
        path.read_text(encoding="utf-8"),
        locale=args.locale,
        page_count=args.page_count,
        visible_id=args.visible_id,
    )
    print(
        json.dumps(
            {"ok": result.ok, "errors": result.errors, "warnings": result.warnings},
            ensure_ascii=False,
        )
    )
    return 0 if result.ok else 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="SSBR patent evidence pipeline")
    subparsers = parser.add_subparsers(dest="command", required=True)

    extract_parser = subparsers.add_parser("extract")
    extract_parser.add_argument("pdf")
    extract_parser.add_argument("--output", required=True)
    extract_parser.add_argument("--language-hint", choices=("zh", "en"), default="")
    extract_parser.add_argument("--copy-source", action="store_true")
    extract_parser.set_defaults(handler=extract_command)

    synthesize_parser = subparsers.add_parser("synthesize")
    synthesize_parser.add_argument("pdf")
    synthesize_parser.add_argument("--output", required=True)
    synthesize_parser.add_argument("--visible-id", required=True)
    synthesize_parser.add_argument("--language-hint", choices=("zh", "en"), default="")
    synthesize_parser.add_argument("--model", default="")
    synthesize_parser.set_defaults(handler=synthesize_command)

    validate_parser = subparsers.add_parser("validate")
    validate_parser.add_argument("summary")
    validate_parser.add_argument("--locale", choices=("zh", "en"), required=True)
    validate_parser.add_argument("--page-count", type=int, required=True)
    validate_parser.add_argument("--visible-id", required=True)
    validate_parser.set_defaults(handler=validate_command)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.handler(args))


if __name__ == "__main__":
    raise SystemExit(main())
