$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "[FAIL] .venv not found. Create it first and install requirements." -ForegroundColor Red
    exit 1
}

Write-Host "[INFO] Running full QA test..."
.\.venv\Scripts\python.exe -X utf8 scripts\qa_engine.py --query "如何改善白炭黑分散性？" --top-k 3
