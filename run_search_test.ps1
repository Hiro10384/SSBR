$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "[FAIL] .venv not found. Create it first and install requirements." -ForegroundColor Red
    exit 1
}

Write-Host "[INFO] Running search-only test..."
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "How can silica dispersion be improved?" --search-only --top-k 3
