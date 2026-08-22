from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_standard_launcher_configures_local_ingestion_services():
    launcher = (PROJECT_ROOT / "run_unified_app.ps1").read_text(encoding="utf-8-sig")

    assert '$useBundledDatabase = -not [bool]$env:DATABASE_URL' in launcher
    assert 'if ($useBundledDatabase)' in launcher
    assert "127.0.0.1:55433/ssbr" in launcher
    assert "connect_timeout=3" in launcher
    assert "pg_ctl.exe" in launcher
    assert 'if (-not $env:REDIS_URL)' in launcher
    assert "127.0.0.1:56379/0" in launcher
    assert 'if (-not $env:CELERY_RESULT_BACKEND)' in launcher
    assert "127.0.0.1:56379/1" in launcher
    assert 'if (-not $env:SSBR_INGESTION_QUEUE)' in launcher
    assert "ssbr-ingestion-zh" in launcher
    assert 'if (-not $env:SSBR_INGESTION_LOCAL_FALLBACK)' in launcher
    assert 'SSBR_INGESTION_LOCAL_FALLBACK = "true"' in launcher
    assert 'Test-LocalTcpPort ([int]$env:SSBR_UNIFIED_PORT)' in launcher
    assert "SSBR unified service is already running" in launcher
    assert "function Stop-StaleSsbrChildServices" in launcher
    assert "Get-CimInstance Win32_Process" in launcher
    assert "taskkill.exe /PID $processId /T /F" in launcher


def test_bundled_database_start_does_not_hold_the_frontend_pipeline_open():
    launcher = (PROJECT_ROOT / "run_unified_app.ps1").read_text(encoding="utf-8-sig")

    assert "Start-Process" in launcher
    assert "-WindowStyle Hidden" in launcher
    assert "-Wait" in launcher
    assert "& $pgCtl start" not in launcher


def test_unified_app_manages_the_chinese_ingestion_worker():
    source = (PROJECT_ROOT / "demo" / "unified_app.py").read_text(encoding="utf-8-sig")

    assert '"scripts.ingestion_worker:celery_app"' in source
    assert '"--pool=solo"' in source
    assert 'f"--queues={INGESTION_QUEUE}"' in source
    assert "_start_ingestion_worker()" in source
