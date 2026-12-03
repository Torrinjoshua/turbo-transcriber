# partners.csv: potential partners and referrers (DRAFT)

**Count:** 100 rows, deduped by name and website. About 70 are UK-based. The rest are US agencies, 2 EU agencies and 3 media-buyer communities.

## What's in it
These are agencies and networks that could white-label Torrin's Creative Strategy Sprint or refer clients to it:
- UK Meta/paid-social and performance agencies (mostly 2–49 staff)
- UK UGC and creator agencies
- UK Shopify build and CRO agencies (referrers, not white-label)
- US Meta/Shopify ad agencies
- 2 EU agencies
- Media-buyer communities

Columns: `name,type,website,linkedin,size_estimate,why_fit,public_contact_url,fit_score_1to5`

- **fit_score:** 5 means a small, media-buying-led ecom/DTC shop with no creative strategy offer (best white-label prospect). 3 means an adjacent agency or a likely referrer. 2 means a larger agency, or one that already has creative strategy (overflow or referral only).
- Score counts: 5 → 5, 4 → 17, 3 → 55, 2 → 23.

## How it was sourced (3 Dec 2026)
- Firecrawl web search and scrapes of:
  - Clutch UK directories (Facebook Advertising pages 1–2, PPC for E-commerce)
  - UK agency roundups (MHI Media, Rozee Digital on LinkedIn, Creative Milkshake)
  - UGC agency roundups
  - Searches for Shopify agencies and US/EU DTC Meta agencies
- Every website or contact URL is one that appeared in those results. Nothing was guessed.
- If no website was seen, the field is blank and `public_contact_url` points to the agency's Clutch profile.
- Only one LinkedIn page was seen (BARK), so the other `linkedin` cells are blank.
- No personal emails.
- Sizes come from Clutch where it gives them. Otherwise they say "unknown".
- No agency on the list specialises in water filtration or hydration. Note that BARK lists Chilly's, a bottle brand, as a client.

## Caveats
- Agency positioning comes from directory and listicle copy, which is often self-written. Check each agency's own services page before reaching out.
- Clutch-derived rows (directory-only firms) are generalist and weaker. The best leads are the 4s and 5s.
- `why_fit` saying "no creative strategy listed" means none was seen in the source. It does not mean the agency has none.

## How to use
1. Filter fit_score ≥ 4. Start with the UK 5s: Store Surge, ECLETE, Rozee Digital and Blue Ring. Up Collective (EU) is the fifth.
2. Check each agency's site and LinkedIn by hand and find the founder.
3. Use the partner pitch: white-label the 14-day sprint for their clients, or a referral fee. Ask permission before pitching (see `_brief/BRIEF.md`).
4. For Shopify/CRO agencies (referrers), pitch a two-way referral: they get ad creative strategy for clients after launch, and Torrin sends store and CRO work back to them.
5. Draft only. Do not contact anyone from this file without Torrin's sign-off.
