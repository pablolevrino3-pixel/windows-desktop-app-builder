param(
    [string]$Python = "py",
    [string]$PythonVersion = "-3.13"
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$pyArgs = @()
if ($PythonVersion) { $pyArgs += $PythonVersion }

$ExecutableName = (& $Python @pyArgs -c "from core.version import APP_EXE; print(APP_EXE)")
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($ExecutableName)) {
    throw "Could not read APP_EXE from core/version.py"
}
$ExecutableName = "$ExecutableName".Trim()

$AppVersion = (& $Python @pyArgs -c "from core.version import APP_VERSION; print(APP_VERSION)")
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($AppVersion)) {
    throw "Could not read APP_VERSION from core/version.py"
}
$AppVersion = "$AppVersion".Trim()

Write-Host "== Tests =="
& $Python @pyArgs -m pytest -q
if ($LASTEXITCODE -ne 0) { throw "Tests failed" }

Write-Host "== Nuitka =="
$nuitkaArgs = @(
    "-m", "nuitka",
    "--standalone",
    "--onefile",
    "--enable-plugin=pyside6",
    "--windows-console-mode=disable",
    "--assume-yes-for-downloads",
    "--output-dir=dist",
    "--output-filename=$ExecutableName"
)
if (Test-Path "assets\icon.ico") {
    $nuitkaArgs += "--windows-icon-from-ico=assets\icon.ico"
}
$nuitkaArgs += "app.py"
& $Python @pyArgs @nuitkaArgs
if ($LASTEXITCODE -ne 0) { throw "Nuitka failed" }

Write-Host "== Inno Setup =="
$iscc = "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
if (-not (Test-Path $iscc)) {
    $iscc = "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
}
if (-not (Test-Path $iscc)) { throw "ISCC.exe not found. Install Inno Setup 6." }
& $iscc "/DAppVersion=$AppVersion" "/DAppExeName=$ExecutableName" "installer\installer.iss"
if ($LASTEXITCODE -ne 0) { throw "Inno Setup failed" }

Write-Host "== Done =="
Get-ChildItem dist, dist_installer | Select-Object Name, Length
