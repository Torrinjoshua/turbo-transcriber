# Infrastructure setup — in this exact order

🔴 = **Day 1 non-negotiable** · Costs are approximate, in GBP, at Dec 2026 list prices. Check before buying. Nothing has been bought or signed up for.

**Total to launch: ~£60–£110 one-off + ~£90–£140/month.**

---

## 1. 🔴 Contract check (30 min, £0) — before anything public
Read your Water2 employment contract and handbook. Look for:
- **Outside work / moonlighting clause:** do you need written permission for other paid work? If so, get it in writing before launch.
- **Non-compete:** usually restricts working for *competitors*. Your lane already excludes water filtration, bottles, shower filters and water testing. Check whether the clause is wider (e.g. "any DTC brand" or "any consumer brand"). Note its duration and geography.
- **Non-solicitation:** don't approach Water2's clients, suppliers, creators or staff for the side practice.
- **Confidentiality:** no Water2 data, results, ad account screenshots, creator rates or internal processes beyond what's public. Describe *your* method in general terms only.
- **IP / inventions clause:** does Water2 claim IP you create outside work hours or with work equipment? Use your own laptop and accounts for Middleground.
- **Use of name/title:** can you say "Head of Creative at Water2" in marketing? The site and pitches assume yes. If not, switch to "Head of Creative at a Bear Grylls co-owned DTC brand".
- **Working time / conflicts declaration:** some contracts require you to declare outside interests.
👉 If anything's unclear, a one-off review by an employment solicitor costs roughly **£150–£300**. Worth it.

## 2. 🔴 Buy 2–3 secondary domains (10 min, ~£10–£12 each per year)
Never cold-email from your main domain. Examples (check availability):
- `trymiddleground.co.uk`, `middlegroundcreative.com`, `torrinstrategy.com`
- Main site: `middleground.studio` or your existing domain.
Registrar: Cloudflare Registrar (cost price) or Namecheap. Turn on WHOIS privacy.
Point each secondary domain at your main site (a 301 redirect) so the links look legitimate.

## 3. 🔴 Google Workspace inboxes (15 min, ~£6–£7 per user per month)
- 2 inboxes per secondary domain (e.g. `torrin@`, `t@`), so 4–6 inboxes at ~£28–£42/month.
- Same name, a real photo and the signature from `01-offer/elevator-pitches.md` (Option B).
- Alternative: Zoho Mail (~£1/user/month) is cheaper but worse for deliverability.

## 4. 🔴 SPF / DKIM / DMARC (20 min, £0)
For each sending domain, in your DNS:
- **SPF** (TXT on `@`): `v=spf1 include:_spf.google.com ~all`
- **DKIM:** Google Admin → Apps → Gmail → Authenticate email → generate a 2048-bit key → add the TXT record `google._domainkey` → click "Start authentication".
- **DMARC** (TXT on `_dmarc`): `v=DMARC1; p=none; rua=mailto:dmarc@yourmaindomain.com` (move to `p=quarantine` after 30 days).
- Custom tracking domain (CNAME) if your sending tool supports one.
- Check with mail-tester.com (aim for 9/10 or better) and MXToolbox.

## 5. 🔴 Instantly or Smartlead warm-up (15 min, ~£30–£75/month)
- **Instantly Growth** ~£30/month (unlimited inboxes and warm-up) or **Smartlead Basic** ~£30/month.
- Connect every inbox and switch on warm-up today.
- **Warm-up settings:** start at 5 emails/day, increase by 2 a day up to 30–40/day; reply rate 30–40%; warm-up running for a **minimum of 21 days, ideally 30**, before any cold sends.
- After warm-up: **≤30 cold emails per inbox per day**; keep warm-up running in the background forever.
- Plain text, no images, at most one link (or none) in the first email, and an opt-out line.
- **UK note:** cold B2B email to corporate addresses is allowed under PECR, but keep a legitimate-interest note, honour opt-outs immediately, and don't email sole traders' personal addresses without consent. (General guidance, not legal advice.)

## 6. Website live (10 min, £0–£15/month): see `05-website/deploy.md`
Netlify Drop is free. Connect your main domain.

## 7. 🔴 Calendly (10 min, £0–£10/month)
- Free plan is fine to start; Standard (~£10/month) for reminders and workflows.
- Event: **"20-min creative chat"**, 20 minutes, Google Meet, 2 qualifying questions (brand URL, monthly ad spend band).
- Second event: **"Proposal walkthrough"**, 30 minutes (link shared privately only).
- Reminders: **email 24h before + email/SMS 1h before** (Workflows, paid plan). Buffer: 15 minutes. Max 3 calls a day; evenings and lunchtimes only while employed.

## 8. CRM (20 min, £0)
Simple Google Sheet or Notion board with these columns:
`brand, contact, source (cold/partner/warm/content), channel, stage, last touch, next action, next action date, Loom link, proposal £, notes`
Stages: `Lead → Contacted → Replied → Yes to Loom → Loom sent → Call 1 → Proposal → Call 2 → Won / Lost / Nurture`
Import the leads CSVs from `02-leads/`. Track daily numbers in `03-outreach/kpi-tracker.csv`.

## 9. Loom (5 min, £0–£12/month)
Free plan = 5-minute videos (enough for 3-minute teardowns). Business ~£12/month removes the limits. Set up a branded thumbnail/intro if you like; keep the camera bubble on.

## 10. Nice to have (week 1–2)
- Stripe or bank details on the invoice template (Middleground)
- Frame.io (you already have it) for client concept reviews
- A Notion/Google Drive client folder template
- LinkedIn Sales Navigator free trial (~£80/month afterwards; only if LinkedIn becomes your best channel)

---

### Cost summary
| Item | One-off | Monthly |
|---|---|---|
| Solicitor contract check (optional) | £150–£300 | — |
| 3 domains | ~£35 | — |
| Google Workspace (4–6 inboxes) | — | £28–£42 |
| Instantly/Smartlead | — | £30–£75 |
| Calendly Standard | — | £0–£10 |
| Loom Business | — | £0–£12 |
| Netlify hosting | — | £0 |
| **Total (excluding solicitor)** | **~£35** | **~£60–£140** |
