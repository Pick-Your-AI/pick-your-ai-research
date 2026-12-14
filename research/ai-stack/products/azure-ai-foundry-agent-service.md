---
title: Foundry Agent Service (Microsoft Foundry; formerly Azure AI Foundry Agent Service)
layer: L6
also_layers: []
role: managed-platform
operated_by: provider-managed  # Microsoft (Azure managed service)
license: proprietary (managed service)
maturity: GA for prompt agents and A2A v1.0 (VERIFIED, overview page); hosted agents "currently available" in listed regions, GA/preview label not read; Copilot harness, agent optimizer, session compute APIs are preview
vendor: Microsoft
l6_test: met
---
# Foundry Agent Service
Foundry Agent Service is the Azure-run service inside Microsoft Foundry that hosts agents. Microsoft Learn: "a managed platform for building, deploying, and scaling AI agents". It has three agent types: prompt agents (configuration only), voice-based prompt agents, and hosted agents (your container or zip). It is NOT [the Foundry model catalog/inference](azure-ai-foundry-models.md) (L7), and it is not [Microsoft Agent Framework](microsoft-agent-framework.md) (L3), which can be hosted in it. Naming: the docs list "Azure AI Studio / Azure AI Foundry" as the previous brand and "Microsoft Foundry" as current (VERIFIED, https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry, 2026-12-08); the Ignite-era posts (Nov 2025) already use "Microsoft Foundry" (SECONDARY; exact rename day unknown).

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: Azure container compute; Foundry models ([Foundry Models](azure-ai-foundry-models.md))
- Deploys from: [Microsoft Agent Framework](microsoft-agent-framework.md), [LangGraph](langgraph.md), [OpenAI Agents SDK](openai-agents-sdk.md), Claude Agent SDK, custom code
- Speaks: [MCP](mcp.md) (Toolbox endpoint), [A2A](a2a.md) v1.0, OpenAI Responses API
- Alternatives (same layer): [Amazon Bedrock AgentCore](bedrock-agentcore.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), [Claude Managed Agents](claude-managed-agents.md), [OpenAI Agents API](openai-agents-api.md), [Copilot Studio](copilot-studio.md) (low-code neighbour)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "Agent Runtime: Hosts and scales prompt agents and Hosted agents. Manages conversations, tool calls, and agent lifecycle." | https://learn.microsoft.com/en-us/azure/foundry/agents/overview, 2026-12-08 |
| T2 agent lifecycle as service resource | met | Prompt agents are persisted resources created via portal/SDK/REST; each version call makes an immutable version; hosted agents get a dedicated endpoint | overview; https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents, 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Dedicated Entra agent identity, session state persistence, tracing, Toolboxes | same pages, 2026-12-08 |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Prompt agent = declarative config (instructions, model, tools); hosted agent = container image in Azure Container Registry or a .zip that Foundry builds; or call Responses API with no agent resource ("ephemeral agent") | VERIFIED | overview page (2026-12-08) |
| Frameworks | Hosted: Agent Framework, LangGraph/LangChain/Deep Agents (hosting package), OpenAI Agents SDK, Claude Agent SDK, Copilot SDK, custom code | VERIFIED | overview page |
| Sessions | Hosted agents: compute provisioned per session; each session isolated from others; idle timeout configurable 2-240 min (default 15), then compute is deprovisioned and state persisted; $HOME persists. Absolute max session length: unknown | VERIFIED | hosted-agents page (2026-12-08) |
| Memory | Session state persistence and conversations managed by the platform; long-term memory product: not read (unknown) | VERIFIED (sessions) | overview page |
| Identity / auth | Dedicated Microsoft Entra identity per hosted agent (automatic); RBAC, VNet isolation; Entra Agent Registry publishing | VERIFIED | overview; hosted-agents page |
| Tool gateway / MCP | Toolboxes: curated tools (web search, file search, code interpreter, MCP servers, custom functions) behind one managed MCP endpoint with central auth and versioning | VERIFIED | overview page |
| A2A | A2A v1.0 generally available, v0.3 preview; hosted agent A2A endpoint supports only v1.0 | VERIFIED | overview; hosted-agents page |
| Observability | End-to-end tracing, metrics, evaluations, Application Insights; OpenTelemetry in hosting library | VERIFIED | overview; hosted-agents page |
| Pricing unit | Prompt agents: per-call inference + tool usage; hosted agents: container compute per vCPU-hour and GiB-hour (rates shown as placeholders "$-" in the page as fetched); Code Interpreter per session; file search per GB/day | VERIFIED (units), rates unknown | https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ (2026-12-08) |
| Regions | Hosted agents in a listed set (e.g. East US, Central US, Japan East, France Central, Brazil South) | VERIFIED | hosted-agents page |

## Limits and gotchas
- Hosted-agent image size caps by CPU tier (e.g. 1 vCPU: 5 GiB after conversion) and $HOME storage limits (VERIFIED).
- The Copilot harness, agent optimizer and session-compute APIs are preview (VERIFIED).
- The classic portal and Assistants API (Agents v0.5/v1) are previous generation; Agents v2 uses the Responses API.
- The docs URL moved from /azure/ai-foundry/ to /azure/foundry/.

## Run it locally?
The service is managed only. Hosted-agent containers can be built and tested locally with the hosting libraries; the pricing page also says hosted agents can run on your own AKS clusters (VERIFIED, pricing page).

## Pricing
Checked 2026-12-08 · pricing page: https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ · region: US East (us-east) list; rates vary by region (e.g. hosted vCPU $0.0994/h in us-east, $0.10934 in japan-east/france-central, $0.11928 in brazil-south/europe-west). Rendered rates show "$-" in the page text; numbers below are read from the page's own embedded regional price data (`data-amount`), VERIFIED.
Quote (VERIFIED): "There is no additional charge for creating or running Foundry-native agents using prompt agents built on the Responses API."; "Hosted agents are billed based on the underlying container compute consumed per hour."; docs: "Managed hosting runtime billing is based on the CPU and memory allocated to each session's sandbox for the time its compute runs." and "Billing is based on the CPU and memory allocated to each active session, not what your code uses, so oversizing multiplies cost by your concurrency." (https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents, 2026-12-08)

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Prompt agent (Responses API) | running a declarative agent | no additional charge | n/a | VERIFIED quote above | pricing page |
| Hosted agents vCPU-hour | CPU allocated to each active session's sandbox | $0.0994 per vCPU-hour (us-east) | per hour as published; per-second proration and minimum not stated (UNVERIFIED) | VERIFIED (embedded data) | pricing page |
| Hosted agents memory GiB-hour | memory allocated to each active session | $0.0118 per GiB-hour (us-east) | same | VERIFIED | pricing page |
| Microsoft Copilot harness (Public Preview) vCPU / memory | compute for a long-running agent loop in prompt agents | $0.0994 per vCPU-hour; $0.0118 per GiB-hour (us-east-2) | same | VERIFIED (embedded data) | pricing page |
| Code Interpreter | sandbox sessions | $0.033 per session (us-east) | per session | VERIFIED (embedded data) | pricing page |
| File Search storage | vector storage | $0.11 per GB of vector-storage per day (1 GB free; us-east) | daily | VERIFIED | pricing page |
| Web Search | search transactions | $14.0 per 1,000 transactions (all regions listed) | per transaction | VERIFIED (embedded data) | pricing page |
| Custom Search | search transactions | $14.0 per 1,000 transactions | per transaction | VERIFIED | pricing page |
| Model tokens | LLM inference | billed via Foundry Models on the same Azure bill; "See Foundry Models pricing page for consuming model tokens" (page not read; Claude Sonnet 5.5 is offered on Foundry, Azure rate UNVERIFIED, Anthropic list $2 in / $10 out per 1M) | per token | UNVERIFIED rate; see [azure-ai-foundry-models](azure-ai-foundry-models.md) | pricing page |
| Connectors / knowledge | Logic Apps connectors, Fabric data agent, SharePoint, Grounding with Bing, Foundry IQ (Azure AI Search) | "separate charges and licenses" billed by those services | per service | VERIFIED (statement only) | pricing page |
| Voice agents | speech | billed on the Azure Speech page | per Speech meter | VERIFIED (pointer) | pricing page |
| Observability | traces, Application Insights | billed by Azure Monitor / Application Insights (not on this page) | per GB | UNVERIFIED | overview |

**Modifiers:** region (above); hosted agents may instead run on your own AKS with "AKS infrastructure billed separately at standard AKS pricing". Token modifiers (batch, cache, provisioned throughput) belong to Foundry Models, not read. No committed-use discount for hosted agents listed.
**Free tier and credits:** File Search 1 GB free; new Azure accounts: "Get free cloud services and a $200 credit to explore Azure for 30 days" (VERIFIED on page footer).
**Tier gates:** none on this page. Hosted agents only in listed regions (see Capabilities).
**Limits that act like prices:** hosted-agent image and storage caps (see Limits); service quotas not read (UNVERIFIED).
**Idle / hidden costs:** billing is by allocated CPU/memory "for the time its compute runs"; a session's compute is held until the idle timeout (configurable 2-240 min, default 15) and then deprovisioned with state persisted, so a waiting-on-model or idle session inside the timeout window is billed at full allocated rate (CALCULATED inference from the two docs quotes; no active-CPU discount like AgentCore). Oversizing multiplies cost by concurrency. Web/Custom Search are per-transaction fees on top of model tokens.
**Price history (last 12 months):** (read by the area lead 2026-12-08; VERIFIED-ARCHIVE, us-east values from the page's data-amount JSON) the earliest snapshot in the window, 2026-01-17 (http://web.archive.org/web/20260117040252/https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/), priced only Models ("See pricing page for Azure OpenAI and model catalog for consuming model tokens") and Tools: "File Search Storage: $0.11 /GB of vector-storage per day (1 GB free)", "Code Interpreter: $0.033 /session", Deep Research tokens ($10.00 in / $2.50 cached / $40.00 out per 1M). File Search and Code Interpreter rates are unchanged today. Added since that snapshot: the Hosted agents vCPU-hour / GiB-hour meter, the Microsoft Copilot harness (Public Preview) meter and the Web/Custom Search line (date of addition not found; snapshots 2026-03-12, 2026-06-09, 2026-09-04 listed in pricing/reports/price-platforms-h1.md were not read).

## Sources
- https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ (2026-12-08)
- https://learn.microsoft.com/en-us/azure/foundry/agents/overview (accessed 2026-12-08)
- https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents (2026-12-08)
- https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry (2026-12-08)
- https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/ (2026-12-08)
