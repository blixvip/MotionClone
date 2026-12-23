$ErrorActionPreference = 'Stop'
$projectRoot = $PSScriptRoot
$pythonPath = Join-Path $projectRoot '.venv\Scripts\python.exe'
Set-Location -LiteralPath $projectRoot
if (-not (Test-Path -LiteralPath $pythonPath)) {
    & python -m venv (Join-Path $projectRoot '.venv')
    if ($LASTEXITCODE -ne 0) { throw 'Python 3.11+ is required.' }
}
# Each marker holds the hash of the lockfile it was installed from, so an update reinstalls once.
function Test-Installed($marker, $hash) {
    (Test-Path -LiteralPath $marker) -and (Get-Content -LiteralPath $marker -Raw) -eq $hash
}
$depsMarker = Join-Path $projectRoot '.venv\frameforge-ready'
$depsLock = Join-Path $projectRoot 'requirements.lock.txt'
$depsHash = (Get-FileHash -LiteralPath $depsLock).Hash
if (-not (Test-Installed $depsMarker $depsHash)) {
    & $pythonPath -m pip install -r $depsLock
    if ($LASTEXITCODE -ne 0) { throw 'Could not install MotionClone dependencies.' }
    Set-Content -LiteralPath $depsMarker -Value $depsHash -NoNewline
}
$existing = $null
$rendererRoot = Join-Path $projectRoot 'hyperframes'
$rendererMarker = Join-Path $rendererRoot 'node_modules\frameforge-ready'
$rendererHash = (Get-FileHash -LiteralPath (Join-Path $rendererRoot 'package-lock.json')).Hash
if (-not (Test-Installed $rendererMarker $rendererHash)) {
    & npm ci --prefix $rendererRoot --no-fund --no-audit
    if ($LASTEXITCODE -ne 0) { throw 'Could not install HyperFrames. Check Node.js and your connection.' }
    Set-Content -LiteralPath $rendererMarker -Value $rendererHash -NoNewline
}
try { $existing = Invoke-RestMethod -Uri 'http://127.0.0.1:4319/api/status' -TimeoutSec 15 } catch {}
if ($null -eq $existing) {
    Start-Process -FilePath $pythonPath -ArgumentList '-m','uvicorn','app.server:app','--host','127.0.0.1','--port','4319' -WorkingDirectory $projectRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $projectRoot 'server.log') -RedirectStandardError (Join-Path $projectRoot 'server-error.log')
    for ($attempt = 0; $attempt -lt 30; $attempt++) {
        Start-Sleep -Milliseconds 500
        try { $existing = Invoke-RestMethod -Uri 'http://127.0.0.1:4319/api/status' -TimeoutSec 3; break } catch {}
    }
}
if ($null -eq $existing) { throw 'MotionClone could not start. See server-error.log.' }
Start-Process 'http://127.0.0.1:4319'
