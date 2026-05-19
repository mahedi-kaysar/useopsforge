# Fix: `ERROR: Repository not found`

## What went wrong

Your local git is configured correctly:

```
origin  git@github.com:mahedi-kaysar/useopsforge.git
```

But **that repository does not exist on GitHub yet** (404).  
`git push` fails because there is nothing to push to.

Common causes:

- `gh repo create` never ran successfully
- Remote was set manually before creating the repo on GitHub

---

## Fix (Git Bash — run in `~/Documents/useopsforge`)

### Step 1 — Confirm GitHub login

```bash
gh auth status
```

If not logged in:

```bash
gh auth login
```

Choose **GitHub.com** → **SSH** (you already use `git@github.com:`).

### Step 2 — Create the repo on GitHub

```bash
cd ~/Documents/useopsforge
gh repo create useopsforge --public --description "OpsForge AI — business docs, investor deck, branding"
```

If the name **useopsforge** is taken globally, use your username prefix:

```bash
gh repo create mahedi-kaysar/useopsforge --public --description "OpsForge AI docs"
```

### Step 3 — Push

```bash
git push -u origin main
```

### One-liner (create + push, if remote not set yet)

If you prefer to recreate remote in one go:

```bash
git remote remove origin
gh repo create useopsforge --public --source=. --remote=origin --push
```

---

## If push still fails (SSH / permissions)

### Option A — Test SSH

```bash
ssh -T git@github.com
```

Should say: `Hi mahedi-kaysar!`

If not, add SSH key: https://github.com/settings/keys

### Option B — Switch to HTTPS

```bash
git remote set-url origin https://github.com/mahedi-kaysar/useopsforge.git
git push -u origin main
```

(GitHub will prompt for credentials or use `gh auth setup-git`)

---

## Verify

Open: **https://github.com/mahedi-kaysar/useopsforge**

You should see README.md and your investor deck files.

---

## PowerShell script

```powershell
cd $HOME\Documents\useopsforge
powershell -ExecutionPolicy Bypass -File .\fix-github-push.ps1
```
