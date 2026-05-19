# Register useopsforge domains on Cloudflare

## Pricing you found

| Domain | Price | Buy? |
|--------|-------|------|
| **useopsforge.com** | **~€10** | **Yes — buy first** |
| **useopsforge.ai** | **~€80** | **Yes if total budget ~€90 OK** |

**Recommended: buy both (~€90)** — .com for email and investors, .ai for AI story (redirect to .com).

**Product brand:** OpsForge AI · avoids taken **opsforge.ai**

---

## Before you pay — confirm at checkout

Cloudflare **.ai** rules:

- Usually **minimum 2 years** registration → €80 may be **per year** (~€160 total) or **for 2 years** — read the checkout line carefully.
- Price is **at-cost** (no markup) on Cloudflare Registrar.
- WHOIS privacy is **included**.

---

## Step-by-step (5–10 minutes)

### 1. Register

1. Log in: https://dash.cloudflare.com  
2. Go to **Domain Registration** → **Register domains**  
   Direct: https://dash.cloudflare.com/?to=/:account/domains/register  
3. Search: `useopsforge.ai`  
4. Add to cart → complete payment.

### 2. Secure the domain (do immediately)

In **Domains** → **useopsforge.ai** → **Configuration**:

| Setting | Action |
|---------|--------|
| **Registrar lock** | ON |
| **Auto-renew** | ON (avoid losing the name) |
| **WHOIS privacy** | ON (default) |
| **DNSSEC** | Enable (one click) |

### 3. Add site to Cloudflare (for website + SSL)

1. **Websites** → **Add a site** → `useopsforge.ai`  
2. Choose **Free** plan (fine for landing page).  
3. Cloudflare will show **nameservers** — if you registered on Cloudflare Registrar, DNS is often already on Cloudflare.

### 4. Email — md.kaysar@useopsforge.ai (free option)

**Cloudflare Email Routing** (recommended to start):

1. **Email** → **Email Routing** → enable for `useopsforge.ai`  
2. Add destination: your Gmail (e.g. personal email).  
3. Create rule: `md.kaysar@useopsforge.ai` → forward to Gmail.  
4. Optional: `hello@`, `contact@`, `support@` → same inbox.

Later: Google Workspace (~€6/user/mo) if you want full mailbox.

### 5. Landing page (optional MVP)

Point DNS when ready:

| Type | Name | Content |
|------|------|---------|
| CNAME | `www` | Your host (Vercel, Netlify, OCI, etc.) |
| A or CNAME | `@` | Same as www or use redirect |

For a quick "coming soon" page: Cloudflare **Workers** or **Pages**, or Vercel free tier.

### 6. Update your materials

Already updated in this folder:

- `OpsForge-Investor-Deck.html`  
- `BRANDING.md`  
- `generate_investor_pptx.py`  

Use **md.kaysar@useopsforge.ai** on business cards and LinkedIn.

---

## Checklist after registration

- [ ] Domain registered on Cloudflare  
- [ ] Registrar lock + auto-renew ON  
- [ ] Email routing: md.kaysar@useopsforge.ai works  
- [ ] HTTPS landing page (even one page)  
- [ ] GitHub README link to https://useopsforge.ai  
- [ ] Social handles if available (@useopsforge)

---

## vs opsforge.ai (taken)

| Domain | Status |
|--------|--------|
| opsforge.ai | Taken (GoDaddy parking) |
| **useopsforge.ai** | **Yours** — register now before someone else does |

---

*Md Mahdi Kaysar · OpsForge AI*
