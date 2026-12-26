---
title: CrewAI AMP (Agent Management Platform)
layer: L6
also_layers: []
role: managed-platform
operated_by: hybrid
license: proprietary platform; the CrewAI framework is open-source
maturity: Live product, current docs and pricing read 2026-12-08 (docs.crewai.com, www.crewai.com/pricing)
vendor: CrewAI
l6_test: met
---
# CrewAI AMP (Agent Management Platform)
CrewAI AMP is the commercial platform from CrewAI Inc. to build, deploy, operate and govern Crews and Flows in production. Every Crew or Flow you deploy becomes an "automation" with its own API, triggers, traces and access rules. CrewAI runs it on CrewAI cloud; the pricing page also lists deployment in the customer's own VPC or infrastructure. It is NOT the open-source CrewAI framework ([CrewAI](crewai.md), L3), which you can run without it.

Naming: the hosted product was called CrewAI Enterprise; the rename to AMP is reported as October 2025 in third-party sources (SECONDARY, one search summary; no primary dated notice read). Today the docs say "CrewAI AMP (Agent Management Platform)" and the pricing page's tier is labelled "Enterprise". Slug kept as crewai-amp.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: CrewAI cloud, or customer VPC / own infrastructure (Enterprise)
- Deploys: Crews and Flows built with the [CrewAI](crewai.md) framework or in the no-code Studio
- Speaks: REST API, webhooks, MCP export, A2A (docs page "A2A on AMP"; content not read)
- Alternatives (same layer): [LangSmith Deployment](langgraph-platform.md), [Bedrock AgentCore](bedrock-agentcore.md), [Letta Cloud](letta-cloud.md)

## L6 test
Applies to the managed AMP offering.

| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "AMP extends the open-source CrewAI framework with managed infrastructure"; automations are "managed, run, and monitored" in one place; pricing page lists automatic scaling and dedicated VPC deployment | https://docs.crewai.com/en/enterprise/introduction , https://www.crewai.com/pricing (2026-12-08) |
| T2 agent lifecycle as service resource | met | "Deploy from GitHub, any Git provider, a ZIP upload, or the CrewAI CLI"; "Start it with a trigger or the REST API" (Kickoff Crew); deployment history | https://docs.crewai.com/en/enterprise/introduction , https://www.crewai.com/pricing (2026-12-08) |
| T3 agent-ops facility beyond inference | met | Traces ("every execution step by step, with LLM calls, tool use, and tokens"), RBAC, secrets manager, PII redaction | https://docs.crewai.com/en/enterprise/introduction (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Code project (Crew or Flow) from GitHub/Git/ZIP/CLI, or a Crew/Flow built in Studio without code | VERIFIED | https://docs.crewai.com/en/enterprise/introduction (2026-12-08) |
| Frameworks accepted | CrewAI Crews and Flows; other frameworks not listed: unknown | VERIFIED (partial) | https://docs.crewai.com/en/enterprise/introduction (2026-12-08) |
| Invocation | REST API, schedule (cron), app-event triggers, webhook streaming of execution events | VERIFIED | https://docs.crewai.com/en/enterprise/introduction , https://www.crewai.com/pricing (2026-12-08) |
| Session isolation / memory | Not documented on the pages read: unknown | UNVERIFIED | https://docs.crewai.com/en/enterprise/introduction (2026-12-08) |
| Identity / auth | RBAC per automation, tool and connection; SSO (Entra, Okta), workload identity (Enterprise); secrets from AWS/GCP/Azure | VERIFIED | https://docs.crewai.com/en/enterprise/introduction , https://www.crewai.com/pricing (2026-12-08) |
| Tool gateway / MCP | Tools and integrations (Slack, Gmail, Salesforce...); "Export as MCP server" listed on both plans | VERIFIED | https://www.crewai.com/pricing (2026-12-08) |
| Observability | Traces, OpenTelemetry, usage dashboard, token counts, Agent Control Plane (fleet health, cost limits) | VERIFIED | https://www.crewai.com/pricing (2026-12-08) |
| Pricing unit | Workflow executions per month: Basic free, 2 automations, 50 executions (hard maximum 50); Enterprise custom, executions "sized to workflow", flexible overage | VERIFIED | https://www.crewai.com/pricing (2026-12-08) |
| Regions / cloud vs on-prem | CrewAI cloud; dedicated VPC "CrewAI or customer"; named regions: unknown. A "Factory" self-hosted name was not found in the pages read | VERIFIED (partial) | https://www.crewai.com/pricing (2026-12-08) |

## Limits and gotchas
- Free plan: 50 executions/month and 2 automations, no overage.
- Third-party pages quote other tiers (a $25 Professional plan, large execution counts); the official pricing page lists only Basic and Enterprise, so treat those as outdated or unverified.
- Enterprise price is not published.
- What counts as one "execution" is not defined on the pages read.

## Run it locally?
The CrewAI framework runs locally; AMP itself is a hosted platform. Enterprise deployment into your own VPC or infrastructure is stated on the pricing page, but its mechanics were not read.

## Pricing
Checked 2026-12-08 · pricing page: https://www.crewai.com/pricing. Region: not stated (CrewAI cloud, USD). The current page lists only two plans: Basic (free) and Enterprise ("Custom"; contact sales). The framework itself is open source (CrewAI, MIT licence per the project repo, not re-checked today); the hosted platform is priced as below.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Workflow executions | one run of a deployed Crew/Flow (vendor does not define "execution") | Basic: "Included executions 50", "Maximum executions 50"; Enterprise: "Included executions: Sized to workflow", "Additional executions: Flexible overage" (price not published, contact sales) | per execution per month | VERIFIED | pricing page |
| Automations | deployed workflows | Basic "2"; Enterprise "Custom" | per account | VERIFIED | pricing page |
| Seats | users | not shown on the current page (the Jan 2026 archive showed Seats 1 / 2 / Unlimited) | n/a | VERIFIED-ARCHIVE | Wayback 20260119 |
| Model tokens | inference | no token price or markup on the page; "LLM management" feature listed on both plans; whether tokens are bundled or BYO key: not stated | n/a | UNVERIFIED | pricing page |
| Traces, token count, usage dashboard | observability | listed "Yes" on both plans, no per-trace price | n/a | VERIFIED (no price shown) | pricing page |
| Runtime / vCPU / memory / tool calls / storage | compute | no such meter published | n/a | UNVERIFIED (absence) | pricing page |

**Modifiers:** none published. Overage on Enterprise: "Flexible overage" (custom).
**Free tier and credits:** Basic "Free": "50 workflow executions/month", 2 automations. No expiry stated; no credits stated.
**Tier gates:** Enterprise only: enterprise connectors, Dedicated VPC, NAT, SSO (MS Entra, Okta), RBAC, dedicated / Slack / Teams support, on-site support, training, onboarding; deploy in "CrewAI cloud, your own VPC, or your own infrastructure" ("Infrastructure: CrewAI cloud | CrewAI or customer").
**Limits that act like prices:** Basic hard cap: "Maximum executions 50" (no overage possible: "Additional executions: —"). Enterprise maximum: "Custom".
**Idle / hidden costs:** No idle or uptime meter published; billing is per execution, so an idle deployment appears free on Basic. Enterprise contract terms unknown. What counts as an execution (a Crew kickoff, a Flow run, a scheduled run, a retry): not defined (UNVERIFIED).
**Price history (last 12 months):** 2026-01-19 snapshot (http://web.archive.org/web/20260119213230/https://www.crewai.com/pricing) showed three plans: Basic free (50 executions, 1 seat); "Professional $25/month" ("100 included workflow executions/month", "$0.50 per additional workflow execution", 2 seats, unlimited maximum executions); Enterprise ("Up to 30,000" included executions, $0.50 per additional execution, unlimited seats). By 2026-12-08 the Professional plan and the published $0.50 overage are gone; Enterprise became "Custom". Exact date of change: not found (VERIFIED-ARCHIVE for the January state only).

**Scenarios** (tokens BYO assumed, Claude Sonnet 5.5 as read 2026-12-08: $2 in / $10 out / $0.10 cache-read per MTok, see [Claude Managed Agents](claude-managed-agents.md); CALCULATED):
- S1: tokens 60,000×$2/1M + 8,000×$10/1M = $0.20. Platform: 1 execution inside Basic's free 50 = $0 (assuming a session is one execution). Runtime/idle: no meter. Total $0.20 (same for active-only and wall-clock). Web-search line: n/a (no priced search tool).
- S2: 500k×$2/1M + 500k×$0.10/1M + 100k×$10/1M = $2.05; platform n/a (no retrieval meter).
- S3: n/a on the published plans. 6,000 executions/month exceeds Basic's hard maximum of 50 (name needed: Enterprise, "contact sales"). Tokens alone: 360M×$2/1M + 48M×$10/1M = $1,200. For reference only, the retired January 2026 Professional plan would have been $25 + (6,000 − 100)×$0.50 = $2,975 (VERIFIED-ARCHIVE rates, not offered today).
- S4: n/a (no seat price published; needs Enterprise for the S3 part). Tokens alone: 20M×$2/1M + 2M×$10/1M = $60.

## Sources
- https://www.crewai.com/pricing (VERIFIED, 2026-12-08; Pricing section)
- http://web.archive.org/web/20260119213230/https://www.crewai.com/pricing (Wayback, price history)
- https://docs.crewai.com/en/enterprise/introduction (VERIFIED, 2026-12-08)
- https://www.crewai.com/pricing (VERIFIED, 2026-12-08)
- https://docs.crewai.com/llms.txt (fetched; no rename text found, 2026-12-08)
- Web search summary on rename and old tiers (SECONDARY, 2026-12-08)
