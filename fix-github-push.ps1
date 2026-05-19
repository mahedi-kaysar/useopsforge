# Fix: ERROR Repository not found
# Cause: remote origin exists but GitHub repo was never created

$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

Write-Host "GitHub user (from remote):" -ForegroundColor Cyan
git remote get-url origin

Write-Host "`nChecking gh login..." -ForegroundColor Cyan
gh auth status
if ($LASTEXITCODE -ne 0) {
    Write-Host "Run: gh auth login" -ForegroundColor Yellow
    exit 1
}

$login = gh api user -q .login
Write-Host "Logged in as: $login" -ForegroundColor Green

if ($login -ne 'mahedi-kaysar') {
    Write-Host "WARNING: Remote uses mahedi-kaysar but you are logged in as $login" -ForegroundColor Yellow
    Write-Host "Either login as mahedi-kaysar or update remote URL."
}

Write-Host "`nCreating GitHub repo useopsforge (empty) ..." -ForegroundColor Cyan
# Create repo only — remote already configured
gh repo create useopsforge --public --description "OpsForge AI — business docs, investor deck, branding"

if ($LASTEXITCODE -ne 0) {
    Write-Host "If name taken, try: gh repo create useopsforge-docs --public" -ForegroundColor Yellow
    exit 1
}

Write-Host "`nPushing main ..." -ForegroundColor Cyan
git push -u origin main

Write-Host "`nDone: https://github.com/$login/useopsforge" -ForegroundColor Green
