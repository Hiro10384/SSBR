$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "[FAIL] .venv not found. Create it first and install requirements." -ForegroundColor Red
    exit 1
}

Write-Host "[INFO] Building the English SSBR ChromaDB vector index..."
.\.venv\Scripts\python.exe -X utf8 scripts\build_vector_cache.py --force
