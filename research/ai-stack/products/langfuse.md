---
title: Langfuse
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (MIT core; ee/ directories under a separate licence)
maturity: GA (v4 data model in docs, 2026-12-08, langfuse.com/docs)
vendor: ClickHouse
---
# Langfuse
Langfuse is an LLM-application observability and evaluation platform: it stores traces of LLM calls and agent steps, versions prompts, and runs evaluations on datasets and production traces. Developers send it traces from their own application; it is one project in two forms: an open-source codebase you self-host, and Langfuse Cloud, which the vendor operates (hence `hybrid`). Ownership changed in 2026: ClickHouse, Inc. acquired Langfuse and announced it on 2026-01-16 (SECONDARY and primary blog, see Sources); the slug and product name are unchanged. It is NOT an agent framework, a model gateway, or an LLM host; it does not execute your agent.

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (tracing backend)
- Runs on: Docker/Kubernetes, with ClickHouse and Postgres as stores (self-host); managed cloud regions (EU, US, Japan, HIPAA US)
- Receives from: SDKs of [LangChain](langchain.md), [LlamaIndex](llamaindex.md), OpenAI-style clients and any OTLP exporter; spec: [OTel GenAI conventions](otel-genai.md)
- Speaks: OTLP over HTTP, [MCP](mcp.md)
- Alternatives (same layer): [LangSmith](langsmith.md), [Arize Phoenix](arize-phoenix.md), [Braintrust](braintrust.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Tracing, sessions, cost tracking | Traces and agent graphs, session tracking, usage and cost; README describes it as "agent evals and observability" | VERIFIED | https://github.com/langfuse/langfuse (README), 2026-12-08 |
| OpenTelemetry ingestion | OTLP endpoint `/api/public/otel`; HTTP/JSON and HTTP/protobuf supported, gRPC not supported; maps received GenAI attributes to the Langfuse data model because the semantic conventions are still evolving | VERIFIED | https://langfuse.com/docs/opentelemetry/get-started.md, 2026-12-08 |
| Prompt management and evals | Central prompt versioning with caching; datasets, experiments, evaluators, annotation queues | VERIFIED | https://github.com/langfuse/langfuse (README); https://langfuse.com/docs/api-and-data-platform/features/mcp-server.md, 2026-12-08 |
| MCP server (official) | Streamable HTTP at `<region>/api/public/mcp`, Basic Auth with project API keys; read and write tools for evaluators, scores, datasets, prompts, traces, metrics. A separate public docs-search MCP server exists | VERIFIED | https://langfuse.com/docs/api-and-data-platform/features/mcp-server.md, 2026-12-08 |
| Licence | MIT for everything outside `ee/`, `web/src/ee/`, `worker/src/ee/`, `packages/shared/src/server/ee/`; those directories fall under `ee/LICENSE` (open core). Copyright line: ClickHouse, Inc. 2023-2026 | VERIFIED | https://raw.githubusercontent.com/langfuse/langfuse/main/LICENSE, 2026-12-08 |
| Self-host | Documented self-hosting; local OTLP endpoint supported from v3.22.0; a separate self-host pricing page exists (contents not read) | VERIFIED | https://langfuse.com/docs/opentelemetry/get-started.md; https://langfuse.com/pricing.md, 2026-12-08 |
| Cloud pricing | Hobby free: 50k units/month, 30 days data access, 2 users. Core $29/month: 100k units, 90 days. Pro $199/month: 3 years access. Enterprise $2,499/month. Extra units $8/100k | VERIFIED | https://langfuse.com/pricing.md, 2026-12-08 |
| Ownership | ClickHouse acquisition announced 2026-01-16; ClickHouse says core stays MIT and Cloud keeps running as a standalone service | SECONDARY | https://langfuse.com/blog/joining-clickhouse.md ; https://www.orrick.com/en/news/2026/01/open-source-llm-observability-langfuse-acquired-by-clickhouse-inc , 2026-12-08 |

## Limits and gotchas
- Free Hobby cloud tier keeps data accessible for 30 days and allows 2 users.
- Direct OTLP spans need the header `x-langfuse-ingestion-version: 4` or they can be delayed up to 10 minutes (per docs).
- Trace-level attributes (user, session, tags) must be propagated to every span to filter on them.
- No gRPC OTLP. Enterprise features (SSO enforcement, audit logs, SCIM) are paid cloud features; which `ee/` features are unlocked in self-hosted builds was not checked: unknown.
- Acquisition price undisclosed; long-term roadmap under ClickHouse is not documented in sources read.

## Run it locally?
Yes. Self-host with the documented Docker/Kubernetes deployments; the local OTLP endpoint is `http://localhost:3000/api/public/otel`. It needs ClickHouse and Postgres; resource requirements were not checked.

## Pricing
Checked 2026-12-08 · pricing page: https://langfuse.com/pricing (cloud), https://langfuse.com/pricing-self-host (self-host)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Billable unit = Traces + Observations + Scores + Facet results | Ingested tracing/eval records: each trace, each observation (span/generation/event), each score, each Topics facet result | "additional: $8/100k units (lower with volume)" on Core, Pro and Enterprise | Counted at ingestion; "deleting data or data retention does not lower them"; invoice "counts a unit again only after 24 hours" | VERIFIED | https://langfuse.com/docs/administration/billable-units.md, 2026-12-08 |
| Platform fee Hobby | Plan | Free: "50k units / month included" | 2 users; 30 days data access | VERIFIED | https://langfuse.com/pricing.md, 2026-12-08 |
| Platform fee Core | Plan | $29 / month, "100k units / month included" | unlimited users; 90 days data access | VERIFIED | https://langfuse.com/pricing.md, 2026-12-08 |
| Platform fee Pro | Plan | $199 / month, "100k units / month included" | 3 years data access; Teams add-on $300 / month | VERIFIED | https://langfuse.com/pricing.md, 2026-12-08 |
| Platform fee Enterprise | Plan | $2,499 / month, "100k units / month included" | "Contact sales" link on page | VERIFIED | https://langfuse.com/pricing.md, 2026-12-08 |
| Self-hosted Enterprise | Licence + support | "Custom Pricing"; "Langfuse pricing is additive to your ClickHouse commercial plan" | contact sales | VERIFIED | https://langfuse.com/pricing-self-host.md, 2026-12-08 |
**Modifiers:** No batch/cache/priority/region modifier found. "Yearly Commitment (Optional)": "Available on any paid plan (Core, Pro, or Enterprise) starting from a minimum contract value" with "Custom volume pricing" (minimum not stated). Volume discount on overage: "lower with volume" (tiers not published on the page). Units created by Langfuse's own features count: "Traces, observations, and scores count whether your application sends them or Langfuse features such as LLM-as-a-Judge, Annotation Queues, or experiments create them." (billable-units.md). Cloud regions (EU, US, Japan, HIPAA US) - price difference not stated on pricing page.
**Free tier and credits:** Hobby: 50k units/month, no credit card, 2 users, 30 days data access, community support. Startups: "US$2,000 in credits, first year"; Research/Students: "US$2,000 in credits" (https://langfuse.com/pricing-self-host.md, 2026-12-08; expiry for students not stated).
**Tier gates:** Pro: 3 years data access, data retention management, unlimited annotation queues, "High rate limits", SOC2/ISO27001 reports, BAA (HIPAA). Teams add-on ($300/month, on Pro): Enterprise SSO, SSO enforcement, fine-grained RBAC, dedicated Slack. Enterprise: audit logs, SCIM API, custom rate limits, uptime SLA, external S3 media storage. Halo (in-app agent) usage limits: Low / Medium / High / High by plan (https://langfuse.com/pricing.md).
**Limits that act like prices:** Ingestion throughput "1,000 req/min" (Hobby), "4,000 req/min" (Core), "20,000 req/min" (Pro), "Custom" (Enterprise). Hobby has no overage ("--" for additional usage): the cap is the price gate. Data access window 30 / 90 days / 3 years by plan.
**Idle / hidden costs:** Scores and LLM-as-judge evaluator outputs count as units, so online evaluation multiplies the bill. Multi-modal: "Free while in beta". Self-host (MIT): "Unlimited units / usage", no licence fee, but you run ClickHouse + Postgres yourself (infra not priced here). Self-host OSS page lists Enterprise SSO and SSO enforcement as included; server-side masking, project-level RBAC, retention management, audit logs, SCIM need Self-Hosted Enterprise.
**Price history (last 12 months):** not determinable from Wayback: on 2026-12-08 the availability API returned an upstream 403 for https://langfuse.com/pricing and a direct fetch of https://web.archive.org/web/20251208id_/https://langfuse.com/pricing returned HTTP 403 with the Wayback page text "excluded from the Wayback Machine" (the site is excluded from archiving). No old-vs-new comparison was possible; change status unknown.

## Sources
1. https://github.com/langfuse/langfuse (README, LICENSE), accessed 2026-12-08
2. https://langfuse.com/docs/opentelemetry/get-started.md, accessed 2026-12-08
3. https://langfuse.com/docs/api-and-data-platform/features/mcp-server.md, accessed 2026-12-08
4. https://langfuse.com/pricing.md, accessed 2026-12-08
5. https://langfuse.com/blog/joining-clickhouse.md (found by search; page body not fetched), accessed 2026-12-08
6. https://langfuse.com/docs/administration/billable-units.md, accessed 2026-12-08
7. https://langfuse.com/pricing-self-host.md, accessed 2026-12-08
