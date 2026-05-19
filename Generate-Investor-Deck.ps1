# Generate OpsForge investor materials
Set-Location $PSScriptRoot

Write-Host "=== Fixing HTML tags ===" -ForegroundColor Cyan
& "$PSScriptRoot\Fix-DeckHtml.ps1"

Write-Host "`n=== Generating PowerPoint (.pptx) ===" -ForegroundColor Cyan
python -m pip install python-pptx matplotlib -q
python .\generate_investor_pptx.py

Write-Host "`n=== Done ===" -ForegroundColor Green
Write-Host "1. Open OpsForge-Investor-Deck.html in Chrome/Edge (F11 fullscreen, arrow keys)"
Write-Host "2. Open OpsForge-Investor-Deck.pptx in PowerPoint (if generated)"
Write-Host "3. Open OpsForge-Diagrams-Reference.html to copy diagrams into Word"
