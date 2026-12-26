---
title: Tavily
layer: L5
also_layers: []
role: supporting-service
operated_by: provider-managed
license: proprietary (hosted API; SDK and skills repos public, licence not checked)
maturity: GA; owned by Nebius since early 2026, brand kept (https://docs.tavily.com/llms.txt, 2026-12-08)
vendor: nebius
---
# Tavily

Tavily is a hosted web-access API for LLM agents: real-time search, page extraction, site mapping, site crawling, and a "research" endpoint that returns a cited report. Output is cleaned text meant for model context rather than raw HTML. It is operated by Tavily, which is now part of Nebius. It is NOT a model host (Nebius's separate Token Factory is), not a browser, and not a vector store. The index it searches is Tavily's own service; how results are sourced: unknown.

Ownership (verified, 2026-12-08): Tavily's own docs index states "Tavily is part of the Nebius product portfolio". Press reports date the deal announcement to 2026-02-10 (price not disclosed by Nebius; Bloomberg reportedly $275M, Calcalist says up to $400M with milestones: SECONDARY). A law-firm notice dated 2026-02-24 describes the sale as complete (SECONDARY). Tavily keeps its brand and API. The vendor slug above is `nebius`; the product slug stays `tavily`.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Tavily/Nebius cloud (not documented)
- Deploys to: none (hosted API)
- Speaks: REST, Python and JS/TS SDKs, CLI (`tvly`), [MCP](mcp.md)
- Alternatives (same layer): [Exa](exa.md), [Brave Search API](brave-search-api.md), [Firecrawl](firecrawl.md) (scrape/crawl side)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Endpoints | Search, Extract, Map, Crawl, Research (create task, poll status, stream), plus Usage, Logs, Feedback (beta) | VERIFIED | https://docs.tavily.com/llms.txt (2026-12-08) |
| Credit costs | Search basic 1 credit, advanced 2; Extract 1 credit per 5 URLs basic, 2 advanced; Map 1 per 10 pages (2 with instructions); Crawl = map + extract; Research 4-110 credits (mini) or 15-250 (pro) per request | VERIFIED | https://docs.tavily.com/documentation/api-credits.md (2026-12-08) |
| Free tier and price | Researcher: 1,000 credits/month free, no card; pay-as-you-go $0.008/credit; Project $30 for 4,000; Bootstrap $100 for 15,000; Startup $220 for 38,000; Growth $500 for 100,000 | VERIFIED | api-credits page (2026-12-08) |
| Rate limits | Per organisation: free 100 requests/min; PAYGO and Project/Bootstrap/Startup 1,000; Growth and Scale 1,500; separate caps on /crawl 100, /map 100, /research 20 per minute; 429 with Retry-After | VERIFIED | https://docs.tavily.com/documentation/rate-limits.md (2026-12-08) |
| Keyless access | Search and Extract usable without an account within a fair-use limit; crawl, map and research need a key | VERIFIED | llms.txt; https://docs.tavily.com/documentation/keyless.md listed there (2026-12-08) |
| MCP server | Official remote server `https://mcp.tavily.com/mcp/` (API key in URL or OAuth 2.0); also a documentation MCP at `https://docs.tavily.com/mcp` | VERIFIED | llms.txt (2026-12-08) |
| Integrations | Listed: LangChain, LlamaIndex, CrewAI, OpenAI, Anthropic, Vercel AI SDK, Mastra, Composio, plus cloud partners (Bedrock AgentCore, Azure, Databricks, Snowflake) | VERIFIED (vendor's own list) | llms.txt (2026-12-08) |
| Pay per call | x402: agents can pay per Advanced Search in USDC on Base without a key | VERIFIED (doc listing); not tested | llms.txt (2026-12-08) |

## Limits and gotchas
- On free and other non-paying plans, search requests that set `max_age_hours` run in a "flex tier" and can be refused with HTTP 434 under load.
- Credits, not requests, are billed: advanced search costs double, and Research can cost up to 250 credits per call.
- Ownership by an infrastructure/GPU cloud vendor may change terms or data handling; terms of service were not read here: unknown.
- The remote MCP URL can carry the API key in the query string; prefer OAuth or a header to keep keys out of logs.
- Search index, freshness and ranking quality: no technical doc read; do not treat vendor claims as benchmarks.

## Run it locally?
No. Only the clients run locally: `pip install tavily-python`, `npm i @tavily/core`, the CLI (`npx @tavily/cli init`) and a local MCP, all of which call Tavily's hosted API.

## Pricing
Checked 2026-12-08 · pricing page: https://docs.tavily.com/documentation/api-credits.md (the marketing page https://tavily.com/#pricing was not read)
Licence: proprietary hosted API. Model tokens are not part of this bill (billed at L7).
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| API credit, Search `basic` | one web search request | "Each request costs **1 API credit**" = $0.008 / credit PAYG = $0.008 / search | per request | VERIFIED | https://docs.tavily.com/documentation/api-credits.md (2026-12-08) |
| API credit, Search `advanced` | one deeper web search request | "Each request costs **2 API credits**" = $0.016 / search at PAYG | per request | VERIFIED | same |
| API credit, Extract | successful URL extractions (page text) | basic: "Every 5 successful URL extractions cost **1 API credit**"; advanced: 2 credits per 5 | per 5 URLs; "You never get charged if a URL extraction fails." | VERIFIED | same |
| API credit, Map | pages returned by a site map | "Every 10 successful pages returned cost **1 API credit**"; with `instructions`: 2 credits per 10 | per 10 pages; failed map not charged | VERIFIED | same |
| API credit, Crawl | map + extract together | "Crawl Cost = Mapping Cost + Extraction Cost" (10 pages, basic = 3 credits; advanced = 5) | per page | VERIFIED | same |
| API credit, Research | one research task (cited report) | `model=mini`: min 4 / max 110 credits per request; `model=pro`: min 15 / max 250 credits per request | dynamic, bounded per request | VERIFIED | same |
| Credit price | what 1 credit costs | PAYG "$0.008 per credit"; plans "$0.0075 - $0.005 per credit" | see plans | VERIFIED | same |
**Plans (monthly):** Researcher 1,000 credits, Free; Project 4,000 credits, $30 ($0.0075); Bootstrap 15,000, $100 ($0.0067); Startup 38,000, $220 ($0.0058); Growth 100,000, $500 ($0.005); Pay as you go "$0.008 / Credit"; Enterprise "Custom". VERIFIED (same page).
**Modifiers:** no batch, cache or priority discount found on the credits page. Advanced depth = 2x search credits. Pay-as-you-go: "allows you to be charged per credit once your plan's credit limit is reached" (so overage on a plan is charged at $0.008 / credit; CALCULATED reading, the page does not give a separate overage table). Region: not stated.
**Free tier and credits:** "You get 1,000 free API Credits every month. **No credit card required.**" Expiry/rollover of unused plan credits: not stated on the credits page (UNVERIFIED). Keyless access for Search/Extract within a fair-use limit (see Capabilities).
**Tier gates:** this page lists no feature gates between plans; Enterprise is "Custom pricing and volume". SSO/audit/ZDR terms: not found (UNVERIFIED).
**Limits that act like prices:** requests/minute per organisation (see Capabilities): free 100; PAYG, Project, Bootstrap, Startup 1,000; Growth and Scale 1,500; /crawl and /map 100, /research 20 per minute (https://docs.tavily.com/documentation/rate-limits.md, 2026-12-08, VERIFIED). Free plan non-paying requests with `max_age_hours` can get HTTP 434 under load.
**Idle / hidden costs:** none for idle (credit-based, no uptime meter). Hidden: Research can burn up to 250 credits ($2.00 at PAYG, CALCULATED = 250 × $0.008) in one call; Crawl bills map + extraction, so a 100-page advanced crawl = 10 + 40 = 50 credits (CALCULATED).
**Price history (last 12 months):** no change found in plan prices or credit costs: the Wayback snapshot of 2025-12-09 (http://web.archive.org/web/20251209200550/https://docs.tavily.com/documentation/api-credits) shows the same plans (Project $30/4,000, Bootstrap $100/15,000, Startup $220/38,000, Growth $500/100,000), PAYG $0.008, and the same Search/Extract/Map/Crawl credit costs. That snapshot has no Research section, so Research credits were added after it (VERIFIED by comparison). Intermediate snapshots (2026-03, -06, -09) not checked.

## Sources
1. https://docs.tavily.com/llms.txt (2026-12-08)
2. https://docs.tavily.com/documentation/api-credits.md (2026-12-08)
3. https://docs.tavily.com/documentation/rate-limits.md (2026-12-08)
4. https://nebius.com/newsroom/nebius-announces-agreement-to-acquire-tavily-to-add-agentic-search-to-its-ai-cloud-platform (announcement page reachable, HTTP 200; content not read, details taken from press-report search results, 2026-12-08)
5. https://siliconangle.com/2026/02/10/ai-infrastructure-giant-nebius-buys-agentic-search-startup-tavily/ (SECONDARY, listed in search results, 2026-12-08)
