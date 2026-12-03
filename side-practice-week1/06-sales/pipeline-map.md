# Pipeline Map

DRAFT. How a lead becomes a client becomes a retainer. Owner: **T** = Torrin, **C** = Client, **P** = Partner/referrer. Tools are suggestions; swap for what you use. Everything is tracked in one place: the pipeline tracker (Google Sheet or Notion board), one row per lead.

Lane: UK/EU/US DTC brands spending roughly £30k–£300k/month on paid social, no in-house creative strategist. Exclude Water2 competitors (water filtration, bottles/hydration hardware, shower filters, at-home water testing).

---

## Stages

| # | Stage | What happens | Owner | Tool | Exit when |
|---|---|---|---|---|---|
| 1 | **Lead source** | Find brands that fit: Meta Ad Library, LinkedIn, Instagram, partner referrals (media buyers, agencies, ex-Middleground contacts), people engaging with content/Substack | T (P for referrals) | Meta Ad Library, LinkedIn, Instagram, pipeline tracker | Lead logged with spend estimate + one specific win of theirs |
| 2 | **Outreach** | Permission-first message: open with their win, ask if they want a free 3-min Loom teardown. Loom only for those who say yes. "If it wastes your time, coffee's on me." | T | IG DMs, LinkedIn DMs, cold email (domain warmed ~30 days first), Loom | They say yes and watch the Loom, or reply to book |
| 3 | **Discovery call** (call 1) | 30 min, permission-led, qualify spend + creative gaps, book call 2 before hanging up | T | `[[CALENDLY_LINK]]`, Google Meet / Zoom, discovery-call-script.md | Call 2 booked, or disqualified |
| 4 | **Proposal + close** (call 2) | Walk proposal live, 3 options, handle objections, ask for the decision | T | proposal-template.md, proposal-call-script.md, credibility one-pager, case-studies.md | "Go" — or follow-up date agreed |
| 5 | **Contract + payment** | Send contract and £1,000 upfront invoice from Middleground | T (sends), C (signs/pays) | `[[E-SIGN TOOL]]`, `[[INVOICING TOOL]]`, contract-outline.md | Signed + paid |
| 6 | **Delivery** | 14-day Sprint: intake → kickoff → audit → strategy → concepts → handover | T (C provides access + intake) | onboarding-sop.md, intake form (Google Forms/Tally), Google Drive, Loom, Meta Ads Manager (read) | Delivered + final invoice sent |
| 7 | **After delivery** | Check-ins, retainer pitch, testimonial request, referral ask, guarantee check, case study permission | T | Email, Loom, Meta Ads Manager (read), testimonial-requests.md | Retainer signed, or alumni (nurture list) |

## Tracker columns

`Brand · Contact · Source · Est. monthly spend · Their specific win · Stage · Last touch · Next action · Next action date · Notes`

## Weekly rhythm (around the day job)
- `[[PLACEHOLDER: e.g. 2 evenings]]`: find and log leads, send outreach.
- `[[PLACEHOLDER: e.g. 1 evening]]`: record Looms for yeses.
- Calls: `[[PLACEHOLDER: set call windows]]`.
- Sunday: update tracker, plan next actions.

## Diagram

```mermaid
flowchart LR
    A[Lead source<br/>Ad Library, LinkedIn, IG,<br/>partners, content] --> B[Outreach<br/>Permission-first DM or email]
    B -->|Says yes| C[Free 3-min Loom teardown]
    B -->|No reply| B2[Follow up once, then park]
    C --> D[Discovery call<br/>Call 1, 30 min]
    D -->|Not a fit| X[Disqualify politely<br/>Nurture list]
    D -->|Fit| E[Proposal call<br/>Call 2, 3 options]
    E -->|Thinking| E2[Follow up on agreed date]
    E2 --> E
    E -->|Go| F[Contract + £1,000 upfront<br/>via Middleground]
    F --> G[14-day Sprint delivery]
    G --> H[After delivery<br/>Check-ins, guarantee window]
    H --> I[Retainer<br/>£1,500–£3,000/month]
    H --> J[Testimonial + referral ask]
    J -->|Referral| A
    H --> K[Alumni / nurture]
```
