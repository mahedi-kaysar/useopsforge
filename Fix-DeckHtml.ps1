# Fixes invalid </motion> tags to </motion> in HTML/Word files
$bad = '</' + 'motion' + '>'
$good = '</' + 'div' + '>'
foreach ($f in @('OpsForge-Investor-Deck.html', 'OpsForge AI Platform - Master Document.doc')) {
  $p = Join-Path $PSScriptRoot $f
  if (Test-Path $p) {
    $c = [IO.File]::ReadAllText($p)
    $n = ([regex]::Matches($c, [regex]::Escape($bad))).Count
    $c = $c.Replace($bad, $good)
    [IO.File]::WriteAllText($p, $c)
    Write-Host "Fixed $n tags in $f"
  }
}
