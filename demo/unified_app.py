"""Unified language entry point for the Chinese and English SSBR apps."""

from __future__ import annotations

import atexit
import os
import socket
import subprocess
import sys
import time
from dataclasses import dataclass
from http.client import HTTPConnection
from pathlib import Path
from typing import Dict, Optional
from urllib.parse import urlparse

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, Response


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
LOG_DIR = PROJECT_ROOT / ".cache" / "unified_app"
MAINTENANCE_LOCK = PROJECT_ROOT / ".cache" / "maintenance.lock"
DEFAULT_HOST = os.environ.get("SSBR_UNIFIED_HOST", "127.0.0.1")
DEFAULT_PORT = int(os.environ.get("SSBR_UNIFIED_PORT", "7870"))
DEFAULT_CHILD_STARTUP_TIMEOUT = float(os.environ.get("SSBR_CHILD_STARTUP_TIMEOUT", "90"))
DEFAULT_INGESTION_ENV = {
    "DATABASE_URL": (
        "postgresql+psycopg://ssbr@127.0.0.1:55433/"
        "ssbr_utf8?client_encoding=utf8&connect_timeout=3"
    ),
    "REDIS_URL": "redis://127.0.0.1:56379/0",
    "CELERY_RESULT_BACKEND": "redis://127.0.0.1:56379/1",
    "SSBR_INGESTION_QUEUE": "ssbr-ingestion-zh",
    "SSBR_INGESTION_LOCAL_FALLBACK": "true",
}

def _env_bool(name: str, default: bool) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _find_english_root() -> Path:
    configured = os.environ.get("SSBR_EN_PROJECT_ROOT")
    if configured:
        root = Path(configured).expanduser().resolve()
        if not (root / "english_literature_kb").exists():
            raise RuntimeError(f"SSBR_EN_PROJECT_ROOT is not an English SSBR project: {root}")
        return root

    candidates = [
        path
        for path in PROJECT_ROOT.parent.iterdir()
        if path.is_dir()
        and path.resolve() != PROJECT_ROOT.resolve()
        and (path / "english_literature_kb").exists()
        and (path / "demo" / "app.py").exists()
    ]
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one English SSBR project next to {PROJECT_ROOT}, found {candidates}")
    return candidates[0]


def _port_is_open(port: int) -> bool:
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.25):
            return True
    except OSError:
        return False


def _url_is_ready(url: str, timeout: float = 1.0) -> bool:
    """Return whether the expected child HTTP route is actually available."""
    parsed = urlparse(url)
    if parsed.scheme != "http" or not parsed.hostname:
        return False

    connection = HTTPConnection(parsed.hostname, parsed.port or 80, timeout=timeout)
    path = parsed.path or "/"
    if parsed.query:
        path = f"{path}?{parsed.query}"
    try:
        connection.request("GET", path)
        response = connection.getresponse()
        return 200 <= response.status < 400
    except OSError:
        return False
    finally:
        connection.close()


def _find_free_port(start: int, reserved_ports: Optional[set[int]] = None) -> int:
    reserved_ports = reserved_ports or set()
    for port in range(start, start + 80):
        if port not in reserved_ports and not _port_is_open(port):
            return port
    raise RuntimeError(f"No free local port found from {start} to {start + 79}")


def _python_for(root: Path) -> Path:
    candidate = root / ".venv" / "Scripts" / "python.exe"
    return candidate if candidate.exists() else Path(sys.executable)


def _child_env(root: Path, port: int, locale: Optional[str] = None) -> Dict[str, str]:
    env = os.environ.copy()
    for key, value in DEFAULT_INGESTION_ENV.items():
        if not env.get(key):
            env[key] = value
    if not _env_bool("SSBR_UNIFIED_INHERIT_RAG_ENV", False):
        prefixes = (
            "RAG_",
            "RAGAS_",
            "OPENAI_",
            "DASHSCOPE_",
            "EMBEDDING_",
            "LOCAL_EMBEDDING_",
            "LLM_",
            "QA_",
            "SYNTHESIS_",
            "RERANK_",
        )
        exact = {
            "ENABLE_RERANK",
            "HF_HOME",
            "GRADIO_SERVER_PORT",
            "SSBR_ENABLE_DATABASE_PAGE",
        }
        for key in list(env):
            if key in exact or key.startswith(prefixes):
                env.pop(key, None)

    env.update(
        {
            "GRADIO_SERVER_PORT": str(port),
            "GRADIO_ANALYTICS_ENABLED": "False",
            "PYTHONUTF8": "1",
            "PYTHONIOENCODING": "utf-8",
            "SSBR_ENABLE_DATABASE_PAGE": "true",
            "SSBR_UNIFIED_CHILD": "1",
        }
    )
    if locale:
        env["SSBR_LOCALE"] = "en" if locale.lower().startswith("en") else "zh"
    env["PYTHONPATH"] = os.pathsep.join(
        dict.fromkeys(
            [
                str(root),
                str(root / "scripts"),
                env.get("PYTHONPATH", ""),
            ]
        )
    ).strip(os.pathsep)
    return env


@dataclass
class ManagedApp:
    code: str
    name: str
    root: Path
    preferred_port: int
    path: str = "/app"
    database_path: str = "/database"
    port: Optional[int] = None
    process: Optional[subprocess.Popen] = None
    log_path: Optional[Path] = None

    @property
    def base_url(self) -> str:
        if self.port is None:
            return ""
        return f"http://127.0.0.1:{self.port}"

    @property
    def app_url(self) -> str:
        return f"{self.base_url}{self.path}"

    @property
    def database_url(self) -> str:
        return f"{self.base_url}{self.database_path}"

    def status(self) -> Dict[str, object]:
        port_open = self.port is not None and _port_is_open(self.port)
        endpoint_ready = bool(port_open and _url_is_ready(self.app_url))
        exited = self.process.poll() if self.process else None
        return {
            "code": self.code,
            "name": self.name,
            "root": str(self.root),
            "port": self.port,
            "url": self.app_url,
            "database_url": self.database_url,
            "running": endpoint_ready,
            "port_open": port_open,
            "endpoint_ready": endpoint_ready,
            "process_id": self.process.pid if self.process else None,
            "exit_code": exited,
            "log": str(self.log_path) if self.log_path else None,
        }


ENGLISH_ROOT = _find_english_root()
LANG_APPS: Dict[str, ManagedApp] = {
    "zh": ManagedApp("zh", "中文", PROJECT_ROOT, int(os.environ.get("SSBR_ZH_APP_PORT", "7861"))),
    "en": ManagedApp("en", "English", ENGLISH_ROOT, int(os.environ.get("SSBR_EN_APP_PORT", "7862"))),
}
INGESTION_QUEUE = os.environ.get("SSBR_INGESTION_QUEUE", "ssbr-ingestion-zh")
_worker_process: Optional[subprocess.Popen] = None
_worker_log_path: Optional[Path] = None
_worker_mode = "not_started"
_worker_detail = ""
_started = False


def _redis_reachable() -> bool:
    parsed = urlparse(os.environ.get("REDIS_URL", ""))
    if parsed.scheme not in {"redis", "rediss"} or not parsed.hostname:
        return False
    try:
        with socket.create_connection((parsed.hostname, parsed.port or 6379), timeout=0.5):
            return True
    except OSError:
        return False


def _start_ingestion_worker() -> None:
    global _worker_process, _worker_log_path, _worker_mode, _worker_detail
    if _worker_process and _worker_process.poll() is None:
        return

    if not _redis_reachable() and _env_bool("SSBR_INGESTION_LOCAL_FALLBACK", True):
        _worker_process = None
        _worker_mode = "local_fallback"
        _worker_detail = "Redis is unavailable; uploads run in the web process background worker."
        return

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_path = LOG_DIR / "ingestion_worker.log"
    log_file = log_path.open("a", encoding="utf-8")
    log_file.write(f"\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] starting queue {INGESTION_QUEUE}\n")
    log_file.flush()

    env = _child_env(PROJECT_ROOT, 0)
    env.pop("GRADIO_SERVER_PORT", None)
    env["SSBR_INGESTION_QUEUE"] = INGESTION_QUEUE
    creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    _worker_process = subprocess.Popen(
        [
            str(_python_for(PROJECT_ROOT)),
            "-m",
            "celery",
            "-A",
            "scripts.ingestion_worker:celery_app",
            "worker",
            "--pool=solo",
            "--loglevel=INFO",
            f"--queues={INGESTION_QUEUE}",
            "--hostname=ssbr-zh-ingestion@%h",
        ],
        cwd=str(PROJECT_ROOT),
        env=env,
        stdout=log_file,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        creationflags=creationflags,
    )
    _worker_log_path = log_path
    _worker_mode = "celery"
    _worker_detail = "Redis/Celery queue worker started."


def _worker_status() -> Dict[str, object]:
    process = _worker_process
    celery_running = bool(process and process.poll() is None)
    local_ready = _worker_mode == "local_fallback"
    return {
        "name": "Chinese ingestion worker",
        "queue": INGESTION_QUEUE,
        "running": celery_running or local_ready,
        "ready": celery_running or local_ready,
        "mode": _worker_mode,
        "detail": _worker_detail,
        "process_id": process.pid if process else None,
        "exit_code": process.poll() if process else None,
        "log": str(_worker_log_path) if _worker_log_path else None,
    }


def _start_managed_app(app_config: ManagedApp, reserved_ports: set[int]) -> None:
    if app_config.port is not None and _url_is_ready(app_config.app_url):
        return

    if app_config.process and app_config.process.poll() is None:
        return

    if app_config.port is not None:
        reserved_ports.discard(app_config.port)
    port = _find_free_port(app_config.preferred_port, reserved_ports)
    reserved_ports.add(port)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_path = LOG_DIR / f"{app_config.code}.log"
    log_file = log_path.open("a", encoding="utf-8")
    log_file.write(f"\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] starting on port {port}\n")
    log_file.flush()

    creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    # Each language project loads its own complete runtime.  Both runtimes may
    # resolve the same immutable active index, but never import sibling code.
    runtime_root = app_config.root
    process = subprocess.Popen(
        [str(_python_for(runtime_root)), str(runtime_root / "demo" / "app.py")],
        cwd=str(runtime_root),
        env=_child_env(runtime_root, port, locale=app_config.code),
        stdout=log_file,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        creationflags=creationflags,
    )
    app_config.port = port
    app_config.process = process
    app_config.log_path = log_path


def _terminate_process_tree(process: subprocess.Popen, timeout: float = 10.0) -> None:
    """Stop a managed child and every interpreter it launched.

    On Windows, a virtual-environment launcher may create the interpreter that
    owns the listening socket as a descendant process. Terminating only the
    launcher leaves that server behind as an orphan, so the whole managed tree
    must be stopped together.
    """

    if process.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/PID", str(process.pid), "/T", "/F"],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        process.terminate()
    try:
        process.wait(timeout=timeout)
    except (AttributeError, subprocess.TimeoutExpired):
        if process.poll() is None:
            process.kill()


def _wait_for_managed_app(
    app_config: ManagedApp,
    timeout: float = DEFAULT_CHILD_STARTUP_TIMEOUT,
) -> bool:
    deadline = time.monotonic() + max(0.0, timeout)
    while True:
        if app_config.port is not None and _url_is_ready(app_config.app_url):
            return True
        if app_config.process and app_config.process.poll() is not None:
            return False
        if time.monotonic() >= deadline:
            return False
        time.sleep(0.25)


def ensure_children_started() -> None:
    global _started
    if MAINTENANCE_LOCK.exists():
        raise RuntimeError(f"SSBR index maintenance is active: {MAINTENANCE_LOCK}")
    if not _started:
        _start_ingestion_worker()
    reserved_ports = {
        app_config.port
        for app_config in LANG_APPS.values()
        if app_config.port is not None and _port_is_open(app_config.port)
    }
    for app_config in LANG_APPS.values():
        _start_managed_app(app_config, reserved_ports)
    _started = True


def _stop_children() -> None:
    if _worker_process and _worker_process.poll() is None:
        _terminate_process_tree(_worker_process)
    for app_config in LANG_APPS.values():
        process = app_config.process
        if process and process.poll() is None:
            _terminate_process_tree(process)


atexit.register(_stop_children)


def _page(language: str, workspace: str = "app") -> str:
    ensure_children_started()
    current = LANG_APPS[language]
    _wait_for_managed_app(current)
    other_code = "en" if language == "zh" else "zh"
    other = LANG_APPS[other_code]
    is_database = workspace == "database"
    workspace_url = current.database_url if is_database else current.app_url
    db_label = ("推荐系统" if language == "zh" else "Recommendation") if is_database else ("数据库" if language == "zh" else "Database")
    db_href = f"/{language}" if is_database else f"/database?lang={language}"
    switch_label = "English" if language == "zh" else "中文"
    switch_title = "切换到英文" if language == "zh" else "Switch to Chinese"
    switch_href = f"/database?lang={other_code}" if is_database else f"/{other_code}"
    title = "SSBR Unified / SSBR 中英文统一系统"

    return f"""<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <style>
    :root {{
      color-scheme: dark;
      --bg: #0f172a;
      --line: #334155;
      --text: #e2e8f0;
      --muted: #94a3b8;
      --accent: #10b981;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      background: var(--bg);
      color: var(--text);
      font-family: "IBM Plex Sans", "Noto Sans SC", "Segoe UI", sans-serif;
      overflow: hidden;
    }}
    a {{
      color: inherit;
      text-decoration: none;
    }}
    .floating-actions {{
      position: fixed;
      top: 24px;
      right: 38px;
      z-index: 20;
      display: flex;
      align-items: center;
      flex-direction: column;
      gap: 8px;
      pointer-events: none;
    }}
    .floating-button {{
      width: auto;
      min-width: 82px;
      height: 30px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      color: #d1fae5;
      border: 1px solid var(--accent);
      border-radius: 6px;
      background: rgba(15, 23, 42, 0.72);
      font-size: 0.82rem;
      font-weight: 600;
      line-height: 1;
      white-space: nowrap;
      padding: 0 13px;
      pointer-events: auto;
      box-shadow: 0 8px 24px rgba(0,0,0,0.22);
    }}
    .floating-button:hover {{
      background: #064e3b;
      color: #f0fdf4;
    }}
    .floating-button.language-switch {{
      border-color: #f43f5e;
      color: #ffe4e6;
    }}
    iframe {{
      display: block;
      width: 100%;
      height: 100vh;
      border: 0;
      background: var(--bg);
    }}
    @media (max-width: 760px) {{
      .floating-actions {{
        top: 14px;
        right: 14px;
        flex-direction: row;
      }}
      .floating-button {{
        min-width: 74px;
        height: 30px;
        font-size: 0.78rem;
        padding: 0 10px;
      }}
    }}
  </style>
</head>
<body>
  <nav class="floating-actions" aria-label="{title}">
    <a class="floating-button language-switch" href="{switch_href}" title="{switch_title}">{switch_label}</a>
    <a class="floating-button database-switch" href="{db_href}" target="_self">{db_label}</a>
  </nav>
  <iframe name="ssbr_workspace" src="{workspace_url}" title="{current.name} SSBR app"></iframe>
</body>
</html>"""


app = FastAPI(title="SSBR Unified / SSBR 中英文统一系统")


@app.on_event("startup")
def _startup() -> None:
    try:
        from scripts.canonical_ingestion import recover_active_batch_uploads

        recover_active_batch_uploads()
    except Exception as exc:
        # Recovery is idempotent and retried by the next commit.  A stale
        # unpublished package must not prevent the read-only UI from starting.
        print(f"Canonical ingestion recovery deferred: {exc}")
    ensure_children_started()


@app.get("/", include_in_schema=False)
def root(lang: str = "zh") -> RedirectResponse:
    target = "en" if lang.lower().startswith("en") else "zh"
    return RedirectResponse(url=f"/{target}")


@app.get("/zh", include_in_schema=False)
def chinese() -> HTMLResponse:
    return HTMLResponse(_page("zh"))


@app.get("/en", include_in_schema=False)
def english() -> HTMLResponse:
    return HTMLResponse(_page("en"))


@app.get("/database", include_in_schema=False)
def database(lang: str = "zh") -> HTMLResponse:
    target = "en" if lang.lower().startswith("en") else "zh"
    return HTMLResponse(_page(target, workspace="database"))


@app.get("/database/", include_in_schema=False)
def database_slash(lang: str = "zh") -> HTMLResponse:
    return database(lang=lang)


@app.get("/status")
def status() -> JSONResponse:
    ensure_children_started()
    app_status = {code: app_config.status() for code, app_config in LANG_APPS.items()}
    app_status["ingestion_worker"] = _worker_status()
    return JSONResponse(app_status)


@app.get("/favicon.ico", include_in_schema=False)
def favicon() -> Response:
    return Response(status_code=204)


if __name__ == "__main__":
    import uvicorn

    # A second launcher must not create another pair of child services before
    # failing to bind the already-used unified port.
    if _port_is_open(DEFAULT_PORT):
        print(f"SSBR unified service is already running on http://{DEFAULT_HOST}:{DEFAULT_PORT}")
        raise SystemExit(0)
    ensure_children_started()
    print("=" * 60)
    print("SSBR Unified / SSBR 中英文统一系统")
    print(f"URL: http://{DEFAULT_HOST}:{DEFAULT_PORT}")
    print("=" * 60)
    uvicorn.run(app, host=DEFAULT_HOST, port=DEFAULT_PORT)
