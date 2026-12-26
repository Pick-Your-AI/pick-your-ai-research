---
title: OCI Generative AI Agents
layer: L6
also_layers: []
role: managed-platform
operated_by: provider-managed  # Oracle (OCI service)
license: proprietary (usage-billed; pricing not read)
maturity: current OCI service documented in the OCI docs (accessed 2026-12-08); GA date unknown
vendor: Oracle
l6_test: met
---
# OCI Generative AI Agents
OCI Generative AI Agents is Oracle Cloud's "fully managed service" for creating agents that use an LLM plus tools (RAG over knowledge bases, SQL over a connected database, custom functions and API calls, other agents). You create an agent resource, add tools, then create an endpoint through which clients chat with it. There is also an Agent Development Kit (Python and Java source on GitHub). It is NOT the OCI Generative AI inference service (that is a model API, a separate OCI service) and it is not a framework you host.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: OCI regions; models chosen via "Model selection" page (not read)
- Speaks: OCI REST management and client (runtime) APIs, CLI and SDKs
- Alternatives (same layer): [Bedrock AgentCore](bedrock-agentcore.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), [watsonx Orchestrate](watsonx-orchestrate.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "fully managed service" for agents with tools orchestration, multi-turn chat, context retention | https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/overview.htm , 2026-12-08 |
| T2 agent lifecycle as service resource | met | Agents list page, "create-agent", per-agent Endpoints (create/edit), management API and CLI for agent and agent-runtime | https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/create-endpoint.htm ; .../home.htm , 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Endpoint option "Enable session" with idle timeout 1 hour to 7 days; "Enable trace"; guardrails | create-endpoint.htm , 2026-12-08 |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Declarative agent resource plus tools and an endpoint (console, API, CLI); ADK offers code-side creation | VERIFIED | https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/home.htm (2026-12-08) |
| Frameworks accepted | None; Oracle's own orchestration. Custom function-calling and API-endpoint tools extend it | VERIFIED | overview.htm (2026-12-08) |
| Session isolation | Optional per-endpoint session; setting cannot be changed after creation | VERIFIED | create-endpoint.htm (2026-12-08) |
| Memory | Context retained across turns inside a session; long-term memory: unknown | VERIFIED / unknown | overview.htm |
| Identity / auth | IAM policies page exists (unread); details unknown | UNVERIFIED | home.htm |
| Tool gateway / MCP | Tools: SQL, RAG, Agent-as-tool, function calling, API endpoint calling. MCP not mentioned on pages read | VERIFIED | overview.htm |
| Observability | Trace (conversation history incl. prompt and response), citations, human-in-the-loop option; OpenTelemetry: unknown | VERIFIED | create-endpoint.htm |
| A2A | Not mentioned: unknown | UNVERIFIED | - |
| Pricing unit | Not read: unknown | UNVERIFIED | - |
| Regions | Ashburn, Sao Paulo, Frankfurt, Osaka, London, Chicago, Phoenix | VERIFIED | overview.htm (2026-12-08) |

## Limits and gotchas
- Session on/off is fixed at endpoint creation.
- Large SQL results are stored as CSV in Object Storage only above 100 rows; retention up to 24 hours.
- Multi-language chat covers 8 languages; English otherwise.
- Guardrails (moderation, prompt injection, PII) are per endpoint and use "block" or "inform" modes.

## Run it locally?
No. The service is OCI-hosted. The ADK is client-side code that calls the service.

## Pricing
Checked 2026-12-08 · pricing page: https://www.oracle.com/cloud/price-list/ (section "OCI Generative AI Agents", id genai-agents; the Generative AI pricing page https://www.oracle.com/artificial-intelligence/generative-ai/generative-ai-service/pricing/ returned no readable prices). The price-list table is filled by script, so unit prices were read from Oracle's public price API (https://apexapps.oracle.com/pls/apex/cetools/api/v1/products/?partNumber=B110461, B110462, B110463; lastUpdated 2026-12-03T13:46:57Z) · currency USD, PAY_AS_YOU_GO model; Oracle price list is the same in all commercial regions (not stated per region on the pages read).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| "OCI Generative AI Agents" (B110461), unit "10,000 Transactions" | agent usage (chat/agent requests) | USD 0.003 per 10,000 transactions | per transaction; a transaction is one character per Oracle's Agents pricing page (SECONDARY, via search summary of https://www.oracle.com/asean/artificial-intelligence/generative-ai/agents/pricing/, not opened); how an agent turn maps to characters is not documented (UNVERIFIED) | VERIFIED rate (API: USD 0.003) | price API |
| "Knowledge Base Storage" (B110462), unit "Gigabyte Storage Per Hour" | data held in the agent knowledge base | USD 0.0084 per GB-hour = USD 6.048 per GB-month at 720 h (CALCULATED: 0.0084 x 720) | hourly | VERIFIED rate | price API |
| "Data Ingestion" (B110463), unit "10,000 Transactions" | ingesting documents into a knowledge base | USD 0.0003 per 10,000 transactions | per transaction | VERIFIED rate | price API |
| Model inference | LLM behind the agent | not a separate Agents line; on-demand OCI Generative AI chat is charged "prompt length (in characters) + response length (in characters)" (SECONDARY, search summary of docs pay-on-demand page); no Claude model; rates not read | per character | UNVERIFIED | docs |
| SQL / Object Storage / other tools | tool backends | billed by the underlying OCI service (large SQL results stored as CSV in Object Storage) | per service | UNVERIFIED | existing Limits note |
| Runtime / sessions / observability | hosting, session state, traces | no separate meter found on the price list | n/a | VERIFIED (absence on price list) | price list |

**Modifiers:** none found (no batch, cache, priority, region multiplier on these three part numbers). Dedicated AI clusters are billed per unit-hour for the model-hosting side (SECONDARY), not for Agents.
**Free tier and credits:** not found for Agents (UNVERIFIED); OCI Free Trial credits not read.
**Tier gates:** none found.
**Limits that act like prices:** service limits per tenancy not read (UNVERIFIED).
**Idle / hidden costs:** no runtime meter, so no idle compute charge; Knowledge Base Storage bills every hour the data exists, even with no queries; Object Storage for SQL CSV results (retention up to 24 hours) is billed by Object Storage. Because the unit is a character, long prompts and long retrieved context raise the bill linearly.
**Price history (last 12 months):** not checked (Wayback not reachable from this host); price API lastUpdated 2026-12-03.

## Sources
- https://www.oracle.com/cloud/price-list/ (2026-12-08)
- https://apexapps.oracle.com/pls/apex/cetools/api/v1/products/?partNumber=B110461 (also B110462, B110463; 2026-12-08)
- https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/home.htm (VERIFIED, 2026-12-08)
- https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/overview.htm (VERIFIED, 2026-12-08)
- https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/create-endpoint.htm (VERIFIED, 2026-12-08)
