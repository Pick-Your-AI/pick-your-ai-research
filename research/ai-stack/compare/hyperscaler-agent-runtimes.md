---
title: Hyperscaler agent runtimes compared (AgentCore, Gemini Agent Runtime, Foundry Agent Service, Claude Managed Agents)
layer: L6
---
# Hyperscaler agent runtimes compared

All four products are on [L6 Managed agent platform](../layers/l6-managed-agent-platform.md) and passed all three L6
tests. Three of them are framework-agnostic cloud runtimes. Claude Managed Agents is the outlier: it runs Anthropic's
own agent harness, not your code. It is included because it is the model-vendor runtime most often compared with them.
Every cell comes from the linked product page, which carries the source URL and evidence level; all sources were
accessed 2026-12-08. "unknown" means the sources read did not say.

Products: [Amazon Bedrock AgentCore](../products/bedrock-agentcore.md) (AWS),
[Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md) (Google Cloud),
[Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) (Microsoft),
[Claude Managed Agents](../products/claude-managed-agents.md) (Anthropic).

## Naming (as of 2026-12-08)
- Google: Vertex AI Agent Engine became **Agent Runtime** in "Gemini Enterprise Agent Platform" on 2026-04-22
  (Google release notes, VERIFIED). The API resource is still called `ReasoningEngine`.
- Microsoft: Azure AI Foundry Agent Service is now **Foundry Agent Service** in **Microsoft Foundry**. Learn docs list
  Azure AI Foundry as the previous brand (VERIFIED). Ignite posts from Nov 2025 already use the new name (SECONDARY),
  and the exact rename day is unknown.
- AWS: AgentCore was in preview from Jul 2025 and reached GA in Oct 2025. The older Bedrock Agents is now "Agents
  Classic" and has been closed to new customers since 2026-07-30
  ([Amazon Bedrock Agents](../products/bedrock-agents.md)).
- Anthropic: Claude Managed Agents is a public beta (header `managed-agents-2026-04-01`).

## Matrix
| dimension | Bedrock AgentCore | Gemini Enterprise Agent Runtime | Foundry Agent Service | Claude Managed Agents |
|---|---|---|---|---|
| Deployment unit | Container image (up to 10 GB for V2) or direct code deploy (Python; Node.js since Apr 2026); a managed `Harness` is also available (GA Jul 2026) | Container (Artifact Registry image or Dockerfile meeting the runtime contract); SDK templates wrap framework objects | Prompt agent (declarative config) or hosted agent (container in ACR, or a .zip that Foundry builds) | Declarative agent config (model, prompt, tools, MCP servers, skills) plus environment and session; no code |
| Frameworks accepted | Any framework; docs name Strands, LangGraph, CrewAI, LlamaIndex, ADK, OpenAI Agents SDK | ADK (full integration); LangChain, LangGraph, AG2, LlamaIndex (templates); CrewAI and others as custom | Microsoft Agent Framework, LangGraph/LangChain, OpenAI Agents SDK, Claude Agent SDK, Copilot SDK, custom code | None; Anthropic's own harness, Claude models only |
| Session isolation | Dedicated microVM per session (isolated CPU, memory, filesystem), memory sanitized at end | "Isolated" sessions; the mechanism is not documented in the pages read (unknown) | Hosted agents: compute provisioned per session, isolated from other sessions | Sandbox per session (Anthropic cloud or self-hosted sandbox); the mechanism is not stated |
| Session length limits | Up to 8 h per session; ends after 15 min idle | Long-running operations up to 7 days; max session length unknown | Idle timeout 2-240 min (default 15), then compute is deprovisioned and state persisted; absolute max unknown | "Minutes or hours", resumable; max unknown |
| Memory | AgentCore Memory: short-term and long-term, shareable across agents | Sessions plus Memory Bank (long-term; billed since 2026-09-01) | Session state persistence and conversations; a long-term memory product was not read (unknown) | Memory stores across sessions (beta header `agent-memory-2026-07-22`) |
| Identity / auth | AgentCore Identity (Cognito, Okta, Entra ID, Auth0), OBO token exchange; agent/workload identity in preview | IAM agent identity, service accounts, OAuth clients, VPC-SC | Automatic Microsoft Entra identity per hosted agent; RBAC, VNet | API key; vaults hold OAuth credentials for MCP servers |
| Tools / gateway / MCP | Gateway turns APIs and Lambdas into MCP tools; Browser and Code Interpreter as services | Agent Gateway (GA 2026-06-18); Agent Registry for agents and MCP servers; code execution sandbox | Toolboxes: curated tools behind one managed MCP endpoint | Built-in bash, file, web search/fetch; MCP servers |
| A2A | Supported by Runtime | A2A agent guide; Registry lists A2A v1; maturity unverified | A2A v1.0 GA (v0.3 preview) | unknown |
| Observability | OTel-format traces with CloudWatch; Evaluations GA 2026-03-31 | Cloud Trace/Logging; Agent Observability GA with OTel default-on for new ADK agents | Tracing, metrics, evaluations, Application Insights | Event stream with span events |
| Regions | Runtime V1 in 25 listed regions incl. GovCloud and China; V2/Harness in fewer | About two dozen single regions plus us/eu multi-region (SECONDARY) | Hosted agents in a listed set (e.g. East US, Japan East, France Central) | `inference_geo` pin; full list unknown |
| Pricing unit | vCPU-hour and GB-hour of consumption (e.g. arm $0.1276/vCPU-h, $0.0169/GB-h); Gateway per 1,000 tool calls; Memory per record/GB | Agent Compute $0.085/vCPU-h, Agent Memory $0.009/GiB-h, per-second rounding; idle time between turns not billed | Prompt agents: model + tool usage; hosted agents: vCPU-hour and GiB-hour (rates not published on the page as fetched) | Tokens plus $0.08 per session-hour while `running` (idle free) |
| Maturity | GA (Oct 2025); components vary (Policy GA Mar 2026, Harness GA Jul 2026, Registry GA Aug 2026, identity parts preview) | GA features (Observability, Gateway, Registry GA 2026-06-18) | Prompt agents and A2A v1.0 GA; some hosted-agent APIs preview | Beta |
| Run it yourself? | No (the CLI runs agent code locally for development) | No (containers are portable) | Pricing page says hosted agents can run on your own AKS | Self-hosted sandboxes, plus a self-hosted variant of the whole service |

## How to read the differences
- **What you hand over.** On AgentCore, Agent Runtime and Foundry hosted agents you deploy your own code, and the cloud
  runs it. On Claude Managed Agents, Foundry prompt agents and the AgentCore Harness you deploy a configuration, and
  the provider runs its own agent loop. That code-versus-config split matters more than which cloud you pick.
- **Billing shape.** The three clouds bill compute time (vCPU-hours and memory GB-hours), while Anthropic bills an
  active session-hour on top of tokens. Google and Anthropic both say idle time is not billed.
- **Isolation.** Only AgentCore documents a microVM per session in the pages read. The others say sessions are
  isolated without naming the mechanism.

## Related
- Full L6 matrix: [Managed agent platforms compared](managed-agent-platforms.md)
- The SDKs that deploy to these runtimes are L3:
  [Strands Agents](../products/strands-agents.md), [Google ADK](../products/google-adk.md),
  [Microsoft Agent Framework](../products/microsoft-agent-framework.md),
  [Claude Agent SDK](../products/claude-agent-sdk.md). They are not compared here because they sit on another layer.
