---
title: ChatGPT
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (release notes updated 2026-12-08, https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
vendor: OpenAI
---
# ChatGPT
ChatGPT is OpenAI's hosted assistant for end users, on web, mobile and a desktop app, run entirely by OpenAI. It is not the GPT models ([GPT models](gpt-models.md), L9) nor the developer API ([OpenAI API](openai-api.md), L7), and not the coding agent [OpenAI Codex](openai-codex.md), although Codex is now a tab inside the ChatGPT desktop app. Help Center pages describe a fast-changing product (several names below changed in 2026); treat details as of 2026-12-08.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: [GPT models](gpt-models.md) via OpenAI's own serving
- Surface kinds: web chat, desktop app (macOS, Windows, Linux preview), mobile app, voice
- Models: fixed vendor (OpenAI models only in pages read)
- Agent loop: built in ("Work")
- Extensibility: plugins (bundle skills, connected apps, MCP connectors); custom GPTs being retired ([Custom GPTs and Gems](custom-gpts-and-gems.md))
- Alternatives (same layer): [Claude apps](claude-apps.md), [Gemini app](gemini-app.md), [Perplexity](perplexity.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Chat / Work / Codex | Desktop app combines Chat, Work (multi-step agent) and Codex; Work on web and mobile for eligible paid plans; desktop adds local files and desktop apps | VERIFIED | https://help.openai.com/en/articles/20001275 , 2026-12-08 |
| Agent mode | Help text: "ChatGPT agent mode is no longer available"; replaced by Work, which can use a cloud browser | VERIFIED | https://help.openai.com/en/articles/20001275 , 2026-12-08 |
| Plugins | Plugin Directory replaced the App Directory (July 9, 2026, release-note summary); plugins bundle skills, apps, templates; local MCP apps (desktop only) and workspace MCP connectors; schedulable | VERIFIED / SECONDARY for date | https://help.openai.com/en/articles/20001256-plugins-in-chatgpt , 2026-12-08 |
| Custom GPTs | Being retired in favour of plugins; new GPT creation ended Oct 26, 2026 for affected Enterprise workspaces | VERIFIED | https://help.openai.com/en/articles/20001256-plugins-in-chatgpt , 2026-12-08 |
| Voice | Live on GPT-Live-1.1; Advanced and Standard voice retire Dec 11, 2026; Live has no video/screen share | VERIFIED | https://help.openai.com/en/articles/20001274 , 2026-12-08 |
| Models | Picker: Instant, Medium, High, Extra High, Pro (paid); Work/Codex have their own picker; all named models are OpenAI's (GPT-6 family, GPT-5.6) | VERIFIED | https://help.openai.com/en/articles/20001354 , 2026-12-08 |
| Dots | Proactive assistant for Plus/Pro, rolled out Dec 2, 2026 | VERIFIED (release notes) | https://help.openai.com/en/articles/6825453-chatgpt-release-notes , 2026-12-08 |
| Atlas browser | Release-note summary says Atlas stops working Aug 9, 2026; treat as discontinued | SECONDARY (summary of notes) | https://help.openai.com/en/articles/6825453-chatgpt-release-notes , 2026-12-08 |

## Limits and gotchas
- chatgpt.com and openai.com/chatgpt could not be read (rate-limited safety check): UNVERIFIED for marketing pages.
- Release notes were truncated; items before about Sept 2026 are from a summary and less reliable.
- Features vary by plan and region; Work is paid-plan only.

## Run it locally?
No. Hosted by OpenAI; desktop and mobile apps are clients. Local-file access in the desktop app is only for Work/Codex tasks, the model still runs in the cloud.

## Pricing
Checked 2026-12-08 · pricing page: https://chatgpt.com/pricing (client-rendered: the fetched HTML holds placeholders such as `{prices.chatgpt.team.yearly.2026}` instead of dollar amounts, so numbers below come from the help-centre and Codex pages)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat, Free | chat access with lower limits | $0 | - | VERIFIED | developers.openai.com/codex/pricing ("$0 /month"), 2026-12-08 |
| Seat, Go | lightweight use | "$8 /month" | monthly | VERIFIED | developers.openai.com/codex/pricing, 2026-12-08 |
| Seat, Plus | broader model/tool access, priority access | "ChatGPT Plus ... for $20/month" | monthly | VERIFIED | https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus, 2026-12-08 |
| Seat, Pro 100 / 200 / 500 | Pro models, Codex, deep research, higher allowances | "Choose from three monthly Pro plans"; "a new $500/month plan"; "The monthly price remains $200."; "Pro 200 ($200/month) to Pro 100 ($100/month)" | monthly | VERIFIED | https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans, 2026-12-08 |
| Seat, Business | shared workspace | "$20 / user / month*"; "*2+ users, billed annually. $25 per user per month when billed monthly." (the chatgpt.com page also lists a "Premium" seat "per paid Premium seat per month" priced by a placeholder - UNVERIFIED amount) | min 2 users; annual discount = $5/user/month (CALCULATED: 25 - 20; 20%) | VERIFIED | developers.openai.com/codex/pricing, 2026-12-08 |
| Seat, Enterprise / Edu | org-wide | contact sales | - | VERIFIED | same |
| Weekly/5-hour allowance (Work, Codex) | agent and coding usage | allowance differs by Pro tier; numeric quotas not published ("do not represent published plan quotas") | weekly window + shorter window | VERIFIED (not published) | Pro help page, 2026-12-08 |
| Credits (Plus/Pro, Business, Enterprise/Edu) | extra Codex, Work, deep research, image, voice usage after the plan allowance | see credit tables on [OpenAI Codex](openai-codex.md) (e.g. GPT-6.2 Sol 50 / 2.5 / 250 credits per 1M input / cached / output tokens) | per token; credit price depends on plan | VERIFIED | developers.openai.com/codex/pricing |

**Modifiers:** speed modes use the allowance faster: "Fast mode uses your included allowance at 2.5 times the rate, and Ultrafast for GPT-6 Astra and GPT-6.1 Sol uses it at 8 times the rate"; purchased credits for Ultrafast on those models are "6x the Standard credit rate". Usage "depends on the model, the amount of context processed, reasoning, tool use, information retrieval, caching, and speed mode." (Pro help page). Annual billing for Business saves $5/user/month (see above). No batch or region rate found.
**Free tier and credits:** Free plan exists ("The free version of ChatGPT is available to everyone"); message limits not quoted - UNVERIFIED. Business/Enterprise credits "are valid for 12 months after purchase. Credits purchased in Japan after November 13, 2026 expire 180 days from purchase." Credits are "non-refundable unless required by law or your contract" (flexible-pricing help page, 2026-12-08). Business annual plans: "Annual plans receive a year's credits upfront" (chatgpt.com, placeholder amounts).
**Tier gates:** Business: SAML SSO, MFA, no training on business data by default (Codex pricing page). Enterprise: SCIM, EKM, RBAC, audit logs via Compliance API, data retention/residency, priority processing. Ultrafast: only Pro 200 (GPT-6.2 Sol in Codex) and Pro 500; "Buying credits does not unlock Ultrafast on Pro 100". Plus-level "Priority access during high-traffic periods".
**Limits that act like prices:** "Plus subscriptions may include usage limits such as message caps"; Pro has "weekly GPT-6 Pro message limits"; at a limit "it may be unavailable until its allowance resets" and "You cannot bypass a limit or increase it through a setting." Credits "do not provide additional usage for every ChatGPT model or feature". Workspace credit pool: "If no credits are available in the workspace pool, the feature is blocked"; the owner can set an overage limit ("A limit of 0 blocks new requests that use credits after the pool is empty").
**Idle / hidden costs:** purchased credits are paid up front and expire (12 months); "Any unlimited access included with Pro is subject to abuse guardrails"; API usage "is separate and billed independently" (see [OpenAI API](openai-api.md)). Enterprise seat additions are reconciled by quarterly true-up.
**Price history (last 12 months):** Pro tier changes: Pro 500 added, Pro 200 re-opened to new subscriptions, allowances doubled; a September 29 email's reduction "is canceled" (Pro help page, VERIFIED). Wayback comparison of chatgpt.com/pricing (clerk price-apps-h1): plan prices are template placeholders in snapshots; the only resolved text in the 2025-12-09 snapshot (http://web.archive.org/web/20251209175655/https://chatgpt.com/pricing) is Business "$20 per month per user for the annual plan and $24 per month per user for the monthly plan" (VERIFIED-ARCHIVE). Compared with today's $25 monthly from the Codex page this suggests a $24 -> $25 monthly Business change; date not bracketed (UNVERIFIED as a change).

**Scenarios (CALCULATED):** S1-S3: a chat app has no per-session meter; Codex/Work agent sessions draw on the plan allowance, then credits (S1 on Codex = ~5 credits, see [OpenAI Codex](openai-codex.md)); S3 needs API billing. S4: 10 Business seats = 10 x $20 = $200/month on annual billing ($2,400/year) or 10 x $25 = $250/month billed monthly; whether 2M in + 200k out per person fits the allowance is UNVERIFIED (numeric allowance not published).

## Sources
- https://chatgpt.com/pricing (2026-12-08)
- https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans (2026-12-08)
- https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus (2026-12-08)
- https://help.openai.com/en/articles/11487671-flexible-pricing-for-the-enterprise-edu-and-business-plans (2026-12-08)
- https://developers.openai.com/codex/pricing (2026-12-08)
- https://help.openai.com/en/articles/6825453-chatgpt-release-notes (2026-12-08)
- https://help.openai.com/en/articles/20001256-plugins-in-chatgpt (2026-12-08)
- https://help.openai.com/en/articles/20001275 (2026-12-08)
- https://help.openai.com/en/articles/20001274 (2026-12-08)
- https://help.openai.com/en/articles/20001354 (2026-12-08)
