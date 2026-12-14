---
title: Temporal
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source server (licence not re-read this session) plus proprietary Temporal Cloud
maturity: GA; AI integrations partly Preview (pricing page, accessed 2026-12-08)
vendor: temporal-technologies
l6_test: boundary
---
# Temporal
Temporal is a durable-execution platform: you write Workflows and Activities in an SDK (Go, Java, Python, TypeScript, .NET, PHP, Ruby, Rust), and Temporal persists each step's event history so a Workflow resumes after crashes or deploys. It runs as an open-source server you operate yourself, or as Temporal Cloud, which Temporal Technologies operates; your Workers always run in your own infrastructure (Serverless Worker support is listed). It is NOT an agent platform: a Workflow is generic code, and Temporal has no concept of an agent resource, model, or session. Agents are built on it by running LLM and tool calls as durable Activities.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md) (generic durable execution; boundary with L6 explained below)
- Runs on: Kubernetes or VMs (self-hosted) or Temporal Cloud; Workers on your compute
- Used by (above): L3 SDKs through integrations: [OpenAI Agents SDK](openai-agents-sdk.md), Google ADK, Strands, [Vercel AI SDK](vercel-ai-sdk.md)
- Speaks: its own gRPC API; a durable MCP server recipe exists ([MCP](mcp.md))
- Alternatives (same layer): Inngest, Trigger.dev, Restate (not written up by this researcher); agent-specific: [LangSmith Deployment](langgraph-platform.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | not met | Product described as "Durable Workflow Orchestration"; "Durable AI agents" is a Preview feature line saying OpenAI Agents SDK and Google ADK run LLM and tool calls as durable Activities | https://temporal.io/pricing (2026-12-08) |
| T2 agent lifecycle as service resource | not met | Resources are Workflows, Schedules, Task Queues, Namespaces; no agent create/deploy/version API; Worker Versioning pins Workflows, not agents | https://temporal.io/pricing (2026-12-08) |
| T3 agent-ops facility beyond inference | unresolved | Generic: Signals for human-in-the-loop, Event History, search; no agent memory or agent identity | https://docs.temporal.io/ai-cookbook (2026-12-08) |

Verdict: boundary, L5 (generic durable-execution service; agent support is integrations and recipes on top of generic Workflows).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Worker code (processes polling Task Queues) in your infrastructure; Temporal Cloud/Server holds state, not your code | VERIFIED | https://temporal.io/pricing (2026-12-08) |
| Frameworks accepted | AI cookbook recipes: OpenAI Agents SDK, Google ADK (multi-agent), Strands Agents SDK plugin, Vercel AI SDK, LiteLLM, Claude and OpenAI tool-calling loops | VERIFIED | https://docs.temporal.io/ai-cookbook (2026-12-08) |
| Durability / retries | Automatic retries with backoff, timeouts, heartbeats, durable timers that sleep for months, cron Schedules | VERIFIED | https://temporal.io/pricing (2026-12-08) |
| Human-in-the-loop | Signals, Queries, Updates; cookbook recipe for approval of a durable agent | VERIFIED | https://docs.temporal.io/ai-cookbook (2026-12-08) |
| Tool gateway / MCP | Cookbook "Durable MCP weather server" (a recipe, not a product feature) | VERIFIED | https://docs.temporal.io/ai-cookbook (2026-12-08) |
| Identity / auth | SAML SSO, API keys, service accounts, user roles, audit logging, Private Link; SOC 2 and HIPAA | VERIFIED (vendor page) | https://temporal.io/pricing (2026-12-08) |
| Observability | Workflow history and visibility, search executions, stack traces, reset in batch | VERIFIED | https://temporal.io/pricing (2026-12-08) |
| Pricing unit | Actions (Workflow start, Activity, Timer, Signal, Query, Schedule): from $50 per million, down to $25 per million self-service at volume; Active Storage $0.042/GB-hr; Retained Storage $0.00105/GB-hr; $150 free credits for 90 days; no base fee. Support add-on Business from $500/month | VERIFIED | https://temporal.io/pricing (2026-12-08) |
| SLA | 99.9%, 99.99% with high availability | VERIFIED (vendor) | https://temporal.io/pricing (2026-12-08) |

## Limits and gotchas
- Not an agent runtime: no model calls, memory, agent identity or A2A in the product; you build those in Workflow code.
- Workflow code must be deterministic; LLM and tool calls must be wrapped as Activities (the integrations do this).
- "Durable AI agents" is labelled Preview on the pricing page.
- Cloud regions: unknown (not read).
- Workers run on your compute, so compute cost is separate from Actions.

## Run it locally?
Yes. The server is open-source and a local dev server exists; the cookbook recipes run against it. Exact CLI commands were not re-verified this session.

## Pricing
Checked 2026-12-08 · pricing page: https://temporal.io/pricing (detail: https://docs.temporal.io/cloud/pricing, https://docs.temporal.io/cloud/actions.md). Self-hosted server: open source, no licence fee (licence not re-read); the rest of this section prices Temporal Cloud.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Action | Billable server operations: workflow start, activity scheduled/retried, timer start, signal, query, update, heartbeat reaching the server, child-workflow start (2 Actions), Nexus op, Schedule run (3 Actions), workflow export | "Actions pricing starts at $50 per million Actions ($0.00005 per Action)." Developer: "$50 per million Actions at every volume." Business and up, per month: first 5M $50; next 5M (to 10M) $45; next 10M (to 20M) $40; next 30M (to 50M) $35; next 50M (to 100M) $30; next 100M (to 200M) $25 per million; over 200M "Contact Sales" | Per Action; tiers apply to total monthly account usage. Replay "does not count". Failed workflow start: no Action. Metrics are estimates "can differ by up to 5%" from metering | VERIFIED | https://docs.temporal.io/cloud/pricing ; https://docs.temporal.io/cloud/actions.md, 2026-12-08 |
| Active Storage (GBh) | Event History of open workflows | "$0.042/GBhr Active Storage" | gigabyte-hour: 1 GB stored 1 hour; includes Schedule and batch-job system workflows | VERIFIED | https://temporal.io/pricing ; https://docs.temporal.io/cloud/pricing, 2026-12-08 |
| Retained Storage (GBh) | Event History of closed workflows during the namespace retention period | "$0.00105/GBhr Retained Storage" | same; retention up to "90-day maximum period" on Cloud, set per namespace | VERIFIED | https://docs.temporal.io/cloud/pricing, 2026-12-08 |
| Support plan | Support tier fee | Developer: "No base fee - 10% of Usage Spend" ("Developer support for 10% of usage"); Business: "Greater of $500/mo or 10% of Usage Spend"; Enterprise and Mission Critical: "Priced annually: contact Sales for details" | monthly; partial months prorated to the day | VERIFIED | https://docs.temporal.io/cloud/pricing, 2026-12-08 |
| Included with plan (Business) | Allowance | "2.5M Actions, 2.5 GB Active Storage, 100 GB Retained Storage" per month; Enterprise/Mission Critical: "10M Actions, 10 GB Active Storage, 400 GB Retained Storage" | "Each GB of Active or Retained Storage included with a plan covers 744 GBh"; allocations reset each calendar month | VERIFIED | https://docs.temporal.io/cloud/pricing, 2026-12-08 |
**Modifiers:** Commitments: pre-purchase Temporal Credits ($1 each), discounts by volume (over 200M Actions) and term (1, 2 or 3 years), "A minimum credit purchase equivalent to the first year of your commitment is required"; rollover of unused credits only on same-or-larger renewal, or up to 10% on downsizing. High Availability replica (same-region, multi-region, multi-cloud): "apply a 2x multiplier to the Actions and Storage in the Namespace you are replicating". Fairness: "an additional 0.1 Action is charged per Action in that Namespace during each hour the feature is on", even with no fairness keys. Provisioned Capacity: each TRU beyond the first has a minimum of 360,000 Actions per hour; shortfall is billed as Actions (ns_capacity:tru). Future: egress charge for high cross-cloud data transfer ("Future Pricing Update").
**Free tier and credits:** "Start for free with $150 in credits"; "Free $150 credits for 90 days" (https://temporal.io/pricing); credit card required for sign-up (FAQ entry). Startup-program credits "have an expiry date" stated at sign-up (docs).
**Tier gates:** pricing page: "No features locked behind plan upgrades." Exceptions: SCIM is an add-on "+$500/month" on Developer/Business, included in Enterprise and Mission Critical; 30-min (Enterprise) / 15-min (Mission Critical) 24/7 P0 SLA, private Slack, dedicated platform architect are support-plan features; 99.99% SLA needs HA ("99.9% SLA · 99.99% with HA"). SAML SSO included on all plans.
**Limits that act like prices:** Default namespace action-rate limits; On-Demand capacity "is automatically adjusted based on past usage"; extra throughput needs Provisioned Capacity (TRUs, 500 APS per TRU per docs formula). Cloud retention max 90 days.
**Idle / hidden costs:** Open workflows accrue Active Storage ($0.042/GBh, 40x the retained rate) for as long as they wait; Schedules cost "Schedule Start ... two actions" + 1 workflow start = 3 Actions per run and storage; heartbeats that reach the server are Actions; implicit timers from `condition`/`AwaitWithTimeout` are Actions; HA doubles consumption; Business minimum $500/month.
**Price history (last 12 months):** between 2025-12-10 and 2026-12-08 (exact date not narrowed) | entry plan changed: the Wayback snapshot of 2025-12-10 reads "Get started for free with $1,000 in credits" and "Essentials Starting at $100/mo. ... 1 M Actions 1 GB Active Storage 40 GB Retained Storage"; Business "Starting at $500/mo" with 2.5 M Actions. Today: no Essentials plan; Developer "No base fee - 10% of Usage Spend", free credits "$150" for 90 days; Business unchanged at $500/mo. Action rate $50 per million in both | VERIFIED-ARCHIVE https://web.archive.org/web/20251210045549/https://temporal.io/pricing (read 2026-12-08 by the area lead)

## Sources
- https://docs.temporal.io/cloud/pricing (VERIFIED, 2026-12-08)
- https://docs.temporal.io/cloud/actions.md (VERIFIED, last-updated 2026-10-26, accessed 2026-12-08)
- https://temporal.io/pricing (VERIFIED, 2026-12-08)
- https://docs.temporal.io/ai-cookbook (VERIFIED, 2026-12-08)
- https://docs.temporal.io/ (not fetched separately; UNVERIFIED this session)
