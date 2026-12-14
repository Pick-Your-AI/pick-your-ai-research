---
title: L0 End-user surface
layer: L0
---
# L0 End-user surface

The end-user surface is **where a person meets the AI**: the window, pane, prompt, voice channel or chat thread
through which they type, talk, approve actions and read results. L0 is the top of the stack.

L0 holds **surface kinds**, not products. A surface is always owned by some application (L1); the same application
often ships several surfaces (Claude Code has a terminal CLI, IDE panes, a desktop app and a web version). So this
page has no product pages of its own. For each surface kind it lists the L1 products that own such a surface.

## What belongs here / what does not
- Belongs: the interaction channel and its constraints (screen or no screen, synchronous or asynchronous, who sees
  the output, how approvals and permissions are asked for, what local resources the surface can reach).
- Does not belong: the product behind the surface ([L1 Application](l1-application.md)), the
  instructions that shape its behaviour ([L2 Agent definition](l2-agent-definition.md)), or the
  model ([L9 Model artifact](l9-model-artifact.md)).
- Boundary test: "If I swap the model, the agent loop and the backend, is this still the same thing?" If yes,
  it is a surface (a terminal is a terminal whatever runs behind it). If the answer depends on who built it, it is
  a product (L1).

## Why the surface matters
The surface decides what the agent can touch. A terminal CLI or IDE pane runs on the user's machine and can read
files and run commands there (with permission prompts); a web chat runs in a vendor's cloud and reaches the user's
data only through connectors; a messaging bot is asynchronous and usually reaches a self-hosted gateway; an
OS-level assistant can see app context on the device. The same model behaves very differently depending on this.

## Surface kinds and the L1 products that own them
Filled from the product pages (each claim is sourced there). "Owns" = the product ships this surface itself.

| surface kind | what it is | L1 products with this surface |
|---|---|---|
| Web chat | browser tab, vendor- or self-hosted | hosted: [Claude apps](../products/claude-apps.md), [ChatGPT](../products/chatgpt.md), [Gemini app](../products/gemini-app.md), [Microsoft 365 Copilot](../products/microsoft-365-copilot.md), [Perplexity](../products/perplexity.md), [Grok](../products/grok.md), [Mistral Vibe](../products/le-chat.md); coding: [Claude Code](../products/claude-code.md) (web sessions), [Codex](../products/openai-codex.md) cloud, [Devin](../products/devin.md), [Grok Build](../products/cursor.md) (cloud agents); self-hosted: [Open WebUI](../products/open-webui.md), [LibreChat](../products/librechat.md), [AnythingLLM](../products/anythingllm.md) (Docker) |
| Desktop app | native or Electron app on macOS/Windows/Linux | [Claude apps](../products/claude-apps.md), [ChatGPT](../products/chatgpt.md), [Gemini app](../products/gemini-app.md), [Perplexity](../products/perplexity.md), [Microsoft 365 Copilot](../products/microsoft-365-copilot.md), [Codex](../products/openai-codex.md) app, [Claude Code](../products/claude-code.md) (in the Claude desktop app), [Cline](../products/cline.md), [opencode](../products/opencode.md) (beta), [Devin](../products/devin.md), [GitHub Copilot](../products/github-copilot.md) app, [LM Studio](../products/lm-studio.md), [Jan](../products/jan.md), [AnythingLLM](../products/anythingllm.md), [goose](../products/goose.md), [OpenClaw](../products/openclaw.md) |
| Mobile app | iOS / Android app | [Claude apps](../products/claude-apps.md), [ChatGPT](../products/chatgpt.md), [Gemini app](../products/gemini-app.md), [Microsoft 365 Copilot](../products/microsoft-365-copilot.md), [Perplexity](../products/perplexity.md), [Mistral Vibe](../products/le-chat.md), [GitHub Copilot](../products/github-copilot.md) (GitHub Mobile), [OpenClaw](../products/openclaw.md) |
| IDE pane / plugin | panel or editor fork inside a code editor | editor forks: [Grok Build (formerly Cursor)](../products/cursor.md), [Devin Desktop (formerly Windsurf)](../products/windsurf.md); extensions: [GitHub Copilot](../products/github-copilot.md), [Cline](../products/cline.md), [Claude Code](../products/claude-code.md), [Codex](../products/openai-codex.md), [Gemini CLI](../products/gemini-cli.md) (VS Code companion), [Mistral Vibe Code](../products/le-chat.md); via [ACP](../products/agent-client-protocol.md): Gemini CLI, opencode, goose |
| Terminal CLI / TUI | command in a shell, often with a full-screen TUI | [Claude Code](../products/claude-code.md), [Codex CLI](../products/openai-codex.md), [Gemini CLI](../products/gemini-cli.md), [Aider](../products/aider.md), [opencode](../products/opencode.md), [Cline](../products/cline.md), [Devin CLI](../products/devin.md), [Copilot CLI](../products/github-copilot.md), [Grok Build](../products/cursor.md) TUI, [goose](../products/goose.md), [Hermes Agent](../products/hermes-agent.md), [Mistral Vibe Code](../products/le-chat.md) |
| Voice | spoken conversation, real-time audio | [ChatGPT](../products/chatgpt.md) (GPT-Live), [Gemini Live](../products/gemini-app.md), [Apple Intelligence](../products/apple-intelligence.md) (Siri AI), [Perplexity](../products/perplexity.md), [Aider](../products/aider.md) (voice input), [Hermes Agent](../products/hermes-agent.md) (voice memos) |
| Messaging bot | Slack, Teams, Discord, Telegram, WhatsApp threads | [Hermes Agent](../products/hermes-agent.md), [OpenClaw](../products/openclaw.md), [Cline](../products/cline.md) (`cline connect`), [Devin](../products/devin.md) (Slack, Teams), [Claude Code](../products/claude-code.md) (Slack), [Codex](../products/openai-codex.md) (Slack), [Microsoft 365 Copilot](../products/microsoft-365-copilot.md) (Teams), [Gemini app](../products/gemini-app.md) (Google Messages / iMessage), [Grok Bot](../products/grok.md) (Slack, X) |
| Phone | a phone number the agent answers or calls | no product in this area documents its own phone-number surface; voice-agent frameworks on [L3](l3-orchestration-framework.md) build such agents |
| Browser extension / AI browser | extension in a browser, or a browser built around an agent | [Claude in Chrome](../products/claude-apps.md), [Gemini in Chrome](../products/gemini-app.md), [Perplexity Comet](../products/perplexity.md), [Copilot in Edge](../products/microsoft-365-copilot.md); ChatGPT Atlas reported discontinued (see [ChatGPT](../products/chatgpt.md)) |
| OS-level assistant | system-wide assistant built into the operating system | [Apple Intelligence](../products/apple-intelligence.md) (iOS, macOS, ...), [Gemini app](../products/gemini-app.md) (Android assistant) |
| Issue tracker / PR (async) | agent is assigned an issue or mentioned in a pull request and answers there | [Devin](../products/devin.md) (Linear, Jira), [GitHub Copilot](../products/github-copilot.md) (cloud agent, see [Copilot coding agent](../products/github-copilot-coding-agent.md)), [Grok Build](../products/cursor.md) (GitHub, Linear, Jira triggers), [Claude Code](../products/claude-code.md) (GitHub Actions, GitLab CI) |

## Depends on below / serves above
- Serves: the human user. Nothing sits above L0.
- Depends on: an [L1 Application](l1-application.md) that owns the surface. Protocols such as the
  Agent Client Protocol ([ACP](../products/agent-client-protocol.md), L4) let one surface (an editor) host
  agents from several L1 products; this is a protocol, not a surface.

## Open questions
- Whether "issue tracker / PR" is a surface or an integration of the coding product into a code host. Kept as a
  surface kind here because the user interacts there and nowhere else.
- Generic interfaces such as voice in a car or wearables are out of scope until a product in the registry owns one.
