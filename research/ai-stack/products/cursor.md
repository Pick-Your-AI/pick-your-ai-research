---
title: Grok Build (formerly Cursor)
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (renamed "Grok Build" on 2026-11-30; source https://grok.com/news/cursor-is-now-grok-build, accessed 2026-12-08)
vendor: anysphere
---
# Cursor

Cursor is an AI coding IDE with a built-in agent, made by Anysphere, Inc. and used by developers who want an agent inside their editor. **Name and owner changed in 2026:** Cursor announced on 2026-08-14 that SpaceX had completed its acquisition of it (deal started in April 2026), and on 2026-11-30 the Cursor desktop app was renamed "Grok Build", with the old cursor.com/docs and /pricing URLs now redirecting to docs.grok.com and grok.com. The slug stays `cursor`. It is not an inference engine and not a model vendor only: it is an app that calls hosted models (its own and third-party). It does not run models locally.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: hosted model APIs (own models plus OpenAI, Anthropic, Gemini); not a local engine
- Deploys to: desktop app, terminal (TUI/CLI), web, Slack/GitHub/Linear/Jira triggers
- Speaks: [MCP](mcp.md), [ACP](agent-client-protocol.md) (CLI), [AGENTS.md](agents-md.md), [Agent Skills](agent-skills.md) (both VERIFIED on the customize page)
- Alternatives (same layer): [Windsurf](windsurf.md), [GitHub Copilot](github-copilot.md), [Cline](cline.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Ownership | Acquired by SpaceX, completed Aug 2026; footer still "Anysphere, Inc." | VERIFIED | https://cursor.com/blog/joining-spacex (2026-12-08) |
| Rename | "Cursor is now Grok Build" 2026-11-30; core IDE experience stated unchanged | VERIFIED | https://grok.com/news/cursor-is-now-grok-build (2026-12-08) |
| Surfaces | IDE, Agents Window, terminal `grok` TUI with headless runs, web (cloud agents/Projects) | VERIFIED | https://docs.grok.com/build (2026-12-08) |
| Model choice | Own models (Composer 2.5, Grok 4.5-4.7) plus Claude, Gemini, GPT; third-party at API list price on Premium+ | VERIFIED | https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08) |
| Agent loop | Built-in agents; cloud agents run on Premium and above; fleets in parallel | VERIFIED | https://docs.grok.com/build/agents-window/models-and-pricing ; https://cursor.com (2026-12-08) |
| MCP / plugins | Add plugins, skills, MCP servers, rules in one place; `/import-claude` imports Claude Code MCP servers and hooks | VERIFIED | https://docs.grok.com/build ; grok.com news post (2026-12-08) |
| BYO key | Teams/Enterprise mention BYOK usage; individual-plan availability unconfirmed | UNVERIFIED | https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08) |
| Pricing | Free, Plus, Premium (4x Plus), Super (15x), Ultra (50x), Teams, Enterprise | VERIFIED | same pricing page (2026-12-08) |

## Limits and gotchas
- Docs moved: old cursor.com/docs links 308-redirect to docs.grok.com. The current customize page still documents `.mdc` rule files in `.cursor/rules` (project, user, team rules), AGENTS.md, SKILL.md skills, subagents and hooks (VERIFIED, https://docs.grok.com/build/agents-window/customize-cursor, 2026-12-08).
- Whether the IDE is still a VS Code fork is not stated; the post only says the Agents Window is "no longer built on top of the IDE's VS Code internals" (VERIFIED quote, inference only).
- Plus tier is limited to the vendor's own models.
- Ownership change may alter data-handling terms; unread.

## Run it locally?
The app installs locally, but the models are hosted; there is no offline mode documented. BYO local endpoints were not verified.

## Pricing
Checked 2026-12-08 · pricing page: https://grok.com/pricing (https://cursor.com/pricing redirects there; details at https://docs.grok.com/build/agents-window/models-and-pricing)

Cursor/Grok Build is now sold as part of "The X Subscription": "one subscription for Grok, Grok Build, and X". The Grok app page [Grok app (xAI)](grok.md) shares these plans.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat, Plus plan | one person's access to agent with first-party models only | $8/month (monthly shown; annual price not shown) | per user; "Plus isn't available for teams" | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Seat, Premium | agent + Cloud Agents, Automations, Bugbot, third-party models | $30/month; "4x more usage compared to Plus" | per user | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Seat, Super | same as Premium, higher pool | $100/month; "15x more usage compared to Plus" | per user | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Seat, Ultra | same, highest pool | $200/month; "50x more usage compared to Plus" | per user | VERIFIED | https://grok.com/pricing (2026-12-08) |
| Weekly usage pool (first-party models: Grok 4.7/4.6/4.5, Composer 2.5) | tokens through included models, shared across editor agent, TUI, Cloud Agents, Grok Bot, Grok apps | pool size per tier is a multiple of Plus (absolute size not published); "Different models draw from the pool at different rates" | "It refreshes weekly" | VERIFIED | https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08) |
| Team seat Premium / Super / Ultra | seat on a Teams plan | $30 / $100 / $200 per user per month, "the same prices and weekly usage as the matching individual plans"; Super pool "3.75x Premium", Ultra "12.5x Premium"; Free seat $0 | per active paid seat, pro-rated on add; no minimum seats stated | VERIFIED | https://docs.grok.com/build/agents-window/account/teams/pricing (2026-12-08) |
| Third-party model tokens (Claude, Gemini, GPT, Muse) | input / cache-write / cache-read / output tokens beyond the pool | "API list price", e.g. Claude Sonnet 5.5 $2 in / $10 out / $0.10 cache read per 1M; Claude Opus 5.5 $4 / $20 / $0.20; GPT-6.2 Sol $2 / $10 / $0.10 | per million tokens; paid from prepaid credit from the first request | VERIFIED | https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08) |
| Grok Build Token Rate (Teams/Enterprise) | tokens on eligible third-party requests, incl. BYOK | "$0.25 per million tokens" on input, output and cached tokens | per million tokens; exempt if cache-read price is strictly below $0.10/M in every tier, and for first-party models | VERIFIED | https://docs.grok.com/build/agents-window/account/teams/pricing (2026-12-08) |
| First-party tokens beyond weekly pool | Composer 2.5 / Grok 4.x extra usage | Composer 2.5 $0.5 in / $0.2 cache read / $2.5 out; Grok 4.7 $2 / $0.5 / $6 per 1M; (Fast) variants 2x | per million tokens | VERIFIED | https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08) |
| Enterprise | pooled committed usage | "Custom" - contact sales | contract term | VERIFIED (says contact sales) | https://docs.grok.com/build/agents-window/enterprise/pooled-usage (2026-12-08) |

**Modifiers:** Fast mode on Grok 4.7 "available at 2x pricing"; long context (>256k input) "billed at 2x standard rates, up to 500k", fast + long context 3x; Claude Haiku 5.5 requests above 100k input tokens bill at 5x; regional data residency "10% uplift"; Claude Sonnet 5.5 US-only endpoints $2.20 in / $11 out; GPT-6.x cache writes 1.25x input, >272k input 2x input and 1.5x output; Anthropic Fable 5.2 needs data-retention approval. Cache read on Claude Opus 5.5 $0.20/M, Sonnet 5.5 $0.10/M.
**Free tier and credits:** Free plan "Limited" usage, no third-party models; no expiry stated. Prepaid credit is bought by one-time top-up or Auto Top-up (no credit expiry read).
**Tier gates:** Plus: no Auto, Cloud Agents, Automations, Bugbot, Origin, third-party models, or "your own API keys" (Plus fixed to Fast off, medium effort, Grok 4.7 at 256k). Premium adds Cloud Agents, Automations, Origin hosting, Bugbot, third-party models. Super adds priority access at peak. Teams add SAML/OIDC SSO, privacy-mode enforcement, admin API, usage analytics. Enterprise adds "pooled usage, invoicing, SCIM, or advanced security controls".
**Limits that act like prices:** weekly pool per seat ("Seats don't share weekly pools with each other"); after the pool, usage bills from prepaid balance and "stops when the prepaid balance is empty or the team's monthly additional usage limit is reached"; per-member monthly limits. Legacy plans (Pro/Pro+/Ultra, Teams Standard $40 and Premium $120 per user) keep "two monthly usage pools and on-demand usage" and Max Mode for premium models.
**Idle / hidden costs:** third-party tokens are billed from the first request on top of the seat price (seat does not include them); Token Rate surcharge applies to BYOK on Teams; Bugbot (code review) legacy pricing page exists, current add-on price UNVERIFIED; Cloud Agents VM charge: not separately read.
**Price history (last 12 months):** 2025-12-09 snapshot (https://web.archive.org/web/20251209063751/https://cursor.com/pricing, VERIFIED-ARCHIVE): Hobby free, Pro $20/mo, Pro+ $60/mo ("3x usage"), Ultra $200/mo ("20x usage"), Teams $40/user/mo, Bugbot Pro $40/user/mo. Now: replaced by Plus $8 / Premium $30 / Super $100 / Ultra $200 (weekly pool, 50x Plus) and Teams seats $30/$100/$200; rename to Grok Build 2026-11-30. Intermediate snapshots (clerk price-apps-h2, VERIFIED-ARCHIVE): 2026-03-08 (http://web.archive.org/web/20260308143002/https://cursor.com/pricing) same as Dec 2025; 2026-06-09 (http://web.archive.org/web/20260609063812/https://cursor.com/pricing) and 2026-09-08 (http://web.archive.org/web/20260908193842/https://cursor.com/pricing) show "Individual $20 / mo." and "Teams $40 / user / mo." (Pro+ and Ultra not in the extracted text - removed or layout change, UNVERIFIED). The Plus/Premium/Super ladder therefore appeared after 2026-09-08. cursor.com/pricing now returns HTTP 308 to https://grok.com/pricing.

## Sources
- https://grok.com/pricing (2026-12-08)
- https://docs.grok.com/build/agents-window/account/teams/pricing (2026-12-08)
- https://docs.grok.com/build/agents-window/enterprise/pooled-usage (2026-12-08)
- https://web.archive.org/web/20251209063751/https://cursor.com/pricing (snapshot 2025-12-09)
- https://grok.com/news/cursor-is-now-grok-build (accessed 2026-12-08)
- https://cursor.com/blog/joining-spacex (2026-12-08)
- https://docs.grok.com/build (2026-12-08)
- https://docs.grok.com/build/agents-window/models-and-pricing (2026-12-08)
- https://cursor.com/changelog (2026-12-08)
