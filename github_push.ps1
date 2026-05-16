# GitHub push automation (Windows)
# Usage: .\github_push.ps1 -RepoUrl "https://github.com/username/AI_Expense_Tracker.git"

param(
    [Parameter(Mandatory = $true)]
    [string]$RepoUrl
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "Git is not installed or not in PATH."
}

if (-not (Test-Path ".git")) {
    git init
    git add .
    git commit -m "Initial Expense Tracker Commit"
    git branch -M main
    git remote add origin $RepoUrl
} else {
    Write-Host "Git repository already initialized. Adding and committing changes..." -ForegroundColor Yellow
    git add .
    git commit -m "Update Expense Tracker" -ErrorAction SilentlyContinue
    if (-not (git remote get-url origin 2>$null)) {
        git remote add origin $RepoUrl
    }
}

git push -u origin main
Write-Host "Pushed to $RepoUrl" -ForegroundColor Green
