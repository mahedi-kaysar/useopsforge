# OpsForge AI — create GitHub repo and push (run once)
# Prerequisites: git installed, GitHub CLI: https://cli.github.com/
# Login: gh auth login

$ErrorActionPreference = 'Continue'
$dir = $PSScriptRoot
$outFile = Join-Path $dir 'git-push-result.txt'
$log = @()

function Log($m) {
    $script:log += "$(Get-Date -Format 'HH:mm:ss') $m"
    Write-Host $m
}

Set-Location $dir
Log "Working directory: $dir"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Log 'FAILURE: git is not installed'
    $log | Set-Content $outFile -Encoding utf8
    exit 1
}

if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    Log 'FAILURE: GitHub CLI (gh) is not installed. Install from https://cli.github.com/'
    $log | Set-Content $outFile -Encoding utf8
    exit 1
}

if (-not (Test-Path README.md)) {
    Log 'WARNING: README.md missing'
}

if (-not (Test-Path .git)) {
    git init | ForEach-Object { Log $_ }
    git branch -M main 2>&1 | ForEach-Object { Log $_ }
} else {
    Log 'Git repository already exists'
}

git add -A 2>&1 | ForEach-Object { Log $_ }
$status = git status --porcelain 2>&1
if (-not $status) {
    Log 'Nothing to commit (already committed?)'
} else {
    git commit -m "Initial commit: OpsForge AI business docs, investor deck, branding" 2>&1 | ForEach-Object { Log $_ }
}

$branch = (git rev-parse --abbrev-ref HEAD 2>&1) -join ''
$fileCount = @(git ls-files 2>$null).Count
Log "Branch: $branch"
Log "Tracked files: $fileCount"

$auth = gh auth status 2>&1 | Out-String
Log $auth
if ($LASTEXITCODE -ne 0) {
    Log ''
    Log 'FAILURE: Not logged in to GitHub. Run: gh auth login'
    $log | Set-Content $outFile -Encoding utf8
    exit 1
}

# Repo name candidates (first available wins)
$names = @('useopsforge', 'useopsforge-docs', 'opsforge-ai-platform')
$created = $false
$repoUrl = ''

foreach ($name in $names) {
    Log "Creating repo: $name ..."
    if (git remote get-url origin 2>$null) {
        Log 'Remote origin already exists — pushing only'
        git push -u origin $branch 2>&1 | ForEach-Object { Log $_ }
        if ($LASTEXITCODE -eq 0) { $created = $true }
        break
    }

    $result = gh repo create $name --public --source=. --remote=origin `
        --description "OpsForge AI — business docs, investor deck, branding (Md Mahdi Kaysar)" `
        --push 2>&1 | Out-String
    Log $result.Trim()

    if ($LASTEXITCODE -eq 0) {
        $created = $true
        $remote = (git remote get-url origin 2>&1) -join ''
        if ($remote -match 'github\.com[:/](.+?)(\.git)?$') {
            $repoUrl = "https://github.com/$($matches[1])"
        }
        Log "SUCCESS: $repoUrl"
        break
    }
}

if (-not $created) {
    Log 'FAILURE: Could not create repo. Name may be taken — edit $names in this script or create manually on GitHub.'
}

Log ''
Log '--- Summary ---'
Log "Repo: $repoUrl"
Log "Branch: $branch"
Log "Files: $fileCount"

$log | Set-Content $outFile -Encoding utf8
Write-Host "`nFull log saved to: $outFile"
