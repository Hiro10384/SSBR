from __future__ import annotations

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ENGLISH_ROOT = ROOT.parent / "SSBR（英文版）"


def _function_signature_map(path: Path) -> dict[str, tuple[int, tuple[str, ...]]]:
    tree = ast.parse(path.read_text(encoding="utf-8-sig"))
    output: dict[str, tuple[int, tuple[str, ...]]] = {}
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        output[node.name] = (
            len(node.args.args),
            tuple(arg.arg for arg in node.args.args),
        )
    return output


def test_answer_precision_modules_keep_bilingual_public_function_parity() -> None:
    for relative_path in (
        Path("scripts/rag_v2/answer_contract.py"),
        Path("scripts/rag_v2/evidence_context.py"),
    ):
        chinese = _function_signature_map(ROOT / relative_path)
        english = _function_signature_map(ENGLISH_ROOT / relative_path)
        for function_name in (
            "derive_answer_obligations",
            "build_document_evidence_packets",
            "generation_evidence_excerpt",
            "selected_evidence_packets",
        ):
            if function_name in chinese or function_name in english:
                assert chinese[function_name] == english[function_name]


def test_answer_precision_modules_keep_same_role_logic_markers() -> None:
    markers = (
        "patent_example_targets",
        "patent_example_preference",
        "generation_request_facets",
        "required_request_facets",
        "rolling-resistance",
        "80 phr to 150",
        "system_lines_by_id",
        "RELATION_QUERY_PATTERNS",
        "question_evidence_dimensions",
        "Question-relevant evidence dimensions",
        "process_window_requested",
        "exact_route_fragment",
        "best_tan_outcome",
        "explicitly_requested_facets",
    )
    for relative_path in (
        Path("scripts/rag_v2/answer_contract.py"),
        Path("scripts/rag_v2/evidence_context.py"),
    ):
        chinese = (ROOT / relative_path).read_text(encoding="utf-8-sig")
        english = (ENGLISH_ROOT / relative_path).read_text(encoding="utf-8-sig")
        for marker in markers:
            if marker in chinese or marker in english:
                assert marker in chinese and marker in english
