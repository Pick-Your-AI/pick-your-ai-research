---
title: Browserbase
layer: L5
also_layers: []
role: supporting-service
operated_by: provider-managed
license: proprietary (hosted service; SDKs and archived MCP repo Apache-2.0)
maturity: GA (docs and pricing read 2026-12-08, https://docs.browserbase.com/account/billing/plans.md)
vendor: browserbase
---
# Browserbase

Browserbase is a hosted fleet of headless cloud browsers that an agent or script drives remotely (Playwright, Puppeteer, Selenium or Stagehand connect over CDP). It is operated by Browserbase, Inc.; there is no self-host option of the browser fleet in the docs read. Its docs now present it as a broader "browser agent platform": the same API key also covers Search, Fetch/Extract, hosted Functions, a Model Gateway and an agent-identity/CAPTCHA layer. It is NOT an agent framework and NOT a model host in the usual sense. Stagehand, the AI browser-automation SDK, is a separate project (plain text here) that Browserbase maintains and sells alongside the browsers; the browsers work without it.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Browserbase's own cloud infrastructure (isolation technology: unknown, docs say only "isolated sessions")
- Deploys to: none (hosted API)
- Speaks: CDP (Playwright/Puppeteer/Selenium), REST, SDKs for Node.js and Python, MCP ([MCP](mcp.md))
- Alternatives (same layer): [Browser Use](browser-use.md) (Cloud), [Playwright MCP](playwright-mcp.md) (local, self-run)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Hosted browsers | "Fleets of headless browsers at scale with isolated sessions"; connect with `chromium.connectOverCDP(session.connectUrl)` after creating a session via the SDK | VERIFIED | https://docs.browserbase.com/welcome/what-is-browserbase.md ; https://docs.browserbase.com/optimizations/concurrency/overview.md (2026-12-08) |
| Session length | Default timeout per project; maximum 6 hours; Free plan sessions 15 min, Developer/Startup 6 h; Keep Alive lets you disconnect and reconnect | VERIFIED | https://docs.browserbase.com/platform/browser/long-sessions/timeouts.md ; plans page (2026-12-08) |
| Concurrency / rate | Concurrent browsers: Free 3, Developer 25, Startup 100, Scale 250+; session creation per minute: 5 / 25 / 50 / 150+; HTTP 429 with `retry-after` when exceeded | VERIFIED | concurrency page (2026-12-08) |
| Pricing and free tier | Free $0 (1 browser hour, 3 concurrent); Developer $20 (100 h, $0.12/h overage); Startup $99 (500 h, $0.10/h); Scale custom; billed per millisecond; data retention 7 days Free/Developer, 30 days Startup | VERIFIED | https://docs.browserbase.com/account/billing/plans.md (2026-12-08) |
| Search / Fetch / Extract | 1,000 search calls included per month on all paid plans (2/s, $7 per 1k overage); Fetch 5/s ($1 or $0.5 per 1k overage; $4 per 1k with proxies) | VERIFIED | plans page (2026-12-08) |
| Identity and CAPTCHA | "Verified" agent identity helps participating sites recognise the agent; Basic on Developer/Startup, Verified on Scale; CAPTCHA auto-solving from Developer up. Each site still decides on access | VERIFIED (what the plan lists); MARKETING (effectiveness) | plans page; what-is-browserbase page (2026-12-08) |
| MCP server | Official hosted server `https://mcp.browserbase.com/mcp`; tools `start`, `end`, `navigate`, `act`, `observe`, `extract` (act/observe/extract run through Stagehand with an LLM). The GitHub repo `browserbase/mcp-server-browserbase` is archived (Apache-2.0), kept as a self-hostable reference | VERIFIED | https://raw.githubusercontent.com/browserbase/mcp-server-browserbase/main/README.md (2026-12-08) |
| Compliance | SOC2 listed on all plans; HIPAA BAA, DPA, SSO only on Scale | VERIFIED (plan table, vendor statement) | plans page (2026-12-08) |

## Limits and gotchas
- Free plan: 15-minute sessions and 3 concurrent browsers; session creation rate can bind before concurrency (Startup needs about 2 minutes to open 100 sessions).
- Sessions end on disconnect unless Keep Alive is set; a custom timeout alone does not keep them.
- The MCP repo is archived; the hosted endpoint is the supported path, and its `act`/`observe`/`extract` tools call an LLM (the README says Browserbase covers Gemini costs on the hosted server).
- Browser infrastructure internals, regions and browser engine versions: unknown (not in pages read).
- Anti-bot success cannot be assumed: sites decide.

## Run it locally?
No. The browsers run only in Browserbase's cloud. You can run the archived MCP server or Stagehand locally, but they still call the Browserbase API for sessions (Stagehand can also drive a local browser: not verified here). For a fully local browser tool, see [Playwright MCP](playwright-mcp.md).

## Pricing
Checked 2026-12-08 · pricing page: https://www.browserbase.com/pricing
Licence: hosted proprietary service. Model tokens via Model Gateway are billed at market price (L7); not included below.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| browser hour (Regular) | cloud browser session time | Developer: "$0.12/browser hr, billed per ms"; Startup: "$0.10/browser hr, billed per ms" | per millisecond; no per-session minimum shown | VERIFIED | https://www.browserbase.com/pricing (2026-12-08) |
| browser hour (Large) | faster browser | Developer "$0.24/ browser hr"; Startup "$0.20/ browser hr" | per ms | VERIFIED | same |
| browser hour (X-Large) | heavy browser | Developer "$0.48/ browser hr"; Startup "$0.40/ browser hr" | per ms | VERIFIED | same |
| GB of proxies | traffic through Browserbase proxies | Developer "Then $12/GB"; Startup "then $10/GB" | per GB | VERIFIED | same |
| search call | Search API | "$5/1k searches by default" (options: $1/1k Parallel Fast, $5/1k Parallel Advanced, $7/1k Exa Fast, $12/1k Exa Deep) | per call | VERIFIED | same |
| fetch call | Fetch API | Developer "$1/1k calls"; Startup "$0.5/1k calls"; "$4/1k w/ Proxies", "$4/1k w/ Extract", "$7/1k w/ Proxies + Extract" | per call | VERIFIED | same |
| agent run | hosted browser agent | 3 / 15 / 50 runs included (Free / Developer / Startup), "then pay per token through Model Gateway" | per run + tokens | VERIFIED | same |
**Plan fees:** Free $0/mo; Developer $20/mo; Startup $99/mo; Scale "Custom" (contact sales).
**Modifiers:** Startup halves the Fetch rate and cuts browser-hour and proxy rates by about 17%. "Every plan scales past its included usage, so no caps or throttling as you build, billed at your plan's rate." Regions: US East, US West, EU Central, UK listed in the FAQ (price differences not stated).
**Free tier and credits:** Free: 1 browser hour, 3 concurrent browsers, 3 agent runs, 1,000 search + 1,000 fetch calls, "$5 in tokens", 15 minutes/session. Developer includes 100 browser hours, 25 concurrent, 1 GB proxies, 1,000 search, 1,000 fetch. Startup includes 500 browser hours, 100 concurrent, 5 GB proxies, 1,000 search, 10,000 fetch. Expiry of included hours: not stated (UNVERIFIED).
**Tier gates:** captcha solving, Large/X-Large browsers and basic stealth: Developer and up (Free: No). Data retention 7 days (Free, Developer), 30 days (Startup), 30+ days (Scale). Advanced stealth, HIPAA (BAA), DPA, SSO, verified agents: Scale/Enterprise ("Contact sales").
**Limits that act like prices:** concurrency 3 / 25 / 100 / 250+; Search 2 requests per second per project, Fetch 5 RPS on all plans (Custom on Scale); Free 15 minutes per session.
**Idle / hidden costs:** browser-hour meter runs while a session is open (idle in-session time counts, since billing is by session duration - inferred, not quoted). Proxy GB and captcha/stealth tiers add cost; Search/Fetch are separate meters.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://www.browserbase.com/pricing; the nearest snapshot to 2025-12-08 is dated 2025-12-30). Browser Use's page (https://browser-use.com/pricing, 2026-12-08) lists Browserbase as "$0.12 ($20/mo) or $0.10 ($99/mo)" - same as today (SECONDARY).
- 2025-12-30 baseline | Free "$0/month", "1 concurrent browser", 1 browser hour; Developer "$20/month", 25 concurrent, 100 browser hours "then $0.12/browser hour", "1GB of proxies included then $12/GB"; Startup "$99/month", 100 concurrent, 500 browser hours "then $0.10/browser hour", "5GB of proxies included then $10/GB"; no Search/Fetch meters listed | http://web.archive.org/web/20251230040212/https://www.browserbase.com/pricing
- between 2025-12-30 and 2026-03-21 | Free concurrency 1 -> 3 browsers; NEW meters: "1,000 Search calls included ... $7/1k requests" (Developer and Startup), Fetch "1,000 Fetch calls included then $1/1k calls" (Developer) and "10,000 Fetch calls included then $0.5/1k calls" (Startup), "$4/1k calls with proxies"; plan fees ($20, $99), browser-hour rates ($0.12, $0.10) and proxy rates ($12/GB, $10/GB) unchanged | http://web.archive.org/web/20260321045842/https://www.browserbase.com/pricing
- 2026-06-06 and 2026-09-07 | no change from 2026-03-21 in the rates read: "$20/mo", "$99/mo", "then $0.12/browser hr", "then $0.10/browser hr", "Then $12/GB", Search "then $7/1k calls", Fetch "then $1/1k calls, $4/1k calls with proxies. With Extract: $4/1k calls, $7/1k calls with proxies" | http://web.archive.org/web/20260606042119/https://www.browserbase.com/pricing , http://web.archive.org/web/20260907120407/https://www.browserbase.com/pricing
- between 2026-09-07 and 2026-12-08 | Search default "$7/1k" -> "$5/1k searches by default" (the table above, with provider options $1-$12/1k) - CALCULATED comparison of the 2026-09-07 snapshot against today's page; the docs plans page still says "$7 per 1k overage", so the page and docs differ. No snapshot between these dates was read.

## Sources
1. https://docs.browserbase.com/welcome/what-is-browserbase.md (2026-12-08)
2. https://docs.browserbase.com/account/billing/plans.md (2026-12-08)
3. https://docs.browserbase.com/optimizations/concurrency/overview.md (2026-12-08)
4. https://docs.browserbase.com/platform/browser/long-sessions/timeouts.md (2026-12-08)
5. https://github.com/browserbase/mcp-server-browserbase (README, 2026-12-08)
6. https://www.browserbase.com/pricing (2026-12-08)
7. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251230040212/https://www.browserbase.com/pricing ; http://web.archive.org/web/20260321045842/https://www.browserbase.com/pricing ; http://web.archive.org/web/20260606042119/https://www.browserbase.com/pricing ; http://web.archive.org/web/20260907120407/https://www.browserbase.com/pricing
