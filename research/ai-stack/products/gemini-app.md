---
title: Gemini app
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (release notes through 2026-11-19, https://gemini.google/release-notes/)
vendor: Google
---
# Gemini app
The Gemini app is Google's consumer assistant: gemini.google.com plus Android and iOS apps, Mac and Windows apps, and Gemini in Chrome. Google runs it and it uses Google's Gemini models. It is not the Gemini models ([Gemini models](gemini-models.md), L9), not the developer API ([Gemini API](gemini-api.md), L7), and not the business offering [Gemini Enterprise](gemini-enterprise.md).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: [Gemini models](gemini-models.md) (Google-operated)
- Surface kinds: web chat, mobile app, desktop app (Mac, Windows), browser integration (Chrome), voice (Gemini Live), messaging (Google Messages/iMessage), OS-level assistant on Android
- Models: fixed vendor (Google)
- Agent loop: built in ("Tasks", formerly Spark; Ultra "Gemini Agent")
- Extensibility: Connected Apps (custom via MCP servers), skills replacing Gems ([Custom GPTs and Gems](custom-gpts-and-gems.md))
- Alternatives (same layer): [Claude apps](claude-apps.md), [ChatGPT](chatgpt.md), [Perplexity](perplexity.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surfaces | Web, Android, iOS; Mac app (2026.04.15), Windows (2026.09.10), Gemini in Chrome (2026.01.28); texting via Google Messages/iMessage (2026.11.17) | VERIFIED | https://gemini.google/release-notes/ , 2026-12-08 |
| Gems to skills | Personal accounts: Gems read-only Nov 17, 2026, removed Dec 17, 2026; Workspace March 2027, education June 2027; skills invoked with "/" | VERIFIED | https://support.google.com/gemini/answer/18560919 , 2026-12-08 |
| Agents | "Agent mode" wording not found. Gemini Agent (Ultra, US, 2025.11.18), Spark renamed Tasks; 15 concurrent tasks; not in EEA, UK, Switzerland, Nigeria; free in some countries since 2026.11.17; Computer use on Mac 2026.11.19 | VERIFIED | https://support.google.com/gemini/answer/17094507 ; release notes, 2026-12-08 |
| Apps / extensions | Connected Apps under Customize > Connectors; "more than 40 apps or services" (2026.10.13); custom apps via MCP servers | VERIFIED (MCP article not read) | https://support.google.com/gemini/answer/13695044 , 2026-12-08 |
| Gemini Live | Voice on Android and iOS, not web; Gems not usable in Live; Connected Apps integrating into chat (2026.05.19) | VERIFIED | https://support.google.com/gemini/answer/15274899 , 2026-12-08 |
| Assistant relation | As primary Android assistant Gemini does "some of the same tasks" as Google Assistant; Smart Displays still use Assistant; some features unsupported (podcasts, news, Interpreter) | VERIFIED | https://support.google.com/gemini/answer/14579631 , 2026-12-08 |

## Limits and gotchas
- gemini.google.com itself failed to fetch (header overflow): UNVERIFIED for the live page.
- Gem retirement dates differ per account type; check before relying on Gems.
- Tasks and agent features are region- and plan-limited; the last ~26k characters of the release notes (older entries) were not read.

## Run it locally?
No. Hosted by Google. Gemma open models are separate L9 artifacts, not this app.

## Pricing
Checked 2026-12-08 · pricing page: https://gemini.google/subscriptions/ (US prices; "available in more than 150 countries", other regions not checked)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Free plan | basic Gemini access | "$0 per month with a Google Account" | 15 GB cloud storage | VERIFIED | https://gemini.google/subscriptions/, 2026-12-08 |
| Google AI Plus seat | "More access to Gemini", Gemini 4 Hydrogen | "$4.99 per month" | monthly; 400 GB storage | VERIFIED | https://gemini.google/subscriptions/, 2026-12-08 |
| Google AI Pro seat | "Expanded access to Gemini", Gemini 4 Neon, Gemini in Docs/Sheets/Drive/Slides | "$19.99 per month" | monthly; 5 TB storage; family plan members on Pro get benefits "at no extra cost" | VERIFIED | https://gemini.google/subscriptions/, 2026-12-08 |
| Google AI Ultra 5x seat | "5x higher usage limits in Gemini than Pro plan" | "$99.99 per month" | monthly; 20 TB storage | VERIFIED | https://gemini.google/subscriptions/, 2026-12-08 |
| Google AI Ultra 20x seat | "20x higher usage limits in Gemini than Pro plan" | "$199.99 per month" | monthly; 30 TB storage | VERIFIED | https://gemini.google/subscriptions/, 2026-12-08 |
| Usage limit (compute-based) | the allowance: "compute-based usage limits factor in the complexity of your prompt, the features you use, and the length of your chat" | included | "Your limit refreshes every 5 hours until you reach your weekly limit" | VERIFIED | https://gemini.google/subscriptions/ (footnote 1), 2026-12-08 |
| AI credits | extra usage past the limit | "You can extend your limits by purchasing AI credits." Credit price not stated on the page | not found | VERIFIED (existence) / UNVERIFIED (price) | https://gemini.google/subscriptions/, 2026-12-08 |
| Compute units (Colab, bundled) | accelerator time | Plus 50/mo, Pro 200/mo, Ultra 1,000/mo and 2,000/mo (columns Plus, Pro, Ultra 5x, Ultra 20x) | monthly | VERIFIED | https://gemini.google/subscriptions/, 2026-12-08 |

**Modifiers:** none found for batch/cache/region (US prices only read). Higher plans get newer/larger models (Plus Gemini 4 Hydrogen, Pro Gemini 4 Neon, Ultra Gemini 4 Carbon "for coding & complex work").
**Free tier and credits:** Free $0. Pro/Ultra include "Google Cloud credits": "$10 monthly credits", "$40 monthly credits", "$100 monthly credits" (column mapping to plans not confirmed by the extracted text: UNVERIFIED). Trial terms: not read.
**Tier gates:** Gemini in Gmail and Docs/Sheets/Slides is Pro and up on this page; "Expanded rate limits in Google Antigravity" on Pro, higher on Ultra; YouTube Premium Lite on Pro, YouTube Premium family on Ultra ("in over 100 countries"); ages 18+ for Google AI plans. For organisations see [Gemini Enterprise](gemini-enterprise.md) ("Starting at $30 USD per seat per month"; Gemini with Google Workspace "Starting at $14").
**Limits that act like prices:** 5-hour refresh plus weekly limit, compute-based (no message count); "Rate limits may apply". At the limit: wait or buy AI credits.
**Idle / hidden costs:** "Cancel anytime. No refunds for partial billing periods, except as required by applicable law." Storage bundled (Google One) rather than metered.
**Price history (last 12 months):** Wayback snapshot 2025-12-11 vs today (VERIFIED-ARCHIVE, http://web.archive.org/web/20251211011132/https://gemini.google/subscriptions/): Pro $19.99/month unchanged; Ultra was "$249.99 / month" and is now split into Ultra 5x $99.99 and Ultra 20x $199.99; AI Plus ($4.99) is not on the Dec 2025 lines read; Pro then listed "1,000 monthly AI credits", Ultra "25,000 monthly AI credits" (credit lines no longer on the current page text). Intermediate snapshots (VERIFIED-ARCHIVE, US pricing): 2026-03-08 | Google AI Plus listed at "$7.99 / month, $3.99 / month for 2 months"; AI Ultra still "$249.99 / month, $124.99 / month for 3 months" | http://web.archive.org/web/20260308232602/https://gemini.google/subscriptions/ ; 2026-06-08 | AI Plus "$4.99 / month" ("2x higher usage access than Free") (-$3.00 vs 2026-03-08, change between those dates); Ultra "Starting at: $99.99 / month" with "5x higher usage limits" (was $249.99 on 2026-03-08, change between 2026-03-08 and 2026-06-08) | http://web.archive.org/web/20260608204106/https://gemini.google/subscriptions/ ; 2026-09-09 | capture is the Canadian page (AI Plus CA$6.99, Ultra from CA$139.99), so no US-dollar comparison is possible | http://web.archive.org/web/20260909004750/https://gemini.google/subscriptions/ . AI Plus not listed on 2025-12-11 (Ultra 2025-12-11: "$249.99 / month, $124.99 / month for 3 months").

Scenarios (CALCULATED): S1 = included in plan allowance (compute-based; no published session size). S2, S3 = n/a (consumer app; needs API billing, see [Gemini API](gemini-api.md)). S4 (seats only, Google AI Pro, no team plan): 10 x $19.99 = $199.90/month; annual price not offered on the page read. Business teams would use Workspace/Gemini Enterprise instead (S4 there: 10 x $14 = $140/month from "Starting at"). Whether 2M in + 200k out per person fits: UNVERIFIED.

## Sources
- https://gemini.google/subscriptions/ (accessed 2026-12-08)
- http://web.archive.org/web/20251211011132/https://gemini.google/subscriptions/ (Wayback, accessed 2026-12-08)
- https://gemini.google/release-notes/ (2026-12-08)
- https://support.google.com/gemini/answer/18560919 (2026-12-08)
- https://support.google.com/gemini/answer/17094507 (2026-12-08)
- https://support.google.com/gemini/answer/13695044 (2026-12-08)
- https://support.google.com/gemini/answer/14579631 (2026-12-08)
- https://support.google.com/gemini/answer/15274899 (2026-12-08)
