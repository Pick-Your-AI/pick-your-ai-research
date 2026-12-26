---
title: Alibaba Cloud AgentRun
layer: L6
also_layers: [L5, L7]
role: managed-platform
operated_by: provider-managed
license: proprietary
maturity: unknown (product docs live in December 2026; API version 2025-09-10; GA/preview status not stated on the pages read)
vendor: Alibaba
l6_test: met
---
# Alibaba Cloud AgentRun

AgentRun is an Alibaba Cloud service that hosts agent applications: you create an agent (no-code in AI Studio,
low-code "Quick Create Agent", or pro-code in Python, Node.js or Java with any framework), AgentRun runs it on a
serverless agent runtime built on Function Compute, and it adds sandboxes (code interpreter, browser, "AIO
Sandbox"), a memory store, a model proxy and observability. It is not Alibaba's model API (Model Studio / Qwen API
are L7) and not a framework: AgentScope, LangChain, CrewAI and Google ADK are L3 frameworks whose code can be
deployed onto it. Its model proxy is an L7 gateway component and its sandboxes are usable alone (L5).

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md); components also on
  [L5](../layers/l5-tools-services.md) (sandboxes, memory) and [L7](../layers/l7-model-api-gateway.md) (model proxy)
- Runs on: Alibaba Cloud Function Compute; sandboxes on microVM-based secure containers
- Deploys onto it: [LangChain](langchain.md), [CrewAI](crewai.md),
  [Google ADK](google-adk.md) code, AgentScope code, or a container image
- Alternatives (same layer): [Amazon Bedrock AgentCore](bedrock-agentcore.md),
  [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md),
  [Foundry Agent Service](azure-ai-foundry-agent-service.md),
  [DigitalOcean Managed Agents](digitalocean-managed-agents.md)

## L6 test
| test | verdict (met / not met / unresolved) | evidence (quote or paraphrase) | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | "a cloud native runtime for agent applications"; "a serverless platform optimized for agent scenarios, including the execution environment, model gateway, tool invocation, logging, monitoring" | https://www.alibabacloud.com/help/en/agentrun/what-is-agentrun (2026-12-08) |
| T2 agent lifecycle as service resource | met | CLI `ar`: create/update a Super Agent declaratively in YAML, "Deploy an Agent Runtime from a container image", `ar runtime list`, export a runtime to YAML and re-apply; hosted agents callable over a unified HTTP API | https://www.alibabacloud.com/help/en/agentrun/use-the-agentrun-cli-to-manage-agentrun-in-terminals-and-ci-pipelines (2026-12-08) |
| T3 agent-ops facility beyond inference | met | session affinity per conversation; sandboxes (code interpreter with file and session management, browser); memory store; logging, monitoring, permission system | https://www.alibabacloud.com/help/en/agentrun/what-is-agentrun (2026-12-08) |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | low-code agent config (model + prompt + tools + sandbox), YAML "Super Agent", or pro-code agent / container image as an Agent Runtime | VERIFIED | https://www.alibabacloud.com/help/en/agentrun/use-the-agentrun-cli-to-manage-agentrun-in-terminals-and-ci-pipelines (2026-12-08) |
| Frameworks accepted | Python, Node.js, Java, "any framework"; named integrations LangChain, AgentScope, CrewAI, Google ADK | VERIFIED | https://www.alibabacloud.com/help/en/agentrun/what-is-agentrun (2026-12-08) |
| Runtime and session model | serverless on Function Compute, scale to zero, session affinity routes a session to the same instance; resources released after inactivity | VERIFIED | same (2026-12-08) |
| Invocation API | unified HTTP API compatible with OpenAI Chat Completions to call agents, models and tools; Python/Node.js SDKs | VERIFIED | same (2026-12-08) |
| Sandboxes | code interpreter, browser, AIO Sandbox (browser + code + terminal), microVM isolation, max 6 h per AIO instance | VERIFIED (sandbox as a service) / UNVERIFIED (6 h, microVM: search excerpt of the AIO Sandbox page, not read in full) | https://www.alibabacloud.com/help/en/agentrun/aio-sandbox-1 (2026-12-08) |
| Memory | Memory Store with long-term memory, conversation history, conversation state | UNVERIFIED (search excerpt of the doc page, not read in full) | https://www.alibabacloud.com/help/en/agentrun/memory-storage-overview-1 (2026-12-08) |
| Model governance | model proxy with multi-model load balancing, fallback, rate limiting, content moderation | VERIFIED | https://www.alibabacloud.com/help/en/agentrun/what-is-agentrun (2026-12-08) |
| Pricing unit | pay-as-you-go serverless (Function Compute billing); exact unit prices not read | UNVERIFIED | https://www.alibabacloud.com/help/en/functioncompute/pay-as-you-go-of-fc-agent-sandbox (2026-12-08) |
| Identity/auth | RAM AccessKey and RAM roles (AliyunAgentRunFullAccess, service-linked AliyunAgentRunSuperAgentRole) | VERIFIED | CLI page above (2026-12-08) |

MCP, A2A: not confirmed on the pages read (unknown). Regions: the CLI example uses cn-hangzhou and cn-shanghai; the full
region list is unknown.

## Limits and gotchas
- Maturity and international-region availability are not stated on the pages read; check the console for your region.
- AgentRun sandboxes are being moved to "FC Cloud Sandbox" (an upgrade guide exists), so sandbox names and billing may
  change (https://www.alibabacloud.com/help/en/agentrun/agenrun-sandbox-upgrade-fc-cloud-sandbox-scheme, not read in full).
- Memory is billed through the underlying LLM, vector search and storage calls, not as one line item (UNVERIFIED).

## Run it locally?
No for the platform. The `ar` CLI runs locally and agent code written with AgentScope or LangChain runs anywhere.

## Pricing
Checked 2026-12-08 · pricing page: no dedicated AgentRun billing page found (tried /help/en/agentrun/billing-overview and /product-overview/billing-overview: no content; a web search found none). Only the sandbox part has a readable price page: https://www.alibabacloud.com/help/en/functioncompute/pay-as-you-go-of-fc-agent-sandbox · region: international site; mainland-China disk price differs (below).
Status of the runtime meters: UNVERIFIED. A search summary says AgentRun agent runtimes run on Function Compute and "FC is billed based on your actual number of calls and resource usage" (SECONDARY, AgentRun tutorial page, not read in full); a generic FC page was reported (SECONDARY, not opened) at USD 0.000016384 per GB-second with 400,000 GB-s monthly free for flexible instances. Treat both as pointers, not AgentRun prices.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| FC Agent Sandbox vCPU (Std plan) | CPU of a sandbox while "active" | USD 0.01224 per vCPU-hour (Eco 0.00936; Pro 0.01872) | "Charges are calculated by the second. Usage shorter than 1 second is billed as 1 second."; settled hourly | VERIFIED "0.01224" | fc-agent-sandbox pay-as-you-go page |
| FC Agent Sandbox memory (Std) | GiB while active (or light hibernation, Pro only) | USD 0.006012 per GiB-hour (Eco 0.004608; Pro 0.009360) | per second | VERIFIED | same |
| FC Agent Sandbox disk | disk above allowance | USD 0.00031896 per GiB-hour (mainland China); USD 0.00025308 per GiB-hour elsewhere; first 15 GiB free while active ("Billable disk size = max(0, disk size - 15) GiB") | per second | VERIFIED | same |
| Deep hibernation | state kept on disk | "vCPU and memory charges stop. You are charged only for disk"; billed size = memory + disk, 15 GiB allowance does not apply | per second | VERIFIED | same |
| Light hibernation (Pro only) | paused with memory kept | "vCPU charges stop. You are charged only for memory and disk" | per second | VERIFIED | same |
| Snapshot storage | saved sandbox state | (memory size + disk size) x disk unit price x duration | per hour | VERIFIED | same |
| Template pre-warming | cached custom templates | size GiB x disk unit price x hours; charged from 00:00 UTC+8 on November 15, 2026; official templates free | per hour | VERIFIED | same |
| Agent runtime (Function Compute) | agent code execution | UNVERIFIED (see above) | UNVERIFIED | UNVERIFIED | n/a |
| Model gateway / tokens | LLM calls through AgentRun's model proxy | billed per model by the model service (Model Studio etc.); not read | per token | UNVERIFIED | n/a |
| Memory Store | memory | "billed through the underlying LLM, vector search and storage calls" (existing note, UNVERIFIED) | n/a | UNVERIFIED | n/a |
| Logs / monitoring | SLS and ARMS auto-activated | each has a free quota, then pay-as-you-go (SECONDARY, AgentRun tutorial via search) | per GB | SECONDARY | search result |

**Modifiers:** Eco / Std / Pro plans (Pro adds light hibernation and dedicated resources); regional disk price; no batch/cache items (model side not read).
**Free tier and credits:** 15 GiB free disk per active sandbox; FC flexible-instance free quota unverified.
**Tier gates:** light hibernation only on Pro; "Pay-as-you-go pricing is in invite-only preview" for FC Agent Sandbox per a search summary (SECONDARY, allowlisted customers in batches). The sandbox is moving to "FC Cloud Sandbox" (see Limits), so these rates may change.
**Limits that act like prices:** quotas not read.
**Idle / hidden costs:** active state bills vCPU + memory + disk continuously; idle sandbox must be hibernated to stop vCPU; hibernated sandboxes still bill disk (and memory on Pro light hibernation); snapshots and pre-warmed templates bill storage until deleted/evicted.
**Price history (last 12 months):** template pre-warming fee began 2026-11-15 (VERIFIED, page). Wayback not checked.

## Sources
- https://www.alibabacloud.com/help/en/functioncompute/pay-as-you-go-of-fc-agent-sandbox (2026-12-08)
- https://www.alibabacloud.com/help/en/agentrun/what-is-agentrun (2026-12-08)
- https://www.alibabacloud.com/help/en/agentrun/use-the-agentrun-cli-to-manage-agentrun-in-terminals-and-ci-pipelines (2026-12-08)
- https://www.alibabacloud.com/help/en/agentrun/aio-sandbox-1 (2026-12-08)
- https://www.alibabacloud.com/help/en/agentrun/memory-storage-overview-1 (2026-12-08)
- https://www.alibabacloud.com/help/en/agentrun/api-agentrun-2025-09-10-struct-agentruntime (2026-12-08)
