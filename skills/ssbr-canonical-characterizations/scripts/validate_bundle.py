#!/usr/bin/env python3
"""Validate one canonical derived-characterization bundle."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.derived_contract import DerivedContractError, validate_derived_bundle


PAGE_RE = re.compile(r"<!--\s*PDF_PAGE:(\d+)\s*-->")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package_dir", type=Path)
    args = parser.parse_args(argv)
    package = args.package_dir.resolve()
    record = json.loads((package / "record.json").read_text(encoding="utf-8"))
    pages = {
        int(value)
        for value in PAGE_RE.findall(
            (package / "full_text.md").read_text(encoding="utf-8")
        )
    }
    try:
        result = validate_derived_bundle(
            package,
            visible_id=str(record["visible_id"]),
            internal_id=str(record["internal_id"]),
            valid_pages=pages,
        )
    except (DerivedContractError, OSError, ValueError, KeyError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    print(
        json.dumps(
            {
                "ok": result.ok,
                "file_count": result.file_count,
                "available_documents": result.available_documents,
                "placeholder_documents": result.placeholder_documents,
                "page_locator_count": result.page_locator_count,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

