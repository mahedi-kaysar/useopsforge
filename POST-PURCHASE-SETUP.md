# Post-purchase setup — useopsforge.com + useopsforge.ai

**Owner:** Md Mahdi Kaysar · OpsForge AI  
**Status:** Both domains registered on Cloudflare

---

## Your domain setup (recommended)

| Domain | Role |
|--------|------|
| **useopsforge.com** | Primary — website, email, marketing, investor links |
| **useopsforge.ai** | Redirect 301 → useopsforge.com (same brand, AI URL for pitches) |

---

## Checklist (do in order)

### 1. Secure both domains (5 min)

Cloudflare → **Domain Registration** → each domain → **Configuration**:

- [ ] **Registrar lock** — ON  
- [ ] **Auto-renew** — ON  
- [ ] **WHOIS privacy** — ON  
- [ ] **DNSSEC** — Enable (one click per domain)

### 2. Redirect .ai → .com (5 min)

**Domains** → **useopsforge.ai** → **Rules** → **Redirect Rules** → Create rule:

| Field | Value |
|-------|--------|
| Name | Redirect to com |
| When | Hostname equals `useopsforge.ai` OR `www.useopsforge.ai` |
| Then | Dynamic redirect, 301 |
| URL | `https://useopsforge.com${http.request.uri.path}` |

Or simpler: **Bulk Redirects** → all traffic from useopsforge.ai → `https://useopsforge.com`

Test: open https://useopsforge.ai — should land on useopsforge.com

### 3. Email — md.kaysar@useopsforge.com (10 min)

**useopsforge.com** → **Email** → **Email Routing** → Enable:

1. Add **destination** (your Gmail).  
2. Verify Gmail (Cloudflare sends confirmation).  
3. Create addresses:

| Address | Forwards to |
|---------|-------------|
| md.kaysar@useopsforge.com | Your Gmail |
| hello@useopsforge.com | Your Gmail (optional) |
| contact@useopsforge.com | Your Gmail (optional) |

Optional: also route `md.kaysar@useopsforge.ai` if Email Routing is enabled on .ai (or rely on .ai redirect for web only).

### 4. Add website to Cloudflare (if not already)

**Websites** → confirm both zones exist. DNS should be active on Cloudflare automatically if registered there.

### 5. Landing page DNS (when ready)

Point **useopsforge.com** to your host:

| Type | Name | Target | Notes |
|------|------|--------|-------|
| CNAME | www | `your-project.pages.dev` or Vercel/Netlify URL | Easiest |
| CNAME or A | @ | Same as www or use redirect www | Apex may need CNAME flattening on Cloudflare |

**Quick MVP:** Cloudflare **Pages** (free) — static HTML “OpsForge AI — Coming soon”.

SSL: **Full (strict)** when origin is ready; **Flexible** only for temporary testing.

### 6. Update public profiles

- [ ] Investor deck footer (already useopsforge.com)  
- [ ] LinkedIn — add website useopsforge.com  
- [ ] GitHub org/repo — Website field  
- [ ] Google Business / email signature  

---

## Branding summary

| Item | Value |
|------|--------|
| Product | OpsForge AI |
| Founder | Md Mahdi Kaysar |
| Primary URL | https://useopsforge.com |
| AI URL (redirects) | https://useopsforge.ai |
| Email | md.kaysar@useopsforge.com |
| GitHub | invst-git/OpsForge-AI |

---

## Optional next steps

1. **Google Search Console** — verify useopsforge.com  
2. **Simple landing page** — one page + waitlist (Mailchimp/Buttondown)  
3. **Trademark** — EU/IE search for “OpsForge” before heavy marketing  
4. **Stripe** — business name OpsForge AI when you charge customers  

---

## Files in this folder (updated)

- `BRANDING.md` — both domains  
- `OpsForge-Investor-Deck.html` — useopsforge.com  
- `DOMAIN-DECISION.md` — archived decision notes  

---

*Congratulations on securing both domains.*
