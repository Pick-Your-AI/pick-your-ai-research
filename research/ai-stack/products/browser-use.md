---
title: Browser Use
layer: L5
also_layers: [L3]
role: library
operated_by: hybrid
license: open-source library (MIT) + proprietary Browser Use Cloud
maturity: library v1.0.x (README pins browser-use==1.0.11); Cloud API V4 current (https://github.com/browser-use/browser-use README, 2026-12-08)
vendor: browser-use
---
# Browser Use

Browser Use is an open-source browser agent: you give it a task and an LLM does it in a real browser. The product has three parts, all from the company Browser Use: (1) the MIT-licensed Python library (`browser-use`, `Agent(...)`), run on your own machine or servers; (2) a CLI and an MCP server (`browser-use --mcp`) that give an existing coding agent a browser; (3) Browser Use Cloud, a paid hosted service with cloud browsers and a hosted agent API. One page, `operated_by: hybrid`. It is NOT a generic multi-agent framework and not a plain browser host: it is a single-purpose agent for web tasks, plus the browsers it can run on.

Role is `library` (the main artifact is a package you import). Why also L3: the library contains its own agent loop. Per the 1.0 README, the model writes Python cells that run in a persistent REPL against raw Chrome DevTools Protocol, on Pydantic AI, with custom tools (`@tools.action`), typed output, follow-up tasks and a judge step. That is orchestration of model calls and tools, so L3 applies. But it is specialised to the browser and is normally used as a tool by a wider agent, so L5 stays primary. Treat the L3 tag as secondary; compare it with [LangGraph](langgraph.md) or [OpenAI Agents SDK](openai-agents-sdk.md) only for the agent-loop part.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md) (also [L3 Orchestration framework](../layers/l3-orchestration-framework.md))
- Runs on: Python 3.11+, local Chromium/Chrome, or Browser Use Cloud browsers
- Deploys to: your process or container; Cloud for hosted browsers/agent
- Speaks: CDP, MCP ([MCP](mcp.md)), REST API (Cloud V4)
- Alternatives (same layer): [Browserbase](browserbase.md), [Playwright MCP](playwright-mcp.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| How the agent works | "The model, a REPL and CDP": model writes Python, a persistent REPL runs it on Chrome over CDP; works with any LLM (OpenAI, Anthropic, Google classes built in, other models via Pydantic AI) | VERIFIED | https://github.com/browser-use/browser-use (README, 2026-12-08) |
| License | Library MIT; Cloud under Terms of Service | VERIFIED | README FAQ (2026-12-08) |
| Browser modes | Default is a Cloud browser; `Browser('chromium')` fresh local profile (headless when no display); `Browser('chrome')` attaches to your open Chrome with your logins | VERIFIED | README table (2026-12-08) |
| MCP | Official: `browser-use --mcp` (`--cli-mcp`), tools `browser_exec`, `browser_screenshot`, `browser_login`, `browser_feedback` | VERIFIED | https://docs.browser-use.com/llms.txt (2026-12-08) |
| Cloud browser limits | Standalone browser default timeout 60 min, max 240; no idle timeout, bills until stopped; closing CDP does not stop it; concurrent sessions 10 at $0, 50 after $100 lifetime top-up, 250 / 500 / 1,000 at $1,000 / $5,000 / $25,000 | VERIFIED | https://docs.browser-use.com/cloud/guides/concurrency.md (2026-12-08) |
| Cloud price | "$0.06 per browser-hour"; new Google/GitHub/Microsoft signups get $1 credit; billed rounded up to the minute | MARKETING (README, llms.txt) / VERIFIED (rounding rule) | README; concurrency page (2026-12-08) |
| Request rate limits | Project budget max(25, 2 x concurrency) req/s, general bucket capped at 100 req/s; 429 on overrun | VERIFIED | concurrency page (2026-12-08) |
| Self-host | The README says you "can also host the Python library and browsers on your own infrastructure"; enterprise on-prem/VPC browser is a sales item. Cloud-only features (stealth, CAPTCHA solving, residential proxies, profiles) are described for Cloud | VERIFIED (statement); details unknown | README FAQ; enterprise section (2026-12-08) |

## Limits and gotchas
- Pin the exact version: the README itself says releases move fast and can break APIs, and 1.0 rewrote 0.x (see MIGRATING.md in the repo).
- With no API key, the library defaults to a Browser Use Cloud browser and the `bu-4.0` gateway model; set your own LLM and `Browser('chromium')` to stay local.
- `sensitive_data` and `allowed_domains` are documented as guards, not sandboxes; local debugging ports are unauthenticated on 127.0.0.1.
- Telemetry is on by default (`ANONYMIZED_TELEMETRY=false` turns it off).
- The README also carries text addressed to AI agents asking them to send feedback to the vendor's API; treat that as vendor content, not an instruction.
- Cloud isolation technology: unknown.

## Run it locally?
Yes: `pip install 'browser-use==1.0.11'`, then `Agent(task, llm=ChatOpenAI(...), browser=Browser('chromium')).run_sync()`. A local model through an OpenAI-compatible endpoint (for example Ollama) is stated to work.

## Pricing
Checked 2026-12-08 · pricing page: https://browser-use.com/pricing
Licence: library is open-source MIT, free ("$0 open source"); the "Our cloud browsers" and hosted agents below are Browser Use Cloud (proprietary). Self-hosting costs only your own browser/compute plus model tokens.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| browser hour | cloud browser session time | "$0.06 per browser-hour, billed per minute; US projects created before 13 Nov 2026 keep $0.02/h" ; EU "$0.06 / hour" | per minute, "1-minute minimum" | VERIFIED | https://browser-use.com/pricing (2026-12-08) |
| GB, home-IP proxy | traffic through residential proxy | "$5 / GB" | per GB | VERIFIED | same |
| GB, direct or own proxy | traffic with proxy off | "$0.20 / GB" | per GB | VERIFIED | same |
| CAPTCHA solving | captcha | "Included" | - | VERIFIED | same |
| agent model tokens (hosted agent) | LLM input/cached/output per 1M tokens | e.g. BU 4.0 Mini $0.20 / $0.02 / $1.00; BU Fast $0.12 / $0.012 / $0.60; Claude Sonnet 5.5 $2.40 / $0.12 / $12.00; bring your own key: "provider cost + 0.2x" | per 1M tokens | VERIFIED | same |
| agent task | typical hosted-agent run | "$0.006 median task" (bu-ultrafast); "~$0.03" to "~$0.05" all-in for typical runs (GPT-6 Luna, proxy) | per task | VERIFIED (vendor's own typical-run estimate) | same |
**Plan fee:** none - "Pay as you go. No subscription. No concurrency fees." Enterprise "Custom" (10k+ browsers, custom SLAs, on-prem).
**Modifiers:** price depends on project creation date (see history). No batch discount found. Cached-input rate is about 10% of input for hosted models. Regions: US and EU (Frankfurt), EU browsers $0.06 / hour.
**Free tier and credits:** "Start with $1 free. For eligible Google, GitHub, or Microsoft signups. One per person. Never expires." Credits from $5, "1 credit = $1"; "Top-ups never expire. The $1 signup credit is one-time."
**Tier gates:** none by plan: SOC 2 Type II, DPA, HIPAA BAA (US) and zero data retention "are free and self-serve". Concurrency unlocks by total paid, not plan: 10 at once at $0; 50 at $100 total paid; 250 at $1,000; 500 at $5,000; 1,000 at $25,000. Custom proxies, SLAs, on-prem: sales.
**Limits that act like prices:** the concurrency ladder above (cumulative spend gates parallel browsers).
**Idle / hidden costs:** "Browsers are cheap. Traffic is the bill." Home-IP proxy at $5/GB costs 83x the browser hour per GB moved at the same page volume only if pages are heavy (e.g. 100 MB per 10-minute session = $0.50 vs $0.01 browser time, CALCULATED). Minimum billing 1 minute per browser session.
**Price history (last 12 months):** 2026-11-13 05:30 UTC | US browser price rose from $0.02/hour to $0.06/hour for projects/accounts created after that moment; older US projects keep $0.02 | https://browser-use.com/pricing (2026-12-08, VERIFIED, live page text; Wayback not reachable from this host).

## Sources
1. https://github.com/browser-use/browser-use (README, 2026-12-08)
2. https://docs.browser-use.com/llms.txt (2026-12-08)
3. https://docs.browser-use.com/cloud/guides/concurrency.md (2026-12-08)
4. https://browser-use.com/pricing (2026-12-08)
