---
title: Cline
layer: L1
also_layers: []
role: app
operated_by: local
license: open-source (Apache-2.0)
maturity: GA (README accessed 2026-12-08 shows CLI, desktop app, VS Code, JetBrains, SDK; https://github.com/cline/cline)
vendor: cline
---
# Cline
Cline is an open-source coding agent that runs on your machine as a VS Code extension, a JetBrains plugin, a terminal CLI, or a desktop app (macOS and Windows). You bring your own model or API key; Cline Bot Inc. does not host the agent loop. It started as a VS Code extension (marketplace id `saoudrizwan.claude-dev`) and now ships on four surfaces plus an SDK. It is NOT a model and NOT a hosted agent. Community forks include Roo Code and Kilo Code (plain text; not covered here).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md); surface kinds: IDE pane, CLI, desktop app, chat connectors (Slack, Telegram, Discord, etc.).
- Runs on: local machine; calls any provider API, [OpenRouter](openrouter.md), or local [Ollama](ollama.md).
- Speaks: [MCP](mcp.md).
- Alternatives (same layer): [Claude Code](claude-code.md), [opencode](opencode.md), [Aider](aider.md), [Gemini CLI](gemini-cli.md), [OpenAI Codex](openai-codex.md), [GitHub Copilot](github-copilot.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surfaces | CLI (`npm i -g cline`, interactive or headless), Desktop app, VS Code extension, JetBrains plugin (not open-sourced), SDK (`@cline/sdk`) | VERIFIED | https://raw.githubusercontent.com/cline/cline/main/README.md (2026-12-08) |
| Agent loop | Local; edits files with diffs and checkpoints, runs terminal commands, human approval per edit/command unless auto-approve is on; Plan and Act modes | VERIFIED | same (2026-12-08) |
| Models | "Not locked to a single provider": Anthropic, OpenAI, Google, OpenRouter, Vercel AI Gateway, Bedrock, Azure/Vertex, Cerebras/Groq, Ollama/LM Studio, any OpenAI-compatible API | VERIFIED | same (2026-12-08) |
| Rules and skills | `.clinerules` files, read by CLI, VS Code and JetBrains; skills load rules on demand | VERIFIED | same (2026-12-08) |
| MCP | Connects MCP servers; `cline mcp` in the CLI; plugins via the SDK (tools and lifecycle hooks). A marketplace for MCP servers existed in earlier versions; current status not checked | VERIFIED (MCP); UNVERIFIED (marketplace) | same (2026-12-08) |
| Multi-agent and scheduling | Team mode (`--team-name`), cron-style scheduled agents, persistent schedules | VERIFIED | same (2026-12-08) |
| Messaging connectors | `cline connect` for Telegram, Slack, Discord, Google Chat, WhatsApp, Linear | VERIFIED | same (2026-12-08) |
| License | "Apache 2.0 © 2026 Cline Bot Inc."; LICENSE file starts with the Apache License 2.0 text | VERIFIED | README; https://raw.githubusercontent.com/cline/cline/main/LICENSE (2026-12-08) |

## Limits and gotchas
- The JetBrains plugin is not open source; only the SDK, CLI, VS Code and desktop code is in the repo.
- AGENTS.md: not in the README, but the Cline rules docs say Cline detects AGENTS.md (and `.cursorrules`, `.windsurfrules`) as rule sources (VERIFIED, https://docs.cline.bot/features/cline-rules, 2026-12-08).
- Costs are whatever your model provider charges; Cline itself is free software, but I did not check hosted Cline account pricing.
- Agent quality varies by model; local small models struggle with tool calls (general caveat, not a Cline claim).
- Forks (Roo Code, Kilo Code) share history but are separate projects with different features.

## Run it locally?
Yes. The loop is local, and the README lists Ollama and LM Studio as providers, so an offline setup with a local model is supported. Result quality depends on the model you can run.

## Pricing
Checked 2026-12-08 · pricing page: https://cline.bot/pricing

Software: open source, Apache-2.0 (GitHub licence API reports `Apache-2.0` for cline/cline, 2026-12-08). Cost of use = model inference, either via your own keys (bill moves to the model API, e.g. [Anthropic API](anthropic-api.md), [OpenAI API](openai-api.md), [OpenRouter](openrouter.md)) or via the Cline provider.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Open Source plan | the extension + CLI itself | "Open Source / Free / For individual developers" | none | VERIFIED | https://cline.bot/pricing 2026-12-08 |
| Inference credits (Cline provider) | model tokens used by the agent | "You only pay for AI inference credits when you use AI models. This is usage-based pricing - you pay for what you use, nothing more. There are no subscriptions or seat fees for the open source version." Plan feature: "Purchase and Model Inference at Cost or BYOK" (per-model token rates not on the pricing page) | prepaid credits; no minimum found | VERIFIED (policy) / UNVERIFIED (per-model rates) | https://cline.bot/pricing 2026-12-08 |
| Enterprise | seats / organisation | "Enterprise / Custom / SSO, SLA & Dedicated Support / Contact Sales" | contact sales | VERIFIED | https://cline.bot/pricing 2026-12-08 |

**Modifiers:** none published on the pricing page (batch/cache/long-context rates are those of the underlying model provider). The nav also lists a "ClinePass" page; its terms were not readable (https://cline.bot/clinepass returned HTTP 404) — UNVERIFIED.
**Free tier and credits:** extension free; "Yes! The Cline open source extension is completely free for individual developers." No free inference credit found.
**Tier gates:** Enterprise only: "JetBrains extension, centralized billing, team management dashboard, role-based access control, SSO, OIDC, SCIM provisioning, audit logs, VPC deployments, SLA, OpenTelemetry, priority support, and dedicated support" (FAQ "When do I need Enterprise?"); "Authentication Logs", "Limit Inference Providers", "Role Based Access Control" in feature list; "Advanced Config Mgmt" and "Fine-Grained Permissioning" marked "(Coming Soon)".
**Limits that act like prices:** none found for the OSS tier (rate limits are the model provider's).
**Idle / hidden costs:** none for software; every agent step spends tokens, so long agent loops are where the bill sits (see model API page). Enterprise price: contact sales.
**Price history (last 12 months):** CHANGED. VERIFIED-ARCHIVE 2025-12-13 snapshot (http://web.archive.org/web/20251213140726/https://cline.bot/pricing) had a middle tier: "Teams $0/mo* ... *through 2025, then $20/mo/user" (with JetBrains extension, centralized billing, RBAC, priority support). Today's page (2026-12-08) shows only Open Source (Free) and Enterprise (Custom) — the Teams tier at $20/user/month is no longer listed.

**Scenarios (CALCULATED):** S1-S3: software free; cost = model API tokens (see L7 page of the model you use) — n/a as a Cline price. S4: Teams tier no longer published, so 10 seats = $0 for OSS software + 10 × (2M in + 200k out) tokens at the chosen provider's rates + one S3 agent at the same rates; Enterprise = contact sales. (For reference only: the archived Teams price would have been 10 × $20 = $200/month, SECONDARY/archive, not currently offered.)

## Sources
- https://cline.bot/pricing (2026-12-08)
- http://web.archive.org/web/20251213140726/https://cline.bot/pricing (archive, 2025-12-13)
- https://api.github.com/repos/cline/cline/license (2026-12-08)
- https://github.com/cline/cline (README via raw.githubusercontent.com, 2026-12-08)
- https://raw.githubusercontent.com/cline/cline/main/LICENSE (2026-12-08)
- https://docs.cline.bot (linked from README; not fetched)
