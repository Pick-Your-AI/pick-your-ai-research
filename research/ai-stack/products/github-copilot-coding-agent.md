---
title: GitHub Copilot coding agent (Copilot in the cloud)
layer: L1
also_layers: []
role: app
operated_by: provider-managed  # GitHub (Microsoft)
license: proprietary (hosted service)
maturity: "Copilot in the cloud" experience available to paid plans from 2026-10-28; older "Copilot cloud agent" plus Chat experience still described (GitHub docs, read 2026-12-08)
vendor: GitHub (Microsoft)
l6_test: boundary
---
# GitHub Copilot coding agent
GitHub's cloud coding agent, part of [GitHub Copilot](github-copilot.md). You delegate a task from github.com, GitHub Mobile, an IDE or the CLI, and Copilot works in a cloud environment and proposes changes. GitHub's current docs call the newer flow "Copilot in the cloud" and the older one "Copilot cloud agent"; the product name has moved from "coding agent". It is a vendor-run application, not a platform for hosting your own agents.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: cloud sandbox, GitHub Actions runner, or a remote custom environment
- Speaks: [MCP](mcp.md) (personal custom MCP servers), Copilot connectors
- Alternatives (same layer): [Google Jules](google-jules.md), [OpenAI Codex](openai-codex.md), [Claude Code](claude-code.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met (for GitHub's own agent) | "An environment is the place where the agent executes its work, such as a cloud sandbox, a GitHub Actions runner, or a remote custom environment." | https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent (2026-12-08) |
| T2 agent lifecycle as service resource | unresolved | custom agents and any agent-resource API not read | same |
| T3 agent-ops facility beyond inference | met | sessions that continue across clients; Copilot Memory across sessions | same (2026-12-08) |

Verdict: boundary (L1; vendor's own agent; T2 unresolved).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Nothing; you delegate tasks. Customization via connectors and MCP | VERIFIED | https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent (2026-12-08) |
| Environments | Cloud sandbox, GitHub Actions-based, or Remote (custom); GitHub reports sandboxes finished faster on average in initial testing | VERIFIED | same (2026-12-08) |
| Sessions | Cross-client sessions (web, mobile, Copilot app, VS Code, CLI) when using a cloud sandbox | VERIFIED | same (2026-12-08) |
| Memory | Copilot Memory: longer-term understanding of repos and preferences across sessions (distinct from session context) | VERIFIED | same (2026-12-08) |
| Automations | Scheduled repository tasks, e.g. weekly test-coverage check | VERIFIED | same (2026-12-08) |
| Availability | New experience for paid plans from 2026-10-28; Free plans keep old Chat | VERIFIED | same (2026-12-08) |
| Custom agents, API, A2A, max session length, pricing unit, regions | unknown (not read) | UNVERIFIED | - |

## Limits and gotchas
- Subject to organization and enterprise policies.
- Two experiences coexist; docs differ by plan.
- Names have changed (coding agent, cloud agent, Copilot in the cloud); verify on the GitHub page.

## Run it locally?
No for the cloud agent (hosted). The same session can be steered from local clients.

## Pricing
Checked 2026-12-08 · pricing page: https://github.com/features/copilot/plans (the agent is now called "Copilot in the cloud" / cloud agent in the docs)
No separate seat: it is included in the Copilot plans ("Pro: Access to Copilot in the cloud and code review"; "Business: Access to cloud agent and code review"). Seat prices and credit allowances: see [GitHub Copilot](github-copilot.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| GitHub AI Credit | model usage during an agent session (coding agent, code review, CLI, chat) | "1 AI credit = $0.01 USD"; "Agent mode, code review, coding agent, Copilot CLI, and Copilot Chat use AI Credits, with usage varying by model." Credits per session: UNVERIFIED | per interaction | VERIFIED | github.com/features/copilot/plans, 2026-12-08 |
| Cloud / GitHub Actions compute | the sandbox or Actions runner executing the session | "cloud and GitHub Actions compute draw on the same monthly GitHub account allowance, separate from AI credits"; allowance size not read - UNVERIFIED. Runner minute rates: "Linux 2-core (x64) actions_linux $0.006" per minute, "Linux 1-core (x64) ... $0.002"; "GitHub rounds the minutes and partial minutes each job uses up to the nearest whole minute" (https://docs.github.com/en/billing/reference/actions-runner-pricing, 2026-12-08, VERIFIED); which runner size the agent uses by default: UNVERIFIED (Linux 2-core assumed in the scenarios) | minutes, rounded up per job | VERIFIED (existence) / UNVERIFIED (rate) | docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent, 2026-12-08 |
| Session duration cap | length of one Actions-based session | "Each Copilot session that runs on GitHub Actions has a maximum execution time of 59 minutes. This limit cannot be extended or bypassed." | per session | VERIFIED | same |

**Modifiers:** three environments: cloud sandbox, GitHub Actions-based ("supports ... custom compute, network and setup configuration, and self-hosted runners"), remote custom environment. Cloud sandboxes "do not support custom compute ... or self-hosted runners". Model choice changes credits per session. No batch/region/priority rate found.
**Free tier and credits:** Free plan has only "An allowance of GitHub AI Credits" (size not quoted); whether the cloud agent is available on Free: not read - UNVERIFIED.
**Tier gates:** available on Pro and above and on Business/Enterprise (Business adds "Access control, budget control, and governance"; Enterprise "Priority access to new models and features"). Self-hosted runners only in the Actions-based environment.
**Limits that act like prices:** credits stop at the allowance unless a dollar budget is set ("Set a dollar budget for additional usage"); alerts at 75%, 90%, 100% of a budget; Actions compute has its own monthly allowance.
**Idle / hidden costs:** a single session consumes BOTH AI credits and Actions/cloud compute minutes (two meters). Each task opens at most one pull request on one branch. Agent Merge (watching a PR to fix failed workflows) spawns more sessions.
**Price history (last 12 months):** shifted from premium requests to AI credits (legacy docs "request-based-billing-legacy" still exist). VERIFIED-ARCHIVE (https://github.com/features/copilot/plans): 2025-12-08 | request-based plans: Pro "$ 10 USD per month or $100 per year" with "300 premium requests" and "Coding agent"; Pro+ "$ 39 USD per month or $390 per year" with "5x more premium requests than Pro ... with the option to buy more"; Business "$19 per user / month"; no AI credits | http://web.archive.org/web/20251208203508/https://github.com/features/copilot/plans . 2026-06-09 | page already says AI credits ("Users who purchase Copilot Pro, Pro+, or Max through GitHub Mobile in-app purchase (IAP) can't buy additional AI credits"); a "Max" plan is listed; "Promotion available for Copilot Business and Copilot Enterprise customers through August 2026" | http://web.archive.org/web/20260609081255/https://github.com/features/copilot/plans . 2026-09-08 | "GitHub AI Credits are how you pay for AI usage in GitHub Copilot. Every plan includes a monthly allowance: 1 AI credit = $0.01 USD."; Business still "$19 per user / month" | http://web.archive.org/web/20260908234456/https://github.com/features/copilot/plans . So the switch from premium requests to AI credits happened between 2025-12-08 and 2026-06-09 (the 2026-03-09 capture is a 1.4 KB shell, not determinable, so the exact month is unknown). Business $19 / user / month unchanged on 2025-12-08 and 2026-09-08. Per-plan Pro / Pro+ credit allowances were not read in the archived pages.

**Scenarios (CALCULATED; model Claude Sonnet 5.5 at $2.00 in / $10.00 out per 1M tokens billed as AI credits, per [GitHub Copilot](github-copilot.md); runner Linux 2-core at $0.006/min, assumed):** S1 = tokens 60k x $2/1M + 8k x $10/1M = $0.20 (20 credits) + compute 10 min x $0.006 = $0.06 (once the account's included minutes are used up) = $0.26. S3: 6,000 sessions x 10 min = 60,000 runner minutes (1,000 compute hours, more than the 720 wall-clock hours, so sessions must run in parallel) x $0.006 = $360 + tokens 6,000 x $0.20 = $1,200 (120,000 credits) = $1,560/month before the included allowances. S2 n/a (not a RAG product). S4: 10 Business seats = 10 x $19 = $190/month (see GitHub Copilot page).

## Sources
- https://github.com/features/copilot/plans (2026-12-08)
- http://web.archive.org/web/20251208203508/https://github.com/features/copilot/plans (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260609081255/https://github.com/features/copilot/plans (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260908234456/https://github.com/features/copilot/plans (Wayback, accessed 2026-12-08)
- https://docs.github.com/en/billing/reference/actions-runner-pricing (2026-12-08)
- https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing (2026-12-08)
- https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent (2026-12-08)
- https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent (VERIFIED, 2026-12-08; page resolved to "GitHub Copilot on GitHub.com and GitHub Mobile")
