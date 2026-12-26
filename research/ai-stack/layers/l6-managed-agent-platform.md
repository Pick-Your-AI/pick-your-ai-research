---
title: L6 Managed agent platform
layer: L6
---
# L6 Managed agent platform

A managed agent platform is a provider-operated service where an **agent is the resource you deploy and operate**:
you create or deploy an agent (as a code container, a framework object or a declarative config), the provider runs
it, you invoke it by id or endpoint, and the provider supplies agent-specific operations (sessions, memory, agent
identity, tool execution, tracing). It sits between the agent code you write with an
[L3 framework](l3-orchestration-framework.md) and the model APIs it calls on
[L7](l7-model-api-gateway.md).

What is NOT L6:
- A model API that hosts a few tools (web search, code execution) but has no deployable agent resource: L7.
- An application with built-in background or cloud agents that only run the vendor's own agent: L1.
- A generic durable-execution engine, sandbox or browser service that agents can use but that knows nothing about
  agents as resources: L5 (or L13/L14 for raw sandboxes and compute).
- A framework or SDK that deploys to a platform (ADK, Strands, Claude Agent SDK, OpenAI Agents SDK): L3.
- Rented machines or GPU-seconds: L14 (placement rule 7: on L14 you get a machine, on L6 you get an agent resource).

## The L6 test (applied per product, with primary-doc evidence)
| test | question |
|---|---|
| T1 agent-specific execution service | Does the provider operate a service that runs agents (not just inference)? |
| T2 agent lifecycle as service resource | Is there a documented create/deploy, invoke-by-id/endpoint, version/update/delete lifecycle? |
| T3 agent-ops facility beyond inference | Is there at least one of: sessions/memory, agent identity, tool execution, tracing? |

All three met = L6 (`l6_test: met`). Missing evidence = **unresolved**, not failed (`l6_test: unresolved`). A product
that clearly fails one test is placed on its real layer with `l6_test: boundary`.

## Sub-kinds
1. **Hyperscaler agent runtimes**: framework-agnostic runtimes on a cloud (Amazon Bedrock AgentCore, Gemini Enterprise
   Agent Runtime, Microsoft Foundry Agent Service, Alibaba Cloud AgentRun; the declarative OCI Generative AI Agents
   and the legacy Bedrock Agents). You bring code or a container, and the cloud adds identity, memory, gateway and
   observability as separate components. DigitalOcean Managed Agents (public preview, Sept 2026) is a variant that
   runs an existing agent harness, such as Claude Code or Codex, per session.
2. **Model-vendor hosted agents**: the model provider runs its own agent loop for you (Claude Managed Agents, OpenAI
   Agents API, Mistral Managed Agents). OpenAI's earlier Agent Builder (AgentKit) shut down on 2026-11-30.
3. **Framework-vendor clouds**: the company behind an L3 framework hosts deployments of that framework (LangSmith
   Deployment, CrewAI AMP, Letta Cloud). Cloudflare Agents looked like this but failed T2 and is placed on L3.
4. **Enterprise SaaS agent builders**: agents built inside a business suite, mostly declarative (Salesforce
   Agentforce, IBM watsonx Orchestrate). Copilot Studio and Gemini Enterprise are boundary cases on L1.
5. **Data-platform agents**: agents that live next to the customer's data (Databricks Agent Bricks, Snowflake
   Cortex Agents).

## Platform vs the SDK that deploys to it
| L3 SDK / framework (you run it, or deploy it) | L6 platform |
|---|---|
| [Google ADK](../products/google-adk.md) | [Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md) |
| [Strands Agents](../products/strands-agents.md) or any framework | [Bedrock AgentCore](../products/bedrock-agentcore.md) |
| [Microsoft Agent Framework](../products/microsoft-agent-framework.md) | [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) |
| [Claude Agent SDK](../products/claude-agent-sdk.md) (your loop, your host) | [Claude Managed Agents](../products/claude-managed-agents.md) (Anthropic's loop, Anthropic's host) |
| [OpenAI Agents SDK](../products/openai-agents-sdk.md) | [OpenAI Agents API](../products/openai-agents-api.md) |
| [LangGraph](../products/langgraph.md) | [LangSmith Deployment](../products/langgraph-platform.md) |
| [CrewAI](../products/crewai.md) | [CrewAI AMP](../products/crewai-amp.md) |
| [Letta](../products/letta.md) (framework/server) | [Letta Cloud](../products/letta-cloud.md) |

## Renames (2025-2026)
| old name | current name | when | evidence |
|---|---|---|---|
| Vertex AI Agent Engine | Agent Runtime (Gemini Enterprise Agent Platform) | 2026-04-22 | VERIFIED, Google Cloud release notes |
| Google Agentspace | Gemini Enterprise | 2025-10-09 | SECONDARY |
| Azure AI Foundry (Agent Service) | Microsoft Foundry (Foundry Agent Service) | by Nov 2025; day unknown | VERIFIED name, SECONDARY date |
| LangGraph Platform | LangSmith Deployment (runtime: LangSmith Agent Server) | Oct 2025 | SECONDARY |
| CrewAI Enterprise | CrewAI AMP | Oct 2025 | SECONDARY |
| Amazon Bedrock Agents | Bedrock Agents Classic (closed to new customers) | 2026-07-30 | VERIFIED, AWS docs |
| Mistral Agents API v1 | Mistral Managed Agents + Agents SDK | v1 "about to be deprecated" (date unknown) | VERIFIED, Mistral docs |
| OpenAI Assistants API | Responses API + Conversations (sunset) | sunset 2026-08-26 | VERIFIED, OpenAI deprecations |
| OpenAI Agent Builder (AgentKit) | shut down; hosted agents via the Agents API | 2026-11-30 | VERIFIED, OpenAI docs |

## Comparison table
This table has one row per product that passed all three tests. Sources and evidence levels are on each product
page, and the detailed matrix with evidence links is
[Managed agent platforms compared](../compare/managed-agent-platforms.md). The four hyperscaler-style runtimes are
compared in depth on [Hyperscaler agent runtimes compared](../compare/hyperscaler-agent-runtimes.md). Deploy
kinds: code = code or container; fw = framework object; config = declarative configuration. All sources were
accessed 2026-12-08.

| product | vendor | T1 | T2 | T3 | what you deploy | frameworks accepted | session isolation | memory | identity/auth | tool gateway / MCP | observability | A2A | pricing unit | maturity + date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Bedrock AgentCore](../products/bedrock-agentcore.md) | AWS | met | met | met | code (container / direct code); config (Harness) | any | microVM per session, 8 h max | short + long-term service | AgentCore Identity, OBO | Gateway -> MCP | OTel, CloudWatch, Evaluations | yes | vCPU-h + GB-h | GA Oct 2025; parts preview Dec 2026 |
| [Bedrock Agents (Classic)](../products/bedrock-agents.md) | AWS | met | met | met | config | none | unknown | session + cross-session | IAM | action groups | step trace | unknown | unknown | maintenance mode, closed to new customers 2026-07-30 |
| [Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md) | Google | met | met | met | code (container), fw templates | ADK, LangChain, LangGraph, AG2, LlamaIndex, custom | isolated, mechanism unknown | Sessions, Memory Bank | IAM agent identity | Agent Gateway, Registry | Cloud Trace, OTel | guide exists, maturity unverified | vCPU-h + GiB-h | GA features 2026-06-18; renamed 2026-04-22 |
| [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) | Microsoft | met | met | met | config (prompt agent) or code (hosted agent) | Agent Framework, LangGraph, OpenAI/Claude Agent SDKs, custom | per-session compute | session state | Entra agent identity | Toolboxes (MCP endpoint) | tracing, App Insights | v1.0 GA | model+tools; vCPU-h + GiB-h | prompt agents GA; hosted parts preview |
| [Alibaba Cloud AgentRun](../products/alibaba-cloud-agentrun.md) | Alibaba Cloud | met | met | met | config, YAML, code/container | LangChain, AgentScope, CrewAI, ADK, any | session affinity; microVM sandboxes (unverified) | Memory Store (unverified) | RAM roles | model proxy, tools | logging, monitoring | unknown | pay-as-you-go FC (unverified) | unknown |
| [DigitalOcean Managed Agents](../products/digitalocean-managed-agents.md) | DigitalOcean | met | met | met | config (YAML env spec running a harness) or custom image | Claude Code, Codex, OpenCode, LangGraph, CrewAI, OpenHands | microVM per session | session history, workspaces | scoped secrets, permission policies | Action Gateway (MCP) | session logs/events | unknown | per-second active compute; per 1,000 tool calls | public preview since 2026-09-21 |
| [Claude Managed Agents](../products/claude-managed-agents.md) | Anthropic | met | met | met | config | none (Anthropic harness) | sandbox per session | memory stores (beta) | API key, vaults | built-in tools + MCP | event stream | unknown | tokens + session-hour | beta (header 2026-04-01) |
| [OpenAI Agents API](../products/openai-agents-api.md) | OpenAI | met | met | met | config (`agent_id`) | none (Codex harness) | sandbox per session (hosted / self-hosted / none) | durable sessions | API key | remote MCP, function tools | traces, OTLP export | unknown | tokens + tools + container | beta (`agents=v1`) |
| [Mistral Managed Agents](../products/mistral-agents-api.md) | Mistral AI | met | met | met | code (container from Git) | Mistral Agents SDK | container per session, 24 h default | stored sessions | workspace roles, secrets | MCP, Connectors | per-turn traces | unknown | unknown | public preview |
| [LangSmith Deployment](../products/langgraph-platform.md) | LangChain | met | met | met | code (fw project) | LangGraph; others wrapped | unknown | checkpointer + Store | custom auth | MCP endpoint | LangSmith | yes | LSU per vCPU-h / GiB-h | GA; usage pricing since 2026-10-01 |
| [Letta Cloud](../products/letta-cloud.md) | Letta | met | met | met | config (agent via API) | Letta only | isolated sandbox per conversation (vendor doc) | memory blocks, MemFS | API key, SSO (Ent.) | MCP | usage dashboard | unknown | seat + credits | live |
| [CrewAI AMP](../products/crewai-amp.md) | CrewAI | met | met | met | code (Crew/Flow) or Studio | CrewAI | unknown | unknown | RBAC, SSO | MCP export | traces, OTel | page exists, unread | executions / month | live |
| [Agentforce](../products/agentforce.md) | Salesforce | met | met | met | config | Salesforce only | API sessions | in-session | OAuth | MCP (unread) | marketing only | unknown | Flex Credits / conversation | live |
| [watsonx Orchestrate](../products/watsonx-orchestrate.md) | IBM | met | met | met | config (YAML/Python) or zipped code | native + external via A2A | unknown | unknown | connections | MCP toolkits | traces, OTel | inbound | unknown | live |
| [Databricks Agent Bricks](../products/databricks-agent-bricks.md) | Databricks | met | met | met | code (Databricks App) | any | Databricks Sandbox | Lakebase stores | service principal, user OBO | Unity Gateway (MCP) | MLflow tracing | unknown | unknown | docs Nov 2026 |
| [Snowflake Cortex Agents](../products/snowflake-cortex-agents.md) | Snowflake | met | met | met | config (CREATE AGENT) | none | threads | thread context | Snowflake roles | Cortex tools, MCP | traces, evals | unknown | tokens + warehouse time | live; GA date unknown |
| [OCI Generative AI Agents](../products/oci-generative-ai-agents.md) | Oracle | met | met | met | config (agent + endpoint) | none | optional per-endpoint session | in-session | IAM | SQL/RAG/function tools | trace | unknown | unknown | live |

## Provisional members (unresolved, listed but not compared)
These four may be managed agent platforms, but at least one of the three tests could not be confirmed from
primary docs. They keep their primary page on their current layer and are left out of the comparison table above
until the missing evidence is found. Details in the boundary table below.

| product | current layer | missing test |
|---|---|---|
| [Microsoft Copilot Studio](../products/copilot-studio.md) | L1 | T2: no API-level create/invoke/version lifecycle read |
| [Relevance AI](../products/relevance-ai.md) | L1 | T2: no agent CRUD API reference found |
| [ServiceNow AI Agents](../products/servicenow-ai-agents.md) | L1 | no primary doc readable (stub page) |
| [Trigger.dev](../products/trigger-dev.md) | L5 | T1/T2: agents are tasks on a general task runner |

## Boundary cases
| product | looked like L6 because | placed on | why |
|---|---|---|---|
| [OpenAI Responses API](../products/openai-responses-api.md) | hosted tools (web/file search, code interpreter, computer use, remote MCP), stored conversations, background mode | L7 (`boundary`) | no agent resource: model, instructions and tools are sent with each request (T1, T2 not met) |
| [OpenAI Assistants API](../products/openai-assistants-api.md) | assistants, threads, runs as stored resources | L7 (`unresolved`, retired) | sunset 2026-08-26; docs gone, so T1-T3 cannot be re-checked |
| [OpenAI AgentKit](../products/openai-agentkit.md) | Agent Builder workflows were hosted | L1 (`boundary`) | Agent Builder shut down 2026-11-30; ChatKit (a UI kit) remains; the hosted role moved to the OpenAI Agents API |
| [Copilot Studio](../products/copilot-studio.md) | agents run on Microsoft "harnesses", Entra Agent ID, publish to channels | L1 (`unresolved`) | no API-level create/invoke-by-id/version lifecycle was read (T2 unresolved) |
| [Gemini Enterprise](../products/gemini-enterprise.md) (ex Agentspace) | agent gallery, registers ADK/A2A agents | L1 (`boundary`) | an employee app; customer agents are hosted elsewhere (Agent Runtime, Cloud Run) and only registered |
| [Cloudflare Agents](../products/cloudflare-agents.md) | each agent is a stateful Durable Object with scheduling, MCP, sessions | L3 (`boundary`) | SDK on generic Workers/Durable Objects; no agent-resource API (T2 not met) |
| [Temporal](../products/temporal.md) | durable execution used for agents; OpenAI Agents SDK / ADK integrations | L5 (`boundary`) | resources are generic Workflows, not agents (T1, T2 not met) |
| [Inngest](../products/inngest.md) | durable functions, AgentKit by Inngest | L5 (`boundary`) | generic durable-function service |
| [Trigger.dev](../products/trigger-dev.md) | "durable AI agents", chat.agent sessions | L5 (`unresolved`) | agents are tasks on a general task runner; closest of the durable runtimes to L6 |
| [Restate](../products/restate.md) | durable execution with agent SDK integrations | L5 (`boundary`) | generic durable-execution server |
| [Google Jules](../products/google-jules.md) | runs coding agents in Google cloud VMs | L1 (`boundary`) | the vendor's own agent; customers cannot deploy their own |
| [GitHub Copilot coding agent](../products/github-copilot-coding-agent.md) | cloud-run agent sessions on GitHub Actions | L1 (`boundary`) | the vendor's own agent |
| [Relevance AI](../products/relevance-ai.md) | agent builder SaaS with an SDK | L1 (`unresolved`) | no agent CRUD API reference found (T2 unresolved) |
| [ServiceNow AI Agents](../products/servicenow-ai-agents.md) | AI Agent Studio / Orchestrator | L1 (`unresolved`, stub) | no primary doc readable (JS-only docs, 403) |

## Depends on below / serves above
- Below: model APIs ([L7](l7-model-api-gateway.md)), tools and supporting services such as sandboxes,
  browsers, vector stores and tracing backends ([L5](l5-tools-services.md)), protocols MCP and A2A
  ([L4](l4-protocols.md)), and containers/microVMs ([L13](l13-driver-os-container.md)).
- Above: agent code and definitions ([L3](l3-orchestration-framework.md),
  [L2](l2-agent-definition.md)) are deployed onto it; applications
  ([L1](l1-application.md)) call the deployed agents.

## Open questions
- Where enterprise SaaS builders end and L1 applications begin, when the customer can only configure, not deploy.
