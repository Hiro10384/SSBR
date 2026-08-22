# Uvicorn/FastAPI can emit non-fatal deprecation warnings on stderr during
# startup. Windows PowerShell turns native stderr into ErrorRecord objects, so
# `Stop` would tear down an otherwise healthy server before it binds its ports.
$ErrorActionPreference = "Continue"

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$maintenanceLock = Join-Path $root ".cache\maintenance.lock"
if (Test-Path -LiteralPath $maintenanceLock) {
    Write-Host "[INFO] SSBR is in index-maintenance mode; startup skipped." -ForegroundColor Yellow
    exit 0
}
$python = Join-Path $root ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    $python = "python"
}

$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
$env:GRADIO_ANALYTICS_ENABLED = "False"

# The bundled Windows ingestion services use non-default ports. Keep explicit
# environment overrides, but make the standard launcher work on this machine.
$useBundledDatabase = -not [bool]$env:DATABASE_URL
if ($useBundledDatabase) {
    $env:DATABASE_URL = "postgresql+psycopg://ssbr@127.0.0.1:55433/ssbr_utf8?client_encoding=utf8&connect_timeout=3"
}
if (-not $env:REDIS_URL) {
    $env:REDIS_URL = "redis://127.0.0.1:56379/0"
}
if (-not $env:CELERY_RESULT_BACKEND) {
    $env:CELERY_RESULT_BACKEND = "redis://127.0.0.1:56379/1"
}
if (-not $env:SSBR_INGESTION_QUEUE) {
    $env:SSBR_INGESTION_QUEUE = "ssbr-ingestion-zh"
}
if (-not $env:SSBR_INGESTION_LOCAL_FALLBACK) {
    $env:SSBR_INGESTION_LOCAL_FALLBACK = "true"
}

if (-not $env:SSBR_UNIFIED_PORT) {
    $env:SSBR_UNIFIED_PORT = "7870"
}

function Test-LocalTcpPort([int]$Port) {
    $client = [System.Net.Sockets.TcpClient]::new()
    try {
        $task = $client.ConnectAsync("127.0.0.1", $Port)
        return $task.Wait(1000) -and $client.Connected
    }
    catch {
        return $false
    }
    finally {
        $client.Dispose()
    }
}

# Do not start a second child-service tree when the unified entry is already
# running. Previously the new 7870 process failed only after spawning another
# Chinese/English pair, which could survive as orphan services.
if (Test-LocalTcpPort ([int]$env:SSBR_UNIFIED_PORT)) {
    Write-Host "[INFO] SSBR unified service is already running on port $($env:SSBR_UNIFIED_PORT)." -ForegroundColor Green
    exit 0
}

function Stop-StaleSsbrChildServices {
    $expectedApps = @()
    $projectParent = Split-Path -Parent $root
    $candidateRoots = @($root)
    $candidateRoots += Get-ChildItem -LiteralPath $projectParent -Directory -ErrorAction SilentlyContinue |
        Where-Object {
            (Test-Path -LiteralPath (Join-Path $_.FullName "english_literature_kb")) -and
            (Test-Path -LiteralPath (Join-Path $_.FullName "demo\app.py"))
        } |
        Select-Object -ExpandProperty FullName
    foreach ($candidateRoot in $candidateRoots) {
        $appPath = Join-Path $candidateRoot "demo\app.py"
        if (Test-Path -LiteralPath $appPath) {
            $expectedApps += [IO.Path]::GetFullPath($appPath).ToLowerInvariant()
        }
    }

    $netstatOutput = (& netstat.exe -ano) -join "`n"
    $listeners = [regex]::Matches(
        $netstatOutput,
        '(?m)^\s*TCP\s+\S+:(\d+)\s+\S+\s+LISTENING\s+(\d+)\s*$'
    )
    foreach ($listener in $listeners) {
        $port = [int]$listener.Groups[1].Value
        if ($port -lt 7861 -or $port -gt 7940) {
            continue
        }
        $processId = [int]$listener.Groups[2].Value
        $process = Get-CimInstance Win32_Process -Filter "ProcessId=$processId" -ErrorAction SilentlyContinue
        $commandLine = ([string]$process.CommandLine).ToLowerInvariant()
        $isManagedChild = $expectedApps | Where-Object { $commandLine.Contains($_) }
        if ($isManagedChild) {
            Write-Host "[INFO] Stopping stale SSBR child on port $port (PID $processId)." -ForegroundColor Yellow
            & taskkill.exe /PID $processId /T /F | Out-Null
        }
    }
}

# If a previous unified parent crashed, its web children may still own one of
# the managed port slots. Remove only verified SSBR child commands before the
# new parent chooses ports, preventing a second 7863/7864 service pair.
Stop-StaleSsbrChildServices

# Restore the existing local ingestion database when this workstation restarts.
# This never initializes or replaces a database; it only starts the configured
# data directory that already contains the ingestion job history.
if ($useBundledDatabase -and -not (Test-LocalTcpPort 55433)) {
    $pgCtl = Join-Path $root ".cache\runtime\postgres16\pgsql\bin\pg_ctl.exe"
    $pgData = Join-Path $root ".cache\runtime\pgdata_audit_sqlascii"
    $pgLog = Join-Path $root ".cache\runtime\postgres-audit-restart.log"
    $pgStartOut = Join-Path $root ".cache\runtime\pg-ctl-start.stdout.log"
    $pgStartErr = Join-Path $root ".cache\runtime\pg-ctl-start.stderr.log"
    $postmasterPid = Join-Path $pgData "postmaster.pid"
    if ((Test-Path -LiteralPath $pgCtl) -and (Test-Path -LiteralPath $pgData)) {
        if (Test-Path -LiteralPath $postmasterPid) {
            $recordedPid = Get-Content -LiteralPath $postmasterPid -TotalCount 1 -ErrorAction SilentlyContinue
            if ($recordedPid -and -not (Get-Process -Id ([int]$recordedPid) -ErrorAction SilentlyContinue)) {
                Remove-Item -LiteralPath $postmasterPid -Force
            }
        }
        # Do not pipe pg_ctl into Out-Null.  On Windows the spawned postgres
        # wrapper can retain that pipe and prevent the frontend launcher from
        # continuing even after the database is already accepting connections.
        $pgArguments = "start -D `"$pgData`" -l `"$pgLog`" -o `"-p 55433 -h 127.0.0.1`" -w -t 30"
        $pgStart = Start-Process `
            -FilePath $pgCtl `
            -ArgumentList $pgArguments `
            -WindowStyle Hidden `
            -Wait `
            -PassThru `
            -RedirectStandardOutput $pgStartOut `
            -RedirectStandardError $pgStartErr
        if ($pgStart.ExitCode -ne 0 -and -not (Test-LocalTcpPort 55433)) {
            Write-Warning "PostgreSQL startup returned exit code $($pgStart.ExitCode); see $pgStartErr."
        }
        $deadline = (Get-Date).AddSeconds(30)
        while ((Get-Date) -lt $deadline -and -not (Test-LocalTcpPort 55433)) {
            Start-Sleep -Milliseconds 500
        }
    }
}
if ($useBundledDatabase -and -not (Test-LocalTcpPort 55433)) {
    Write-Warning "PostgreSQL is unavailable on 127.0.0.1:55433; upload summarization will return a fast database error."
}

Set-Location -LiteralPath $root
& $python -X utf8 (Join-Path $root "demo\unified_app.py")
