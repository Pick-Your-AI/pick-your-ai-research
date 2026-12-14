---
title: Amazon Bedrock AgentCore
layer: L6
also_layers: [L5]
role: managed-platform
operated_by: provider-managed  # AWS (managed service)
license: proprietary (managed service; SDKs and CLI on GitHub)
maturity: GA (platform GA Oct 2025; components vary, see Capabilities)
vendor: AWS
l6_test: met
---
# Amazon Bedrock AgentCore
AgentCore is an AWS-operated set of modular services for deploying, running and governing AI agents: a serverless agent runtime, memory, a tool gateway, agent identity, a browser and a code sandbox, tracing, evaluations and policy. It is used by teams that already build agents with an open-source framework and want AWS to host them. It is NOT [Amazon Bedrock](amazon-bedrock.md) the model API (L7), and it is not an agent framework: the SDK/CLI that packages an agent is tooling, and frameworks such as [Strands Agents](strands-agents.md) sit at L3. Its browser and code-interpreter services are L5 tools that also exist as separate parts of the same product. The docs say the services "work together or independently". (VERIFIED, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html, 2026-12-08)

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md); Browser and Code Interpreter are also [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: AWS microVMs (the pages read do not name the hypervisor; relation to [Firecracker](firecracker.md): unknown)
- Deploys from: agents built with [Strands Agents](strands-agents.md), [LangGraph](langgraph.md), [CrewAI](crewai.md), [Google ADK](google-adk.md), [OpenAI Agents SDK](openai-agents-sdk.md)
- Speaks: [MCP](mcp.md), [A2A](a2a.md), OpenTelemetry ([OTel GenAI](otel-genai.md))
- Alternatives (same layer): [Claude Managed Agents](claude-managed-agents.md), [OpenAI Agents API](openai-agents-api.md), [Gemini Enterprise Agent Runtime](gemini-enterprise-agent-runtime.md), [Foundry Agent Service](azure-ai-foundry-agent-service.md), [LangGraph Platform](langgraph-platform.md), [Amazon Bedrock Agents](bedrock-agents.md) (older AWS service)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | Runtime is "a secure, serverless runtime environment purpose-built for deploying and scaling dynamic AI agents and tools" | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html, 2026-12-08 |
| T2 agent lifecycle as service resource | met | CreateAgentRuntime; each update makes an immutable version; endpoints with ARN (DEFAULT or custom via CreateAgentRuntimeEndpoint) are invoked by id | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html, 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Memory, Identity, Observability (OTel traces), Evaluations, Policy | same overview page, 2026-12-08 |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | A containerized app (container image, up to 10 GB for V2 agents) or code deployed directly (direct code deployment documented Nov 2025; Node.js direct code Apr 2026). Deployed via AgentCore CLI, SDKs (Python, TypeScript, Rust) or AWS SDKs | VERIFIED | release notes https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.md ; runtime-how-it-works.html (2026-12-08) |
| Frameworks / models | Any framework (CrewAI, LangGraph, LlamaIndex, Google ADK, OpenAI Agents SDK, Strands) and any model in or outside Bedrock | VERIFIED | overview page (2026-12-08) |
| Session isolation, length | Each session runs in a dedicated microVM with isolated CPU, memory, filesystem; up to 8 h total; terminated after 15 min idle; memory sanitized on end | VERIFIED | runtime-how-it-works.html (2026-12-08) |
| Memory | Short-term (multi-turn) and long-term (across sessions, shared between agents); GA, Oct 2025 platform GA | VERIFIED | overview page (2026-12-08) |
| Identity / auth | Agent identity service compatible with Cognito, Okta, Entra ID, Auth0; OBO token exchange (Apr 2026); "agent and workload identity" is preview (Dec 2026) | VERIFIED | overview; release notes (2026-12-08) |
| Tool gateway / MCP / A2A | Gateway turns APIs, Lambda functions into MCP-compatible tools and fronts existing MCP servers; Runtime supports MCP and A2A | VERIFIED | overview page (2026-12-08) |
| Observability | Traces in OTel-compatible format, with CloudWatch; Evaluations GA 31 Mar 2026 (13 built-in evaluators) | VERIFIED | overview; release notes (2026-12-08) |
| Other components | Harness (managed agent loop, `CreateHarness`/`InvokeHarness`): preview Apr 2026, GA Jul 2026. Policy: preview Dec 2025, GA Mar 2026. Registry: GA Aug 2026. Payments: preview May 2026. Browser and Code Interpreter: part of GA platform, Oct 2025 | VERIFIED | release notes (2026-12-08) |
| Pricing unit | Runtime billed per vCPU-hour and GB-hour (e.g. arm $0.1276/vCPU-h, $0.0169/GB-h consumption); Browser/Code Interpreter $0.0895/vCPU-h; Gateway $0.005 per 1,000 InvokeTool calls; Policy $0.000025 per request; Memory per GB / per 1,000 records | VERIFIED | https://aws.amazon.com/bedrock/agentcore/pricing/ (2026-12-08) |
| Regions | Runtime microVMs V1 in all 25 listed regions incl. GovCloud (US-West) and China; V2 and harness in fewer (e.g. not us-west-1). GA started in nine regions (Oct 2025) | VERIFIED | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html (2026-12-08) |

## Limits and gotchas
- Session state is ephemeral; durable context needs AgentCore Memory (VERIFIED, runtime-how-it-works.html).
- Region/feature coverage is uneven (Harness and V2 not everywhere).
- Agent code is billed separately from model tokens; model charges follow the chosen provider. Observability data is charged at CloudWatch rates.
- Component maturity differs: several items (agent/workload identity, Strands Box, EFS mounts, dataset evaluation) are marked preview in the Dec/Nov 2026 release notes.
- Release notes list "Runtime: Instances" (EC2-based compute) with a 12% management fee example on the pricing page; details not read.

## Run it locally?
The managed services cannot be run locally. The AgentCore CLI (github.com/aws/agentcore-cli) can "develop locally" and deploy (VERIFIED, release notes Feb 2026), so agent code runs locally; Memory/Gateway/Identity still call AWS.

## Pricing
Checked 2026-12-08 · pricing page: https://aws.amazon.com/bedrock/agentcore/pricing/ · region: US list price (us-east-1 default; page does not list regional variation)
Quote (VERIFIED): "Billing is calculated per second, using actual CPU and memory consumption, with a 1-second minimum"; "CPU scales to zero during I/O wait (waiting for LLM responses, tool / API calls, or database queries)"; "Idle memory is reclaimed automatically in Runtime v2 after 120 seconds"; "128MB minimum memory billing applies for memory". Memory is billed at "the peak memory consumed up to that second".

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Runtime v2 CPU (arm), consumption | active CPU of the agent microVM | $0.1276 per vCPU-hour ($0.0997 committed baseline) | per second, 1 s min; zero during I/O wait | VERIFIED "$0.1276 per vCPU-hour (consumption)" | pricing page |
| Runtime v2 memory (arm) | peak GB held by the session | $0.0169 per GB-hour ($0.0132 committed baseline) | per second; 128 MB min; idle memory reclaimed after 120 s | VERIFIED "$0.0169 per GB-hour (consumption)" | pricing page |
| Runtime v2 CPU / memory (x86) | same, x86 | $0.1505 per vCPU-hour / $0.0199 per GB-hour (committed $0.1176 / $0.0156) | same | VERIFIED | pricing page |
| Runtime instances | EC2-based managed instance | EC2 rate plus management fee (page example: 12% of $0.289/h c7g.2xlarge on-demand; EBS billed even while stopped) | hourly | VERIFIED (worked example only; full table not read) | pricing page |
| Browser Tool CPU / memory | browser sandbox active resources | $0.0895 per vCPU-hour; $0.00945 per GB-hour | per second; "I/O wait and idle time is free" if no background process | VERIFIED "$0.0895 per vCPU-hour" | pricing page |
| Code Interpreter CPU / memory | code sandbox active resources | $0.0895 per vCPU-hour; $0.00945 per GB-hour | per second; same idle rule | VERIFIED | pricing page |
| Web Search on AgentCore | search queries | first 5,000 queries free monthly, then $7.00 per 1,000 queries (shared across regions/accounts in an org) | per query | VERIFIED | pricing page |
| Web Answer on AgentCore | answer tool calls | $10 per 1000 tool calls | per call | VERIFIED | pricing page |
| Gateway API invocations | ListTools / InvokeTool / Ping | $0.005 per 1,000 invocations | per call | VERIFIED | pricing page |
| Gateway Search API | semantic tool search | $0.025 per 1,000 invocations | per call | VERIFIED | pricing page |
| Gateway tool indexing | tools indexed | $0.02 per 100 tools indexed per month | monthly | VERIFIED | pricing page |
| Identity | token / API-key requests for non-AWS resources | $0.010 per 1,000 requests; no charge when used through Runtime or Gateway | per request | VERIFIED | pricing page |
| Memory short-term | events: ingest, retrieve, store | $1.00 per GB ingested; $0.20 per GB retrieved; $0.10 per GB-month | events billed at 12 KB min, 64 KB max each; storage prorated hourly over the event TTL | VERIFIED | pricing page |
| Memory long-term | records stored / retrievals | $0.75 per 1,000 records/month (built-in); $0.25 per 1,000 records/month (override/self-managed); $0.50 per 1,000 retrievals | per record / per retrieval | VERIFIED; model use for extraction "billed separately" | pricing page |
| Observability | spans, logs, metrics | "Charged as per Amazon CloudWatch pricing" (separate AWS bill line) | CloudWatch | VERIFIED | pricing page |
| Evaluations | orchestration + judge tokens | $0.50 per 1,000 orchestration tasks; $0.20 per 1M input / $1.00 per 1M output tokens (reasoning model) | per task / token | VERIFIED | pricing page |
| Policy | authorization requests; policy-authoring tokens | $0.000025 per request (first 100 temporal policies per engine no auth charge); $0.13 per 1,000 input tokens processed; Guardrails billed per Bedrock page | per request | VERIFIED | pricing page |
| Agent Registry | records, search, list/get | first 5,000 records free then $0.400 per 1,000; first 1,000,000 search calls free then $0.020 per 1,000; first 2,000,000 list/get free then $0.004 per 1,000 | monthly | VERIFIED | pricing page |
| Payments | agentic commerce APIs | no charge for payment-intent/approval/capture APIs; CreateInstrument / ProcessPayment incur the wallet provider's fee (Coinbase CDP, Privy); processor fees paid to Stripe/PayPal/Amazon Pay | per call | VERIFIED | pricing page |
| Model tokens | LLM inference | NOT on the AgentCore meters; billed by the model service you call, e.g. [Amazon Bedrock](amazon-bedrock.md) (Claude Sonnet 5.5 list $2 in / $10 out / $0.10 cache-read per 1M on Anthropic's API; Bedrock's own page loads rates by script, so the Bedrock rate is UNVERIFIED and assumed equal) | per token | SECONDARY (see [claude-models](claude-models.md)) | pricing page: "you may incur additional charges for model usage in your account" |

**Modifiers:** committed baseline = discounted rate for committed capacity (arm CPU $0.0997 vs $0.1276 consumption, about 22% lower; CALCULATED 1 − 0.0997/0.1276). Architecture: x86 is about 18% above arm (0.1505/0.1276). Batch / priority / cache / long-context: n/a on the platform (apply to the model API). Direct-code deployment artifacts "billed at Amazon S3 Standard rates, starting April 15, 2026".
**Free tier and credits:** "New AWS customers receive up to $200 in Free Tier credits"; Web Search 5,000 queries/month free; Agent Registry free quotas above. "No minimum fees and no upfront commitments" for consumption use.
**Tier gates:** none found on the pricing page (no plan tiers; components are separate services). Runtime v2 and Harness are not in every region (see Capabilities).
**Limits that act like prices:** sessions end after 15 min idle or 8 h total (docs, see Capabilities); service quotas not read (UNVERIFIED).
**Idle / hidden costs:** CPU idle in I/O wait is not billed; memory held for the session is billed at peak until idle reclamation after 120 s; Runtime instances bill EC2 + 12% fee and EBS while stopped; Observability goes to CloudWatch; Memory extraction models "billed separately"; Policy and Evaluations carry token charges.
**Price history (last 12 months):** (read by the area lead 2026-12-08; VERIFIED-ARCHIVE)
| date | change | source |
|---|---|---|
| 2025-11-29 (baseline) | Runtime "Consumption based CPU Memory $0.0895 per vCPU-hour $0.00945 per GB-hour" (same rate as Browser and Code Interpreter); Gateway "$0.005 per 1,000 invocations", Search API "$0.025 per 1,000", Tool Indexing "$0.02 per 100 tools indexed per month" | http://web.archive.org/web/20251129132810/https://aws.amazon.com/bedrock/agentcore/pricing/ |
| 2026-06-14 | Runtime still "Active Consumption Based CPU Memory $0.0895 per ..." | http://web.archive.org/web/20260614023840/https://aws.amazon.com/bedrock/agentcore/pricing/ |
| 2026-09-09 | Runtime still "Runtime microVMs Active Consumption Based CPU $0.0895 per vCPU-hour ... Memory $0.00945 per GB-hour"; "Runtime instances" (instance-based, management fee) now listed | http://web.archive.org/web/20260909054922/https://aws.amazon.com/bedrock/agentcore/pricing/ |
| between 2026-09-09 and 2026-12-08 | Runtime re-priced as "Runtime microVMs v2": arm $0.1276 per vCPU-hour and $0.0169 per GB-hour (consumption), x86 $0.1505 / $0.0199, plus a "committed baseline" tier (arm $0.0997 / $0.0132). Per vCPU-hour that is +43% (arm) / +68% (x86) over the old $0.0895, and memory +79% / +111% over $0.00945; the live page no longer shows a v1 rate. Browser and Code Interpreter stay at $0.0895 / $0.00945. Gateway rates unchanged. | live page (VERIFIED 2026-12-08) vs the 2026-09-09 snapshot; exact change date not found |

## Sources
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html (accessed 2026-12-08)
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html (2026-12-08)
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.md (2026-12-08)
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html (2026-12-08)
- https://aws.amazon.com/bedrock/agentcore/pricing/ (2026-12-08)
