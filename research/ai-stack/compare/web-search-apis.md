---
title: "Web search and crawl APIs for agents: Tavily vs Exa vs Brave Search API vs Firecrawl"
layer: L5
---
# Web search and crawl APIs for agents: Tavily vs Exa vs Brave Search API vs Firecrawl

Web search/crawl APIs are an [L5](../layers/l5-tools-services.md) sub-kind: an agent sends a query or a URL
and gets back results or cleaned page content (often Markdown) sized for an LLM context. Model APIs also have
built-in web-search tools; those belong to the L7 API pages and are not compared here. Facts are sourced on the
linked pages (accessed 2026-12-08).

## Side by side
| | [Tavily](../products/tavily.md) | [Exa](../products/exa.md) | [Brave Search API](../products/brave-search-api.md) | [Firecrawl](../products/firecrawl.md) |
|---|---|---|---|---|
| Main job | search + extract/crawl/map for agents | search engine API + contents, answer, agent endpoints | search over Brave's own index (web, news, images, video, local) + Answers | scrape/crawl/map pages into LLM-ready content; also search |
| Vendor (Dec 2026) | Nebius (acquisition announced 2026-02-10; brand kept) | Exa | Brave Software | Firecrawl |
| operated_by | provider-managed | provider-managed | provider-managed | hybrid: cloud + AGPL-3.0 server (some features cloud-only) |
| Licence | proprietary service | proprietary service | proprietary service; MCP server MIT | server AGPL-3.0; SDKs and MCP server MIT |
| MCP server | official remote `mcp.tavily.com/mcp/` | official remote `mcp.exa.ai/mcp` | official `brave-search-mcp-server` (stdio default, HTTP option) | official `firecrawl-mcp` + hosted keyless endpoint (Search, Scrape, Parse) |
| Free tier | 1,000 credits/month | $10 credits/month (Starter) + one-time $10 | $5 credit/month on every plan (older 2,000-query free tier gone, SECONDARY) | 1,000 credits/month (keyless or free key) |
| Rate limits | free 100 req/min; paid 1,000-1,500 req/min | Starter 10 QPS, Developer 25, Growth 50 | Search 50 req/s (SECONDARY) | free 10 req/min on scrape/search; up to 10,000 on Scale |
| Price signals | $0.008 per credit pay-as-you-go | search from $4 per 1k requests | Search $5 per 1k requests (SECONDARY) | credit packs (prices not read) |
| Recent API changes | owner change | Research API retired 2026-04-01 (410); `findSimilar`, `/context` deprecated | free tier replaced by monthly credit | "Firecrawl Local" Rust binary; Interact/Agent cloud-only |

## How to choose
- Need your own index and no dependence on another search engine's results: Brave states it runs its own index
  (MARKETING claim on the page).
- Need full page content from known URLs or whole sites (docs crawling, RAG ingestion): Firecrawl; it is also the
  only one you can self-host (AGPL-3.0; check obligations).
- Need one call that returns search results already trimmed for an LLM: Tavily or Exa; compare their credit models
  against your query mix.
- Vendor risk: Tavily changed owner in 2026 and Exa retired an endpoint; pin SDK versions and watch changelogs.

## Not compared
Result quality and freshness were not measured; any vendor benchmark is MARKETING.
