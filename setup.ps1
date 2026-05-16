# AI Expense Tracker - Windows setup automation
# Run: .\setup.ps1

$ErrorActionPreference = "Stop"
$ProjectRoot = $PSScriptRoot

Set-Location $ProjectRoot

Write-Host "=== AI Expense Tracker Setup ===" -ForegroundColor Cyan

# Create virtual environment
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
} else {
    Write-Host "Virtual environment already exists." -ForegroundColor Green
}

# Activate venv
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Install dependencies
Write-Host "Installing requirements..." -ForegroundColor Yellow
python -m pip install --upgrade pip
pip install -r requirements.txt

# Create folders and logo
Write-Host "Creating project folders and logo..." -ForegroundColor Yellow
python scripts\create_logo.py

Write-Host ""
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host "Run the app with: streamlit run app.py" -ForegroundColor Cyan
Write-Host "Or use: .\run.ps1" -ForegroundColor Cyan
