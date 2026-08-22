$ErrorActionPreference = "Stop"
$maintenanceLock = Join-Path $PSScriptRoot ".cache\maintenance.lock"
if (Test-Path -LiteralPath $maintenanceLock) {
    Write-Host "[INFO] SSBR is in index-maintenance mode; startup skipped." -ForegroundColor Yellow
    exit 0
}

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    throw "English SSBR runtime was not found: $python"
}
$env:SSBR_LOCALE = "en"
$env:GRADIO_SERVER_PORT = "7862"
$env:SSBR_ENABLE_DATABASE_PAGE = "true"
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
Write-Host "[INFO] Starting the project-local English SSBR runtime..."
Write-Host "[INFO] Open http://127.0.0.1:7862 after startup."
& $python -X utf8 (Join-Path $PSScriptRoot "demo\app.py")
