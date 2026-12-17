---
title: Pricing compared - managed agent platforms (L6)
layer: L6
---
# Pricing compared - managed agent platforms (L6)

Part of the pricing pass (checked 2026-12-08). See [Pricing hub](../pricing.md) and
[Meters glossary](../meters-glossary.md). Every rate below comes from the "## Pricing" section of the linked
product page, where the verbatim quote, URL and access date are kept.

An L6 bill almost always has several meters at once: a runtime meter (what the platform sells as "hosting"), model
tokens (usually the L7 list price, sometimes repriced in credits/DBUs), and per-call fees for tools, search, memory
and retrieval. The table lists the meter that dominates each bill first. Region: US list price (us-east or the
vendor's default) unless stated.

## Meters
| product | meter (vendor's name) | function it measures | headline rate | evidence |
|---|---|---|---|---|
| [Bedrock AgentCore](../products/bedrock-agentcore.md) | Runtime microVMs v2 CPU / Memory (arm, consumption); Gateway API Invocations; Web Search; Memory events/records | agent compute (CPU only while active, memory across the session); tool calls; searches; memory | $0.1276 / vCPU-hour + $0.0169 / GB-hour; $0.005 / 1,000 invocations; 5,000 searches free then $7.00 / 1,000 | VERIFIED |
| [Bedrock Agents (Classic)](../products/bedrock-agents.md) | none for orchestration ("no charge for Bedrock Agents Classic itself"); Managed KB storage / Retrieve | model tokens + knowledge base | $0 platform; KB $5.00 / GB-month, $1.00 / 1,000 Retrieve calls | VERIFIED (closed to new customers 2026-07-30) |
| [Azure AI Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) | Hosted agents vCPU (hour) / Memory (GiB-hour); Code Interpreter; File Search Storage; Web/Custom Search | allocated container compute per session; sandbox sessions; vector storage; search | $0.0994 / vCPU-hour + $0.0118 / GiB-hour (us-east); $0.033 / session; $0.11 / GB-day (1 GB free); $14 / 1,000; prompt agents $0 | VERIFIED |
| [Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md) | Agent Compute; Agent Memory; Agent Storage; Agent Gateway (as vCPU-h) | allocated runtime CPU/RAM; storage; gateway calls | $0.085 / vCPU-hour + $0.009 / GiB-hour; $0.30 / GiB-month; 15,000 gateway calls = 1 vCPU-hour | VERIFIED |
| [Alibaba Cloud AgentRun](../products/alibaba-cloud-agentrun.md) | FC Agent Sandbox (Std) vCPU / memory / disk by state | sandbox compute (runtime meter not found) | USD 0.01224 / vCPU-hour + 0.006012 / GiB-hour (Std) | VERIFIED (sandbox); runtime UNVERIFIED |
| [OCI Generative AI Agents](../products/oci-generative-ai-agents.md) | "OCI Generative AI Agents" per 10,000 Transactions; Knowledge Base Storage | agent traffic (a transaction = a character, SECONDARY); KB data held | USD 0.003 / 10,000 transactions; USD 0.0084 / GB-hour | VERIFIED rate (price API) |
| [Claude Managed Agents](../products/claude-managed-agents.md) | Session runtime; tokens at model rates; web search | session time in `running` status; model use; searches | $0.08 / session-hour; Sonnet 5.5 $2 / $10 per 1M; $10 / 1,000 searches | VERIFIED |
| [OpenAI Agents API](../products/openai-agents-api.md) | Containers (Hosted Shell and Code Interpreter); web search; File search storage / tool call; model tokens | sandbox container sessions; searches; vector storage and retrieval; model use | 4 GB $0.12 per 20-minute session (1 GB $0.03), per minute, 5-minute minimum; $10 / 1k calls; $0.10 / GB-day, $2.50 / 1k calls; gpt-6.2-sol $2 / $10 per 1M | VERIFIED |
| [Mistral Agents API](../products/mistral-agents-api.md) | model tokens (agent runtime and built-in tools not priced on any public page) | model use | Mistral Large 4 $0.7 in / $2.1 out per 1M | VERIFIED (tokens); tools UNVERIFIED |
| [LangGraph Platform (LangSmith Deployment)](../products/langgraph-platform.md) | LSU: Runtime vCPU / memory, Database vCPU / memory; seats; traces | requested deployment resources, sampled every 5 min; users; traces | $1.00 / LSU; Dedicated Small min 0.5335 LSU / hour always; Serverless Small 0.072 LSU / hour while running; Plus $39 / seat / month | VERIFIED |
| [Letta Cloud](../products/letta-cloud.md) | Cloud sandbox runtime; server-side tool CPU time; credits; seats | sandbox running hours; tool CPU seconds; plan | $0.24 / running hour (Regular); $0.00015 / sec; 1,000 credits = $1; Teams Pro $20 / seat / month | VERIFIED |
| [CrewAI AMP](../products/crewai-amp.md) | workflow executions | runs of a deployed crew/flow | Basic: 50 included, 50 maximum; Enterprise "Flexible overage" (contact sales) | VERIFIED |
| [Agentforce](../products/agentforce.md) | Flex Credits per action; Conversations; Agentforce User License | agent actions (model inside the price); customer conversations; employee seats | 20 credits = $0.10 per action ($500 / 100k credits); $2 / conversation; $5 / user / month | VERIFIED |
| [Snowflake Cortex Agents](../products/snowflake-cortex-agents.md) | AI Credits per 1M tokens (Table 6(d)); Cortex Tools; Cortex Search; warehouse credits | agent model tokens; tool calls; indexed GB; SQL compute | claude-sonnet-5-5 1.30 / 6.50 AI credits per 1M in/out = $2.60 / $13.00 (AI credit $2.00); Cortex Search 6.3 AI credits / GB-month | VERIFIED-ARCHIVE (PDF effective 2026-12-03) |
| [Databricks Agent Bricks](../products/databricks-agent-bricks.md) | Databricks Apps (Serverless SKU, DBU); Anthropic Model Serving (DBU per 1M); AI Search unit | app uptime on provisioned capacity; model tokens; vector search | Medium app 0.5 DBU / hour x $0.75 = $0.375 / hour; Sonnet 5.5 = $2.00 / $10.00 per 1M; AI Search $0.28 / hour | VERIFIED |
| [watsonx Orchestrate](../products/watsonx-orchestrate.md) | Essentials / Standard plan with MAU and message caps | platform subscription | Essentials "Starting at $578.00 USD Per month" (4,000 MAU, 200,000 messages); Standard $6,930.00 | VERIFIED |
| [DigitalOcean Managed Agents](../products/digitalocean-managed-agents.md) | Harness Runtime CPU / memory; Action Gateway; session storage; Serverless Inference | CPU actually consumed + memory allocated; tool calls; state; tokens | $0.044 / vCPU-hour + $0.0095 / GB-hour; $0.10 / 1,000 tool invocations; $0.05 / GiB-month; Sonnet 5.5 $2 / $10 per 1M | VERIFIED |

## Scenarios
All cells CALCULATED (formulas in Workings). Format: platform meters + model tokens = total, USD. Where a platform
bills active CPU only, the wall-clock figure is shown first and the active-only figure (CPU busy 20% of the time)
in brackets. S1 = one 10-min session, 20 tool calls, 60k in + 8k out; S2 = 1M in (500k uncached + 500k cache
read) + 100k out; S3= 6,000 sessions = 1,000 session-hours, 120,000 tool calls, 360M in + 48M out (720 h where
uptime is billed); S4 = 10 seats where sold + 20M in + 2M out + S3.

| product | model priced | S1 | S2 | S3 (per month) | S4 (per month) |
|---|---|---|---|---|---|
| Bedrock AgentCore | Claude Sonnet 5.5 at Anthropic list (Bedrock rate UNVERIFIED) | 0.0270 + 0.20 = **0.227** (0.0100 + 0.20 = 0.210) | 0 + 2.05 = **2.05** | 162.00 + 1,200 = **1,362.00** (59.92 + 1,200 = 1,259.92) | no seats; 60 + S3 = **1,422.00** (1,319.92) |
| Bedrock Agents (Classic) | same | 0 + 0.20 = **0.20** | 0 + 2.05 = **2.05** (+ $1.00 per 1,000 KB retrievals) | 0 + 1,200 = **1,200** (+ Lambda for tools, not priced) | **1,260** |
| Azure AI Foundry Agent Service (hosted agent) | Claude Sonnet 5.5 at Anthropic list (Foundry rate UNVERIFIED) | 0.0205 + 0.20 = **0.2205** (allocation-billed: no active-only figure) | 0 + 2.05 = **2.05** (prompt agent, no charge) | 123.00 + 1,200 = **1,323.00** | **1,383.00** |
| Gemini Enterprise Agent Runtime | Claude Sonnet 5.5 at Anthropic list (Google rate UNVERIFIED) | 0.0173 + 0.20 = **0.217** | **2.05** | 103.68 + 1,200 = **1,303.68** | **1,363.68** |
| Alibaba Cloud AgentRun | - | sandbox only 0.0040; runtime and tokens UNVERIFIED: **n/a** | n/a | sandbox only 24.26: **n/a** | n/a |
| OCI Generative AI Agents | no Claude on OCI; model rates UNVERIFIED | Agents meter 0.0816 + tokens UNVERIFIED: **n/a (≥ 0.08)** | 1.32 + KB storage: **n/a (≥ 1.32)** | 489.60: **n/a (≥ 489.60)** | 516.00: **n/a (≥ 516.00)** |
| Claude Managed Agents | Claude Sonnet 5.5 | 0.0133 + 0.20 = **0.213** (running 2 min only: 0.203) | **2.05** | 80.00 + 1,200 = **1,280.00** (1,216.00) | **1,340.00** (1,276.00) |
| OpenAI Agents API (with a 4 GB container) | gpt-6.2-sol | 0.06 + 0.20 = **0.26** | **2.05** (+ $2.50 / 1k file-search calls) | 360.00 + 1,200 = **1,560.00** | **1,620.00** |
| Mistral Agents API | Mistral Large 4 | tokens only **0.0588** (platform meters unpublished) | **0.595** | **352.80** + unpublished | **371.00** + unpublished |
| LangGraph Platform | Claude Sonnet 5.5, bring-your-own key | Serverless Small 0.012 + 0.20 = **0.212** | **2.05** | Dedicated Small: 384.12 + 39 seat + 1,200 = **1,623.12**; Serverless (first Small free on Plus): 39 + 1,200 = **1,239.00** | **2,034.12** / **1,650.00** |
| Letta Cloud | Claude Sonnet 5.5, BYOK | 0.043 + 0.20 = **0.243** | **2.05** | 258.00 + 1,200 = **1,458.00** | 1,458 + 60 + 200 = **1,718.00** |
| CrewAI AMP | Claude Sonnet 5.5, BYOK | 0 (Basic) + 0.20 = **0.20** | **2.05** | **n/a** (6,000 executions > Basic cap 50; Enterprise contact sales) | **n/a** |
| Agentforce | inside the action price | 20 actions = **2.00** (or 1 conversation = 2.00) | **n/a** (no token meter) | **12,000.00** | 10 x 5 + 12,000 = **12,050.00** (team tokens n/a) |
| Snowflake Cortex Agents | claude-sonnet-5-5 (AI credits) | 0 tools + 0.26 = **0.26** (+0.33 if an XS warehouse runs 10 min) | **2.665** (+ Cortex Search $12.60 / GB-month) | **1,560.00** (+ warehouse if used) | 78 + 1,560 = **1,638.00** |
| Databricks Agent Bricks | Claude Sonnet 5.5 (Model Serving DBUs) | 0.0625 + 0.20 = **0.2625** | **2.05** (+ AI Search $0.28 / hour) | 270.00 + 1,200 = **1,470.00** | **1,530.00** |
| watsonx Orchestrate | included in plan | **n/a** (flat plan) | **n/a** | **578.00** if ≤ 200,000 messages, else 6,930.00 | **578.00 - 6,930.00** |
| DigitalOcean Managed Agents | Claude Sonnet 5.5 (Serverless Inference) | 0.0125 + 0.20 = **0.2125** (0.0066 + 0.20 = 0.2066) | **2.10** | 75.00 + 1,200 = **1,275.00** (39.80 + 1,200 = 1,239.80) | **1,335.00** (1,299.80) |

Reading the table: at S3 the model tokens ($1,200 at Sonnet 5.5 list) are 74-100% of every metered bill (74% LangGraph Dedicated, 77% OpenAI, 88% AgentCore, 94% Claude Managed
Agents and DigitalOcean); the platform
meter ranges from $0 (Bedrock Agents Classic) through $40-$162 (DigitalOcean, Gemini, Azure, AgentCore, Claude
Managed Agents) to $270-$384 for always-on deployments (Databricks Apps, LangGraph Dedicated) and $360 for OpenAI
containers. Per-action SaaS pricing (Agentforce, $12,000) is an order of magnitude above the token-plus-runtime
platforms for the same workload.

## Workings
Shared token rates (VERIFIED 2026-12-08): Claude Sonnet 5.5 "$2 / MTok" input, "$10 / MTok" output, cache read
"$0.10 / MTok" (https://platform.claude.com/docs/en/about-claude/pricing); gpt-6.2-sol "$2.00 $10.00 $0.10"
(https://developers.openai.com/api/docs/pricing); Mistral Large 4 $0.7 / $2.1 / $0.07 cached (docs.mistral.ai,
read by researcher s2). Token formulas: S1 = 0.06 x 2 + 0.008 x 10 = $0.20; S2 = 0.5 x 2 + 0.5 x 0.10 + 0.1 x 10
= $2.05; S3 = 360 x 2 + 48 x 10 = $1,200; S4 tokens = 20 x 2 + 2 x 10 = $60 (all in millions of tokens x $/1M).
- **AgentCore** (arm, 1 vCPU, 2 GB): S1 CPU 0.1276 x 1/6 h = 0.02127; memory 2 x 0.0169 x 1/6 = 0.00563 (memory
  is billed through idle); gateway 20 x 0.005/1,000 = 0.0001; = 0.0270. Active-only CPU 0.1276 x 120/3600 =
  0.00425 -> 0.0100. S3 1,000 x (0.1276 + 2 x 0.0169) = 161.40 + 120,000 x 0.005/1,000 = 0.60 -> 162.00; active
  25.52 + 33.80 + 0.60 = 59.92.
- **Bedrock Agents Classic**: no platform charge; tokens only. S4 = 60 + 1,200.
- **Azure** (us-east, 1 vCPU, 2 GiB, allocation billed for the whole session): S1 0.0994/6 + 2 x 0.0118/6 =
  0.016567 + 0.003933 = 0.0205. S3 1,000 x (0.0994 + 0.0236) = 123.00.
- **Gemini**: S1 0.085/6 + 2 x 0.009/6 + 20/15,000 x 0.085 = 0.014167 + 0.003 + 0.000113 = 0.0173. S3 1,000 x
  0.103 + 120,000/15,000 x 0.085 = 103.00 + 0.68 = 103.68. Only between-turn idle is unbilled, so no active-only
  figure is given.
- **AgentRun** sandbox (Std, 1 vCPU, 2 GiB): (0.01224 + 2 x 0.006012)/6 = 0.00404; S3 1,000 x 0.024264 = 24.26.
- **OCI**: assumes 4 characters per token (CALCULATED, Oracle does not state a token mapping): S1 68,000 x 4 =
  272,000 chars / 10,000 x 0.003 = 0.0816; S2 1.1M x 4 / 10,000 x 0.003 = 1.32; S3 408M x 4 / 10,000 x 0.003 =
  489.60; S4 22M x 4 / 10,000 x 0.003 = 26.40 + 489.60 = 516.00.
- **Claude Managed Agents**: S1 runtime 10/60 x 0.08 = 0.0133 (2/60 x 0.08 = 0.0027 if only 2 min were
  `running`); S3 1,000 x 0.08 = 80.00 (200 h x 0.08 = 16.00).
- **OpenAI**: 4 GB container (smallest tier ≥ 2 GB) $0.12 per 20 min = $0.006 / min; S1 10 x 0.006 = 0.06; S3
  60,000 min x 0.006 = 360.00. With the 1 GB tier ($0.03 / 20 min) S3 would be 90.00.
- **Mistral**: S1 0.06 x 0.7 + 0.008 x 2.1 = 0.0588; S2 0.5 x 0.7 + 0.5 x 0.07 + 0.1 x 2.1 = 0.595; S3 360 x 0.7 +
  48 x 2.1 = 352.80; S4 20 x 0.7 + 2 x 2.1 = 18.20 + 352.80 = 371.00.
- **LangGraph**: $1.00 / LSU. S1 Serverless Small 0.072 x 10/60 = 0.012. S3 Dedicated Small 0.5335 x 720 h =
  384.12 + 1 Plus seat 39 = 423.12; Serverless Small (researcher: first Small deployment free on Plus) 0 + 39.
  6,000 traces fit in the 10k included. S4 adds 9 more seats (9 x 39 = 351) + 60 tokens: 1,623.12 + 411 = 2,034.12;
  1,239 + 411 = 1,650.00.
- **Letta**: S1 sandbox 0.24 x 10/60 = 0.04 + tool CPU 20 x 1 s x 0.00015 = 0.003 = 0.043 (assumes 1 CPU-second per
  tool call). S3 1,000 x 0.24 = 240 + 120,000 x 0.00015 = 18 = 258.00. S4 + 10 x $20 seats + 60.
- **CrewAI**: Basic is $0 with "Maximum executions 50", so S1/S2 fit; S3 needs 6,000 executions.
- **Agentforce**: 20 credits x $500/100,000 = $0.10 per action. S1 20 x 0.10 = 2.00; S3 120,000 x 0.10 = 12,000
  (equal to 6,000 conversations x $2); S4 + 10 x $5 user licences.
- **Snowflake** (AWS US East, On Demand, AI credit $2.00): S1 0.06 x 2.60 + 0.008 x 13.00 = 0.26; S2 0.5 x 2.60 +
  0.5 x 0.13 + 0.1 x 13.00 = 2.665; S3 360 x 2.60 + 48 x 13.00 = 1,560; S4 20 x 2.60 + 2 x 13.00 = 78. Optional XS
  Standard warehouse 1 credit/h x $2 x 10/60 = 0.33 per S1.
- **Databricks** (AWS Premium US East): Medium app 0.5 DBU/h x $0.75 = $0.375/h; S1 0.375/6 = 0.0625; S3 the app is
  up 720 h: 720 x 0.375 = 270.00. Sonnet 5.5 via Model Serving = $2.00 / $10.00 (DBU conversion at $0.07 implied).
- **watsonx**: flat plan; 6,000 sessions fit Essentials only if they average ≤ 33 messages (200,000 / 6,000).
- **DigitalOcean**: 1 vCPU + 2 GB = 0.044 + 0.019 = $0.063/h. S1 0.063/6 = 0.0105 + 20 x 0.10/1,000 = 0.002 =
  0.0125; active 0.044 x 2/60 + 0.019/6 + 0.002 = 0.0066. S2 0.5 x 2 + 0.5 x 0.20 (DO cache read) + 0.1 x 10 = 2.10.
  S3 1,000 x 0.063 = 63 + 120,000 x 0.0001 = 12 -> 75.00; active 8.80 + 19.00 + 12 = 39.80.

## What the pricing pages don't tell you
- **AgentCore Runtime bills memory through idle time; only CPU stops during I/O wait.** "CPU scales to zero during
  I/O wait (waiting for LLM responses, tool / API calls, or database queries)", but "you only pay for actual
  resource consumption during your session, which spans from microVM ready, initialization, active processing,
  idle periods, until session termination", and "Billing includes system overhead in addition to your
  application's resource usage". Minimums: "Billing is calculated per second, using actual CPU and memory
  consumption, with a 1-second minimum" and "128MB minimum memory billing applies for memory". In Runtime v2
  "Idle memory is reclaimed automatically ... after 120 seconds". (VERIFIED, https://aws.amazon.com/bedrock/agentcore/pricing/, 2026-12-08)
- **AgentCore Memory rounds small events up.** "Each event is billed at a minimum of 12 KB and a maximum of 64 KB,
  regardless of its actual size"; the page's own example bills 3 KB events as 12 KB (4x). (VERIFIED, same page)
- **AgentCore free web searches are shared across the organization.** "The first 5,000 web search queries each
  month are free, then $7.00 per 1,000 queries ... The free queries are shared across all commercial AWS Regions
  (not AWS GovCloud (US)), by the Web Search Tool and the Web Search API, and by all accounts in an organization."
  (VERIFIED, same page)
- **AgentCore Runtime instances: management fee is not covered by your EC2 discounts.** "Your EC2 Savings Plans,
  Reserved Instances, and On-Demand Capacity Reservations apply to the compute — not to the management fee", billed
  "per instance-hour from provisioning (boot) until the instance is stopped or terminated, with an approximately
  1-minute minimum". (VERIFIED, same page)
- **Claude Managed Agents bills "running" time, not idle time - but waiting on the model counts as running.**
  "Session runtime $0.08 USD per session-hour ... Runtime is measured to the millisecond and accrues only while
  the session's status is running. Time spent idle (waiting for your next message or a tool confirmation),
  rescheduling, or terminated does not count toward runtime." So the idle that is free is human/approval wait;
  model generation and tool execution inside a turn are billed. (VERIFIED, https://platform.claude.com/docs/en/about-claude/pricing, 2026-12-08)
- **Claude Managed Agents: no batch discount, a US-residency surcharge, and a different bill on Bedrock.** "Batch
  API discount: Sessions are stateful and interactive. There is no batch mode." "when an agent's
  model.inference_geo is pinned to "us", tokens consumed by sessions running that agent are billed at 1.1x the
  standard rates". "On Amazon Bedrock, AWS bills Claude Managed Agents usage, and the rates in this section don't
  apply." Web search inside a session: "the standard $10 USD per 1,000 searches". (VERIFIED, same page)
- **AgentCore Runtime got more expensive per vCPU-hour this autumn.** The 2026-09-09 snapshot lists "Runtime
  microVMs Active Consumption Based CPU $0.0895 per vCPU-hour ... Memory $0.00945 per GB-hour"; today's page lists
  "Runtime microVMs v2 CPU (arm) $0.1276 per vCPU-hour (consumption) $0.0997 per vCPU-hour (committed baseline)"
  and "v2 Memory (arm) $0.0169 per GB-hour". Per unit that is +43% CPU and +79% memory on arm (x86 $0.1505 / $0.0199
  is higher still); the page's pitch is that v2 reclaims idle memory. Browser and Code Interpreter stayed at
  $0.0895. (VERIFIED-ARCHIVE http://web.archive.org/web/20260909054922/https://aws.amazon.com/bedrock/agentcore/pricing/
  vs VERIFIED live page, 2026-12-08)
- **Azure hosted agents bill allocation, not use, until an idle timeout.** "Billing is based on the CPU and memory
  allocated to each active session, not what your code uses, so oversizing multiplies cost by your concurrency."
  Session compute is held until the idle timeout (2-240 min, default 15). (VERIFIED,
  https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents, 2026-12-08)
- **Gemini Enterprise Agent Runtime: only between-turn idle is free.** "All usage is rounded to the nearest second.
  For Runtime, idle time spent waiting for the next prompt between turns is not billed." Gateway calls are billed
  as compute: 15,000 calls = 1 vCPU-hour. (VERIFIED, https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing, 2026-12-08)
- **DigitalOcean: CPU drops to zero while waiting, memory does not, and there is no spend cap.** "When an agent is
  waiting and consuming no CPU, its CPU charge falls to zero"; memory is billed on "Actual memory allocated over
  time"; "Retained checkpoints continue to accrue storage charges while a session is paused"; "There is no
  per-session or per-product spend limit for Harness Runtime." (VERIFIED,
  https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/, 2026-12-08)
- **OpenAI containers round up to 5 minutes.** "Eligible container sessions will be billed by the minute, with a
  5-minute minimum per session"; a 30-second code run in a 4 GB container costs 5 x $0.006 = $0.03 (CALCULATED).
  The page does not say whether a container stays billed while the agent waits on a function-tool result
  (UNVERIFIED). (VERIFIED, https://developers.openai.com/api/docs/pricing, 2026-12-08)
- **LangGraph Dedicated bills idle around the clock; Serverless bills until scale-down, default one week.** "A
  Dedicated deployment is charged for its minimum runtime and its database at all times" (Small: at least 0.5335
  LSU/h = $384.12 per 720-hour month, CALCULATED); "Serverless compute charges stop at scale-down, not when traffic
  stops"; resources are charged on "requested resources, not actual utilization". Base traces went from "$0.50
  per 1k" (2025-12-01) to "$2.50 per 1k traces" (by 2026-03-09). (VERIFIED, https://docs.langchain.com/langsmith/billing;
  VERIFIED-ARCHIVE http://web.archive.org/web/20260309133419/https://www.langchain.com/pricing, 2026-12-08)
- **Databricks Apps bill while running, used or not.** "Apps are billed per hour of compute time while running,
  based on provisioned capacity"; AI Search offers "scale-to-one" (not zero), so one unit bills $0.28/h = $201.60
  per 720-hour month (CALCULATED). (VERIFIED, databricks-agent-bricks page sources, 2026-12-08)
- **Snowflake: the agent pays about 30% more per token than plain Cortex inference, and warehouses round up to a
  minute.** Table 6(d) prices claude-sonnet-5-5 at 1.30 AI credits / 1M input vs 1.00 in Table 6(b); "a minimum
  of one minute's worth of Platform Credits will be consumed" each time a warehouse starts or resumes; Cortex Search
  bills "6.3 AI Credits per GB/mo of indexed data" whether queried or not. (VERIFIED-ARCHIVE, Service Consumption
  Table effective 2026-12-03, https://www.snowflake.com/legal-files/CreditConsumptionTable.pdf)
- **Agentforce: credits expire, overage is silent.** "Unused Flex Credits do not roll over into subsequent
  subscription terms." "There is no overage penalty. If you exceed your entitlement, your rate is your contracted
  rate billed monthly in arrears." The $5 user licence "(Requires Flex Credits)". What delimits a $2
  "conversation" is not on the page (UNVERIFIED). (VERIFIED, https://www.salesforce.com/agentforce/pricing/, 2026-12-08)
- **Hard caps that force an upgrade.** CrewAI Basic: "Maximum executions 50" with no paid overage (the 2026-01-19
  snapshot still had "$0.50 per additional workflow execution" on a $25 Professional plan, gone today); watsonx
  Orchestrate Essentials: 4,000 MAU / 200,000 messages, "Message usage Capped per user", and what happens past the
  cap is not stated; Mistral: past the "Monthly overage spending cap" requests fail with HTTP 402. (VERIFIED,
  https://www.crewai.com/pricing, https://www.ibm.com/products/watsonx-orchestrate/pricing,
  https://docs.mistral.ai/llms/admin/billing-usage/subscriptions/llms.txt; VERIFIED-ARCHIVE
  http://web.archive.org/web/20260119213230/https://www.crewai.com/pricing, 2026-12-08)
- **Bedrock Agents Classic is free but frozen.** "There is no charge for Bedrock Agents Classic itself. You continue
  to pay only for the underlying model inference and any associated resources (Knowledge Bases, Lambda
  invocations, etc.)" - and it is closed to new customers since 2026-07-30; the hidden cost is the extra
  orchestration prompts it sends to the model, which the bill shows only as tokens. (VERIFIED,
  https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.md, 2026-12-08)
- **Unpublished meters.** Mistral prices no agent runtime or built-in tool (web search, code, image, document
  library) on a public page; Alibaba AgentRun has no runtime billing page in English; OCI does not say how an agent
  turn maps to "transactions". Budget for these as unknown, not as free.

## Links
- [Pricing hub](../pricing.md) · [Meters glossary](../meters-glossary.md)
- Same layer: [Managed agent platforms](managed-agent-platforms.md) ·
  [Hyperscaler agent runtimes](hyperscaler-agent-runtimes.md) · model token rates:
  [Pricing L7-L9](pricing-l7-l9.md)
