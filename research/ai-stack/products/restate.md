---
title: Restate
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source server (vendor says "permissive license that allows production use"; exact licence not read); Restate Cloud is proprietary
maturity: GA; Restate Harness announced on the pricing page (read 2026-12-08)
vendor: restate
l6_test: boundary
---
# Restate
Restate is a durable-execution runtime. You write handlers and workflows in an SDK (the docs show TypeScript examples); the Restate server journals each step (`ctx.run`, RPC, state access, durable sleep, awakeables) and resumes after failures. The docs position it as "a durable runtime for AI agents, workflows, and backend services". It runs as an open-source server you host, as Restate Cloud (managed by Restate), or as BYOC (managed by Restate inside your cloud account). It is NOT a model host or an agent-definition store: agents are code in handlers. A separate open-source TypeScript "Restate Harness" for agents is mentioned but its docs were not read.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md) (generic durable execution with agent-oriented docs)
- Runs on: your servers or Kubernetes (self-host), Restate Cloud regions, or your own cloud account (BYOC)
- Used by (above): agent SDKs that the docs say you keep: [Vercel AI SDK](vercel-ai-sdk.md), [OpenAI Agents SDK](openai-agents-sdk.md), Google ADK, [Pydantic AI](pydantic-ai.md), [LangChain](langchain.md)
- Alternatives (same layer): [Temporal](temporal.md), [Inngest](inngest.md), [Trigger.dev](trigger-dev.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | not met | Runtime serves "AI agents, workflows, and backend services" alike; "The sessions, sub-agents, workflows, and schedules around your agent run on Restate too" | https://docs.restate.dev/ (2026-12-08) |
| T2 agent lifecycle as service resource | not met | Docs index shows services and handlers you register; no agent create/version resource found | https://docs.restate.dev/ (2026-12-08) |
| T3 agent-ops facility beyond inference | unresolved | Durable steps, human approval waits (awakeables), steering/stopping a run mid-run, schedules; tracing details not read | https://docs.restate.dev/ (2026-12-08) |

Verdict: boundary, L5 (generic durable runtime; agent support is guidance and a separate harness).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Your handler/service code (HTTP endpoint) registered with the Restate server | VERIFIED (docs summary) | https://docs.restate.dev/ (2026-12-08) |
| Frameworks accepted | Keep Vercel AI SDK, OpenAI Agents SDK, Google ADK, Pydantic AI, or LangChain; make steps durable | VERIFIED | https://docs.restate.dev/ (2026-12-08) |
| Durability | Journals model, tool and API calls; resumes from last step; exactly-once communication between services | VERIFIED | https://docs.restate.dev/ (2026-12-08) |
| Long-running / scheduling | Waits for days on approvals, webhooks, signals, timers without a running process; scheduled recurring agent runs | VERIFIED | https://docs.restate.dev/ (2026-12-08) |
| Memory / state | Per-key durable state via ctx.set/ctx.get; no agent memory product | VERIFIED | https://www.restate.dev/pricing (2026-12-08) |
| Hosting options | Restate Cloud (SaaS), BYOC (managed in your VPC), self-hosted | VERIFIED | https://docs.restate.dev/ , https://www.restate.dev/pricing (2026-12-08) |
| Pricing unit | Durable actions (invocation, completion, ctx.run step, awakeable, durable sleep, RPC, promise, state access); one extra action per started 64 KiB of payload; Free plan 100k actions/month; paid-tier rates not read | VERIFIED | https://www.restate.dev/pricing (2026-12-08) |
| Identity, MCP, A2A, observability, regions | Not read: unknown | UNVERIFIED | - |

## Limits and gotchas
- Cloud throughput is rate-limited per plan, with overage billed past included actions.
- Each step counts as an action, so fine-grained durability inside an agent loop raises the bill.
- Paid-tier prices were not captured in the page text extraction.
- Maturity of Restate Harness: unknown.

## Run it locally?
Yes. The server is open source and free to self-host per the pricing FAQ.

## Pricing
Checked 2026-12-08 · pricing page: https://restate.dev/pricing (read on 2026-12-08; the paid-plan price table is not in the page text I could retrieve - it appears to be rendered by script; the Wayback copy of 2026-11-20 has the same text). Self-hosted server: licence is Business Source License 1.1, licensor Restate Software, Inc. / Restate GmbH; Additional Use Grant: "you may not use the Licensed Work for a Public Restate Platform Service" - a managed service letting third parties register and invoke their own deployments (https://github.com/restatedev/restate LICENSE via GitHub API, 2026-12-08). That restriction acts like a price for anyone reselling it; internal production use is allowed. The pricing FAQ calls it "open source under a permissive license that allows production use" (note: BSL is source-available, not OSI open source; BSL change-date terms not read).
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Durable action | "Durable actions are the basic unit of accounting in Restate Cloud": function invocation (initial call), function completion (return), each `ctx.run(...)` step, `ctx.awakeable()` / `ctx.resolveAwakeable()`, `ctx.sleep()`, RPC/message (`ctx.client()`, `ctx.sendClient()`), `ctx.promise()`, state `ctx.set()` / `ctx.get()` | Free plan: "100k durable actions per month". Paid plans: "usage beyond that is billed per million, with volume discounts on higher tiers" - $ amounts not shown on the retrieved page: UNVERIFIED | "Durable actions that contain data playloads (e.g., steps, RPC, state) consume one action per started 64KiB of data." | VERIFIED (definition, free quota) / UNVERIFIED (price) | https://restate.dev/pricing, 2026-12-08 |
| Plan fees (paid tiers), BYOC | Plan | UNVERIFIED; Enterprise "pricing is fully custom"; BYOC "gets dramatically cheaper at high volume" (no figure) | contact sales | UNVERIFIED | https://restate.dev/pricing, 2026-12-08 |
**Modifiers:** Payload size: each started 64 KiB of data in a step/RPC/state op adds one action (a 200 KiB step = 4 actions). Volume discounts on higher tiers (rates not retrieved). BYOC deployment into your own cloud account/VPC (Restate-operated, priced separately, not retrieved).
**Free tier and credits:** Free plan: "100k durable actions per month with community support ... No credit card required."
**Tier gates:** "Storage and retention scale with your plan as well" (values not retrieved). Enterprise "fully custom". Startups: "Yes — higher tiers include volume discounts ... If you're a startup or expect high volume, get in touch."
**Limits that act like prices:** "Throughput is rate-limited per plan, with burst headroom. Actions above your included amount are billed as overage at the rates shown above." (the rates referred to are not in the retrieved text.)
**Idle / hidden costs:** Every `ctx.set()` / `ctx.get()` state access, sleep, awakeable and RPC is an action, so state-heavy or chatty handlers cost more than step count suggests. Durable sleep is itself an action; the page does not say sleeping time is billed.
**Price history (last 12 months):** not determined. Wayback 2026-11-20 page text identical for the FAQ/definition sections (header banner changed from "$20M Series A" to "Restate Harness"); no price table seen in either. https://web.archive.org/web/20261120175949/https://restate.dev/pricing

## Sources
- https://docs.restate.dev/ (VERIFIED, 2026-12-08)
- https://restate.dev/pricing (VERIFIED for text quoted, 2026-12-08); https://web.archive.org/web/20261120175949/https://restate.dev/pricing (VERIFIED-ARCHIVE)
- https://github.com/restatedev/restate (LICENSE, BSL 1.1, via GitHub API 2026-12-08)
- https://www.restate.dev/pricing (VERIFIED, 2026-12-08)
