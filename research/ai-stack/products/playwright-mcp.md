---
title: Playwright MCP
layer: L5
also_layers: []
role: supporting-service
operated_by: local
license: open-source (Apache-2.0)
maturity: pre-1.0 (latest GitHub release v0.0.86, https://api.github.com/repos/microsoft/playwright-mcp/releases/latest, 2026-12-08)
vendor: Microsoft
---
# Playwright MCP

Playwright MCP (`@playwright/mcp`, repo `microsoft/playwright-mcp`) is an MCP server, published by Microsoft, that lets an LLM client drive a Playwright-controlled browser. Instead of screenshots it hands the model structured accessibility-tree snapshots of the page. It runs as a local process (stdio, or HTTP via `--port`) started by the MCP client; nobody hosts it for you. Role is `supporting-service` rather than `library`: you run it as a separate server process that an agent calls, you do not import it into agent code. It is NOT a hosted browser (see [Browserbase](browserbase.md)), not an agent (see [Browser Use](browser-use.md)), and, per its own README, "not a security boundary".

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Node.js 20+ with a local Chrome, Edge, Firefox or WebKit
- Deploys to: the developer's machine, CI, or a Docker container
- Speaks: [MCP](mcp.md) (stdio; HTTP at `/mcp` with `--port`)
- Alternatives (same layer): [Browserbase](browserbase.md) (hosted MCP), [Browser Use](browser-use.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| How it works | Drives the browser through Playwright using the page's accessibility tree ("not pixel-based input"; no vision model needed); deterministic tool application | VERIFIED | https://github.com/microsoft/playwright-mcp (README, 2026-12-08) |
| Core tools | `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_type`, `browser_fill_form`, `browser_select_option`, `browser_hover`, `browser_drag`, `browser_press_key`, `browser_file_upload`, `browser_handle_dialog`, `browser_evaluate`, `browser_take_screenshot`, `browser_console_messages`, `browser_network_requests`, `browser_wait_for`, `browser_tabs`, `browser_close`, and more | VERIFIED | README tool list (2026-12-08) |
| Opt-in tool groups | `--caps` enables `vision` (coordinate-based), `pdf`, `devtools` (tracing, video, recording); further groups for config, network routing, cookie/localStorage/sessionStorage and storage state | VERIFIED | README (2026-12-08) |
| Browser choice and state | `--browser chrome|firefox|webkit|msedge`; `--headless` (headed by default); `--isolated` keeps the profile in memory; `--storage-state`; `--cdp-endpoint` to attach to an existing browser, which can be a cloud one; `--extension` to join a running Chrome/Edge | VERIFIED | README configuration table (2026-12-08) |
| Origin filtering | `--allowed-origins` list; README states it is not a security boundary and does not affect redirects | VERIFIED | README (2026-12-08) |
| License | Apache-2.0 | VERIFIED | https://raw.githubusercontent.com/microsoft/playwright-mcp/main/LICENSE (2026-12-08) |
| MCP server | It is the MCP server; official, from Microsoft. Setup snippets for Claude Code, Claude Desktop, Cursor, VS Code, Codex, Gemini CLI, Windsurf and others | VERIFIED | README (2026-12-08) |
| Limits | No session length, rate limit or free-tier limits: it is a local process. Bounds come from the machine and the browser | VERIFIED (absence in README) | README (2026-12-08) |

## Limits and gotchas
- Not a sandbox: the browser runs with your user's privileges, and pages can inject text into the model's context (prompt injection). Run it in a container or VM for untrusted sites; the README has a Docker section.
- Accessibility snapshots can be large and cost tokens; the README itself points coding agents to the separate Playwright CLI with skills for being more token-efficient, and keeps MCP for persistent, exploratory or long-running loops.
- Headed by default; on a server with no display use `--headless` or set `DISPLAY`.
- Version is 0.0.x, so tool names and flags may change between releases (tool list above is as of the README read on 2026-12-08).
- No anti-bot, CAPTCHA or proxy features of its own.

## Run it locally?
Yes, that is the only mode: `npx @playwright/mcp@latest` configured in your MCP client; add `--port 8931` for a standalone HTTP server. Requires Node.js 20 or newer.

## Pricing
Checked 2026-12-08 · pricing page: none (free software; repo https://github.com/microsoft/playwright-mcp)
Free and open-source under Apache-2.0 (VERIFIED, front matter and LICENSE). No hosted or managed offering was found; it runs a local browser, so the cost is your own machine plus model tokens (billed at L7). It does not call a metered API.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| none charged by the vendor | - | $0 | - | VERIFIED | https://github.com/microsoft/playwright-mcp (2026-12-08) |
| hidden: page-snapshot tokens in your model bill | each tool response returns an accessibility snapshot of the page that your LLM reads as input tokens | `--snapshot-mode` "Can be "full" or "none". Default is "full"." (README); token count per page not published | per tool call, billed by your model provider | VERIFIED (default); size UNVERIFIED | https://raw.githubusercontent.com/microsoft/playwright-mcp/main/README.md (2026-12-08) |
**Modifiers:** none from the vendor. Token savers in the README: `--snapshot-mode none`; `--mobile` ("Mobile pages are usually lighter, which saves tokens"). The README states MCP suits workflows "where maintaining continuous browser context outweighs token cost concerns".
**Free tier and credits:** n/a (all free).
**Tier gates:** none.
**Limits that act like prices:** none from the vendor; your own LLM context window and rate limits are the cap, since each step adds a snapshot to the conversation.
**Idle / hidden costs:** the real cost is tokens: a long browsing task re-sends accumulated snapshots as input on every later model call, so cost grows with page size and step count (reasoning from the default full-snapshot setting, CALCULATED only once you plug in your model's rate). If you pair it with a cloud browser (e.g. [Browserbase](browserbase.md), [Browser Use](browser-use.md)) that vendor's browser-hour meter applies.
**Price history (last 12 months):** no change possible: free software.

## Sources
1. https://github.com/microsoft/playwright-mcp (README, 2026-12-08)
2. https://raw.githubusercontent.com/microsoft/playwright-mcp/main/LICENSE (2026-12-08)
3. https://api.github.com/repos/microsoft/playwright-mcp/releases/latest (2026-12-08)
4. https://raw.githubusercontent.com/microsoft/playwright-mcp/main/README.md (2026-12-08)
