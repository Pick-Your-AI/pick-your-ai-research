---
title: Grok app (xAI)
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: unknown (x.ai returned 403; docs.grok.com read 2026-12-08)
vendor: xAI
---
# Grok app (xAI)
Grok is xAI's hosted assistant, at grok.com, with a related agent product "Grok Bot". xAI runs it and it uses xAI's own Grok models. It is not the Grok models (L9) nor the xAI API (L7). This is a partial page: xAI's main site could not be read, so surfaces, plans and ownership are UNVERIFIED.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: xAI Grok models (grok-4.7 named as most capable on the docs)
- Surface kinds: web chat confirmed (sign-in page); Grok Bot works on desktop, mobile, Slack and X per docs; iOS/Android/voice app details unknown
- Models: fixed vendor (xAI)
- Alternatives (same layer): [ChatGPT](chatgpt.md), [Claude apps](claude-apps.md), [Gemini app](gemini-app.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Web app | grok.com sign-in shell only | VERIFIED (minimal) | https://grok.com/ , 2026-12-08 |
| Models | grok-4.7 (May 2026 cutoff), 4.6, 4.5, 4.3, 4.20 variants; grok-imagine image/video; grok-voice-3.0 | VERIFIED | https://docs.grok.com/developers/models , 2026-12-08 |
| Grok Bot | Agent product: desktop, mobile, Slack, X; voice call/note; routines, shared cloud computer | VERIFIED | https://docs.grok.com/grok-bot/overview , 2026-12-08 |
| Connectors / MCP | Google Drive, Calendar, Gmail, Granola, Slack, Notion; "any MCP or API" via custom tooling | VERIFIED | https://docs.grok.com/grok-bot/overview , 2026-12-08 |
| Web search tool | `web_search` with domain filters (API-side) | VERIFIED | https://docs.grok.com/developers/tools/web-search , 2026-12-08 |
| Plans (X Premium/SuperGrok), ownership | Not stated on pages read | UNVERIFIED | https://x.ai (403), 2026-12-08 |

## Limits and gotchas
- https://x.ai and https://x.ai/grok returned 403; docs.x.ai redirects to docs.grok.com.
- Whether Grok Bot is part of the Grok app or a separate product is unclear.

## Run it locally?
No. Hosted by xAI.

## Pricing
Checked 2026-12-08 · pricing page: https://grok.com/pricing ("The X Subscription": one subscription for Grok, Grok Build and X). Same plans and pool as [Cursor / Grok Build](cursor.md); API token prices are on the API page, not here.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Subscription seat Free | chat, limited agent requests | "$0 /month"; "Limited Chat requests", "Limited Grok Build agent requests" | per user | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Seat Plus | Grok Chat, Grok Build, Grok API access, shared AI usage pool | "$8 /month" | per user; monthly shown, annual UNVERIFIED | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Seat Premium | adds Grok Bot, latest models, image/video generation, cloud agents | "$30 /month"; "4x more usage compared to Plus" | per user | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Seat Super | higher limits, faster at peak | "$100 /month"; "15x more usage compared to Plus" | per user | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Seat Ultra | highest limits, "A team of experts for the hardest questions" | "$200 /month"; "50x more usage compared to Plus" | per user | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Weekly usage pool | tokens through included Grok models, shared across Grok chat, Grok Bot and Grok Build | absolute size not published; "refreshes weekly" | weekly reset | VERIFIED | https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08) |
| Enterprise | custom limits, SSO, SCIM, data residency, volume pricing | "Contact Sales" | n/a | VERIFIED | https://grok.com/pricing (2026-12-08) |

**Modifiers:** Fast mode on included Grok models costs 2x pool rate/price; long context >256k 2x (details on the Cursor page, from https://docs.grok.com/build/agents-window/models-and-pricing, 2026-12-08). Regional data residency +10%.
**Free tier and credits:** Free plan with limited chat and agent requests; no expiry stated.
**Tier gates:** Video generation, Cloud agents and code hosting from Premium; "Priority access at peak times" Super/Ultra; Teams SSO (SAML/OIDC), Enterprise SCIM and data residency; "Prices shown do not include applicable taxes".
**Limits that act like prices:** weekly pool per user ("Seats don't share weekly pools"); Plus fixed to first-party models; third-party models in Grok Build "are billed separately" from prepaid credit.
**Idle / hidden costs:** prepaid credit for third-party models; the older "SuperGrok / SuperGrok Heavy / X Premium" names were not found on the current page (UNVERIFIED mapping); "Grok Business" tier price not read (Business listed in footer only).
**Price history (last 12 months):** not determinable from Wayback for grok.com/pricing: the Wayback availability API returns only 2025-08-15 (http://web.archive.org/web/20250815194207/https://grok.com/pricing, 15 weeks before the window; the text read is a JavaScript data blob with no plan prices) for the 2025-12 and 2026-03 requests, and only 2026-11-30 (http://web.archive.org/web/20261130184452/https://grok.com/pricing, 8 days old, lists Free $0 / Plus $8 / Premium $30 / Super $100 / Ultra $200 per month, so it is not history) for the 2026-06 and 2026-09 requests. https://x.ai/grok snapshots of 2025-12-08, 2026-03-10 and 2026-06-09 (e.g. http://web.archive.org/web/20251208221602/https://x.ai/grok) contain no plan prices. Related: cursor.com/pricing Dec-2025 snapshot differs (see Cursor page).

## Sources
- https://grok.com/pricing (2026-12-08)
- http://web.archive.org/web/20250815194207/https://grok.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20261130184452/https://grok.com/pricing (Wayback, accessed 2026-12-08)
- https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08)
- https://docs.grok.com/developers/models (2026-12-08)
- https://docs.grok.com/grok-bot/overview (2026-12-08)
- https://docs.grok.com/developers/tools/web-search (2026-12-08)
- https://grok.com/ (2026-12-08)
