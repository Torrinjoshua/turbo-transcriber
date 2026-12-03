# Deploy the landing page in about 5 minutes

DRAFT guide. Nothing here has been signed up for or bought. Prices are approximate GBP as of late 2026; check before paying.

The site is one file: `index.html` (everything inline, fonts load from Google Fonts with system fallbacks). No build step.

---

## 0. Before you publish (2 min): replace placeholders

Search `index.html` for these and replace every one:

| Find | Replace with |
|---|---|
| `[[CALENDLY_LINK]]` | your Calendly event URL, e.g. `https://calendly.com/yourname/20min` (appears 4 times) |
| `[[WEBSITE_URL]]` | your final domain, e.g. `https://middleground.studio` (canonical + og:url) |
| `[[EMAIL]]` | your contact email (footer, twice) |
| `[[SOURCE: ranking name + year]]` | the real ranking name and year behind "top 5 fastest-growing brands in Europe". If you can't source it, delete the claim |
| `[[PLACEHOLDER: ...]]` | real content, or delete the element. Never fill testimonials or results with anything invented |

Then:
- Delete the line `<meta name="robots" content="noindex">` (it's there so a half-finished page doesn't get indexed).
- Pick your headline from the 3 variants in the comment at the top of the file.
- Quick check in VS Code: Find `[[` should return 0 results.

---

## 1. Netlify Drop (recommended, free, ~1 min)

1. Put `index.html` in a folder on its own (e.g. `middleground-site/`). Don't include the `screenshots/` folder or the `.md` files.
2. Go to **app.netlify.com/drop**.
3. Drag the folder onto the page. You get a live URL like `random-name-123.netlify.app` straight away.
4. Create a free account when prompted so the site doesn't expire, then **Site configuration → Change site name** to something like `middleground-torrin`.
5. To update later: **Deploys** tab → drag the folder in again.

Cost: free (Starter plan is plenty for a landing page).

## 2. Alternatives

**Vercel (free)**
1. vercel.com → sign up → **Add New → Project**.
2. Easiest without Git: install the CLI (`npm i -g vercel`), `cd` into the folder, run `vercel`, accept the defaults. Run `vercel --prod` for the live version.
3. Cost: free on the Hobby plan (note: Hobby is for non-commercial use; a paid Pro seat is about £16/month if you want to stay strictly within terms).

**Carrd (about £15–£20/year for Pro)**
- Good if you'd rather edit visually than touch HTML. You'd rebuild the page in Carrd's editor (it can't import this file as-is; Pro Plus lets you paste custom HTML embeds).
- Pro Standard is roughly £15/year and includes custom domains and forms.

---

## 3. Connect your domain (~2 min + DNS wait)

Buy a domain from Namecheap, Cloudflare Registrar or Porkbun: a `.com` or `.co.uk` is roughly **£8–£15/year**. (`.studio` and similar run £20–£35/year.)

**Netlify**
1. Site → **Domain management → Add a domain** → type your domain → Verify.
2. At your registrar's DNS settings add:

| Type | Host / Name | Value |
|---|---|---|
| A | `@` | `75.2.60.5` |
| CNAME | `www` | `your-site-name.netlify.app` |

(Or switch nameservers to Netlify DNS, which Netlify will show you; either works.)
3. HTTPS is issued automatically (Let's Encrypt) once DNS resolves, usually 5–60 minutes, occasionally up to 24h.

**Vercel**
1. Project → **Settings → Domains → Add**.
2. DNS records:

| Type | Host / Name | Value |
|---|---|---|
| A | `@` | `76.76.21.21` |
| CNAME | `www` | `cname.vercel-dns.com` |

**Carrd**: Site settings → Domain → follow the A record values Carrd shows you (they change occasionally, so copy from the dashboard).

Always double-check the exact values in the host's dashboard; they can change.

---

## 4. Calendly with 24h + 1h reminders (~3 min)

1. calendly.com → sign up (Free plan works for one event type).
2. **Create → One-on-One** → name it "20-minute chat", duration 20 min, location Google Meet or Zoom.
3. Availability: set realistic hours around the day job (e.g. two evening slots + lunchtimes). Add a buffer of 10 minutes and a minimum notice of 12–24 hours.
4. Booking questions (keep it to 3): Brand website · Roughly how much do you spend on Meta a month? · What's the biggest creative headache right now?
5. Reminders: **Event type → Notifications and cancellation policy → Email reminders → add 24 hours and 1 hour before**.
   - Note: email reminders and workflows sit on paid plans. Standard is about **£8–£10/month** (billed annually) and covers reminders, plus SMS reminders if you want them. On Free you only get the booking confirmation.
6. Copy the event link (**Share → Copy link**) and paste it in place of `[[CALENDLY_LINK]]`.
7. Optional: in the event's **Confirmation page**, link to a short note: "Here's what I'll look at before our call". Keeps no-shows down.

---

## 5. Costs summary (approx. GBP)

| Item | Cost |
|---|---|
| Netlify hosting | £0 |
| Domain (.com / .co.uk) | £8–£15/year |
| Calendly Standard (for reminders) | ~£8–£10/month, or £0 without reminders |
| Carrd Pro (only if you go that route) | ~£15–£20/year |
| Vercel Pro (only if needed) | ~£16/month |
| **Recommended setup total** | **~£10–£15 to start, then ~£8–£10/month** |

---

## 6. Final 60-second check after going live
- Open on your phone: no sideways scrolling, buttons tappable.
- Click every "Book" button and confirm it opens your Calendly event.
- Find `[[` in the page source: zero results.
- Paste the URL into a WhatsApp chat to check the link preview title reads correctly.
- Book a test slot yourself, confirm the 24h and 1h reminders arrive, then cancel it.
