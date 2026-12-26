---
title: LangSmith
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: proprietary (platform); open-source SDK (MIT)
maturity: GA (docs published 2026-12-08, docs.langchain.com)
vendor: LangChain
---
# LangSmith
LangSmith is LangChain Inc's tracing, evaluation and prompt-testing service for LLM applications and agents. Teams send it traces from LangChain/LangGraph code or from any other framework and review, score and compare runs. It is a SaaS (EU/US cloud) with a self-hosted option sold as an Enterprise add-on, hence `hybrid`. It is NOT the agent framework ([LangChain](langchain.md), [LangGraph](langgraph.md)) and it is NOT the agent hosting product: LangSmith Deployment (formerly LangGraph Platform) is a separate page, [LangGraph Platform / LangSmith Deployment](langgraph-platform.md); it is not described here.

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (tracing/eval backend)
- Fed by: [LangChain](langchain.md), [LangGraph](langgraph.md), other SDKs via the LangSmith SDK or OTLP; conventions: [OTel GenAI](otel-genai.md)
- Speaks: OTLP over HTTP, [MCP](mcp.md)
- Alternatives (same layer): [Langfuse](langfuse.md), [Arize Phoenix](arize-phoenix.md), [Braintrust](braintrust.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Tracing from any framework | Docs state traces can come from "any OpenTelemetry-compatible agent"; automatic instrumentation for LangChain agents, manual for others | VERIFIED | https://docs.langchain.com/langsmith/trace-with-opentelemetry.md, 2026-12-08 |
| OpenTelemetry ingestion | OTLP base URL = LangSmith API URL + `/otel` (e.g. `https://api.smith.langchain.com/otel`), header `x-api-key`; Collector fanout to several backends documented. Which GenAI semantic-convention version it maps: unknown | VERIFIED | https://docs.langchain.com/langsmith/trace-with-opentelemetry.md, 2026-12-08 |
| MCP server | Two paths: the standalone `langsmith-mcp-server` (pip install, or Docker over HTTP-streamable) is marked **deprecated** in favour of LangSmith Remote MCP. Remote MCP connects over OAuth (or an API key for programmatic clients): one URL per region on Cloud, and `/api/mcp` on BYOC and self-hosted instances, which need LangSmith v0.16 or later. Both pages now give v0.16 (the earlier v0.15/v0.16 conflict is gone) | VERIFIED | https://docs.langchain.com/langsmith/langsmith-remote-mcp.md ; https://docs.langchain.com/langsmith/langsmith-mcp-server.md, 2026-12-14 |
| Licence | Platform proprietary. `langsmith-sdk` repo is MIT (Copyright 2023 LangChain). Licence of the self-host images: unknown | VERIFIED (SDK) | https://raw.githubusercontent.com/langchain-ai/langsmith-sdk/main/LICENSE, 2026-12-08 |
| Self-host | Self-hosted LangSmith is described as an add-on to the Enterprise plan | SECONDARY (search summary of docs) | https://docs.langchain.com/langsmith/self-hosted-changelog/index.html, 2026-12-08 |
| Pricing | Developer plan $0 per seat; Plus $39 per seat per month, includes 10K traces total, extra traces billed in LSU (0.005 LSU/additional trace per page text); Enterprise by contact | VERIFIED (page text, parsed from HTML) | https://www.langchain.com/pricing , 2026-12-08 |
| Evals and prompts | Datasets, experiments, online evaluators, prompt hub: not re-read this session | UNVERIFIED | https://docs.langchain.com/langsmith , 2026-12-08 |

## Limits and gotchas
- OTLP endpoint path trap: set the base endpoint without `/v1/traces`, or you get 404 (docs).
- Per-seat pricing plus trace-volume charges; the exact unit conversion (LSU price) was not confirmed. Unknown.
- Self-hosting is Enterprise-only; no open-source server comparable to Langfuse or Phoenix.
- Standalone MCP server is on a deprecation path; check which one your version supports.
- Vendor-neutrality: strongest integration is with LangChain products.

## Run it locally?
Only the SDK runs locally; the platform does not, except via a paid Enterprise self-hosted install on Kubernetes (details not read). For a free local tracing UI use [Arize Phoenix](arize-phoenix.md) or [Langfuse](langfuse.md).

## Pricing
Checked 2026-12-08 · pricing page: https://www.langchain.com/pricing (billing docs: https://docs.langchain.com/langsmith/billing.md, https://docs.langchain.com/langsmith/usage-and-billing.md)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat | A distinct user in the organization | Developer "$0 / seat per month" (max 1 seat); Plus "$39 / seat per month" | "A seat is a distinct user inside your organization. We consider the total number of users (including invited users)"; billed on the 1st or pro-rated mid-month, "no credit for removed seats" | VERIFIED | https://www.langchain.com/pricing, 2026-12-08 |
| Base trace (one execution) | "A trace represents a single execution of your application... It can include many individual steps, such as LLM calls and other tracked events" - spans/steps inside a trace are NOT billed separately | tooltip on pricing page: "0.005 LSU/base trace"; "1 LSU = $1" -> $0.005 / base trace ($5 / 1,000) | Included: Developer "5k base traces / mo", Plus "10k base traces / mo", then pay-as-you-go; billed monthly in arrears; base retention 14 days | VERIFIED (rate read from page HTML tooltip) | https://www.langchain.com/pricing, 2026-12-08 |
| Extended-retention upgrade | Keeping a trace 180 days instead of 14 | tooltip: "0.0025 LSU/extended trace upgrade" -> $0.0025 / upgrade ($2.50 / 1,000), on top of the base charge | Invoice shows separate metrics "LangSmith Traces (Base Charge)" and "(Extended Data Retention Upgrades)"; "A trace created at extended retention records both metrics" | VERIFIED | https://www.langchain.com/pricing; https://docs.langchain.com/langsmith/usage-and-billing.md, 2026-12-08 |
| Agent Server runtime / database (LangSmith Deployment) | Hosting a deployed agent: requested vCPU and GiB per running container, sampled every 5 min, totalled hourly | Runtime "0.0675 LSU / vCPU-hr", "0.0090 LSU / GiB-hr"; Database "0.177 LSU / vCPU-hr", "0.025 LSU / GiB-hr" | Charged on requested resources, "not actual utilization". Serverless Small 0.072 LSU/hr while running; Dedicated Small minimum 0.5335 LSU/hr (~$384/mo at 720 h) | VERIFIED | https://docs.langchain.com/langsmith/billing.md, 2026-12-08 |
| Sandboxes | Ephemeral code-execution environment | "Compute · 0.0576 LSU / vCPU-hr", "Memory · 0.01845 LSU / GiB-hr", "Storage · 0.000123 LSU / GiB-hr"; "All rates billed per second" | Plus includes "8 LSU of Sandbox usage / mo for free"; "Limited to 10 Sandboxes" | VERIFIED | https://www.langchain.com/pricing, 2026-12-08 |
| Fleet / Engine / Tuned Evaluators | No-code agents; automated trace analysis and fixes; judge runs | Fleet and Engine "Metered in LSUs" (Engine run "~7-45 LSU", once every 6 hours); Tuned Evaluator "Perceived Error · 0.015 LSU / Evaluation Run" | Fleet includes 7 LSU (Developer) / 37 LSU (Plus) per org per month; Developer Fleet "pauses new runs" when allowance is used | VERIFIED | https://www.langchain.com/pricing, 2026-12-08 |
**Modifiers:** Retention tier is the main modifier: base 14 days vs extended 180 days (Cloud), +$0.0025/trace. Enterprise: "Annual invoice", custom pricing, LSUs "charged against your committed LangChain credits". Cloud region (US/EU) price difference: not stated. Deployment sizes differ by cloud: "Database capacity differs by cloud provider."
**Free tier and credits:** Developer: 1 seat, 5k base traces/mo, community support. Plus: 10k base traces/mo. Startups: "Get up to $10,000 in credits" (VC-backed; expiry not stated). Plus includes "1 free small serverless agent server" (billing.md notes free Serverless is Small only). Developer personal orgs "limited to 5,000 free traces per month until a credit card is added".
**Tier gates:** Developer: 1 seat; Google/GitHub SSO only; community forum. Plus: unlimited seats, Agent Server, Engine, email support. Enterprise (custom): custom SSO, ABAC and RBAC, support SLA, self-hosted and hybrid deployment, custom extended retention duration. Tuned Evaluators: "currently available in public beta for Plus and Cloud Enterprise plans in the US". Self-hosted is Enterprise only.
**Limits that act like prices:** Hourly trace ingestion and trace-event size limits per plan (HTTP 429; see usage-and-billing.md) - values not captured. Workspace spend limit converts to base/extended trace caps; the extended-trace cap, once reached, "blocks actions that would create another extended-retention trace" (automation rules and evaluators that extend retention stop). Sandboxes capped at 10 on Plus.
**Idle / hidden costs:** Auto-upgrades raise the bill: online evaluators and automation rules with retention extension (enabled by default) upgrade the whole trace to extended ("Auto-upgrades increase your bill."); thread-level rules upgrade every trace in the thread; experiments create runs at extended retention by default; feedback sent with `extend_trace_retention=true` upgrades. Fleet runs are traced and count toward trace billing. Dedicated Agent Server "is charged for its minimum runtime and its database at all times", including idle; Serverless "Scale down after" defaults to 1 week. Seats are not credited when removed. "Usage-based pricing replaced per-run and uptime pricing on October 1, 2026" (billing.md).
**Price history (last 12 months):** 2026-10-01 | Agent Server moved from per-run and uptime pricing to LSU usage-based pricing (compute/database metering) | https://docs.langchain.com/langsmith/billing.md (VERIFIED, doc note). Trace-pricing history (VERIFIED-ARCHIVE, raw snapshots of https://www.langchain.com/pricing read as text on 2026-12-08):
- 2025-12-01 baseline | Developer "First 5k traces included, starting at $0.50 per 1k base traces thereafter"; Plus $39/seat/month, "First 10k traces included, starting at $0.50 per 1k"; FAQ: base traces "14 days and cost $0.50 per 1k traces", extended "400 days and cost $5.00 per 1k traces", upgrade base -> extended "$4.50 per 1k traces"; Deployment "$0.005 / agent run", uptime "$0.0007 / min per Development deployment" | http://web.archive.org/web/20251201221402/https://www.langchain.com/pricing
- between 2025-12-01 and 2026-03-09 | base trace "$0.50 per 1k" -> "$2.50 per 1k traces"; upgrade to extended "$4.50 per 1k" -> "$2.50 per 1k"; extended "$5.00 per 1k" unchanged (so a trace created at extended retention still costs $5.00 per 1k); Plus $39/seat and included 5k / 10k base traces unchanged; Deployment run line renamed "$0.005 / deployment run" | http://web.archive.org/web/20260309133419/https://www.langchain.com/pricing
- 2026-06-08 | same trace rates as 2026-03-09 ($2.50 per 1k base, $5.00 per 1k extended, $2.50 upgrade); LCU compute unit "$1.50 / LCU" appears; "$0.05 / Fleet run" beyond 500 included | http://web.archive.org/web/20260608112009/https://www.langchain.com/pricing
- between 2026-06-08 and 2026-09-13 | FAQ no longer prints per-1k trace dollars ("for an additional fee"); the page calculator embedded in the snapshot has "traceLsuPerTrace:0.005", "$1.00 / LSU", "seatPrice:39", "tracesFreeIncluded:10000" = $5.00 per 1k base traces (CALCULATED: 0.005 LSU x $1.00 / LSU x 1,000), i.e. base trace $2.50 -> $5.00 per 1k; this matches today's page (0.005 LSU/base trace). Retention wording in the snapshot FAQ is "400 days" for extended; today's page text recorded above says 180 days (not reconciled) | http://web.archive.org/web/20260913093532/https://www.langchain.com/pricing
- Net: base-trace price per 1k went $0.50 -> $2.50 -> $5.00 over the 12 months (VERIFIED-ARCHIVE for the first two steps, CALCULATED from the embedded calculator for the last); seat price $39 and included trace allowances (5k / 10k) did not change.

## Sources
1. https://docs.langchain.com/langsmith/trace-with-opentelemetry.md, accessed 2026-12-08
2. https://docs.langchain.com/langsmith/langsmith-remote-mcp.md, accessed 2026-12-08
3. https://docs.langchain.com/langsmith/langsmith-mcp-server.md, accessed 2026-12-08
4. https://www.langchain.com/pricing, accessed 2026-12-08
5. https://raw.githubusercontent.com/langchain-ai/langsmith-sdk/main/LICENSE, accessed 2026-12-08
6. https://docs.langchain.com/langsmith/billing.md, accessed 2026-12-08
7. https://docs.langchain.com/langsmith/usage-and-billing.md, accessed 2026-12-08
8. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251201221402/https://www.langchain.com/pricing ; http://web.archive.org/web/20260309133419/https://www.langchain.com/pricing ; http://web.archive.org/web/20260608112009/https://www.langchain.com/pricing ; http://web.archive.org/web/20260913093532/https://www.langchain.com/pricing
