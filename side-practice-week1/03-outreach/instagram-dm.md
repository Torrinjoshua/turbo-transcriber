# Instagram DM sequence (DRAFT, do not send)

**Goal of this channel:** get a "yes, send it" to a free 3-minute Loom teardown. Nothing else. No pitch, no price, no link in the first message.

**Who:** founders / marketing leads at UK/EU/US DTC brands doing roughly £30k–£300k/month on paid social with no in-house creative strategist. Never water filtration, bottles/hydration hardware, shower filters or at-home water testing.

**Rules for this channel**
- Message from Torrin's personal account, not a brand page.
- One specific detail per message, pulled from their feed or Meta Ad Library. If you can't find one, don't send.
- Lowercase is fine. Typos are fine. Paragraphs are not.
- Never paste the same `{{specific_detail}}` twice in a day. If it reads like a template, it is one.
- Stop after follow-up 3. Silence is an answer.

## Merge fields

| Field | What goes in it | Example (fictional) |
|---|---|---|
| `{{first_name}}` | Founder / marketer first name | sam |
| `{{brand}}` | Brand name | [[PLACEHOLDER: brand]] |
| `{{specific_detail}}` | One real, recent win of theirs — a launch, a stockist, a viral post, a long-running ad | "the retail launch post last week" |
| `{{ad_detail}}` | One thing you noticed in a live ad (from Ad Library) | "the founder-to-camera ad that's been live since spring" |
| `{{observation}}` | One honest, non-insulting pattern | "most of the live ads open on the product, not the problem" |

---

## Message 1 — permission DM (day 0)

> hey {{first_name}} — saw {{specific_detail}}. properly good. you're clearly doing something right with {{brand}}.
>
> i run creative strategy for a bear grylls co-owned DTC brand and i went down a rabbit hole on your ads. noticed {{ad_detail}}.
>
> would you want a free 3-min loom teardown of your live ads? a few angles i'd test next. no pitch.
>
> if it wastes your time, coffee's on me ☕

*(Word count: ~70. Keep it under 80.)*

---

## Follow-up 1 — day 2 (~48h later)

> no stress if you're slammed {{first_name}}. the one thing i keep coming back to: {{observation}}. that's usually where the cheapest next win is.
>
> want the 3-min loom? yes/no is fine

---

## Follow-up 2 — day 4 (~48h later) — VOICE NOTE

Record in the IG DM thread. Aim for 25–35 seconds. Talk, don't read. Walking around is fine. If you stumble, keep going.

| Time | Say | Note |
|---|---|---|
| 0:00–0:05 | "hey {{first_name}}, torrin here — figured a voice note's easier than another text." | Warm, low energy. Smile. |
| 0:05–0:15 | "i was looking at {{brand}} again — {{specific_detail}}, honestly well done. and the thing i noticed is {{observation}}." | Say the detail like you actually saw it. You did. |
| 0:15–0:25 | "i've got two or three angles i'd test off the back of that. happy to put them in a three-minute loom for you, free." | No price. No "services". |
| 0:25–0:32 | "just reply yes and i'll send it over. and if it's a waste of your time, coffee's on me. cheers." | Stop recording. Don't add a text under it. |

---

## Follow-up 3 — day 6 (~48h later) — the close-out

> last one from me {{first_name}} — don't want to clog your inbox.
>
> offer stands if you ever want fresh eyes on the ads. just send "loom" and i'll do it.
>
> keep doing what you're doing with {{brand}} 🤝

Then mark the lead "closed — no reply" in the tracker. Re-approach in 90 days only if they launch something new.

---

## A/B variants of the first touch

Test one variable at a time. Send each variant to at least 30 people before judging (see `kpi-tracker-README.md`). Log which variant in the tracker `notes` column (`IG-A`, `IG-B`, `IG-C`, `IG-control`).

### Variant A — shorter, question-led
*Tests: does cutting the credential and going straight to the question lift replies?*

> {{first_name}}! {{specific_detail}} — loved that.
>
> quick one: would a free 3-min loom with a few ad angles i'd test for {{brand}} be useful? no pitch.
>
> if it wastes your time, coffee's on me

### Variant B — lead with the observation
*Tests: does a specific ad observation up front feel more credible than praise up front?*

> hey {{first_name}} — been watching {{brand}}'s ads. {{ad_detail}} is the one i'd bet is carrying the account. and {{specific_detail}} was a great move.
>
> i do creative strategy for a bear grylls co-owned DTC brand. want a free 3-min loom on what i'd test next?
>
> if it's a waste of your time, coffee's on me

### Variant C — story / enemy angle
*Tests: does a point of view (the "too polished" enemy) pull more than a neutral offer?*

> {{first_name}} — {{specific_detail}}, nice one.
>
> half the DTC ads in my feed right now look like the same polished advert. yours are close to breaking out of that, and i think there's an easy angle sitting there.
>
> want a free 3-min loom on it? no pitch. coffee's on me if it wastes your time.

---

## When they say yes

> amazing — give me 48h. anything you'd specifically want me to look at? (a product, an audience, an ad you're unsure about)

Then record using `loom-audit-template.md`. Log `yes_to_video` and later `looms_sent` in `kpi-tracker.csv`.

## When they say no / not now

> all good, appreciate you replying. good luck with {{specific_detail}}.

Nothing else. Being gracious is the brand.
