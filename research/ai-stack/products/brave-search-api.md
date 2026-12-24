---
title: Brave Search API
layer: L5
also_layers: []
role: supporting-service
operated_by: provider-managed
license: proprietary (service); MCP server open-source (MIT)
maturity: GA (pricing page live 2026-12-08, api-dashboard.search.brave.com)
vendor: Brave Software
---
# Brave Search API
The Brave Search API is a paid web-search API run by Brave Software, built on Brave's own web index rather than on a Google or Bing feed (index independence is Brave's claim). Agent developers call it for web, news, image and video results, and for LLM-oriented context and grounded answers. It is a hosted service only. It is NOT a browser, a crawler/scraper ([Firecrawl](firecrawl.md) is a different kind of tool), or an LLM; the answer endpoint calls models on Brave's side. Same-layer peers: [Tavily](tavily.md), [Exa](exa.md).

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (web search)
- Called by: agent frameworks as a tool, for example [LangGraph](langgraph.md) or [Claude Agent SDK](claude-agent-sdk.md)
- Speaks: REST over HTTPS, [MCP](mcp.md) (STDIO and HTTP)
- Alternatives (same layer): [Tavily](tavily.md), [Exa](exa.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Endpoints exposed via the official MCP server | `brave_web_search` (query up to 400 chars; count 1-20; freshness filter; goggles re-ranking; result_filter), plus local business, place, image, video and news search, LLM context, grounded Answers (`brave_answers`) and legacy `brave_summarizer` | VERIFIED | https://raw.githubusercontent.com/brave/brave-search-mcp-server/main/README.md, 2026-12-08 |
| Answers / grounding | `brave_answers` returns a finished web-grounded answer in one request, optional inline citations and multi-search research mode; requires an Answers plan. Summarizer is deprecated, remains for existing Pro AI subscribers | VERIFIED | https://raw.githubusercontent.com/brave/brave-search-mcp-server/main/README.md, 2026-12-08 |
| MCP server (official) | `brave/brave-search-mcp-server`; v2 defaults to STDIO, HTTP via `BRAVE_MCP_TRANSPORT=http`; licence MIT (copyright Anthropic 2024, Brave Software 2025) | VERIFIED | https://github.com/brave/brave-search-mcp-server (README, LICENSE), 2026-12-08 |
| Pricing model | Pricing page: "$5 in free credits every month on every plan, then pay per request"; products priced: Search, Answers, Autosuggest, Spellcheck; Answers also billed $5 per 1M input and output tokens | VERIFIED | https://api-dashboard.search.brave.com/documentation/pricing, 2026-12-08 |
| Per-request prices and limits | Search $5 per 1,000 requests (includes LLM Context); Answers $4 per 1,000 queries; Search 50 req/s, Answers 2 req/s; 429 on excess, only successful requests billed; a card is required. Numbers come from a search summary of an activepieces.com article and are not read on Brave's page | SECONDARY | https://www.activepieces.com/blog/brave-search-api-pricing-plans-limits-cost-2026.md, 2026-12-08 |
| Old free tier | Older material advertised 2,000 free queries/month; a news report says free tier dropped for metered billing; the page now describes the $5 monthly credit | SECONDARY | https://www.implicator.ai/brave-drops-free-search-api-tier-puts-all-developers-on-metered-billing.md, 2026-12-08 |
| Independent index | Brave states it operates its own index | MARKETING | https://brave.com/search/api/ , 2026-12-08 |
| OTel / self-host | No OpenTelemetry relevance; no self-host option (hosted API only) | VERIFIED (absence in sources read: unknown for self-host) | https://brave.com/search/api/, 2026-12-08 |

## Limits and gotchas
- The free allowance is a $5 monthly credit, not an unmetered tier; assume roughly 1,000 Search requests (derived from $5 at $5 per 1,000).
- Web search offset maximum is 9 in the MCP server; query length capped at 400 chars / 50 words.
- Answers rate limit (2 req/s per secondary source) is much lower than Search.
- Plan names and prices have changed repeatedly; re-check the dashboard before sizing.
- Brave's own endpoint list (REST) was not fetched in full; the MCP server tool list is used as a proxy.

## Run it locally?
No: the API is hosted. You can run the MCP server locally (`npx` / Docker, STDIO) but it still calls Brave's API with your key.

## Pricing
Checked 2026-12-08 · pricing page: https://api-dashboard.search.brave.com/documentation/pricing (marketing page https://brave.com/search/api/ shows no rates)
Licence: hosted proprietary API (MCP server MIT). Model tokens of your own LLM are billed at L7.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| request, Search | web search and LLM Context (web, news, video, image, place) | "$5.00 per 1,000 requests" = $0.005 / request; "Capacity: 50 requests per second" | per request; successful requests only (SECONDARY claim, see note) | VERIFIED | https://api-dashboard.search.brave.com/documentation/pricing (2026-12-08) |
| query, Answers | LLM-written cited answer | "$4.00 per 1,000 queries" + "$5.00 per 1,000,000 input tokens" + "$5.00 per 1,000,000 output tokens"; "Capacity: 2 requests per second" | per query + tokens | VERIFIED | same |
| request, Autosuggest | query completion | "$5.00 per 10,000 requests" = $0.0005 / request; 100 req/s | per request | VERIFIED | same |
| request, Spellcheck | typo correction | "$5.00 per 10,000 requests"; 100 req/s | per request | VERIFIED | same |
**Modifiers:** none listed (no batch, cache or priority tier on the page). Region: not stated.
**Free tier and credits:** every product "Includes free $5 in credits every month. Credits are automatically applied to your account." That is about 1,000 Search requests (CALCULATED: $5 / $0.005). Whether unused free credit rolls over: not stated (UNVERIFIED). Billing is "Prepaid - buy credits upfront and draw them down as you use the API." Marketing page: "Prepaid credits, no subscription"; "No minimums, no surprise bills".
**Tier gates:** Enterprise ("Contact us"): "Full-funnel Zero Data Retention", custom agreements and NDAs, invoicing, custom capacity. ZDR is not on the self-serve plans.
**Limits that act like prices:** requests per second per product (Search 50, Answers 2, Autosuggest/Spellcheck 100). Answers at 2 req/s caps throughput to about 172,800 queries/day (CALCULATED 2 × 86,400).
**Idle / hidden costs:** no idle billing. Answers adds token charges on top of the per-query fee (token counts are Brave-side and not shown in advance). A card is required per SECONDARY source (activepieces.com, 2026-12-08).
**Price history (last 12 months):** CHANGED (VERIFIED-ARCHIVE, raw snapshots of https://brave.com/search/api/ read as text on 2026-12-08; Wayback refuses https://api-dashboard.search.brave.com/documentation/pricing - HTTP 403 for the 2025-12-08 and 2026-03-08 requests - so the marketing page is the source).
- 2025-12-10 baseline | three plans: "Free AI $0" with "Up to 2,000 queries/month"; "Base AI $5.00 per 1,000 requests"; "Pro AI $9.00 per 1,000 requests" ("Rights to use in AI apps" listed on the Base plan) | http://web.archive.org/web/20251210162631/https://brave.com/search/api/
- between 2025-12-10 and 2026-03-09 | plan structure replaced: "with $5 in free monthly credits" (the 2,000 free queries/month wording is gone; $5 of credit = 1,000 Search requests at $5 per 1,000, CALCULATED); Search "$5 per 1,000 requests" (the $9 Pro AI tier is no longer listed); new Answers "$4 per 1,000 requests + $5 per million input/output tokens"; both "Includes $5 in free credits every month" | http://web.archive.org/web/20260309021114/https://brave.com/search/api/
- 2026-06-10 and 2026-09-08 | no change in those rates ("$5 per 1,000 requests", Answers "$4 per 1,000 requests + $5 per million input/output tokens", "$5 in free monthly credits"); the 2026-09-08 structured data adds "Up to 50 queries per second" for Search | http://web.archive.org/web/20260610131511/https://brave.com/search/api/ , http://web.archive.org/web/20260908073629/https://brave.com/search/api/

## Sources
1. https://api-dashboard.search.brave.com/documentation/pricing, accessed 2026-12-08
2. https://github.com/brave/brave-search-mcp-server (README, LICENSE), accessed 2026-12-08
3. https://brave.com/search/api/, accessed 2026-12-08
4. https://www.activepieces.com/blog/brave-search-api-pricing-plans-limits-cost-2026.md, accessed 2026-12-08
5. https://www.implicator.ai/brave-drops-free-search-api-tier-puts-all-developers-on-metered-billing.md, accessed 2026-12-08
6. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251210162631/https://brave.com/search/api/ ; http://web.archive.org/web/20260309021114/https://brave.com/search/api/ ; http://web.archive.org/web/20260610131511/https://brave.com/search/api/ ; http://web.archive.org/web/20260908073629/https://brave.com/search/api/
