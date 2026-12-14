---
title: GitHub Copilot
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (plans page read 2026-12-08, https://docs.github.com/en/copilot/get-started/plans)
vendor: GitHub (Microsoft)
---
# GitHub Copilot

GitHub Copilot is GitHub's (Microsoft) AI coding assistant, sold as a subscription and used inside IDEs, on github.com, in a CLI and on mobile. It is a hosted service: it is not an inference server, and models run on GitHub-managed infrastructure. It is a family of surfaces under one subscription, not one program. The cloud coding agent (asynchronous, opens pull requests) is covered on its own page, [GitHub Copilot coding agent](github-copilot-coding-agent.md).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: hosted models from OpenAI, Anthropic, Google and others (see [GPT models](gpt-models.md), [Claude models](claude-models.md), [Gemini models](gemini-models.md))
- Deploys to: VS Code, Visual Studio, JetBrains, Xcode, Eclipse, github.com, GitHub Mobile, CLI
- Speaks: [MCP](mcp.md), [AGENTS.md](agents-md.md)
- Alternatives (same layer): [Cursor](cursor.md), [Windsurf](windsurf.md), [Cline](cline.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Surfaces | IDEs (VS Code, Visual Studio, JetBrains, Xcode, Eclipse), github.com and GitHub Mobile, Copilot CLI (`copilot`, `copilot -p`), a desktop "GitHub Copilot app" | VERIFIED | https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-in-ides ; .../copilot-cli (2026-12-08) |
| Model picker | OpenAI (GPT-5.x/6.x), Anthropic (Haiku/Sonnet/Opus/Fable), Google (Gemini 3.8/4), Microsoft MAI, Moonshot, xAI; availability varies by plan and admin policy | VERIFIED | https://docs.github.com/en/copilot/reference/ai-models/supported-models (2026-12-08) |
| BYO model | Bring-your-own-key documented; CLI accepts OpenAI-compatible, Azure OpenAI and Anthropic endpoints | VERIFIED | https://docs.github.com/en/copilot/concepts/models/bring-your-own-key ; CLI page (2026-12-08) |
| Agent mode (IDE) | Edits files, runs terminal commands, iterates; user approves commands by default; consumes AI credits | VERIFIED | https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode (2026-12-08) |
| Cloud agent | Async work that opens a PR; runs in a GitHub-hosted sandbox or a GitHub Actions job | VERIFIED | https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes (2026-12-08) |
| MCP | In IDEs, CLI, cloud agent, code review; cloud agent: tools only, no OAuth remote servers; Business/Enterprise policy off by default | VERIFIED | https://docs.github.com/en/copilot/concepts/customizations/mcp (2026-12-08) |
| Instructions | `.github/copilot-instructions.md`, `.github/instructions/**/*.instructions.md`, plus AGENTS.md / CLAUDE.md / GEMINI.md ("not supported by all Copilot features") | VERIFIED | https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions (2026-12-08) |
| Plans | Free, Student, Pro $10, Pro+ $39, Max $100, Business $19, Enterprise $39 per month | VERIFIED | https://docs.github.com/en/copilot/get-started/plans (2026-12-08) |

## Limits and gotchas
- Usage is metered in AI credits; Free allows auto model selection only.
- Not available for GitHub Enterprise Server (plans page).
- Instruction-file support differs per feature and client; see the custom-instructions support reference (not read).
- The license of the VS Code extension/Copilot Chat source is UNVERIFIED; the JetBrains plugin falls under GitHub's additional-products terms (not open source).

## Run it locally?
No. Clients run locally but inference is hosted. BYOK can point some clients at your own endpoint, but this is not a fully offline mode.

## Pricing
Checked 2026-12-08 · pricing page: https://github.com/features/copilot/plans (plan details: https://docs.github.com/en/copilot/get-started/plans)
Metering changed from "premium requests" to **GitHub AI Credits**: "GitHub AI Credits are how you pay for AI usage in GitHub Copilot. Every plan includes a monthly allowance: 1 AI credit = $0.01 USD." The legacy premium-request model is documented under "request-based-billing-legacy" (annual-plan multipliers still exist for old annual plans).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat, Free | limited completions + chat | $0; "Limited to 2000 completions per month on Copilot Free"; "An allowance of GitHub AI Credits"; "Auto model selection only"; individuals with no org/enterprise access only | monthly | VERIFIED | docs.github.com/en/copilot/get-started/plans, 2026-12-08 |
| Seat, Student | same as Pro-level features for students | "Free", "An allowance of GitHub AI Credits" | - | VERIFIED | same |
| Seat, Pro | completions, chat, agent mode, cloud agent, code review | "$10 USD per month (free for some users)"; credits "Base: 1,000"; plans page: "$15 monthly: $10 base + $5 flex" | monthly | VERIFIED | same + github.com/features/copilot/plans |
| Seat, Pro+ | premium models (Opus, GPT 5.5), Fusion | "$39 USD per month."; credits "Base: 3,900"; plans page: "$70 monthly total credits for Pro+" | monthly | VERIFIED | same |
| Seat, Max | highest individual allowance | "$100 USD per month"; "Base: 10,000"; plans page: "$200 monthly total credits for Max" | monthly | VERIFIED | same |
| Seat, Business | org-managed Copilot | "$19 USD per granted seat per month"; "Total per user per month: 1,900" credits | per granted seat; pooled | VERIFIED | same |
| Seat, Enterprise | enterprise Copilot | "$39 USD per granted seat per month"; "Total per user per month: 3,900" credits | per granted seat; pooled | VERIFIED | same |
| Seat, Copilot Standalone | access without GitHub Enterprise Cloud licence | "$10 USD per user per month"; "Metered usage is billed separately, with no included allowance." | per user | VERIFIED | same |
| GitHub AI Credit | chat, agent mode, code review, coding agent, Copilot CLI (model-dependent) | "1 AI credit = $0.01 USD"; extra usage "Credits draw down at $0.01 each, so a $10 budget covers 1,000 credits." Credits used per interaction depend on model and tokens: "Each token is priced based on the model used, and the total is converted into AI credits, where 1 AI credit = $0.01 USD"; "All prices are per 1 million tokens", e.g. Claude Sonnet 5.5 "$2.00 $0.10 $2.50 $10.00" (input / cached input / cache write / output), GPT-6.2 Sol (≤ 272K) "$2.00 $0.10 $2.50 $10.00", Claude Haiku 5.5 (≤ 100K) "$0.10 $0.01 $0.125 $0.50" | per token, summed per interaction | VERIFIED | https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing (2026-12-08) |
| Code completions, next edit suggestions | inline completion | "don't use credits. They remain unlimited with every paid plan." | - | VERIFIED | same |

**Modifiers:** credits per interaction vary by model ("Lightweight models use fewer credits per interaction"). Pro/Pro+/Max show base + flex credits (see plans page; Pro 1,000 base + 500 flex = $15 total CALCULATED from "$10 base + $5 flex" at $0.01/credit). No batch, region or priority rate found. BYOK: not checked.
**Free tier and credits:** Free: 2,000 completions/month and a credit allowance (size not quoted - UNVERIFIED). Pro "free for some users" (eligibility rules not read).
**Tier gates:** Business: "Access control, budget control, and governance", "IP indemnity and data privacy"; Enterprise: "Priority access to new models and features", "2,000 more credits per user" than Business; Pro+: premium models (Opus, GPT 5.5) and Fusion Standard/High/Max; Free: auto model selection only. Business/Enterprise licences "contribute credits to a shared pool".
**Limits that act like prices:** when the allowance is spent the user can "Keep working with paid usage. Set a dollar budget for additional usage" or "Switch to a less expensive model"; "alerts at 75%, 90%, and 100% of any configured budget". Users who buy through GitHub Mobile in-app purchase "can't buy additional AI credits through GitHub Mobile." Beyond the pool: "usage beyond the pool is charged at $0.01 USD per AI credit."
**Idle / hidden costs:** coding agent and agent mode consume credits; cloud-agent compute is a separate monthly allowance - see [Copilot coding agent](github-copilot-coding-agent.md). Unused base credits roll-over rules: not checked.
**Price history (last 12 months):** the premium-request model was replaced by AI credits; the old model is kept in the docs as "request-based-billing-legacy" (VERIFIED existence of legacy docs). Date VERIFIED: "Before June 1, 2026, billing was premium request-based: each model interaction cost one premium request unit (PRU), and a multiplier was applied"; "As of June 1, 2026, GitHub replaced request-based billing"; existing annual Pro/Pro+ plans stay on premium requests until they end, then are "automatically downgraded to Copilot Free" (https://docs.github.com/en/copilot/reference/copilot-billing/request-based-billing-legacy/what-changed-with-billing, 2026-12-08). Old per-request overage price: the 2026-09-08 Wayback snapshot of the plans page still contains "Purchase additional premium requests at $0.04/request" (http://web.archive.org/web/20260908234456/https://github.com/features/copilot/plans, VERIFIED-ARCHIVE, clerk price-apps-h1; plan-by-plan mapping of the Dec-2025 and Sep-2026 snapshots not reconciled).

**Scenarios (CALCULATED, Claude Sonnet 5.5 at $2.00 in / $0.10 cached / $10.00 out per 1M tokens, 1 credit = $0.01):** S1 = 60k x $2/1M + 8k x $10/1M = $0.12 + $0.08 = $0.20 = 20 AI credits (tool calls are not a separate meter). S2 = 500k x $2/1M + 500k x $0.10/1M + 100k x $10/1M = $1.00 + $0.05 + $1.00 = $2.05 = 205 credits. S3 = 6,000 x $0.20 = $1,200 = 120,000 credits (plus Actions minutes if run as the cloud agent - see coding-agent page). S4 below. S4: 10 seats on Business = 10 x $19 = $190/month (annual-billing discount: none found), 19,000 pooled credits = $190 of AI usage (10 x 1,900 x $0.01). Enterprise: 10 x $39 = $390/month, 39,000 credits. Fit: 10 x (2M x $2/1M + 200k x $10/1M) = 10 x $6 = $60 = 6,000 credits, inside the 19,000-credit Business pool. Adding the S3 agent: 6,000 + 120,000 = 126,000 credits; overage 126,000 - 19,000 = 107,000 x $0.01 = $1,070, so 10 Business seats + S3 = $190 + $1,070 = $1,260/month (only if admins allow paid usage beyond the pool; otherwise "Copilot pauses until the next cycle").

## Sources
- https://github.com/features/copilot/plans (2026-12-08)
- https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing (2026-12-08)
- https://docs.github.com/en/copilot/reference/copilot-billing/request-based-billing-legacy/what-changed-with-billing (2026-12-08)
- http://web.archive.org/web/20260908234456/https://github.com/features/copilot/plans (snapshot 2026-09-08)
- https://docs.github.com/en/copilot/get-started/plans (2026-12-08)
- https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-in-ides (accessed 2026-12-08)
- https://docs.github.com/en/copilot/reference/ai-models/supported-models
- https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode
- https://docs.github.com/en/copilot/concepts/customizations/mcp
- https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions
- https://docs.github.com/en/copilot/get-started/plans
