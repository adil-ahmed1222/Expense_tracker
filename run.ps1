# Quick run script for Windows
$ProjectRoot = $PSScriptRoot
Set-Location $ProjectRoot

if (-not (Test-Path "venv")) {
    Write-Host "Virtual environment not found. Running setup first..." -ForegroundColor Yellow
    & ".\setup.ps1"
}

& ".\venv\Scripts\Activate.ps1"

if (-not (Test-Path "assets\logo.png")) {
    python scripts\create_logo.py
}

streamlit run app.py
