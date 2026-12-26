---
title: OpenAI Codex (CLI, IDE extension, cloud agent, app)
layer: L1
also_layers: []
role: app
operated_by: hybrid
license: open-source (Apache-2.0) for the Codex CLI repo; the cloud agent and desktop app are proprietary services (app licence unknown)
maturity: GA (docs describe current GPT-6.x models and a 2026-12-02 model-picker change; accessed 2026-12-08, https://learn.chatgpt.com/docs/models.md)
vendor: OpenAI
---
# OpenAI Codex (CLI, IDE extension, cloud agent, app)
Codex is OpenAI's coding-agent product family: the open-source Codex CLI (runs locally), an IDE extension, a desktop app, and Codex Cloud (the "Codex Web" agent at chatgpt.com/codex, which runs tasks in OpenAI-managed environments). OpenAI operates the cloud part; the CLI runs on your machine and calls a model. It is NOT the 2021 "Codex" model (a GPT-3 descendant, since retired) and NOT the [OpenAI Agents SDK](openai-agents-sdk.md) (L3). The docs have moved: the Codex pages now live at learn.chatgpt.com, and Codex is presented alongside "ChatGPT Work".

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md). Surface kinds: CLI, IDE pane (VS Code, Cursor, Windsurf), desktop app, web, mobile, Slack.
- Runs on: local machine (CLI/IDE/app) or OpenAI cloud environments; calls [OpenAI API](openai-api.md) / ChatGPT plan models ([GPT models](gpt-models.md)), or a custom provider.
- Speaks: [MCP](mcp.md); reads [AGENTS.md](agents-md.md); supports [skills](agent-skills.md).
- Alternatives (same layer): [Claude Code](claude-code.md), [Gemini CLI](gemini-cli.md), [opencode](opencode.md), [Aider](aider.md), [Cline](cline.md), [Devin](devin.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surfaces | CLI ("runs locally"), IDE extension (VS Code, Cursor, Windsurf), desktop app (`codex app`), Codex Cloud/web, mobile, Slack delegation | VERIFIED | https://raw.githubusercontent.com/openai/codex/main/README.md ; https://learn.chatgpt.com/docs/cloud.md (2026-12-08) |
| Cloud vs local | Cloud tasks get their own workspace/environment, keep running while your computer sleeps, can check out GitHub/GitLab repos; CLI can start and list cloud tasks | VERIFIED | https://learn.chatgpt.com/docs/cloud.md (2026-12-08) |
| Models | Recommended: GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna; older models (GPT-5.x, gpt-5.3-codex-spark) retired from ChatGPT sign-in; selected with `-m` or `model` in config.toml | VERIFIED | https://learn.chatgpt.com/docs/models.md (2026-12-08) |
| Other providers | `config.toml` `[model_providers.<id>]` for custom endpoints; built-in IDs `openai`, `ollama`, `lmstudio`, `amazon-bedrock`, `gcp`; endpoint must support the Responses API (Chat Completions-only `wire_api = "chat"` not supported in current releases) | VERIFIED | https://learn.chatgpt.com/docs/config-file/config-advanced.md ; models.md (2026-12-08) |
| Local models | `--oss` runs against Ollama or LM Studio (`--local-provider`, `oss_provider`) | VERIFIED | https://learn.chatgpt.com/docs/config-file/config-advanced.md (2026-12-08) |
| AGENTS.md | "Custom instructions with AGENTS.md" page | VERIFIED (index entry; page not read) | https://learn.chatgpt.com/llms.txt (2026-12-08) |
| MCP, skills, hooks, subagents | MCP page, skills & plugins, hooks, subagents (Ultra mode uses subagents) all documented | VERIFIED (index plus models page) | https://learn.chatgpt.com/llms.txt ; models.md (2026-12-08) |
| Auth | "Sign in with ChatGPT" (Plus, Pro, Business, Edu, Enterprise) or API key | VERIFIED | https://raw.githubusercontent.com/openai/codex/main/README.md (2026-12-08) |

## Limits and gotchas
- License applies to the repo: "licensed under the Apache-2.0 License" (VERIFIED, README, 2026-12-08; GitHub reports apache-2.0 for LICENSE). Cloud agent and ChatGPT-hosted features are services, not open source.
- Model availability depends on sign-in method: ChatGPT sign-in retired GPT-5.4/5.5 on set dates, but API-key sessions kept them.
- Custom providers need a Responses-API-compatible endpoint; plain Chat Completions servers do not work.
- Custom providers do not carry over to Work Cloud via managed configuration.
- Naming churn: the docs call the wider product "ChatGPT Work and Codex"; models are named Astra/Sol/Terra/Luna.

## Run it locally?
Partly yes. The CLI runs locally and, with `--oss`, can use a local model served by Ollama or LM Studio (see [Ollama](ollama.md)), so a fully offline setup looks possible. Whether quality is adequate with small local models is unknown. The cloud agent and ChatGPT sign-in need OpenAI's service.

## Pricing
Checked 2026-12-08 · pricing page: https://developers.openai.com/codex/pricing
The CLI is open-source (Apache-2.0, per the repo); the cloud agent and ChatGPT sign-in are billed through ChatGPT plans or an API key.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat on a ChatGPT plan (Go) | access to Codex, lightweight tasks | "$8 /month"; "GPT-6 Luna at Standard speed in the desktop app, subject to rollout" | monthly | VERIFIED | developers.openai.com/codex/pricing, 2026-12-08 |
| Seat (Free) | access to Codex | "$0 /month"; "GPT-6 Luna at Standard speed in the desktop app, subject to rollout" | monthly | VERIFIED | same |
| Seat (Plus) | Codex on web, CLI, IDE, iOS + cloud integrations | "$20 /month"; "GPT-6.1 Sol and GPT-6 Luna" | monthly | VERIFIED | same |
| Seat (Pro) | higher Codex allowance, Ultrafast on eligible tiers | "Plans at $100, $200, or $500 USD per month" (card says "From $100") | monthly; allowances per tier are on a separate help page | VERIFIED (prices) / UNVERIFIED (allowances) | same |
| Seat (Business) | Codex in a shared workspace | "$20 / user / month*"; "*2+ users, billed annually. $25 per user per month when billed monthly." | min 2 users; annual vs monthly | VERIFIED | same |
| Seat (Enterprise & Edu) | org-wide Codex | contact sales | - | VERIFIED (it says "Contact sales") | same |
| Credits per 1M tokens (credit-based plans, after included limits) | model tokens consumed by tasks | GPT-6.2 Sol: 50 input / 2.5 cached input / 250 output credits. GPT-6.2 Astra: 200 / 10 / 1,000. GPT-6 Luna: 2.5 / 0.25 / 12.5. GPT-6.1 Terra: 25 / 1.25 / 125 (full table on page) | per token; "no separate cache-write charge" | VERIFIED | same, "Token rates" |
| USD usage-based billing (Enterprise agreements) | same tokens | "GPT-6.2 Astra at Standard speed costs $8 per million input tokens, $0.40 per million cached input tokens, and $40 per million output tokens. GPT-6.2 Sol costs $2, $0.10, and $10" | per 1M tokens | VERIFIED | same |
| Voice in Desktop | live voice conversation | "$0.05 per minute"; "1.25 credits per minute" on credit-based workspaces | per minute; the task model is billed separately | VERIFIED | same, FAQ |
| API key mode | tokens | "Pay for Codex usage based on API pricing" | per token, see [OpenAI API](openai-api.md) | VERIFIED | same |

**Modifiers:** cached input is about 1/20 of the input rate on GPT-6.2 Sol (2.5 vs 50 credits). Speed multipliers exist ("Standard speed" is the base; Ultrafast on eligible Pro tiers; rates on /codex/agent-configuration/speed, not read - UNVERIFIED). Priority request processing is an Enterprise gate. No batch or region rate found on this page. Promotions: "GPT-6 Rosalind Research promotional pricing is available at least through December 31, 2026"; the GPT-5.6 Sol credit promotion "has now ended".
**Free tier and credits:** Free plan ($0) gets GPT-6 Luna in the desktop app "subject to rollout"; limits not quoted on the page (UNVERIFIED). Referral rewards exist for personal and Business plans, terms on a separate page. Sites hosting is "free through January 31, 2027", then charged above a monthly allowance from 2027-02-01 for Plus, Pro and Business.
**Tier gates:** Business: "SAML SSO, and MFA", "No training on your business data by default". Enterprise adds "Priority request processing", "SCIM, EKM, user analytics, domain verification, and role-based access control", "Audit logs and usage monitoring via the Compliance API", "Data retention and data residency controls". Cloud features (GitHub code review, Slack) are NOT available with an API key.
**Limits that act like prices:** plans carry usage limits with reset windows (see the usage dashboard); "If you reach your usage limits during an active turn, the agent will be able to continue working on that turn, subject to fair use limits." After the cap: Plus/Pro "can purchase additional credits"; Business/Enterprise with flexible pricing "can purchase additional workspace credits"; or run local chats with an API key at standard API rates. Credit purchase prices are "depend on your plan or agreement" - UNVERIFIED (not stated on this page).
**Idle / hidden costs:** voice minutes are billed on top of the task model; larger cloud VMs are a Business benefit (no separate fee quoted); Sites hosting becomes billable 2027-02-01. A small group of Enterprise customers is still on a legacy rate card.
**Price history (last 12 months):** the page changes constantly: the Wayback CDX list shows about 70 distinct page digests from 2025-12-02 to 2026-12-03 (https://web.archive.org/cdx/search/cdx?url=developers.openai.com/codex/pricing&from=20251201). VERIFIED-ARCHIVE (https://developers.openai.com/codex/pricing): 2025-12-09 | page lists no dollar prices ("Codex is included in your ChatGPT Plus, Pro, Business, Edu, or Enterprise plan ... Refer to our ChatGPT pricing page"); credits "available on ChatGPT Plus, Pro, Business, Edu, and Enterprise plans" | http://web.archive.org/web/20251209182848/https://developers.openai.com/codex/pricing ; 2026-03-07 | Plus "$20 /month"; Pro "$200 /month" ("6x higher usage limits", "Priority request processing"); "For a limited time ... 2x Codex rate limits with Plus, Pro, Business and Enterprise"; Codex free in ChatGPT Free and Go for a limited time | http://web.archive.org/web/20260307184639/https://developers.openai.com/codex/pricing ; 2026-06-09 | Free "$0 /month", Go "$8 /month", Plus "$20 /month" (unchanged); Pro now "Choose 5x or 20x higher rate limits than Plus. From $100 /month" (Pro from $200 -> from $100, change between 2026-03-07 and 2026-06-09) | http://web.archive.org/web/20260609144552/https://developers.openai.com/codex/pricing ; 2026-07-08 (nearest capture to 2026-09-08) | Pro "From $100 /month" (same as 2026-06-09); Business "$25 per user per month when billed monthly" | http://web.archive.org/web/20260708070312/https://developers.openai.com/codex/pricing . Plus $20 unchanged on all three priced snapshots. Token-credit rates (GPT-6.x credits per 1M tokens, above) were not on the archived pages read, so no old credit rate is stated. One dated change read today: GPT-5.6 Sol credit promotion ended after 2026-11-21 (VERIFIED, same page).

**Worked example (CALCULATED, GPT-6.2 Sol, uncached):** S1 = 60k x 50/1M + 8k x 250/1M = 3 + 2 = 5 credits (page says "A typical Codex task with GPT-6.2 Sol may use 2-15 credits"); USD-equivalent 60k x $2/1M + 8k x $10/1M = $0.12 + $0.08 = $0.20. S3 = 6,000 x 5 = 30,000 credits (= $1,200 at the USD rate; the credit price is not stated, so no USD for credits).

## Sources
- https://developers.openai.com/codex/pricing (2026-12-08)
- http://web.archive.org/web/20251209182848/https://developers.openai.com/codex/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260307184639/https://developers.openai.com/codex/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260609144552/https://developers.openai.com/codex/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260708070312/https://developers.openai.com/codex/pricing (Wayback, accessed 2026-12-08)
- https://github.com/openai/codex (README, 2026-12-08)
- https://raw.githubusercontent.com/openai/codex/main/README.md (2026-12-08)
- https://learn.chatgpt.com/docs/models.md (2026-12-08)
- https://learn.chatgpt.com/docs/cloud.md (2026-12-08)
- https://learn.chatgpt.com/docs/config-file/config-advanced.md (2026-12-08)
- https://learn.chatgpt.com/llms.txt (index; developers.openai.com/codex/llms.txt returned the same index, 2026-12-08)
