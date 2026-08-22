"""Check hard runtime prerequisites for SSBR ingestion V2."""

from __future__ import annotations

import argparse
import ctypes
import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.env import load_project_env  # noqa: E402


def _print(status: str, name: str, detail: str = "") -> None:
    print(f"[{status}] {name}{': ' + detail if detail else ''}")


def _is_admin() -> bool:
    if os.name != "nt":
        return os.geteuid() == 0 if hasattr(os, "geteuid") else False
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def _check_docker() -> bool:
    docker = shutil.which("docker")
    if not docker:
        _print("FAIL", "docker_cli", "docker is not installed or not on PATH")
        return False
    try:
        version = subprocess.run(
            [docker, "--version"],
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=20,
            check=False,
        )
        info = subprocess.run(
            [docker, "info"],
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=30,
            check=False,
        )
    except Exception as exc:
        _print("FAIL", "docker_daemon", str(exc))
        return False
    if version.returncode != 0:
        _print("FAIL", "docker_cli", (version.stderr or version.stdout).strip())
        return False
    if info.returncode != 0:
        _print("FAIL", "docker_daemon", (info.stderr or info.stdout).strip()[:500])
        return False
    _print("OK", "docker", version.stdout.strip())
    return True


def _psycopg_url(url: str) -> str:
    return url.replace("postgresql+psycopg://", "postgresql://", 1)


def _check_postgres(database_url: str | None) -> bool:
    if not database_url:
        _print("FAIL", "postgres", "DATABASE_URL is not set")
        return False
    if database_url.startswith("sqlite"):
        _print("FAIL", "postgres", "SQLite is not allowed for ingestion V2 production state")
        return False
    try:
        import psycopg
    except Exception as exc:
        _print("FAIL", "postgres_driver", f"psycopg import failed: {exc}")
        return False
    try:
        with psycopg.connect(_psycopg_url(database_url), connect_timeout=5) as conn:
            encoding = conn.execute("SHOW server_encoding").fetchone()[0]
            version = conn.execute("SHOW server_version").fetchone()[0]
    except Exception as exc:
        _print("FAIL", "postgres_connection", str(exc))
        return False
    if str(encoding).upper() != "UTF8":
        _print("FAIL", "postgres_utf8", f"server_encoding={encoding}; expected UTF8")
        return False
    _print("OK", "postgres_utf8", f"PostgreSQL {version}, server_encoding={encoding}")
    return True


def _check_redis(redis_url: str | None) -> bool:
    if not redis_url:
        _print("FAIL", "redis", "REDIS_URL is not set")
        return False
    parsed = urlparse(redis_url)
    host = parsed.hostname or "localhost"
    port = parsed.port or 6379
    try:
        with socket.create_connection((host, port), timeout=5) as sock:
            sock.sendall(b"*1\r\n$4\r\nPING\r\n")
            response = sock.recv(64)
    except Exception as exc:
        _print("FAIL", "redis_connection", str(exc))
        return False
    if not response.startswith(b"+PONG"):
        _print("FAIL", "redis_ping", response.decode("utf-8", errors="replace").strip())
        return False
    _print("OK", "redis", f"{host}:{port}")
    return True


def _probe_portable_initdb(initdb: Path, probe_dir: Path) -> bool:
    if not initdb.exists():
        _print("WARN", "portable_initdb", f"not found: {initdb}")
        return True
    if probe_dir.exists():
        shutil.rmtree(probe_dir)
    probe_dir.parent.mkdir(parents=True, exist_ok=True)
    command = [
        str(initdb),
        "-D",
        str(probe_dir),
        "-U",
        "ssbr",
        "--encoding=UTF8",
        "--locale=C",
        "--auth=trust",
    ]
    result = subprocess.run(
        command,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=120,
        check=False,
    )
    output = "\n".join(part for part in (result.stdout, result.stderr) if part).strip()
    if result.returncode == 0:
        _print("OK", "portable_initdb_utf8", f"initialized {probe_dir}")
        return True
    _print("FAIL", "portable_initdb_utf8", output[-1000:])
    return False


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database-url", default=os.environ.get("DATABASE_URL"))
    parser.add_argument("--redis-url", default=os.environ.get("REDIS_URL"))
    parser.add_argument(
        "--probe-portable-initdb",
        action="store_true",
        help="Run a destructive probe in .cache/runtime_checks/pg_utf8_probe.",
    )
    return parser.parse_args()


def main() -> int:
    load_project_env()
    args = parse_args()
    checks = []
    _print("INFO", "project", str(PROJECT_ROOT))
    _print("INFO", "is_admin", str(_is_admin()))
    checks.append(_check_docker())
    checks.append(_check_postgres(args.database_url or os.environ.get("DATABASE_URL")))
    checks.append(_check_redis(args.redis_url or os.environ.get("REDIS_URL")))
    if args.probe_portable_initdb:
        checks.append(
            _probe_portable_initdb(
                PROJECT_ROOT / ".cache" / "runtime" / "postgres16" / "pgsql" / "bin" / "initdb.exe",
                PROJECT_ROOT / ".cache" / "runtime_checks" / "pg_utf8_probe",
            )
        )
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
