---
title: Trigger.dev
layer: L5
also_layers: [L3]
role: supporting-service
operated_by: hybrid
license: open-source core (Apache-2.0 per vendor docs); Trigger.dev Cloud is a paid service
maturity: GA; docs and pricing read 2026-12-08 (trigger.dev/docs, trigger.dev/pricing)
vendor: trigger-dev
l6_test: unresolved
---
# Trigger.dev
Trigger.dev is an open-source platform for running durable background tasks, workflows and AI agents written in TypeScript. You write tasks in your own codebase, deploy them with the CLI, and Trigger.dev Cloud (run by Trigger.dev) executes them on managed workers with retries, queues, waits, tracing and no execution timeout; or you self-host with Docker Compose or Kubernetes. It is NOT a model provider and does not host agents defined by configuration: an agent is TypeScript code you deploy. Its `chat.agent` helper and Sessions are agent-specific features on top of the generic task runtime.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md) (durable execution), with an L3 agent helper (`chat.agent`, built on the AI SDK; see [Vercel AI SDK](vercel-ai-sdk.md))
- Runs on: managed workers on Trigger.dev Cloud, or your Docker/Kubernetes cluster
- Speaks: MCP server for coding assistants ([MCP](mcp.md)), webhooks, Realtime streams
- Alternatives (same layer): [Temporal](temporal.md), [Inngest](inngest.md), Restate

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | unresolved | Docs: "platform for building and running durable AI agents and workflows"; "A chat.agent runs each conversation as one durable task", but the runtime is the general task runner | https://trigger.dev/docs (2026-12-08) |
| T2 agent lifecycle as service resource | unresolved | Deploy via CLI with versioning, atomic deployments and preview branches (docs index); agents are tasks with an `id`; no separate agent resource API read | https://trigger.dev/docs (2026-12-08) |
| T3 agent-ops facility beyond inference | met | Sessions ("each conversation's durable state and two-way stream"), human-in-the-loop approval, tracing, Realtime streams | https://trigger.dev/docs (2026-12-08) |

Verdict: boundary, L5 (durable task runtime; closest of the durable-execution products to L6, but T1 and T2 lack agent-specific service evidence). Re-test if an agent resource API appears.

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | TypeScript tasks and agents (code bundled from your trigger folder) via CLI; versioned, atomic deployments | VERIFIED | https://trigger.dev/docs (2026-12-08) |
| Frameworks accepted | `chat.agent` with AI SDK `useChat` on the frontend; any TypeScript code in a task | VERIFIED | https://trigger.dev/docs (2026-12-08) |
| Session isolation / memory | Sessions hold a conversation's durable state across runs; long-term memory store: unknown | VERIFIED (index) | https://trigger.dev/docs (2026-12-08) |
| Identity / auth | API keys, OIDC listed; agent identity: unknown | VERIFIED (index) | https://trigger.dev/docs (2026-12-08) |
| Observability | Logs, tracing and metrics, dashboards, alerts, replay, bulk actions | VERIFIED | https://trigger.dev/docs (2026-12-08) |
| Tool gateway / A2A | Typed tools declared on the agent; approvals. No A2A found: unknown | VERIFIED (partial) | https://trigger.dev/docs (2026-12-08) |
| Pricing unit | Per run: invocation cost per run plus compute per second by machine size (example: 10 s on a mid machine at $0.0000338/s plus $0.000025 per run = $0.000363); Free $0 with $5/month credits and 20 concurrent runs; paid tiers $10/month (50 concurrent) and $50/month (200+ concurrent, extras per seat/branch/dashboard) | VERIFIED | https://trigger.dev/pricing (2026-12-08) |
| Self-hosting | Docker Compose, Kubernetes | VERIFIED (index) | https://trigger.dev/docs (2026-12-08) |

## Limits and gotchas
- Runs have no execution timeout by default, but you can set `maxDuration`; DEV runs are not charged.
- Per-machine prices appear in the pricing page as a table whose size labels were not preserved in the extraction; only the one worked example is quoted.
- Regions: unknown.
- Self-hosted deployments run without Cloud's managed workers; feature parity not read.

## Run it locally?
Yes: self-hosting docs cover Docker Compose and Kubernetes; the quick start runs tasks locally in a DEV environment.

## Pricing
Checked 2026-12-08 · pricing page: https://trigger.dev/pricing. Open source: "Trigger.dev is open source using the Apache 2.0 license" and self-hostable (pricing FAQ); the rest prices Trigger.dev Cloud.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Compute seconds by machine size | Seconds a task is executing on managed workers ("You are only charged when your tasks are executing.") | Micro (0.25 vCPU / 0.25 GB) $0.0000169 / sec; Small 1x (0.5 / 0.5, "Default") $0.0000338 / sec; Small 2x (1 / 1) $0.0000675 / sec; Medium 1x (1 / 2) $0.0000850 / sec; Medium 2x (2 / 4) $0.0001700 / sec; Large 1x (4 / 8) $0.0003400 / sec; Large 2x (8 / 16) $0.0006800 / sec | Per second | VERIFIED | https://trigger.dev/pricing, 2026-12-08 |
| Run invocation | Every run that starts executing on managed workers | "$0.000025 ($0.25 per 10,000 runs)" | per run; "Runs in the DEV environment are not charged for." | VERIFIED | https://trigger.dev/pricing, 2026-12-08 |
| Plan fee | Plan | Free $0; Hobby "$10/month"; Pro "$50/month"; Enterprise "Custom" | monthly | VERIFIED | https://trigger.dev/pricing, 2026-12-08 |
| Concurrent runs | Runs executing at once | Free 20; Hobby 50; Pro "200 + Then $10/month per 50" | "Concurrency limits ... only apply when code is executing." | VERIFIED | https://trigger.dev/pricing, 2026-12-08 |
| Seats / branches / dashboards / schedules / Realtime connections | Pro add-ons | Pro: "25 + team members Then $20/month per seat"; "20 + preview branches Then $10/month per branch"; "5 + custom dashboards Then $10/month per dashboard"; "1000 + schedules Then $10/month per 1,000"; "1000 + concurrent Realtime connections Then $10/month per 1,000" | monthly | VERIFIED | https://trigger.dev/pricing, 2026-12-08 |
**Modifiers:** Machine size is the compute multiplier (Micro to Large 2x: 40x range). Waits: "When waiting for a time period (wait.for or wait.until), a wait longer than 5 seconds does not count towards compute usage at all, and a wait of 5 seconds or less is billed in full." Parent tasks waiting on subtasks are checkpointed and "does not count towards compute usage." No batch/region modifier found. Enterprise: "Custom discounts".
**Free tier and credits:** Free: "$5 / month free credits", 20 concurrent runs, 5 team members, 1-day log retention, no credit card. Hobby includes "$10 / month credits included"; Pro "$50 / month credits included" (monthly credits; rollover not stated). Free plan: "Once those credits are used, you'll need to upgrade to keep running tasks"; paid plans "keep running and compute past your included credits is billed".
**Tier gates:** Log retention 1 / 7 / 30 days (Free / Hobby / Pro); Realtime connections 10 / 150 / 1000+; schedules 10 / 100 / 1000+; Free has no preview branches or custom dashboards; Pro: dedicated Slack support, AWS PrivateLink. Enterprise only: RBAC, SSO, SOC 2 report, pen-test report, custom log retention, priority support. HIPAA BAA: "$500/month" add-on on every plan.
**Limits that act like prices:** "All plans are limited to 1,500 API requests per minute, and you can request a higher limit on paid plans." Concurrency bundles of 50 for $10/month beyond Pro's 200. batchTrigger() up to 1,000 tasks per call. Billing alerts at 75%, 90%, 100%, 200%, 500% of a monthly budget (alerts, not hard caps - FAQ does not describe a hard spend cap).
**Idle / hidden costs:** Wall-clock compute is billed even when the task is just waiting on an API or LLM response (only Trigger.dev wait functions and subtask waits are free). Wait of 5 s or less is billed in full. Run invocation fee applies to every run. Long logs/seat/branch add-ons are $10-$20/month each.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://trigger.dev/pricing; the earlier "no server-rendered prices" note was wrong for the raw `id_` snapshots, which do contain the prices). No snapshot exists near 2026-09-08.
- 2025-12-09 baseline | Free "$0 /month", "$5 free monthly usage", 20 concurrent; Hobby "$10 /month", "$10 monthly usage included", 50 concurrent; Pro "$50 /month", "$50 monthly usage included", "200 + concurrent runs Then $10/month per 50", "25 + team members Then $20/month per seat", "20 + preview branches Then $10/month per branch", "1000 + schedules Then $10/month", "500 + concurrent Realtime connections Then $10/month per 100"; compute per second Micro $0.0000169, Small 1x $0.0000338, Small 2x $0.0000675, Medium 1x $0.0000850, Medium 2x $0.0001700, Large 1x $0.0003400; run invocation "$0.000025" (worked example "(10s × $0.0000338) + $0.000025 = $0.000363") | http://web.archive.org/web/20251209111736/https://trigger.dev/pricing
- between 2025-12-09 and 2026-03-07 | Pro Realtime add-on "Then $10/month per 100" -> "Then $10/month per 1,000" (included 500 unchanged); new Pro add-on "5 + custom dashboards Then $10/month per dashboard"; schedules "Then $10/month per 1,000" now explicit; environments renamed "Dev, Staging and Prod" -> "Dev, Preview and Prod"; "30 day log retention" shown; plan fees, credits, concurrency add-on, seats, branches and all compute / invocation rates unchanged | http://web.archive.org/web/20260307192416/https://trigger.dev/pricing
- between 2026-03-07 and 2026-06-15 | wording "$5 free monthly usage" -> "$5 / month free credits" (Hobby "$10 / month credits included", Pro "$50 / month credits included"); new "HIPAA BAA add-on" and "AWS PrivateLink" lines (no price text read); all dollar rates unchanged | http://web.archive.org/web/20260615232008/https://trigger.dev/pricing
- between 2026-06-15 and 2026-12-08 | Pro included Realtime connections "500 +" -> "1000 +" (today's page), Realtime add-on stays $10/month per 1,000; no snapshot between these dates, so the date of the change is unknown | today's page vs the 2026-06-15 snapshot above

## Sources
- https://trigger.dev/docs (VERIFIED, 2026-12-08)
- https://trigger.dev/pricing (VERIFIED, 2026-12-08)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251209111736/https://trigger.dev/pricing ; http://web.archive.org/web/20260307192416/https://trigger.dev/pricing ; http://web.archive.org/web/20260615232008/https://trigger.dev/pricing
