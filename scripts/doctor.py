"""
One-click local diagnostics for the SSBR RAG project.

The script uses real project components. It does not mock embeddings, LLM calls,
retrieval results, or reranker output.
"""

from __future__ import annotations

import importlib
import os
import platform
import sys
import traceback
from pathlib import Path
from typing import Callable, List, Tuple


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.env import load_project_env


def load_dotenv() -> dict:
    env_path = PROJECT_ROOT / ".env"
    values = {}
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


class Reporter:
    def __init__(self) -> None:
        self.rows: List[Tuple[str, str, str]] = []

    def pass_(self, name: str, detail: str = "") -> None:
        self.rows.append(("[PASS]", name, detail))
        print(f"[PASS] {name}{': ' + detail if detail else ''}")

    def warn(self, name: str, detail: str = "") -> None:
        self.rows.append(("[WARN]", name, detail))
        print(f"[WARN] {name}{': ' + detail if detail else ''}")

    def fail(self, name: str, detail: str = "") -> None:
        self.rows.append(("[FAIL]", name, detail))
        print(f"[FAIL] {name}{': ' + detail if detail else ''}")

    def run(self, name: str, fn: Callable[[], Tuple[str, str]]) -> None:
        try:
            status, detail = fn()
            if status == "PASS":
                self.pass_(name, detail)
            elif status == "WARN":
                self.warn(name, detail)
            else:
                self.fail(name, detail)
        except Exception as exc:
            self.fail(name, f"{type(exc).__name__}: {exc}")

    def summary(self) -> None:
        pass_count = sum(1 for status, _, _ in self.rows if status == "[PASS]")
        warn_count = sum(1 for status, _, _ in self.rows if status == "[WARN]")
        fail_count = sum(1 for status, _, _ in self.rows if status == "[FAIL]")
        print()
        print("=" * 60)
        print(f"Summary: PASS={pass_count}, WARN={warn_count}, FAIL={fail_count}")
        print("=" * 60)


def check_python() -> Tuple[str, str]:
    version = sys.version_info
    detail = f"{platform.system()} {platform.release()}, Python {platform.python_version()}"
    return ("PASS" if version >= (3, 10) else "FAIL", detail)


def check_venv() -> Tuple[str, str]:
    expected = PROJECT_ROOT / ".venv"
    in_venv = sys.prefix != sys.base_prefix
    if in_venv and expected.exists():
        return "PASS", f"using {sys.executable}"
    if expected.exists():
        return "WARN", f".venv exists, current interpreter is {sys.executable}"
    return "FAIL", ".venv directory not found"


def check_dependencies() -> Tuple[str, str]:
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
        try:
            importlib.import_module(package)
        except Exception:
            missing.append(package)
    if missing:
        return "FAIL", "missing imports: " + ", ".join(missing)
    return "PASS", "key imports are available"


def check_env() -> Tuple[str, str]:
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
    ]
    missing = [key for key in required if not ENV_VALUES.get(key)]
    if missing:
        return "WARN", "missing or empty: " + ", ".join(missing)
    return "PASS", "LLM and embedding variables are configured"


def check_embedding() -> Tuple[str, str]:
    from utils.embedding import EmbeddingService

    service = EmbeddingService()
    vector = service.embed("改善白炭黑分散性")
    if not vector:
        return "FAIL", "embedding returned empty vector"
    return "PASS", f"backend={service.backend}, model={service.model}, dimension={len(vector)}"


def check_llm() -> Tuple[str, str]:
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


def check_reranker() -> Tuple[str, str]:
    from reranker import get_reranker

    reranker = get_reranker(lazy_load=True)
    ok = reranker.warmup()
    return ("PASS" if ok else "FAIL", f"model={reranker.model_name}, device={reranker.device}")


def check_dataset() -> Tuple[str, str]:
    journal_summaries = [
        path for path in (PROJECT_ROOT / "dataset" / "interpretations").glob("*/summary.md")
        if not path.parent.name.startswith("TEMPLATE")
    ]
    thesis_summaries = list((PROJECT_ROOT / "Thesis").glob("THESIS-*/summary.md"))
    if not journal_summaries:
        return "FAIL", "no dataset/interpretations/*/summary.md found"
    if not thesis_summaries:
        return "FAIL", "no Thesis/THESIS-*/summary.md found"
    return "PASS", (
        f"journal summaries={len(journal_summaries)}, "
        f"thesis summaries={len(thesis_summaries)}"
    )


def check_chroma() -> Tuple[str, str]:
    from utils.vector_store import get_vector_cache

    details = []
    for source_type in ("journal", "thesis"):
        cache = get_vector_cache(source_type)
        cache.load()
        stats = cache.get_stats()
        count = stats.get("total_documents", 0)
        expected = stats.get("chunk_count_current_config", 0)
        if count <= 0 or count != expected:
            return "FAIL", (
                f"{source_type}: vectors={count}, expected_chunks={expected}"
            )
        details.append(
            f"{stats.get('collection_name')}={count}"
        )
    return "PASS", ", ".join(details)


def check_search_only() -> Tuple[str, str]:
    from qa_engine import QAEngine, QAEngineConfig

    engine = QAEngine(QAEngineConfig(enable_rerank=True))
    results = engine.search_only("POSS双端基官能化SSBR合成研究", top_k=3)
    if not results:
        return "FAIL", "search-only returned no results"
    top = results[0]
    if not any(result.source_type == "thesis" for result in results):
        return "FAIL", "combined retrieval returned no Thesis result"
    return "PASS", (
        f"top={top.source_label}/{top.sample_id}, "
        f"similarity={top.similarity:.3f}, rerank={top.rerank_score:.4f}"
    )


def check_web_entry() -> Tuple[str, str]:
    app_path = PROJECT_ROOT / "demo" / "app.py"
    if not app_path.exists():
        return "FAIL", "demo/app.py not found"
    port = os.environ.get("GRADIO_SERVER_PORT", "7861")
    return "PASS", f"entry={app_path}, port={port}"


def main() -> int:
    print("=" * 60)
    print("SSBR Doctor")
    print("=" * 60)
    print(f"Project: {PROJECT_ROOT}")
    print()

    reporter = Reporter()
    checks = [
        ("Python version", check_python),
        ("Virtual environment", check_venv),
        ("Key dependencies", check_dependencies),
        (".env configuration", check_env),
        ("Embedding API", check_embedding),
        ("LLM API", check_llm),
        ("Reranker", check_reranker),
        ("Dataset summaries", check_dataset),
        ("ChromaDB vectors", check_chroma),
        ("Search-only pipeline", check_search_only),
        ("Web UI entry", check_web_entry),
    ]

    for name, fn in checks:
        reporter.run(name, fn)

    reporter.summary()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nInterrupted.")
        raise
    except Exception:
        traceback.print_exc()
        raise
