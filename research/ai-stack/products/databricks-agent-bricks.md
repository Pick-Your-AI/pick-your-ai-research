---
title: Databricks Agent Bricks (incl. Mosaic AI Agent Framework)
layer: L6
also_layers: [L3, L5]
role: managed-platform
operated_by: provider-managed  # Databricks (managed service in the customer's Databricks workspace)
license: proprietary (usage-billed)
maturity: docs current as of Nov 2026 (overview page "Last updated Nov 12, 2026"); GA vs preview per feature not stated on the pages read
vendor: Databricks
l6_test: met
---
# Databricks Agent Bricks (incl. Mosaic AI Agent Framework)
As of the Databricks docs read on 2026-12-08, "Agent Bricks" is described as "the Databricks agent developer platform": it hosts agents you write (any framework or harness), gives them a sandbox, memory/sessions, tracing and governance, and exposes each deployed agent behind an authenticated endpoint. The older route, `agents.deploy()` from the Mosaic AI Agent Framework (creates a Model Serving endpoint), is still documented but Databricks now "recommends the Agent Bricks CLI" for new agents. The earlier meaning of "Agent Bricks" (auto-optimised agent templates) is not described on the pages read: unknown. It is NOT a framework like LangGraph, and not a model API.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: Databricks Apps (serverless compute), Unity Catalog, Lakebase, Model Serving
- Accepts: code built with any framework, e.g. [LangGraph](langgraph.md), [OpenAI Agents SDK](openai-agents-sdk.md) (list not verified; page says "any framework or harness")
- Speaks: MCP (managed, custom, external servers), Responses API, REST invocation, SQL
- Alternatives (same layer): [Bedrock AgentCore](bedrock-agentcore.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), [Snowflake Cortex Agents](snowflake-cortex-agents.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "Agent Runtime hosts agents built with any framework or harness, stateful or stateless"; DurableAgentServer adds crash recovery | https://docs.databricks.com/aws/en/generative-ai/agent-bricks/ , 2026-12-08 |
| T2 agent lifecycle as service resource | met | `agentbricks deploy`, `deployments list/get/start/stop/delete`; each deployment an app `agent-bricks-<name>` with own URL; legacy `agents.deploy()`, `list_deployments`, `delete_deployment`; redeploy shifts traffic to new version | https://docs.databricks.com/aws/en/agents/deploy/agent-runtime ; https://docs.databricks.com/aws/en/generative-ai/agent-framework/deploy-agent , 2026-12-08 |
| T3 agent-ops facility beyond inference | met | managed memory/session stores, Databricks Sandbox, agent identity (service principal), MLflow tracing | same |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Code project (`agent.toml`, `app.yaml`) run as a Databricks App via `agentbricks deploy`; legacy path: MLflow-logged model registered in Unity Catalog, served as a Model Serving endpoint | VERIFIED | https://docs.databricks.com/aws/en/agents/deploy/agent-runtime (2026-12-08) |
| Frameworks accepted | "any framework or harness"; agent servers include DurableAgentServer (sync, streaming, background runs) | VERIFIED | https://docs.databricks.com/aws/en/generative-ai/agent-bricks/ (2026-12-08) |
| Session isolation / sandbox | Databricks Sandbox: isolated environment, home directory persists across sessions, access via Unity Catalog permissions. Multi-instance: `X-Routing-Key` header pins a session to one instance | VERIFIED | same + agent-runtime page |
| Memory | Conversation state and long-term memory in managed stores backed by Lakebase | VERIFIED | same |
| Identity / auth | Agent runs as the app's service principal; clients use Databricks OAuth tokens; tools can run with the requesting user's permissions (`auth = "user"`). Legacy: short-lived credentials issued by deploy() | VERIFIED | agent-runtime and deploy-agent pages |
| Tool gateway / MCP | Unity Gateway governs models, MCP servers and skills (guardrails, rate limits, usage tracking); managed, custom and external MCP servers; Genie MCP server | VERIFIED | overview page |
| Observability | MLflow Tracing (traces storable in Unity Catalog), LLM judges and scorers; legacy Review App for stakeholder feedback; production monitoring marked beta on the legacy page | VERIFIED | overview + deploy-agent pages |
| A2A | Not mentioned on the pages read: unknown | UNVERIFIED | - |
| Pricing unit | DBU-based per Databricks convention, but the Agent Bricks/Agent Runtime pricing page was not read (the guessed URL 404'd): unknown | UNVERIFIED | - |

## Limits and gotchas
- A deployed agent's server type cannot be changed; create a new deployment instead. Deployment name max 17 characters.
- Legacy deploy() can take up to 15 minutes; MLflow 3 real-time tracing does not work by default from a Git-folder notebook.
- Legacy request/assessment logs and the feedback model are deprecated in favour of MLflow 3 tracing.
- Private Link or restricted egress needs allowlisting of package repositories and external APIs.
- Docs are AWS edition; Azure and GCP availability per feature not checked.

## Run it locally?
Partly. The Agent Bricks CLI scaffolds the agent and the docs say you can iterate locally, but the memory, sandbox, Runtime Store and tracing backends are Databricks services; hosting needs a workspace.

## Pricing
Checked 2026-12-08 · pricing page: https://www.databricks.com/product/pricing (sub-pages: /product/pricing/databricks-apps, /model-serving, /proprietary-foundation-model-serving, /ai-search, /agent-bricks, /lakebase). The rate tables on these pages are drawn by JavaScript ("Loading..."); the numbers below were read from each page's own text data (`/en-pricing-assets/page-data/product/pricing/<page>/page-data.json`, the FAQ/rich-text fields) = VERIFIED as vendor text. Region/tier used: AWS, Premium tier, US East (Virginia), list price. Prices vary by cloud, tier and region ("Our regional prices are based on the regional cost of infrastructure supporting our serverless products").
Unit prices: Databricks Apps SKU "All-Purpose Serverless" = **$0.75 per DBU** (AWS Premium, US East; text: "This SKU is priced at $0.75/DBU"). Serverless Real-time Inference (model serving, AI Search, KA answers) = **$0.07 per DBU** US East (text: "28.57 DBUs/1k queries ($2.00/1k queries at $0.07/DBU in US East)"). Main page: "Artificial Intelligence Starting at $ 0.07 / DBU"; "Interactive workloads Starting at $ 0.40 / DBU".
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| App DBU-hours (Agent Bricks agents run as Databricks Apps; vendor SKU "All-Purpose Serverless"/"Interactive Serverless") | agent runtime: hosting the agent server | Medium (up to 2 vCPU, 6 GB) 0.5 DBU/hr = $0.375/hr; Large (4 vCPU, 12 GB) 1 DBU/hr = $0.75/hr; XLarge (12 vCPU, 48 GB) 3 DBU/hr = $2.25/hr (CALCULATED × $0.75) | per hour of running time, provisioned size, not active CPU; "Pay only ... at per second granularity" (main page) | VERIFIED: "Each hour of an app will be billed against this SKU using the following rates: Medium app: 0.5 DBU/hr Large app: 1 DBU/hr XLarge app: 3 DBU/hr" | /product/pricing/databricks-apps FAQ; sizes: https://docs.databricks.com/aws/en/dev-tools/databricks-apps/compute-size |
| Foundation Model Serving, Anthropic SKU ("Anthropic Model Serving", global) | model tokens, same Databricks invoice | Claude Sonnet 5.5 pay-per-token: input 28.571 / output 142.857 / cache read 1.429 / cache write 35.714 (1 hr: 57.143) DBU per 1M tokens. At $0.07/DBU (implied: 28.571 × 0.07 = $2.00; the SKU's own $/DBU is not printed in the text read, so CALCULATED) = **$2.00 / $10.00 / $0.10 / $2.50 per 1M** | per token; batch: DBU per hour (Sonnet 5.5 142.857 DBU/hr) | VERIFIED (DBU numbers): "Claude Sonnet 5.5 ⌖ 28.571 142.857 1.429 35.714 57.143" | /product/pricing/proprietary-foundation-model-serving |
| Model Serving CPU endpoint (legacy `agents.deploy()` route) | agent hosted as a serving endpoint | "Standard workloads will be billed at 4 DBU per hour" = $0.28/hr (CALCULATED × $0.07) | per hour provisioned concurrency | VERIFIED | /product/pricing/model-serving |
| Model Serving GPU endpoint | self-hosted model serving | e.g. A10G 1 GPU 20 DBU/hr, H100 1 GPU 100 DBU/hr | per hour | VERIFIED | /product/pricing/model-serving |
| AI Search (vector search) unit | retrieval index served | Standard unit: 4.0 DBU/hr = $0.28/hr, about 2M vectors of 768 dimensions; Storage Optimized unit 18.286 DBU/hr = $1.28/hr, about 64M vectors | per unit-hour; "scale-to-one unit options" (no scale to zero) | VERIFIED: "each AI Search Standard unit will consume 4.0 DBUs/hr and each AI Search Storage Optimized unit will consume 18.286 DBUs/hr" | /product/pricing/ai-search |
| AI Search reranker | reranked queries | 28.57 DBU per 1k queries = $2.00 per 1k queries | per query | VERIFIED: "$2.00/1k queries at $0.07/DBU in US East" | same |
| AI Search storage overage | index storage | "$0.23/GB (US East)" above 30 GB | per GB-month | VERIFIED: "Storage Overage for storage volumes greater than 30GB at $0.23/GB" | same |
| AI Search ingest (Delta Sync managed embeddings) | embedding + sync job | billed as serverless jobs compute while syncing; embedding model billed separately | per hour while syncing | VERIFIED (structure; DBU rate not shown) | same |
| Knowledge Assistant answer (Agent Bricks, closed to new customers) | one answer that reads the knowledge base | $0.075 per answer during promotion; "Hello"/"Thank you" are free | per answer | VERIFIED: "answers, which are priced at $0.075/Answer during the promotion period"; "KA and SA are no longer available to new customers" | /product/pricing/agent-bricks |
| Supervisor Agent (closed to new customers) | orchestration | billed on Serverless Real-time Inference SKU, plus "all charges of all agents used" | per use | VERIFIED (rate not shown) | same |
| Lakebase (agent memory/session store, Postgres) | memory storage and compute | compute: Capacity-Unit hours, main page "Starting at $ 0.069 / CU"; storage: 15 DSU per GB-month database, 8.60 PITR, 3.91 snapshots (DSU $ not read) | per CU-hour; scale-to-zero optional | VERIFIED | /product/pricing/lakebase |
| Tool calls / MCP, Unity Gateway (AI Gateway), traces | tool calls | no per-call price found on the pages read; /product/pricing/ai-gateway not read | n/a | UNVERIFIED | - |

**Modifiers:** regional (data-residency) endpoints for select models: "10% uplift" on DBU rates (⌖ models incl. Sonnet 5.5). Batch inference for Claude is billed per DBU-hour (Sonnet 5.5 142.857 DBU/hr), not per token. Prompt caching has its own read/write rates (above). Long-context rows exist for some models (Haiku 5.5: 7.143 in / 35.714 out). Committed-use contracts give discounts ("The larger your usage commitments, the greater your benefits"); amounts not published. Priority tier exists for Gemini rows; not for Claude in the text read.
**Free tier and credits:** "Pay as you go with a 14-day free trial"; trial credits "if any" decided by Databricks at signup. AI Search Standard includes 30 GB/month storage. Free Edition exists for learning (limits unread).
**Tier gates:** the page selector is Premium vs Enterprise on AWS/GCP, with different DBU prices ($0.75 above is Premium; Enterprise price not read). Unity Gateway / governance features by tier: not read.
**Limits that act like prices:** apps per workspace are limited ("You can create a limited number of apps per workspace"); a deployment name is capped at 17 characters. Model-serving rate limits per tier not read.
**Idle / hidden costs:** App runtime bills while running whether or not it serves requests: "Apps are billed per hour of compute time while running, based on provisioned capacity." (docs.databricks.com/aws/en/dev-tools/databricks-apps/). Stop the deployment (`deployments stop`) to stop billing. Serving endpoints: "If 'scale to zero' is selected, scale to zero happens automatically after 30 minutes of no requests ... You are not charged during this time period"; without scale-to-zero "the minimum charge will depend on the minimum provisioned concurrency". AI Search: "Both the Storage Optimized and Standard packages offer scale-to-one unit options", so a provisioned unit bills idle ($0.28/hr = $201.60 per 720-hour month, CALCULATED). Data transfer and networking are charged separately. Model inference is on the same Databricks invoice (Anthropic Model Serving SKU).
**Scenarios (CALCULATED; Apps Medium at $0.375/hr; Claude Sonnet 5.5 at $2.00 in / $10.00 out / $0.10 cache read per 1M, assuming $0.07/DBU):**
- S1: runtime 10/60 h × $0.375 = $0.0625 wall-clock (apps bill provisioned running time, so an "active 20%" figure does not apply: $0.0625 either way). Tokens 0.06 × $2.00 + 0.008 × $10.00 = $0.12 + $0.08 = $0.20. Tool calls: no meter, $0. Total $0.2625.
- S2: tokens 0.5 × $2.00 + 0.5 × $0.10 + 0.1 × $10.00 = $1.00 + $0.05 + $1.00 = $2.05. Retrieval (AI Search Standard unit $0.28/hr, reranker $2.00/1k queries if used; not prorated to 1M tokens). Total $2.05 + search unit time.
- S3: runtime one Medium app running 720 h × $0.375 = $270 (1,000 session-hours on one app means sessions overlap; add apps if concurrency exceeds one instance). Tokens 360 × $2.00 + 48 × $10.00 = $720 + $480 = $1,200. Tool calls 120,000 × $0 = $0. Total $1,470/month; plus AI Search if used: 720 × $0.28 = $201.60.
- S4: seats n/a (no per-seat agent licence found; workspace users are covered by DBU usage). 20M in + 2M out = 20 × $2.00 + 2 × $10.00 = $60; + S3 $1,470 = $1,530/month.
**Price history (last 12 months):** not determinable from Wayback (snapshots http://web.archive.org/web/20251209044212/https://www.databricks.com/product/pricing , http://web.archive.org/web/20260310001558/https://www.databricks.com/product/pricing and http://web.archive.org/web/20260610033207/https://www.databricks.com/product/pricing contain no rendered DBU rates or Agent Bricks / Apps prices in their text, only a JavaScript shell with encoded data; no capture near 2026-09-08 exists). The Apps pricing page metadata shows article modified_time "Wed, 07/08/2026" (page-data.json), i.e. edited 2026-07-08 on that field's reading; the content change is unknown. Not a verified price change.

## Sources
- https://www.databricks.com/product/pricing (VERIFIED 2026-12-08, curl)
- http://web.archive.org/web/20251209044212/https://www.databricks.com/product/pricing (Wayback shell, accessed 2026-12-08)
- https://www.databricks.com/product/pricing/databricks-apps , /agent-bricks , /model-serving , /proprietary-foundation-model-serving , /ai-search , /lakebase (VERIFIED 2026-12-08 via each page's page-data.json text)
- https://docs.databricks.com/aws/en/dev-tools/databricks-apps/ and https://docs.databricks.com/aws/en/dev-tools/databricks-apps/compute-size (VERIFIED 2026-12-08)
- https://docs.databricks.com/aws/en/generative-ai/agent-bricks/ (VERIFIED, 2026-12-08)
- https://docs.databricks.com/aws/en/agents/deploy/agent-runtime (VERIFIED, 2026-12-08)
- https://docs.databricks.com/aws/en/generative-ai/agent-framework/deploy-agent (VERIFIED, 2026-12-08)
