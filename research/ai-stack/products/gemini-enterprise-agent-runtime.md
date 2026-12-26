---
title: Gemini Enterprise Agent Runtime (Agent Runtime in Gemini Enterprise Agent Platform; formerly Vertex AI Agent Engine)
layer: L6
also_layers: []
role: managed-platform
operated_by: provider-managed  # Google Cloud (managed service)
license: proprietary (managed service)
maturity: GA features per release notes (Agent Observability, Agent Gateway, Agent Registry GA 2026-06-18); A2A support labelled preview on one secondary listing, unverified
vendor: Google
l6_test: met
---
# Gemini Enterprise Agent Runtime
Agent Runtime is Google Cloud's managed service for deploying, operating and scaling agents. Docs call it "a fully-managed, opinionated runtime that you can use to deploy, operate, and scale agentic applications". It was called Vertex AI Agent Engine until 22 April 2026, when Google folded Vertex AI into "Gemini Enterprise Agent Platform" and renamed "Agent Engine" to "Agent Runtime". It is NOT the model platform ([Vertex AI](vertex-ai.md) / Agent Platform model access, L7), and it is not [Gemini Enterprise](gemini-enterprise.md), the end-user app. The ADK that deploys to it is an L3 framework ([Google ADK](google-adk.md)). (VERIFIED, https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime and release notes, 2026-12-08)

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: Google Cloud compute; Gemini models via [Gemini API](gemini-api.md) / Agent Platform
- Deploys from: [Google ADK](google-adk.md), [LangGraph](langgraph.md), LangChain, AG2, LlamaIndex, [CrewAI](crewai.md), any container
- Speaks: [A2A](a2a.md) (an "Agent2Agent agent" guide exists), [MCP](mcp.md) (Agent Registry catalogues MCP servers)
- Alternatives (same layer): [Amazon Bedrock AgentCore](bedrock-agentcore.md), [Foundry Agent Service](azure-ai-foundry-agent-service.md), [Claude Managed Agents](claude-managed-agents.md), [OpenAI Agents API](openai-agents-api.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "Agent Runtime is a fully-managed, opinionated runtime ... to deploy, operate, and scale agentic applications" | https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime, 2026-12-08 |
| T2 agent lifecycle as service resource | met | Workflow: deploy, query by API request, "manage and delete" deployed agents; API resource is `ReasoningEngine` | same page, 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Sessions, Memory Bank, Code Execution, Cloud Trace, IAM agent identity | https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale, 2026-12-08 |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | A container: from an Artifact Registry image or a Dockerfile (any language, conforming to the "runtime contract"); SDK templates for framework objects | VERIFIED | build/runtime page (2026-12-08) |
| Frameworks | Full integration: ADK; SDK-managed templates: LangChain, LangGraph, AG2, LlamaIndex; custom template: CrewAI, custom | VERIFIED | same (2026-12-08) |
| Sessions / limits | Managed Sessions resource; you can set your own session ID. Runtime supports long-running operations up to 7 days; sub-second cold starts; provisioning under 1 minute. Per-session isolation mechanism and max session length: unknown | VERIFIED (limits), unknown (isolation) | release notes https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes (2026-12-08) |
| Memory | Memory Bank (long-term, revisions, event streaming); billing began 2026-09-01 | VERIFIED | scale page; pricing https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing (2026-12-08) |
| Identity / auth | IAM agent identity, service accounts, API keys, OAuth clients; VPC-SC; Private Service Connect interface | VERIFIED | scale page (2026-12-08) |
| Tool gateway / governance | Agent Gateway (GA 2026-06-18) governs agent-to-tool and agent-to-agent traffic; Agent Registry GA for agents and MCP servers, A2A v1 | VERIFIED | release notes (2026-12-08) |
| Observability | Cloud Trace/Logging/Monitoring; Agent Observability GA with OpenTelemetry tracing default-on for new ADK agents | VERIFIED | release notes (2026-12-08) |
| Code execution | Sandbox for code and Computer Use, billed on the same compute SKUs | VERIFIED | pricing page (2026-12-08) |
| Pricing unit | Agent Compute $0.085/vCPU-h, Agent Memory $0.009/GiB-h, Agent Storage $0.30/GiB-month; rounded to the second; idle time between turns not billed for Runtime | VERIFIED | pricing page (2026-12-08) |
| Regions | Single regions (about two dozen per a search listing, e.g. us-central1, europe-west1) plus us/eu multi-region endpoints; CMEK only on single-region endpoints | SECONDARY (search summary of docs.cloud.google.com/.../agent-locations; page not read) | 2026-12-08 |

## Limits and gotchas
- Rename confusion: API reference still says `ReasoningEngine`; old Vertex AI Agent Engine docs redirect.
- A2A: docs include an A2A agent guide; one summary labels it preview; maturity not verified.
- Session isolation (microVM or not) not documented in pages read.

## Run it locally?
The managed service is not self-hostable. Agent code written with ADK or another framework can run locally; the runtime contract is container-based, so a container can be run anywhere (unverified for full parity).

## Pricing
Checked 2026-12-08 · pricing page: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing · region: global price table (single USD list price shown for "global"; regional variation not stated)
Quote (VERIFIED): "Runtime and Sandbox environments, including Code Execution and Computer Use, are billed on Agent Compute (vCPU-hours) and Agent Memory (GiB-hours) resource usage."; "All usage is rounded to the nearest second. For Runtime, idle time spent waiting for the next prompt between turns is not billed."

Google meters almost everything in one unit, vCPU-hours of "Agent Compute": other features are priced as "N operations = 1 Agent Compute vCPU-h ($0.085)".

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Agent Compute | vCPU allocated to the agent (Runtime and Sandbox/code execution/Computer Use) | $0.085 per vCPU-hour ($0.0765 with 1-year, $0.068 with next column "Flexible Savings Plan") | rounded to the nearest second | VERIFIED "$0.085 / 1 hour" | pricing page |
| Agent Memory (RAM) | GiB allocated | $0.009 per GiB-hour ($0.0081 / $0.0072 savings-plan columns) | nearest second | VERIFIED "$0.009 / 1 gibibyte hour" | pricing page |
| Agent Storage | persistent agent/session/memory data | $0.30 per GiB-month ($0.000410959 per GiB-hour) | hourly proration | VERIFIED | pricing page |
| Agent Gateway (Agent-to-Anywhere) | API calls and authorization requests during agent execution | "Agent Compute vCPU-h ($0.085) corresponds to 15,000 API calls or Authorization requests" = about $0.0000057 per call; effective July 13th 2026 | prorated per hour per project | VERIFIED | pricing page |
| Memory Bank storage | memories incl. revisions | $0.30 per GiB-month (Agent Storage); billing began September 1st, 2026 | monthly | VERIFIED | pricing page |
| Memory Bank reads | retrieval API requests | 1 Agent Compute vCPU-h ($0.085) per 3 million read operations (about $0.0283 per 1M) | per request | VERIFIED | pricing page |
| Memory Bank writes | create/update requests | 1 Agent Compute vCPU-h ($0.085) per 1 million write operations | per request | VERIFIED | pricing page |
| Sessions reads / writes | loading history, saving turns | same ratios: $0.085 per 3M reads; $0.085 per 1M writes; storage at $0.30/GiB-month | per request | VERIFIED | pricing page |
| Skill registry | search/read; create/update | same ratios and storage | per request | VERIFIED | pricing page |
| Evaluations | agent-model response evaluations | 1 Agent Compute vCPU-h ($0.085) per 15,000 evaluations, plus evaluation-model tokens at model SKU rates | per evaluation | VERIFIED | pricing page |
| Model tokens | LLM inference | NOT in Agent Compute; billed at the model's own SKU on the same Google Cloud bill (Gemini rates: generative-ai pricing page, not read; Claude Sonnet 5.5 on Vertex assumed at Anthropic list $2 in / $10 out per 1M, UNVERIFIED) | per token | UNVERIFIED | pricing page link to generative-ai/pricing |
| Observability | traces, logs, metrics | Cloud Trace / Logging / Monitoring at their own rates (not on this page) | per GB | UNVERIFIED | release notes |

**Modifiers:** Flexible Savings Plan columns (1 year about 10% lower, next column about 20% lower: CALCULATED 0.0765/0.085 and 0.068/0.085; the third column's term label was not read). Batch/cache/priority belong to the model SKUs. Region/multi-region: not stated on this page.
**Free tier and credits:** not found on the page (UNVERIFIED); Google Cloud new-account credits not read.
**Tier gates:** not found; CMEK only on single-region endpoints (see Capabilities).
**Limits that act like prices:** quotas not read (UNVERIFIED); long-running operations up to 7 days (release notes) mean one session can accrue 168 h of compute.
**Idle / hidden costs:** Runtime idle time "waiting for the next prompt between turns is not billed", but allocated vCPU/RAM during a turn (including waiting for the model) is billed; Sandbox has no such exemption stated. Storage (sessions, Memory Bank) accrues monthly while idle. Gateway calls consume compute credit at the fractional rate above.
**Price history (last 12 months):** Memory Bank billing started 2026-09-01 and Agent Gateway billing effective 2026-07-13 (both VERIFIED on the page as dated notes). VERIFIED-ARCHIVE (https://cloud.google.com/vertex-ai/pricing, section "Agent Engine Runtime Pricing", USD): 2025-12-11 | vCPU "$0.0994 / 3,600 second" after 50 free hours per month; RAM "$0.0105 / 3,600 gibibyte second" after 100 free GiB-hours; free tier "First 180,000 vCPU-seconds free per month" and "First 360,000 GiB-seconds free per month"; Sessions, Memory Bank, Code Execution "will be published at a later date (they're currently free to use)" | http://web.archive.org/web/20251211112743/https://cloud.google.com/vertex-ai/pricing . 2026-03-08 | page announces "Starting February 11, 2026, billing will begin for Code Execution, Sessions, and Memory Bank" | http://web.archive.org/web/20260308020149/https://cloud.google.com/vertex-ai/pricing . 2026-04-15 (latest capture; none exists for 2026-06 or 2026-09) | vCPU $0.0864 per hour (-13% vs $0.0994 on 2025-12-11, CALCULATED: 0.0864 / 0.0994 = 0.869), RAM $0.009 per GiB-hour (-14%, 0.009 / 0.0105 = 0.857); Code Execution compute $0.0864 per vCPU hour and memory $0.0090 per GiB-hour; idle time not billed | http://web.archive.org/web/20260415093120/https://cloud.google.com/vertex-ai/pricing . Today's page (above): Agent Compute $0.085 per vCPU-hour and Agent Memory $0.009 per GiB-hour, so the cut happened between 2025-12-11 and 2026-04-15 (exact date not determinable) and a further small change ($0.0864 -> $0.085) happened between 2026-04-15 and 2026-12-08 (no capture in between; also the product page URL differs from the one the old rates were read on).

## Sources
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime (accessed 2026-12-08)
- http://web.archive.org/web/20251211112743/https://cloud.google.com/vertex-ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260308020149/https://cloud.google.com/vertex-ai/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260415093120/https://cloud.google.com/vertex-ai/pricing (Wayback, accessed 2026-12-08)
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes (rename entry 2026-04-22; 2026-12-08)
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale (2026-12-08)
- https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing (2026-12-08)
- https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations (not fetched; via search, 2026-12-08)
