---
title: Agent SDKs compared (L3)
layer: L3
---
# Agent SDKs compared (L3 Orchestration SDK / framework)

All products here are on [L3](../layers/l3-orchestration-framework.md): libraries you import and run in your own
process. Hosted runtimes they deploy to are L6 and appear only in the "managed deployment target" column. Every cell
comes from the linked product page, where each claim has its source URL, access date (2026-12-08) and evidence
level. "unknown" means the sources read did not settle it; it does not mean "not supported".

Products: the five vendor agent SDKs, plus the independent frameworks people most often weigh against them.

## Table 1: basics
| product | vendor | languages | license | model-agnostic? (L7 providers) | MCP | A2A | state / persistence | multi-agent pattern | managed deployment target (L6) | maturity (latest stable, date) |
|---|---|---|---|---|---|---|---|---|---|---|
| [OpenAI Agents SDK](../products/openai-agents-sdk.md) | OpenAI | Python, JS/TS (separate repos) | MIT | yes: OpenAI Responses + Chat Completions, "100+ other LLMs" via adapters (e.g. LiteLLM) | yes (tool type) | unknown | Sessions (opt. Redis); resumable human-in-the-loop run state | handoffs, agents-as-tools | none vendor-specific; listed as a source framework by [Bedrock AgentCore](../products/bedrock-agentcore.md) and [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) | GA-in-use but 0.x: Python 0.26.2 (2026-12-01), JS 0.23.1 |
| [Claude Agent SDK](../products/claude-agent-sdk.md) | Anthropic | Python, TS (other languages via CLI subprocess) | proprietary (Anthropic Commercial Terms; Python repo file says MIT) | no: Claude models only, via Anthropic API, Bedrock, Google Cloud or Microsoft Foundry | yes (incl. in-process SDK MCP servers) | unknown | Sessions (resume, fork), file checkpointing | subagents | listed as hostable by [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md); [Claude Managed Agents](../products/claude-managed-agents.md) is Anthropic's separate hosted harness, not a deploy target for SDK code | 0.x: Python 0.2.190 (2026-12-04), TS 0.3.337 |
| [Google ADK](../products/google-adk.md) | Google | Python, Java, Kotlin, Go, TS (separate repos) | Apache-2.0 | "model-agnostic", optimised for Gemini; non-Google provider list unknown | yes | yes in TS (`a2a` module); Python unknown | session services incl. database sessions; workflow state | graph `Workflow` runtime, hierarchical agents, Task API delegation | [Gemini Enterprise Agent Runtime](../products/gemini-enterprise-agent-runtime.md), Cloud Run | GA: Python 2.16.0 (2026-12-03), Go 2.9.0 (2026-12-01) |
| [Strands Agents](../products/strands-agents.md) | AWS | Python, TS (Rust preview) | Apache-2.0 | yes: Bedrock, Anthropic, OpenAI, Gemini "plus many more" | yes | yes in TS; Python unknown | sessions; S3 session storage, memory stores (TS) | swarm, graph, subagents | [Bedrock AgentCore](../products/bedrock-agentcore.md) | GA: Python 1.69.0 (2026-12-03), TS 1.28.0 |
| [Microsoft Agent Framework](../products/microsoft-agent-framework.md) | Microsoft | .NET, Python (Go preview) | MIT | yes: Foundry, Azure OpenAI, OpenAI, Anthropic, Ollama | yes | yes (hosting samples) | agent sessions, context providers, workflow checkpointing + time-travel | graph workflows: sequential, concurrent, handoff, group chat | [Foundry Agent Service](../products/azure-ai-foundry-agent-service.md) (hosted agents) | GA 1.0 2026-04-03 (SECONDARY); Python 1.27.0 (2026-12-08) |
| [LangGraph](../products/langgraph.md) | LangChain Inc. | Python, JS/TS | MIT | yes, via LangChain chat-model integrations | via LangChain `MCPAdapter` | only on Agent Server (L6), not the library | checkpointers (in-memory, SQLite, Postgres), long-term store, durable execution | graphs, subgraphs; subagents and handoffs | [LangGraph Platform / LangSmith Deployment](../products/langgraph-platform.md); also AgentCore, Gemini Agent Runtime, Foundry | GA: 1.2.25 (2026-12-01); 1.0 on 2025-10-17 |
| [CrewAI](../products/crewai.md) | crewAI, Inc. | Python | MIT | yes: provider-native SDKs (OpenAI, Anthropic, Google named) | client | client and server | Flow state with IDs; durability unknown | role-based Crews + event-driven Flows | [CrewAI AMP](../products/crewai-amp.md); also AgentCore | GA: 1.15.50 (2026-12-04) |
| [Pydantic AI](../products/pydantic-ai.md) | Pydantic | Python | MIT | yes: OpenAI, Anthropic, Gemini, Bedrock, Vertex, Azure OpenAI, local | client | unknown | your DB, Harness persistence, durable execution via [Temporal](../products/temporal.md), DBOS, Prefect and others | code-level delegation | none vendor-specific (durable engines instead) | GA: 2.79.0 (2026-12-04); 1.0 on 2025-09-05 |
| [Mastra](../products/mastra.md) | Kepler Software (Mastra) | TypeScript | Apache-2.0 core, `ee/` dirs separate licence | yes: "40+ providers" via model routing | author MCP servers; client in docs | listed in docs (page not read) | storage-backed workflow state, suspend/resume, 4 memory types | agents + graph workflows | Mastra Cloud (vendor cloud, no wiki page) | GA: @mastra/core 1.87.0 (2026-12-03) |
| [Agno](../products/agno.md) | Agno | Python | Apache-2.0 | unknown (provider list not read) | client + AgentOS as MCP server | client + server (AgentOS) | DB-backed sessions and memory (Postgres), durable queue | teams (delegation), workflows | none: AgentOS is a self-hosted FastAPI runtime (still L3) | GA: 3.3.1 (2026-12-07) |

## Table 2: what the loop gives you out of the box
| product | built-in tools | sandbox / code execution | context compaction | guardrails / approvals | tracing |
|---|---|---|---|---|---|
| OpenAI Agents SDK | function tools, MCP, OpenAI hosted tools (via Responses API) | `SandboxAgent` with Unix-local, Docker or hosted sandbox clients | unknown (not in docs read) | input/output guardrails, incl. after handoff | built-in, to OpenAI Traces; custom processors |
| Claude Agent SDK | the Claude Code set: read/write/edit files, run commands, web search | runs commands on the host under a permission system (`permission_mode`, `can_use_tool`); no separate sandbox product in the SDK | automatic, with `PreCompact` hook | permissions + hooks | OpenTelemetry (OTLP) traces, metrics, logs |
| Google ADK | "pre-built tools", OpenAPI, MCP | unknown in pages read | unknown | tool confirmation flow (HITL) | OpenTelemetry (TS deps); `adk web` dev UI, `adk eval` |
| Strands Agents | vended tools; harness layer adds a pre-assembled agent | unknown | context manager / offloader (TS) | guardrails, steering handlers, hooks | traces every decision by default; OTLP |
| Microsoft Agent Framework | MCP, hosted MCP tools | unknown | "Harness Agent" with planning, compaction, memory | middleware; human-in-the-loop in workflows | built-in OpenTelemetry; DevUI |
| LangGraph | none (low-level); prebuilt middleware lives in LangChain: shell tool, file search, summarization, PII, human-in-the-loop | via LangChain shell-tool middleware | via LangChain `SummarizationMiddleware` | `interrupt()` human-in-the-loop | LangSmith (separate L5 product) |
| CrewAI | tools + MCP | unknown | unknown | unknown | OpenTelemetry deps; AMP hosted tracing |
| Pydantic AI | MCP, provider-native tools | via durable/sandbox integrations (not checked) | provider-native (OpenAI, Anthropic) or trim/summarize | input, output, tool-call guardrails; PII/secret detectors; approvals | Logfire or any OpenTelemetry backend |
| Mastra | tools, MCP | unknown | memory types (observational memory etc.), compaction unknown | suspend/resume HITL | hierarchical spans |
| Agno | tools, MCP | unknown | unknown | human approval | OpenTelemetry, stored in DB or exported |

Sources for Table 2 beyond the product pages (read by the area lead 2026-12-08, VERIFIED):
https://raw.githubusercontent.com/openai/openai-agents-python/main/README.md (sandbox agents, guardrails, tracing);
https://code.claude.com/docs/en/agent-sdk/agent-loop.md (compaction); https://code.claude.com/docs/en/agent-sdk/observability.md (OTel);
https://raw.githubusercontent.com/google/adk-python/main/README.md (tool confirmation);
https://docs.langchain.com/oss/python/langchain/middleware/built-in.md (summarization, PII, shell, file search, HITL middleware).

## How to read this
- **Vendor SDK vs independent framework.** The vendor SDKs are tuned to their own model API and hosted tools. Claude Agent
  SDK is the only one limited to one model family; the others accept other providers through adapters, but hosted-tool
  features (OpenAI hosted tools, Gemini grounding) only work on the vendor's own API.
- **Harness vs toolkit.** Claude Agent SDK ships a complete harness (file and shell tools, permissions, compaction): you
  get a working coding/research agent with little code. LangGraph, Pydantic AI and the OpenAI SDK give you primitives;
  you choose the tools. In 2026 several toolkits added a harness on top (Strands harness, MAF Harness Agent, Pydantic AI
  Harness, LangChain Deep Agents).
- **Successions.** Microsoft Agent Framework replaces [Semantic Kernel](../products/semantic-kernel.md) (still
  released, README says superseded) and [AutoGen](../products/autogen.md) (archived, no fixes).
- **Deployment is a separate decision.** Most L6 platforms accept several frameworks (AgentCore lists Strands, LangGraph,
  CrewAI, ADK, OpenAI Agents SDK; Foundry Agent Service lists MAF, LangGraph, OpenAI Agents SDK, Claude Agent SDK).
- **Version churn.** Every product here releases weekly to monthly; several are still 0.x (OpenAI, Claude). Pin versions.

## Not in this table
Other L3 sub-kinds have their own comparisons: [low-code agent builders](low-code-agent-builders.md),
[voice agent frameworks](voice-agent-frameworks.md). RAG-first libraries
([LlamaIndex](../products/llamaindex.md), [Haystack](../products/haystack.md)), prompt programming
([DSPy](../products/dspy.md)) and small toolkits ([smolagents](../products/smolagents.md),
[Vercel AI SDK](../products/vercel-ai-sdk.md)) are in the layer table on
[L3](../layers/l3-orchestration-framework.md).
