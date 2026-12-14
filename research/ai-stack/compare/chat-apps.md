---
title: Chat apps compared (L1)
layer: L1
---
# Chat apps compared

General-purpose chat assistants on [L1 Application](../layers/l1-application.md), in two groups. **Hosted**: the
vendor runs the app, the agent loop and the models. **Self-hosted or local**: you run the app, and it either embeds an
inference engine (then it also sits on [L8](../layers/l8-inference-server.md)) or connects to one you provide.
Status as of 2026-12-08. Every cell comes from the linked product page, which has the source URL and evidence level.
"unknown" = not found in a primary source.

## Hosted chat apps
| product | vendor | surface kinds | models | agent loop | extensibility | custom-agent config (L2) | license |
|---|---|---|---|---|---|---|---|
| [Claude apps](../products/claude-apps.md) | Anthropic | web, desktop (macOS, Windows, Linux beta), mobile (iOS confirmed), Chrome extension | Anthropic only | yes (Cowork; Claude Code inside the desktop app) | connectors (incl. custom), desktop extensions, skills | Projects (new beta rolling out) | proprietary |
| [ChatGPT](../products/chatgpt.md) | OpenAI | web, desktop (macOS, Windows, Linux preview), mobile, voice (GPT-Live) | OpenAI only | yes ("Work"; agent mode retired) | plugins (skills, apps, MCP connectors; local MCP on desktop) | custom GPTs, retiring 2026-12-11 in favour of plugins | proprietary |
| [Gemini app](../products/gemini-app.md) | Google | web, Android, iOS, Mac, Windows, Gemini in Chrome, Gemini Live voice, texting via Messages/iMessage, Android assistant | Google only | yes (Tasks, Gemini Agent; computer use on Mac) | Connected Apps, custom apps via MCP | Gems, removed 2026-12-17 for personal accounts, replaced by skills | proprietary |
| [Microsoft 365 Copilot](../products/microsoft-365-copilot.md) | Microsoft | panes in Word/Excel/PowerPoint/OneNote/Outlook, Teams, Copilot app (web, desktop, mobile), Edge | multi-vendor, router-selected; Anthropic Claude via subprocessor (on by default outside EU/EFTA/UK); OpenAI model names not stated | yes (agents, Cowork, Autopilot) | declarative agents, [Copilot Studio](../products/copilot-studio.md) agents (L6), plugins | declarative agents | proprietary |
| [Perplexity](../products/perplexity.md) | Perplexity | web, desktop, mobile, Comet browser, voice | multi-vendor picker (OpenAI, Google, Anthropic, xAI, Moonshot, Zhipu, NVIDIA) | yes (Computer, Deep Research) | connectors, remote MCP, plugins | Projects (workspaces) | proprietary |

Also on L1, not in the comparison brief: [Le Chat (now Mistral Vibe)](../products/le-chat.md) (renamed
2026-08-12), [Grok app](../products/grok.md) (partial page), and [Apple Intelligence](../products/apple-intelligence.md)
(an OS-level assistant rather than a chat app; runs hybrid on-device + Private Cloud Compute).

## Self-hosted and local chat apps
| product | vendor | surface kinds | operated_by | embeds an engine? | models | agent loop / tools | MCP | license |
|---|---|---|---|---|---|---|---|---|
| [Open WebUI](../products/open-webui.md) | Open WebUI Inc. | web chat (self-hosted), desktop wrapper | self-hosted | no: needs Ollama or any OpenAI-compatible endpoint (the `:ollama` Docker image bundles Ollama) | any API or local server | tools, functions, RAG, web search | yes (Streamable HTTP; stdio via `mcpo`) | custom Open WebUI License (BSD-3 plus a branding clause; not OSI) |
| [LibreChat](../products/librechat.md) | ClickHouse (acquired) | web chat (self-hosted, multi-user) | self-hosted | no | any API (Anthropic, OpenAI, Google, Bedrock, Azure, OpenRouter) or local (Ollama) | Agent Builder, subagents, code interpreter, OpenAPI actions, skills | yes | MIT |
| [LM Studio](../products/lm-studio.md) | Element Labs | desktop app, headless daemon, local API server | local | yes: llama.cpp and MLX | local models (GGUF, MLX); cloud providers not verified | MCP host | yes (host) | proprietary app (free for personal and work use); CLI and SDKs MIT |
| [Jan](../products/jan.md) | Menlo Research | desktop app, local API server | local | yes: bundled llama.cpp | local models plus remote providers (Anthropic, OpenAI, Gemini, Groq, Mistral, OpenRouter, ...) | custom assistants, MCP tools | yes | Apache-2.0 |
| [AnythingLLM](../products/anythingllm.md) | Mintplex Labs | desktop app (single user), Docker server (multi-user), hosted cloud | hybrid | yes: Lemonade + llama.cpp (default on Desktop, opt-in on Docker) | built-in engine, local servers, or dozens of APIs | RAG workspaces, agent skills, no-code Agent Flows | yes (stdio, SSE, streamable) | MIT |

## How to read it
- **Hosted apps are locked to their vendor's models**, except Perplexity and Microsoft 365 Copilot, which route across
  vendors. None of the hosted apps can use a local model.
- **Self-hosted apps split on the engine question.** Open WebUI and LibreChat are front-ends only (L1). LM Studio, Jan
  and AnythingLLM ship their own engine and are also L8. All five can use a local
  [Ollama](../products/ollama.md) or [llama.cpp](../products/llama-cpp.md) server, so a fully offline setup is
  possible.
- **Hosted no-code agent configs are being replaced.** Custom GPTs and Gems are retiring in December 2026 in favour of
  plugins and skills (see [Custom GPTs, Gems and Claude Projects](../products/custom-gpts-and-gems.md)).
- **MCP is now universal** in this group. Restrictions differ: on some products only admins can add servers, on others
  only remote servers are allowed (Open WebUI, Perplexity's Mac app).
