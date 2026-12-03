# KPI tracker: how to use it

File: `kpi-tracker.csv`. 35 rows, one per day, 5 weeks from Monday 7 December 2026 to Sunday 10 January 2027. Open it in Google Sheets or Excel; the rate columns are live formulas and stay blank until there's data.

## Columns

| Column | What to log |
|---|---|
| `date`, `week` | Pre-filled |
| `channel` | Pre-filled as `all`. If you want per-channel numbers, duplicate the row and change to `ig`, `li`, `email`, `partner`, `warm` (copy the formulas down) |
| `sent` | New first-touch messages sent that day (not follow-ups) |
| `seen_or_opened` | DMs marked "seen" / emails opened, where you can tell. Rough is fine |
| `replies` | Any human reply, positive or negative |
| `yes_to_video` | Said yes to the free Loom |
| `looms_sent` | Teardowns actually recorded and sent |
| `calls_booked` | Discovery calls booked |
| `proposals` | Proposals sent |
| `closes` | Signed and deposit paid |
| `revenue_gbp` | Cash received that day, in £ |
| `reply_rate` | `replies ÷ sent` (formula) |
| `yes_rate` | `yes_to_video ÷ replies` (formula) |
| `call_rate` | `calls_booked ÷ looms_sent` (formula) |
| `close_rate` | `closes ÷ calls_booked` (formula) |
| `notes` | A/B variant codes (`IG-A`, `LI-B`, `EM-C`, `PT-A`, `WN-B`), lessons, anything odd |

Daily rates on small numbers will swing wildly. Read the weekly totals instead: add a `SUM` row under each week, or use a pivot table by `week`.

## Daily activity targets

| Channel | Daily target | Notes |
|---|---|---|
| Instagram DMs | **15** | First touches only. Follow-ups are on top |
| LinkedIn | **15** | Connection requests + permission DMs to new accepts |
| Cold email | **30** — *after warm-up* | Domain needs ~30 days of warm-up first. Start at 5–10/day once warm, build to 30. Warm-up start date: [[PLACEHOLDER: domain warm-up start date]]. If warm-up starts in week 1, cold email realistically only begins around week 5 |
| Partner messages | **5** | Agencies and media buyers. Quality over volume |
| Warm network | No daily target | Send all of them in week 1, then follow up on intros |

**Full daily volume once email is live: about 65 first touches.** Before then, about 35. Time-box it: [[PLACEHOLDER: hours per day available around the day job]].

## Benchmark rate targets

**These are rough industry guides gathered from general cold-outreach advice, not promises and not Torrin's own data.** Use them to spot a broken step, not to forecast revenue. Replace them with real numbers after week 3.

| Step | Rough guide | If you're well below it, check… |
|---|---|---|
| IG DM reply rate | ~10–20% | The `{{specific_detail}}` isn't specific enough; account looks new/empty |
| LinkedIn connection accept rate | ~25–40% | Headline and profile photo; connection note too salesy |
| LinkedIn DM reply rate (after accept) | ~10–20% | Message too long; generic opener |
| Cold email reply rate | ~1–5% | Deliverability first (spam folder?), then first line, then subject |
| Partner reply rate | ~10–25% | Wrong partner type, or the offer isn't clear enough |
| Yes-to-video rate (of replies) | ~30–50% | Ask feels like a pitch; not enough credibility up front |
| Call rate (calls booked ÷ Looms sent) | ~20–40% | Loom too long or too generic; soft offer missing |
| Close rate (closes ÷ calls) | ~20–30% | Offer, price, proof pack, or call structure (see `06-sales/`) |

## Weekly review (Sunday, 20 minutes)

1. Total each column for the week.
2. Compare each rate to the guide above. Find the **one** weakest step.
3. Change one thing for next week at that step (a new A/B variant, a better first line, a shorter Loom).
4. Write the change in `notes` on Monday's row.

## Honesty rule

Log what actually happened. No rounding up, no counting a "maybe" as a yes. These numbers may later inform proof or case studies, so they have to be real.
