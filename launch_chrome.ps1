param(
    [int]$Port = 9222,
    [string]$ProfileDir = "D:\Flow\.chrome-profile",
    [string]$Url = "https://flow.google.com"
)

$ErrorActionPreference = "Stop"

$chromePaths = @(
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
    "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
)

$chromeExe = $chromePaths | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $chromeExe) {
    Write-Host "[ERROR] Google Chrome not found." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

New-Item -ItemType Directory -Force -Path $ProfileDir | Out-Null

$listening = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if ($listening) {
    Write-Host "[Flow Studio] Chrome CDP is already running on http://127.0.0.1:$Port" -ForegroundColor Green
    Read-Host "Press Enter to exit"
    exit 0
}

Write-Host "[Flow Studio] Starting dedicated Chrome..." -ForegroundColor Cyan
Write-Host "  Chrome : $chromeExe"
Write-Host "  Profile: $ProfileDir"
Write-Host "  CDP URL: http://127.0.0.1:$Port"
Write-Host "  URL    : $Url"

$argsList = @(
    "--remote-debugging-port=$Port",
    "--user-data-dir=$ProfileDir",
    "--no-first-run",
    "--no-default-browser-check",
    "--start-maximized",
    $Url
)

Start-Process -FilePath $chromeExe -ArgumentList $argsList
Start-Sleep -Seconds 2

$ready = $false
for ($i = 0; $i -lt 10; $i++) {
    try {
        $resp = Invoke-WebRequest -UseBasicParsing -Uri "http://127.0.0.1:$Port/json/version" -TimeoutSec 2
        if ($resp.StatusCode -eq 200) { $ready = $true; break }
    } catch {}
    Start-Sleep -Seconds 1
}

if ($ready) {
    Write-Host "[OK] Chrome CDP is ready on http://127.0.0.1:$Port" -ForegroundColor Green
} else {
    Write-Host "[WARN] Chrome launched, waiting for CDP port $Port..." -ForegroundColor Yellow
}
Read-Host "Press Enter to close this window (Chrome will stay open)"
