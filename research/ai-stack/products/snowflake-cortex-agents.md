---
title: Snowflake Cortex Agents
layer: L6
also_layers: [L1]
role: managed-platform
operated_by: provider-managed  # Snowflake (managed service inside a Snowflake account)
license: proprietary (usage-billed)
maturity: documented as a current product, stage label not stated on the overview page (Snowflake docs, accessed 2026-12-08); GA date unknown
vendor: Snowflake
l6_test: met
---
# Snowflake Cortex Agents
Cortex Agents is Snowflake's managed service for building and running agents next to the data in a Snowflake account. An agent is a schema-level database object (model, tools, instructions) that you create with Snowsight, SQL commands or the REST API and call through an `agent:run` REST endpoint. Snowflake runs the orchestration loop, the Python sandbox and the thread storage. It is NOT a framework you host yourself, and it is NOT Snowflake Intelligence/CoWork (those are end-user chat apps that call agents). The docs mention the UI names "Snowflake CoWork" and "Cortex Code" as places where users interact with agents; earlier material used "Snowflake Intelligence" (name change: UNVERIFIED, not checked on a dated source).

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: Snowflake compute, warehouses, Cortex model hosting (models chosen per agent or `auto`)
- Speaks: REST (`agent:run`, threads), MCP as client (MCP connectors) and as server (Snowflake-managed MCP server exposes agents)
- Alternatives (same layer): [Bedrock AgentCore](bedrock-agentcore.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), [Claude Managed Agents](claude-managed-agents.md)
- Differs from the cloud ones: you define a declarative object, not code; the tool set is centred on Snowflake data.

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "fully managed agentic platform for building and running AI agents ... without requiring you to build or operate your own orchestration loop, runtime, or sandbox infrastructure" | https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents , 2026-12-08 |
| T2 agent lifecycle as service resource | met | Agent is a schema-level object; create in Snowsight/SQL/REST; permanent agents persist "until dropped"; call by `agent:run`. Update/ALTER and versioning not read | same |
| T3 agent-ops facility beyond inference | met | Threads persist context; "review threads, logs, and traces", feedback, evaluations; code-execution sandbox | same |

Verdict: L6 (T2 update/versioning detail unread, but create, run and drop are documented)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Declarative agent object: model, tools, orchestration/planning/response instructions. No user code container | VERIFIED | https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents (2026-12-08) |
| Frameworks accepted | None; Snowflake's own plan, use tools, reflect loop. Custom logic via stored procedures/UDFs | VERIFIED | same |
| Session / state | Thread object holds context; client references the thread ID. Temporary agents last for the session | VERIFIED | same |
| Memory | Thread-level conversation context only; long-term memory unknown | VERIFIED / unknown | same |
| Identity / auth | Caller needs SNOWFLAKE.CORTEX_USER or CORTEX_AGENT_USER database role, privileges on the agent and on tool objects; permissions come from the request's Snowflake context | VERIFIED | same |
| Tools / MCP | Cortex Analyst, Cortex Search, Python code-execution sandbox, Data to Chart, custom tools, agent skills, MCP connectors to remote servers, web search, agent toolsets (reference other agents). Analytical search is Public Preview | VERIFIED | same |
| Observability | Monitoring of requests, threads, logs, traces; feedback ratings; evaluations. OpenTelemetry export: unknown | VERIFIED | same |
| A2A | Not mentioned on the page (unknown) | UNVERIFIED | same |
| Pricing unit | Orchestration charged by tokens; Cortex Analyst per token; Cortex Search by index size and time; custom tools by warehouse time. Rates are in the Service Consumption Table PDF (not read) | VERIFIED (structure only) | same, cost section |
| Regions | Commercial regions (per-model list on a separate page) plus several US government regions via cross-region inference | VERIFIED | same |

## Limits and gotchas
- Default REST limit 1,000 requests/minute per account, 500 burst, shared by all agents; HTTP 429 beyond it.
- Not callable from Streamlit in Snowflake with a warehouse runtime (use container runtime).
- In FedRAMP High Plus/DoW regions and Commercial Gov N. Virginia, the code-execution tool and MCP connectors are unavailable; Azure US Gov Virginia (non-FedRAMP High) is unsupported.
- Cost is spread across several meters; an orchestration budget and resource budgets exist to cap it.
- Vendor warns that LLM answers and citations are not guaranteed accurate.
- GA date: unknown (not on this page).

## Run it locally?
No. It is a Snowflake-hosted service; there is no self-hosted runtime.

## Pricing
Checked 2026-12-08 · pricing page: https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf ("Snowflake Service Consumption Table", "Effective: December 3, 2026"; the live URL returned HTTP 403 to curl, so the table was read from a Wayback copy fetched 2026-12-08 = VERIFIED-ARCHIVE). Region used: AWS US East (Northern Virginia), On Demand. Credit prices: https://www.snowflake.com/en/pricing-options/ not fetched; prices below come from Tables 2(a) and 2(b) of the PDF.
Unit prices (Table 2): Platform Credit US East (N. Virginia) = Standard $2.00 / Enterprise $3.00 / Business Critical $4.00 / VPS $6.00. AI Credit On Demand = "Global $2.00; Regional $2.20" (same in every edition; Capacity discounts down to $1.88 at ACV $40M+). Scenario figures use the Global AI Credit $2.00 and Standard-edition Platform Credit $2.00.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Table 6(d) "Snowflake CoWork, Cortex Agents, & Cortex Analyst via Snowflake CoWork or Cortex Agents": AI Credits per million tokens (input / output / cache write / cache read) | LLM orchestration tokens of the agent, and Cortex Analyst's own model use when called through an agent | claude-sonnet-5-5: 1.30 / 6.50 / 1.625 / 0.065 AI credits per 1M = **$2.60 / $13.00 / $3.25 / $0.13 per 1M** (CALCULATED ×$2.00). Other rows (credits per 1M, in / out / cache write / cache read): claude-opus-5-5 2.60 / 13.00 / 3.25 / 0.13 (= $5.20 / $26.00 / $6.50 / $0.26 per 1M); claude-haiku-5-5 0.065 / 0.325 / 0.082 / 0.007; claude-fable-5-2 5.20 / 26.00 / 6.50 / 0.13 | per token; "Snowflake-managed compute (AI Credits per one million Tokens)" | VERIFIED-ARCHIVE: row "claude-sonnet-5-5  1.30  6.50  1.625  0.065" | PDF p.21 |
| Cortex Tools | tool calls made by agents | "0 AI Credits per 1k Tool Calls for Snowflake-managed and third-party agents to access Snowflake endpoints"; "8 AI Credits per 1k Tool Calls for third-party agents to access non-Snowflake endpoints" (= $0.016 per call at $2.00/credit, CALCULATED) | per 1,000 calls | VERIFIED-ARCHIVE | PDF p.24, Table 6(g) |
| Cortex Analyst (API) | text-to-SQL messages when the Analyst API is called directly | "67 Platform Credits per 1,000 messages" (= $0.134 per message at $2.00 Standard / $0.201 Enterprise, CALCULATED). Footnote: "This pricing will only be applicable when using the Cortex Analyst API." Via agents the token table 6(d) applies instead | per message | VERIFIED-ARCHIVE | PDF p.24 |
| Cortex Search | retrieval index served | "6.3 AI Credits per GB/mo of indexed data" (= $12.60 per GB-month, CALCULATED) | per GB of indexed data per month | VERIFIED-ARCHIVE | PDF p.24 |
| Batch Cortex Search | batch retrieval | "0.12 AI Credits per GB/hr of indexed data" (= $0.24 per GB-hour, CALCULATED) | per GB-hour | VERIFIED-ARCHIVE | PDF p.24 |
| Virtual warehouse (run by SQL / custom tools / Analyst SQL) | compute for SQL that tools trigger | Standard warehouse XS = 1 Platform Credit/hour (S 2, M 4, L 8 ...); Gen 2 XS AWS 1.35 | per second, 60-second minimum on every start/resume | VERIFIED-ARCHIVE | PDF pp.1-2, Table 1(a)/(b) |
| Cloud Services | metadata/optimiser layer | "4.4 Credits per hour" of cloud-services compute, free while daily cloud services use ≤ 10% of daily warehouse credits | per hour | VERIFIED-ARCHIVE | PDF p.1 |
| Storage | data (and thread data) at rest | $23.00 per TB per month On Demand, AWS US East | per average TB per month | VERIFIED-ARCHIVE | PDF p.6, Table 3(a) |
| Data transfer | egress | AWS US East same region $0.00; other region of same cloud $20/TB; other cloud or internet $90/TB | per TB | VERIFIED-ARCHIVE | PDF p.13, Table 4(a) |
| Dynamic Model Routing | model auto-routing | "0.10 AI Credits per one million input tokens / output tokens / cache write tokens", charged "in addition to the standard consumption pricing of the underlying model" | per 1M tokens | VERIFIED-ARCHIVE | PDF p.24, footnote 25 |
| Agent object, threads, session | the agent itself | no separate meter found in the table; no per-session or per-hour rate | n/a | UNVERIFIED (docs cost page not read; "orchestration budget" not read) | PDF |

**Modifiers:** prompt caching is a separate rate (cache write 1.625 / cache read 0.065 AI credits per 1M for sonnet-5-5; read = 5% of input). Long-context variants are separate rows (e.g. claude-haiku-5-5-long-context 0.325 / 1.625). Region: Regional AI Credit $2.20 vs Global $2.00; Platform Credit varies by region (e.g. AWS EU Frankfurt Standard $2.60, Tokyo $2.85). Edition changes only Platform Credits, not AI Credits. No batch discount for agents found. No spot/priority tiers.
**Free tier and credits:** none found in the table (the trial credits on the pricing-options page were not fetched). Footnote 23: some Gemini models are "available under promotional pricing for a limited time. Prices will increase by 100% on January 1, 2027".
**Tier gates:** Standard/Enterprise/Business Critical/VPS change only the Platform Credit price; VPS "only available if specified on an Order Form" with "a separate annual fee per deployment". Cortex Agents availability by edition: unread. Government regions lack Platform Credits at Standard/Enterprise (Business Critical and up only).
**Limits that act like prices:** REST 1,000 requests/minute per account (see Limits). Provisioned Throughput is a reservation: 0.08 Platform Credits per PTU-hour on AWS, 0.10 on Azure, 1-month term, "non-cancellable ... non-refundable" and billed "regardless of your actual usage of the reserved Snowflake AI Feature" (Table 6(h)); does not apply to agents unless the model supports it (unread).
**Idle / hidden costs:** Warehouses: "When a Virtual Warehouse or Compute Node is suspended, it does not use any Platform Credits" but "when a Virtual Warehouse ... is started or resumed, a minimum of one minute's worth of Platform Credits will be consumed" (PDF p.1); an auto-suspend delay therefore bills idle minutes. Cortex Search bills indexed GB every month whether or not it is queried ("6.3 AI Credits per GB/mo of indexed data"). Storage of data and threads. Tool calls to non-Snowflake endpoints cost $0.016 each. Model inference is on the same Snowflake invoice (AI Credits) at the Table 6(d) rates, about 30% above the Cortex Complete/Table 6(b) rates for the same model (sonnet-5-5: 1.30 vs 1.00 input).
**Scenarios (CALCULATED; Global AI Credit $2.00, model claude-sonnet-5-5, all tokens uncached unless stated; warehouse optional):**
- S1: tokens 60,000/1M × $2.60 + 8,000/1M × $13.00 = $0.156 + $0.104 = $0.26. Tool calls to Snowflake endpoints 20 × $0 = $0. Agent runtime/session-hour: no meter. Optional warehouse for SQL tools if one XS Standard warehouse runs for the whole 10 min: 10/60 h × 1 credit × $2.00 = $0.33 (Enterprise $0.50); active-only 2 min: floored at 60 s per start, 2/60 × $2.00 = $0.07. Total $0.26 platform-light, $0.59 with a warehouse wall-clock.
- S2: 0.5M × $2.60 + 0.5M × $0.13 + 0.1M × $13.00 = $1.30 + $0.065 + $1.30 = $2.665. Retrieval: Cortex Search = $12.60 per indexed GB-month (index size not given in S2, so the amount is not added).
- S3: 360 × $2.60 + 48 × $13.00 = $936 + $624 = $1,560/month. 120,000 tool calls × $0 = $0 (Snowflake endpoints; $1,920 if all hit non-Snowflake endpoints: 120 × 8 × $2). Warehouse if kept running 720 h: 720 × 1 × $2.00 = $1,440 (XS Standard; optional, not in total). Cortex Search per GB-month extra. Total $1,560 (tokens + tool calls).
- S4: Snowflake lists no per-seat agent licence (seats n/a, users need accounts and the CORTEX_USER role). 20M in + 2M out: 20 × $2.60 + 2 × $13.00 = $78. Plus S3 $1,560 = $1,638/month.
**Price history (last 12 months):** not checked: Wayback CDX/availability calls to the PDF were refused/rate-limited (price-platforms-h2.md; this run's CDX call also failed). The copy read here is the one effective 2026-12-03. Footnote 23 documents a scheduled +100% change on 2027-01-01 for some Gemini models.

## Sources
- https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents (VERIFIED, 2026-12-08; its .md variant also read)
- https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf (VERIFIED-ARCHIVE 2026-12-08: live URL 403 to curl; copy via https://web.archive.org/web/2026/https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf, effective date in document 2026-12-03; pages 1-6, 12-13, 17-25 read)
- https://www.snowflake.com/en/pricing-options/ (referenced, not fetched)
