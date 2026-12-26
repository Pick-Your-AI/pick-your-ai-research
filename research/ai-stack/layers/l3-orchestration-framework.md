---
title: L3 Orchestration SDK / framework
layer: L3
---
# L3 Orchestration SDK / framework

The code a developer imports (or self-hosts as a server) to build the **agent loop**: call a model, parse tool calls,
dispatch tools, keep state between turns, hand off between agents, and run multi-agent graphs. You own the process
that runs this code; the framework is a library or a self-hostable runtime, not a service someone runs for you.

## What belongs here
- Agent SDKs published by model vendors (OpenAI Agents SDK, Claude Agent SDK, Google ADK, Strands Agents, Microsoft
  Agent Framework).
- Independent open-source agent and workflow frameworks (LangGraph, CrewAI, Pydantic AI, Mastra, Agno, ...).
- Self-hostable visual builders whose output is an agent/workflow you run yourself (n8n, Dify, Langflow).
- Self-hostable stateful agent servers (Letta, Llama Stack): you run the server; it holds agent state.

## What does NOT belong here (boundary tests)
| If the thing is... | it is on | example |
|---|---|---|
| a hosted service that deploys, runs and operates your agent (sessions, identity, runtime) | [L6 Managed agent platform](l6-managed-agent-platform.md) | LangGraph Platform / LangSmith Deployment, Bedrock AgentCore, Claude Managed Agents, CrewAI AMP, Letta Cloud |
| a wire format or schema that several independent products implement | [L4 Protocols](l4-protocols.md) | MCP, A2A, AG-UI |
| a tool or service the loop calls (search, sandbox, vector DB, tracing backend) | [L5 Tools and services](l5-tools-services.md) | E2B, LangSmith, Pinecone |
| the model API the loop sends tokens to, or a plain API client SDK | [L7 Model API / gateway](l7-model-api-gateway.md) | Anthropic API (and its client SDKs), OpenAI Responses API, LiteLLM |
| a finished product an end user operates | [L1 Application](l1-application.md) | Claude Code, ChatGPT |
| a prompt/skill/rules file the loop reads | [L2 Agent definition](l2-agent-definition.md) | AGENTS.md, Agent Skills |

Short tests:
1. **Do you `pip install` / `npm install` it, or run its container yourself?** Then L3. If you only get an endpoint and
   a console, it is L6 (agent runtime) or L7 (model API).
2. **Does it own the loop?** A plain client SDK (`anthropic`, `openai`) sends one request; it is L7. A framework decides
   when to call the model again, runs tools, and stores state.
3. **Same name, two layers:** the open-source framework is L3 and the company's cloud is on its own page (usually L6).
   The L3 page lists the cloud under "Deploys to".

## Sub-kinds
| sub-kind | what it gives you | products |
|---|---|---|
| Vendor agent SDKs | the vendor's own loop, tuned for its models and hosted tools, usually model-agnostic via adapters | [OpenAI Agents SDK](../products/openai-agents-sdk.md), [Claude Agent SDK](../products/claude-agent-sdk.md), [Google ADK](../products/google-adk.md), [Strands Agents](../products/strands-agents.md), [Microsoft Agent Framework](../products/microsoft-agent-framework.md) |
| Earlier Microsoft frameworks | predecessors of Microsoft Agent Framework | [Semantic Kernel](../products/semantic-kernel.md), [AutoGen](../products/autogen.md) |
| Graph / workflow frameworks | explicit state machines, checkpoints, human-in-the-loop | [LangGraph](../products/langgraph.md), [LlamaIndex](../products/llamaindex.md) (Workflows) |
| General LLM-app frameworks | integrations, chains, prebuilt agents | [LangChain](../products/langchain.md) |
| Role / crew frameworks | agents with roles collaborating on tasks | [CrewAI](../products/crewai.md), [AutoGen](../products/autogen.md), [Agno](../products/agno.md) |
| Typed / app toolkits | typed agents, UI streaming, web-app integration | [Pydantic AI](../products/pydantic-ai.md), [Mastra](../products/mastra.md), [Vercel AI SDK](../products/vercel-ai-sdk.md), [smolagents](../products/smolagents.md), [Genkit](../products/genkit.md) |
| Prompt programming | declarative modules, prompt/weight optimisers | [DSPy](../products/dspy.md) |
| RAG pipelines | ingestion, retrieval, pipelines with agent components | [Haystack](../products/haystack.md), [LlamaIndex](../products/llamaindex.md) |
| Voice / realtime | audio transport, STT-LLM-TTS pipelines, turn detection | [LiveKit Agents](../products/livekit-agents.md), [Pipecat](../products/pipecat.md) |
| Low-code builders | visual canvas, self-hostable | [n8n](../products/n8n.md), [Dify](../products/dify.md), [Langflow](../products/langflow.md) |
| Stateful agent servers | a server process that keeps agents and memory | [Letta](../products/letta.md), [Llama Stack (now OGX)](../products/llama-stack.md), Agno's AgentOS |

## Comparison table
One row per product page. Every cell is taken from the product page, where each claim carries its source URL, access
date (2026-12-08) and evidence level. "unknown" = not settled by the sources read (not "unsupported").
Deeper comparisons: [agent SDKs](../compare/agent-sdks.md), [low-code
builders](../compare/low-code-agent-builders.md), [voice frameworks](../compare/voice-agent-frameworks.md).

| product | vendor | languages | license | model-agnostic? | MCP | A2A | state / persistence | multi-agent pattern | managed deployment target (L6) | maturity (latest stable, date) |
|---|---|---|---|---|---|---|---|---|---|---|
| [OpenAI Agents SDK](../products/openai-agents-sdk.md) | OpenAI | Python, JS/TS | MIT | yes (Responses, Chat Completions, others via adapters) | yes | unknown | sessions, resumable run state | handoffs, agents-as-tools | none own; accepted by AgentCore, Foundry Agent Service | GA (0.x): Py 0.26.2, 2026-12-01 |
| [Claude Agent SDK](../products/claude-agent-sdk.md) | Anthropic | Python, TS | proprietary (Commercial Terms) | no: Claude only (Anthropic API, Bedrock, Google Cloud, Foundry) | yes | unknown | sessions (resume/fork), compaction | subagents | Foundry Agent Service lists it | GA (0.x): Py 0.2.190, 2026-12-04 |
| [Google ADK](../products/google-adk.md) | Google | Python, Java, Kotlin, Go, TS | Apache-2.0 | yes (Gemini-optimised) | yes | TS yes; Py unknown | session services, DB sessions | graph Workflow, hierarchy, Task API | [Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md) | GA: Py 2.16.0, 2026-12-03 |
| [Strands Agents](../products/strands-agents.md) | AWS | Python, TS (Rust preview) | Apache-2.0 | yes | yes | TS yes; Py unknown | sessions, S3/memory stores | swarm, graph, subagents | [Bedrock AgentCore](../products/bedrock-agentcore.md) | GA: Py 1.69.0, 2026-12-03 |
| [Microsoft Agent Framework](../products/microsoft-agent-framework.md) | Microsoft | .NET, Python (Go preview) | MIT | yes | yes | yes | sessions, workflow checkpoints | graph workflows, handoff, group chat | [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) | GA 1.0 2026-04-03; Py 1.27.0, 2026-12-08 |
| [Semantic Kernel](../products/semantic-kernel.md) | Microsoft | Python, .NET, Java | MIT | yes | yes (plugins) | unknown | memory, vector stores, Process Framework | collaborating agents | unknown | GA, superseded by MAF: Py 1.48.0, 2026-12-08 |
| [AutoGen](../products/autogen.md) | Microsoft | Python | MIT | yes (via autogen-ext) | unknown | unknown | unknown | teams (AgentChat) | none | deprecated (archived): agentchat 0.7.5, 2025-09-30 |
| [LangGraph](../products/langgraph.md) | LangChain Inc. | Python, JS/TS | MIT | yes (LangChain integrations) | via LangChain | Agent Server only | checkpointers, stores, durable execution | graphs, subagents, handoffs | [LangGraph Platform](../products/langgraph-platform.md) | GA: 1.2.25, 2026-12-01 |
| [LangChain](../products/langchain.md) | LangChain Inc. | Python, JS/TS | MIT | yes | yes (`MCPAdapter`) | Agent Server only | AgentState; checkpoints via LangGraph | subagents, handoffs | [LangGraph Platform](../products/langgraph-platform.md) | GA: 1.5.2, 2026-11-18 |
| [LlamaIndex](../products/llamaindex.md) | LlamaIndex (run-llama) | Python (TS port) | MIT | yes (300+ integrations) | yes | unknown | workflow state, HITL | AgentWorkflow | company cloud (LlamaCloud), no wiki page | GA (0.x): 0.14.26, 2026-11-13 |
| [Haystack](../products/haystack.md) | deepset | Python | Apache-2.0 | yes | client + server (Hayhooks) | unknown | unknown | Agent component in pipelines | deepset AI Platform (no wiki page) | GA: 3.5.0, 2026-11-10 |
| [DSPy](../products/dspy.md) | Stanford NLP | Python | MIT | yes | optional extra | unknown | none built in | none built in | none | GA: 3.5.0, 2026-11-10 |
| [Llama Stack (now OGX)](../products/llama-stack.md) | ogx-ai (ex Meta) | Python server; Py/TS clients | MIT | yes (pluggable providers) | yes (in Responses API) | unknown | vector stores, files | unknown | none (self-hosted server) | GA: ogx 2.0.0, 2026-11-26 |
| [CrewAI](../products/crewai.md) | crewAI, Inc. | Python | MIT | yes | client | client + server | Flow state | Crews (roles), Flows | [CrewAI AMP](../products/crewai-amp.md) | GA: 1.15.50, 2026-12-04 |
| [Agno](../products/agno.md) | Agno | Python | Apache-2.0 | unknown | client + server | client + server | DB sessions, memory | teams, workflows | none (AgentOS self-hosted) | GA: 3.3.1, 2026-12-07 |
| [Pydantic AI](../products/pydantic-ai.md) | Pydantic | Python | MIT | yes | client | unknown | durable execution via Temporal, DBOS etc. | code-level delegation | none own | GA: 2.79.0, 2026-12-04 |
| [Mastra](../products/mastra.md) | Kepler Software (Mastra) | TypeScript | Apache-2.0 + `ee/` licence | yes (40+ providers) | yes | listed in docs | storage, suspend/resume, memory | agents + workflows | Mastra Cloud (no wiki page) | GA: core 1.87.0, 2026-12-03 |
| [Vercel AI SDK](../products/vercel-ai-sdk.md) | Vercel | TypeScript | Apache-2.0 | yes (provider packages) | client | unknown | app's job; durability add-ons | composed in code | none own | GA: ai 7.1.2, 2026-12-08 |
| [smolagents](../products/smolagents.md) | Hugging Face | Python | Apache-2.0 | yes (HF, transformers, LiteLLM, Ollama) | client | unknown | unknown | unknown | none | GA: 1.26.0, 2026-05-29 (no release since) |
| [Letta](../products/letta.md) | Letta | TS/Node (letta-code) | Apache-2.0 | yes | client | unknown | memory blocks, MemFS | unknown | [Letta Cloud](../products/letta-cloud.md) | GA: letta-code 0.34.98, 2026-12-08 (V1 Python server retired) |
| [LiveKit Agents](../products/livekit-agents.md) | LiveKit | Python, Node | Apache-2.0 (+ model licence) | yes (STT/LLM/TTS plugins) | yes | unknown | per session | handoff | LiveKit Cloud (no wiki page) | GA: 1.9.1, 2026-12-02 |
| [Pipecat](../products/pipecat.md) | Daily | Python | BSD-2-Clause | yes | client | unknown | Pipecat Flows | handoff, fan-out | Pipecat Cloud (no wiki page) | GA: 1.18.0, 2026-12-05 |
| [n8n](../products/n8n.md) | n8n | visual + JS/Python | source-available (Sustainable Use) | yes | client + server | unknown | workflow state | agent-as-tool | n8n Cloud (same software) | GA: 3.5.4, 2026-12-07 |
| [Dify](../products/dify.md) | LangGenius | visual | source-available (modified Apache-2.0) | yes | client | unknown | RAG pipeline | agents in workflows | Dify Cloud (same software) | GA: 1.20.0, 2026-11-18 |
| [Langflow](../products/langflow.md) | IBM (DataStax) | visual + Python | MIT | yes (MARKETING) | server | unknown | unknown | unknown | hosted Langflow (same software) | GA: 1.13.5 (PyPI) |
| [Flowise](../products/flowise.md) | Workday | visual (Node.js) | Apache-2.0 | unknown | client | unknown | unknown | Agentflow | Flowise Cloud (same software) | GA: 3.1.4, 2026-07-29 |
| [Genkit](../products/genkit.md) | Google (Firebase) | JS/TS, Go (Python beta, Dart preview) | Apache-2.0 | yes (plugins) | unknown | unknown | unknown | unknown | Firebase / Cloud Run (not L6) | GA: npm 1.45.0 |

## Depends on (below)
- [L7 Model API / gateway](l7-model-api-gateway.md): every framework calls a model API (or a local
  OpenAI-compatible server on [L8](l8-inference-server.md)).
- [L4 Protocols](l4-protocols.md): MCP for tools, A2A for agent-to-agent, AG-UI for agent-to-frontend.
- [L5 Tools and services](l5-tools-services.md): sandboxes, search, vector stores, memory, tracing.

## Serves (above)
- [L2 Agent definition](l2-agent-definition.md): the framework loads prompts, skills, rules files.
- [L1 Application](l1-application.md): apps are built on a framework (Claude Code runs on the same loop
  as the Claude Agent SDK).
- [L6](l6-managed-agent-platform.md) runs L3 code as a service: you write with ADK / Strands / LangGraph
  and deploy to Gemini Enterprise Agent Runtime / Bedrock AgentCore / LangGraph Platform.

## Status changes worth knowing (December 2026, sources on the product pages)
- Microsoft: [Agent Framework](../products/microsoft-agent-framework.md) 1.0 (GA, 2026-04-03, SECONDARY) is the
  successor; [Semantic Kernel](../products/semantic-kernel.md) still ships but its README says it "is now Microsoft
  Agent Framework"; [AutoGen](../products/autogen.md) is archived (no bug or security fixes).
- Claude Code SDK was renamed [Claude Agent SDK](../products/claude-agent-sdk.md) (date unknown).
- Llama Stack was renamed OGX (`ogx-ai/ogx`, v2.0.0 on 2026-11-26); slug `llama-stack` kept.
- Letta's V1 Python REST server is retired; current code is `letta-code` (harness + App Server).
- Strands Agents moved into a `harness-sdk` monorepo and added a "harness" layer above the SDK.
- Phidata became [Agno](../products/agno.md) (v1.0.0, 2025-01-30). Langflow's owner DataStax was acquired by IBM
  (2025); Flowise by Workday (announced 2025-08-14).

## Open questions
- Low-code builders: n8n and Dify carry `also_layers: [L1]` (they ship a finished console / published apps); Langflow
  and Flowise were left L3-only. The line is thin and may be revisited.
- Stateful agent servers (Letta App Server, OGX, Agno AgentOS) expose an API like an L6 platform but you run them
  yourself; they stay on L3. The vendor-run versions (Letta Cloud) are L6.
- OGX (Llama Stack) also carries `also_layers: [L7]` for its OpenAI/Anthropic-compatible inference front-end.
- Letta carries `also_layers: [L1]` because Letta Code ships a terminal/desktop agent app.
