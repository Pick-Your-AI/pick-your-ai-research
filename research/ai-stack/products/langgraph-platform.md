---
title: LangSmith Deployment (formerly LangGraph Platform)
layer: L6
also_layers: []
role: managed-platform
operated_by: hybrid
license: proprietary (managed service); the Agent Server runtime can be self-hosted under a LangSmith license
maturity: GA; usage-based pricing since 2026-10-01 (docs.langchain.com/langsmith/billing, accessed 2026-12-08)
vendor: LangChain
l6_test: met
---
# LangSmith Deployment (formerly LangGraph Platform)
LangSmith Deployment is LangChain's hosting service for agents. You deploy a code project (usually a [LangGraph](langgraph.md) graph) to the LangSmith Agent Server, which exposes it as assistants, threads and runs behind an HTTP API, with durable execution, a task queue, memory store, cron jobs, and MCP and A2A endpoints. LangChain runs it (Cloud), or you run the data plane (hybrid / self-hosted / standalone). It is NOT the LangGraph library (L3, which is the open-source code you write), and NOT LangSmith tracing/evals (L5, [LangSmith](langsmith.md)), though billed under the same account.

Naming: LangGraph Platform was renamed LangSmith Deployment in October 2025 (SECONDARY: LangChain changelog entry; the day is not stated in what I could read). Current docs call the runtime "LangSmith Agent Server" and the hosting "Agent Server hosting"; the product is therefore known under three names. Slug kept as langgraph-platform.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: PostgreSQL + Redis, Kubernetes (self-hosted/hybrid); GCP for Cloud (Serverless not yet on AWS/Azure)
- Deploys: LangGraph graphs and wrapped agents from other frameworks
- Speaks: [MCP](mcp.md), [A2A](a2a.md)
- Alternatives (same layer): [Bedrock AgentCore](bedrock-agentcore.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md)

## L6 test
Applies to the managed offering (Cloud / hybrid); the same Agent Server runtime also self-hosts.

| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | Agent Server is "the runtime for agent workloads, with durable execution, real-time streaming, and horizontal scaling"; queue workers execute the graph code | https://docs.langchain.com/langsmith/deployments , https://docs.langchain.com/langsmith/agent-server (2026-12-08) |
| T2 agent lifecycle as service resource | met | Assistants (configured agents), threads, runs and cron jobs are API resources with documented endpoints; deploy via Cloud/Hybrid control plane | https://docs.langchain.com/langsmith/agent-server (2026-12-08) |
| T3 agent-ops facility beyond inference | met | built-in checkpointed persistence, long-term memory store, tracing to LangSmith, auth, human-in-the-loop pauses, webhooks | https://docs.langchain.com/langsmith/agent-server (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | A code project (Docker image built from your repo, deps in requirements.txt / pyproject.toml / package.json, optional custom Dockerfile, monorepo supported) | VERIFIED | https://docs.langchain.com/langsmith/agent-server (2026-12-08) |
| Frameworks accepted | Framework-agnostic: LangGraph natively; others wrapped via the LangGraph Functional API or a wrap SDK (docs list Google ADK, Strands, Claude Agent SDK, CrewAI, AutoGen) | VERIFIED | https://docs.langchain.com/langsmith/deployments (2026-12-08) |
| Execution model | Assistants = config, threads = state, runs = workloads; durable task queue; each worker runs up to 10 runs concurrently by default | VERIFIED | https://docs.langchain.com/langsmith/agent-server (2026-12-08) |
| Memory | Checkpointer per thread plus a cross-thread Store in PostgreSQL, with TTLs and optional semantic search | VERIFIED | https://docs.langchain.com/langsmith/agent-server (2026-12-08) |
| Scheduling | Cron jobs, webhooks on completion | VERIFIED | https://docs.langchain.com/langsmith/agent-server (2026-12-08) |
| Tool gateway / A2A | Agents exposed over an MCP endpoint and an A2A endpoint | VERIFIED (docs page titles and summary) | https://docs.langchain.com/langsmith/agent-server (2026-12-08) |
| Hosting options | Cloud (LangChain-hosted), Hybrid (LangChain control plane, your data plane), self-hosted with control plane (Enterprise), standalone container without control plane | VERIFIED | https://docs.langchain.com/langsmith/deployments (2026-12-08) |
| Pricing unit | Compute and database resources requested, in LangChain Standard Units (LSU) per vCPU-hour / GiB-hour; Serverless is 0 while scaled down; managed Redis not billed. Cloud hosting needs Plus or Enterprise. Dollar value per LSU: unknown (not read) | VERIFIED | https://docs.langchain.com/langsmith/billing (2026-12-08) |
| Observability / identity | Traces to LangSmith; custom auth; access-policy and grants API | VERIFIED (changelog) | https://changelog.langchain.com/announcements/ann_NXVDQVGqbwBqW (2026-12-08) |

## Limits and gotchas
- Billing changed 2026-10-01: usage-based pricing replaced per-run and uptime pricing. Older articles quoting per-node or per-run prices are out of date.
- Serverless: cold starts, one replica, not yet on AWS or Azure, not for self-hosted/hybrid. Default scale-down is 1 week.
- Deployment type cannot be changed after creation; migrate by copying data.
- Dedicated deployments always bill their minimum runtime (2 API replicas + 1 worker) and database.
- Regions: unknown (not read). Session isolation beyond thread-per-state: unknown.
- Tracing is a separate charge.

## Run it locally?
Yes. The Agent Server can run locally for development (CLI dev server) and as a standalone Docker/Kubernetes deployment with your own PostgreSQL and Redis and a LangSmith license; the local-dev command was not re-verified this session.

## Pricing
Checked 2026-12-08 · pricing page: https://www.langchain.com/pricing and https://docs.langchain.com/langsmith/billing. Region: LangSmith Cloud on GCP (US) sizes. Currency: "LSU LangChain Standard Units. $1.00 / LSU" (pricing-page calculator), so 1 LSU = $1.00. Agent Server is billed on resources requested, not per node or per run (the old per-node-executed and uptime-minute prices were replaced on 2026-10-01).
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Runtime vCPU | compute requested by each running replica | "0.0675 LSU per vCPU-hour" = $0.0675 | "Usage is sampled every 5 minutes and totaled hourly... charged for that interval based on requested resources, not actual utilization" | VERIFIED | billing doc (2026-12-08) |
| Runtime memory | memory requested per running replica | "0.009 LSU per GiB-hour" | same | VERIFIED | billing doc |
| Database vCPU / memory (Dedicated) | Postgres for checkpoints/store | 0.177 LSU per vCPU-hour; 0.025 LSU per GiB-hour | same; "including while idle" | VERIFIED | billing doc |
| Serverless Small / Medium / Large | 0.8 vCPU/2 GiB / 4 vCPU/4 GiB / 8 vCPU/8 GiB | 0.072 / 0.306 / 0.612 LSU per hour "while running"; "A scaled-down Serverless deployment costs 0 LSU" | per 5-minute sample | VERIFIED | billing doc |
| Dedicated Small / Medium / Large (runtime + DB, minimum) | always-on deployment: 2 API replicas + 1 queue worker + database | 0.5335 / 1.067 / 2.134 LSU per hour; each added autoscaled replica +0.0855 / +0.171 / +0.342 LSU per hour | hourly | VERIFIED | billing doc |
| Seats (Plus) | users | "$39 / seat per month", "Add unlimited seats"; Developer "$0 / seat" max 1 seat; Enterprise custom | per seat-month | VERIFIED | pricing page |
| Traces | LangSmith tracing of runs | Plus 10k "base traces / mo included", Developer 5k; "0.0025 LSU/extended trace upgrade" ($2.50 per 1,000 upgrades). Base-trace overage rate: tooltip not captured | per trace | VERIFIED (base overage UNVERIFIED) | pricing page |
| Sandboxes (adjacent product) | agent-generated code execution | Compute 0.0576 LSU / vCPU-hr; memory 0.01845 LSU / GiB-hr; storage 0.000123 LSU / GiB-hr; "All rates billed per second"; includes 8 LSU/mo on Plus | per second | VERIFIED | pricing page |
| Model tokens | inference | not billed by LangChain: you bring your own provider key (LLM Gateway has Gateway Credits, not priced here) | n/a | VERIFIED (BYO) | pricing page |

**Modifiers:** deployment sizes can be set separately for compute and database; autoscaling adds billable replicas; AWS/Azure cloud and hybrid/self-hosted: Enterprise, contact sales. Batch/cache/priority: not applicable (no model inference).
**Free tier and credits:** Developer plan 1 seat, 5k base traces/mo. Plus includes "1 Small Agent Server included on serverless hosting at no charge" and 10k base traces. "Free Serverless deployments are available only in the Small size. A free deployment is not billed for any container." Startups: "Get up to $10,000 in credits" (VC-backed, discounted rates and credits).
**Tier gates:** Agent Server cloud hosting needs Plus or Enterprise; custom SSO, ABAC, RBAC, support SLA, self-hosted/hybrid, custom seats and workspaces: Enterprise (contact sales).
**Limits that act like prices:** Plus Fleet includes 37 LSU; Sandboxes limited to 10 on Plus; hourly trace ingestion limits ("See hourly trace ingestion and trace event limits here"); workspace spend limits cap traces. Each worker runs up to 10 runs concurrently by default; Serverless runs one replica and does not scale out.
**Idle / hidden costs:** Idle is billed for Dedicated: "A Dedicated deployment is charged for its minimum runtime and its database at all times." Quote: "Dedicated database charges are based on configured vCPU and memory, including while idle." Serverless: "Serverless compute charges stop at scale-down, not when traffic stops" and the default scale-down is 1 week ("a deployment that receives a request at least once a week never scales down"); cron jobs and health checks wake it ("start the deployment up to 10 minutes before they are due"). Preview deployments are billed like any deployment. Database disk storage, shared Serverless database and managed Redis are not billed.
**Price history (last 12 months):** 2026-10-01 | "Usage-based pricing replaced per-run and uptime pricing on October 1, 2026. Scale to zero requires the new pricing." | https://docs.langchain.com/langsmith/billing (VERIFIED). Wayback (clerk price-platforms-h2, VERIFIED-ARCHIVE text, 2026-12-08):
| date | change | source |
|---|---|---|
| 2025-12-01 (baseline) | "$0.005 / agent run", "$0.0007 / min per Development deployment", "$0.0036 / min per Production deployment"; Developer "$0 / seat per month", "Up to 5k base traces / mo, then pay-as-you-go"; Plus "$39 / seat per month" | http://web.archive.org/web/20251201221402/https://www.langchain.com/pricing |
| between 2025-12-01 and 2026-03-09 | base traces "starting at $0.50 per 1k base traces" -> "$2.50 per 1k traces" (5x); Plus "up to 10 seats" -> unlimited seats ("Add unlimited seats $39 per seat/month") | http://web.archive.org/web/20260309133419/https://www.langchain.com/pricing |
| by 2026-09-13 | per-run and per-minute deployment lines replaced by LSU units: "$1.00 / LSU", "Database Compute · 0.177 LSU / vCPU-hr", "Database Memory · 0.025 LSU / GiB-hr" | http://web.archive.org/web/20260913093532/https://www.langchain.com/pricing |
| 2026-09-14 | "the maximum long-lived trace retention period for SaaS customers is changing to 180 days" (was "Extended 400 Day Data Retention") | http://web.archive.org/web/20261019160859/https://docs.langchain.com/langsmith/billing |
| 2026-10-01 | usage-based billing replaces per-run and uptime pricing (quote above) | live billing page |

**Scenarios** (BYO model: Claude Sonnet 5.5 as read today on https://platform.claude.com/docs/en/about-claude/pricing: $2 in / $10 out / $0.10 cache-read per MTok, see [Claude Managed Agents](claude-managed-agents.md); CALCULATED). No per-node meter exists now, so node counts do not matter.
- S1: tokens 60,000×$2/1M + 8,000×$10/1M = $0.20. Platform, Serverless Small attributed to this session (0.072 LSU/h = $0.072/h): wall-clock 10 min = (10/60)×0.072 = $0.012; active-only 2 min = (2/60)×0.072 = $0.0024. Realistic isolated session with 1-hour scale-down: (10+60)/60 h × $0.072 = $0.084. Trace: 1 base trace, inside the 10k included. Total $0.212 wall-clock attributed ($0.202 active-only; $0.284 isolated with 1h scale-down). Web-search line: n/a (no priced search tool; tools are yours).
- S2: tokens 500k×$2/1M + 500k×$0.10/1M + 100k×$10/1M = $2.05. No retrieval meter (Store has no separate price found). Platform: n/a.
- S3: platform options for 720 h: Dedicated Small 0.5335 LSU/h × 720 × $1 = $384.12; Serverless Small 0.072 × 720 = $51.84 (the first Small serverless deployment is free on Plus, so $0, but one replica and cold starts). Tokens 360M×$2/1M + 48M×$10/1M = $720 + $480 = $1,200. Seat: 1 × $39 (Plus). Traces: 6,000 sessions ≤ 10k base (assumption: 1 trace per session). Total Dedicated: $384.12 + $1,200 + $39 = $1,623.12; Serverless (free deployment): $1,239; Serverless billed: $1,290.84. Autoscaled extra replicas not counted.
- S4: 10 Plus seats 10×$39 = $390; tokens 20M×$2/1M + 2M×$10/1M = $60; plus S3 platform and tokens (seat already among the 10): Dedicated $390 + $60 + $384.12 + $1,200 = $2,034.12; Serverless free deployment $390 + $60 + $1,200 = $1,650.

## Sources
- https://www.langchain.com/pricing (VERIFIED, 2026-12-08; Pricing section)
- http://web.archive.org/web/20260913093532/https://www.langchain.com/pricing (Wayback, price history)
- https://docs.langchain.com/langsmith/deployments (VERIFIED, 2026-12-08)
- https://docs.langchain.com/langsmith/agent-server (VERIFIED, 2026-12-08)
- https://docs.langchain.com/langsmith/billing (VERIFIED, 2026-12-08)
- https://changelog.langchain.com/announcements/ann_NXVDQVGqbwBqW (SECONDARY for rename, 2026-12-08)
- https://www.langchain.com/blog/langgraph-platform-is-now-langsmith-deployment returned 404 (UNVERIFIED)
