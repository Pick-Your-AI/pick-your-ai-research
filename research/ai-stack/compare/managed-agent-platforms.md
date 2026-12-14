---
title: Managed agent platforms compared (L6)
layer: L6
---
# Managed agent platforms compared

This page compares the products that passed all three tests of the
[L6 Managed agent platform](../layers/l6-managed-agent-platform.md) layer: T1 agent-specific execution service,
T2 agent lifecycle as a service resource, and T3 an agent-ops facility beyond inference. Products that failed or
are unresolved are listed under "Not in the matrix" at the end. Each cell is taken from the linked product page,
which carries the full source URL and evidence level. Where a cell matters for a decision (isolation, pricing), the
evidence link is repeated here. All sources were accessed 2026-12-08. "unknown" means the sources read did not say.

## Matrix A: what you deploy and how it runs
| product (vendor) | sub-kind | what you deploy | frameworks accepted | session isolation / limits | memory |
|---|---|---|---|---|---|
| [Bedrock AgentCore](../products/bedrock-agentcore.md) (AWS) | hyperscaler runtime | container or code; managed Harness | any ([docs](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)) | microVM per session, 8 h max, 15 min idle ([docs](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html)) | short- and long-term Memory service |
| [Bedrock Agents (Classic)](../products/bedrock-agents.md) (AWS) | hyperscaler, declarative | declarative config (model, instruction, action groups, KBs) | none | unknown | session and cross-session memory |
| [Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md) (Google) | hyperscaler runtime | container; SDK templates | ADK, LangChain, LangGraph, AG2, LlamaIndex, custom ([docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime)) | "isolated" sessions, mechanism unknown; long-running ops up to 7 days | Sessions + Memory Bank |
| [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) (Microsoft) | hyperscaler runtime | prompt agent (config) or hosted agent (container / zip) | Agent Framework, LangGraph, OpenAI Agents SDK, Claude Agent SDK, custom | per-session compute, idle timeout 2-240 min ([docs](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)) | session state; long-term unknown |
| [Alibaba Cloud AgentRun](../products/alibaba-cloud-agentrun.md) | hyperscaler runtime | low-code config, YAML Super Agent, or code/container runtime | LangChain, AgentScope, CrewAI, ADK, any | session affinity on Function Compute; microVM sandboxes (UNVERIFIED detail) | Memory Store (UNVERIFIED detail) |
| [DigitalOcean Managed Agents](../products/digitalocean-managed-agents.md) | cloud runtime for agent harnesses | YAML environment spec choosing a harness | Claude Code, Codex, OpenCode, Hermes, LangGraph, CrewAI, OpenHands, custom image ([docs](https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/concepts/agent-adapters/)) | microVM per session; pause/resume/fork; 744 h active compute cap per month ([docs](https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/limits/)) | session history and workspace; long-term unknown |
| [Claude Managed Agents](../products/claude-managed-agents.md) (Anthropic) | model-vendor hosted agent | declarative agent config + environment + session | none (Anthropic harness, Claude only) | sandbox per session; max length unknown ([docs](https://platform.claude.com/docs/en/managed-agents/overview)) | memory stores (beta) |
| [OpenAI Agents API](../products/openai-agents-api.md) (OpenAI) | model-vendor hosted agent | declarative config, saved as `agent_id` | none (Codex harness) | sandbox per session: OpenAI-hosted, self-hosted or none; max unknown ([docs](https://developers.openai.com/api/docs/guides/agents-api/architecture)) | durable session state; "history stores" unread |
| [Mistral Managed Agents](../products/mistral-agents-api.md) (Mistral) | model-vendor hosted agent | code container built from a Git commit (Agents SDK) | Mistral Agents SDK | container per session; default 24 h / 4 h idle ([docs](https://docs.mistral.ai/llms/studio/agents/llms.txt)) | stored sessions; long-term unknown |
| [LangSmith Deployment](../products/langgraph-platform.md) (LangChain) | framework-vendor cloud | code project (Docker image) | LangGraph native; ADK, Strands, Claude Agent SDK, CrewAI, AutoGen wrapped | thread-per-state; isolation unknown | checkpointer + cross-thread Store |
| [Letta Cloud](../products/letta-cloud.md) (Letta) | framework-vendor cloud | agent created via API (no code) | Letta harness only | "each in its own isolated computer" (vendor doc) | memory blocks, MemFS |
| [CrewAI AMP](../products/crewai-amp.md) (CrewAI) | framework-vendor cloud | Crew/Flow code (Git, ZIP, CLI) or Studio | CrewAI | unknown | unknown |
| [Agentforce](../products/agentforce.md) (Salesforce) | enterprise SaaS | declarative (topics/actions, Agent Script) | Salesforce engine only | API sessions (session ID); 120 s call timeout | in-session only; long-term unknown |
| [watsonx Orchestrate](../products/watsonx-orchestrate.md) (IBM) | enterprise SaaS | YAML/JSON/Python agent file or zipped custom agent | native styles; external agents on any framework via A2A | threads; sandboxing unknown | unknown |
| [Databricks Agent Bricks](../products/databricks-agent-bricks.md) (Databricks) | data platform | code project deployed as a Databricks App (legacy: Model Serving endpoint) | any framework | Databricks Sandbox; routing key pins session | Lakebase-backed session and long-term stores |
| [Snowflake Cortex Agents](../products/snowflake-cortex-agents.md) (Snowflake) | data platform | declarative agent object (CREATE AGENT) | none | thread objects | thread context only |
| [OCI Generative AI Agents](../products/oci-generative-ai-agents.md) (Oracle) | hyperscaler, declarative | agent resource + tools + endpoint | none | optional per-endpoint session, idle timeout 1 h - 7 days | in-session |

## Matrix B: operations, interop and cost
| product | identity / auth | tool gateway / MCP | observability | A2A | pricing unit | maturity (date) |
|---|---|---|---|---|---|---|
| Bedrock AgentCore | AgentCore Identity (Cognito/Okta/Entra/Auth0), OBO | Gateway -> MCP tools | OTel traces, CloudWatch, Evaluations | yes | vCPU-h + GB-h ([pricing](https://aws.amazon.com/bedrock/agentcore/pricing/)) | GA Oct 2025; parts preview |
| Bedrock Agents (Classic) | IAM (detail unread) | action groups | step trace | unknown | unknown | maintenance mode; closed to new customers 2026-07-30 |
| Gemini Enterprise Agent Runtime | IAM agent identity, VPC-SC | Agent Gateway, Agent Registry (MCP) | Cloud Trace, OTel | A2A guide; maturity unverified | vCPU-h + GiB-h ([pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)) | GA features 2026-06-18; renamed 2026-04-22 |
| Foundry Agent Service | Entra identity per hosted agent | Toolboxes (one MCP endpoint) | tracing, App Insights, evals | A2A v1.0 GA | prompt: model + tools; hosted: vCPU-h + GiB-h ([pricing](https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/)) | prompt agents GA; some hosted APIs preview |
| Alibaba Cloud AgentRun | RAM roles | model proxy, tools (MCP unknown) | logging, monitoring | unknown | pay-as-you-go Function Compute (UNVERIFIED) | unknown |
| DigitalOcean Managed Agents | scoped secrets, permission policies, Action Gateway connections | Action Gateway: managed MCP endpoint | session logs/events | unknown | per second of active compute; $0.10 per 1,000 tool calls ([pricing](https://docs.digitalocean.com/products/managed-agents/agent-harness-runtime/details/pricing/)) | public preview since 2026-09-21 |
| Claude Managed Agents | API key; vaults for MCP OAuth | built-in tools + MCP | event stream with spans | unknown | tokens + $0.08 per running session-hour ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)) | beta (2026-04 header) |
| OpenAI Agents API | API key; per-agent identity unknown | remote MCP, function tools | traces, OTLP JSON export | unknown | tokens + tools + container rates; no agent fee ([docs](https://developers.openai.com/api/docs/guides/agents-api/overview)) | beta (`agents=v1`); US data residency only |
| Mistral Managed Agents | workspace roles, secrets | MCP servers, Connectors | per-turn traces | unknown | unknown | public preview; v1 API being deprecated |
| LangSmith Deployment | custom auth, access policies | MCP endpoint | LangSmith tracing | A2A endpoint | LSU per vCPU-h / GiB-h since 2026-10-01 ([billing](https://docs.langchain.com/langsmith/billing)) | GA |
| Letta Cloud | API key; SSO/RBAC on Enterprise | MCP | usage dashboard; tracing unknown | unknown | seat + credits; sandbox per running hour ([pricing](https://www.letta.com/pricing)) | live, no beta label |
| CrewAI AMP | RBAC, SSO, workload identity | MCP export | traces, OTel | "A2A on AMP" page (unread) | executions per month ([pricing](https://www.crewai.com/pricing)) | live |
| Agentforce | OAuth client credentials | MCP (unread) | MARKETING only | invocation by other agents; A2A unknown | Flex Credits / per conversation ([pricing](https://www.salesforce.com/agentforce/pricing/)) | live |
| watsonx Orchestrate | connections per tool | MCP toolkits | traces, OTel, Langfuse | inbound A2A | unknown | live (ADK 2.x) |
| Databricks Agent Bricks | service principal, user OBO | Unity Gateway (MCP) | MLflow tracing | unknown | unknown (DBU assumed, page not read) | current docs Nov 2026; GA/preview per feature unread |
| Snowflake Cortex Agents | Snowflake roles | Cortex tools, MCP connectors | traces, evals | unknown | tokens + warehouse time | current; GA date unknown |
| OCI Generative AI Agents | IAM (unread) | SQL, RAG, function/API tools; MCP not mentioned | trace | unknown | unknown | current |

## Patterns
- **Code versus config.** Code runtimes run your container: AgentCore, Agent Runtime, Foundry hosted, LangSmith
  Deployment, CrewAI AMP, Databricks, Mistral and AgentRun pro-code. Config runtimes run the vendor's own loop:
  Claude Managed Agents, OpenAI Agents API, Letta Cloud, Foundry prompt agents, Agentforce, Snowflake, OCI and Bedrock
  Agents. DigitalOcean is a third shape: it runs an existing agent harness (Claude Code, Codex) per session.
- **Pricing units differ by sub-kind.** Hyperscalers bill vCPU-hours and memory GB-hours. Model vendors bill tokens,
  plus either a session-hour (Anthropic) or container time (OpenAI). Framework clouds bill executions (CrewAI), compute
  units (LangSmith) or seats plus credits (Letta). SaaS suites bill credits or conversations (Salesforce).
- **A2A** is documented for AgentCore, Foundry (v1.0 GA), LangSmith Deployment, and watsonx Orchestrate (inbound);
  most other platforms are silent on it.

## Not in the matrix (boundary or unresolved)
See the boundary table on the [L6 layer page](../layers/l6-managed-agent-platform.md):
[OpenAI Responses API](../products/openai-responses-api.md) (L7),
[OpenAI Assistants API](../products/openai-assistants-api.md) (retired),
[OpenAI AgentKit](../products/openai-agentkit.md) (Agent Builder retired),
[Copilot Studio](../products/copilot-studio.md), [Gemini Enterprise](../products/gemini-enterprise.md),
[Cloudflare Agents](../products/cloudflare-agents.md), [Temporal](../products/temporal.md),
[Inngest](../products/inngest.md), [Trigger.dev](../products/trigger-dev.md),
[Restate](../products/restate.md), [Google Jules](../products/google-jules.md),
[GitHub Copilot coding agent](../products/github-copilot-coding-agent.md),
[Relevance AI](../products/relevance-ai.md), [ServiceNow AI Agents](../products/servicenow-ai-agents.md).
