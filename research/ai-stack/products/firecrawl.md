---
title: Firecrawl
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source server (AGPL-3.0; SDKs and some UI MIT) + proprietary Firecrawl Cloud
maturity: GA (cloud API v2, docs read 2026-12-08, https://docs.firecrawl.dev/rate-limits.md)
vendor: firecrawl
---
# Firecrawl

Firecrawl turns web pages into clean Markdown or structured data for LLMs: scrape one URL, crawl a site, map its URLs, batch-scrape, search the web, and (cloud only) interact with a page or run an autonomous agent. It is run by the company Firecrawl as a hosted API (Firecrawl Cloud), and its source is public in one repo (`firecrawl/firecrawl`): a self-hosted server (AGPL-3.0), and a newer single-binary "Firecrawl Local". One page, `operated_by: hybrid`. It is NOT a vector database, a general browser host, or an LLM host; it fetches and cleans web content. Product note: the README now describes it as "knowledge infrastructure" and adds "Alexandria", a cloud-only catalogue of data providers (filings, court records, papers) paid per use.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Firecrawl Cloud; or your Docker Compose / Kubernetes with Redis, PostgreSQL and a browser service; or Firecrawl Local (Rust binary using your installed Chrome)
- Deploys to: hosted API, self-hosted, local machine
- Speaks: REST (v2), SDKs (Python, Node.js, Go, Java, Rust, Ruby, .NET, PHP, Elixir), CLI, [MCP](mcp.md)
- Alternatives (same layer): [Tavily](tavily.md) (search/extract/crawl), [Exa](exa.md), [Brave Search API](brave-search-api.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Endpoints | Scrape, Crawl, Map, Batch Scrape, Search, Interact (act on a scraped page by prompt or code), Agent (autonomous gathering, `spark-2` model mentioned), Monitor, Parse, Extract | VERIFIED | https://github.com/firecrawl/firecrawl (README, 2026-12-08) |
| Licenses | Repo "primarily" AGPL-3.0; SDKs and some UI components MIT; MCP server repo MIT (copyright 2025 vrknetha, which suggests community origin) | VERIFIED | README License section; https://raw.githubusercontent.com/firecrawl/firecrawl-mcp-server/main/LICENSE (2026-12-08) |
| What self-host lacks | README table: Local has scrape/crawl/map/batch (Markdown, HTML, links); Cloud adds structured JSON, summaries, screenshots, browser actions, Interact, Agent, Monitor; Search and Alexandria only via Cloud. The full self-hosted server "does not include" Alexandria; whether it includes Interact/Agent: unknown | VERIFIED | README "What runs where" and Self-hosting (2026-12-08) |
| MCP | Official `firecrawl-mcp` (`npx -y firecrawl-mcp`, `FIRECRAWL_API_KEY`), repo firecrawl/firecrawl-mcp-server; hosted keyless MCP endpoint exposes only Search, Scrape, Parse; `firecrawl-local init` adds a local MCP server to Claude Code, Cursor, Windsurf, Gemini CLI, Codex | VERIFIED | README; https://docs.firecrawl.dev/rate-limits.md (2026-12-08) |
| Concurrency | Concurrent browsers: Free 2, Hobby 5, Standard 25, Growth 50, Scale/Enterprise 100+; excess jobs queue (max 48 h wait; queue cap 50,000 on Free-Standard) | VERIFIED | rate-limits page (2026-12-08) |
| Rate limits (requests/min) | /scrape, /map, /search: Free 10, Hobby 100, Standard 500, Growth 5,000, Scale 10,000; /crawl: 2 / 20 / 100 / 1,000 / 2,000; 429 on overrun | VERIFIED | rate-limits page (2026-12-08) |
| Free tier | Keyless use (1,000 free credits per month per README, capped per IP per day) for Search, Scrape, Parse (and Interact via official clients); free API key gives 1,000 credits | VERIFIED (limits page); README states the 1,000 figure | README; rate-limits page (2026-12-08) |
| Robots | Respects robots.txt by default; user is responsible for site terms | VERIFIED | README (2026-12-08) |

## Limits and gotchas
- AGPL-3.0: offering a modified server as a network service requires publishing your changes; the SDKs are MIT.
- Self-hosted server needs Redis, PostgreSQL and a browser service; the README points to SELF_HOST.md for the revision you check out. Anti-bot and proxy parity with the cloud: unknown.
- Credit costs differ by operation (JSON extraction and Interact cost more than basic scrape); the per-plan credit and price table was not read here: unknown.
- Time in the concurrency queue counts against each request's `timeout`.
- Local falls back to Firecrawl Cloud for single pages it cannot load unless `FIRECRAWL_CLOUD=off`.
- The README contains instructions for AI agents to sign users up through a hosted skill file; that is vendor content.

## Run it locally?
Yes, two ways. `cargo install firecrawl-local` (needs Rust and a C compiler; JS rendering uses your Chrome) then `firecrawl-local serve` exposes the v2 API on localhost:3002. Or run the full server with Docker Compose from the repo. Local cannot do Interact, Agent or structured JSON.

## Pricing
Checked 2026-12-08 · pricing page: https://www.firecrawl.dev/pricing ("Effective September 4, 2026. Prices in USD.")
Licence: self-hosted server is AGPL-3.0 (free; AGPL network-use clause applies if you modify and offer it as a service); this section prices Firecrawl Cloud. Model tokens billed at L7.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| credit, Scrape | one page scraped (basic) | "1 / page" | per page; "A scrape that returns no result is not charged. A page that responds with an error status such as 403 or 404 is still returned to you and costs 1 credit." | VERIFIED | https://www.firecrawl.dev/pricing (2026-12-08) |
| credit, Crawl | pages crawled | "1 / page" | per page | VERIFIED | same |
| credit, Map | site URL listing | "1 / page" in the table; text says "1 credit per Map call" (the page is inconsistent) | per call | VERIFIED (ambiguous) | same |
| credit, Search | web search | "Search costs 2 credits per 10 results" | per 10 results | VERIFIED | same |
| credit, Interact | browser/sandbox session time | "2 / browser minute" | per minute | VERIFIED | same |
| credit, Monitor | scheduled re-check | "1 / page / check"; deterministic-extraction engine "flat 7 credits per page per check" | per page per check | VERIFIED | same |
| extra credits, JSON/Question/Highlight formats | LLM extraction on Scrape/Crawl | "add 4 credits per page" | per page | VERIFIED | same |
| credit, Agent | agentic research (preview) | "5 daily runs free. Dynamic pricing." | per run | VERIFIED | same |
**Plans (monthly billing / annual billing per month, credits per month, concurrent browsers, extra credits per $5):** Free $0, 1,000 credits, 2; Hobby $19 / $16, 5,000, 5, 1,000 per $5; Standard $99 / $83, 100,000, 25, 2,000 per $5; Growth $399 / $333, 500,000, 50, 2,500 per $5; Scale $749 / $599, 1,000,000, 100, 5,000 per $5; Enterprise custom. Credit rates "are the same on every plan". VERIFIED.
**Modifiers:** no batch/cache/priority discount found. Annual billing saves 16.7% (20% Enterprise). Pay-as-you-go top-ups: "We add credits in 5 USD increments, up to a monthly limit you set. Paid plans only." Effective top-up price per credit (CALCULATED = $5 / credits): Hobby $0.005, Standard $0.0025, Growth $0.002, Scale $0.001. Marketplace billing via AWS or Google Cloud Marketplace.
**Free tier and credits:** "1,000 credits every month, refreshed monthly, no credit card required"; Free plan: 500 searches or 1,000 pages. "Hobby, Standard and Growth credits do not roll over"; Scale carries unused credits "for one month". Bought credits "stay on your account until you use them. They expire if you cancel your subscription."
**Tier gates:** Zero Data Retention, SSO, SCIM, SLA, static egress IPs, API-key IP restrictions, custom analytics, multi-team organisations: Enterprise only (or contact support). Invoiced billing: Scale and Enterprise. Slack support: Growth and up. Pay as you go: Hobby and up.
**Limits that act like prices:** concurrent browsers (2 / 5 / 25 / 50 / 100 on Free / Hobby / Standard / Growth / Scale). Requests per minute for /scrape, /map, /search: 10 / 100 / 500 / 5,000 / 10,000 (Free..Scale); /crawl and /agent: 2 / 20 / 100 / 1,000 / 2,000 per minute; /interact starts 2 / 20 / 100 / 1,000 / 1,500 per minute. Max queued jobs 50,000 to 200,000+.
**Idle / hidden costs:** no idle billing. Hidden: 403/404 pages still cost 1 credit; JSON format adds 4 credits (a JSON scrape = 5 credits, CALCULATED = 1 + 4); Interact bills while the browser minute runs.
**Price history (last 12 months):** (VERIFIED-ARCHIVE, raw snapshots of https://www.firecrawl.dev/pricing; the page itself says prices are "Effective September 4, 2026"). The 2025-12-08 snapshot (http://web.archive.org/web/20251208224929/https://www.firecrawl.dev/pricing) is an empty 111-byte stub, so there is no December 2025 baseline.
- 2026-03-11 baseline | Free "500 credits (one-time)"; Hobby 3,000 credits/month, 5 concurrent, extra "$9 per extra 1 k credits"; Standard 100,000 credits, 50 concurrent, "$47 per extra 35 k credits"; Growth 500,000 credits, 100 concurrent, "$177 per extra 175 k credits"; Scale 1,000,000 credits "$599 per month, Billed yearly", 150 concurrent; annual-billed monthly prices $16 / $83 / $333 | http://web.archive.org/web/20260311131435/https://www.firecrawl.dev/pricing
- between 2026-03-11 and 2026-06-10 | Free 500 credits one-time -> "1,000 credits / month"; Hobby 3,000 -> 5,000 credits/month; credit-per-endpoint table unchanged (Scrape/Crawl/Map 1 per page); annual-billed prices $16 / $83 / $333 / $599 unchanged | http://web.archive.org/web/20260610160925/https://www.firecrawl.dev/pricing
- between 2026-06-10 and 2026-09-12 | concurrent requests Standard 50 -> 25, Growth 100 -> 50, Scale 150 -> 100; extra-credit packs Hobby "$9 per 1k" -> "1,000 extra credits per $5", Standard "$47 per 35k" (about $1.34/1k) -> "2,000 extra credits per $5" ($2.50/1k), Growth "$177 per 175k" ($1.01/1k) -> "2,500 per $5" ($2.00/1k), Scale -> "5,000 per $5" ($1.00/1k); plan prices $16 / $83 / $333 / $599 (annual) unchanged | http://web.archive.org/web/20260912130830/https://www.firecrawl.dev/pricing
- Note: the per-1k figures in parentheses are CALCULATED (pack price / pack credits). The 2026-03 and 2026-06 monthly (non-annual) list prices were animated digits and were not read.

## Sources
1. https://github.com/firecrawl/firecrawl (README, 2026-12-08)
2. https://docs.firecrawl.dev/rate-limits.md (2026-12-08)
3. https://github.com/firecrawl/firecrawl-mcp-server (LICENSE, 2026-12-08)
4. https://www.firecrawl.dev/pricing (2026-12-08)
5. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251208224929/https://www.firecrawl.dev/pricing (empty stub) ; http://web.archive.org/web/20260311131435/https://www.firecrawl.dev/pricing ; http://web.archive.org/web/20260610160925/https://www.firecrawl.dev/pricing ; http://web.archive.org/web/20260912130830/https://www.firecrawl.dev/pricing
