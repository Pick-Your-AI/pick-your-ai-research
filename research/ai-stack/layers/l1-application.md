---
title: L1 Application / product
layer: L1
---
# L1 Application / product

An L1 application is **the finished product a person uses**: it owns one or more surfaces
([L0](l0-end-user-surface.md)), keeps the conversation, runs (or delegates) the agent loop, decides
which tools and models are available, and handles accounts, permissions and storage. ChatGPT, the Claude apps,
Cursor, Claude Code, Open WebUI and LM Studio are L1.

## What belongs here / what does not
- Belongs: chat apps (hosted or self-hosted), coding agents and AI IDEs, desktop apps for local models, personal
  agent apps, OS-level assistants.
- Does not belong:
  - the code library you build an agent with ([L3 framework](l3-orchestration-framework.md), e.g.
    Claude Agent SDK, OpenAI Agents SDK), even when the same vendor ships the app;
  - a managed service that hosts *your* agent ([L6](l6-managed-agent-platform.md));
  - the model API ([L7](l7-model-api-gateway.md)) and the model family
    ([L9](l9-model-artifact.md)). "Claude", "Gemini", "Codex" and "Copilot" each name things on
    several layers; product pages say which one they mean.
- Boundary tests:
  1. Can an end user use it without writing code? Yes -> L1 candidate. If you must write code to get anything, it
     is L3 or lower.
  2. Does it ship its own surface? An app without a surface of its own is probably a framework or a platform.
  3. If it also loads weights and runs the forward pass itself (LM Studio, Jan), it is L1 with `also_layers: [L8]`.
     If it needs an external engine (Open WebUI needs Ollama or any OpenAI-compatible endpoint), it is L1 only.
  4. A cloud coding agent you assign tasks to (Devin, the cloud mode of Codex) is still L1: the vendor runs the
     whole product for you. It becomes L6 only when the vendor hosts an agent *you* define and deploy.

## Sub-kinds
| sub-kind | typical surfaces | examples |
|---|---|---|
| Hosted chat assistant | web, desktop, mobile, voice | Claude apps, ChatGPT, Gemini app, Perplexity |
| Workplace assistant | inside office apps, Teams/Slack | Microsoft 365 Copilot |
| OS-level assistant | system-wide, on-device + cloud | Apple Intelligence |
| Terminal coding agent | CLI/TUI, often also IDE panes | Claude Code, OpenAI Codex, Gemini CLI, Aider, opencode |
| AI IDE / IDE extension | editor fork or plugin | Grok Build (formerly Cursor), Devin Desktop (formerly Windsurf), GitHub Copilot, Cline |
| Cloud coding agent | web, Slack, issue tracker | Devin, Codex cloud |
| Self-hosted chat UI | web chat on your server | Open WebUI, LibreChat, AnythingLLM |
| Local model desktop app | desktop app + embedded engine | LM Studio, Jan, AnythingLLM Desktop |
| Personal agent gateway | messaging bots, CLI, self-hosted | Hermes Agent, OpenClaw |
| General local agent | desktop + CLI | goose |

## Comparison table
Columns fixed in the research plan. Models: "fixed" = only the vendor's own models; "any API" = bring an API key or
endpoint from several vendors ([L7](l7-model-api-gateway.md)); "local" = can use a local inference
server ([L8](l8-inference-server.md)). Every cell is sourced on the product page.

| product | vendor | surface kinds | operated_by | models it can use | agent loop built in? | extensibility | license |
|---|---|---|---|---|---|---|---|
| [Claude apps](../products/claude-apps.md) | Anthropic | web, desktop, mobile, browser extension | provider-managed | fixed (Anthropic) | yes | connectors, desktop extensions, skills | proprietary |
| [ChatGPT](../products/chatgpt.md) | OpenAI | web, desktop, mobile, voice | provider-managed | fixed (OpenAI) | yes (Work) | plugins (skills, apps, MCP connectors) | proprietary |
| [Gemini app](../products/gemini-app.md) | Google | web, mobile, desktop, Chrome, voice, messaging, Android assistant | provider-managed | fixed (Google) | yes (Tasks, Gemini Agent) | Connected Apps, MCP, skills | proprietary |
| [Microsoft 365 Copilot](../products/microsoft-365-copilot.md) | Microsoft | Office app panes, Teams, web, desktop, mobile, Edge | provider-managed | multi-vendor, Microsoft-chosen (incl. Anthropic) | yes | declarative agents, Copilot Studio agents, plugins | proprietary |
| [Perplexity](../products/perplexity.md) | Perplexity | web, desktop, mobile, Comet browser, voice | provider-managed | multi-vendor picker | yes (Computer) | connectors, remote MCP, plugins | proprietary |
| [Apple Intelligence](../products/apple-intelligence.md) | Apple | OS-level assistant (Siri AI), voice, CarPlay, camera | hybrid (on-device + Private Cloud Compute) | mostly Apple's own; ChatGPT extension | yes (Siri app actions) | App Intents; MCP not mentioned | proprietary |
| [Grok app](../products/grok.md) | xAI | web; Grok Bot on desktop, mobile, Slack, X | provider-managed | fixed (xAI) | yes (Grok Bot) | connectors, MCP via custom tooling | proprietary |
| [Le Chat (now Mistral Vibe)](../products/le-chat.md) | Mistral AI | web, mobile, macOS, CLI, VS Code, Slack | provider-managed | Mistral (others unknown) | yes (Vibe Work, Vibe Code) | connectors, MCP (MARKETING), skills | proprietary |
| [Claude Code](../products/claude-code.md) | Anthropic | CLI, IDE pane, desktop, web/mobile, Slack | hybrid | fixed (Claude), via several clouds or a gateway | yes | MCP, skills, plugins, hooks, subagents | proprietary |
| [OpenAI Codex](../products/openai-codex.md) | OpenAI | CLI, IDE extension, desktop, web, mobile, Slack | hybrid | OpenAI; custom Responses-API providers; local (`--oss`) | yes | MCP, skills, plugins, hooks, subagents | CLI Apache-2.0; services proprietary |
| [Gemini CLI](../products/gemini-cli.md) | Google | CLI (ACP mode for editors) | local | fixed (Gemini) | yes | MCP, extensions, custom commands | Apache-2.0 |
| [Aider](../products/aider.md) | Aider-AI | CLI, editor watch mode | local | any API; local | yes (pair-programming loop) | conventions files; MCP not found | Apache-2.0 |
| [opencode](../products/opencode.md) | Anomaly | CLI/TUI, desktop (beta), editors via ACP | local | any API; local (Ollama) | yes | MCP, ACP, agents | MIT |
| [Cline](../products/cline.md) | Cline Bot Inc. | IDE pane, CLI, desktop, chat connectors | local | any API; local | yes | MCP, rules, skills, SDK plugins | Apache-2.0 (JetBrains plugin closed) |
| [Devin](../products/devin.md) | Cognition | web, Slack, Teams, tickets, API, CLI, desktop | hybrid | CLI: multi-vendor; cloud: unknown | yes | MCP, skills, plugins, hooks (CLI) | proprietary |
| [Grok Build (formerly Cursor)](../products/cursor.md) | Anysphere (SpaceX) | IDE, agents window, terminal TUI, web, Slack/GitHub/Linear | provider-managed | own (Composer, Grok) + Claude, Gemini, GPT; BYOK on Teams | yes (local and cloud agents) | MCP, rules, skills, plugins, hooks | proprietary |
| [Devin Desktop (formerly Windsurf)](../products/windsurf.md) | Cognition | IDE, JetBrains plugin | provider-managed | own SWE models + third-party | yes (Devin Local) | MCP, rules, skills | proprietary |
| [GitHub Copilot](../products/github-copilot.md) | GitHub (Microsoft) | IDEs, github.com, mobile, CLI, desktop app | provider-managed | multi-vendor picker; BYOK | yes (agent mode; cloud agent) | MCP, instructions files | proprietary |
| [Open WebUI](../products/open-webui.md) | Open WebUI Inc. | web chat (self-hosted) | self-hosted | any API; local (needs an engine) | yes (tools) | MCP, tools, functions, OpenAPI tool servers | Open WebUI License (BSD-3 + branding clause) |
| [LibreChat](../products/librechat.md) | ClickHouse | web chat (self-hosted) | self-hosted | any API; local | yes (Agent Builder) | MCP, OpenAPI actions, skills | MIT |
| [LM Studio](../products/lm-studio.md) (also L8) | Element Labs | desktop, headless server | local | local (embedded llama.cpp, MLX) | MCP host | MCP | proprietary app; CLI/SDK MIT |
| [Jan](../products/jan.md) (also L8) | Menlo Research | desktop, local API server | local | local (embedded llama.cpp) + remote APIs | yes (with MCP tools) | MCP, custom assistants | Apache-2.0 |
| [AnythingLLM](../products/anythingllm.md) (also L8) | Mintplex Labs | desktop, Docker web, cloud | hybrid | built-in engine, local servers, any API | yes (agent skills, Agent Flows) | MCP, custom skills | MIT |
| [Hermes Agent](../products/hermes-agent.md) | Nous Research | terminal UI, messaging (Telegram, Discord, Slack, WhatsApp, Signal, email) | self-hosted | any API or own endpoint | yes (self-improving skills, memory, cron) | MCP, Agent Skills | MIT (+ fork notice) |
| [OpenClaw](../products/openclaw.md) | OpenClaw Foundation | messaging (Discord, iMessage, Slack, Teams, Telegram, WhatsApp, 20+), native apps | self-hosted | swappable model plugins incl. local | yes | skills, plugins (ClawHub) | MIT |
| [goose](../products/goose.md) | Agentic AI Foundation (created at Block) | desktop, CLI, ACP backend | local | 85+ providers; local | yes | MCP, ACP | Apache-2.0 |

Comparisons within sub-kinds: [coding agents](../compare/coding-agents.md), [chat apps](../compare/chat-apps.md).

## Depends on below / serves above
- Serves: [L0 surfaces](l0-end-user-surface.md) (the user).
- Shaped by: [L2 agent definitions](l2-agent-definition.md) (AGENTS.md, skills, rules files, custom
  GPT configs) that the app reads.
- Built with / calls: L3 frameworks (sometimes), L4 protocols (MCP, ACP), L5 tools (search, sandboxes, vector
  DBs), L7 model APIs, or an L8 inference server for local models.

## Open questions
- 2026 renames, all verified on the product pages: Cursor became Grok Build (SpaceX acquisition), Windsurf became
  Devin Desktop (Cognition), Le Chat became Mistral Vibe, and Gemini CLI was limited to enterprise Code Assist (free
  users moved to Antigravity CLI, which has no page yet). Slugs keep the old names; titles use the new ones.
- Products that are both an app and a hosted agent platform (e.g. a coding agent that also exposes an API to run
  its agent in your CI) are placed on L1; their API/SDK parts are named on the page with the other layer.
