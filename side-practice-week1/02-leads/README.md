# 02-leads

| File | What | Count |
|---|---|---|
| `cold-dtc-brands.csv` | Cold DTC brands, deduped, competitor-free, sorted by fit score (then rows with a verified opener first) | **310 of 500 target** |
| `partners.csv` | Agencies, media buyers and UGC collectives for white-label/referral (see `partners-README.md`) | **100 of 100** |
| `warm-list-template.csv` | 15 categories to mine from your own network, targets adding up to 250 (empty; you fill it in) | framework |
| `warm-list-how-to.md` | A 30-minute process to fill the warm list from phone, LinkedIn and email | — |
| `how-to-finish.md` | The exact method for a VA to take the cold list to 500 | — |
| `_parts/` | Raw per-category files from the research agents (kept for audit; use the merged file) | — |

## Cold list: read this before using it
- **Fit scores:** 5 = 30 · 4 = 106 · 3 = 108 · 2 = 62 · 1 = 4. **Start with the 136 rows scored 4–5.**
- **Countries:** 151 UK, 114 US, the rest EU.
- **Openers:** 242 rows have a `specific_detail_for_opener` with its source URL in `notes`. 68 are blank (no verifiable detail was found, so none was invented).
- **Meta ads:** only 85 rows have directly confirmed ad evidence. The rest say `Unverified — check:` with a prefilled Ad Library link. **Click it before you message anyone.** If a brand has no active ads, drop it.
- **Revenue band** is an estimate from public signals. Several rows are flagged in `notes` as probably above £300k/month; those are scored lower.
- **Contacts:** only names and profile URLs from public sources. No emails were collected or guessed. Use the brand's public contact page or find work emails through a compliant tool yourself.
- **Apparel is thin:** that agent hit a usage limit and stopped early, so apparel and accessories are under-represented. Prioritise that category when finishing the list.
- The top 5 Loom example brands (UpCircle Beauty, Ancient + Brave, Rapanui, Homethings, Pooch & Mutt) are in the list with notes "TOP 5 — Loom example written". Ancient + Brave and Pooch & Mutt are probably above the lane; see `DECISIONS.md`.
- `merge_leads.py` (in `_brief/`) rebuilds the merged file from `_parts/` if you add rows.
