---
title: Inngest
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source SDK and server (licence not re-read); Inngest Cloud is proprietary
maturity: GA; Sandbox and Agent Evals appear as new docs sections (docs read 2026-12-08, no maturity label seen)
vendor: inngest
l6_test: boundary
---
# Inngest
Inngest is an event-driven durable-execution platform. You write functions in your own code (TypeScript and other SDK languages) and wrap work in steps; Inngest runs each step, saves its result, and retries from the step that failed. Inngest Cloud (run by Inngest) triggers and tracks your functions, which execute on your own hosting. It is NOT an agent platform that hosts agent definitions: its docs present "durable agents" as agent loops written as ordinary durable functions. Its separate AgentKit library is an L3 framework by the same vendor; it was not read for this page.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md) (generic durable execution, plus isolated Sandboxes)
- Runs on: your own servers or serverless hosts (functions); Inngest Cloud or a self-run server for orchestration
- Used by: agents built with any L3 framework
- Alternatives (same layer): [Temporal](temporal.md), Trigger.dev, Restate; sandboxes: [E2B](e2b.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | not met | "Inngest is the platform for building durable workflows and agents ... Write functions in your existing code and add steps"; an agent is a function | https://www.inngest.com/docs (2026-12-08) |
| T2 agent lifecycle as service resource | not met | Docs index shows functions, events, endpoints; no agent create/version/delete resource | https://www.inngest.com/docs (2026-12-08) |
| T3 agent-ops facility beyond inference | met (generic) | traces, isolated Sandboxes (microVMs), Agent Evals (outcome scores per run and experiment variant), live updates streaming | https://www.inngest.com/docs (2026-12-08) |

Verdict: boundary, L5 (generic durable execution with agent-oriented extras; agents are not managed resources).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Your own functions (code) served from your infrastructure; Inngest calls them over HTTP | VERIFIED (docs summary) | https://www.inngest.com/docs (2026-12-08) |
| Durability | Each step result saved and retried individually; durable endpoints and durable workflows listed | VERIFIED | https://www.inngest.com/docs (2026-12-08) |
| Agent features | "Run agent loops that call tools, wait for people, and survive failures"; Sandboxes run code in isolated microVMs as part of a durable run | VERIFIED | https://www.inngest.com/docs (2026-12-08) |
| Agent evals | Outcome scores linked to runs and experiment variants (A/B tests) | VERIFIED | https://www.inngest.com/docs (2026-12-08) |
| Observability | One trace across steps, sandbox and live updates | VERIFIED | https://www.inngest.com/docs (2026-12-08) |
| Pricing unit | Executions and concurrent steps per plan: Free 50k executions, 5 concurrent steps; Pro 1M executions plus add-on, 100+ concurrent; next tier 10M executions, 500 concurrent; Enterprise custom. Sandbox compute billed per hour (e.g. 1 vCPU / 1 GB $0.0504/hr) | VERIFIED | https://www.inngest.com/pricing (2026-12-08) |
| Identity, MCP, A2A, regions | Not read: unknown | UNVERIFIED | - |

## Limits and gotchas
- Plan tiers and per-execution add-on prices were only partly read; check the pricing page before costing.
- Your function code, not Inngest, runs the agent loop and calls models.
- Pricing page markup extracted poorly; some numbers (the per-unit $0.000011 and $0.0396 rows) were not attributed to a labelled unit and are omitted.

## Run it locally?
Yes. The docs say "Start locally, and move to Cloud when you're ready", and describe Local Development to run and inspect functions on your machine.

## Pricing
Checked 2026-12-08 · pricing page: https://www.inngest.com/pricing. Self-host: the pricing FAQ says "Inngest is open-source and can be self-hosted"; the repo LICENSE.md header reads "Server Side Public License, Version 1.0" with an "Apache 2.0 Future License" (https://github.com/inngest/inngest/blob/main/LICENSE.md, via GitHub API, 2026-12-08) - SSPL restricts offering it as a service, which acts like a price.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Execution | "A single durable function run or step execution": "metered per function run and per step inside that run. A function with 5 step.run() calls uses 6 executions total" (formula on page: runs × (steps + 1)) | Pro: "1m/mo included then $50 per 1m"; Business: "10m/mo included then $25 per 1m"; FAQ: Pro overage "tiered rates that decrease as volume grows (from $0.000050 down to $0.000015 per execution)" | Free: "50k /mo included"; Free has "no metered overage - execution pauses once you hit the free quota" | VERIFIED | https://www.inngest.com/pricing, 2026-12-08 |
| Concurrent steps | Parallel step capacity | Free 5 included; Pro "100 included then $25 per 25"; Business "500 included" | per block of 25 | VERIFIED | https://www.inngest.com/pricing, 2026-12-08 |
| Platform fee | Plan | Free $0; Pro "$99 /mo" (starting at); Business "$499 /mo" (starting at); Enterprise "Custom" ("Contact us") | monthly | VERIFIED | https://www.inngest.com/pricing, 2026-12-08 |
| Seat | Team member | Free 5; Pro "15 then $10/seat"; Business "30 then $10/seat" | per seat per month | VERIFIED | https://www.inngest.com/pricing, 2026-12-08 |
| Events ingested | Events received/processed | Free "500k/mo included"; Pro "5m/mo included then $0.5 per 1m"; Business "50m/mo included" | event size 256 KiB (Free) / 3 MiB (Pro, Business) | VERIFIED | https://www.inngest.com/pricing, 2026-12-08 |
| Span data ingested (observability) | Trace span data | Free "500 MB included"; Pro "5GB span data + overages"; Business "25GB span data + overages" (overage rate not on page) | per GB | VERIFIED (included) / UNVERIFIED (overage rate) | https://www.inngest.com/pricing, 2026-12-08 |
| Scores | Evaluation scores ingested (Agent Evals) | Free "10K included"; Pro "50K included then $1.50 per 1K"; Business "250K included" | per score | VERIFIED | https://www.inngest.com/pricing, 2026-12-08 |
| Sandbox compute and memory | Isolated code-execution environments (open beta) | "1 vCPU Compute $0.000011 / second ($0.0396 / hour)"; "1 GB Memory $0.000003 / second ($0.0108 / hour)" | "Billed per second for vCPU and memory"; 1-16 vCPU, 1-128 GB; 1 vCPU + 1 GB = $0.0504/hr | VERIFIED | https://www.inngest.com/pricing, 2026-12-08 |
**Modifiers:** Volume: Business execution rate $25 per 1m vs Pro $50 per 1m. Workers: Free 3, Pro "20 workers + add-on", Business "100 workers + add-on" (add-on price not shown); serverless workers unlimited on all plans. No batch/cache/region modifier found.
**Free tier and credits:** Free $0, no credit card: 50k executions, 5 concurrent steps, 5 seats, 500k events, 500 MB span data, 10K scores, 24-hour trace history, 30-day max run length.
**Tier gates:** HIPAA BAA is an "Add-on" on Pro and Business ("HIPAA included" on Enterprise); "Advanced observability" (Datadog integration) "$300" add-on on Pro/Business; SAML, RBAC, audit trails, trace and log exports, dedicated Slack channel and account management: Enterprise only. Trace history 24 hours / 7 / 14 / 90 days (Free / Pro / Business / Enterprise). Max run length 30 / 90 / 366 days / custom. Metrics granularity 30 / 15 / 1 / 1 minutes.
**Limits that act like prices:** Free plan hard stop: execution "pauses once you hit the free quota, and you'll need to upgrade to resume." Concurrency (5 / 100 / 500 steps) caps throughput; each other dimension "has its own separate limits and overage rates" and "your bill can vary if usage spikes on any one of them". Realtime connections 50 / 1000 / 5000; realtime messages 250k / 1m / 5m per day. Queue depth 100k / 1m / 10m.
**Idle / hidden costs:** Step count drives the bill: "count steps, not just runs"; "A multi-step AI agent with tool calls, retries, or sub-agent handoffs can use significantly more — often 10+ executions per run." Sandboxes bill per second while running (max duration 24 hours). Seats beyond the included count at $10 each.
**Price history (last 12 months):** CONFIRMED change (VERIFIED-ARCHIVE, raw snapshots of https://www.inngest.com/pricing read with plan names in context; supersedes the earlier "probable" note):
- 2025-12-05 baseline | Hobby "Always $0 /mo", 50k executions /mo; "Pro ... Starting at $75 /mo", "1m /mo included then $50 per 1m" executions, concurrency "100 included then $25 per 25", users "15 then $10/user", workers "20 then $10/worker", events "5m/mo included then $0.5 per 1m"; no Business plan, no Scores / observability meters | http://web.archive.org/web/20251205053732/https://www.inngest.com/pricing
- 2026-05-07 and 2026-06-06 | no change in the rates read: Pro "Starting at $75 /mo", "1M included up to 20M add-on", "then $50 per 1m", "$25 per 25", "$10/user", "$10/worker", events "$0.5 per 1m" | http://web.archive.org/web/20260507011606/https://www.inngest.com/pricing , http://web.archive.org/web/20260606102026/https://www.inngest.com/pricing
- between 2026-06-06 and 2026-09-09 | Pro $75/mo -> "Starting at $99/mo" (confirmed: Pro plan, $75 -> $99); Pro executions overage line "then $50 per 1m" replaced by "1M executions included, Pay as you go up to 20M" (rate not printed in the snapshot); workers "then $10/worker" -> "then $10 per 10 workers"; Hobby events 100k -> "500k/mo included"; new observability meters: "500 MB included / 5 GB included then $3/GB" and Scores "10K included / 50K included then $1.50 per 1K"; concurrency $25 per 25, users $10/user, events $0.5 per 1m unchanged | http://web.archive.org/web/20260909154554/https://www.inngest.com/pricing
- Business "$499 /mo" is not present in any of the four snapshots (the 2026-09-09 snapshot lists Hobby / Pro / Enterprise only), so that plan was added after 2026-09-09 (date unknown); the "$10/seat" wording on today's page versus "$10/user" in the snapshots was also not dated.

## Sources
- https://www.inngest.com/docs (VERIFIED, 2026-12-08)
- https://www.inngest.com/pricing (VERIFIED, 2026-12-08; read text + FAQ)
- https://github.com/inngest/inngest/blob/main/LICENSE.md (header via GitHub API, 2026-12-08)
- https://www.inngest.com/pricing (VERIFIED, 2026-12-08)
- https://www.inngest.com/docs/llms.txt returned 404 (UNVERIFIED)
- Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251205053732/https://www.inngest.com/pricing ; http://web.archive.org/web/20260507011606/https://www.inngest.com/pricing ; http://web.archive.org/web/20260606102026/https://www.inngest.com/pricing ; http://web.archive.org/web/20260909154554/https://www.inngest.com/pricing
