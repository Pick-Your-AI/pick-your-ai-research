---
title: Exa
layer: L5
also_layers: []
role: supporting-service
operated_by: provider-managed
license: proprietary (hosted API; SDKs and skills repos public, licence not checked)
maturity: GA; API surface changing (Research API removed 2026-04-01, https://exa.ai/docs/reference/deprecations.md, 2026-12-08)
vendor: exa
---
# Exa

Exa is a hosted web search and retrieval API for AI applications, operated by Exa (Exa Labs). A call returns ranked web pages plus optionally their text, highlights or summaries, so an agent gets content, not only links. It runs its own search index (see its Data Index docs for scope) and also offers an asynchronous "Agent" for research, list-building and enrichment, and Websets for building datasets. It is NOT a vector database you load your own data into (private data sources are an Enterprise item), not a browser, and not a model host. The term "neural/embedding search" is the usual description of its approach; the pages read here do not state the retrieval method, so that is not verified.

## Where it sits
- Layer: [L5 Tools and services](../layers/l5-tools-services.md)
- Runs on: Exa's own cloud; EU endpoint `api.eu.exa.ai` for EU processing
- Deploys to: none (hosted API)
- Speaks: REST (OpenAPI spec published), SDKs `exa-py` and `exa-js`, OpenAI-SDK-compatible chat/responses endpoints, [MCP](mcp.md), x402 and Tempo pay-per-request
- Alternatives (same layer): [Tavily](tavily.md), [Brave Search API](brave-search-api.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Endpoints | `/search` (types `lite`, `auto`, deep variants `deep-lite`, `deep`, `deep-reasoning`; legacy `instant`, `fast`), `/contents` (text, highlights, summaries for given URLs), `/answer` (LLM answer with citations), Monitors (scheduled searches to a webhook), Agent runs (`/agent/runs`), Batch, Websets | VERIFIED | https://exa.ai/docs/llms.txt (2026-12-08) |
| Removed/deprecated | Research API (`/research/*`) returns HTTP 410 since the 2026-04-01 announcement; `/findSimilar` and `/context` deprecated; `category: "tweet"` removed (search returns 400, per 2026-07-23 notice) | VERIFIED | https://exa.ai/docs/reference/deprecations.md (2026-12-08) |
| Pricing | Search from $4 per 1k requests (lite), $7 per 1k (auto, fast); +$1 per 1k results above 10; Deep $12-15 per 1k; Contents $1 per 1k pages per content type; Answer $5 per 1k; Agent $0.012-$1.00 per fixed-effort run or metered at $0.10 per Agent Compute Unit | VERIFIED | https://exa.ai/docs/admin/pricing.md (2026-12-08) |
| Free tier | Starter plan: $10 credits (stated as up to 2,500 Lite searches) resetting monthly on the 1st, plus a one-time $10 onboarding bonus; no card needed | VERIFIED | https://exa.ai/docs/admin/billing.md ; pricing page (2026-12-08) |
| Rate limits | Per team, QPS: Starter 10, Developer 25 (50 for 90 days after buying $1,000 credits in 30 days), Growth 50; deep search types 5 / 12 / 25; `/contents` 100; Agent runs 5 / 12 / 25 QPS, 50 active runs at once; 429 with Retry-After | VERIFIED | billing page (2026-12-08) |
| MCP server | Official hosted server `https://mcp.exa.ai/mcp` (web search, page fetch, Exa Agent, Exa Connect tools); enterprise managed auth via Okta Cross App Access for MCP | VERIFIED | https://exa.ai/docs/llms.txt (2026-12-08) |
| Data handling | Zero Data Retention on Growth plan and up; EU data residency endpoint; HIPAA mode for eligible cached requests (Enterprise) | VERIFIED (vendor's docs listing; terms not read) | llms.txt; billing page (2026-12-08) |
| Agent extras | Exa Connect lets an Agent run call partner data providers (e.g. Fiber.ai, Similarweb, Baselayer), each billed on top | VERIFIED | pricing page (2026-12-08) |

## Limits and gotchas
- The API is moving: Research was retired in April 2026 and `findSimilar` and `/context` are deprecated; old tutorials may break. Prefer Deep Search or Agent for long research.
- Billing is per request plus per extra result, per content type and per summary; asking for 20 results with text and summaries costs more than the base rate.
- Starter plan has no Exa Snapshot and no Zero Data Retention.
- Index size, freshness guarantees and ranking method: not read, unknown; vendor quality claims are MARKETING until a benchmark is cited.
- Search content policy refuses some queries and can revoke keys (Content Policy page, not read in detail).

## Run it locally?
No. Exa is hosted only; only the SDKs, CLI/skills and a local MCP client wrapper run on your machine (`pip install exa-py`, `npm install exa-js`). Enterprise custom indexes are run by Exa.

## Pricing
Checked 2026-12-08 · pricing page: https://exa.ai/pricing (detail: https://exa.ai/docs/admin/pricing.md and https://exa.ai/docs/reference/pricing.md)
Hosted API only (proprietary). Model tokens (other than Exa's own Answer/summary LLM, billed inside the rate) are billed at L7.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| request, `/search` `lite` | web search, up to 10 results | "$4 / 1k requests" = $0.004 / search | per request; +$1 / 1k results above 10 | VERIFIED | https://exa.ai/docs/reference/pricing.md (2026-12-08) |
| request, `/search` `auto` (also legacy `fast`, `instant`) | web search, up to 10 results | "$7 / 1k requests" = $0.007 / search (`instant`: $4 / 1k) | per request | VERIFIED | same |
| request, Deep Search `deep-lite`/`deep` | multi-step search with structured output | "$12 / 1k requests"; `deep-reasoning` "$15 / 1k requests" | per request (up to 10 results) | VERIFIED | same |
| result above 10 | extra search results | "$1 / 1k results" | per result | VERIFIED | same |
| page per content type | `/contents` page text / highlights / summary | "$1 / 1k pages, per content type" - text + highlights on one page = 2 | per page per type | VERIFIED | same |
| AI page summary | Exa-run LLM summary of a page | "$1 / 1k pages" on any endpoint that returns one | per page | VERIFIED | same |
| request, `/answer` | LLM answer with citations | "$5 / 1k requests" | per request | VERIFIED | same |
| request, `/monitors` | scheduled searches | "$2 / 1k requests" (+ results/summaries as search) | per run of monitor | VERIFIED | same |
| Agent run | async research/enrichment | fixed effort: minimal $0.012, low $0.025, medium $0.10, high $0.50, xhigh $1.00 per request; metered (`auto`, `ultra`): "$0.10 / ACU" + "$0.005 / search" + email "$0.02" + phone "$0.07" | per run; caps: auto $5, ultra $20 default | VERIFIED | same |
| Websets | verified lists | "$0.10 / ACU" + "$5 / 1k searches" | per ACU | VERIFIED | https://exa.ai/pricing (2026-12-08) |
**Modifiers:** no batch or cache discount found. Exa Connect providers bill on top ("Fiber.ai at $0.02 per credit"). Region: EU data residency only on Enterprise.
**Free tier and credits:** Starter: "$10 credits a month plus a $10 bonus, no payment method required"; "Your free balance then resets to $10 on the first day of every calendar month. The grant does not accumulate"; one-time $10 onboarding bonus "does not expire"; free credits "never paid out or refunded". (https://exa.ai/docs/admin/billing.md, 2026-12-08, VERIFIED)
**Tier gates:** Zero Data Retention, DPA, standard MSA, priority support: Growth ("$1k /mo, billed annually", "Paid upfront as prepaid credits" = $12,000 prepaid per year, CALCULATED). HIPAA/BAA, SSO and SCIM, EU data residency, up to 1,000 results per search, SLAs, custom QPS: Enterprise ("Custom", talk to sales). SOC 2 Type II listed from Developer up.
**Limits that act like prices:** QPS per team: Starter 10, Developer 25, Growth 50; Developer gets 50 QPS for 90 days after buying $1,000 credits within 30 days. Out of credits: "requests return `402 Payment Required`" (hard cap, no overage). Per-key budgets also return 402.
**Idle / hidden costs:** no idle billing (prepaid credits, per request). Hidden: requesting more than 10 results, extra content types and summaries each add to the request; Agent `auto` can spend up to its $5 cap per run; Connect providers bill separately. Auto-recharge purchases $5-$10,000 when balance hits a threshold.
**Price history (last 12 months):** (VERIFIED-ARCHIVE; text read from raw snapshots of https://exa.ai/pricing). Deprecations (Research API 410 since 2026-04-01) are on this page above.
- 2025-12-07 | baseline: "Pay as you go ... Get started with $10 in free credits"; Search "Fast, auto, neural" "1–25 results 26–100 results $5 $25" per 1k requests; Deep "$15"; Contents "Price per 1k pages"; Answer "$5" per 1k; a separate Research task price table (per-token) | http://web.archive.org/web/20251207213845/https://exa.ai/pricing
- between 2025-12-07 and 2026-03-12 | Search $5 (1-25 results) / $25 (26-100) per 1k -> "$7 /1k requests (1-10 results) +$1 per 1k additional results beyond 10"; Deep $15 -> "$12 /1k requests +$3 per 1k requests with reasoning enabled"; free allowance wording "$10 in free credits" -> "Run up to 1,000 requests for free every month"; Contents ($1 /1k pages per content type) and Answer ($5 /1k) unchanged | http://web.archive.org/web/20260312142052/https://exa.ai/pricing
- between 2026-03-12 and 2026-06-08 | Deep "$12 /1k" -> "$12–15 /1k requests" (deep-reasoning $15); new Monitors product "$15 /1k requests"; Research task table replaced by Agent; Search $7, Contents $1, Answer $5 unchanged | http://web.archive.org/web/20260608071809/https://exa.ai/pricing
- between 2026-06-08 and 2026-09-11 | free tier "Run up to 1,000 requests per month for free" -> Starter "Free $20 credits on sign-up with $10 credits every month. No payment method required"; Search $7, Deep $12–15, Contents $1, Monitors $15, Answer $5 unchanged on the page | http://web.archive.org/web/20260911123008/https://exa.ai/pricing
- Lead check 2026-12-08: the live pricing page https://exa.ai/pricing also shows "Exa Monitors $2 /1k requests" (VERIFIED), so Monitors fell from $15 to $2 per 1k requests after the 2026-09-11 snapshot.
- Earlier note (before that check): the docs page used in the table above lists Monitors at "$2 / 1k requests" (2026-12-08) while the pricing-page snapshots of 2026-06-08 and 2026-09-11 show "$15 /1k requests"; the lite tier ($4) is not on the 2026-09-11 pricing-page snapshot. Whether this is a later cut or a docs/page difference was not determined.

## Sources
1. https://exa.ai/docs/llms.txt (2026-12-08)
2. https://exa.ai/docs/admin/pricing.md (2026-12-08)
3. https://exa.ai/docs/admin/billing.md (2026-12-08)
4. https://exa.ai/docs/reference/deprecations.md (2026-12-08)
5. https://exa.ai/pricing (2026-12-08)
6. https://exa.ai/docs/reference/pricing.md (2026-12-08)
7. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251207213845/https://exa.ai/pricing ; http://web.archive.org/web/20260312142052/https://exa.ai/pricing ; http://web.archive.org/web/20260608071809/https://exa.ai/pricing ; http://web.archive.org/web/20260911123008/https://exa.ai/pricing
