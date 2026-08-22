from __future__ import annotations

import os
import sys
from pathlib import Path
from types import SimpleNamespace

from demo import unified_app

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from utils.vector_store import _chroma_client_path


def test_windows_managed_shutdown_terminates_the_complete_process_tree(monkeypatch) -> None:
    calls: list[object] = []

    class FakeProcess:
        pid = 4321

        @staticmethod
        def poll():
            return None

        @staticmethod
        def wait(timeout):
            calls.append(("wait", timeout))
            return 0

    monkeypatch.setattr(unified_app.os, "name", "nt")
    monkeypatch.setattr(
        unified_app.subprocess,
        "run",
        lambda args, **kwargs: calls.append((args, kwargs)),
    )

    unified_app._terminate_process_tree(FakeProcess())

    assert calls[0][0] == ["taskkill", "/PID", "4321", "/T", "/F"]
    assert calls[1] == ("wait", 10.0)


def test_managed_app_rejects_an_open_port_with_the_wrong_http_route(
    monkeypatch,
    tmp_path: Path,
) -> None:
    config = unified_app.ManagedApp(
        "en",
        "English",
        tmp_path,
        preferred_port=7862,
        port=7862,
    )
    launches: list[dict[str, object]] = []
    fake_process = SimpleNamespace(pid=1234, poll=lambda: None)

    monkeypatch.setattr(unified_app, "LOG_DIR", tmp_path / "logs")
    monkeypatch.setattr(unified_app, "_url_is_ready", lambda _url: False)
    monkeypatch.setattr(
        unified_app,
        "_python_for",
        lambda root: root / ".venv" / "Scripts" / "python.exe",
    )

    def choose_port(start: int, reserved_ports: set[int]) -> int:
        assert start == 7862
        assert 7862 not in reserved_ports
        return 7863

    monkeypatch.setattr(unified_app, "_find_free_port", choose_port)

    def fake_popen(*args, **kwargs):
        launches.append({"args": args, "kwargs": kwargs})
        return fake_process

    monkeypatch.setattr(unified_app.subprocess, "Popen", fake_popen)

    unified_app._start_managed_app(config, {7861, 7862})

    assert config.port == 7863
    assert config.process is fake_process
    assert launches[0]["kwargs"]["env"]["GRADIO_SERVER_PORT"] == "7863"
    assert launches[0]["kwargs"]["env"]["SSBR_ENABLE_DATABASE_PAGE"] == "true"
    assert launches[0]["args"][0] == [
        str(tmp_path / ".venv" / "Scripts" / "python.exe"),
        str(tmp_path / "demo" / "app.py"),
    ]
    assert launches[0]["kwargs"]["cwd"] == str(tmp_path)


def test_ensure_children_started_reconciles_routes_after_initial_start(
    monkeypatch,
    tmp_path: Path,
) -> None:
    apps = {
        "zh": unified_app.ManagedApp("zh", "中文", tmp_path, 7861, port=7861),
        "en": unified_app.ManagedApp("en", "English", tmp_path, 7862, port=7862),
    }
    checked: list[str] = []

    monkeypatch.setattr(unified_app, "LANG_APPS", apps)
    monkeypatch.setattr(unified_app, "MAINTENANCE_LOCK", tmp_path / "no-lock")
    monkeypatch.setattr(unified_app, "_started", True)
    monkeypatch.setattr(unified_app, "_port_is_open", lambda _port: True)
    monkeypatch.setattr(
        unified_app,
        "_start_managed_app",
        lambda config, _reserved: checked.append(config.code),
    )

    unified_app.ensure_children_started()

    assert checked == ["zh", "en"]


def test_unified_english_page_uses_the_reconciled_managed_port(monkeypatch, tmp_path: Path) -> None:
    apps = {
        "zh": unified_app.ManagedApp("zh", "中文", tmp_path, 7861, port=7861),
        "en": unified_app.ManagedApp("en", "English", tmp_path, 7862, port=7863),
    }
    waited: list[str] = []

    monkeypatch.setattr(unified_app, "LANG_APPS", apps)
    monkeypatch.setattr(unified_app, "ensure_children_started", lambda: None)
    monkeypatch.setattr(
        unified_app,
        "_wait_for_managed_app",
        lambda config: waited.append(config.code) or True,
    )

    html = unified_app._page("en")

    assert waited == ["en"]
    assert 'href="/zh"' in html
    assert 'src="http://127.0.0.1:7863/app"' in html


def test_each_shell_uses_its_project_local_runtime() -> None:
    chinese = unified_app._child_env(unified_app.PROJECT_ROOT, 7861, locale="zh")
    english = unified_app._child_env(unified_app.ENGLISH_ROOT, 7862, locale="en")

    assert "SSBR_CANONICAL_PROJECT_ROOT" not in chinese
    assert "SSBR_CANONICAL_PROJECT_ROOT" not in english
    chinese_paths = chinese["PYTHONPATH"].split(os.pathsep)
    english_paths = english["PYTHONPATH"].split(os.pathsep)
    assert chinese_paths[:2] == [
        str(unified_app.PROJECT_ROOT),
        str(unified_app.PROJECT_ROOT / "scripts"),
    ]
    assert english_paths[:2] == [
        str(unified_app.ENGLISH_ROOT),
        str(unified_app.ENGLISH_ROOT / "scripts"),
    ]
    assert str(unified_app.PROJECT_ROOT) not in english_paths[:2]
    assert chinese["SSBR_LOCALE"] == "zh"
    assert english["SSBR_LOCALE"] == "en"
    assert not any(key.startswith("RAG_V2_") for key in english)


def test_unified_parent_can_import_project_services_when_run_as_a_script() -> None:
    source = (unified_app.PROJECT_ROOT / "demo" / "unified_app.py").read_text(
        encoding="utf-8-sig"
    )

    assert "sys.path.insert(0, str(PROJECT_ROOT))" in source


def test_english_shell_uses_the_unified_three_library_contract() -> None:
    source = (unified_app.ENGLISH_ROOT / "demo" / "app.py").read_text(
        encoding="utf-8-sig"
    )

    assert '{"journal", "thesis", "patent"}' in source
    assert '"thesis": "Thesis Database"' in source
    assert '"patent": "Patent Database"' in source
    assert '"cn_thesis": "Chinese Thesis Database"' not in source
    assert '"en_thesis": "English Thesis Database"' not in source


def test_child_env_supplies_local_ingestion_defaults_when_launcher_env_is_missing(
    monkeypatch,
) -> None:
    runtime_keys = (
        "DATABASE_URL",
        "REDIS_URL",
        "CELERY_RESULT_BACKEND",
        "SSBR_INGESTION_QUEUE",
        "SSBR_INGESTION_LOCAL_FALLBACK",
    )
    for key in runtime_keys:
        monkeypatch.delenv(key, raising=False)

    chinese = unified_app._child_env(unified_app.PROJECT_ROOT, 7861, locale="zh")
    english = unified_app._child_env(unified_app.ENGLISH_ROOT, 7862, locale="en")

    expected_database = (
        "postgresql+psycopg://ssbr@127.0.0.1:55433/"
        "ssbr_utf8?client_encoding=utf8&connect_timeout=3"
    )
    for child in (chinese, english):
        assert child["DATABASE_URL"] == expected_database
        assert child["REDIS_URL"] == "redis://127.0.0.1:56379/0"
        assert child["CELERY_RESULT_BACKEND"] == "redis://127.0.0.1:56379/1"
        assert child["SSBR_INGESTION_QUEUE"] == "ssbr-ingestion-zh"
        assert child["SSBR_INGESTION_LOCAL_FALLBACK"] == "true"


def test_child_env_preserves_explicit_ingestion_runtime_overrides(monkeypatch) -> None:
    overrides = {
        "DATABASE_URL": "postgresql+psycopg://example.test:5432/custom",
        "REDIS_URL": "redis://example.test:6379/2",
        "CELERY_RESULT_BACKEND": "redis://example.test:6379/3",
        "SSBR_INGESTION_QUEUE": "custom-ingestion",
        "SSBR_INGESTION_LOCAL_FALLBACK": "false",
    }
    for key, value in overrides.items():
        monkeypatch.setenv(key, value)

    child = unified_app._child_env(unified_app.PROJECT_ROOT, 7861, locale="zh")

    for key, value in overrides.items():
        assert child[key] == value


def test_chroma_path_is_relative_for_a_same_drive_sibling_project(
    monkeypatch,
    tmp_path: Path,
) -> None:
    canonical = tmp_path / "SSBR" / ".cache" / "chroma_db_v2"
    english = tmp_path / "SSBR-English"
    canonical.mkdir(parents=True)
    english.mkdir()
    monkeypatch.chdir(english)

    client_path = _chroma_client_path(canonical)

    assert not Path(client_path).is_absolute()
    assert Path(client_path).resolve() == canonical.resolve()
    assert client_path == os.path.relpath(canonical.resolve(), english.resolve())
