# How to finish the cold list to 500 (VA brief)

`cold-dtc-brands.csv` is the verified list so far (see the count in `00-START-HERE.md`). Use this method to add rows until you reach 500. Budget: ~3–4 minutes per row, so roughly 12–15 hours of VA time for 250 rows.

## Who qualifies
- A DTC brand selling online in the UK, EU or US, roughly **£30k–£300k/month** in revenue. Proxies: 5k–150k Instagram followers, 3+ active ads in the Meta Ad Library, a Shopify store, 2–40 staff on LinkedIn.
- **No** in-house "creative strategist" or "head of creative" on LinkedIn.
- **Never include:** water filtration, filter jugs/taps, water bottles/smart bottles/hydration hardware, shower filters/heads, at-home water testing. Also skip Nozono and Michael Pepper.

## Step by step (per brand)
1. **Find candidates** (search in batches of 20):
   - Meta Ad Library (facebook.com/ads/library) → Country: UK → Ad category: All → search category words ("collagen", "dog treats", "linen bedding", "gym shorts") → open advertisers with 3+ active ads.
   - Google: `"founder" "launched" site:retailgazette.co.uk OR site:thegrocer.co.uk OR site:drapersonline.com 2026`
   - Directories: "UK Shopify brands" lists, Dragons' Den alumni lists, Startups 100, Amazon Launchpad.
2. **Verify ads:** in the Ad Library note the number of active ads and one hook or format (e.g. "UGC 'I tried this for 30 days' video, running since Oct 2026"). Put it in `evidence_running_meta_ads`.
3. **Find a real opener:** a launch, a new product, press coverage, an award or a standout ad. Paste the source URL in `notes`. **If there's nothing verifiable, leave it blank.**
4. **Contact:** the founder or marketing lead's name only from public sources (About page, press interview, LinkedIn public profile). `public_contact_or_profile_url` = the contact page or public LinkedIn URL. **No guessed or personal emails.**
5. **Score fit 1–5:** 5 = in band, ads live, founder-led, no creative strategist; 3 = unclear revenue; 1 = too big or too small.
6. Check for duplicates before adding (search the sheet for the brand name and domain).

## Columns
`brand, website, instagram, linkedin_company, est_category, country, evidence_running_meta_ads, specific_detail_for_opener, founder_or_marketing_lead_name, lead_role, public_contact_or_profile_url, fit_score_1to5, notes`

## Quality bar
Spot-check 1 row in 10. Any made-up detail means the whole batch gets re-checked.
