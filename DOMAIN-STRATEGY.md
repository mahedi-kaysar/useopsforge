# OpsForge — Domain Strategy

## ✅ Domains registered

| Domain | Status |
|--------|--------|
| **useopsforge.com** | Purchased |
| **useopsforge.ai** | Purchased |

Next steps: **POST-PURCHASE-SETUP.md** (redirect, email, DNS)

---

# Archive: opsforge.ai not available

## Why Cloudflare shows opsforge.ai as unavailable

**opsforge.ai is already registered** — it is not free to register.

| Check | Result |
|-------|--------|
| https://opsforge.ai | Live "Launching Soon" page (GoDaddy Website Builder) |
| Registrar signal | Powered by GoDaddy; contact form on site |
| Cloudflare Registrar | Correctly shows **unavailable** (someone else owns it) |

Cloudflare only lets you register **available** names. "Not available" usually means **taken**, not a Cloudflare bug.

**Also taken / in use (avoid confusion):**

| Domain | Status |
|--------|--------|
| opsforge.dev | Active SRE-as-a-Service site |
| opsforgeconsulting.com | Business ops consulting |
| opsforgeai.com | "Launching Soon" parking (likely squatter or parallel project) |
| opsforge.polsia.app | "OpsForge" IT consultant AI (different product) |
| opsforge.org | Minimal landing page |

---

## What you can do

### Option A — Register a different domain on Cloudflare (recommended)

1. Log in: https://dash.cloudflare.com  
2. Open **Domain Registration**: https://dash.cloudflare.com/?to=/:account/domains/register  
   Or search: https://domains.cloudflare.com  
3. Search each name below; pick one that shows **Available**.  
4. For **.ai**: minimum **2-year** registration on Cloudflare (registry rule).  
5. After purchase: enable **DNSSEC**, **Registrar Lock**, free **WHOIS redaction**.

### Option B — Try to buy opsforge.ai from the current owner

1. Use the contact form on https://opsforge.ai  
2. Or look up owner via WHOIS (registrant may be privacy-protected).  
3. Expect **€500–€5,000+** for a short .ai name (varies widely).  
4. Use a broker only if budget allows (Sedo, Dan.com, etc.).

### Option C — Use a subdomain until you buy a brand domain

- `opsforge.yourname.dev` on Cloudflare (free tier)  
- Good for MVP/demo only — not ideal for investors long term.

---

## Recommended names to search on Cloudflare (in order)

Search these in https://domains.cloudflare.com — availability changes daily.

### Tier 1 — Best fit for your product

| Domain | Why |
|--------|-----|
| **opsforge.app** | Modern, product/SaaS feel |
| **opsforge.cloud** | Matches "runs in your cloud" story |
| **useopsforge.com** | Clear CTA, usually available |
| **getopsforge.com** | Startup classic |
| **opsforge-ai.com** | Exact product name, .com trust |
| **opsforgeai.dev** | Developer audience |

### Tier 2 — Strong alternatives

| Domain |
|--------|
| tryopsforge.com |
| withopsforge.com |
| opsforgehq.com |
| opsforgeplatform.com |
| forgeops.ai |
| forgeops.cloud |

### Tier 3 — If .ai is required

| Domain | Note |
|--------|------|
| useopsforge.ai | May be available |
| getopsforge.ai | May be available |
| opsforge-ai.ai | Awkward but possible |

**Avoid for now:** opsforge.dev (live competitor), opsforge.com (check WHOIS — may be taken or expensive).

---

## Cloudflare .ai checklist

- [ ] Account on Cloudflare (free plan is fine to start)  
- [ ] Search domain at domains.cloudflare.com  
- [ ] Budget for **2 years** upfront (.ai minimum)  
- [ ] Add site to Cloudflare → DNS → point to OCI / Vercel / landing page  
- [ ] SSL: Full (strict) when origin is ready  
- [ ] Update email: e.g. `md@useopsforge.com` (Google Workspace or Cloudflare Email Routing)

---

## After you pick a domain

Update these files (or ask Cursor to update):

- `OpsForge-Investor-Deck.html` (slide 14 contact line)  
- `BRANDING.md`  
- `OpsForge AI Platform - Master Document.doc`  

Replace `opsforge.ai` with your chosen domain everywhere.

---

## Suggested pick for Md Mahdi Kaysar (pragmatic)

If you want **one action today**:

1. Search **useopsforge.com** and **opsforge.app** on Cloudflare.  
2. Register whichever is available (`.com` is easier for email and investors).  
3. Use **opsforge-ai.com** as backup if both are taken.

**Email pattern:** `md@useopsforge.com` or `hello@opsforge.app`

---

## Legal / brand note

"OpsForge" is used by several projects. Before heavy marketing:

- Check EU/IE trademark database for "OpsForge" in software/SaaS class.  
- Consider registering **OpsForge AI** as distinct brand if you use a compound name.  
- UK company **OPSFORGE LTD (SC692711)** was struck off — different from your product, but worth knowing for Companies House search.

---

*Last updated: May 2026*
