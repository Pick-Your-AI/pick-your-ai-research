---
title: Claude Code
layer: L1
also_layers: []
role: app
operated_by: hybrid
license: proprietary
maturity: GA (docs show native installers, v2.1.x managed-settings features; accessed 2026-12-08, https://code.claude.com/docs/en/third-party-integrations.md)
vendor: Anthropic
---
# Claude Code
Claude Code is Anthropic's agentic coding application. It reads a codebase, edits files, runs commands and talks to development tools. Developers run it as a terminal CLI, a VS Code or JetBrains extension, a desktop app, or a cloud session on the web. The same engine sits behind each surface. It is a product, not a library: it is NOT the [Claude Agent SDK](claude-agent-sdk.md) (L3, for building your own agents on the same tools) and NOT the [Claude models](claude-models.md) (L9) it calls. Its GitHub repo is public, but the code is not open source.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md). Surface kinds: CLI, IDE pane, desktop app, web/mobile app, chat (Slack).
- Runs on: local machine (CLI, IDE, desktop) or Anthropic-managed cloud sessions (web); calls models via [Anthropic API](anthropic-api.md), [Amazon Bedrock](amazon-bedrock.md), [Vertex AI](vertex-ai.md) (now called Google Cloud's Agent Platform in the docs) or Microsoft Foundry.
- Speaks: [MCP](mcp.md); reads [CLAUDE.md](claude-md-and-rules-files.md), [AGENTS.md](agents-md.md) and [skills](agent-skills.md).
- Alternatives (same layer): [OpenAI Codex](openai-codex.md), [Gemini CLI](gemini-cli.md), [Aider](aider.md), [opencode](opencode.md), [Cline](cline.md), [Devin](devin.md), [Cursor](cursor.md), [GitHub Copilot](github-copilot.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surfaces | Terminal CLI, VS Code extension (also installable in Cursor), JetBrains plugin (needs the CLI installed), Desktop app, Web (claude.ai/code, also iOS/Android app); all share one engine, CLAUDE.md, settings and MCP servers | VERIFIED | https://code.claude.com/docs/en/overview.md (2026-12-08) |
| Where the loop runs | CLI/IDE/desktop run locally; web sessions run in the cloud, can be started with `claude --cloud` and pulled back with `claude --teleport`; orgs can run cloud sessions on their own compute ("self-hosted environments") | VERIFIED | https://code.claude.com/docs/en/overview.md ; https://code.claude.com/docs/en/third-party-integrations.md (2026-12-08) |
| Model choice | Claude models only, via claude.ai subscription, Anthropic Console, Amazon Bedrock, Claude Platform on AWS, Google Cloud (Agent Platform/Vertex), Microsoft Foundry; LLM gateways via `ANTHROPIC_BASE_URL` and per-provider base-URL variables; model versions pinnable | VERIFIED | https://code.claude.com/docs/en/third-party-integrations.md (2026-12-08) |
| MCP | Connects to MCP servers (Drive, Jira, Slack, custom); shared via a checked-in `.mcp.json` | VERIFIED | https://code.claude.com/docs/en/overview.md ; third-party-integrations.md (2026-12-08) |
| Instructions | CLAUDE.md files at several levels, auto memory; can read an existing AGENTS.md in place of CLAUDE.md | VERIFIED | https://code.claude.com/docs/en/overview.md (2026-12-08) |
| Skills, hooks, subagents | Skills package repeatable workflows; hooks run shell commands around actions; subagents run in parallel under a lead agent; background agents run full sessions side by side | VERIFIED | https://code.claude.com/docs/en/overview.md (2026-12-08) |
| Plugins | Anthropic's plugins live in the claude-plugins-official repo | VERIFIED | https://github.com/anthropics/claude-code (2026-12-08) |
| Automation | Non-interactive `claude -p` for pipes and CI; GitHub Actions, GitLab CI/CD; cloud scheduled tasks (formerly routines), desktop scheduled tasks, `/loop` | VERIFIED | https://code.claude.com/docs/en/overview.md (2026-12-08) |
| Slack | Mention `@Claude` in Slack (Team/Enterprise) to get a pull request back; product named "Claude Tag" | VERIFIED (via docs overview link; Claude Tag page itself not read) | https://code.claude.com/docs/en/overview.md (2026-12-08) |

## Limits and gotchas
- License: the repo LICENSE.md reads "© Anthropic PBC. All rights reserved. Use is subject to Anthropic's Commercial Terms of Service." So proprietary despite the public repo (VERIFIED, https://raw.githubusercontent.com/anthropics/claude-code/main/LICENSE.md, 2026-12-08). The repo mainly hosts issues, plugins and docs pointers.
- Most surfaces need a Claude subscription or Console account; web/desktop need a paid plan; teleport and `/desktop` need claude.ai.
- npm install is deprecated; native installer recommended (VERIFIED, README).
- Collects usage and feedback data; see the data-usage policy (README).
- Cloud-provider deployments lag on model aliases unless pinned.

## Run it locally?
The agent loop and tools run on your machine, but the model is remote: it needs Anthropic or a cloud provider's Claude endpoint. The docs list only Claude providers, plus gateway base-URL overrides. Whether a local model behind a compatible gateway works is not documented in the pages read: unknown. Not an offline tool.

## Pricing
Checked 2026-12-08 · pricing page: https://claude.com/pricing (plans); https://code.claude.com/docs/en/costs (API-billed cost guidance)
Claude Code itself is proprietary (all rights reserved, Commercial Terms) and has no separate licence fee; you pay through a Claude plan or through the Claude API.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Subscription seat (Pro / Max / Ultra) | access to Claude Code plus a shared usage allowance | "Claude Code is included in all paid plans. It shares the same usage limits as the rest of your plan, so your work in the terminal and your chats draw from one pool." Pro $17 annual / $20 monthly; Max $100; Ultra $200 | rolling 5-hour window plus weekly cap | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Team seat | Standard / Premium | Standard $20 annual / $25 monthly; Premium (5x Standard usage) $100 annual / $125 monthly; "Claude Code and Claude Cowork" listed under Team | 2 to 150 seats | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Enterprise seat + API-rate usage | seat fee plus tokens | "US$20/seat/month + tax, billed annually, 20 seat minimum" plus "usage billed at API rates" | annual only | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Usage credits (extra usage) | tokens beyond the plan allowance | "to keep working at standard API rates" | per token, see [Anthropic API](anthropic-api.md) | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| API tokens (Console / API key) | input, output, cache tokens of the model used | "For heavy coding sessions, you can also switch to pay-as-you-go API credits through a Console account." Token rates are on [Anthropic API](anthropic-api.md) (not repeated here) | per token | VERIFIED | https://claude.com/pricing (FAQ), 2026-12-08 |
| Typical API-billed spend | cost per developer | "the average cost is around $13 per developer per active day and $150-250 per developer per month, with costs remaining below $30 per active day for 90% of users" | enterprise average, not a rate | VERIFIED | https://code.claude.com/docs/en/costs, 2026-12-08 |

**Modifiers:** Model choice and context length change burn rate ("Per-developer costs vary widely based on model selection, codebase size, and usage patterns such as running multiple instances or automation"). Fable: Pro "paid with usage credits"; Max/Ultra up to 50% of weekly limit. Cache, batch, region: apply only on API billing (see API page).
**Free tier and credits:** Free plan: Claude Code "No". Max includes "$100 a month in API credits", Ultra "$200", Team "Up to $500 per month in pooled API credits", but per support.claude.com they "can't be used in Claude Code or the Claude apps, including for usage credits" (VERIFIED, https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan, 2026-12-08).
**Tier gates:** Needs Pro or higher (Free: No). Slack (Claude Tag) is Team/Enterprise. SCIM, audit logs, custom retention, network controls, spend limits: Enterprise only. Verified Ultra accounts have no 5-hour limit.
**Limits that act like prices:** Five-hour session and weekly limits shared across apps and Claude Code; Max/Ultra have a separate weekly Fable limit. At the limit: wait, upgrade, enable usage credits, or use a Console account. A small "wrap-up allowance" lets an in-progress response finish and counts toward the weekly limit (rolling out gradually).
**Idle / hidden costs:** If an `ANTHROPIC_API_KEY` environment variable is set, Claude Code "will use this API key for authentication instead of your Claude subscription ... resulting in API usage charges" (VERIFIED, support article above). No idle fee found. Cloud/scheduled tasks draw on the same allowance (page does not state a separate meter: UNVERIFIED).
**Price history (last 12 months):** Plan prices changed between 2025-12-09 and 2026-12-08: Team Standard $25 -> $20 annual, Premium $150 -> $100 annual, Max/Ultra restructure, Pro $17/$20 unchanged (VERIFIED-ARCHIVE, http://web.archive.org/web/20251209003345/https://claude.com/pricing; details on [Claude apps](claude-apps.md)). Narrowed dates (VERIFIED-ARCHIVE): Team Premium $150 -> $100 annual ($125 monthly) happened between 2025-12-09 and 2026-03-09 (http://web.archive.org/web/20260309014545/https://claude.com/pricing); Team Standard $20 annual / $25 monthly and Pro $17 / $20 already in effect on 2026-09-09, while Max was still "5x or 20x more usage than Pro" then, so the Max 5x $100 / Ultra $200 split came after 2026-09-09 (http://web.archive.org/web/20260909053101/https://claude.com/pricing). Claude Code has no separate price on those pages; it is included in Pro and above ("Includes Claude Code").

Scenarios (CALCULATED): S1 = included in plan allowance (no per-session fee); if billed via API key, API tokens for 60k in + 8k out at the model's rates (see API page). S2 = n/a (API workload). S3 = 6,000 sessions x (60k in + 8k out) = 360M in + 48M out; far beyond a consumer allowance (UNVERIFIED how many sessions fit), needs API billing or Enterprise usage at API rates. Cross-check from vendor average: $13/active day x 30 = $390/month for one developer, versus 200 sessions/day x 30 days (S3), which is outside any published average. S4 = 10 Team Standard seats = 10 x $20 = $200/month ($2,400/yr annual) or 10 x $25 = $250/month; Premium 10 x $100 = $1,000/month. Vendor average of "$150-250 per developer per month" API-billed would be 10 x $150 to 10 x $250 = $1,500 to $2,500/month; whether S4 tokens fit a Standard allowance: UNVERIFIED. S3 agent: API billing, n/a on seats.

## Sources
- https://claude.com/pricing (accessed 2026-12-08)
- http://web.archive.org/web/20260309014545/https://claude.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909053101/https://claude.com/pricing (Wayback, accessed 2026-12-08)
- https://code.claude.com/docs/en/costs (accessed 2026-12-08)
- https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan (accessed 2026-12-08)
- http://web.archive.org/web/20251209003345/https://claude.com/pricing (Wayback, accessed 2026-12-08)
- https://code.claude.com/docs/en/overview.md (2026-12-08)
- https://code.claude.com/docs/en/third-party-integrations.md (2026-12-08)
- https://github.com/anthropics/claude-code (README, 2026-12-08)
- https://raw.githubusercontent.com/anthropics/claude-code/main/LICENSE.md (2026-12-08)
