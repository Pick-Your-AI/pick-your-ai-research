---
title: Pricing compared - L3 frameworks, L4 protocols, L5 tools
---
# Pricing compared: L3 frameworks, L4 protocols, L5 tools

Checked 2026-12-08. Part of the [Pricing hub](../pricing.md); meter names are explained in the
[Meters glossary](../meters-glossary.md). Model tokens are EXCLUDED everywhere on this page: they are billed at
L7 (model APIs). Each rate here is a summary. The word-for-word quote, URL and evidence label are in the product
page's "## Pricing" section. US list prices in USD, except n8n, which publishes EUR only.

Short version: the L3 frameworks and L4 protocols are free software or open specs. The money is in (a) the vendors'
hosted clouds, (b) the L5 services an agent calls on every turn, and (c) the tokens that tool definitions and tool
results add at L7. The L5 meters differ more than any other layer's: requests, credits, results, pages, browser-hours,
vCPU-seconds, read units, TiB scanned, vCUs, dimensions, units, traces, GB ingested, Actions, executions.

## Meters
Hosted clouds of three frameworks have their own pages and are not repeated here:
[LangGraph Platform](../products/langgraph-platform.md) (langgraph), [CrewAI AMP](../products/crewai-amp.md)
(crewai), [Letta Cloud](../products/letta-cloud.md) (letta).

| product | meter (vendor's name) | function it measures | headline rate |
|---|---|---|---|
| [Agno](../products/agno.md) | Pro plan, seat, live connection | control plane for your own deployment | Pro $150/month (3 seats + 1 live connection); +$30/seat; +$95/live connection |
| [Cloudflare Agents](../products/cloudflare-agents.md) | Durable Object requests; duration (GB-s at fixed 128 MB); SQLite rows; stored GB-month | agent instance wake-ups, time held in memory, state | $0.15 / 1M requests; $12.50 / 1M GB-s; $1.00 / 1M rows written; $0.20 / GB-month; $5 monthly minimum |
| [Dify](../products/dify.md) | workspace plan; message credits | hosted app builder; calls to Dify-provided models | Professional $59 / workspace / month (5,000 credits); Team $159 |
| [Flowise](../products/flowise.md) | predictions | chatflow calls | Starter $35/month (10,000); Pro $65 (50,000) - vendor winding down |
| [Haystack](../products/haystack.md) (deepset) | pipeline hours, files | hosted pipelines | Studio free (100 pipeline hours); Enterprise contact sales |
| [Langflow](../products/langflow.md) | none published | - | no pricing page (free cloud account; no rates) |
| [LiveKit Agents](../products/livekit-agents.md) | agent session minutes; WebRTC participant minutes; downstream GB | agent runtime on LiveKit Cloud; media transport | $0.01 / agent session minute after 1,000 / 5,000 / 50,000 included; Ship from $50, Scale from $500 |
| [LlamaIndex](../products/llamaindex.md) (LlamaCloud) | credits | parsing, retrieval queries, storage | $1.50 / 1,000 credits PAYG; parse 1-25 credits/page; retrieval query 1 credit; storage 100 credits / GB / day |
| [Mastra](../products/mastra.md) | GB-hours, vCPU-hours, connections, egress GB, observability events | hosted agent compute and tracing | $0.25 / GB-hour; $0.25 / vCPU-hour; $10 / 100K events; Starter $25, Team $250 |
| [n8n](../products/n8n.md) | workflow executions | one complete workflow run "regardless of complexity" | Starter EUR 20/month (2.5K); Pro EUR 50 (10K); Business EUR 667 (40K), annual billing |
| [Pipecat](../products/pipecat.md) (Pipecat Cloud) | active agent minute; reserved minute | voice agent runtime | agent-1x $0.01 / min; reserved $0.0005 / min |
| [Vercel AI SDK](../products/vercel-ai-sdk.md) (AI Gateway) | tokens (passthrough); add-on requests | model routing | "no markup and no platform fee"; team ZDR $0.10 / 1,000 requests |
| [Claude Agent SDK](../products/claude-agent-sdk.md) | web search; code execution container-hours | server tools of the Claude API | $10 / 1,000 searches; $0.05 / container-hour after 1,550 free hours / org / month |
| [OpenAI Agents SDK](../products/openai-agents-sdk.md) | web search calls; file search calls; container session | hosted tools | $10.00 / 1k web search calls; $2.50 / 1k file search calls; $0.03 per 20-minute 1 GB container session |
| [Pydantic AI](../products/pydantic-ai.md) (Logfire) | telemetry records; seats | traces/logs/metrics | 10M records free (hard cap); Team $49 + $2 / 1M records + $25 / extra seat |
| other L3 frameworks (autogen, crewai, dspy, genkit, google-adk, langchain, langgraph, letta, llama-stack, microsoft-agent-framework, semantic-kernel, smolagents, strands-agents) | none | - | free software (MIT or Apache-2.0); pay for model tokens (L7) and any hosted runtime |
| L4 protocols ([MCP](../products/mcp.md), [A2A](../products/a2a.md), [AG-UI](../products/ag-ui.md), [ACP](../products/agent-client-protocol.md), [function calling](../products/function-calling.md), [OpenAI-compatible API](../products/openai-compatible-api.md), [OpenAPI](../products/openapi.md), [OTel GenAI](../products/otel-genai.md)) | none | - | open specifications, free; hidden cost = tool definitions as input tokens |
| [Agentic Commerce Protocol](../products/agentic-commerce-protocol.md) | card transaction (via the payment processor) | checkout | Stripe "2.9% + $0.30 per successful transaction for domestic cards"; any agentic-checkout fee UNVERIFIED |
| [Tavily](../products/tavily.md) | API credit | search (basic 1, advanced 2), extract, map, crawl, research | $0.008 / credit PAYG; 1,000 free credits / month |
| [Exa](../products/exa.md) | request; result above 10; page | search, extra results, content | `lite` $4 / 1k requests; `auto` $7 / 1k; $1 / 1k extra results |
| [Brave Search API](../products/brave-search-api.md) | request | web search | $5.00 / 1,000 requests; $5 free credit monthly |
| [Firecrawl](../products/firecrawl.md) | credit | scrape (1/page), search (2 per 10 results), browser interact (2/min) | Hobby $19/month (5,000 credits) ... Growth $399 (500,000) |
| [Browser Use](../products/browser-use.md) | browser-hour; proxy GB | cloud browser time; traffic | $0.06 / browser-hour (US, new accounts), per minute; $5 / GB home-IP proxy |
| [Browserbase](../products/browserbase.md) | browser hour (billed per ms); proxy GB | cloud browser time; traffic | $0.12 / browser-hour (Developer, 100 h incl.); $12 / GB proxy |
| [Playwright MCP](../products/playwright-mcp.md) | none | - | free (Apache-2.0); cost = page snapshots returned as tokens |
| [E2B](../products/e2b.md) | vCPU-second; GiB-second | running sandbox compute | $0.000014 / vCPU-s; $0.0000045 / GiB-s; Pro $150/month |
| [Daytona](../products/daytona.md) | vCPU-hour; memory GiB-hour; storage GiB-hour | reserved sandbox resources | $0.0504 / vCPU-h; $0.0162 / GiB-h; $0.000108 / GiB-h storage after 5 GiB |
| [Composio](../products/composio.md) | tool call; trigger event; connection | tool execution via the hub | 100K calls free (hard cap); Pro $29 then $0.0003 / call; triggers $0.003 |
| [Pinecone](../products/pinecone.md) | read unit; write unit; storage GB-month | queries (1 RU per GB of namespace); upserts; data held | $16-$18 / 1M RU; $4-$4.50 / 1M WU; $0.33 / GB-month; Standard $50 / month minimum |
| [Chroma](../products/chroma.md) | TiB queried; GiB written; GiB-month stored | data scanned per query; ingest; storage | $0.0075 / TiB queried; $2.50 / GiB written; $0.33 / GiB-month |
| [Milvus](../products/milvus.md) (Zilliz Cloud) | vCU (serverless); CU-hour (dedicated); storage GB-month | query/write work; cluster time | $4 / 1M vCUs; dedicated from $126 / month |
| [Weaviate](../products/weaviate.md) | vector dimensions stored; storage GiB; backup GiB | index size | from $0.00465 / 1M dimensions; $45 / month minimum (Flex) |
| [Qdrant](../products/qdrant.md) | cluster CPU, memory, disk | dedicated cluster time | rates only in calculator (UNVERIFIED); free 1 GB cluster |
| [LanceDB](../products/lancedb.md) | none published | - | embedded Apache-2.0 free; Enterprise contact sales |
| [pgvector](../products/pgvector.md) | none | - | free (PostgreSQL License); priced by the Postgres host |
| [Mem0](../products/mem0.md) | add request; retrieval request | memory writes and reads | free 10,000 adds / 1,000 retrievals (first 30 days), then BYOK limits; overage rate unpublished |
| [Zep](../products/zep.md) | credit per Episode (per 350 bytes) | memory ingestion (retrieval free) | Flex $125 / month (50,000 credits), then $25 / 10,000 |
| [Langfuse](../products/langfuse.md) | billable unit (trace + observation + score) | tracing volume | Core $29 (100k units) then $8 / 100k units |
| [LangSmith](../products/langsmith.md) | seat; base trace; extended trace | users; tracing volume, retention | $39 / seat / month (Plus); 0.005 LSU ($0.005) / extra base trace |
| [Braintrust](../products/braintrust.md) | processed data GB; scores; credits | ingest volume; evaluations | Starter 1 GB then $4 / GB; Pro $249 (5 GB) then $3 / GB |
| [Arize Phoenix](../products/arize-phoenix.md) (Arize AX) | spans; GB | trace volume | AX Free 25k spans; Pro $50 (50k spans); overage unpublished |
| [Promptfoo](../products/promptfoo.md) | probe | red-team requests | community free (10k probes/month); Enterprise custom |
| [Temporal](../products/temporal.md) | Action; Active / Retained Storage GBh | durable workflow operations; history held | $50 / 1M Actions; $0.042 / GBh active; $0.00105 / GBh retained; Developer +10% support |
| [Inngest](../products/inngest.md) | execution (run + each step) | durable steps | Pro $99 (1M) then $50 / 1M; Free 50k hard stop |
| [Restate](../products/restate.md) | durable action (+1 per 64 KiB) | journaled operations | Free 100k actions / month; paid rates UNVERIFIED |
| [Trigger.dev](../products/trigger-dev.md) | compute second by machine; invocation | task runtime | Small 1x $0.0000338 / s; $0.000025 / run; Pro $50 incl. $50 credit |

## Scenarios S1-S4
Tool-layer cost only (model tokens excluded). One row per product that sells something metered. How each S1-S4
maps to this layer: S1 = 20 searches / one 10-minute browser or sandbox session at 1 vCPU / 2 GiB / one trace of
41 spans / 20 vector queries / one workflow run of 41 steps. S3 = 120,000 tool calls, 1,000 session-hours, 6,000
traces or runs, 120,000 vector queries.

<!-- SCEN-START -->
| product | S1 (one session) | S2 (2,000 questions) | S3 (always-on, 30 days) | S4 (team of 10 + S3) |
|---|---|---|---|---|
| [Agno (AgentOS Pro)](../products/agno.md) | n/a | n/a | $150.00 | $360.00 |
| [Cloudflare Agents (Durable Objects)](../products/cloudflare-agents.md) | $0.00095 | n/a | $17.50 | $17.50 |
| [Dify Cloud](../products/dify.md) | n/a | n/a | $59.00 | $159.00 |
| [Flowise Cloud (sunsetting)](../products/flowise.md) | n/a | $35.00 | $35.00 | $140.00 |
| [Haystack -> deepset](../products/haystack.md) | n/a | n/a | contact sales | contact sales |
| [LiveKit Cloud (agents)](../products/livekit-agents.md) | $0.1062 | n/a | $600.00 | $600.00 |
| [LlamaCloud (LlamaIndex)](../products/llamaindex.md) | $0.03 | $0 (5,000 of 10,000 free credits) | $169.50 | $169.50 |
| [Mastra Platform](../products/mastra.md) | $0.1291 | n/a | $400.00 | $400.00 |
| [n8n Cloud (EUR list price)](../products/n8n.md) | 1 execution | EUR 20 | EUR 50 | EUR 50 |
| [Pipecat Cloud (Daily)](../products/pipecat.md) | $0.10 | n/a | $600.00 | $600.00 |
| [Vercel AI Gateway](../products/vercel-ai-sdk.md) | $0 | $0 | $0 | $0 |
| [Claude Agent SDK (server tools)](../products/claude-agent-sdk.md) | $0.2 | n/a | $1,200.00 | $1,200.00 |
| [OpenAI Agents SDK (hosted tools)](../products/openai-agents-sdk.md) | $0.20 | $5.00 | $1,200.00 | $1,200.00 |
| [Pydantic AI -> Logfire](../products/pydantic-ai.md) | $0 | $0 | $0 | $174.00 |
| [Tavily (basic search)](../products/tavily.md) | $0.16 | $8.00 | $660.00 | $660.00 |
| [Exa (lite search)](../products/exa.md) | $0.08 | $8.00 | $480.00 | $480.00 |
| [Brave Search API](../products/brave-search-api.md) | $0.10 | $5.00 | $595.00 | $595.00 |
| [Firecrawl (search)](../products/firecrawl.md) | 40 credits ($0) | $19.00 | $399.00 | $399.00 |
| [Browser Use Cloud](../products/browser-use.md) | $0.01000 | n/a | $60.00 (24/7: $43.20) | $60.00 |
| [Browserbase (Developer)](../products/browserbase.md) | $0.02 | n/a | $128.00 (24/7: $94.40) | $128.00 |
| [E2B (1 vCPU / 2 GiB)](../products/e2b.md) | $0.0138 | n/a | $82.80 (24/7 on Pro: $209.62) | $82.80 |
| [Daytona (1 vCPU / 2 GiB)](../products/daytona.md) | $0.0138 | n/a | $82.80 (24/7: $59.62) | $82.80 |
| [Composio (Pro)](../products/composio.md) | $0 | n/a | $35.00 | $35.00 |
| [Pinecone (Standard)](../products/pinecone.md) | $0.00197 (bill min $50) | $2.22 -> $50.00 | $13.82 -> $50.00 | $50.00 |
| [Chroma Cloud](../products/chroma.md) | $0.00084 | $1.97 + $14.31 one-time | $6.92 | $6.92 |
| [Zilliz Cloud serverless (Milvus)](../products/milvus.md) | $0.00200 | $0.3536 | $12.15 | $12.15 |
| [Weaviate Cloud (Flex)](../products/weaviate.md) | $45 min/month | $45.00 | $45.00 | $45.00 |
| [Qdrant Cloud](../products/qdrant.md) | n/a | n/a | n/a | n/a |
| [Zep (memory)](../products/zep.md) | $0 | $0 | $0 | $0 |
| [Mem0 (memory)](../products/mem0.md) | $0 | $0 | UNVERIFIED | UNVERIFIED |
| [Langfuse Cloud (Core)](../products/langfuse.md) | $0 (42 units) | $0 (6,000 units) | $41.16 | $41.16 |
| [LangSmith (Plus)](../products/langsmith.md) | $0 (marginal $0.005) | $0 | $39.00 | $390.00 |
| [Braintrust](../products/braintrust.md) | $0 | $0 | $94.40 Starter / $307.80 Pro | $94.40 / $307.80 |
| [Arize AX (Phoenix hosted)](../products/arize-phoenix.md) | $0 | $0 | n/a (overage unpublished) | n/a |
| [Temporal Cloud (Developer)](../products/temporal.md) | $0.00231 | n/a | $14.11 | $14.11 |
| [Inngest (Pro)](../products/inngest.md) | $0 (42 executions) | n/a | $99.00 | $99.00 |
| [Restate Cloud](../products/restate.md) | $0 (43 actions) | n/a | UNVERIFIED | UNVERIFIED |
| [Trigger.dev (Pro)](../products/trigger-dev.md) | $0.0203 | n/a | $121.83 | $121.83 |
| all others: [autogen](../products/autogen.md), [crewai](../products/crewai.md), [dspy](../products/dspy.md), [genkit](../products/genkit.md), [google-adk](../products/google-adk.md), [langchain](../products/langchain.md), [langgraph](../products/langgraph.md), [letta](../products/letta.md), [llama-stack](../products/llama-stack.md), [microsoft-agent-framework](../products/microsoft-agent-framework.md), [semantic-kernel](../products/semantic-kernel.md), [smolagents](../products/smolagents.md), [strands-agents](../products/strands-agents.md), [langflow](../products/langflow.md), [playwright-mcp](../products/playwright-mcp.md), [promptfoo](../products/promptfoo.md), [lancedb](../products/lancedb.md), [pgvector](../products/pgvector.md), [a2a](../products/a2a.md), [ag-ui](../products/ag-ui.md), [agent-client-protocol](../products/agent-client-protocol.md), [agentic-commerce-protocol](../products/agentic-commerce-protocol.md), [function-calling](../products/function-calling.md), [mcp](../products/mcp.md), [openai-compatible-api](../products/openai-compatible-api.md), [openapi](../products/openapi.md), [otel-genai](../products/otel-genai.md) | n/a | n/a | n/a | n/a |

## Workings
All CALCULATED on 2026-12-08 from the VERIFIED rates on each product page (US list price). Model tokens EXCLUDED (billed at L7). Constants: S1 = 10 min, 20 tool calls, one trace of 41 spans, 20 vector queries; S2 = 2,000 questions with 1 query each over a 1M-vector 1536-dim index; S3 = 6,000 sessions = 1,000 session-hours = 120,000 tool calls = 246,000 spans; 24/7 = 720 h; S4 = 10 seats + S3. "$0" means inside a free allowance.

**Agno (AgentOS Pro)** - No usage meter ("no per-event fees, no token fees and no egress fees"); a live deployment needs Pro $150/mo (3 seats + 1 live connection). S3 = $150. S4 = $150 + 7 extra seats x $30 = $360. Compute is your own cloud bill.

**Cloudflare Agents (Durable Objects)** - Assumption: one session = 1 Durable Object active 600 s at the fixed 128 MB = 75 GB-s, plus 21 DO requests and 21 Worker requests. S1 = 75 x $12.50/1M GB-s + 21 x $0.15/1M + 21 x $0.30/1M = $0.00095 (before the included allowance). S3: 6,000 x 75 = 450,000 GB-s - 400,000 included = 50,000 GB-s, "rounded up to the next billable unit" = 1,000,000 GB-s x $12.50/1M = $12.50; 126,000 DO requests < 1M included; + $5 monthly minimum = $17.50 (without the round-up it would be $5.63). S4 = S3 (no seats).

**Dify Cloud** - Plan fee only, bring-your-own model key (message credits are only consumed by Dify-provided models; credits per call UNVERIFIED). S3 = Professional $59/workspace/month. S4 = Team $159/month (Professional caps at 3 members).

**Flowise Cloud (sunsetting)** - Assumption: 1 prediction per question/session. S2 = 2,000 predictions -> Starter $35 (10,000/month). S3 = 6,000 -> Starter $35. S4 = Pro $65 (5 users) + 5 x $15 = $140. Vendor announced wind-down (see page).

**Haystack -> deepset** - Studio is free (1 user, 100 pipeline hours); production hosting is Enterprise "Custom".

**LiveKit Cloud (agents)** - S1 marginal = 10 agent-session min x $0.01 + 10 participant min x $0.0005 + 41 observability entries x $0.00003 = $0.1062 (inside Build's 1,000 free minutes it is $0). S3: 1,000 h = 60,000 agent-session minutes. Ship: $50 + (60,000 - 5,000) x $0.01 = $600.00; Scale: $500 + (60,000 - 50,000) x $0.01 = $600.00. Participant minutes/bandwidth excluded. S4 = S3 (no seat price).

**LlamaCloud (LlamaIndex)** - Retrieval query = 1 credit; storage = 100 credits/GB/day; PAYG $1.50 / 1,000 credits; 10,000 free credits/month. Parsing the corpus is excluded (index assumed built). S1 = 20 x $1.50/1,000 = $0.03 marginal. S2 = 2,000 query credits + 1 GB x 100 x 30 = 3,000 storage credits = 5,000 credits < 10,000 free -> $0. S3 = (120,000 + 3,000 - 10,000) x $1.50/1,000 = $169.50 (Pro $500 with 400,000 credits is dearer). S4 = S3.

**Mastra Platform** - 1 vCPU / 2 GB per session. S1 = 0.333 GB-h x $0.25 + 0.167 vCPU-h x $0.25 + 41 events x $10/100K = $0.1291 marginal. S3 on Team: $250 + memory 2,000 GB-h (< 3,600 included) $0 + (1,000 - 400) vCPU-h x $0.25 = $400; 246,000 events < 10M included (Starter would be $570). S4 = S3 (unlimited users).

**n8n Cloud (EUR list price)** - Prices are published in EUR only (no USD shown; not converted). Meter = workflow execution "regardless of complexity"; assumption 1 session or question = 1 execution. S2 = 2,000 executions -> Starter EUR 20/mo (2.5K). S3 = 6,000 -> Pro EUR 50/mo (10K), annual billing. S4 = S3 (no seat price).

**Pipecat Cloud (Daily)** - agent-1x active minute $0.01. S1 = 10 x $0.01 = $0.10 (agent-2x: $0.20). S3 = 60,000 min x $0.01 = $600 (agent-2x $1,200). Reserved (always-on) agents add $0.0005/min while turned on. S4 = S3.

**Vercel AI Gateway** - Token passthrough "no markup and no platform fee"; tokens billed at L7 rates. Optional team ZDR add-on $0.10 / 1,000 requests: S3 with 126,000 model requests = $12.60.

**Claude Agent SDK (server tools)** - Only if the 20 tool calls are Claude API web searches at $10 / 1,000. S1 = 20 x $0.01 = $0.20; S3 = 120,000 x $0.01 = $1,200; S4 = S3. Code execution instead: 1,000 container-hours < 1,550 free hours/org = $0 (5-minute minimum per execution).

**OpenAI Agents SDK (hosted tools)** - Web search $10.00 / 1k calls: S1 = $0.20, S3 = $1,200. S2 = 2,000 file-search calls x $2.50/1k = $5.00 (1 GB storage within the free 1 GB). S4 = S3.

**Pydantic AI -> Logfire** - Assumption 1 telemetry record per span: S3 = 6,000 x 41 = 246,000 records < 10M on Personal (hard-capped at $0). S4 needs a team plan: Team $49 (5 seats) + 5 x $25 = $174 (records still within 10M).

**Tavily (basic search)** - 1 basic search = 1 credit, PAYG $0.008/credit, 1,000 free credits/month. S1 = 20 x $0.008 = $0.16 marginal (free in practice). S2 = (2,000 - 1,000 free) x $0.008 = $8.00. S3 = Growth $500 (100,000 credits) + 20,000 x $0.008 = $660 (pure PAYG $960; overage on Growth assumed at the PAYG rate). S4 = S3.

**Exa (lite search)** - `lite` $4 / 1k requests (up to 10 results). S1 = 20 x $0.004 = $0.08; S2 = $8.00 (covered by the $10 monthly free balance on Starter); S3 = 120 x $4 = $480 (`auto` $7/1k: $840). S4 = S3.

**Brave Search API** - $5.00 / 1,000 requests, $5 free credit monthly. S1 = $0.10 (inside credit). S2 = 2,000 x $0.005 - $5 = $5.00. S3 = 120,000 x $0.005 - $5 = $595. S4 = S3.

**Firecrawl (search)** - Search = 2 credits per 10 results. S1 = 20 x 2 = 40 credits (Free 1,000). S2 = 4,000 credits -> Hobby $19/mo (5,000). S3 = 240,000 credits -> Growth $399/mo (500,000) beats Standard $99 + 140,000 x $0.0025 = $449. S4 = S3.

**Browser Use Cloud** - $0.06 / browser-hour (US, new accounts), per minute. S1 = 10/60 x $0.06 = $0.01. S3 = 1,000 h x $0.06 = $60; 720 h = $43.20. Proxy GB extra.

**Browserbase (Developer)** - Developer $20/mo with 100 browser-hours, then $0.12/h. S1 = 1/6 h x $0.12 = $0.02. S3 = $20 + 900 x $0.12 = $128; 720 h = $20 + 620 x $0.12 = $94.40 (Startup $99 + 500 x $0.10 = $149). S4 = S3.

**E2B (1 vCPU / 2 GiB)** - $0.000014 / vCPU-s + $0.0000045 / GiB-s = 0.000023 $/s. S1 = 600 s = $0.0138 (default 2 vCPU / 0.5 GiB: $0.0181). S3 = 3,600,000 s x 0.000023 = $82.80 on Hobby ($0 plan, 10 concurrent, 1-h max run; first month inside the one-time $100 credit). Pro adds $150. 24/7 needs Pro (24-h max continuous run): $150 + 2,592,000 s x 0.000023 = $209.62. S4 = S3.

**Daytona (1 vCPU / 2 GiB)** - $0.0504 / vCPU-h + $0.0162 / GiB-h = $0.0828/h. S1 = $0.0138; S3 = 1,000 h = $82.80; 720 h = $59.62. $200 free compute; storage beyond 5 GiB extra. S4 = S3.

**Composio (Pro)** - Hobby 100K tool calls/month hard cap. S3 = 120,000 calls -> Pro $29 + 20,000 x $0.0003 = $35 (upper bound: Pro's "$29 of included usage credit" may absorb it). S4 = S3 (unlimited team members).

**Pinecone (Standard)** - Index = 1,000,000 x 1,536 x 4 B = 6.144 GB (float32, no metadata). Query = 1 RU per GB of namespace = 6.144 RU, at $16 / 1M RU (low end of $16-$18). S1 = 20 x 6.144 x $16/1M = $0.00197. S2 = $0.1966 reads + 6.144 GB x $0.33 = $2.03 storage = $2.22; S3 = $11.80 + $2.03 = $13.82. Standard has a $50/month minimum usage, so every month bills $50 (Builder: $20 flat, usage beyond its limits blocked). S4 = S3 (no seats).

**Chroma Cloud** - Query = TiB scanned x $0.0075 = 0.005588 TiB x $0.0075 = $0.0000419/query; storage 5.722 GiB x $0.33 = $1.89/month; initial write 5.722 GiB x $2.50 = $14.31 once. S1 = $0.00084; S2 = $0.0838 + $1.89 = $1.97; S3 = $5.03 + $1.89 = $6.92. Starter $0 plan; network egress ignored. S4 = S3 (Starter allows 10 members).

**Zilliz Cloud serverless (Milvus)** - Read ~25 vCU per query on 1M x 1536-dim (docs example) x $4 / 1M vCU = $0.0001/query. Storage 6.144 GB x $0.025/GB-month = $0.1536 (rate from a dedicated-cluster docs example; serverless rate UNVERIFIED). S1 = $0.00200; S2 = $0.2 + $0.1536 = $0.3536; S3 = $12.00 + $0.1536 = $12.15. S4 = S3.

**Weaviate Cloud (Flex)** - Dimensions stored 1,000,000 x 1,536 = 1.536B x $0.00465 / 1M = $7.14 + storage ("from $0.12 / GiB"); usage is under the "$45 / month" minimum, so S2-S4 bill $45. Rates are "from" prices; time unit of the dimension rate not printed.

**Qdrant Cloud** - Per-resource rates only in the interactive calculator (UNVERIFIED); free 1 GB cluster too small for a 6 GB index.

**Zep (memory)** - S3: 6,000 memory adds x 1 credit (episodes <= 350 bytes) = 6,000 credits < 10,000 free/month; retrieval is not metered. Larger episodes add 1 credit per extra 350 bytes; over 10,000 -> Flex $125.

**Mem0 (memory)** - Free: 10,000 retrievals/month (BYOK after 30 days); S3 needs 120,000 retrievals and the usage-based overage rate is "shown when you turn it on" (not published).

**Langfuse Cloud (Core)** - Unit = trace + observation + score. S1 = 1 + 41 = 42 units (marginal 42 x $8/100k = $0.00336). S2 = 2,000 x 3 = 6,000 units < Hobby 50k. S3 = 6,000 x 42 = 252,000 units; Core $29 (100k incl.) + 152,000 x $8/100k = $41.16 (linear proration assumed). S4 = S3 (unlimited users).

**LangSmith (Plus)** - Trace = one execution regardless of spans; extra base trace 0.005 LSU = $0.005 (1 LSU = $1). S2 = 2,000 < Developer's 5k free. S3 = 6,000 < Plus's 10k included -> 1 seat $39. S4 = 10 x $39 = $390 (extended-retention upgrades would add $0.0025/trace).

**Braintrust** - ASSUMPTION 100 KB per span (bytes per trace are not published): S1 = 4.1 MB, S2 = 0.4 GB (inside Starter's 1 GB). S3 = 6,000 x 4.1 MB = 24.6 GB: Starter (24.6 - 1) x $4 = $94.40; Pro $249 + (24.6 - 5) x $3 = $307.80. Unlimited users, so S4 = S3.

**Arize AX (Phoenix hosted)** - AX Free 25k spans; Pro $50 with 50k spans. S3 = 246,000 spans > 50k and the overage rate is not published. Phoenix self-hosted: $0 licence (Elastic License 2.0).

**Temporal Cloud (Developer)** - 42 Actions per run (1 workflow start + 41 activities). S1 = 42 x $50/1M x 1.10 (Developer support = 10% of usage) = $0.00231. S3 = 252,000 Actions x $50/1M = $12.60 + storage (100 KB history/run assumed: active $0.004 + retained $0.227) = $12.83; x 1.10 = $14.11. Business would bill its $500 minimum. S4 = S3 (no seats).

**Inngest (Pro)** - Executions = runs x (steps + 1) = 42 per session. S3 = 252,000 > Free 50k (hard pause) -> Pro $99 (1M included). S4: 10 seats <= 15 included -> $99.

**Restate Cloud** - 43 actions per run; S3 = 258,000 > Free 100k; paid-plan prices not readable on the page.

**Trigger.dev (Pro)** - Default Small 1x $0.0000338/s + $0.000025/run. S1 = 600 x $0.0000338 + $0.000025 = $0.0203. S3 = 3,600,000 s x $0.0000338 + 6,000 x $0.000025 = $121.83 usage. Pro $50 includes $50 usage credit, so the bill = $50 + ($121.83 - $50) = $121.83 (Hobby $10 with $10 credit gives the same total but caps at 5 members). S4 = Pro (25 seats included) = $121.83.
<!-- SCEN-END -->

## What the pricing pages don't tell you
Quotes are from the vendor pages named. All were read on 2026-12-08 and are VERIFIED unless marked.

**Rounding and minimums**
- Cloudflare Durable Objects rounds the overage up a whole million: "This billable usage is rounded up to the next
  billable unit before the corresponding rate is applied. For example, 500,000 GB-s of billable compute duration is
  rounded up to 1,000,000 GB-s" (https://developers.cloudflare.com/durable-objects/platform/pricing/). In S3, $5.63 becomes $17.50.
- Pinecone bills a minimum per plan: Standard "$50/month", Enterprise "$500/month". Builder is "$20/month (flat)"
  and "additional usage beyond Builder limits is blocked rather than billed" (https://docs.pinecone.io/guides/manage-cost/understanding-cost.md).
  A query costs "1 RU for every 1 GB of namespace size, with a minimum of 0.25 RUs per query", so read cost grows with
  index size, not with top_k.
- Weaviate Flex has a "$45 / month" minimum, which is above the S2-S4 usage (https://weaviate.io/pricing).
- Claude code execution: "Execution time has a minimum of 5 minutes." Files in the request bill container time even
  if the tool is never called (https://platform.claude.com/docs/en/about-claude/pricing).
- OpenAI hosted containers bill "per 20-minute session per container", so a 10-minute run pays for 20 (https://platform.openai.com/docs/pricing).
- Trigger.dev: "a wait of 5 seconds or less is billed in full" (https://trigger.dev/pricing).
- Temporal Business is the "Greater of $500/mo or 10% of Usage Spend" (https://docs.temporal.io/cloud/pricing).

**Idle billing (what bills when nothing happens)**
- Pipecat Cloud: "Reserved agents are always-on. Billing is per reserved minute, and stops only when the reserved
  agent is turned off." (https://www.daily.co/pricing/pipecat-cloud/)
- Cloudflare: "Pending I/O operations keep an object in memory for up to 15 minutes each", and that time bills as duration.
- Daytona: stopped and paused sandboxes are "Billed for reserved disk only"; snapshots stay billed after deletion
  (https://www.daytona.io/docs/en/billing.md). E2B, by contrast: "Once a sandbox is paused, killed or times out,
  compute billing stops immediately" (https://docs.e2b.dev/billing.md). Paused-storage fees: none listed (UNVERIFIED that there are none).
- Temporal: open (waiting) workflows accrue Active Storage at $0.042/GBh, 40x the retained rate. Fairness adds
  "an additional 0.1 Action ... per Action in that Namespace during each hour the feature is on".
- Zilliz: storage is billed "even when the cluster is suspended".
- LangSmith Agent Server dedicated deployments are charged at all times, whether or not they serve traffic (see the page).

**Overage, hard caps and limits that force an upgrade**
- Hard stops: Inngest Free: "no metered overage — execution pauses once you hit the free quota"
  (https://www.inngest.com/pricing). Composio Hobby: hard-capped, "usage pauses until the next month". Exa: "requests
  return 402 Payment Required" when credit runs out. Pydantic Logfire Personal: "Once you hit the limit, ingestion
  pauses". Chroma usage limits: "pausing of the service". E2B without a card: "your workspace is blocked once your credits run out".
- Overage rates not published: n8n ("overage charges may apply" with no rate), Mem0 (rate "shown when you turn it on"),
  Arize AX span overage, Restate paid plans, Inngest span-data overage.
- Concurrency as a price: E2B Hobby 10 concurrent sandboxes (Pro 100, +500 slots for $500/month); Browser Use unlocks
  concurrency by total amount paid; LiveKit 5 / 20 / up to 600 concurrent agent sessions; Firecrawl 2-100 concurrent browsers.
- Run-length caps: E2B continuous runtime is 1 h on Hobby and 24 h on Pro, so an always-on agent needs Pro plus daily pause/resume.

**Things you pay for even if you delete them**
- Langfuse: "Units are counted when Langfuse ingests them, so deleting data or data retention does not lower them"
  (https://langfuse.com/docs/administration/billable-units.md). Braintrust: "After you exceed your monthly quota,
  deleting data does not lower processed data" (https://www.braintrust.dev/pricing).
- Firecrawl: "A page that responds with an error status such as 403 or 404 ... costs 1 credit". Zilliz: deleting a
  key that does not exist costs 1 vCU. Pinecone: an upsert that overwrites a record also bills for the old record.

**Meters that multiply quietly**
- Step-metered durable execution: Inngest counts "runs x (steps + 1)": "A multi-step AI agent with tool calls,
  retries, or sub-agent handoffs can use significantly more — often 10+ executions per run". Restate bills "one
  action per started 64KiB of data". Temporal Schedules cost 3 Actions per run, and HA replication applies "a 2x multiplier".
- Auto-upgrades: LangSmith "Auto-upgrades increase your bill". Online evaluators and thread rules move base traces
  to extended retention (https://docs.langchain.com/langsmith/usage-and-billing.md).
- Langfuse counts units its own features create ("LLM-as-a-Judge ... create them"). Braintrust Loop/Patterns use
  credits "even with your own provider key".
- Tool definitions are input tokens on every request (MCP, function calling): Anthropic counts "The total number of
  input tokens sent to the model (including in the tools parameter)" and adds a tool-use system prompt of 286 tokens;
  web search results "count as input tokens" in later turns too. Playwright MCP returns a full accessibility snapshot
  per call by default.
- Search depth: Tavily advanced search = 2 credits, research calls up to 250 credits ($2.00). Exa charges
  "$1 / 1k results" above 10 results. Firecrawl JSON/question formats add 4 credits per page.

**Expiring credits and promotions**
- Firecrawl: "Hobby, Standard and Growth credits do not roll over"; bought credits "expire if you cancel your subscription".
  LlamaCloud credits "expire one year after purchase"; monthly credits do not carry over. Braintrust credits "reset
  monthly and don't roll over". Composio: "Unused credit expires at the end of each billing month".
  Exa's free balance "resets to $10 on the first day of every calendar month. The grant does not accumulate".
- One-time vs monthly: E2B "$100 (one-time)"; Temporal "$150 in credits" for 90 days; Browser Use "Top-ups never expire".
- Promotions that will end: Weaviate data transfer "currently incur no additional cost for a limited promotional period";
  Pinecone embedding allowances doubled until 2026-12-31.

**Licences that act like prices**
- n8n Sustainable Use License: "only for your own internal business purposes or for non-commercial or personal use".
- Dify: "you may not use the Dify source code to operate a multi-tenant environment" and may not remove the logo.
- Inngest server: SSPL (Apache 2.0 Future License). Restate: BSL 1.1, no "Public Restate Platform Service". Arize Phoenix: Elastic License 2.0.

**Price changes found (last 12 months)**
- Browser Use: US browser-hour rose from $0.02 to $0.06 for projects created on or after 2026-11-13 ("US projects
  created before 13 Nov 2026 keep $0.02/h").
- Zep: Flex went from $25/month (20,000 credits) to $125/month (50,000 credits). Overage went from $25 / 20,000 to $25 / 10,000
  (VERIFIED-ARCHIVE, snapshot 2025-12-25).
- Temporal: the 2025-12-10 snapshot shows "Essentials Starting at $100/mo" and "$1,000 in credits". Today it shows Developer with no base fee (+10% support)
  and "$150 in credits" (VERIFIED-ARCHIVE).
- Mem0: Starter/Growth/Pro plans "no longer sold to new accounts" since 2026-10-26.
- LangSmith: "Usage-based pricing replaced per-run and uptime pricing on October 1, 2026" (Agent Server).
- Cloudflare: SQLite-backed Durable Object storage billing started January 2026.
- Firecrawl: prices "Effective September 4, 2026". Dify: plan limits change "starting December 14" (2026).
- Flowise: vendor wind-down announced (code freeze 2026-08-10, repo archived 2026-08-31). Cloud plans were still listed today.

## Related
- [Pricing hub](../pricing.md) · [Meters glossary](../meters-glossary.md)
- [L5 Tools and services](../layers/l5-tools-services.md)
