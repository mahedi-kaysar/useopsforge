# Generates native .docx with embedded PNG diagrams
Set-Location $PSScriptRoot
Write-Host "Installing dependencies if needed..."
python -m pip install python-docx matplotlib -q
Write-Host "Generating document..."
python .\generate_opsforge_doc.py
if (Test-Path ".\OpsForge AI Platform - Master Document.docx") {
    $f = Get-Item ".\OpsForge AI Platform - Master Document.docx"
    Write-Host "SUCCESS: $($f.FullName) ($($f.Length) bytes)"
} else {
    Write-Host "Generation failed. Use OpsForge AI Platform - Master Document.doc instead."
}
