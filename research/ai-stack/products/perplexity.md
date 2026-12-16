---
title: Perplexity
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (help center model table snapshot 2026-11-19, https://www.perplexity.ai/help-center/en/articles/10354919-what-advanced-ai-models-are-included-in-my-subscription)
vendor: Perplexity
---
# Perplexity
Perplexity is an answer engine and assistant run by Perplexity: web, desktop (Windows/Mac), mobile, and the Chromium-based Comet browser. It routes questions to models from several vendors. It is not those models (L9) and not its developer API (docs.perplexity.ai, L7 — mentioned only; the overview lists Search, Context, Agent, Decisions, Orchestrator, Embeddings and Monitor APIs).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: models from OpenAI, Google, Anthropic and others, plus Perplexity's own (not identified)
- Surface kinds: web chat, desktop app, mobile app, browser (Comet), voice
- Models: multi-vendor, user-selectable on paid plans
- Agent loop: built in (Computer, Deep Research, Tasks)
- Extensibility: connectors, remote MCP, plugins (connectors + skills)
- Alternatives (same layer): [ChatGPT](chatgpt.md), [Claude apps](claude-apps.md), [Gemini app](gemini-app.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surfaces | Web, Windows/Mac desktop (local files, floating task bar), iOS/Android, Comet, Enterprise | VERIFIED | https://www.perplexity.ai/help-center/en/articles/19800001-about-the-app , 2026-12-08 |
| Model choice | "Best" auto; Pro/Max pick manually. Table (2026-11-19): OpenAI GPT-6.2 Sol/Astra; Google Gemini 4 Neon/Carbon; Anthropic Claude Sonnet 5.5, Opus 5.5, Fable 5.2; Kimi K3, GLM 5.3, Grok 4.7, Nemotron 3.5 Super VL; top models Max-only | VERIFIED | https://www.perplexity.ai/help-center/en/articles/10354919-what-advanced-ai-models-are-included-in-my-subscription , 2026-12-08 |
| Model Council | Runs several models at once; Max/Enterprise Max, web only | VERIFIED | https://www.perplexity.ai/help-center/en/articles/13641704-what-is-model-council , 2026-12-08 |
| Comet | Chromium browser; Chrome Web Store extensions generally compatible; assistant panel acts on pages and @-mentioned tabs; voice, memory, mobile | VERIFIED | https://www.perplexity.ai/help-center/comet/en/articles/11734688-assistant-panel , 2026-12-08 |
| Computer (agent) | Autonomous agent with sub-agents, scheduled jobs, connectors; on web, desktop, iOS, Android; credit-based (Max 10,000/month) | VERIFIED | https://www.perplexity.ai/help-center/en/articles/13837784-what-is-computer , 2026-12-08 |
| MCP | Custom remote connectors; Mac app supports remote MCP only, no local command-based servers | VERIFIED | https://www.perplexity.ai/help-center/en/articles/11502712-local-and-remote-mcps-for-perplexity , 2026-12-08 |
| Plugins | Bundle connectors and skills; custom upload or GitHub import | VERIFIED | https://www.perplexity.ai/help-center/en/articles/2026100701-what-are-plugins , 2026-12-08 |
| Projects | Persistent shareable workspaces (no "Spaces"/"Labs" article found) | VERIFIED | https://www.perplexity.ai/help-center/en/articles/10352961-what-are-projects , 2026-12-08 |

## Limits and gotchas
- The model table is a snapshot; the in-app selector is the source of truth. Comet and Computer model lists were not found.
- Free users cannot choose advanced models; the strongest models and Model Council are Max-only.
- Mobile article details come from a model-extracted summary of a truncated index.

## Run it locally?
No for the service. The Mac desktop app has local file access, but inference is hosted.

## Pricing
Checked 2026-12-08 · pricing page: https://www.perplexity.ai/hub/pricing (https://www.perplexity.ai/pro redirects to a JS shell; plan details from https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you). API pricing is a separate product (not covered here; see [OpenAI API](openai-api.md) for how token APIs are documented).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat Free | "limited daily usage", basic models | "$0 /month"; Pro Searches "3/day", Research queries "1/month" | per user | VERIFIED | https://www.perplexity.ai/hub/pricing ; help article 11187416 (2026-12-08) |
| Seat Pro | advanced models, weekly Pro Search limits, monthly Research / Comet / file-and-app creation limits | "$17 /month when billed annually" (= $204/yr, CALCULATED 17x12); monthly-billing price not shown in the page text | per user | VERIFIED (annual rate) / UNVERIFIED (monthly) | https://www.perplexity.ai/hub/pricing (2026-12-08) |
| Seat Max | highest limits, Model Council, "10,000 monthly credits" for Computer, priority access | "$167 /month when billed annually" (= $2,004/yr, CALCULATED); "Annual billing for Max is only available on perplexity.ai"; monthly price not shown | per user | VERIFIED (annual rate) / UNVERIFIED (monthly) | same |
| Seat Education Pro | Pro for verified students/educators | "$10/mo with verification from SheerID" | per user | VERIFIED | help article 11187416 (2026-12-08) |
| Computer credits | autonomous Computer agent work ("Requires an active subscription and available credits") | Pro: "4,000 bonus credits"; Max: "35,000 bonus credits" plus "10,000 monthly credits"; $ value per credit not read | credits | VERIFIED (allowances) / UNVERIFIED (credit price) | https://www.perplexity.ai/hub/pricing (2026-12-08) |
| Seat Enterprise Pro | Pro features + admin, data never used for training | "starts at $40/month or $400/year per seat"; Pro Searches 400/week, Research 50/month, Comet queries 80/month, file/app creation 50/month, uploads 100/week | per seat | VERIFIED | help article 11187416 (2026-12-08) |
| Seat Enterprise Max | highest limits, Opus 5.5 / GPT-6.2 Astra, SCIM, audit logs, configurable retention | price not stated in the article (pricing hub "Enterprise" tab not readable from text) - contact sales / UNVERIFIED; Pro Searches 4000/week, Research 500/month, Comet 800/month, files/apps 500/month, uploads 1000/week; 15 videos/month | "No seat minimum" for security features once one Enterprise Max user exists | VERIFIED (limits) / UNVERIFIED (price) | help article 11187416 (2026-12-08) |
| API Platform | programmatic Sonar / Agent API usage | "Pay-as-you-go pricing: Buy credits or set up auto top-off"; "No complimentary API credits"; billed separately from subscriptions | credits | VERIFIED | same article (2026-12-08) |

**Modifiers:** Max-only Model Council (consults several models); Deep Research on Free capped 1/month; video generation Max 5x Pro (Pro none: "—"); Enterprise Max video "15 videos per month. Each video is 8 seconds". No batch/cache modifiers for the app.
**Free tier and credits:** Free: unlimited basic search, 3 Pro Searches/day, 1 Research query/month; Pro/Max "bonus credits" for Computer (expiry not stated). Education $10/mo.
**Tier gates:** Advanced model choice, image/video generation, Computer: Pro+. Model Council: Max/Enterprise Max. "Opt-out AI training available" on individual plans; "Data never used for model training" only on Enterprise plans. SCIM, Audit Logs, configurable Data Retention, Insights dashboard: Enterprise Max. Seat management: Enterprise only.
**Limits that act like prices:** weekly Pro Search and upload limits and monthly Research/Comet/file-creation limits ("average use" on Pro, "advanced use" on Max; exact numbers for individual plans not published, only Enterprise numbers); advanced models "subject to usage limits"; Computer needs available credits.
**Idle / hidden costs:** Computer agent consumes credits per task (rate per task not read); API is separate, so a subscription does not include API use.
**Price history (last 12 months):** /pro page: only one snapshot checked: https://web.archive.org/web/20251204070846/https://www.perplexity.ai/pro exists but the page is a JavaScript shell with no price text, so no comparison was possible. Pro list price of $20/month in 2025 is background knowledge, not verified. A later archive pass (VERIFIED-ARCHIVE): the enterprise pricing URL on 2026-01-06 (http://web.archive.org/web/20260106115250/https://www.perplexity.ai/enterprise/pricing) showed "$20 /month or $200/year", "$40 /month per seat or $400/year" and "$325 /month per seat or $3,250/year"; on 2026-10-23 (http://web.archive.org/web/20261023095713/https://www.perplexity.ai/enterprise/pricing) the extract shows "Pro ... $17 /month when billed annually" and "Max ... $167 /month when billed annually" and the per-seat enterprise figures are not in the extracted text (moved to a tab or removed - UNVERIFIED). The URL now redirects to https://www.perplexity.ai/hub/pricing?p=enterprise.

## Sources
- https://www.perplexity.ai/hub/pricing (2026-12-08)
- https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you (2026-12-08)
- https://www.perplexity.ai/help-center/en/articles/10354919-what-advanced-ai-models-are-included-in-my-subscription (2026-12-08)
- https://www.perplexity.ai/help-center/en/articles/13837784-what-is-computer (2026-12-08)
- https://www.perplexity.ai/help-center/comet/en/articles/11734688-assistant-panel (2026-12-08)
- https://www.perplexity.ai/help-center/en/articles/11502712-local-and-remote-mcps-for-perplexity (2026-12-08)
- https://docs.perplexity.ai/ (2026-12-08)
