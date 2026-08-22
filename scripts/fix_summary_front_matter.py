"""Repair orphan continuation lines left after title localization."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _find_english_root(cn_root: Path) -> Path | None:
    for path in cn_root.parent.iterdir():
        if path.is_dir() and path != cn_root and (path / "english_literature_kb").exists():
            return path
    return None


def _split_front_matter(text: str) -> tuple[str, str] | None:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", text, flags=re.DOTALL)
    if not match:
        return None
    return match.group(1), match.group(2)


def _yaml_error(front: str) -> str:
    try:
        loaded = yaml.safe_load(front) or {}
        if not isinstance(loaded, dict):
            return "front matter is not a mapping"
    except Exception as exc:  # noqa: BLE001 - this is a repair utility.
        return str(exc).splitlines()[0]
    return ""


def _drop_title_continuations(front: str) -> str:
    output: list[str] = []
    skip_title_continuation = False
    for line in front.splitlines():
        if skip_title_continuation:
            if line.startswith((" ", "\t")):
                continue
            skip_title_continuation = False
        output.append(line)
        if re.match(r"^\s*title\s*:", line):
            skip_title_continuation = True
    return "\n".join(output)


def repair_file(path: Path, *, write: bool) -> tuple[bool, str]:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    split = _split_front_matter(text)
    if not split:
        return False, "missing front matter"
    front, body = split
    before_error = _yaml_error(front)
    if not before_error:
        return False, ""
    repaired_front = _drop_title_continuations(front)
    after_error = _yaml_error(repaired_front)
    if after_error:
        return False, after_error
    if write:
        path.write_text(f"---\n{repaired_front}\n---\n{body}", encoding="utf-8")
    return True, before_error


def iter_summary_files(roots: list[Path]) -> list[Path]:
    paths: list[Path] = []
    for root in roots:
        if not root.exists():
            continue
        for sub in (
            "dataset/interpretations",
            "Thesis",
            "Extended",
            "english_literature_kb/interpretations",
            "english_literature_kb_extended/interpretations",
        ):
            base = root / sub
            if base.exists():
                paths.extend(base.rglob("summary.md"))
    return sorted(set(paths))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Repair malformed summary.md front matter.")
    parser.add_argument("--cn-root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--en-root", type=Path)
    parser.add_argument("--write", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    cn_root = args.cn_root.resolve()
    en_root = (args.en_root.resolve() if args.en_root else _find_english_root(cn_root))
    roots = [cn_root]
    if en_root:
        roots.append(en_root.resolve())

    fixed = 0
    remaining: list[tuple[Path, str]] = []
    for path in iter_summary_files(roots):
        did_fix, message = repair_file(path, write=args.write)
        if did_fix:
            fixed += 1
            print(f"[FIX] {path}")
        elif message:
            remaining.append((path, message))

    print(f"fixed={fixed} write={args.write}")
    print(f"remaining_invalid={len(remaining)}")
    for path, message in remaining[:100]:
        print(f"[WARN] {path}: {message}")
    return 1 if remaining else 0


if __name__ == "__main__":
    raise SystemExit(main())
