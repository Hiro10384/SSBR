$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "[FAIL] .venv not found. Create it first and install requirements." -ForegroundColor Red
    exit 1
}

$python = ".\.venv\Scripts\python.exe"

Write-Host "============================================================"
Write-Host "[1/5] Doctor"
Write-Host "============================================================"
& $python -X utf8 scripts\doctor.py

Write-Host "============================================================"
Write-Host "[2/5] Build vector cache"
Write-Host "============================================================"
& $python -X utf8 scripts\build_vector_cache.py --force

Write-Host "============================================================"
Write-Host "[3/5] Reranker warmup"
Write-Host "============================================================"
& $python -X utf8 scripts\reranker.py --warmup

Write-Host "============================================================"
Write-Host "[4/5] Search-only test"
Write-Host "============================================================"
& $python -X utf8 scripts\qa_engine.py --query "How can silica dispersion be improved in SSBR compounds?" --search-only --top-k 3

Write-Host "============================================================"
Write-Host "[5/5] Full QA test"
Write-Host "============================================================"
& $python -X utf8 scripts\qa_engine.py --query "How can silica dispersion be improved in SSBR compounds?" --top-k 3
