---
title: Hermes Agent
layer: L1
also_layers: []
role: app
operated_by: self-hosted
license: open-source (MIT, plus a credentials/fork notice)
maturity: unknown (no release/version shown on the repo page; 269k stars at fetch time)
vendor: nous-research
---
# Hermes Agent
Hermes Agent is a self-hosted AI agent from Nous Research. Its README calls it "the self-improving AI agent": it runs from a terminal UI and from a single messaging gateway process (Telegram, Discord, Slack, WhatsApp, Signal, email), keeps memory across sessions and writes its own skills. It is an application you run yourself, not a model. It is NOT the Hermes model family (Nous's open-weight LLMs, which belong on L9); Hermes Agent can use any model endpoint. Facts below come from the GitHub README and LICENSE, read 2026-12-08.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: any host (a $5 VPS, GPU cluster or serverless, per README); six terminal backends: local, Docker, SSH, Modal, Daytona, Vercel Sandbox.
- Speaks: model providers (Nous Portal, OpenRouter, OpenAI, custom endpoints); MCP servers; Agent Skills format ([Agent Skills](agent-skills.md)).
- Alternatives (same layer): [OpenClaw](openclaw.md); [goose](goose.md) is a desktop/CLI general agent rather than a messaging gateway.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What it is | "The self-improving AI agent built by Nous Research"; terminal UI + messaging gateway | VERIFIED | https://github.com/NousResearch/hermes-agent (2026-12-08) |
| Maintainer | Nous Research (GitHub org NousResearch); footer "Built by Nous Research" | VERIFIED | same |
| License | MIT, "Copyright (c) 2025 Nous Research", with an extra "Third-Party Credentials and Fork Notice": forks may not reuse Nous's Google Cloud OAuth client ID | VERIFIED | https://raw.githubusercontent.com/NousResearch/hermes-agent/main/LICENSE (2026-12-08) |
| Model choice | "Use any model you want — Nous Portal, OpenRouter, OpenAI, your own endpoint"; switch with `hermes model` | VERIFIED | README (2026-12-08) |
| Memory | agent-curated memory with periodic nudges; FTS5 session search with LLM summarisation; Honcho user modelling | VERIFIED | README |
| Skills | autonomous skill creation after complex tasks; skills self-improve; compatible with the agentskills.io standard | VERIFIED | README |
| MCP | docs entry "Connect any MCP server"; detail page not read | VERIFIED (existence only) | README |
| Gateways | Telegram, Discord, Slack, WhatsApp, Signal, CLI, email from one process | VERIFIED | README |
| Scheduler / subagents | built-in cron with delivery to any platform; subagents for parallel work | VERIFIED | README |
| Install | `curl ... install.sh \| bash` (Linux/macOS/WSL2), PowerShell script (Windows), Termux APT repo | VERIFIED | README |

## Limits and gotchas
- No version number or release shown on the repo page; maturity unknown.
- Piping a remote install script into a shell executes unreviewed code; read it first.
- The Nous Portal subscription (model plus a "Tool Gateway" for search, image, TTS, browser) is a commercial option; bring-your-own-keys is stated to work per tool.
- Windows antivirus tools may quarantine `uv.exe` (false positive per README).
- Security model of tool execution and messaging inputs was not read (detail docs not fetched): unknown.
- The repo also supports research use (trajectory generation for training), a separate purpose.

## Run it locally?
Yes. It is self-hosted by design; with a local OpenAI-compatible endpoint (e.g. [Ollama](ollama.md)) no hosted model is needed (custom endpoints are listed; local-model specifics not verified).

## Pricing
Checked 2026-12-08 · pricing page: https://hermes-agent.nousresearch.com (plans table; billing in "Nous Portal")

Software: free and open source, MIT ("Hermes Agent is free and open source under the MIT license. Download it and use any model provider." — site FAQ; LICENSE file: "MIT License / Copyright (c) 2025 Nous Research", 2026-12-08). Paid: hosted subscriptions / credits through Nous Portal, including a cloud-hosted always-on agent. Self-run with your own key: the bill moves to the model API ([OpenRouter](openrouter.md), [Anthropic API](anthropic-api.md), [OpenAI API](openai-api.md)) or local ([Ollama](ollama.md)).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Free plan | Hermes usage on free models only | "$0, pay as you go"; "Models: Free models only" | no minimum | VERIFIED | https://hermes-agent.nousresearch.com 2026-12-08 |
| Plus subscription | shared usage allowance + hosted tools + one cloud agent | "$20 / month"; Usage "Shared"; Models "Free and paid models"; Cloud hosting "4 GB RAM, 25 GB disk"; Rate limits "High" | monthly, card | VERIFIED | same, 2026-12-08 |
| Super subscription | allowance | "$100 / month"; Usage "5× Plus"; cloud agent "4 GB RAM, 100 GB disk" | monthly | VERIFIED | same |
| Ultra subscription | allowance | "$200 / month"; Usage "10× Plus"; cloud agent "8 GB RAM, 100 GB disk" | monthly | VERIFIED | same |
| Pay-as-you-go credits | models, API calls, extra cloud machines | "add credits by card, and models, API calls and extra cloud machines draw from your balance. Any plan can top up with credits." (per-token and per-machine rates are in Nous Portal, not on this page) | credit top-ups | VERIFIED (policy) / UNVERIFIED (rates) | same |

**Modifiers:** none published on the marketing page; per-model token rates and cloud-machine rates: UNVERIFIED (Portal not read). Absolute allowance size of "Plus" ("Shared") not published: UNVERIFIED.
**Free tier and credits:** Free plan = free models only plus hosted tools (web search, images, speech, cloud browser listed); credit expiry not found.
**Tier gates:** paid models and cloud-agent hosting need a paid plan or credits; Rate limits "Standard" (Free) vs "High" (paid); bigger cloud machine on Ultra (8 GB RAM). No SSO/audit-log tier found on this page; "Business" and "Enterprise" appear in the site menu (not read: UNVERIFIED).
**Limits that act like prices:** "Usage limits reset daily, weekly and monthly" (FAQ); at the cap, top-up credits (pay-as-you-go).
**Idle / hidden costs:** cloud machine is always-on and included in subscription; "If a cloud machine's plan ends, it's stopped, not deleted: choose a plan to wake the same agent." Extra cloud machines draw from credit balance.
**Price history (last 12 months):** changed. VERIFIED-ARCHIVE 2026-03-05 snapshot (https://web.archive.org/web/20260305154131/https://hermes-agent.nousresearch.com/) showed no plans table (install-only page: "lives on your server"); the Free/Plus/Super/Ultra tiers are new since then. Exact date introduced not found.

**Scenarios (CALCULATED / policy):** S1: included in plan allowance ("Shared" Plus usage; no per-session price). S2-S3: a cloud agent is included in every paid plan, so S3 always-on = Plus $20/month for hosting, but 6,000 sessions (360M in + 48M out) would exceed a "Shared" Plus allowance of unpublished size → credits at Portal rates (UNVERIFIED). Self-hosted: $0 software + model API tokens (see L7). S4: 10 × Plus = 10 × $20 = **$200/month** (annual billing: n/a, "billed monthly by card"); whether 2M in + 200k out/person fits "Shared" Plus usage is UNVERIFIED.

## Sources
- https://hermes-agent.nousresearch.com (2026-12-08)
- https://web.archive.org/web/20260305154131/https://hermes-agent.nousresearch.com/ (archive, 2026-03-05)
- https://github.com/NousResearch/hermes-agent (README, 2026-12-08) — primary
- https://raw.githubusercontent.com/NousResearch/hermes-agent/main/LICENSE (2026-12-08) — primary
- https://nousresearch.com (not fetched)
