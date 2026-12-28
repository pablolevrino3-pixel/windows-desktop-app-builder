param(
    [string]$Python = "python",
    [string]$PythonVersion = "",
    [switch]$OneFile = $true,
    [switch]$PerUser = $false,
    [switch]$Sign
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

$AppName = (& $Python @pyArgs -c "from core.version import APP_NAME; print(APP_NAME)")
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($AppName)) {
    throw "Could not read APP_NAME from core/version.py"
}
$AppName = "$AppName".Trim()

$Publisher = (& $Python @pyArgs -c "from core.version import APP_PUBLISHER; print(APP_PUBLISHER)")
if ($LASTEXITCODE -ne 0) { $Publisher = "Your Name" }
$Publisher = "$Publisher".Trim()

Write-Host "== Tests =="
& $Python @pyArgs -m pytest -q
if ($LASTEXITCODE -ne 0) { throw "Tests failed" }

Write-Host "== Nuitka =="
$nuitkaArgs = @(
    "-m", "nuitka",
    "--standalone",
    "--enable-plugin=pyside6",
    "--windows-console-mode=disable",
    "--assume-yes-for-downloads",
    "--output-dir=dist",
    "--output-filename=$ExecutableName",
    "--company-name=$Publisher",
    "--product-name=$AppName",
    "--file-version=$AppVersion",
    "--product-version=$AppVersion",
    "--file-description=$AppName for Windows"
)

if ($OneFile) {
    $nuitkaArgs += "--onefile"
}

if ($PerUser) {
    $PrivilegeLevel = "lowest"
} else {
    $PrivilegeLevel = "admin"
}

if (Test-Path "assets\icon.ico") {
    $nuitkaArgs += "--windows-icon-from-ico=assets\icon.ico"
}
if (Test-Path "assets") {
    $nuitkaArgs += "--include-data-dir=assets=assets"
}
if (Test-Path "i18n") {
    $nuitkaArgs += "--include-data-dir=i18n=i18n"
}

$nuitkaArgs += "app.py"
& $Python @pyArgs @nuitkaArgs
if ($LASTEXITCODE -ne 0) { throw "Nuitka failed" }

if ($Sign) {
    Write-Host "== Signing =="
    Write-Host "No signing tool configured. Add your code-signing command here before publishing."
}

Write-Host "== Inno Setup =="
$iscc = "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
if (-not (Test-Path $iscc)) {
    $iscc = "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
}
if (-not (Test-Path $iscc)) { throw "ISCC.exe not found. Install Inno Setup 6." }
& $iscc "/DAppVersion=$AppVersion" "/DAppExeName=$ExecutableName" "/DAppName=$AppName" "/DPrivilegesRequired=$PrivilegeLevel" "installer\installer.iss"
if ($LASTEXITCODE -ne 0) { throw "Inno Setup failed" }

Write-Host "== Done =="
Get-ChildItem dist, dist_installer | Select-Object Name, Length
