# Copies the generated PNG logo into this folder (if Cursor assets path exists)
$src = "$env:USERPROFILE\.cursor\projects\C-Users-irina-AppData-Local-Temp-09f7d478-1a9a-4abf-8877-43622c40e1d4\assets\opsforge-logo.png"
$dst = Join-Path $PSScriptRoot "opsforge-logo.png"
if (Test-Path $src) {
  Copy-Item $src $dst -Force
  Write-Host "Copied logo to $dst"
} else {
  Write-Host "PNG not found at $src — use opsforge-logo.svg (already in folder)"
}
