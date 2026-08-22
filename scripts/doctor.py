"""
Layered diagnostics for the SSBR English RAG project.

Default mode is a fast offline-compatible quick check. Online and full modes
opt into real embedding, LLM, reranker, and retrieval checks.
"""

from __future__ import annotations

import argparse
import importlib.util
import multiprocessing as mp
import os
import platform
import queue
import sys
import time
import traceback
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Tuple


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.env import load_project_env


StatusDetail = Tuple[str, str]


def load_dotenv() -> Dict[str, str]:
    env_path = PROJECT_ROOT / ".env"
    values: Dict[str, str] = {}
    if not env_path.exists():
        return values
    for raw in env_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        values[key] = value
    load_project_env(env_path)
    return values


ENV_VALUES = load_dotenv()


def env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name) or ENV_VALUES.get(name)
    if not value:
        return default
    path = Path(value)
    return path if path.is_absolute() else PROJECT_ROOT / path


def env_bool(name: str, default: bool = False) -> bool:
    value = os.environ.get(name) or ENV_VALUES.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass
class CheckResult:
    status: str
    name: str
    detail: str
    elapsed_ms: int


class Reporter:
    def __init__(self) -> None:
        self.rows: List[CheckResult] = []

    def add(self, result: CheckResult) -> None:
        self.rows.append(result)
        detail = f": {result.detail}" if result.detail else ""
        print(f"[{result.status}] {result.name} ({result.elapsed_ms} ms){detail}")

    def summary(self) -> None:
        pass_count = sum(1 for row in self.rows if row.status == "PASS")
        warn_count = sum(1 for row in self.rows if row.status == "WARN")
        fail_count = sum(1 for row in self.rows if row.status == "FAIL")
        print()
        print("=" * 60)
        print(f"Summary: PASS={pass_count}, WARN={warn_count}, FAIL={fail_count}")
        print("=" * 60)

    @property
    def has_failures(self) -> bool:
        return any(row.status == "FAIL" for row in self.rows)


def check_python() -> StatusDetail:
    version = sys.version_info
    detail = f"{platform.system()} {platform.release()}, Python {platform.python_version()}"
    return ("PASS" if version >= (3, 10) else "FAIL", detail)


def check_venv() -> StatusDetail:
    expected = PROJECT_ROOT / ".venv"
    in_venv = sys.prefix != sys.base_prefix
    if in_venv and expected.exists():
        return "PASS", f"using {sys.executable}"
    if expected.exists():
        return "WARN", f".venv exists; current interpreter is {sys.executable}"
    return "FAIL", ".venv directory not found"


def check_dependencies() -> StatusDetail:
    packages = [
        "chromadb",
        "gradio",
        "openai",
        "sentence_transformers",
        "torch",
        "transformers",
    ]
    missing = []
    for package in packages:
        if importlib.util.find_spec(package) is None:
            missing.append(package)
    if missing:
        return "FAIL", "missing imports: " + ", ".join(missing)
    return "PASS", "key imports are available"


def check_env() -> StatusDetail:
    if not (PROJECT_ROOT / ".env").exists():
        return "FAIL", ".env not found"

    required = [
        "OPENAI_API_KEY",
        "OPENAI_BASE_URL",
        "OPENAI_MODEL",
        "EMBEDDING_BACKEND",
        "EMBEDDING_MODEL",
        "EMBEDDING_API_KEY",
        "EMBEDDING_BASE_URL",
        "RAG_INTERPRETATIONS_DIR",
        "RAG_KB_MANIFEST",
        "RAG_CHROMA_DB_DIR",
        "RAG_COLLECTION_NAME",
        "RAG_QUALITY_CACHE",
    ]
    missing = [key for key in required if not (os.environ.get(key) or ENV_VALUES.get(key))]
    if missing:
        return "WARN", "missing or empty: " + ", ".join(missing)

    interpretations_dir = env_path(
        "RAG_INTERPRETATIONS_DIR",
        PROJECT_ROOT / "english_literature_kb" / "interpretations",
    )
    manifest_path = env_path(
        "RAG_KB_MANIFEST",
        PROJECT_ROOT / "english_literature_kb" / "manifest" / "english_literature_manifest.jsonl",
    )
    chroma_dir = env_path(
        "RAG_CHROMA_DB_DIR",
        PROJECT_ROOT / "english_literature_kb" / "chroma_db_en",
    )
    quality_cache = env_path(
        "RAG_QUALITY_CACHE",
        PROJECT_ROOT / ".cache" / "quality_scores_direct_english.json",
    )
    if not interpretations_dir.exists():
        return "FAIL", f"RAG_INTERPRETATIONS_DIR not found: {interpretations_dir}"
    if not manifest_path.exists():
        return "FAIL", f"RAG_KB_MANIFEST not found: {manifest_path}"
    if not chroma_dir.exists():
        return "FAIL", f"RAG_CHROMA_DB_DIR not found: {chroma_dir}"
    if not quality_cache.exists():
        return "WARN", f"quality cache not found yet: {quality_cache}"
    return "PASS", (
        f"interpretations={interpretations_dir}, manifest={manifest_path}, "
        f"chroma={chroma_dir}, quality_cache={quality_cache}"
    )


def check_dataset() -> StatusDetail:
    interpretations_dir = env_path(
        "RAG_INTERPRETATIONS_DIR",
        PROJECT_ROOT / "english_literature_kb" / "interpretations",
    )
    summaries = [
        path
        for path in interpretations_dir.glob("*/summary.md")
        if not path.parent.name.startswith("TEMPLATE")
    ]
    if not summaries:
        return "FAIL", f"no */summary.md found under {interpretations_dir}"
    return "PASS", f"path={interpretations_dir}, summary.md count={len(summaries)}"


def check_thesis_dataset() -> StatusDetail:
    if not env_bool("RAG_ENABLE_THESIS_KB", False):
        return "WARN", "RAG_ENABLE_THESIS_KB is disabled"
    thesis_dir = env_path("RAG_THESIS_DIR", PROJECT_ROOT / "Thesis")
    summaries = sorted(thesis_dir.glob("THESIS-*/summary.md"))
    if not summaries:
        return "FAIL", f"no THESIS-*/summary.md found under {thesis_dir}"
    return "PASS", f"path={thesis_dir}, summary.md count={len(summaries)}"


def check_chroma() -> StatusDetail:
    from utils.vector_store import get_vector_cache

    cache = get_vector_cache()
    cache.load()
    stats = cache.get_stats()
    count = int(stats.get("total_documents", 0) or 0)
    if count <= 0:
        return "FAIL", f"vector count={count}"
    persist_dir = Path(str(stats.get("persist_dir", "")))
    collection = str(stats.get("collection_name", ""))
    expected_dir = env_path(
        "RAG_CHROMA_DB_DIR",
        PROJECT_ROOT / "english_literature_kb" / "chroma_db_en",
    )
    expected_collection = os.environ.get("RAG_COLLECTION_NAME", "ssbr_direct_english_summaries")
    if persist_dir != expected_dir or collection != expected_collection:
        return "WARN", (
            f"collection={collection}, expected_collection={expected_collection}, "
            f"path={persist_dir}, expected_path={expected_dir}, vectors={count}"
        )
    return "PASS", (
        f"collection={collection}, path={persist_dir}, vectors={count}, "
        f"source_docs={stats.get('source_documents')}, chunks={stats.get('chunk_count')}"
    )


def check_thesis_chroma() -> StatusDetail:
    if not env_bool("RAG_ENABLE_THESIS_KB", False):
        return "WARN", "RAG_ENABLE_THESIS_KB is disabled"
    from utils.vector_store import VectorStoreAdapter

    thesis_dir = env_path("RAG_THESIS_DIR", PROJECT_ROOT / "Thesis")
    manifest = env_path("RAG_THESIS_MANIFEST", thesis_dir / "catalog.json")
    cache = VectorStoreAdapter(
        persist_dir=env_path("RAG_THESIS_CHROMA_DB_DIR", thesis_dir / "chroma_db"),
        interpretations_dir=thesis_dir,
        collection_name=os.environ.get("RAG_THESIS_COLLECTION_NAME", "ssbr_theses"),
        manifest_path=manifest,
        knowledge_base="thesis",
    )
    cache.load()
    stats = cache.get_stats()
    count = int(stats.get("total_documents", 0) or 0)
    if count <= 0:
        return "FAIL", f"thesis vector count={count}"
    return "PASS", (
        f"collection={stats.get('collection_name')}, vectors={count}, "
        f"source_docs={stats.get('source_documents')}, chunks={stats.get('chunk_count')}"
    )


def check_quality_cache() -> StatusDetail:
    from quality_scorer import QualityScorer

    cache_path = env_path(
        "RAG_QUALITY_CACHE",
        PROJECT_ROOT / ".cache" / "quality_scores_direct_english.json",
    )
    if not cache_path.exists():
        return "FAIL", f"quality cache not found: {cache_path}"
    scorer = QualityScorer(cache_path=cache_path)
    stats = scorer.get_stats()
    total = int(stats.get("total", 0))
    if total <= 0:
        return "FAIL", f"quality cache has no scores: {cache_path}"
    return "PASS", (
        f"path={cache_path}, samples={total}, avg={stats.get('avg_score', 0):.1%}, "
        f"rejected={stats.get('rejected_count', 0)}"
    )


def check_web_entry() -> StatusDetail:
    app_path = PROJECT_ROOT / "demo" / "app.py"
    if not app_path.exists():
        return "FAIL", "demo/app.py not found"
    port = os.environ.get("GRADIO_SERVER_PORT", "7862")
    return "PASS", f"entry={app_path}, port={port}"


def check_git_repository() -> StatusDetail:
    git_dir = PROJECT_ROOT / ".git"
    if not git_dir.exists():
        return "WARN", ".git directory not found"
    head = git_dir / "HEAD"
    config = git_dir / "config"
    if head.exists() and config.exists():
        return "PASS", f"git repository initialized at {git_dir}"
    if any(git_dir.iterdir()):
        return "WARN", f".git exists but does not look complete: {git_dir}"
    return "WARN", ".git directory exists but is empty"


def check_embedding() -> StatusDetail:
    from utils.embedding import EmbeddingService

    service = EmbeddingService()
    vector = service.embed("improve silica dispersion")
    if not vector:
        return "FAIL", "embedding returned empty vector"
    return "PASS", f"backend={service.backend}, model={service.model}, dimension={len(vector)}"


def check_llm() -> StatusDetail:
    from utils.llm_client import LLMConfig, UnifiedLLMClient

    config = LLMConfig.from_env()
    client = UnifiedLLMClient(config)
    text, provider = client.chat(
        system_prompt="You are a health check endpoint. Reply with OK only.",
        user_prompt="Reply OK.",
    )
    if not text.strip():
        return "FAIL", "LLM returned empty response"
    return "PASS", f"provider={provider.value}, model={client.get_model_name()}, response={text.strip()[:20]}"


def check_reranker() -> StatusDetail:
    from reranker import get_reranker

    reranker = get_reranker(lazy_load=True)
    ok = reranker.warmup()
    return ("PASS" if ok else "FAIL", f"model={reranker.model_name}, device={reranker.device}")


def check_search_only() -> StatusDetail:
    from qa_engine import QAEngine, QAEngineConfig

    engine = QAEngine(QAEngineConfig(enable_rerank=True))
    results = engine.search_only("How can silica dispersion be improved?", top_k=1)
    if not results:
        return "FAIL", "search-only returned no results"
    top = results[0]
    return "PASS", f"top={top.sample_id}, similarity={top.similarity:.3f}, rerank={top.rerank_score:.4f}"


QUICK_CHECKS: List[Tuple[str, str]] = [
    ("Python version", "check_python"),
    ("Virtual environment", "check_venv"),
    ("Key dependencies", "check_dependencies"),
    (".env configuration", "check_env"),
    ("Dataset summaries", "check_dataset"),
    ("Thesis summaries", "check_thesis_dataset"),
    ("ChromaDB vectors", "check_chroma"),
    ("Thesis ChromaDB vectors", "check_thesis_chroma"),
    ("Quality cache", "check_quality_cache"),
    ("Web UI entry", "check_web_entry"),
    ("Git repository", "check_git_repository"),
]

ONLINE_CHECKS: List[Tuple[str, str]] = [
    ("Embedding API", "check_embedding"),
    ("LLM API", "check_llm"),
]

FULL_CHECKS: List[Tuple[str, str]] = [
    ("Reranker", "check_reranker"),
    ("Search-only pipeline", "check_search_only"),
]


def checks_for_mode(mode: str) -> List[Tuple[str, str]]:
    checks = list(QUICK_CHECKS)
    if mode in {"online", "full"}:
        checks.extend(ONLINE_CHECKS)
    if mode == "full":
        checks.extend(FULL_CHECKS)
    return checks


def _run_check_in_subprocess(fn_name: str, result_queue: mp.Queue) -> None:
    try:
        status, detail = globals()[fn_name]()
        result_queue.put((status, detail))
    except Exception as exc:
        result_queue.put(("FAIL", f"{type(exc).__name__}: {exc}"))


def run_check(name: str, fn_name: str, timeout_seconds: int) -> CheckResult:
    start = time.time()
    result_queue: mp.Queue = mp.Queue(maxsize=1)
    process = mp.Process(target=_run_check_in_subprocess, args=(fn_name, result_queue))
    process.start()
    process.join(timeout_seconds)
    elapsed_ms = int((time.time() - start) * 1000)

    if process.is_alive():
        process.terminate()
        process.join(5)
        return CheckResult(
            status="FAIL",
            name=name,
            detail=f"timed out after {timeout_seconds}s",
            elapsed_ms=elapsed_ms,
        )

    try:
        status, detail = result_queue.get_nowait()
    except queue.Empty:
        if process.exitcode == 0:
            status, detail = "FAIL", "check exited without a result"
        else:
            status, detail = "FAIL", f"check process exited with code {process.exitcode}"
    status = status if status in {"PASS", "WARN", "FAIL"} else "FAIL"
    return CheckResult(status=status, name=name, detail=detail, elapsed_ms=elapsed_ms)


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Layered diagnostics for the SSBR English project.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="Run fast local checks only (default).")
    mode.add_argument("--online", action="store_true", help="Run quick checks plus embedding and LLM API checks.")
    mode.add_argument("--full", action="store_true", help="Run all checks, including reranker and search-only.")
    parser.add_argument(
        "--timeout-seconds",
        type=int,
        default=30,
        help="Per-check timeout in seconds (default: 30).",
    )
    return parser.parse_args(list(argv) if argv is not None else None)


def mode_from_args(args: argparse.Namespace) -> str:
    if args.full:
        return "full"
    if args.online:
        return "online"
    return "quick"


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    mode = mode_from_args(args)
    timeout_seconds = max(1, int(args.timeout_seconds))

    print("=" * 60)
    print("SSBR Doctor")
    print("=" * 60)
    print(f"Project: {PROJECT_ROOT}")
    print(f"Mode: {mode}")
    print(f"Per-check timeout: {timeout_seconds}s")
    print()

    reporter = Reporter()
    for name, fn_name in checks_for_mode(mode):
        reporter.add(run_check(name, fn_name, timeout_seconds))

    reporter.summary()
    return 1 if reporter.has_failures else 0


if __name__ == "__main__":
    try:
        mp.freeze_support()
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nInterrupted.")
        raise
    except Exception:
        traceback.print_exc()
        raise
