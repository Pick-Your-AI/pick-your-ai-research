---
title: IBM watsonx Orchestrate
layer: L6
also_layers: [L1]
role: managed-platform
operated_by: hybrid  # IBM (SaaS; also on-premises via Cloud Pak for Data; local Developer Edition)
license: proprietary (ADK is on GitHub; licence not checked)
maturity: current docs, ADK 2.x line (521 pages) and 1.15.x line listed; individual features marked Public Preview (IBM ADK docs, accessed 2026-12-08)
vendor: IBM
l6_test: met
---
# IBM watsonx Orchestrate
IBM watsonx Orchestrate is IBM's enterprise agent platform. Builders use the Agent Development Kit (ADK), a Python library and `orchestrate` CLI, to import agents (YAML, JSON or Python) and tools into an environment, move them from draft to live, and have end users chat with them in a web UI, embedded chat or API. IBM operates the SaaS; the same product also exists on-premises. It is NOT a model API, and it is not only a chat app: the ADK is the build and deploy surface.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md)
- Runs on: IBM-hosted SaaS, on-premises (CPD), watsonx.ai models and other models via its LLM management
- Speaks: A2A (external agents), MCP toolkits (local and remote), OpenAI-style chat-completions (`external_chat`)
- Accepts: native agents; external agents built with e.g. LangGraph, CrewAI, BeeAI hosted by the user
- Alternatives (same layer): [Bedrock AgentCore](bedrock-agentcore.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md), [Salesforce Agentforce](agentforce.md), [Copilot Studio](copilot-studio.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | ADK "configure[s] agents that run on the IBM watsonx Orchestrate platform"; agents have draft and live states | https://developer.watson-orchestrate.ibm.com/ ; .../agents/import_agent.md , 2026-12-08 |
| T2 agent lifecycle as service resource | met | `orchestrate agents import/create/export/copy`, `--safe` for updates, draft then live deploy; OpenAPI spec published | .../agents/import_agent.md , 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Traces via `orchestrate observability traces`, UI and API; Langfuse integration for LLM monitoring; connections for tool auth | .../traces/overview.md , 2026-12-08 |

Verdict: L6 (invocation-by-id details read only indirectly via the published OpenAPI spec and chat-thread tutorials)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Declarative agent file (YAML/JSON/Python), or "custom agents": a code directory zipped and uploaded with `--package-root` | VERIFIED | https://developer.watson-orchestrate.ibm.com/agents/import_agent.md (2026-12-08) |
| Frameworks accepted | Native agents (styles default, react, plan-act); external agents on any framework via `external_chat` or A2A; connectors for watsonx.ai agents, watsonx Assistants and Salesforce Agentforce agents | VERIFIED | https://developer.watson-orchestrate.ibm.com/agents/connect_agent.md (2026-12-08) |
| Session isolation | Conversation threads exist in the chat API; sandboxing of runs: unknown | UNVERIFIED | llms index, 2026-12-08 |
| Memory | Not read: unknown | UNVERIFIED | - |
| Identity / auth | Connections map credentials to tools and custom agents (auto-mapped since 2.11.0); external agents use BEARER_TOKEN, API_KEY or NONE | VERIFIED | import_agent.md, connect_agent.md |
| Tool gateway / MCP | Local and remote MCP toolkits importable; ADK also ships its own MCP server | VERIFIED (index titles) | https://developer.watson-orchestrate.ibm.com/_llms/2-x.txt (2026-12-08) |
| Observability | Traces (SaaS, on-prem, Developer Edition with flag); export of traces from external agents via an Observability SDK and OpenTelemetry; Langfuse | VERIFIED | .../traces/overview.md (2026-12-08) |
| A2A | External agents attach via A2A; a platform endpoint lists supported A2A versions. Whether native agents are exposed as A2A servers: unknown | VERIFIED (inbound) | connect_agent.md |
| Pricing unit | Not read; no pricing page fetched: unknown | UNVERIFIED | - |
| Regions | unknown | UNVERIFIED | - |

## Limits and gotchas
- Developer Edition has only the draft environment, is single-user and non-production, and deploy commands fail there.
- On-premises installs need a default chat LLM imported before any agent can be created, or creation fails with a generic error.
- Traces are limited to SaaS, on-prem (CPD 5.3.1-patch5 or later) and Developer Edition started with a telemetry flag.
- The external_chat sample puts a token in plain YAML; use connections for secrets.
- Some features (external knowledge-base connection, MCP workflows) are Public Preview.

## Run it locally?
Partly: the Developer Edition runs a local server for drafting and testing, but it is single-user, non-production, and has no live/deploy stage.

## Pricing
Checked 2026-12-08 · pricing page: https://www.ibm.com/products/watsonx-orchestrate/pricing (USD list; "Prices shown are indicative, may vary by country, exclude any applicable taxes and duties, and are subject to product offering availability in a locale.")
IBM sells flat monthly plans with usage ceilings, not a metered rate card. The page names no token, tool-call, session-hour or "resource unit" price for the plans.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Plan subscription: Essentials | the platform (agent building, orchestration, workflow and document processing, catalog, control plane) | "Starting at $578.00 USD Per month" | per month, flat | VERIFIED | pricing page |
| Plan subscription: Standard | same plus "Higher usage limits ... Higher message throughput ... Higher concurrent usage" | "Starting at $6,930.00 USD Per month" | per month, flat | VERIFIED | pricing page |
| Plan subscription: Premium | adds "Data isolation", "Dedicated data space", "HIPPA-ready option" (sic) | "Contact us" (contact sales; no price) | n/a | VERIFIED | pricing page |
| Monthly active users (cap) | users who chat with agents | Essentials 4,000; Standard 40,000; Premium "Custom" | per month | VERIFIED (row "Monthly active users 4,000 40,000 Custom") | pricing page |
| Messages per month (cap) | chat messages handled | Essentials up to 200,000; Standard up to 2,000,000; Premium "Custom"; "Message usage Capped per user" | per month; the definition of a "message" is not on the page | VERIFIED (cap); UNVERIFIED (what counts) | pricing page |
| Documents for agent knowledge (cap) | knowledge-base storage | Up to 10 GB (Essentials and Standard) | per plan | VERIFIED | pricing page |
| Partner add-on agents (optional) | third-party agents sold in the catalog | each bundles an allowance, e.g. "Bright Data Web Agent 105,000 API calls", "Tavily Research Agent 15,000 API credits", "AI Squared - Sparx Agent 40,000 API calls", "nativeMsg 45,000 messages"; add-on price not shown | per allowance | VERIFIED (allowances); UNVERIFIED (add-on prices) | pricing page |
| LLM tokens | model inference | no per-token price; "Core AI and LLMs" and "Premier LLM" are listed as plan features, so tokens are not a separate invoice line on the page | n/a | UNVERIFIED whether any token or fair-use cap applies beyond the message caps | pricing page |
| Resource units / tool calls / runtime hours | - | not on this page | n/a | UNVERIFIED (searched the page text; terms not present) | - |

CALCULATED per-message equivalents if a plan's message cap were used in full: Essentials $578 ÷ 200,000 = $0.00289 per message; Standard $6,930 ÷ 2,000,000 = $0.003465 per message.
**Modifiers:** none published for batch, cache, long-context, priority or spot. Region: the page says price "may vary by country". Deployment: "fully managed multi-cloud service on IBM Cloud, AWS or in your own on-premises environment"; purchase "directly from the IBM Cloud Catalog or through AWS Marketplace" (AWS Marketplace price may differ, not checked).
**Free tier and credits:** "Try and explore watsonx Orchestrate for a 30-day free period by using the watsonx Orchestrate trial access" (Trial plan: agent building/orchestration, chat interface, tools catalog, control plane, evaluation/observability). No credit amount stated.
**Tier gates:** Essentials has the "Control plane" and "Security and access control"; Standard adds higher caps and ready-to-use domain agents; only Premium has data isolation, a dedicated data space, "End-to-end protection", a HIPAA-ready option and "Enterprise-grade scale". Voices ("Premier voices") and channels (Webchat, voice, Slack, Teams) are listed for Essentials and Standard.
**Limits that act like prices:** the caps in the table are the price lever: Essentials 4,000 MAU / 200,000 messages, Standard 40,000 MAU / 2,000,000 messages, 10 GB documents. What happens beyond the cap (overage, throttling, forced upgrade) is not stated: UNVERIFIED. "Message usage: Capped per user."
**Idle / hidden costs:** the plan fee is charged monthly regardless of use (flat plan; "Starting at" means the quoted price is a floor). Add-on agents are extra. Partner prices unknown. No idle or runtime meter exists on the page.
**Scenarios (CALCULATED from list "starting at" prices; message counts are assumptions because "message" is undefined):**
- S1: n/a at session granularity (flat plan). A single session adds $0 to the bill; the plan cost is $578/month (Essentials).
- S2: n/a, no token meter; 1M input tokens is not a billable unit. Retrieval is capped by 10 GB of documents.
- S3: 6,000 sessions × assume ≤ 33 messages each stays inside the Essentials 200,000-message cap (200,000 ÷ 6,000 = 33.3), so $578/month; if the agent exchanges more messages (120,000 tool calls are not messages), Standard $6,930/month covers up to 2,000,000. Whether tool calls count as messages is UNVERIFIED.
- S4: 10 seats are well inside 4,000 MAU; the 20M in + 2M out tokens have no meter. One plan covers the team and the S3 agent: $578/month if total messages ≤ 200,000, else $6,930/month (CALCULATED range, message volume unknown).
**Price history (last 12 months):** VERIFIED-ARCHIVE (https://www.ibm.com/products/watsonx-orchestrate/pricing): 2026-09-15 | Essentials "Starting at $530.00 USD Per month", Standard "Starting at $6,360.00 USD Per month" | http://web.archive.org/web/20260915142532/https://www.ibm.com/products/watsonx-orchestrate/pricing -> 2026-12-06 | Essentials $578.00, Standard $6,930.00 per month (Essentials +9.1%, 578 / 530 = 1.091; Standard +9.0%, 6,930 / 6,360 = 1.090; CALCULATED), a change between 2026-09-15 and 2026-12-06. Earlier captures show no dollar amounts in their text: 2025-12-09 (text mentions "enjoy 10% off when you choose the Essentials annual subscription" and "Free Trial ... Essentials ... Standard"; no price) http://web.archive.org/web/20251209090048/https://www.ibm.com/products/watsonx-orchestrate/pricing ; 2026-03-05 http://web.archive.org/web/20260305120246/https://www.ibm.com/products/watsonx-orchestrate/pricing and 2026-07-15 http://web.archive.org/web/20260715205929/https://www.ibm.com/products/watsonx-orchestrate/pricing (no price amounts in the text), so when public prices first appeared (between 2026-07-15 and 2026-09-15) is bracketed but not exact. Clerk price-platforms-h2 (2026-12-08) read 2026-03-05 and 2026-07-15 snapshots (no "$" amounts extracted) and the 2026-12-06 snapshot, which shows "Starting at $578.00 USD Per month" and "Starting at $6,930.00 USD Per month" with "20,000 compute credits", "15,000 API credits" (http://web.archive.org/web/20261206224205/https://www.ibm.com/products/watsonx-orchestrate/pricing). When the published prices first appeared is UNVERIFIED (12 page versions since 2025-12-01).

## Sources
- https://www.ibm.com/products/watsonx-orchestrate/pricing (VERIFIED 2026-12-08, curl with browser UA)
- http://web.archive.org/web/20251209090048/https://www.ibm.com/products/watsonx-orchestrate/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260915142532/https://www.ibm.com/products/watsonx-orchestrate/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20251209090048/https://www.ibm.com/products/watsonx-orchestrate/pricing (snapshot exists; text unread)
- https://developer.watson-orchestrate.ibm.com/ (VERIFIED, 2026-12-08)
- https://developer.watson-orchestrate.ibm.com/agents/import_agent.md (VERIFIED, 2026-12-08)
- https://developer.watson-orchestrate.ibm.com/agents/connect_agent.md (VERIFIED, 2026-12-08)
- https://developer.watson-orchestrate.ibm.com/traces/overview.md (VERIFIED, 2026-12-08)
