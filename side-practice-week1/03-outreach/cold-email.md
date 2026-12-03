# Cold email sequence (DRAFT, do not send)

**Do not send any of this until the sending domain has had ~30 days of warm-up.** Use a separate domain from the main Middleground one (e.g. a lookalike) so the primary domain's reputation is protected. Start at 5–10/day once warm, build to 30/day.

**Format rules**
- Plain text only. No images, no tracking pixels if you can avoid them, no HTML signature.
- Under 90 words per email body (excluding signature and opt-out line).
- No links in email 1. One link max in later emails (`[[CALENDLY_LINK]]`).
- Same permission-first ask as DMs: the CTA is "want the Loom?", not "book a call".
- Every email carries the opt-out line. Honour opt-outs the same day.
- UK recipients: B2B cold email to corporate addresses is allowed under PECR, but sole traders/partnerships count as individuals. Keep a clear opt-out and a legitimate-interest note in your records. [[PLACEHOLDER: confirm current PECR/GDPR position before first send]]
- Exclude water filtration, bottles/hydration hardware, shower filters, at-home water testing.

## Merge fields

`{{first_name}}`, `{{brand}}`, `{{first_line}}` (see formula below), `{{specific_detail}}`, `{{ad_detail}}`, `{{observation}}`, `{{product}}`.

## Signature (use on every email)

```
Torrin
Creative strategy, Middleground
[[WEBSITE_URL]]
```

## Opt-out line (use on every email)

```
P.S. Not for you? Reply "no" and I won't email again.
```

---

## The personalised first-line formula

**[Specific thing they did] + [when/where] + [why it's clever, in your words]**

Rules: one sentence, under 25 words, something only they could receive, never about their revenue or their "brand journey". If it could be sent to another brand by swapping the name, rewrite it.

### 5 worked examples (fictional placeholder brands — replace with real research)

1. **Hearthstone Candle Co. (fictional)**
   "Saw Hearthstone's 'smells like your nan's house' ad still running since the summer. Anything that survives that long is doing real work."
2. **Fieldnote Coffee (fictional)**
   "Your subscription page leading with 'skip any month, no guilt' is one of the few I've seen that answers the real objection first."
3. **Loam & Leaf Plant Care (fictional)**
   "The customer-filmed repotting video you put behind spend last month looks deliberately unpolished. Brave call, and the right one."
4. **Kinfolk Sleepwear (fictional)**
   "Congrats on the [[PLACEHOLDER: real stockist name]] launch. Getting a three-person team onto those shelves is no small thing."
5. **Gritline Protein (fictional)**
   "Noticed you've moved from gym shots to kitchen-table shots in your ads. That shift from 'athlete' to 'normal person' is usually where it opens up."

---

## The 4-step sequence

### Email 1 — Day 0

**Subject:** see subject line bank below

```
Hi {{first_name}},

{{first_line}}

I run creative strategy for a Bear Grylls co-owned DTC brand, so I spend a lot of time in the Ad Library. I had a look at {{brand}}'s live ads and noticed {{ad_detail}}.

Would a free 3-minute Loom teardown be useful? What's working, one pattern, three angles I'd test next. No pitch.

If it wastes your time, coffee's on me.

Torrin
```
*(~75 words)*

### Email 2 — Day 3 (reply in same thread)

```
Hi {{first_name}},

One thing I keep seeing in accounts like {{brand}}'s: {{observation}}.

It's rarely a budget problem. It's usually a story problem: the ads explain the product before anyone cares about it.

Happy to show you what I mean on your ads in 3 minutes. Want the Loom?

Torrin
```
*(~55 words)*

### Email 3 — Day 7 (reply in same thread)

```
Hi {{first_name}},

Quick context on how I think, in case it's useful.

Most brands hit a wall after they start making more ads: fatigue sets in, there's no testing system, and editors are guessing. I work on the bit before production, the angles and hooks, so the next batch has something new to say.

If that's relevant for {{brand}}, the free Loom's still on offer. Just reply "yes".

Torrin
```
*(~75 words)*

### Email 4 — Day 14 (new thread, breakup)

**Subject:** closing the loop

```
Hi {{first_name}},

I'll stop here so I'm not cluttering your inbox.

If fresh angles for {{brand}}'s ads ever become a priority, reply "loom" any time and I'll record one. Or grab 20 minutes here: [[CALENDLY_LINK]]

Good luck with {{specific_detail}}.

Torrin
```
*(~50 words)*

---

## 10 subject lines

Lowercase, short, no clickbait. They should look like a colleague wrote them.

1. `{{brand}}'s ads`
2. `quick idea for {{brand}}`
3. `{{specific_detail}}`
4. `3-min loom?`
5. `noticed this in your ads`
6. `{{first_name}} — ad angle`
7. `free teardown?`
8. `the {{product}} ad`
9. `question about {{brand}}`
10. `coffee's on me`

---

## 3 A/B variants of Email 1

Log the variant in tracker `notes` (`EM-A`, `EM-B`, `EM-C`, `EM-control`). At least ~50 sends per variant before judging reply rate.

### Variant A — ultra-short
*Tests: does length matter more than credentials?*

```
Hi {{first_name}},

{{first_line}}

Would a free 3-minute Loom on {{brand}}'s live Meta ads be useful? Three angles I'd test next, no pitch.

If it wastes your time, coffee's on me.

Torrin
```
*(~40 words)*

### Variant B — the second-order problem up front
*Tests: does naming the post-volume problem resonate with brands already producing a lot of creative?*

```
Hi {{first_name}},

{{first_line}}

Most brands at {{brand}}'s stage don't need more ads. They need direction for the ones they're already making, before fatigue does the deciding.

I run creative strategy for a Bear Grylls co-owned DTC brand. Want a free 3-minute Loom on where I'd point yours next?

Coffee's on me if it wastes your time.

Torrin
```
*(~65 words)*

### Variant C — story-led
*Tests: does a point of view (anti-polish) outperform a neutral offer?*

```
Hi {{first_name}},

{{first_line}}

I've been making deliberately rough ads lately: no logo, no button, tabloid energy. Polished DTC ads have started to blur into one long advert, and the scrappy ones get noticed.

{{ad_detail}} tells me {{brand}} could go further that way. Want a free 3-minute Loom on how?

Coffee's on me if it wastes your time.

Torrin
```
*(~70 words)*

---

## Reply handling

- **Yes:** "Great, I'll send it within 48 hours. Anything specific you want me to look at?" → record with `loom-audit-template.md`.
- **Not now:** "No problem. Mind if I check back in [[PLACEHOLDER: month]]?" → log date in tracker notes.
- **No / unsubscribe:** remove from all lists that day. No reply needed beyond "Understood, sorry for the bother."
- **Wrong person:** "Thanks. Who'd be best to speak to about ad creative?"
