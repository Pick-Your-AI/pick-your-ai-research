---
title: Devin
layer: L1
also_layers: []
role: app
operated_by: hybrid
license: proprietary
maturity: GA (docs accessed 2026-12-08, https://docs.devin.ai/get-started/devin-intro.md; Devin CLI and Devin Desktop also documented)
vendor: Cognition
---
# Devin
Devin is Cognition's "autonomous AI software engineer": a cloud agent that works in its own virtual machine with a shell, an embedded IDE and a browser, takes tasks from a web app, Slack, Teams or tickets, and returns work such as draft pull requests. Cognition operates it. The product line now also includes Devin CLI (a local terminal agent with cloud hand-off) and Devin Desktop, so the name covers a cloud agent plus local clients. It is NOT a model (Cognition also trains its own "SWE" models, see below) and NOT an open-source tool.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md); surface kinds: web app, chat (Slack, Teams), ticketing (Linear/Jira), API, CLI, desktop app.
- Runs on: Cognition-managed VMs for Devin cloud (a self-hosted option may exist; not checked); local machine for Devin CLI; models come from Anthropic, OpenAI, Google, Cognition and open-source families.
- Speaks: [MCP](mcp.md), [AGENTS.md](agents-md.md), [skills](agent-skills.md) (in Devin CLI), [ACP](agent-client-protocol.md) (Xcode page in the CLI docs).
- Alternatives (same layer): [OpenAI Codex](openai-codex.md) (cloud agent), [Claude Code](claude-code.md) (web sessions), [Cursor](cursor.md), [Windsurf](windsurf.md), [GitHub Copilot](github-copilot.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Cloud agent | Autonomous engineer in a VM with Shell, IDE and Browser tools you can watch and take over; docs rule of thumb: "if you can do it in three hours, Devin can most likely do it" (vendor claim) | VERIFIED for the tool set; MARKETING for the rule of thumb | https://docs.devin.ai/get-started/devin-intro.md (2026-12-08) |
| Surfaces | Web app (app.devin.ai), Slack, Microsoft Teams, Linear/Jira tickets, Devin API, Devin CLI, Devin Desktop | VERIFIED | https://docs.devin.ai/get-started/devin-intro.md ; https://docs.devin.ai/llms.txt (2026-12-08) |
| Devin CLI | Local command-line coding agent with Devin Cloud integration: `devin --cloud`, `/handoff` to send tasks to cloud Devin, SSH into cloud session VMs | VERIFIED | https://docs.devin.ai/cli/index.md (2026-12-08) |
| Models | Cloud: not documented in the intro (unknown). CLI: models from Anthropic, OpenAI, Google, Cognition plus open-source (DeepSeek, Kimi, GLM); Cognition SWE models; "Fusion" pairs a frontier lead model with a cheaper sidekick; admins can restrict models | VERIFIED (CLI) | https://docs.devin.ai/cli/models.md (2026-12-08) |
| Extensibility (CLI) | Rules and AGENTS.md, MCP servers (stdio, Streamable HTTP, SSE), SKILL.md skills, plugins, subagents, hooks; can import config from Cursor, Windsurf, Claude Code, Copilot, Codex, Kiro, OpenCode, Zed | VERIFIED (index descriptions) | https://docs.devin.ai/llms.txt (2026-12-08) |
| Cloud-only features | Playbooks, Secrets, Knowledge exist in Devin cloud and are "not yet" supported in Devin CLI | VERIFIED | https://docs.devin.ai/cli/index.md (2026-12-08) |
| Windsurf link | Docs reference "Devin Desktop", "Legacy Windsurf Enterprise" plans, Windsurf plugins and legacy Windsurf auth; Cognition's 2025 acquisition of Windsurf is not stated in the pages I read | VERIFIED (doc references); acquisition itself UNVERIFIED here | https://docs.devin.ai/llms.txt ; https://docs.devin.ai/cli/index.md (2026-12-08) |
| Licence | Proprietary SaaS; no source repository checked | UNVERIFIED | n/a |

## Limits and gotchas
- Pricing: not captured; plans are "Individual and Teams" per the intro page. Check cognition.ai for current rates.
- The docs warn that Devin "may not function exactly as referenced, or documentation may be out of date".
- Cloud Devin's model(s) are not named in the intro page; do not assume they match the CLI list.
- "Devin" vs "Devin CLI" vs "Devin Desktop" differ in features (Playbooks, Knowledge, Secrets are cloud-only for now).
- Product naming around Windsurf has changed: see the [Windsurf](windsurf.md) page for the editor's current status.

## Run it locally?
Devin cloud: no, Cognition runs it (a self-hosted environment option is not verified). Devin CLI runs on your machine, but it calls hosted models via your Devin account; local-model support is not documented in pages read: unknown.

## Pricing
Checked 2026-12-08 · pricing page: https://devin.ai/pricing (https://windsurf.com/pricing redirects to it; docs: https://docs.devin.ai/admin/billing/self-serve.md). Same plans cover [Devin Desktop (Windsurf)](windsurf.md).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat/plan Free | light agent use, DeepWiki, Devin Review | "$0" ("Light quota to code with agents") | 1 member | VERIFIED | https://devin.ai/pricing (2026-12-08) |
| Seat/plan Pro | one individual: daily + weekly token quota across Devin sessions, CLI, Desktop | "$20 per month" | 1 member; monthly billing only ("Annual billing is not available") | VERIFIED | https://docs.devin.ai/admin/billing/self-serve.md (2026-12-08) |
| Seat/plan Max | one individual: larger weekly quota, no daily cap | "$200 per month" | 1 member | VERIFIED | same |
| Teams plan | flat subscription, converted to shared prepaid on-demand credits | "$80 per month" flat for "up to 100 members"; no per-seat price; "the $80/month subscription is added to the pool as credits each month" | monthly | VERIFIED | https://devin.ai/pricing ; self-serve page (2026-12-08) |
| Quota (Pro, Max) | tokens used by the model per request; "The cost per token varies by model" | absolute quota size not published; Pro daily + weekly, Max weekly | calendar-day / calendar-week reset | VERIFIED | https://docs.devin.ai/desktop/accounts/quota.md (2026-12-08) |
| On-demand credits (Pro/Max past quota; all Teams usage) | work Devin performs: actions, plus VM time ("typically a small fraction"), billed "at API pricing" | prepaid, API list price of the model; $ per credit not stated | top-up any time; "Purchased credits never expire" | VERIFIED | self-serve page ; quota page (2026-12-08) |
| Agent Compute Unit (ACU), Enterprise only | "the amount of agent effort required to complete a given task"; for cloud agents "a mix of tokens, compute, VMs, and other infrastructure costs" | contact sales - "priced per the customer's Enterprise order form" | per order form | VERIFIED (says contact sales) | https://docs.devin.ai/admin/billing/enterprise.md (2026-12-08) |
| Legacy credit plans (Enterprise legacy) | one prompt credit per message to a premium model | "$120 for 1000 pooled credits" ($0.12/credit) | auto top-up below 15 credits, default cap $160/month | VERIFIED | https://docs.devin.ai/desktop/accounts/usage.md (2026-12-08) |

**Modifiers:** Windows sessions "consume approximately 9% more" usage than Linux; macOS sessions same as Linux ("promotional launch pricing", may change); fast/priority model variants "will increase the cost"; "use your ChatGPT plan" moves GPT usage onto an eligible ChatGPT Go/Plus/Pro subscription instead of Devin quota. Model API token rates live on https://docs.devin.ai/desktop/models.md (not re-documented here; underlying models see [OpenAI API](openai-api.md)).
**Free tier and credits:** Free plan: limited quota, "Unlimited Tab completions", "Unlimited inline edits"; Teams members can run 2 "Free (powered by SWE-2)" cloud sessions at once at no cost; public GitHub PR reviews via devinreview.com consume no credits. "Free trials of paid plans are not currently offered."
**Tier gates:** Teams: SAML/OIDC SSO, Devin Bots, 3 usage-limit tiers, Slack support channel; Enterprise only: SCIM, RBAC, Jira and Microsoft Teams integrations, VPC deployment, Teamspace isolation, budgets, unlimited members; Max: 4 concurrent Free-mode sessions (Pro 2); "Up to 150" concurrent sessions on paid plans.
**Limits that act like prices:** when Pro/Max quota is spent, credits "keep you working"; if on-demand balance is also empty "sessions pause until your allowance refreshes or you purchase more credits"; Teams per-member tier limits - "new work is blocked once a member reaches their limit"; Free: wait for reset. Automations and Devin Review stop when credits run out.
**Idle / hidden costs:** idle sessions sleep after 5 minutes (30 min on Windows/GPU) and "do not consume usage" while sleeping; a few units keep the VM running; Automations and Devin Review draw from the same credit pool.
**Price history (last 12 months):** 2025-12-10 snapshot (https://web.archive.org/web/20251210150424/https://devin.ai/pricing, VERIFIED-ARCHIVE): Core "Pay as you go, starting at $20", Team "$500/month" with "250 ACUs included monthly", Enterprise custom. Now: ACU-based self-serve plans replaced by Free/Pro $20/Max $200/Teams $80 flat (usage-based plans introduced March 2026 per docs). Intermediate snapshots (clerk price-apps-h2, VERIFIED-ARCHIVE): 2026-03-22 (http://web.archive.org/web/20260322121937/https://devin.ai/pricing) still Core "$2.25 per ACU" / Team $500; 2026-06-08 (http://web.archive.org/web/20260608010836/https://devin.ai/pricing) Free $0 / Pro $20 / Max $200 / "Team $80/month" with "$40/mo per full dev seat" (same on 2026-09-17, http://web.archive.org/web/20260917101348/https://devin.ai/pricing); today the per-seat fee is gone: "Teams is a flat $80/month for up to 100 members, with no per-seat price" (VERIFIED, https://devin.ai/pricing, 2026-12-08). So: ACU self-serve ended between 2026-03-22 and 2026-06-08; the $40 seat fee was dropped between 2026-09-17 and 2026-12-08.

## Sources
- https://devin.ai/pricing (2026-12-08)
- https://docs.devin.ai/admin/billing/self-serve.md (2026-12-08)
- https://docs.devin.ai/admin/billing/enterprise.md (2026-12-08)
- https://docs.devin.ai/admin/billing/usage.md (2026-12-08)
- https://docs.devin.ai/desktop/accounts/usage.md (2026-12-08)
- https://web.archive.org/web/20251210150424/https://devin.ai/pricing (snapshot 2025-12-10)
- https://docs.devin.ai/get-started/devin-intro.md (2026-12-08)
- https://docs.devin.ai/cli/index.md (2026-12-08)
- https://docs.devin.ai/cli/models.md (2026-12-08)
- https://docs.devin.ai/llms.txt (2026-12-08)
