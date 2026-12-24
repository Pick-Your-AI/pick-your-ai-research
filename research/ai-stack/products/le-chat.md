---
title: Le Chat (now Mistral Vibe)
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA, renamed Vibe 2026-08-12 (https://help.mistral.ai/en/articles/682992-le-chat-is-now-vibe)
vendor: Mistral AI
---
# Le Chat (now Mistral Vibe)
Le Chat was Mistral AI's hosted assistant. Per Mistral's help center, "Le Chat is now Vibe" (article dated August 12, 2026), same URL (chat.mistral.ai) and login. The slug stays `le-chat`. Mistral runs it. It is not the Mistral models ([Mistral models](mistral-models.md), L9) nor the developer API ([Mistral API](mistral-api.md), L7).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: Mistral models (docs say "same Mistral models"; no Mistral-only statement found, so model choice is partly unknown)
- Surface kinds: web chat, mobile apps, macOS desktop app (Windows/Linux "coming soon"), terminal CLI, IDE extension (VS Code), Slack bot, voice input
- Agent loop: built in (Vibe Work, Vibe Code)
- Extensibility: connectors, MCP, Skills (replaced Agents in unified Work)
- Alternatives (same layer): [ChatGPT](chatgpt.md), [Claude apps](claude-apps.md), [Perplexity](perplexity.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Rename and modes | Vibe Work (old Le Chat productivity), Vibe Code, Vibe Chat; Chat and Work merged Sept 22 with fast/think toggle | VERIFIED | https://help.mistral.ai/en/articles/682992-le-chat-is-now-vibe ; https://docs.mistral.ai/vibe/overview , 2026-12-08 |
| Surfaces | Web; iOS/Android (store listings still say Le Chat); macOS; Vibe Code as CLI, VS Code extension, web, Slack | VERIFIED | https://mistral.ai/products/vibe , 2026-12-08 |
| Skills | "If you relied on Agents, use Skills instead", invoked with @ | VERIFIED | https://docs.mistral.ai/vibe/overview , 2026-12-08 |
| Connectors / MCP | Claims 100+ tools via connectors and full MCP compatibility | MARKETING (MCP page not read) | https://mistral.ai/products/vibe , 2026-12-08 |
| Voice | Voice input powered by Voxtral | MARKETING | https://mistral.ai/products/vibe , 2026-12-08 |
| Plans | Free; Pro $14.99/mo (label "Pro / Education", ambiguous); Team $24.99/user/mo; Enterprise contact sales | MARKETING | https://mistral.ai/products/vibe , 2026-12-08 |

## Limits and gotchas
- Libraries, memory, offline-model docs not read: unknown.
- Agents and long-horizon tasks require a paid plan per the product page.
- Product page and docs wording overlap ("agents" vs "Skills").

## Run it locally?
The app is hosted. Vibe CLI docs list an "offline models" page (not read), so local use of the CLI may be possible: UNVERIFIED.

## Pricing
Checked 2026-12-08 · pricing page: https://mistral.ai/pricing (page title "Mistral Pricing | Vibe Plans, API Rates and Enterprise"; USD shown; currency selector offers EUR and country VAT views). API token prices are a separate product: [Mistral API](mistral-api.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat Free | limited messages, web searches, coding sessions, basic image generation | "Free"; "Limited messages and web searches. Limited coding sessions." | per user | VERIFIED | https://mistral.ai/pricing (2026-12-08) |
| Seat Pro | more messages, web searches, image generations, all-day coding in CLI/IDE/web | "$14.99 /mo" "Excluding taxes"; "Subject to fair usage limits" | per user; annual price not shown | VERIFIED | https://mistral.ai/pricing (2026-12-08) |
| Seat Pro (Education) | same | "$5.99 / month (normally $14.99)" for verified students; "Valid for a maximum of 12 months" | verified students, new users only | VERIFIED | https://mistral.ai/pricing (2026-12-08) |
| Seat Team | collaborative workspace, higher limits | "$24.99 /user/mo" "Excluding taxes"; the page also shows "$50 /mo" next to "Users" (meaning of the $50 not explained: possibly a 2-user minimum, UNVERIFIED) | per user | VERIFIED (price) / UNVERIFIED ($50) | https://mistral.ai/pricing (2026-12-08) |
| Seat Enterprise | custom models, agents, audit logs, SAML SSO, white label, private/on-prem deployment | "Contact Sales" | n/a | VERIFIED (says contact sales) | https://mistral.ai/pricing (2026-12-08) |
| Allowances per plan (messages, web searches, images, flash answers) | chat functions | relative only: messages "Up to 6x free", web searches "Up to 5x free", image generation "Up to 40x free" (Pro); "Flash answers: 200 / day on Team vs. 150 / day on Pro"; absolute Free caps not published | daily/fair-use | VERIFIED | https://mistral.ai/pricing (2026-12-08) |
| PAYG credits ("Extend usage with PAYG credits") | usage past plan limit | "paying only for what you use beyond it at API rate" - rate per token not on this page | per API usage | VERIFIED | https://mistral.ai/pricing (2026-12-08) |

**Modifiers:** No batch/priority modifiers for the app. For the API behind it: "Batch processing ... reduces the price by 50%, and cached input tokens reduce input cost by up to 90%"; example "Mistral Large costs $0.5 /M tokens in and $1.5 /M tokens out" (same page; belongs to the API product).
**Free tier and credits:** Free plan includes Studio access, 100+ connectors, basic image generation; no expiry stated. Student price valid 12 months.
**Tier gates:** Team: 30GB storage per user, domain verification, data export, unlimited task scheduling (Free up to 5); Enterprise: audit logs, SAML SSO, white label, custom deployments, Admin API; "Model training" opt-out available on Free/Pro/Team ("Opt-out" row) - for Enterprise the row reads "Opt-out"; Remote coding agents and observability rows are plan-gated (exact tier not captured from the text).
**Limits that act like prices:** fair-usage limits per plan (Pro "Up to 6x free" messages); past the limit buy PAYG credits at API rate; project folders 2 on Free vs 100 on paid tiers; library storage up to 15GB (Pro) / 30GB per user (Team).
**Idle / hidden costs:** none found for the app; coding on remote agents may consume usage (not quantified on this page).
**Price history (last 12 months):** 2025-12-09 snapshot (https://web.archive.org/web/20251209011005/https://mistral.ai/pricing, VERIFIED-ARCHIVE): "Pro $14.99, Team $24.99, Enterprise Custom" - prices unchanged; branding changed from Le Chat to Vibe (2026-08-12) and Education tier added.

## Sources
- https://mistral.ai/pricing (2026-12-08)
- https://web.archive.org/web/20251209011005/https://mistral.ai/pricing (snapshot 2025-12-09)
- https://help.mistral.ai/en/articles/682992-le-chat-is-now-vibe (2026-12-08)
- https://mistral.ai/products/vibe (2026-12-08)
- https://docs.mistral.ai/vibe/overview (2026-12-08)
