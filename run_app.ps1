$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

$maintenanceLock = Join-Path $PSScriptRoot ".cache\maintenance.lock"
if (Test-Path -LiteralPath $maintenanceLock) {
    Write-Host "[INFO] SSBR is in index-maintenance mode; startup skipped." -ForegroundColor Yellow
    exit 0
}

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "[FAIL] .venv not found. Create it first and install requirements." -ForegroundColor Red
    exit 1
}

Write-Host "[INFO] Starting unified Chinese/English SSBR Web UI..."
Write-Host "[INFO] Open http://localhost:7870 after startup."
& (Join-Path $PSScriptRoot "run_unified_app.ps1")
